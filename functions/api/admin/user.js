// OWNER / ADMIN ONLY: look up what a login may open, and grant or remove a course by hand (e.g. after a LINE OA sale
// to someone who logs in with email). Header: Authorization: Bearer <ADMIN_TOKEN>
// GET  /api/admin/user?email=a@b.co   (or ?kind=line&subject=U123...)
//   -> { exists, user: { kind, created_at }, entitlements: [{ course_id, source, granted_at, expires_at }], org }
// POST /api/admin/user { email | kind+subject, grant?: course, days?, revoke?: course }
//   grant works before the person's first login (the account is created and waits for them)
import { json, fail, readBody, HttpError, db, now } from "../../_lib/http.js";
import { requireOwner, identityOf } from "../../_lib/admin.js";
import { upsertUser, grant } from "../../_lib/store.js";
import { courseById } from "../../_lib/catalog.js";
import { membershipOf } from "../../_lib/org.js";
import { getProfile } from "../../_lib/profile.js";

async function view(env, userId) {
  const d = db(env);
  const u = await d.prepare("SELECT kind, created_at FROM users WHERE id = ?").bind(userId).first();
  const { results } = await d.prepare("SELECT course_id, source, granted_at, expires_at, (expires_at IS NULL OR expires_at > ?) AS active FROM entitlements WHERE user_id = ? ORDER BY granted_at")
    .bind(now(), userId).all();
  const m = await membershipOf(env, userId).catch(() => null);
  const orders = await d.prepare("SELECT ref, course_id, status, created_at, decided_at FROM orders WHERE user_id = ? ORDER BY created_at DESC LIMIT 50")
    .bind(userId).all().then((r) => r.results).catch(() => []);
  return { exists: true, user: u, profile: await getProfile(env, userId), entitlements: results.map((r) => ({ ...r, active: !!r.active })), orders,
    org: m ? { name: m.org.name, role: m.member.role, courses: JSON.parse(m.org.courses), active: m.active } : null };
}

export async function onRequestGet({ request, env }) {
  try {
    requireOwner(env, request);
    const p = new URL(request.url).searchParams;
    const id = identityOf(p.get("email") ? { email: p.get("email") } : { kind: p.get("kind"), subject: p.get("subject") });
    if (!id || !id.subject) throw new HttpError(400, "email or kind+subject required");
    const row = await db(env).prepare("SELECT id FROM users WHERE kind = ? AND subject = ?").bind(id.kind, id.subject).first();
    if (!row) return json({ exists: false });
    return json(await view(env, row.id));
  } catch (e) { return fail(e); }
}

export async function onRequestPost({ request, env }) {
  try {
    requireOwner(env, request);
    const b = await readBody(request);
    const id = identityOf(b.email ? { email: b.email } : b);
    if (!id || !id.subject) throw new HttpError(400, "email or kind+subject required");
    const ok = (c) => c === "all" || !!courseById(c);
    if (b.grant && !ok(b.grant)) throw new HttpError(400, "unknown course");
    if (b.revoke && !ok(b.revoke)) throw new HttpError(400, "unknown course");
    if (b.days != null && !(Number.isInteger(b.days) && b.days > 0 && b.days <= 3650)) throw new HttpError(400, "days must be 1-3650");
    const userId = await upsertUser(env, id);
    if (b.grant) await grant(env, userId, b.grant, { source: "manual", days: b.days });
    if (b.revoke) await db(env).prepare("DELETE FROM entitlements WHERE user_id = ? AND course_id = ?").bind(userId, b.revoke).run();
    return json({ ok: true, ...(await view(env, userId)) });
  } catch (e) { return fail(e); }
}
