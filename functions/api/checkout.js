// POST /api/checkout { course, provider?, return_to } -> { ok, redirect? | qr? | granted? }
// Refuses (409) while the course price is null in config/catalog.json, except the local dev provider (amount 0).
import { json, fail, readBody, sameOrigin, HttpError, safeReturn, origin, db, now } from "../_lib/http.js";
import { randomHex } from "../_lib/crypto.js";
import { requireUser } from "../_lib/session.js";
import { entitlementsOf, owns, markPaid } from "../_lib/store.js";
import { courseById, CURRENCY } from "../_lib/catalog.js";
import { payAdapter } from "../_lib/pay/index.js";

export async function onRequestPost({ request, env }) {
  try {
    sameOrigin(request);
    const body = await readBody(request);
    const user = await requireUser(env, request);
    const course = courseById(String(body.course || ""));
    if (!course) throw new HttpError(404, "unknown course");
    const a = payAdapter(String(body.provider || env.PAY_PROVIDER || ""), env, request);
    if (owns(await entitlementsOf(env, user.id), course.id)) return json({ ok: true, granted: true, already: true });
    if (course.price == null && a.name !== "dev") throw new HttpError(409, "price not set");
    const amount = course.price == null ? 0 : Math.round(course.price * 100); // satang
    const t = now();
    const payment = { id: randomHex(16), user_id: user.id, course_id: course.id, provider: a.name, amount, currency: CURRENCY, status: "pending" };
    await db(env).prepare("INSERT INTO payments (id, user_id, course_id, provider, amount, currency, status, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, 'pending', ?, ?)")
      .bind(payment.id, user.id, course.id, a.name, amount, CURRENCY, t, t).run();
    const base = origin(env, request);
    const r = await a.createCheckout({ env, request, payment, course, returnUrl: base + safeReturn(body.return_to), webhookUrl: `${base}/api/payment/webhook?provider=${a.name}` });
    if (r.provider_ref) await db(env).prepare("UPDATE payments SET provider_ref = ?, updated_at = ? WHERE id = ?").bind(r.provider_ref, now(), payment.id).run();
    if (r.paid) { await markPaid(env, payment); return json({ ok: true, granted: true }); }
    return json({ ok: true, redirect: r.redirect, qr: r.qr });
  } catch (e) { return fail(e); }
}
