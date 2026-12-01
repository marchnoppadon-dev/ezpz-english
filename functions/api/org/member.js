// POST /api/org/member (company admin) { user_id, label?, department?, retake?: true|false, remove?: true } -> { ok }
// remove frees the seat; the company stops seeing that person (their own learning record stays with their login).
import { json, fail, readBody, sameOrigin, HttpError, db } from "../../_lib/http.js";
import { requireUser } from "../../_lib/session.js";
import { requireAdmin } from "../../_lib/org.js";

export async function onRequestPost({ request, env }) {
  try {
    sameOrigin(request);
    const user = await requireUser(env, request);
    const { org } = await requireAdmin(env, user.id);
    const b = await readBody(request);
    const d = db(env);
    const m = await d.prepare("SELECT * FROM org_members WHERE org_id = ? AND user_id = ? AND role = 'member'").bind(org.id, Number(b.user_id)).first();
    if (!m) throw new HttpError(404, "not a member of this company");
    if (b.remove === true) {
      await d.prepare("DELETE FROM org_members WHERE org_id = ? AND user_id = ?").bind(org.id, m.user_id).run();
      return json({ ok: true, removed: true });
    }
    const set = [], val = [];
    if ("label" in b) {
      const v = String(b.label || "").trim();
      if (!v || v.length > 80) throw new HttpError(400, "name required (max 80 characters)");
      set.push("label = ?"); val.push(v);
    }
    if ("department" in b) {
      const v = String(b.department || "").trim();
      if (v.length > 60) throw new HttpError(400, "department max 60 characters");
      set.push("department = ?"); val.push(v);
    }
    if ("retake" in b) { set.push("retake = ?"); val.push(b.retake ? 1 : 0); }
    if (set.length) await d.prepare(`UPDATE org_members SET ${set.join(", ")} WHERE org_id = ? AND user_id = ?`).bind(...val, org.id, m.user_id).run();
    return json({ ok: true });
  } catch (e) { return fail(e); }
}
