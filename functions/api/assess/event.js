// POST /api/assess/event { id, type: "leave" } -> { ok, leaves }
// The page reports when it is hidden or loses focus during the test. HR sees the count as a note, nothing is blocked.
import { json, fail, readBody, sameOrigin, HttpError, db } from "../../_lib/http.js";
import { requireUser } from "../../_lib/session.js";

export async function onRequestPost({ request, env }) {
  try {
    sameOrigin(request);
    const user = await requireUser(env, request);
    const b = await readBody(request);
    if (b.type !== "leave") throw new HttpError(400, "unknown event");
    await db(env).prepare("UPDATE assessments SET leaves = MIN(leaves + 1, 999) WHERE id = ? AND user_id = ? AND status = 'open'")
      .bind(String(b.id || ""), user.id).run();
    const a = await db(env).prepare("SELECT leaves FROM assessments WHERE id = ? AND user_id = ?").bind(String(b.id || ""), user.id).first();
    return json({ ok: true, leaves: a ? a.leaves : 0 });
  } catch (e) { return fail(e); }
}
