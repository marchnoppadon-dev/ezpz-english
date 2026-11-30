// DEV ONLY: instant fake payment (no money). payAdapter() refuses it unless DEV_MODE=1 on localhost.
// Its webhook can also be exercised locally: POST /api/payment/webhook?provider=dev with JSON
// { event_id, payment_id, status: "paid" } and header x-dev-signature = hex HMAC-SHA256(SESSION_SECRET, raw body).
import { HttpError } from "../http.js";
import { hmacHex, safeEqual } from "../crypto.js";

export default {
  name: "dev",
  configured: () => true,
  async createCheckout({ payment }) {
    return { paid: true, provider_ref: "dev_" + payment.id };
  },
  async parseWebhook({ env, request, raw }) {
    if (!safeEqual(request.headers.get("x-dev-signature") || "", await hmacHex(env.SESSION_SECRET || "", raw))) throw new HttpError(400, "bad signature");
    const ev = JSON.parse(raw);
    return { event_id: String(ev.event_id), payment_id: ev.payment_id, status: ev.status === "paid" ? "paid" : ev.status === "failed" ? "failed" : "ignored" };
  },
};
