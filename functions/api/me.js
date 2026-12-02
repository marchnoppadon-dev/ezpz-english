// GET /api/me -> { user, entitlements, auth, pay, catalog, dev, org, profile, sales, orders }   org = { name, role } for company members (phase 3)
// Works before anything is set up (no D1 / secret yet): user = null, auth = [] -> the page shows "เร็วๆ นี้".
import { json, isDev, NotConfigured, fail } from "../_lib/http.js";
import { currentUser, displayName } from "../_lib/session.js";
import { entitlementsOf } from "../_lib/store.js";
import { enabledAuth } from "../_lib/auth/index.js";
import { payProvider } from "../_lib/pay/index.js";
import { publicCatalog } from "../_lib/catalog.js";
import { lineOf, pendingOrders } from "../_lib/orders.js";
import { membershipOf } from "../_lib/org.js";
import { getProfile } from "../_lib/profile.js";

export async function onRequestGet({ request, env }) {
  try {
    let user = null, entitlements = [], org = null, profile = null, orders = [];
    const ready = !!(env.DB && env.SESSION_SECRET);
    if (ready) {
      try {
        const u = await currentUser(env, request);
        if (u) {
          user = { display: displayName(u), kind: u.kind }; entitlements = await entitlementsOf(env, u.id); orders = await pendingOrders(env, u.id);
          const m = await membershipOf(env, u.id).catch(() => null); // null also before the phase-3 tables exist
          const p = await getProfile(env, u.id);
          profile = p ? { goal: p.goal, marketing_consent: !!p.marketing_consent } : null;
          if (m) org = { name: m.org.name, role: m.member.role, consent: !!m.member.consent_at || m.member.role === "admin", active: m.active };
        }
      } catch (e) { if (!(e instanceof NotConfigured)) throw e; }
    }
    return json({
      user, entitlements,
      auth: ready ? enabledAuth(env, request) : [],
      pay: ready ? payProvider(env) : null,
      catalog: publicCatalog(),
      dev: isDev(env, request),
      org,
      profile,
      sales: lineOf(env),
      orders, // pending LINE OA orders of this login: [{ ref, course, created_at }]
    });
  } catch (e) { return fail(e); }
}
