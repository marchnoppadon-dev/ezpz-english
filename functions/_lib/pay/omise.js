// Omise (Thai cards + PromptPay QR). STUB until an Omise account exists. UNTESTED against Omise.
// Needs OMISE_SECRET_KEY (skey_...). Webhook endpoint to register in the Omise dashboard:
//   https://<domain>/api/payment/webhook?provider=omise
// Omise webhooks are not signed, so parseWebhook() re-reads the event from the Omise API with the secret key.
import { HttpError } from "../http.js";

const API = "https://api.omise.co";
const auth = (env) => "Basic " + btoa(env.OMISE_SECRET_KEY + ":");

export default {
  name: "omise",
  configured: (env) => !!env.OMISE_SECRET_KEY,
  // PromptPay: create a charge with a promptpay source; the page shows the QR image.
  async createCheckout({ env, payment, returnUrl }) {
    const body = new URLSearchParams({
      amount: String(payment.amount), currency: payment.currency.toLowerCase(), "source[type]": "promptpay",
      return_uri: returnUrl, "metadata[payment_id]": payment.id,
    });
    const r = await fetch(`${API}/charges`, { method: "POST", headers: { authorization: auth(env), "content-type": "application/x-www-form-urlencoded" }, body });
    const ch = await r.json();
    if (!r.ok) throw new HttpError(502, "omise charge failed");
    const qr = ch.source && ch.source.scannable_code && ch.source.scannable_code.image && ch.source.scannable_code.image.download_uri;
    return qr ? { qr, provider_ref: ch.id } : { redirect: ch.authorize_uri, provider_ref: ch.id };
  },
  async parseWebhook({ env, raw }) {
    const claimed = JSON.parse(raw);
    if (!claimed || !/^evnt_/.test(claimed.id || "")) throw new HttpError(400, "bad event");
    const r = await fetch(`${API}/events/${encodeURIComponent(claimed.id)}`, { headers: { authorization: auth(env) } });
    if (!r.ok) throw new HttpError(400, "unknown event");
    const ev = await r.json();
    if (ev.key !== "charge.complete" || !ev.data || ev.data.object !== "charge") return { event_id: ev.id, status: "ignored" };
    const ch = ev.data;
    return {
      event_id: ev.id, provider_ref: ch.id, payment_id: ch.metadata && ch.metadata.payment_id, amount: ch.amount,
      status: ch.status === "successful" && ch.paid ? "paid" : ch.status === "failed" || ch.status === "expired" ? "failed" : "ignored",
    };
  },
};
