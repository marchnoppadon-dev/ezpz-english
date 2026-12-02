// Orders through the LINE OA chat (no online payment yet). See db/schema.sql "orders".
import { db, now, HttpError } from "./http.js";
import { courseById, LINE_OA, LINE_OA_ID } from "./catalog.js";
import { grant } from "./store.js";

const CHARS = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
export function newRef() {
  return [...crypto.getRandomValues(new Uint8Array(6))].map((b) => CHARS[b % CHARS.length]).join("");
}
export const normRef = (r) => String(r || "").toUpperCase().replace(/[^A-Z0-9]/g, "").slice(0, 12);

// LINE settings: env (Cloudflare variables, no code change) wins over config/catalog.json.
// LINE_OA_ID = the OA basic id "@xxxx" -> the chat opens with the order message already typed.
export function lineOf(env) {
  const id = (env && env.LINE_OA_ID) || LINE_OA_ID || "";
  const url = (env && env.LINE_OA_URL) || LINE_OA || "";
  return { line: url || (id ? `https://line.me/R/ti/p/${encodeURIComponent(id)}` : null), line_id: id || null };
}

export function orderMessage(o) {
  const c = courseById(o.course_id);
  return `สั่งซื้อคอร์ส ${c ? c.title_th : o.course_id}\nเลขคำสั่งซื้อ ${o.ref}`;
}

export function chatUrl(env, o) {
  const { line, line_id } = lineOf(env);
  if (line_id) return `https://line.me/R/oaMessage/${encodeURIComponent(line_id)}/?${encodeURIComponent(orderMessage(o))}`;
  return line;
}

export async function pendingOrders(env, userId) {
  try {
    const { results } = await db(env).prepare("SELECT ref, course_id, created_at FROM orders WHERE user_id = ? AND status = 'pending' ORDER BY created_at")
      .bind(userId).all();
    return results.map((r) => ({ ref: r.ref, course: r.course_id, created_at: r.created_at }));
  } catch { return []; } // before the orders table exists
}

// Admin decision. approve -> the course opens (renewal extends; see store.grant).
export async function decide(env, ref, action, { days = null, note = "" } = {}) {
  const d = db(env), t = now();
  const o = await d.prepare("SELECT * FROM orders WHERE ref = ?").bind(normRef(ref)).first();
  if (!o) throw new HttpError(404, "unknown order");
  if (o.status !== "pending") throw new HttpError(409, `order already ${o.status}`);
  const status = action === "approve" ? "approved" : action === "cancel" ? "cancelled" : null;
  if (!status) throw new HttpError(400, "action must be approve or cancel");
  const r = await d.prepare("UPDATE orders SET status = ?, decided_at = ?, days = ?, note = ? WHERE ref = ? AND status = 'pending'")
    .bind(status, t, days, String(note || "").slice(0, 120), o.ref).run();
  if (!r.meta || !r.meta.changes) throw new HttpError(409, "order already decided");
  if (status === "approved") await grant(env, o.user_id, o.course_id, { source: "manual", paymentId: "order:" + o.ref, days });
  return { ...o, status };
}
