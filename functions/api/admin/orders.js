// OWNER / ADMIN ONLY (used by /admin/). Header: Authorization: Bearer <ADMIN_TOKEN>
// GET  /api/admin/orders?status=pending|approved|cancelled|all&limit=
//   -> { orders: [{ ref, course, title, status, created_at, decided_at, days, note, user: { kind, subject }, owns }], courses }
// POST /api/admin/orders { ref, action: "approve" | "cancel", days?: 1-3650, note? } -> { ok, order }
import { json, fail, readBody, HttpError, db, now } from "../../_lib/http.js";
import { requireOwner } from "../../_lib/admin.js";
import { COURSES, courseById } from "../../_lib/catalog.js";
import { decide } from "../../_lib/orders.js";

export async function onRequestGet({ request, env }) {
  try {
    requireOwner(env, request);
    const p = new URL(request.url).searchParams;
    const status = p.get("status") || "pending";
    if (!["pending", "approved", "cancelled", "all"].includes(status)) throw new HttpError(400, "bad status");
    const limit = Math.min(500, Math.max(1, Number(p.get("limit")) || 200));
    const sql = `SELECT o.*, u.kind, u.subject,
        (SELECT COUNT(*) FROM entitlements e WHERE e.user_id = o.user_id AND e.course_id IN (o.course_id, 'all') AND (e.expires_at IS NULL OR e.expires_at > ?)) AS owns
      FROM orders o JOIN users u ON u.id = o.user_id ${status === "all" ? "" : "WHERE o.status = ?"}
      ORDER BY o.created_at ${status === "pending" ? "ASC" : "DESC"} LIMIT ?`;
    const q = db(env).prepare(sql);
    const { results } = await (status === "all" ? q.bind(now(), limit) : q.bind(now(), status, limit)).all();
    return json({
      orders: results.map((r) => ({ ref: r.ref, course: r.course_id, title: (courseById(r.course_id) || {}).title_th || r.course_id,
        status: r.status, created_at: r.created_at, decided_at: r.decided_at, days: r.days, note: r.note,
        user: { kind: r.kind, subject: r.subject }, owns: !!r.owns })),
      courses: COURSES.map((c) => ({ id: c.id, title: c.title_th, access_days: c.access_days, price: c.price })),
    });
  } catch (e) { return fail(e); }
}

export async function onRequestPost({ request, env }) {
  try {
    requireOwner(env, request);
    const b = await readBody(request);
    if (b.days != null && !(Number.isInteger(b.days) && b.days > 0 && b.days <= 3650)) throw new HttpError(400, "days must be 1-3650");
    const o = await decide(env, b.ref, b.action, { days: b.days ?? null, note: b.note });
    return json({ ok: true, order: { ref: o.ref, course: o.course_id, status: o.status } });
  } catch (e) { return fail(e); }
}
