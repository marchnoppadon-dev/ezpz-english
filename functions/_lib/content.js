// Member-only files (built into site-private/ by tools/build_site_phase2.py):
//   <bundle>.json        lesson content / full mocks, keyed by the bundle name in config/catalog.json
//   media/audio/*.mp3, media/photos/*  audio + photos used only by member content
//   manifest.json        { bundles: { <bundle>: { media: ["audio/x.mp3", ...] } } }
// Production: R2 bucket bound as CONTENT (upload site-private/ with tools/upload_private.py).
// Local dev: DEV_PRIVATE_URL (e.g. a python http.server on site-private bound to 127.0.0.1) when R2 has no copy.
import { isDev, NotConfigured } from "./http.js";

export async function readPrivate(env, request, key) {
  if (env.CONTENT) {
    const obj = await env.CONTENT.get(key);
    if (obj) return obj.body;
  }
  if (isDev(env, request) && env.DEV_PRIVATE_URL) {
    const url = env.DEV_PRIVATE_URL.replace(/\/$/, "") + "/" + key;
    // python's http.server closes each connection; workerd may reuse a closed one ("Network connection lost"), so retry once.
    const r = await fetch(url).catch(() => fetch(url));
    if (r.ok) return await r.arrayBuffer();
    return null;
  }
  if (!env.CONTENT) throw new NotConfigured("R2 binding CONTENT");
  return null;
}

let manifest = null;
export async function mediaAllowed(env, request, bundle, rel) {
  if (!manifest) {
    const body = await readPrivate(env, request, "manifest.json");
    if (!body) return false;
    manifest = await new Response(body).json();
  }
  return !!(manifest.bundles[bundle] && manifest.bundles[bundle].media.includes(rel));
}

export const TYPES = { json: "application/json; charset=utf-8", mp3: "audio/mpeg", jpg: "image/jpeg", jpeg: "image/jpeg", png: "image/png", webp: "image/webp" };
