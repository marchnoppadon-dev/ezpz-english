// D1 data access: users, entitlements, payments.
import { db, now, HttpError } from "./http.js";
import { courseById } from "./catalog.js";

export async function upsertUser(env, { kind, subject }) {
  if (!["email", "line", "dev"].includes(kind) || !subject || subject.length > 254) throw new HttpError(400, "bad identity");
  const d = db(env);
  await d.prepare("INSERT OR IGNORE INTO users (kind, subject, created_at) VALUES (?, ?, ?)").bind(kind, subject, now()).run();
  const row = await d.prepare("SELECT id FROM users WHERE kind = ? AND subject = ?").bind(kind, subject).first();
  return row.id;
}

// Course ids the user may open now ('all' = every course).
export async function entitlementsOf(env, userId) {
  const { results } = await db(env).prepare(
    "SELECT course_id FROM entitlements WHERE user_id = ? AND (expires_at IS NULL OR expires_at > ?)").bind(userId, now()).all();
  return results.map((r) => r.course_id);
}

export const owns = (list, courseId) => list.includes(courseId) || list.includes("all");

export async function grant(env, userId, courseId, { source = "payment", paymentId = null } = {}) {
  const c = courseById(courseId);
  const t = now(), exp = c && c.access_days ? t + c.access_days * 86400 : null;
  await db(env).prepare(
    `INSERT INTO entitlements (user_id, course_id, source, payment_id, granted_at, expires_at) VALUES (?, ?, ?, ?, ?, ?)
     ON CONFLICT (user_id, course_id) DO UPDATE SET source = excluded.source, payment_id = excluded.payment_id,
       granted_at = excluded.granted_at, expires_at = excluded.expires_at`).bind(userId, courseId, source, paymentId, t, exp).run();
}

export async function findPayment(env, { id, provider, providerRef }) {
  const d = db(env);
  if (id) return d.prepare("SELECT * FROM payments WHERE id = ?").bind(id).first();
  if (provider && providerRef) return d.prepare("SELECT * FROM payments WHERE provider = ? AND provider_ref = ?").bind(provider, providerRef).first();
  return null;
}

// Idempotent: a paid payment grants its course once; a wrong amount marks it failed instead.
export async function markPaid(env, payment, { amount = null } = {}) {
  if (payment.status === "paid") return false;
  const d = db(env);
  if (amount != null && amount !== payment.amount) {
    await d.prepare("UPDATE payments SET status = 'failed', updated_at = ? WHERE id = ?").bind(now(), payment.id).run();
    throw new HttpError(400, "amount mismatch");
  }
  await d.prepare("UPDATE payments SET status = 'paid', updated_at = ? WHERE id = ?").bind(now(), payment.id).run();
  await grant(env, payment.user_id, payment.course_id, { source: "payment", paymentId: payment.id });
  return true;
}

export async function markFailed(env, payment) {
  if (payment.status !== "pending") return;
  await db(env).prepare("UPDATE payments SET status = 'failed', updated_at = ? WHERE id = ?").bind(now(), payment.id).run();
}
