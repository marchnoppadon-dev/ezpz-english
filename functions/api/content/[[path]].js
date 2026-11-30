// GET /api/content/<bundle>                 member lesson content / full mock (JSON), e.g. /api/content/gov
// GET /api/content/<bundle>/audio/<file>    audio or photo used only by member content (paths rewritten by the build)
// 401 = not logged in, 403 = no entitlement for the course that owns <bundle> (config/catalog.json).
import { HttpError, fail } from "../../_lib/http.js";
import { requireUser } from "../../_lib/session.js";
import { entitlementsOf, owns } from "../../_lib/store.js";
import { courseOfBundle } from "../../_lib/catalog.js";
import { readPrivate, mediaAllowed, TYPES } from "../../_lib/content.js";

export async function onRequestGet({ request, env, params }) {
  try {
    const parts = [].concat(params.path || []);
    const bundle = parts[0] || "", rel = parts.slice(1).join("/");
    const course = courseOfBundle(bundle);
    if (!course || (rel && !/^(audio|photos)\/[A-Za-z0-9._-]+\.(mp3|jpg|jpeg|png|webp)$/.test(rel))) throw new HttpError(404, "not found");
    const user = await requireUser(env, request);
    if (!owns(await entitlementsOf(env, user.id), course.id)) throw new HttpError(403, "members only");
    if (rel && !(await mediaAllowed(env, request, bundle, rel))) throw new HttpError(404, "not found");
    const key = rel ? `media/${rel}` : `${bundle}.json`;
    const body = await readPrivate(env, request, key);
    if (!body) throw new HttpError(404, "not found");
    return new Response(body, { headers: {
      "content-type": TYPES[key.split(".").pop()] || "application/octet-stream",
      "cache-control": rel ? "private, max-age=86400" : "private, no-store",
      "x-content-type-options": "nosniff",
    } });
  } catch (e) { return fail(e); }
}
