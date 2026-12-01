// OWNER ONLY (not linked from any page). Header: Authorization: Bearer <ADMIN_TOKEN>  (secret, 32+ characters).
// The company pays the owner directly for now (invoice + transfer); this endpoint then opens the seats.
// GET  /api/admin/org                         -> { orgs: [{ id, name, seats, used, join_code, expires_at, courses }] }
// POST /api/admin/org { action: "create", name, seats, days?, courses?, admin: { email } | { kind, subject } }
//                                             -> { org_id, join_code }
// POST /api/admin/org { action: "update", org_id, seats?, days?, courses?, add_admin? }
import { json, fail, readBody, HttpError, db, now } from "../../_lib/http.js";
import { requireOwner, identityOf as identity } from "../../_lib/admin.js";
import { upsertUser } from "../../_lib/store.js";
import { COURSES } from "../../_lib/catalog.js";
import { newOrgId, newJoinCode, seatsUsed } from "../../_lib/org.js";

function courses(list) {
  if (list == null) return '["all"]';
  if (!Array.isArray(list) || !list.every((c) => c === "all" || COURSES.some((x) => x.id === c))) throw new HttpError(400, "unknown course");
  return JSON.stringify(list);
}

async function addAdmin(env, orgId, who) {
  const id = identity(who);
  if (!id) return;
  const userId = await upsertUser(env, id);
  const other = await db(env).prepare("SELECT org_id FROM org_members WHERE user_id = ?").bind(userId).first();
  if (other && other.org_id !== orgId) throw new HttpError(409, "that login already belongs to another company");
  await db(env).prepare(`INSERT INTO org_members (org_id, user_id, role, joined_at) VALUES (?, ?, 'admin', ?)
    ON CONFLICT (org_id, user_id) DO UPDATE SET role = 'admin'`).bind(orgId, userId, now()).run();
}

export async function onRequestGet({ request, env }) {
  try {
    requireOwner(env, request);
    const { results } = await db(env).prepare("SELECT id, name, seats, join_code, expires_at, courses, created_at FROM orgs ORDER BY created_at").all();
    for (const o of results) o.used = await seatsUsed(env, o.id);
    return json({ orgs: results });
  } catch (e) { return fail(e); }
}

export async function onRequestPost({ request, env }) {
  try {
    requireOwner(env, request);
    const b = await readBody(request);
    const seats = b.seats == null ? null : Number(b.seats);
    if (seats != null && !(Number.isInteger(seats) && seats > 0 && seats <= 10000)) throw new HttpError(400, "seats must be 1-10000");
    const days = b.days == null ? undefined : Number(b.days);
    if (days !== undefined && !(Number.isInteger(days) && days > 0)) throw new HttpError(400, "days must be a positive integer");
    const t = now();
    if (b.action === "create") {
      const name = String(b.name || "").trim();
      if (!name || name.length > 120 || seats == null) throw new HttpError(400, "name and seats required");
      const id = newOrgId(), code = newJoinCode();
      await db(env).prepare("INSERT INTO orgs (id, name, seats, courses, join_code, created_at, expires_at) VALUES (?, ?, ?, ?, ?, ?, ?)")
        .bind(id, name, seats, courses(b.courses), code, t, days ? t + days * 86400 : null).run();
      await addAdmin(env, id, b.admin);
      return json({ ok: true, org_id: id, join_code: code });
    }
    if (b.action === "update") {
      const org = await db(env).prepare("SELECT * FROM orgs WHERE id = ?").bind(String(b.org_id || "")).first();
      if (!org) throw new HttpError(404, "unknown org");
      if (seats != null) await db(env).prepare("UPDATE orgs SET seats = ? WHERE id = ?").bind(seats, org.id).run();
      if (days !== undefined) await db(env).prepare("UPDATE orgs SET expires_at = ? WHERE id = ?").bind(t + days * 86400, org.id).run();
      if (b.courses !== undefined) await db(env).prepare("UPDATE orgs SET courses = ? WHERE id = ?").bind(courses(b.courses), org.id).run();
      await addAdmin(env, org.id, b.add_admin);
      return json({ ok: true });
    }
    throw new HttpError(400, "action must be create or update");
  } catch (e) { return fail(e); }
}
