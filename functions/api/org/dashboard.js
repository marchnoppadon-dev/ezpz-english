// GET /api/org/dashboard (company admin) -> { org, members: [...] }
// Per member: name/department (typed by the member or HR), masked login, latest + previous assessment summary
// (overall + 4 skills, TOEIC estimate, tab leaves), target and whether it is met, lessons, achievements, last active.
// Never: answers per question, practice scores, full email.
import { json, fail, db, now } from "../../_lib/http.js";
import { requireUser, displayName } from "../../_lib/session.js";
import { requireAdmin, targetOf, cefrRank, seatsUsed } from "../../_lib/org.js";

export async function onRequestGet({ request, env }) {
  try {
    const user = await requireUser(env, request);
    const { org } = await requireAdmin(env, user.id);
    const d = db(env);
    const { results: mem } = await d.prepare(
      `SELECT m.user_id, m.label, m.department, m.joined_at, m.retake, u.kind, u.subject
       FROM org_members m JOIN users u ON u.id = m.user_id WHERE m.org_id = ? AND m.role = 'member' ORDER BY m.department, m.label`).bind(org.id).all();
    const members = [];
    for (const m of mem) {
      const { results: as } = await d.prepare(
        "SELECT submitted_at, leaves, result FROM assessments WHERE user_id = ? AND org_id = ? AND status = 'done' ORDER BY submitted_at DESC LIMIT 2")
        .bind(m.user_id, org.id).all();
      const [latest, previous] = as.map((a) => ({ at: a.submitted_at, leaves: a.leaves, ...JSON.parse(a.result) }));
      const lp = await d.prepare("SELECT COUNT(*) AS touched, COALESCE(SUM(complete), 0) AS complete, MAX(updated_at) AS last FROM progress WHERE user_id = ? AND updated_at >= ?")
        .bind(m.user_id, m.joined_at).first();
      const { results: ach } = await d.prepare("SELECT code FROM achievements WHERE user_id = ?").bind(m.user_id).all();
      const target = targetOf(org, m.department);
      members.push({
        user_id: m.user_id, label: m.label, department: m.department, login: displayName(m), joined_at: m.joined_at, retake: !!m.retake,
        latest: latest ? { at: latest.at, level: latest.level, cefr: latest.cefr, toeic: latest.toeic, leaves: latest.leaves,
          skills: Object.fromEntries(Object.entries(latest.skills).map(([k, v]) => [k, { level: v.level, cefr: v.cefr }])) } : null,
        previous_level: previous ? previous.level : null,
        target, met: !!(target && latest && cefrRank(latest.cefr) >= cefrRank(target)),
        lessons: { touched: lp.touched, complete: lp.complete }, last_active: Math.max(lp.last || 0, latest ? latest.at : 0) || null,
        achievements: ach.map((a) => a.code),
      });
    }
    let dept = {};
    try { dept = JSON.parse(org.dept_targets || "{}"); } catch { /* keep {} */ }
    return json({
      org: { name: org.name, seats: org.seats, used: await seatsUsed(env, org.id), join_code: org.join_code, target: org.target,
        dept_targets: dept, target_due: org.target_due, assess_every_days: org.assess_every_days, expires_at: org.expires_at, now: now() },
      members,
    });
  } catch (e) { return fail(e); }
}
