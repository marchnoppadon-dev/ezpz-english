// POST /api/assess/submit { id, answers: [index | null, ...] } -> { ok, result, earned: [achievement codes] }
// Graded here against the private bank. After deadline + grace the attempt is expired and gets no result.
import { json, fail, readBody, sameOrigin, HttpError, db, now } from "../../_lib/http.js";
import { requireUser } from "../../_lib/session.js";
import { requireMember, targetOf, cefrRank, award } from "../../_lib/org.js";
import { loadBank, grade, GRACE } from "../../_lib/assess.js";

export async function onRequestPost({ request, env }) {
  try {
    sameOrigin(request);
    const user = await requireUser(env, request);
    const m = await requireMember(env, user.id);
    const b = await readBody(request);
    const d = db(env);
    const a = await d.prepare("SELECT * FROM assessments WHERE id = ? AND user_id = ?").bind(String(b.id || ""), user.id).first();
    if (!a) throw new HttpError(404, "unknown assessment");
    if (a.status !== "open") throw new HttpError(409, "already closed");
    const t = now();
    if (t > a.deadline_at + GRACE) {
      await d.prepare("UPDATE assessments SET status = 'expired' WHERE id = ?").bind(a.id).run();
      throw new HttpError(409, "time is up");
    }
    const n = JSON.parse(a.form).length;
    const answers = Array.isArray(b.answers) ? b.answers.slice(0, n) : [];
    while (answers.length < n) answers.push(null);
    const clean = answers.map((x) => (Number.isInteger(x) && x >= 0 && x < 4 ? x : null));
    const bank = await loadBank(env, request);
    const result = grade(bank, a.form, clean);
    const prev = await d.prepare("SELECT result FROM assessments WHERE user_id = ? AND status = 'done' ORDER BY submitted_at DESC LIMIT 1").bind(user.id).first();
    await d.prepare("UPDATE assessments SET status = 'done', submitted_at = ?, answers = ?, result = ? WHERE id = ? AND status = 'open'")
      .bind(t, JSON.stringify(clean), JSON.stringify(result), a.id).run();
    const codes = ["first_test"];
    if (prev && result.level >= JSON.parse(prev.result).level + 0.5) codes.push("level_up");
    const target = targetOf(m.org, m.member.department);
    if (target && cefrRank(result.cefr) >= cefrRank(target)) codes.push("target_met");
    const earned = await award(env, user.id, codes);
    return json({ ok: true, result: { ...result, at: t, leaves: a.leaves }, target, earned });
  } catch (e) { return fail(e); }
}
