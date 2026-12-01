// Login adapters. Each adapter:
//   name, configured(env) -> bool
//   start({ env, request, body, state, callbackUrl }) -> { identity } | { redirect } | { sent: true }
//   callback({ env, request, url, state }) -> identity { kind: "email" | "line" | "dev", subject }
// Turn real providers on with env AUTH_PROVIDERS="google,email,line" once their keys are set. "dev" is local-only (DEV_MODE=1).
import { HttpError, NotConfigured, isDev } from "../http.js";
import dev from "./dev.js";
import email from "./email.js";
import line from "./line.js";
import google from "./google.js";

const ADAPTERS = { dev, email, line, google };
const listed = (env) => (env.AUTH_PROVIDERS || "").split(",").map((s) => s.trim()).filter(Boolean);

// Providers the page may offer right now.
export function enabledAuth(env, request) {
  const out = listed(env).filter((n) => n !== "dev" && ADAPTERS[n] && ADAPTERS[n].configured(env));
  if (isDev(env, request)) out.unshift("dev");
  return out;
}

export function authAdapter(name, env, request) {
  const a = ADAPTERS[name];
  if (!a || (name === "dev" && !isDev(env, request))) throw new HttpError(404, "unknown login provider");
  if (name !== "dev" && !listed(env).includes(name)) throw new NotConfigured(`${name} login (AUTH_PROVIDERS)`);
  if (!a.configured(env)) throw new NotConfigured(`${name} login keys`);
  return a;
}
