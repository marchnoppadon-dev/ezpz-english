// Local end-to-end check of the phase-2 API + static split (no real providers, no Cloudflare account).
// 1. python -X utf8 tools/build_site_phase2.py
// 2. copy .dev.vars.example to .dev.vars;  npx wrangler d1 execute ezpz --local --file db/schema.sql
// 3. python -m http.server 8797 --bind 127.0.0.1 --directory site-private      (member files for dev)
// 4. npx wrangler pages dev site --port 8788
// 5. node tools/test_phase2.mjs            (BASE=http://127.0.0.1:8788 by default)
import { createHmac } from "node:crypto";
import { readFileSync } from "node:fs";

const BASE = process.env.BASE || "http://127.0.0.1:8788";
const SECRET = (readFileSync(".dev.vars", "utf8").match(/^SESSION_SECRET=(.*)$/m) || [])[1];
const manifest = JSON.parse(readFileSync("site-private/manifest.json", "utf8"));
const grammarPrivate = JSON.parse(readFileSync("site-private/grammar.json", "utf8"));
const memberText = Object.values(grammarPrivate.content)[0].sheet?.slice?.(0, 40) || JSON.stringify(grammarPrivate).slice(200, 240);
let cookie = "", failed = 0, n = 0;

function check(name, ok, extra = "") { n++; if (!ok) failed++; console.log(`${ok ? "PASS" : "FAIL"} ${name}${extra ? " -- " + extra : ""}`); }
async function req(path, { method = "GET", body, headers = {}, jar = true } = {}) {
  const h = { ...headers };
  if (jar && cookie) h.cookie = cookie;
  if (body !== undefined) { h["content-type"] = h["content-type"] || "application/json"; h.origin = h.origin || BASE; }
  const r = await fetch(BASE + path, { method, headers: h, body: body === undefined ? undefined : typeof body === "string" ? body : JSON.stringify(body), redirect: "manual" });
  const set = r.headers.getSetCookie ? r.headers.getSetCookie() : [];
  for (const c of set) { const [kv] = c.split(";"); const [k, v] = kv.split("="); if (k === "ezpz_sid") cookie = v ? `ezpz_sid=${v}` : ""; }
  const type = r.headers.get("content-type") || "";
  const text = type.includes("audio") ? (await r.arrayBuffer(), "") : await r.text();
  let json = null; try { json = JSON.parse(text); } catch { /* not json */ }
  return { status: r.status, type, text, json, set };
}

// --- static split
const page = await req("/course/");
check("course page served with EZPZ_PHASE2", page.status === 200 && page.text.includes("window.EZPZ_PHASE2"));
check("test page still TEST_ONLY", (await req("/test/")).text.includes("window.EZPZ_TEST_ONLY = true"));
const pub = (await req("/course/grammar.json")).json;
check("free lessons public (Z01-Z04)", ["Z01", "Z02", "Z03", "Z04"].every((id) => pub.content[id]));
check("member lessons listed but not shipped", pub.phase2.member.includes("Z05") && !pub.content.Z05 && pub.lessons.some((l) => l.id === "Z05"));
const memberMedia = manifest.bundles.course.media[0];
for (const p of ["/site-private/grammar.json", "/grammar.json", "/course/bmock.json", "/course/abmock.json", "/course/mock.json", "/bmock.json",
  "/manifest.json", "/media/" + memberMedia, "/course/" + memberMedia, "/" + memberMedia]) {
  const r = await req(p);
  const leaked = r.status === 200 && (r.type.includes("json") || r.type.includes("audio") || r.text.includes(memberText));
  check(`member file not static: ${p}`, !leaked, `${r.status} ${r.type}`);
}

// --- logged out
let me = (await req("/api/me")).json;
check("/api/me logged out", me.user === null && me.dev === true && me.auth.includes("dev") && me.catalog["grammar-zero"].price === null, JSON.stringify(me));
check("content 401 when logged out", (await req("/api/content/grammar")).status === 401);
check("unknown bundle 404", (await req("/api/content/nope")).status === 404);
check("checkout 401 when logged out", (await req("/api/checkout", { method: "POST", body: { course: "grammar-zero", provider: "dev" } })).status === 401);
check("real login providers not configured -> 503", (await req("/api/auth/start", { method: "POST", body: { provider: "line" } })).status === 503);

// --- dev login
check("cross-site POST refused", (await req("/api/auth/start", { method: "POST", body: { provider: "dev", email: "a@b.co" }, headers: { origin: "https://evil.example" } })).status === 403);
const login = await req("/api/auth/start", { method: "POST", body: { provider: "dev", email: `Tester${Date.now()}@Example.com`, return_to: "/course/#z05" } });
check("dev login sets httpOnly cookie", login.status === 200 && cookie && login.set.some((c) => /HttpOnly/i.test(c) && /SameSite=Lax/i.test(c)), login.text);
me = (await req("/api/me")).json;
check("/api/me logged in (masked email)", me.user && me.user.display === "te***@example.com" && me.entitlements.length === 0, JSON.stringify(me.user));
check("content 403 without entitlement", (await req("/api/content/grammar")).status === 403);

// --- checkout
const real = await req("/api/checkout", { method: "POST", body: { course: "grammar-zero" } });
check("checkout without a payment provider refused", real.status === 404 || real.status === 503, `${real.status}`);
const buy = await req("/api/checkout", { method: "POST", body: { course: "grammar-zero", provider: "dev", return_to: "/course/#z05" } });
check("dev checkout grants the course", buy.status === 200 && buy.json.granted === true, buy.text);
me = (await req("/api/me")).json;
check("entitlement visible in /api/me", me.entitlements.includes("grammar-zero"));
const g = await req("/api/content/grammar");
check("member bundle served after purchase", g.status === 200 && g.json.content.Z05 && !g.json.content.Z01, `${g.status}`);
check("other course still 403", (await req("/api/content/course")).status === 403);
check("other course media 403", (await req("/api/content/course/" + memberMedia)).status === 403);

// --- media + mocks
await req("/api/checkout", { method: "POST", body: { course: "toeic-foundation", provider: "dev" } });
const media = await req("/api/content/course/" + memberMedia);
check("member audio served", media.status === 200 && media.type.includes("audio"), `${media.status} ${media.type}`);
check("media outside manifest 404", (await req("/api/content/grammar/" + memberMedia)).status === 404);
check("path traversal refused", (await req("/api/content/course/..%2F..%2Fwrangler.toml")).status === 404);
const mock = await req("/api/content/mock");
check("full mock served to member", mock.status === 200 && Array.isArray(mock.json.listening));
const fnd = (await req("/api/content/course")).json;
check("member JSON media paths point at /api/content", JSON.stringify(fnd).includes(`"/api/content/course/${memberMedia}"`));

// --- webhook (dev adapter: HMAC-signed)
const ev = JSON.stringify({ event_id: "evt_test_1", payment_id: "nope", status: "paid" });
check("webhook bad signature 400", (await req("/api/payment/webhook?provider=dev", { method: "POST", body: ev, headers: { "x-dev-signature": "00" }, jar: false })).status === 400);
const sig = createHmac("sha256", SECRET).update(ev).digest("hex");
check("webhook unknown payment 404", (await req("/api/payment/webhook?provider=dev", { method: "POST", body: ev, headers: { "x-dev-signature": sig }, jar: false })).status === 404);
check("webhook without provider config refused", [404, 503].includes((await req("/api/payment/webhook?provider=omise", { method: "POST", body: "{}", jar: false })).status));

// --- logout + tampering
const saved = cookie;
await req("/api/auth/logout", { method: "POST", body: {} });
check("logout clears cookie", cookie === "");
check("old session invalid after logout", (await req("/api/content/grammar", { headers: { cookie: saved }, jar: false })).status === 401);
check("tampered cookie refused", (await req("/api/content/grammar", { headers: { cookie: saved.slice(0, -2) + "00" }, jar: false })).status === 401);

console.log(`\n${n - failed}/${n} passed`);
process.exit(failed ? 1 : 0);
