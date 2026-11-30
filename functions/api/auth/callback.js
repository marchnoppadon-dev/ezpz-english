// GET /api/auth/callback?provider=<email|line>&... -> sets the session cookie, redirects back to the page.
import { HttpError, safeReturn } from "../../_lib/http.js";
import { createSession, readState, clearState } from "../../_lib/session.js";
import { upsertUser } from "../../_lib/store.js";
import { authAdapter } from "../../_lib/auth/index.js";

export async function onRequestGet({ request, env }) {
  const url = new URL(request.url);
  try {
    const a = authAdapter(url.searchParams.get("provider") || "", env, request);
    const saved = await readState(env, request).catch(() => null); // "state|provider|return_to"; absent when a mail link opens in another browser
    const [state, prov, ret] = saved ? saved.split("|") : [];
    const identity = await a.callback({ env, request, url, state: prov === a.name ? state : null });
    const userId = await upsertUser(env, identity);
    const h = new Headers({ location: safeReturn(ret), "cache-control": "no-store" });
    h.append("set-cookie", await createSession(env, request, userId));
    h.append("set-cookie", clearState(request));
    return new Response(null, { status: 303, headers: h });
  } catch (e) {
    if (!(e instanceof HttpError)) console.error(e);
    const msg = e instanceof HttpError && e.status === 503 ? "ระบบเข้าสู่ระบบยังไม่เปิด" : "เข้าสู่ระบบไม่สำเร็จ ลิงก์อาจหมดอายุหรือถูกใช้ไปแล้ว";
    return new Response(`<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>EZPZ English</title>
<p style="font-family:sans-serif;padding:24px">${msg} · <a href="/course/">กลับหน้าคอร์ส</a></p>`,
      { status: 400, headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store" } });
  }
}
