// POST /api/assess/start -> the open attempt (resumed with the same deadline) or a new random form.
// 409 { next_at } when the member already took one within the company's interval (HR can allow one retake).
import { json, fail, sameOrigin, HttpError, db, now } from "../../_lib/http.js";
import { randomHex } from "../../_lib/crypto.js";
import { requireUser } from "../../_lib/session.js";
import { requireMember } from "../../_lib/org.js";
import { loadBank, buildForm, serveForm, MINUTES } from "../../_lib/assess.js";
import { assessState } from "../../_lib/assess_state.js";

export async function onRequestPost({ request, env }) {
  try {
    sameOrigin(request);
    const user = await requireUser(env, request);
    const m = await requireMember(env, user.id);
    if (m.member.role !== "member") throw new HttpError(403, "company admins do not take the assessment");
    const bank = await loadBank(env, request);
    const st = await assessState(env, user.id, m);
    const d = db(env);
    if (st.open) {
      const a = await d.prepare("SELECT * FROM assessments WHERE id = ?").bind(st.open.id).first();
      return json({ ok: true, resumed: true, ...serveForm(bank, a) });
    }
    if (!st.can_start) return json({ error: "too soon", next_at: st.next_at }, 409);
    const { results } = await d.prepare("SELECT form FROM assessments WHERE user_id = ?").bind(user.id).all();
    const seen = new Set(results.flatMap((r) => JSON.parse(r.form).map((f) => f.id)));
    const form = buildForm(bank, seen);
    const t = now();
    const a = { id: randomHex(12), form: JSON.stringify(form), started_at: t, deadline_at: t + MINUTES * 60 };
    await d.prepare("INSERT INTO assessments (id, user_id, org_id, form, started_at, deadline_at, status) VALUES (?, ?, ?, ?, ?, ?, 'open')")
      .bind(a.id, user.id, m.org.id, a.form, a.started_at, a.deadline_at).run();
    if (m.member.retake) await d.prepare("UPDATE org_members SET retake = 0 WHERE user_id = ?").bind(user.id).run();
    return json({ ok: true, resumed: false, ...serveForm(bank, a) });
  } catch (e) { return fail(e); }
}
