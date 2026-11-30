// Payment adapters. Each adapter:
//   name, configured(env) -> bool
//   createCheckout({ env, request, payment, course, returnUrl, webhookUrl }) -> { redirect } | { qr } | { paid: true }, plus provider_ref
//   parseWebhook({ env, request, raw }) -> { event_id, payment_id?, provider_ref?, status: "paid" | "failed" | "ignored", amount? }
//     (must verify the event really came from the provider; throw HttpError(400) if not)
// Choose the real provider with env PAY_PROVIDER="omise" | "stripe" once keys are set. "dev" is local-only (DEV_MODE=1).
import { HttpError, NotConfigured, isDev } from "../http.js";
import dev from "./dev.js";
import omise from "./omise.js";
import stripe from "./stripe.js";

const ADAPTERS = { dev, omise, stripe };

// The provider the page may use right now (null = buying is "เร็วๆ นี้").
export function payProvider(env) {
  const a = ADAPTERS[env.PAY_PROVIDER];
  return a && a.name !== "dev" && a.configured(env) ? a.name : null;
}

export function payAdapter(name, env, request) {
  const a = ADAPTERS[name];
  if (!a || (name === "dev" && !isDev(env, request))) throw new HttpError(404, "unknown payment provider");
  if (name !== "dev" && env.PAY_PROVIDER !== name) throw new NotConfigured(`${name} payments (PAY_PROVIDER)`);
  if (!a.configured(env)) throw new NotConfigured(`${name} payment keys`);
  return a;
}
