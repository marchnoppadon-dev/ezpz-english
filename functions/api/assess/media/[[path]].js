// GET /api/assess/media/<assessment id>/<question number> -> the listening clip, only for the owner's OPEN attempt.
import { HttpError, fail, db } from "../../../_lib/http.js";
import { requireUser } from "../../../_lib/session.js";
import { readPrivate } from "../../../_lib/content.js";
import { loadBank } from "../../../_lib/assess.js";

export async function onRequestGet({ request, env, params }) {
  try {
    const [id, num] = [].concat(params.path || []);
    if (!/^[0-9a-f]{24}$/.test(id || "") || !/^\d{1,3}$/.test(num || "")) throw new HttpError(404, "not found");
    const user = await requireUser(env, request);
    const a = await db(env).prepare("SELECT form, status FROM assessments WHERE id = ? AND user_id = ?").bind(id, user.id).first();
    if (!a || a.status !== "open") throw new HttpError(404, "not found");
    const f = JSON.parse(a.form)[Number(num) - 1];
    const bank = await loadBank(env, request);
    const it = f && bank.byId.get(f.id);
    if (!it || !it.audio) throw new HttpError(404, "not found");
    const body = await readPrivate(env, request, `assess/media/${it.audio}`);
    if (!body) throw new HttpError(404, "not found");
    return new Response(body, { headers: { "content-type": "audio/mpeg", "cache-control": "private, no-store", "x-content-type-options": "nosniff" } });
  } catch (e) { return fail(e); }
}
