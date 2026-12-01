// POST /api/org/join { code, label, department?, consent: true } -> { ok, org }
// The employee logs in first, then joins with the code HR gave them. consent must be true: the page lists what the
// company will see (level, skill scores, lesson progress, achievements, test dates, tab-leave count; never answers).
import { json, fail, readBody, sameOrigin, HttpError, db, now } from "../../_lib/http.js";
import { requireUser } from "../../_lib/session.js";
import { membershipOf, seatsUsed } from "../../_lib/org.js";

export async function onRequestPost({ request, env }) {
  try {
    sameOrigin(request);
    const user = await requireUser(env, request);
    const b = await readBody(request);
    const code = String(b.code || "").trim().toUpperCase().replace(/[\s-]/g, "");
    const label = String(b.label || "").trim(), department = String(b.department || "").trim();
    if (!/^[A-Z0-9]{6,16}$/.test(code)) throw new HttpError(400, "bad code");
    if (!label || label.length > 80 || department.length > 60) throw new HttpError(400, "name required (max 80 characters)");
    if (b.consent !== true) throw new HttpError(400, "consent required");
    const org = await db(env).prepare("SELECT * FROM orgs WHERE join_code = ?").bind(code).first();
    if (!org) throw new HttpError(404, "unknown code");
    if (org.expires_at != null && org.expires_at <= now()) throw new HttpError(403, "company access ended");
    const mine = await membershipOf(env, user.id);
    if (mine && mine.org.id !== org.id) throw new HttpError(409, "already in another company");
    if (mine && mine.member.role === "admin") throw new HttpError(409, "admins manage the company; use another login to learn");
    if (!mine && (await seatsUsed(env, org.id)) >= org.seats) throw new HttpError(409, "no seats left");
    await db(env).prepare(`INSERT INTO org_members (org_id, user_id, role, label, department, consent_at, joined_at) VALUES (?, ?, 'member', ?, ?, ?, ?)
      ON CONFLICT (org_id, user_id) DO UPDATE SET label = excluded.label, department = excluded.department, consent_at = excluded.consent_at`)
      .bind(org.id, user.id, label, department, now(), now()).run();
    return json({ ok: true, org: { name: org.name } });
  } catch (e) { return fail(e); }
}
