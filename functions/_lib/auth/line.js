// LINE Login (STUB until a LINE Login channel exists). UNTESTED against LINE.
// Needs LINE_CHANNEL_ID + LINE_CHANNEL_SECRET; callback URL to register in the LINE console:
//   https://<domain>/api/auth/callback?provider=line
// scope=openid only: we get the LINE user id ("sub"), no name / picture / email (PDPA: minimum data).
import { HttpError } from "../http.js";

export default {
  name: "line",
  configured: (env) => !!(env.LINE_CHANNEL_ID && env.LINE_CHANNEL_SECRET),
  async start({ env, state, callbackUrl }) {
    const q = new URLSearchParams({ response_type: "code", client_id: env.LINE_CHANNEL_ID, redirect_uri: callbackUrl, state, scope: "openid" });
    return { redirect: "https://access.line.me/oauth2/v2.1/authorize?" + q };
  },
  async callback({ env, url, state }) {
    if (!state || url.searchParams.get("state") !== state) throw new HttpError(400, "bad state");
    const code = url.searchParams.get("code");
    if (!code) throw new HttpError(400, "login cancelled");
    const redirect_uri = url.origin + url.pathname + "?provider=line";
    const tok = await fetch("https://api.line.me/oauth2/v2.1/token", {
      method: "POST", headers: { "content-type": "application/x-www-form-urlencoded" },
      body: new URLSearchParams({ grant_type: "authorization_code", code, redirect_uri, client_id: env.LINE_CHANNEL_ID, client_secret: env.LINE_CHANNEL_SECRET }),
    }).then((r) => r.ok ? r.json() : Promise.reject(new HttpError(502, "LINE token failed")));
    const idt = await fetch("https://api.line.me/oauth2/v2.1/verify", {
      method: "POST", headers: { "content-type": "application/x-www-form-urlencoded" },
      body: new URLSearchParams({ id_token: tok.id_token, client_id: env.LINE_CHANNEL_ID }),
    }).then((r) => r.ok ? r.json() : Promise.reject(new HttpError(502, "LINE verify failed")));
    if (!idt.sub) throw new HttpError(502, "LINE gave no user id");
    return { kind: "line", subject: idt.sub };
  },
};
