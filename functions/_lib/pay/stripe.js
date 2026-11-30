// Stripe Checkout (cards; PromptPay where the account supports it). STUB until a Stripe account exists. UNTESTED against Stripe.
// Needs STRIPE_SECRET_KEY (sk_...) + STRIPE_WEBHOOK_SECRET (whsec_...). Webhook endpoint (event checkout.session.completed):
//   https://<domain>/api/payment/webhook?provider=stripe
import { HttpError } from "../http.js";
import { hmacHex, safeEqual } from "../crypto.js";

export default {
  name: "stripe",
  configured: (env) => !!(env.STRIPE_SECRET_KEY && env.STRIPE_WEBHOOK_SECRET),
  async createCheckout({ env, payment, course, returnUrl }) {
    const body = new URLSearchParams({
      mode: "payment", success_url: returnUrl, cancel_url: returnUrl, client_reference_id: payment.id, "metadata[payment_id]": payment.id,
      "line_items[0][quantity]": "1", "line_items[0][price_data][currency]": payment.currency.toLowerCase(),
      "line_items[0][price_data][unit_amount]": String(payment.amount), "line_items[0][price_data][product_data][name]": `EZPZ English: ${course.title_th}`,
    });
    const r = await fetch("https://api.stripe.com/v1/checkout/sessions", {
      method: "POST", headers: { authorization: `Bearer ${env.STRIPE_SECRET_KEY}`, "content-type": "application/x-www-form-urlencoded" }, body,
    });
    const s = await r.json();
    if (!r.ok) throw new HttpError(502, "stripe checkout failed");
    return { redirect: s.url, provider_ref: s.id };
  },
  // Stripe-Signature: t=<unix>,v1=<hex HMAC-SHA256(secret, `${t}.${raw}`)>; reject if older than 5 minutes.
  async parseWebhook({ env, request, raw }) {
    const sig = Object.fromEntries((request.headers.get("stripe-signature") || "").split(",").map((kv) => kv.split("=")));
    const t = Number(sig.t);
    if (!t || Math.abs(Date.now() / 1000 - t) > 300) throw new HttpError(400, "stale signature");
    if (!safeEqual(sig.v1 || "", await hmacHex(env.STRIPE_WEBHOOK_SECRET, `${t}.${raw}`))) throw new HttpError(400, "bad signature");
    const ev = JSON.parse(raw);
    if (ev.type !== "checkout.session.completed" && ev.type !== "checkout.session.async_payment_succeeded" && ev.type !== "checkout.session.async_payment_failed")
      return { event_id: ev.id, status: "ignored" };
    const s = ev.data.object;
    return {
      event_id: ev.id, provider_ref: s.id, payment_id: s.metadata && s.metadata.payment_id, amount: s.amount_total,
      status: ev.type === "checkout.session.async_payment_failed" ? "failed" : s.payment_status === "paid" ? "paid" : "ignored",
    };
  },
};
