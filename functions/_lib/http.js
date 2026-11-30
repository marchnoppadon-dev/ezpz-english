// Small HTTP helpers shared by the Pages Functions in functions/api/.

export class HttpError extends Error {
  constructor(status, message) { super(message); this.status = status; }
}
// Thrown by adapters and bindings that still need keys / setup. The page shows "เร็วๆ นี้" for 503.
export class NotConfigured extends HttpError {
  constructor(what) { super(503, `${what} is not configured`); }
}

export const now = () => Math.floor(Date.now() / 1000);

export function json(data, status = 200, cookies = []) {
  const h = new Headers({ "content-type": "application/json; charset=utf-8", "cache-control": "no-store" });
  for (const c of cookies) h.append("set-cookie", c);
  return new Response(JSON.stringify(data), { status, headers: h });
}

export function fail(e) {
  if (e instanceof HttpError) return json({ error: e.message }, e.status);
  console.error(e);
  return json({ error: "server error" }, 500);
}

export async function readBody(request) {
  try { return (await request.json()) || {}; } catch { throw new HttpError(400, "bad json"); }
}

// POSTs from the page carry Origin; refuse other sites (cookies are also SameSite=Lax).
export function sameOrigin(request) {
  const o = request.headers.get("origin");
  if (o && o !== new URL(request.url).origin) throw new HttpError(403, "bad origin");
}

// Dev adapters (fake login, fake payment) only on a local machine AND with DEV_MODE=1 (set in .dev.vars, never in wrangler.toml).
export function isDev(env, request) {
  if (env.DEV_MODE !== "1") return false;
  const h = new URL(request.url).hostname;
  return h === "localhost" || h === "127.0.0.1" || h === "[::1]";
}

// Where to send the browser after login / payment: same-site paths only.
export function safeReturn(p) {
  return typeof p === "string" && p.startsWith("/") && !p.startsWith("//") && !/[\\\s]/.test(p) && p.length < 300 ? p : "/course/";
}

export function origin(env, request) {
  return isDev(env, request) ? new URL(request.url).origin : (env.PUBLIC_ORIGIN || new URL(request.url).origin);
}

export function db(env) {
  if (!env.DB) throw new NotConfigured("D1 binding DB");
  return env.DB;
}
