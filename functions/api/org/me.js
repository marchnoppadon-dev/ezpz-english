// GET /api/org/me -> the logged-in employee's own view:
// { org: null } or { org: { name, role, target, target_due, assess_every_days, active }, member: { label, department, consent },
//   assess: { open, can_start, next_at, history: [...] }, achievements: [...], lessons: { touched, complete, last_active } }
import { json, fail } from "../../_lib/http.js";
import { requireUser } from "../../_lib/session.js";
import { membershipOf, targetOf, achievementsOf, lessonStats } from "../../_lib/org.js";
import { assessState } from "../../_lib/assess_state.js";

export async function onRequestGet({ request, env }) {
  try {
    const user = await requireUser(env, request);
    const m = await membershipOf(env, user.id);
    if (!m) return json({ org: null });
    const { org, member } = m;
    const out = {
      org: { name: org.name, role: member.role, target: targetOf(org, member.department), target_due: org.target_due,
        assess_every_days: org.assess_every_days, active: m.active },
      member: { label: member.label, department: member.department, consent: !!member.consent_at || member.role === "admin" },
    };
    if (member.role === "member") {
      out.assess = await assessState(env, user.id, m);
      out.achievements = await achievementsOf(env, user.id);
      out.lessons = await lessonStats(env, user.id);
    }
    return json(out);
  } catch (e) { return fail(e); }
}
