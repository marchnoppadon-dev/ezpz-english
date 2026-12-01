// POST /api/org/settings (company admin)
// { target?: "B1" | null, dept_targets?: { "Sales": "B2" }, target_due?: unix | null, assess_every_days?: 30-365, rotate_code?: true }
// -> { ok, join_code }
import { json, fail, readBody, sameOrigin, HttpError, db } from "../../_lib/http.js";
import { requireUser } from "../../_lib/session.js";
import { requireAdmin, isCefr, newJoinCode } from "../../_lib/org.js";

export async function onRequestPost({ request, env }) {
  try {
    sameOrigin(request);
    const user = await requireUser(env, request);
    const { org } = await requireAdmin(env, user.id);
    const b = await readBody(request);
    const d = db(env), set = [], val = [];
    if ("target" in b) {
      if (b.target !== null && !isCefr(b.target)) throw new HttpError(400, "target must be A1-C1 or null");
      set.push("target = ?"); val.push(b.target);
    }
    if ("dept_targets" in b) {
      const dt = b.dept_targets || {};
      const ok = typeof dt === "object" && !Array.isArray(dt) && Object.keys(dt).length <= 50 &&
        Object.entries(dt).every(([k, v]) => k.trim() && k.length <= 60 && isCefr(v));
      if (!ok) throw new HttpError(400, "dept_targets must map department -> A1-C1");
      set.push("dept_targets = ?"); val.push(JSON.stringify(Object.fromEntries(Object.entries(dt).map(([k, v]) => [k.trim(), v]))));
    }
    if ("target_due" in b) {
      if (b.target_due !== null && !(Number.isInteger(b.target_due) && b.target_due > 0)) throw new HttpError(400, "bad target_due");
      set.push("target_due = ?"); val.push(b.target_due);
    }
    if ("assess_every_days" in b) {
      const n = b.assess_every_days;
      if (!(Number.isInteger(n) && n >= 30 && n <= 365)) throw new HttpError(400, "assess_every_days must be 30-365");
      set.push("assess_every_days = ?"); val.push(n);
    }
    let code = org.join_code;
    if (b.rotate_code === true) { code = newJoinCode(); set.push("join_code = ?"); val.push(code); }
    if (set.length) await d.prepare(`UPDATE orgs SET ${set.join(", ")} WHERE id = ?`).bind(...val, org.id).run();
    return json({ ok: true, join_code: code });
  } catch (e) { return fail(e); }
}
