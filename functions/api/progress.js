// POST /api/progress { course, lesson, steps: { step: true | {score...} }, complete } -> { ok, stored, earned }
// Sent by the course page when a lesson step is done. Stored only for company members (their company dashboard and
// achievements); everyone else keeps progress in the browser only (stored: false).
import { json, fail, readBody, sameOrigin, HttpError, db, now } from "../_lib/http.js";
import { requireUser } from "../_lib/session.js";
import { courseById } from "../_lib/catalog.js";
import { membershipOf, progressAchievements, day } from "../_lib/org.js";

export async function onRequestPost({ request, env }) {
  try {
    sameOrigin(request);
    const user = await requireUser(env, request);
    const b = await readBody(request);
    const course = courseById(String(b.course || ""));
    const lesson = String(b.lesson || "");
    if (!course || !/^[A-Z]{1,3}\d{2}$/.test(lesson)) throw new HttpError(400, "bad course or lesson");
    const steps = b.steps && typeof b.steps === "object" && !Array.isArray(b.steps) ? b.steps : {};
    const text = JSON.stringify(steps);
    if (text.length > 4000 || Object.keys(steps).some((k) => !/^[a-z0-9]{2,12}$/.test(k))) throw new HttpError(400, "bad steps");
    const m = await membershipOf(env, user.id);
    if (!m || !m.active || m.member.role !== "member" || !m.member.consent_at) return json({ ok: true, stored: false });
    const d = db(env), t = now();
    const old = await d.prepare("SELECT steps, complete FROM progress WHERE user_id = ? AND course_id = ? AND lesson_id = ?").bind(user.id, course.id, lesson).first();
    const merged = { ...(old ? JSON.parse(old.steps) : {}), ...steps };
    const complete = old && old.complete ? 1 : b.complete === true ? 1 : 0;
    await d.prepare(`INSERT INTO progress (user_id, course_id, lesson_id, steps, complete, updated_at) VALUES (?, ?, ?, ?, ?, ?)
      ON CONFLICT (user_id, course_id, lesson_id) DO UPDATE SET steps = excluded.steps, complete = excluded.complete, updated_at = excluded.updated_at`)
      .bind(user.id, course.id, lesson, JSON.stringify(merged), complete, t).run();
    await d.prepare("INSERT OR IGNORE INTO activity_days (user_id, day) VALUES (?, ?)").bind(user.id, day(t)).run();
    return json({ ok: true, stored: true, earned: await progressAchievements(env, user.id) });
  } catch (e) { return fail(e); }
}
