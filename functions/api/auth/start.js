// POST /api/auth/start { provider, email?, return_to } -> { ok, redirect? , sent? }
// dev: logs in at once (session cookie set here). email: mails a link. line: redirect to LINE.
import { json, fail, readBody, sameOrigin, safeReturn, origin } from "../../_lib/http.js";
import { randomHex } from "../../_lib/crypto.js";
import { createSession, setState } from "../../_lib/session.js";
import { upsertUser } from "../../_lib/store.js";
import { authAdapter } from "../../_lib/auth/index.js";

export async function onRequestPost({ request, env }) {
  try {
    sameOrigin(request);
    const body = await readBody(request);
    const a = authAdapter(String(body.provider || ""), env, request);
    const returnTo = safeReturn(body.return_to);
    const state = randomHex(16);
    const callbackUrl = `${origin(env, request)}/api/auth/callback?provider=${a.name}`;
    const r = await a.start({ env, request, body, state, callbackUrl });
    if (r.identity) {
      const userId = await upsertUser(env, r.identity);
      return json({ ok: true }, 200, [await createSession(env, request, userId)]);
    }
    return json({ ok: true, redirect: r.redirect, sent: r.sent }, 200, [await setState(env, request, `${state}|${a.name}|${returnTo}`)]);
  } catch (e) { return fail(e); }
}
