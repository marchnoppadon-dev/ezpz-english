// Google login ("เข้าสู่ระบบด้วย Gmail"). UNTESTED against Google until the owner creates an OAuth client.
// Needs GOOGLE_CLIENT_ID + GOOGLE_CLIENT_SECRET (Google Cloud console -> APIs & Services -> Credentials -> OAuth client, Web).
// Authorized redirect URI to register: https://<domain>/api/auth/callback?provider=google
// scope "openid email": we keep only the verified email (no name, no photo). The account is kind "email", so the
// same person logging in by Gmail or by an email link is ONE account, and owner grants by email apply to both.
import { HttpError } from "../http.js";

export default {
  name: "google",
  configured: (env) => !!(env.GOOGLE_CLIENT_ID && env.GOOGLE_CLIENT_SECRET),
  async start({ env, state, callbackUrl }) {
    const q = new URLSearchParams({ response_type: "code", client_id: env.GOOGLE_CLIENT_ID, redirect_uri: callbackUrl, state,
      scope: "openid email", prompt: "select_account" });
    return { redirect: "https://accounts.google.com/o/oauth2/v2/auth?" + q };
  },
  async callback({ env, url, state }) {
    if (!state || url.searchParams.get("state") !== state) throw new HttpError(400, "bad state");
    const code = url.searchParams.get("code");
    if (!code) throw new HttpError(400, "login cancelled");
    const redirect_uri = url.origin + url.pathname + "?provider=google";
    const tok = await fetch("https://oauth2.googleapis.com/token", {
      method: "POST", headers: { "content-type": "application/x-www-form-urlencoded" },
      body: new URLSearchParams({ grant_type: "authorization_code", code, redirect_uri, client_id: env.GOOGLE_CLIENT_ID, client_secret: env.GOOGLE_CLIENT_SECRET }),
    }).then((r) => r.ok ? r.json() : Promise.reject(new HttpError(502, "Google token failed")));
    // The id_token came straight from Google over TLS in exchange for our secret; tokeninfo re-checks signature + expiry.
    const info = await fetch("https://oauth2.googleapis.com/tokeninfo?id_token=" + encodeURIComponent(tok.id_token))
      .then((r) => r.ok ? r.json() : Promise.reject(new HttpError(502, "Google verify failed")));
    if (info.aud !== env.GOOGLE_CLIENT_ID || !["accounts.google.com", "https://accounts.google.com"].includes(info.iss)) throw new HttpError(400, "token not for this site");
    if (!info.email || String(info.email_verified) !== "true") throw new HttpError(400, "Google email not verified");
    return { kind: "email", subject: String(info.email).toLowerCase() };
  },
};
