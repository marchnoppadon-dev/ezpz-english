// POST /api/auth/logout -> deletes the session row and clears the cookie.
import { json, fail, sameOrigin } from "../../_lib/http.js";
import { destroySession } from "../../_lib/session.js";

export async function onRequestPost({ request, env }) {
  try {
    sameOrigin(request);
    return json({ ok: true }, 200, [await destroySession(env, request)]);
  } catch (e) { return fail(e); }
}
