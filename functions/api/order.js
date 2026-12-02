// POST /api/order { course } -> { ok, ref, course, chat, message }
// The member wants to buy: make (or reuse) a pending order, then the page opens the LINE OA chat with the order
// number. The admin approves it on /admin/ after payment in the chat; the course then opens for this login.
import { json, fail, readBody, sameOrigin, HttpError, db, now } from "../_lib/http.js";
import { requireUser } from "../_lib/session.js";
import { courseById } from "../_lib/catalog.js";
import { newRef, chatUrl, orderMessage, lineOf } from "../_lib/orders.js";

export async function onRequestPost({ request, env }) {
  try {
    sameOrigin(request);
    const user = await requireUser(env, request);
    const b = await readBody(request);
    const course = courseById(String(b.course || ""));
    if (!course) throw new HttpError(400, "unknown course");
    if (!lineOf(env).line) throw new HttpError(503, "LINE sales not set up");
    const d = db(env);
    let o = await d.prepare("SELECT ref, course_id FROM orders WHERE user_id = ? AND course_id = ? AND status = 'pending'").bind(user.id, course.id).first();
    if (!o) {
      const { n } = await d.prepare("SELECT COUNT(*) AS n FROM orders WHERE user_id = ? AND created_at > ?").bind(user.id, now() - 86400).first();
      if (n >= 20) throw new HttpError(429, "too many orders");
      for (let i = 0; i < 5 && !o; i++) {
        const ref = newRef();
        const r = await d.prepare("INSERT OR IGNORE INTO orders (ref, user_id, course_id, status, created_at) VALUES (?, ?, ?, 'pending', ?)")
          .bind(ref, user.id, course.id, now()).run();
        if (r.meta && r.meta.changes) o = { ref, course_id: course.id };
      }
      if (!o) throw new HttpError(500, "could not make an order number");
    }
    return json({ ok: true, ref: o.ref, course: o.course_id, chat: chatUrl(env, o), message: orderMessage(o) });
  } catch (e) { return fail(e); }
}
