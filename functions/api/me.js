// GET /api/me -> { user, entitlements, auth, pay, catalog, dev }
// Works before anything is set up (no D1 / secret yet): user = null, auth = [] -> the page shows "เร็วๆ นี้".
import { json, isDev, NotConfigured, fail } from "../_lib/http.js";
import { currentUser, displayName } from "../_lib/session.js";
import { entitlementsOf } from "../_lib/store.js";
import { enabledAuth } from "../_lib/auth/index.js";
import { payProvider } from "../_lib/pay/index.js";
import { publicCatalog } from "../_lib/catalog.js";

export async function onRequestGet({ request, env }) {
  try {
    let user = null, entitlements = [];
    const ready = !!(env.DB && env.SESSION_SECRET);
    if (ready) {
      try {
        const u = await currentUser(env, request);
        if (u) { user = { display: displayName(u), kind: u.kind }; entitlements = await entitlementsOf(env, u.id); }
      } catch (e) { if (!(e instanceof NotConfigured)) throw e; }
    }
    return json({
      user, entitlements,
      auth: ready ? enabledAuth(env, request) : [],
      pay: ready ? payProvider(env) : null,
      catalog: publicCatalog(),
      dev: isDev(env, request),
    });
  } catch (e) { return fail(e); }
}
