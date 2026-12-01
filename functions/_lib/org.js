// Phase 3: companies (orgs), their members, targets and achievements. Tables: db/schema.sql (PHASE 3 part).
import { db, now, HttpError } from "./http.js";
import { randomHex } from "./crypto.js";

export const CEFR = ["A1", "A2", "B1", "B2", "C1"];
export const cefrRank = (c) => CEFR.indexOf(c);
export const isCefr = (c) => CEFR.includes(c);
// Bangkok calendar day (UTC+7, no DST)
export const day = (t = now()) => new Date((t + 7 * 3600) * 1000).toISOString().slice(0, 10);

const CODE_CHARS = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"; // no 0/O/1/I
export function newJoinCode() {
  const a = crypto.getRandomValues(new Uint8Array(10));
  return [...a].map((b) => CODE_CHARS[b % CODE_CHARS.length]).join("");
}
export const newOrgId = () => "org_" + randomHex(8);

const active = (org) => org && (org.expires_at == null || org.expires_at > now());

// -> { org, member } for the user's company (active or not), or null
export async function membershipOf(env, userId) {
  const r = await db(env).prepare(
    `SELECT o.*, m.role AS m_role, m.label AS m_label, m.department AS m_department, m.consent_at AS m_consent_at,
            m.retake AS m_retake, m.joined_at AS m_joined_at
     FROM org_members m JOIN orgs o ON o.id = m.org_id WHERE m.user_id = ?`).bind(userId).first();
  if (!r) return null;
  const member = { role: r.m_role, label: r.m_label, department: r.m_department, consent_at: r.m_consent_at, retake: r.m_retake, joined_at: r.m_joined_at };
  const org = Object.fromEntries(Object.entries(r).filter(([k]) => !k.startsWith("m_")));
  return { org, member, active: active(org) };
}

// A member who consented (or an admin) of an active org.
export async function requireMember(env, userId) {
  const m = await membershipOf(env, userId);
  if (!m) throw new HttpError(403, "not in a company");
  if (!m.active) throw new HttpError(403, "company access ended");
  if (m.member.role === "member" && !m.member.consent_at) throw new HttpError(403, "consent required");
  return m;
}

export async function requireAdmin(env, userId) {
  const m = await requireMember(env, userId);
  if (m.member.role !== "admin") throw new HttpError(403, "company admin only");
  return m;
}

// Courses an active, consented company member may open (merged into /api/me entitlements).
export async function orgCourses(env, userId) {
  const m = await membershipOf(env, userId).catch(() => null);
  if (!m || !m.active || (m.member.role === "member" && !m.member.consent_at)) return [];
  try { return JSON.parse(m.org.courses); } catch { return []; }
}

export function targetOf(org, department) {
  let dt = {};
  try { dt = JSON.parse(org.dept_targets || "{}"); } catch { /* keep {} */ }
  return dt[department] || org.target || null;
}

export async function seatsUsed(env, orgId) {
  const r = await db(env).prepare("SELECT COUNT(*) AS n FROM org_members WHERE org_id = ? AND role = 'member'").bind(orgId).first();
  return r.n;
}

// ---------- achievements (earned only from data the server checked or recorded) ----------
export const ACHIEVEMENTS = {
  first_test: "ทำแบบวัดระดับครั้งแรก",
  level_up: "ระดับสูงขึ้นจากครั้งก่อน",
  target_met: "ถึงเป้าที่บริษัทตั้ง",
  lessons_5: "เรียนจบ 5 บท",
  lessons_20: "เรียนจบ 20 บท",
  lessons_50: "เรียนจบ 50 บท",
  full_mock: "ทำข้อสอบเสมือนจริงครบ 1 ชุด",
  week_5: "เรียน 5 วันใน 7 วัน",
};

export async function award(env, userId, codes) {
  const got = [];
  for (const code of codes) {
    if (!ACHIEVEMENTS[code]) continue;
    const r = await db(env).prepare("INSERT OR IGNORE INTO achievements (user_id, code, earned_at) VALUES (?, ?, ?)").bind(userId, code, now()).run();
    if (r.meta && r.meta.changes) got.push(code);
  }
  return got;
}

export async function achievementsOf(env, userId) {
  const { results } = await db(env).prepare("SELECT code, earned_at FROM achievements WHERE user_id = ? ORDER BY earned_at").bind(userId).all();
  return results.map((r) => ({ code: r.code, title: ACHIEVEMENTS[r.code] || r.code, earned_at: r.earned_at }));
}

export async function progressAchievements(env, userId) {
  const d = db(env);
  const { n } = await d.prepare("SELECT COUNT(*) AS n FROM progress WHERE user_id = ? AND complete = 1").bind(userId).first();
  const codes = [];
  if (n >= 5) codes.push("lessons_5");
  if (n >= 20) codes.push("lessons_20");
  if (n >= 50) codes.push("lessons_50");
  const mock = await d.prepare(`SELECT 1 AS x FROM progress WHERE user_id = ? AND (steps LIKE '%"mock"%' OR steps LIKE '%"kpmock%') LIMIT 1`).bind(userId).first();
  if (mock) codes.push("full_mock");
  const since = day(now() - 6 * 86400);
  const { k } = await d.prepare("SELECT COUNT(*) AS k FROM activity_days WHERE user_id = ? AND day >= ?").bind(userId, since).first();
  if (k >= 5) codes.push("week_5");
  return award(env, userId, codes);
}

export async function lessonStats(env, userId) {
  const r = await db(env).prepare("SELECT COUNT(*) AS touched, COALESCE(SUM(complete), 0) AS complete, MAX(updated_at) AS last FROM progress WHERE user_id = ?").bind(userId).first();
  return { touched: r.touched, complete: r.complete, last_active: r.last };
}
