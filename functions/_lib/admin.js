// Owner-only API guard: header "Authorization: Bearer <ADMIN_TOKEN>" (secret, 32+ characters, never in the repo).
import { HttpError, NotConfigured } from "./http.js";
import { safeEqual } from "./crypto.js";

export function requireOwner(env, request) {
  if (!env.ADMIN_TOKEN || env.ADMIN_TOKEN.length < 32) throw new NotConfigured("ADMIN_TOKEN (32+ random characters)");
  const h = request.headers.get("authorization") || "";
  if (!h.startsWith("Bearer ") || !safeEqual(h.slice(7), env.ADMIN_TOKEN)) throw new HttpError(401, "owner token required");
}

// { email } -> email login; { kind, subject } -> any login kind (LINE user id, dev email)
export function identityOf(a) {
  if (!a) return null;
  if (a.email) return { kind: "email", subject: String(a.email).trim().toLowerCase() };
  return { kind: String(a.kind || ""), subject: String(a.subject || "").trim().toLowerCase() };
}

// One-time course codes for manual (LINE OA) sales: EZPZ-XXXXX-XXXXX, ~50 bits. Only SHA-256(normCode) is stored.
const CHARS = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
export function newCode() {
  const a = crypto.getRandomValues(new Uint8Array(10));
  const s = [...a].map((b) => CHARS[b % CHARS.length]).join("");
  return `EZPZ-${s.slice(0, 5)}-${s.slice(5)}`;
}
export const normCode = (c) => { const s = String(c || "").toUpperCase().replace(/[^A-Z0-9]/g, ""); return s.length === 14 && s.startsWith("EZPZ") ? s.slice(4) : s; };
