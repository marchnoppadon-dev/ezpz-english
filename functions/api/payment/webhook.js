// POST /api/payment/webhook?provider=<omise|stripe|dev> -- called by the payment provider, not the page.
// The adapter verifies the event; then the payment is marked paid (amount must match) and the course is granted.
// Idempotent: providers retry, and webhook_events remembers processed event ids.
import { json, fail, HttpError, db, now } from "../../_lib/http.js";
import { findPayment, markPaid, markFailed } from "../../_lib/store.js";
import { payAdapter } from "../../_lib/pay/index.js";

export async function onRequestPost({ request, env }) {
  try {
    const name = new URL(request.url).searchParams.get("provider") || env.PAY_PROVIDER || "";
    const a = payAdapter(name, env, request);
    const raw = await request.text();
    if (raw.length > 100000) throw new HttpError(413, "too large");
    let ev;
    try { ev = await a.parseWebhook({ env, request, raw }); } catch (e) { throw e instanceof HttpError ? e : new HttpError(400, "bad event"); }
    if (!ev.event_id) throw new HttpError(400, "no event id");
    const d = db(env);
    if (await d.prepare("SELECT 1 FROM webhook_events WHERE provider = ? AND event_id = ?").bind(a.name, ev.event_id).first())
      return json({ ok: true, duplicate: true });
    if (ev.status !== "ignored") {
      const p = await findPayment(env, { id: ev.payment_id, provider: a.name, providerRef: ev.provider_ref });
      if (!p || p.provider !== a.name) throw new HttpError(404, "unknown payment");
      if (ev.status === "paid") await markPaid(env, p, { amount: ev.amount ?? null });
      else await markFailed(env, p);
    }
    await d.prepare("INSERT OR IGNORE INTO webhook_events (provider, event_id, received_at) VALUES (?, ?, ?)").bind(a.name, ev.event_id, now()).run();
    return json({ ok: true });
  } catch (e) { return fail(e); }
}
