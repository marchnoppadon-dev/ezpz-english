// OWNER ONLY: people who opted in to marketing (profile marketing_consent = 1), for ads audiences.
// Header: Authorization: Bearer <ADMIN_TOKEN>
// GET /api/admin/marketing?goal=toeic            -> CSV: email, goal, level, exam_month, heard_from, consent_at
// GET /api/admin/marketing?goal=toeic&format=googleads -> CSV with one "Email" column (Google Ads Customer Match upload)
// GET /api/admin/marketing?format=json           -> { count, by_goal, rows }
// Only email logins (Gmail or email link). People without consent are never listed. Withdrawn consent drops out at once.
import { json, fail, HttpError, db, isDev } from "../../_lib/http.js";
import { requireOwner } from "../../_lib/admin.js";
import { GOALS } from "../../_lib/profile.js";

const cell = (v) => { const s = String(v ?? ""); return /[",\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s; };

export async function onRequestGet({ request, env }) {
  try {
    requireOwner(env, request);
    const p = new URL(request.url).searchParams;
    const goal = p.get("goal") || "", format = p.get("format") || "csv";
    if (goal && !GOALS[goal]) throw new HttpError(400, "unknown goal");
    const { results } = await db(env).prepare(
      `SELECT u.subject AS email, p.goal, p.level, p.exam_month, p.heard_from, p.consent_at
       FROM profiles p JOIN users u ON u.id = p.user_id
       WHERE p.marketing_consent = 1 AND u.kind IN (${isDev(env, request) ? "'email', 'dev'" : "'email'"}) ${goal ? "AND p.goal = ?" : ""} ORDER BY p.consent_at`)
      .bind(...(goal ? [goal] : [])).all();
    if (format === "json") {
      const by_goal = {};
      for (const r of results) by_goal[r.goal] = (by_goal[r.goal] || 0) + 1;
      return json({ count: results.length, by_goal, rows: results });
    }
    const rows = format === "googleads" ? [["Email"], ...results.map((r) => [r.email])]
      : [["email", "goal", "level", "exam_month", "heard_from", "consent_at"], ...results.map((r) => [r.email, r.goal, r.level, r.exam_month, r.heard_from, new Date(r.consent_at * 1000).toISOString()])];
    return new Response("﻿" + rows.map((r) => r.map(cell).join(",")).join("\n") + "\n", { headers: {
      "content-type": "text/csv; charset=utf-8", "cache-control": "no-store",
      "content-disposition": `attachment; filename="ezpz-marketing-${goal || "all"}.csv"` } });
  } catch (e) { return fail(e); }
}
