// GET  /api/profile -> { profile | null, choices }
// POST /api/profile { goal, level?, exam_month?, heard_from?, marketing_consent? } -> { ok, profile }
// Asked once after the first login (the page lets people skip). marketing_consent is opt-in and can be withdrawn here.
import { json, fail, readBody, sameOrigin, HttpError, db, now } from "../_lib/http.js";
import { requireUser } from "../_lib/session.js";
import { GOALS, LEVELS, HEARD, getProfile } from "../_lib/profile.js";

export async function onRequestGet({ request, env }) {
  try {
    const user = await requireUser(env, request);
    return json({ profile: await getProfile(env, user.id), choices: { goals: GOALS, levels: LEVELS, heard: HEARD } });
  } catch (e) { return fail(e); }
}

export async function onRequestPost({ request, env }) {
  try {
    sameOrigin(request);
    const user = await requireUser(env, request);
    const b = await readBody(request);
    const goal = String(b.goal || ""), level = String(b.level || ""), heard = String(b.heard_from || ""), month = String(b.exam_month || "");
    if (!GOALS[goal]) throw new HttpError(400, "goal required");
    if (level && !LEVELS[level]) throw new HttpError(400, "bad level");
    if (heard && !HEARD[heard]) throw new HttpError(400, "bad heard_from");
    if (month && !/^20\d\d-(0[1-9]|1[0-2])$/.test(month)) throw new HttpError(400, "bad exam_month");
    const consent = b.marketing_consent === true ? 1 : 0, t = now();
    await db(env).prepare(`INSERT INTO profiles (user_id, goal, level, exam_month, heard_from, marketing_consent, consent_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
      ON CONFLICT (user_id) DO UPDATE SET goal = excluded.goal, level = excluded.level, exam_month = excluded.exam_month, heard_from = excluded.heard_from,
        marketing_consent = excluded.marketing_consent, consent_at = CASE WHEN excluded.marketing_consent = 1 THEN excluded.consent_at ELSE NULL END, updated_at = excluded.updated_at`)
      .bind(user.id, goal, level, month, heard, consent, consent ? t : null, t).run();
    return json({ ok: true, profile: await getProfile(env, user.id) });
  } catch (e) { return fail(e); }
}
