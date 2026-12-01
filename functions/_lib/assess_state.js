// Shared by /api/org/me and /api/assess/*: the member's attempts and whether a new one may start.
import { db, now } from "./http.js";
import { GRACE } from "./assess.js";

// Open attempts past deadline + grace become 'expired' (they still count as an attempt: no restart to peek).
export async function expireOld(env, userId) {
  await db(env).prepare("UPDATE assessments SET status = 'expired' WHERE user_id = ? AND status = 'open' AND deadline_at + ? < ?")
    .bind(userId, GRACE, now()).run();
}

export async function assessState(env, userId, m) {
  await expireOld(env, userId);
  const { results } = await db(env).prepare(
    "SELECT id, started_at, deadline_at, submitted_at, status, leaves, result FROM assessments WHERE user_id = ? ORDER BY started_at DESC LIMIT 20")
    .bind(userId).all();
  const open = results.find((a) => a.status === "open") || null;
  const last = results.find((a) => a.status !== "open");
  const every = m.org.assess_every_days * 86400;
  const next_at = last && !m.member.retake ? last.started_at + every : null;
  return {
    open: open ? { id: open.id, deadline_at: open.deadline_at } : null,
    can_start: !!open || !next_at || next_at <= now(),
    next_at: next_at && next_at > now() ? next_at : null,
    history: results.filter((a) => a.status === "done").map((a) => ({ at: a.submitted_at, leaves: a.leaves, ...JSON.parse(a.result) })),
    expired: results.filter((a) => a.status === "expired").length,
  };
}
