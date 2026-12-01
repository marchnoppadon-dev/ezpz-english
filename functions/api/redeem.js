// POST /api/redeem { code } -> { ok, course, expires_at }
// The buyer got the code from the LINE OA admin after paying. One-time; 10 wrong tries per hour per login.
import { json, fail, readBody, sameOrigin, HttpError, db, now } from "../_lib/http.js";
import { sha256hex } from "../_lib/crypto.js";
import { requireUser } from "../_lib/session.js";
import { grant } from "../_lib/store.js";
import { normCode } from "../_lib/admin.js";

export async function onRequestPost({ request, env }) {
  try {
    sameOrigin(request);
    const user = await requireUser(env, request);
    const b = await readBody(request);
    const d = db(env), t = now();
    const { n } = await d.prepare("SELECT COUNT(*) AS n FROM redeem_fails WHERE user_id = ? AND at > ?").bind(user.id, t - 3600).first();
    if (n >= 10) throw new HttpError(429, "too many tries");
    const code = normCode(b.code);
    const row = code.length === 10 ? await d.prepare("SELECT * FROM redeem_codes WHERE code_hash = ?").bind(await sha256hex(code)).first() : null;
    const bad = async (status, msg) => {
      await d.prepare("INSERT INTO redeem_fails (user_id, at) VALUES (?, ?)").bind(user.id, t).run();
      throw new HttpError(status, msg);
    };
    if (!row) await bad(404, "unknown code");
    if (row.redeemed_by) {
      if (row.redeemed_by === user.id) return json({ ok: true, course: row.course_id, already: true });
      await bad(409, "code already used");
    }
    if (row.expires_at && row.expires_at < t) await bad(410, "code expired");
    // claim first (only one login can win), then grant
    const r = await d.prepare("UPDATE redeem_codes SET redeemed_by = ?, redeemed_at = ? WHERE code_hash = ? AND redeemed_by IS NULL").bind(user.id, t, row.code_hash).run();
    if (!r.meta || !r.meta.changes) await bad(409, "code already used");
    await grant(env, user.id, row.course_id, { source: "code", days: row.days });
    const e = await d.prepare("SELECT expires_at FROM entitlements WHERE user_id = ? AND course_id = ?").bind(user.id, row.course_id).first();
    return json({ ok: true, course: row.course_id, expires_at: e ? e.expires_at : null });
  } catch (e) { return fail(e); }
}
