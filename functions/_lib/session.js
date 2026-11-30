// Sessions: httpOnly cookie "ezpz_sid" = <random id>.<HMAC(SESSION_SECRET, id)>; D1 keeps only SHA-256(id).
// Also a short-lived signed cookie for OAuth state ("ezpz_state").
import { NotConfigured, HttpError, now, db } from "./http.js";
import { randomHex, sha256hex, hmacHex, safeEqual } from "./crypto.js";

const SID = "ezpz_sid", STATE = "ezpz_state", DAYS = 30;

function secret(env) {
  if (!env.SESSION_SECRET || env.SESSION_SECRET.length < 32) throw new NotConfigured("SESSION_SECRET (32+ random characters)");
  return env.SESSION_SECRET;
}

export function readCookie(request, name) {
  const raw = request.headers.get("cookie") || "";
  for (const part of raw.split(";")) {
    const i = part.indexOf("=");
    if (i > 0 && part.slice(0, i).trim() === name) return decodeURIComponent(part.slice(i + 1).trim());
  }
  return null;
}

function cookie(request, name, value, maxAge) {
  const secure = new URL(request.url).protocol === "https:" ? "; Secure" : "";
  return `${name}=${encodeURIComponent(value)}; Path=/; HttpOnly; SameSite=Lax; Max-Age=${maxAge}${secure}`;
}

async function sign(env, value) { return `${value}.${await hmacHex(secret(env), value)}`; }
async function unsign(env, signed) {
  if (!signed) return null;
  const i = signed.lastIndexOf(".");
  if (i < 1) return null;
  const value = signed.slice(0, i);
  return safeEqual(signed.slice(i + 1), await hmacHex(secret(env), value)) ? value : null;
}

export async function createSession(env, request, userId) {
  const id = randomHex(32), t = now();
  await db(env).prepare("INSERT INTO sessions (id_hash, user_id, created_at, expires_at) VALUES (?, ?, ?, ?)")
    .bind(await sha256hex(id), userId, t, t + DAYS * 86400).run();
  return cookie(request, SID, await sign(env, id), DAYS * 86400);
}

// -> { id, kind, subject } or null (also null when sessions are not set up yet)
export async function currentUser(env, request) {
  const raw = readCookie(request, SID);
  if (!raw) return null;
  const id = await unsign(env, raw);
  if (!id) return null;
  return await db(env).prepare(
    "SELECT u.id, u.kind, u.subject FROM sessions s JOIN users u ON u.id = s.user_id WHERE s.id_hash = ? AND s.expires_at > ?")
    .bind(await sha256hex(id), now()).first();
}

export async function requireUser(env, request) {
  const u = await currentUser(env, request);
  if (!u) throw new HttpError(401, "login required");
  return u;
}

export async function destroySession(env, request) {
  const raw = readCookie(request, SID);
  const id = raw && env.SESSION_SECRET ? await unsign(env, raw) : null;
  if (id && env.DB) await env.DB.prepare("DELETE FROM sessions WHERE id_hash = ?").bind(await sha256hex(id)).run();
  return cookie(request, SID, "", 0);
}

export async function setState(env, request, value) { return cookie(request, STATE, await sign(env, value), 900); }
export async function readState(env, request) { return unsign(env, readCookie(request, STATE)); }
export function clearState(request) { return cookie(request, STATE, "", 0); }

// Shown in the page header. Email is masked (ab***@gmail.com); LINE shows a generic label.
export function displayName(u) {
  if (u.kind === "line") return "บัญชี LINE";
  const [name, domain] = u.subject.split("@");
  return `${name.slice(0, 2)}***@${domain || ""}`;
}
