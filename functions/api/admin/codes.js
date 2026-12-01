// OWNER / ADMIN ONLY. Manual sales through the LINE OA chat: make one-time course codes to send to buyers.
// Header: Authorization: Bearer <ADMIN_TOKEN>
// POST /api/admin/codes { course, count?: 1-200, days?: access days once redeemed, valid_days?: code must be used within, note? }
//   -> { codes: ["EZPZ-XXXX-XXXX", ...] }   (shown ONCE: only hashes are stored)
// GET  /api/admin/codes?course=&limit=   -> recent codes: course, note, created, redeemed (yes/no, when), never the code itself
import { json, fail, readBody, HttpError, db, now } from "../../_lib/http.js";
import { sha256hex } from "../../_lib/crypto.js";
import { requireOwner, newCode, normCode } from "../../_lib/admin.js";
import { courseById } from "../../_lib/catalog.js";

export async function onRequestPost({ request, env }) {
  try {
    requireOwner(env, request);
    const b = await readBody(request);
    const course = String(b.course || "");
    if (course !== "all" && !courseById(course)) throw new HttpError(400, "unknown course");
    const count = b.count == null ? 1 : Number(b.count);
    if (!(Number.isInteger(count) && count >= 1 && count <= 200)) throw new HttpError(400, "count must be 1-200");
    for (const k of ["days", "valid_days"]) if (b[k] != null && !(Number.isInteger(b[k]) && b[k] > 0 && b[k] <= 3650)) throw new HttpError(400, `${k} must be 1-3650`);
    const note = String(b.note || "").slice(0, 120);
    const t = now(), codes = [];
    for (let i = 0; i < count; i++) {
      const code = newCode();
      await db(env).prepare("INSERT INTO redeem_codes (code_hash, course_id, days, note, created_at, expires_at) VALUES (?, ?, ?, ?, ?, ?)")
        .bind(await sha256hex(normCode(code)), course, b.days ?? null, note, t, b.valid_days ? t + b.valid_days * 86400 : null).run();
      codes.push(code);
    }
    return json({ ok: true, course, days: b.days ?? null, codes });
  } catch (e) { return fail(e); }
}

export async function onRequestGet({ request, env }) {
  try {
    requireOwner(env, request);
    const u = new URL(request.url);
    const limit = Math.min(500, Math.max(1, Number(u.searchParams.get("limit")) || 100));
    const course = u.searchParams.get("course");
    const q = course
      ? db(env).prepare("SELECT course_id, days, note, created_at, expires_at, redeemed_at FROM redeem_codes WHERE course_id = ? ORDER BY created_at DESC LIMIT ?").bind(course, limit)
      : db(env).prepare("SELECT course_id, days, note, created_at, expires_at, redeemed_at FROM redeem_codes ORDER BY created_at DESC LIMIT ?").bind(limit);
    const { results } = await q.all();
    return json({ codes: results });
  } catch (e) { return fail(e); }
}
