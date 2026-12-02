// Local end-to-end check of the PHASE 3 company features (orgs, placement assessment, dashboard, progress, achievements).
// Same setup as tools/test_phase2.mjs (build_site_phase2.py, schema applied locally, site-private served on 8797,
// `npx wrangler pages dev site --port 8788`), plus ADMIN_TOKEN in .dev.vars (see .dev.vars.example). Then:
//   node tools/test_phase3.mjs
import { readFileSync } from "node:fs";
import { buildForm, grade, serveForm } from "../functions/_lib/assess.js";

const BASE = process.env.BASE || "http://127.0.0.1:8788";
const ADMIN = (readFileSync(".dev.vars", "utf8").match(/^ADMIN_TOKEN=(.*)$/m) || [])[1];
let failed = 0, n = 0;
function check(name, ok, extra = "") { n++; if (!ok) failed++; console.log(`${ok ? "PASS" : "FAIL"} ${name}${extra ? " -- " + extra : ""}`); }

class Client {
  constructor() { this.cookie = ""; }
  async req(path, { method = "GET", body, headers = {} } = {}) {
    const h = { ...headers };
    if (this.cookie) h.cookie = this.cookie;
    if (body !== undefined) { h["content-type"] = "application/json"; h.origin = h.origin || BASE; }
    const r = await fetch(BASE + path, { method, headers: h, body: body === undefined ? undefined : JSON.stringify(body), redirect: "manual" });
    for (const c of r.headers.getSetCookie ? r.headers.getSetCookie() : []) { const [kv] = c.split(";"); const [k, v] = kv.split("="); if (k === "ezpz_sid") this.cookie = v ? `ezpz_sid=${v}` : ""; }
    const type = r.headers.get("content-type") || "";
    const text = type.includes("audio") ? (await r.arrayBuffer(), "") : await r.text();
    let json = null; try { json = JSON.parse(text); } catch { /* not json */ }
    return { status: r.status, type, text, json };
  }
  post(path, body, headers) { return this.req(path, { method: "POST", body, headers }); }
  async login(email) { const r = await this.post("/api/auth/start", { provider: "dev", email }); return r.status === 200; }
}
const stamp = Date.now();
const owner = (path, body) => fetch(BASE + path, { method: body ? "POST" : "GET", headers: { authorization: `Bearer ${ADMIN}`, "content-type": "application/json" }, body: body && JSON.stringify(body) })
  .then(async (r) => ({ status: r.status, json: await r.json().catch(() => null) }));

// ---------- unit: form building + scoring against the real bank ----------
const raw = JSON.parse(readFileSync("site-private/assess/bank.json", "utf8"));
const bank = { ...raw, byId: new Map(raw.items.map((it) => [it.id, it])) };
const form = buildForm(bank);
const bySkill = form.reduce((m, f) => { const s = bank.byId.get(f.id).skill; m[s] = (m[s] || 0) + 1; return m; }, {});
check("form: 10 listening / 10 grammar / 10 vocab / 9-12 reading", bySkill.listening === 10 && bySkill.grammar === 10 && bySkill.vocab === 10 && bySkill.reading >= 9 && bySkill.reading <= 12, JSON.stringify(bySkill));
let minRead = 99, maxRead = 0;
for (let i = 0; i < 300; i++) { const r = buildForm(bank).filter((x) => bank.byId.get(x.id).skill === "reading").length; minRead = Math.min(minRead, r); maxRead = Math.max(maxRead, r); }
check("300 random forms: 9-12 reading questions each", minRead >= 9 && maxRead <= 12, `${minRead}-${maxRead}`);
check("form: no repeated item", new Set(form.map((f) => f.id)).size === form.length);
const served = serveForm(bank, { id: "a".repeat(24), form: JSON.stringify(form), started_at: 0, deadline_at: 2400 });
const servedText = JSON.stringify(served);
check("served form has no keys and no item ids", !/"key"/.test(servedText) && !form.some((f) => servedText.includes(f.id)));
const perfect = form.map((f) => f.perm.indexOf(bank.byId.get(f.id).key));
const top = grade(bank, JSON.stringify(form), perfect), none = grade(bank, JSON.stringify(form), form.map(() => null));
check("all correct -> C1 range", top.correct === form.length && top.level >= 7.5 && top.cefr === "C1", JSON.stringify({ l: top.level, c: top.cefr }));
check("all blank -> A1/A2", none.correct === 0 && ["A1", "A2"].includes(none.cefr), `${none.level} ${none.cefr}`);
const half = grade(bank, JSON.stringify(form), form.map((f, i) => { const it = bank.byId.get(f.id); return it.level <= 4 ? perfect[i] : null; }));
check("easy items only -> between", half.level > none.level && half.level < top.level, `${half.level} ${half.cefr}`);
const seen = new Set(form.map((f) => f.id));
const second = buildForm(bank, seen);
check("second form avoids seen items", second.filter((f) => seen.has(f.id)).length <= 3, `${second.filter((f) => seen.has(f.id)).length} repeats`);

// ---------- static ----------
const anon = new Client();
const page = await anon.req("/org/");
check("/org/ page served", page.status === 200 && page.text.includes("EZPZ สำหรับองค์กร"));
for (const p of ["/assess/bank.json", "/org/bank.json", "/site-private/assess/bank.json", "/bank.json"]) {
  const r = await anon.req(p);
  check(`bank not static: ${p}`, !(r.status === 200 && r.type.includes("json")), `${r.status} ${r.type}`);
}

// ---------- owner creates a company ----------
check("admin api without token 401", (await fetch(BASE + "/api/admin/org")).status === 401);
check("admin api wrong token 401", (await fetch(BASE + "/api/admin/org", { headers: { authorization: "Bearer " + "x".repeat(40) } })).status === 401);
const hrEmail = `hr${stamp}@example.com`;
const created = await owner("/api/admin/org", { action: "create", name: `บริษัททดสอบ ${stamp}`, seats: 2, days: 365, admin: { kind: "dev", subject: hrEmail } });
check("owner creates company", created.status === 200 && /^[A-Z0-9]{10}$/.test(created.json.join_code), JSON.stringify(created.json));
const code = created.json.join_code;
check("owner lists companies", (await owner("/api/admin/org")).json.orgs.some((o) => o.id === created.json.org_id));

// ---------- employee joins ----------
const a = new Client();
await a.login(`emp${stamp}a@example.com`);
let me = (await a.req("/api/me")).json;
check("/api/me before joining: org null", me.org === null && me.entitlements.length === 0);
check("join wrong code 404", (await a.post("/api/org/join", { code: "ZZZZZZZZZZ", label: "A", consent: true })).status === 404);
check("join without consent 400", (await a.post("/api/org/join", { code, label: "สมชาย A", consent: false })).status === 400);
check("join cross-site 403", (await a.post("/api/org/join", { code, label: "A", consent: true }, { origin: "https://evil.example" })).status === 403);
check("assess before joining 403", (await a.post("/api/assess/start", {})).status === 403);
const j = await a.post("/api/org/join", { code: code.toLowerCase(), label: "สมชาย A", department: "ฝ่ายขาย", consent: true });
check("join ok (code case-insensitive)", j.status === 200, j.text);
me = (await a.req("/api/me")).json;
check("/api/me shows org + company courses", me.org && me.org.role === "member" && me.org.consent && me.entitlements.includes("all"), JSON.stringify(me.org));
check("member lessons open via company seat", (await a.req("/api/content/grammar")).status === 200);

// ---------- assessment ----------
const s1 = await a.post("/api/assess/start", {});
check("assessment starts", s1.status === 200 && s1.json.items.length >= 39 && s1.json.deadline_at - s1.json.started_at === 40 * 60, s1.text.slice(0, 200));
const f = s1.json;
check("page gets no keys", !/"key"/.test(s1.text) && f.items.every((it) => Array.isArray(it.options) && !("id" in it)));
const li = f.items.findIndex((it) => it.audio);
const clip = await a.req(f.items[li].audio);
check("listening clip served for open attempt", clip.status === 200 && clip.type.includes("audio"), `${clip.status}`);
check("clip by bad number 404", (await a.req(`/api/assess/media/${f.id}/999`)).status === 404);
const b = new Client();
await b.login(`emp${stamp}b@example.com`);
check("other user cannot fetch the clip", (await b.req(f.items[li].audio)).status === 401 || (await b.req(f.items[li].audio)).status === 404);
check("leave event counted", (await a.post("/api/assess/event", { id: f.id, type: "leave" })).json.leaves === 1);
const s2 = await a.post("/api/assess/start", {});
check("start again resumes same attempt", s2.json.id === f.id && s2.json.resumed === true && s2.json.deadline_at === f.deadline_at);
const sub = await a.post("/api/assess/submit", { id: f.id, answers: f.items.map((it) => 0) });
check("submit graded on server", sub.status === 200 && sub.json.result.skills.listening && sub.json.result.total === f.items.length && sub.json.earned.includes("first_test"), sub.text.slice(0, 300));
check("submit twice refused", (await a.post("/api/assess/submit", { id: f.id, answers: [] })).status === 409);
check("clip closed after submit", (await a.req(f.items[li].audio)).status === 404);
const again = await a.post("/api/assess/start", {});
check("next assessment only after the interval", again.status === 409 && again.json.next_at > Date.now() / 1000 + 80 * 86400, again.text);
const mine = (await a.req("/api/org/me")).json;
check("member view: history + achievements + target", mine.assess.history.length === 1 && mine.achievements.some((x) => x.code === "first_test") && !mine.assess.can_start);

// ---------- progress ----------
const pr = await a.post("/api/progress", { course: "grammar-zero", lesson: "Z05", steps: { practice: true, mini: { score: 9, pass: true } }, complete: true });
check("progress stored for company member", pr.status === 200 && pr.json.stored === true, pr.text);
check("bad lesson id refused", (await a.post("/api/progress", { course: "grammar-zero", lesson: "../x", steps: {} })).status === 400);
const outsider = new Client();
await outsider.login(`solo${stamp}@example.com`);
check("progress not stored for non-company users", (await outsider.post("/api/progress", { course: "grammar-zero", lesson: "Z05", steps: { practice: true } })).json.stored === false);

// ---------- seats ----------
check("second employee joins", (await b.post("/api/org/join", { code, label: "สมหญิง B", department: "บัญชี", consent: true })).status === 200);
const c = new Client();
await c.login(`emp${stamp}c@example.com`);
check("third employee refused: seats full", (await c.post("/api/org/join", { code, label: "C", consent: true })).status === 409);

// ---------- company admin ----------
check("employee cannot open dashboard", (await a.req("/api/org/dashboard")).status === 403);
const hr = new Client();
await hr.login(hrEmail);
check("HR /api/me role admin", (await hr.req("/api/me")).json.org.role === "admin");
check("HR cannot take the assessment", (await hr.post("/api/assess/start", {})).status === 403);
check("HR cannot join as employee", (await hr.post("/api/org/join", { code, label: "HR", consent: true })).status === 409);
let dash = (await hr.req("/api/org/dashboard")).json;
const ma = dash.members.find((m) => m.label === "สมชาย A");
check("dashboard lists members + seats", dash.org.used === 2 && dash.org.seats === 2 && dash.members.length === 2 && dash.org.join_code === code);
check("dashboard: latest result, skills, leaves, lessons", ma.latest && ma.latest.cefr && Object.keys(ma.latest.skills).length === 4 && ma.latest.leaves === 1 && ma.lessons.complete === 1, JSON.stringify(ma));
check("dashboard: no answers, no full email", !JSON.stringify(dash).includes("answers") && !JSON.stringify(dash).includes(`emp${stamp}a@`) && ma.login.includes("***"));
check("settings: bad target refused", (await hr.post("/api/org/settings", { target: "Z9" })).status === 400);
check("settings saved", (await hr.post("/api/org/settings", { target: "A2", dept_targets: { "ฝ่ายขาย": "C1" }, assess_every_days: 60 })).status === 200);
dash = (await hr.req("/api/org/dashboard")).json;
const ma2 = dash.members.find((m) => m.label === "สมชาย A"), mb2 = dash.members.find((m) => m.label === "สมหญิง B");
check("department target overrides company target", ma2.target === "C1" && mb2.target === "A2" && dash.org.assess_every_days === 60);
check("HR allows a retake", (await hr.post("/api/org/member", { user_id: ma2.user_id, retake: true })).status === 200);
const re = await a.post("/api/assess/start", {});
check("employee can retake once", re.status === 200 && re.json.id !== f.id);
check("retake flag used up", (await hr.req("/api/org/dashboard")).json.members.find((m) => m.label === "สมชาย A").retake === false);
check("HR renames a member", (await hr.post("/api/org/member", { user_id: mb2.user_id, label: "สมหญิง B (EMP-02)" })).status === 200);
check("HR cannot manage another company's member", (await hr.post("/api/org/member", { user_id: 999999, retake: true })).status === 404);
const rot = await hr.post("/api/org/settings", { rotate_code: true });
check("join code rotates", rot.status === 200 && rot.json.join_code !== code);
check("old code no longer works", (await c.post("/api/org/join", { code, label: "C", consent: true })).status === 404);

// ---------- remove ----------
check("HR removes a member", (await hr.post("/api/org/member", { user_id: mb2.user_id, remove: true })).json.removed === true);
me = (await b.req("/api/me")).json;
check("removed member loses company courses", me.org === null && !me.entitlements.includes("all"));
check("removed member content 403", (await b.req("/api/content/grammar")).status === 403);
check("seat freed: new employee joins with new code", (await c.post("/api/org/join", { code: rot.json.join_code, label: "C", consent: true })).status === 200);

// ---------- owner updates ----------
check("owner adds seats", (await owner("/api/admin/org", { action: "update", org_id: created.json.org_id, seats: 5 })).status === 200);
check("owner refuses unknown course", (await owner("/api/admin/org", { action: "update", org_id: created.json.org_id, courses: ["nope"] })).status === 400);
check("owner limits courses", (await owner("/api/admin/org", { action: "update", org_id: created.json.org_id, courses: ["grammar-zero"] })).status === 200);
me = (await a.req("/api/me")).json;
check("member now gets only that course", me.entitlements.includes("grammar-zero") && !me.entitlements.includes("all"));
check("other course closed again", (await a.req("/api/content/gov")).status === 403);

// ---------- manual sales: LINE OA chat -> one-time code (owner's choice before a payment provider) ----------
check("codes api without token 401", (await fetch(BASE + "/api/admin/codes", { method: "POST", body: "{}" })).status === 401);
check("codes: unknown course 400", (await owner("/api/admin/codes", { course: "nope" })).status === 400);
const made = await owner("/api/admin/codes", { course: "grammar-zero", count: 3, days: 30, note: `LINE order ${stamp}` });
check("owner makes 3 codes", made.status === 200 && made.json.codes.length === 3 && made.json.codes.every((x) => /^EZPZ-[A-Z2-9]{5}-[A-Z2-9]{5}$/.test(x)), JSON.stringify(made.json));
const [k1, k2, k3] = made.json.codes;
const buyer = new Client(), buyer2 = new Client();
check("redeem needs login", (await buyer.post("/api/redeem", { code: k1 })).status === 401);
const buyerEmail = `buyer${stamp}@example.com`;
await buyer.login(buyerEmail); await buyer2.login(`buyer${stamp}b@example.com`);
check("/api/me has sales info", "sales" in (await buyer.req("/api/me")).json);
check("wrong code 404", (await buyer.post("/api/redeem", { code: "EZPZ-AAAAA-AAAAA" })).status === 404);
const rd = await buyer.post("/api/redeem", { code: k1 });
const in30 = Date.now() / 1000 + 30 * 86400;
check("code opens the course for 30 days", rd.status === 200 && rd.json.course === "grammar-zero" && Math.abs(rd.json.expires_at - in30) < 120, rd.text);
check("member lessons open after redeem", (await buyer.req("/api/content/grammar")).status === 200);
check("other course still closed", (await buyer.req("/api/content/gov")).status === 403);
check("same code again by same user: fine", (await buyer.post("/api/redeem", { code: k1 })).json.already === true);
check("used code refused for another user", (await buyer2.post("/api/redeem", { code: k1 })).status === 409);
check("code works lower-case without dashes", (await buyer2.post("/api/redeem", { code: k2.toLowerCase().replace(/-/g, "") })).status === 200);
const renew = await buyer.post("/api/redeem", { code: k3 });
check("second code extends access (renewal)", renew.status === 200 && Math.abs(renew.json.expires_at - (in30 + 30 * 86400)) < 120, renew.text);
const look = await owner(`/api/admin/user?kind=dev&subject=${encodeURIComponent(buyerEmail)}`);
check("owner looks up what an account may open", look.json.exists && look.json.entitlements.some((e) => e.course_id === "grammar-zero" && e.source === "code" && e.active), JSON.stringify(look.json));
check("owner lookup of unknown account", (await owner("/api/admin/user?email=nobody-" + stamp + "@example.com")).json.exists === false);
const pre = await owner("/api/admin/user", { email: `paid${stamp}@example.com`, grant: "toeic-booster", days: 365 });
check("owner grants a course to an email before first login", pre.status === 200 && pre.json.entitlements.some((e) => e.course_id === "toeic-booster" && e.source === "manual"), JSON.stringify(pre.json));
const rv = await owner("/api/admin/user", { kind: "dev", subject: buyerEmail, revoke: "grammar-zero" });
check("owner revokes", rv.status === 200 && !rv.json.entitlements.some((e) => e.course_id === "grammar-zero"));
check("revoked course closed", (await buyer.req("/api/content/grammar")).status === 403);
const listed = await owner("/api/admin/codes?course=grammar-zero&limit=10");
check("code list shows use, never the codes", listed.json.codes.some((x) => x.redeemed_at) && !JSON.stringify(listed.json).includes(k1.slice(5)));
for (let i = 0; i < 9; i++) await buyer2.post("/api/redeem", { code: `EZPZ-BBBBB-BBBB${i}` });
check("10 wrong tries per hour -> 429", (await buyer2.post("/api/redeem", { code: "EZPZ-CCCCC-CCCCC" })).status === 429);

// ---------- orders through the LINE OA chat: member orders, admin approves on /admin/ ----------
const adminPage = await anon.req("/admin/");
check("/admin/ page served, noindex", adminPage.status === 200 && adminPage.text.includes("noindex") && adminPage.text.includes("/api/admin/orders"));
check("order needs login", (await anon.post("/api/order", { course: "gov-english" })).status === 401);
const shopper = new Client(), shopperEmail = `shop${stamp}@example.com`;
await shopper.login(shopperEmail);
check("unknown course refused", (await shopper.post("/api/order", { course: "nope" })).status === 400);
const o1 = await shopper.post("/api/order", { course: "gov-english" });
check("order made with a short number", o1.status === 200 && /^[A-Z2-9]{6}$/.test(o1.json.ref), JSON.stringify(o1.json));
check("LINE chat opens with the number typed in", o1.json.chat.startsWith("https://line.me/R/oaMessage/%40ezpz-dev/?") && decodeURIComponent(o1.json.chat).includes(o1.json.ref));
check("ordering again reuses the pending order", (await shopper.post("/api/order", { course: "gov-english" })).json.ref === o1.json.ref);
check("/api/me lists the pending order", (await shopper.req("/api/me")).json.orders.some((o) => o.ref === o1.json.ref && o.course === "gov-english"));
check("course still closed while pending", (await shopper.req("/api/content/gov")).status === 403);
check("admin list needs the token", (await fetch(BASE + "/api/admin/orders")).status === 401);
const pend = await owner("/api/admin/orders");
const myOrder = pend.json.orders.find((o) => o.ref === o1.json.ref);
check("admin sees the order with the login", myOrder && myOrder.user.subject === shopperEmail && myOrder.title && pend.json.courses.length > 0);
const ap = await owner("/api/admin/orders", { ref: o1.json.ref.toLowerCase(), action: "approve", days: 30, note: "โอน 990" });
check("admin approves", ap.status === 200 && ap.json.order.status === "approved", JSON.stringify(ap.json));
check("course opens after approval", (await shopper.req("/api/content/gov")).status === 200);
const me2 = (await shopper.req("/api/me")).json;
check("no pending order left, entitlement shown", me2.orders.length === 0 && me2.entitlements.includes("gov-english"));
check("approving twice refused", (await owner("/api/admin/orders", { ref: o1.json.ref, action: "approve" })).status === 409);
check("unknown order 404", (await owner("/api/admin/orders", { ref: "ZZZZZZ", action: "approve" })).status === 404);
const o2 = await shopper.post("/api/order", { course: "kru-english" });
check("cancel an order", (await owner("/api/admin/orders", { ref: o2.json.ref, action: "cancel" })).json.order.status === "cancelled");
check("cancelled order opens nothing", (await shopper.req("/api/content/kru-course")).status === 403);
const o3 = await shopper.post("/api/order", { course: "kru-english" });
check("new order after a cancel gets a new number", o3.status === 200 && o3.json.ref !== o2.json.ref);
const hist = await owner("/api/admin/orders?status=all");
check("history has approved and cancelled", ["approved", "cancelled"].every((st) => hist.json.orders.some((o) => o.status === st && [o1.json.ref, o2.json.ref].includes(o.ref))));
const lk = await owner(`/api/admin/user?kind=dev&subject=${encodeURIComponent(shopperEmail)}`);
check("user lookup shows orders and 30-day access", lk.json.orders.length === 3 && lk.json.entitlements.some((e) => e.course_id === "gov-english" && e.expires_at - e.granted_at === 30 * 86400));

// ---------- Google login + sign-up profile ----------
check("Google login without keys -> 503", (await buyer.post("/api/auth/start", { provider: "google" })).status === 503);
check("new user: profile null in /api/me", (await buyer.req("/api/me")).json.profile === null);
check("profile needs a goal", (await buyer.post("/api/profile", { goal: "" })).status === 400);
check("profile refuses bad month", (await buyer.post("/api/profile", { goal: "toeic", exam_month: "2026-13" })).status === 400);
const pf = await buyer.post("/api/profile", { goal: "toeic", level: "basic", exam_month: "2027-03", heard_from: "tiktok", marketing_consent: true });
check("profile saved with consent", pf.status === 200 && pf.json.profile.goal === "toeic" && pf.json.profile.marketing_consent === 1, pf.text);
check("/api/me shows profile", (await buyer.req("/api/me")).json.profile.goal === "toeic");
await buyer2.post("/api/profile", { goal: "toeic", marketing_consent: false });
check("marketing export needs owner", (await fetch(BASE + "/api/admin/marketing")).status === 401);
let mk = (await owner("/api/admin/marketing?format=json&goal=toeic")).json;
check("marketing list: only people who opted in", mk.rows.some((r) => r.email === buyerEmail) && !mk.rows.some((r) => r.email === `buyer${stamp}b@example.com`), JSON.stringify(mk.by_goal));
const ga = await fetch(BASE + "/api/admin/marketing?goal=toeic&format=googleads", { headers: { authorization: `Bearer ${ADMIN}` } });
const gaText = await ga.text();
check("Google Ads Customer Match CSV", ga.status === 200 && gaText.replace(/^﻿/, "").startsWith("Email\n") && gaText.includes(buyerEmail));
await buyer.post("/api/profile", { goal: "toeic", marketing_consent: false });
mk = (await owner("/api/admin/marketing?format=json&goal=toeic")).json;
check("withdrawn consent drops out at once", !mk.rows.some((r) => r.email === buyerEmail));
check("owner lookup shows the profile", (await owner(`/api/admin/user?kind=dev&subject=${encodeURIComponent(buyerEmail)}`)).json.profile.goal === "toeic");

console.log(`\n${n - failed}/${n} passed`);
process.exit(failed ? 1 : 0);
