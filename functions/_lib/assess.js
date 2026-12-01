// Phase 3 placement assessment: random form from the private bank (site-private/assess/bank.json, built by
// tools/build_assessment_bank.py), served WITHOUT keys, graded here. Anti-cheat (REQUIREMENTS §12): every form is
// different, options are shuffled, the deadline is kept by the server, listening clips are served only for the
// open attempt, tab leaves are counted, one assessment per interval.
import { readPrivate } from "./content.js";
import { HttpError } from "./http.js";

export const MINUTES = 40;
export const GRACE = 120; // seconds after the deadline a submit is still accepted (slow network, auto-submit)
export const SKILLS = ["listening", "grammar", "vocab", "reading"];
export const SKILL_TH = { listening: "การฟัง", grammar: "ไวยากรณ์", vocab: "คำศัพท์", reading: "การอ่าน" };
const PLAN = [2, 3, 3, 4, 4, 5, 5, 6, 7, 8];          // target levels for 10 single items of a skill
const READING_PLAN = [3, 5, 7, 4, 6];                  // passage levels, used in order until there are READING_MIN questions
const READING_MAX = 4, READING_MIN = 9;                // questions per passage / per form

let BANK = null;
export async function loadBank(env, request) {
  if (BANK) return BANK;
  const body = await readPrivate(env, request, "assess/bank.json");
  if (!body) throw new HttpError(503, "assessment bank is not uploaded");
  const b = await new Response(body).json();
  const byId = new Map(b.items.map((it) => [it.id, it]));
  BANK = { ...b, byId };
  return BANK;
}

const rand = (n) => crypto.getRandomValues(new Uint32Array(1))[0] % n;
function shuffle(a) { for (let i = a.length - 1; i > 0; i--) { const j = rand(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; }

function pickNear(pool, level, used, seen) {
  for (let d = 0; d <= 8; d++) {
    for (const lv of d ? [level + d, level - d] : [level]) {
      const fresh = pool.filter((it) => it.level === lv && !used.has(it.id) && !seen.has(it.id));
      const any = fresh.length ? fresh : pool.filter((it) => it.level === lv && !used.has(it.id));
      if (any.length) return any[rand(any.length)];
    }
  }
  return null;
}

// seen = item ids from this user's earlier forms (avoided while the bank allows)
export function buildForm(bank, seen = new Set()) {
  const used = new Set(), form = [];
  const push = (it) => {
    used.add(it.id);
    const perm = it.skill === "listening" ? [0, 1, 2] : shuffle([...it.options.keys()]);
    form.push({ id: it.id, perm });
  };
  for (const skill of ["listening", "grammar", "vocab"]) {
    const pool = bank.items.filter((it) => it.skill === skill);
    for (const lv of PLAN) { const it = pickNear(pool, lv, used, seen); if (it) push(it); }
  }
  const groups = {};
  for (const it of bank.items) if (it.skill === "reading") (groups[it.passage] = groups[it.passage] || []).push(it);
  const passages = Object.entries(groups).map(([pid, its]) => ({ pid, its, level: its.reduce((s, x) => s + x.level, 0) / its.length }));
  const usedP = new Set();
  let nRead = 0;
  for (const lv of READING_PLAN) {
    if (nRead >= READING_MIN) break;
    let best = null;
    for (const fresh of [true, false]) {
      const cands = passages.filter((p) => !usedP.has(p.pid) && (!fresh || !p.its.some((x) => seen.has(x.id))));
      if (!cands.length) continue;
      const dist = Math.min(...cands.map((p) => Math.abs(p.level - lv)));
      const near = cands.filter((p) => Math.abs(p.level - lv) <= dist + 0.5);
      best = near[rand(near.length)];
      break;
    }
    if (!best) continue;
    usedP.add(best.pid);
    const take = shuffle([...best.its]).slice(0, READING_MAX).sort((a, b) => a.id.localeCompare(b.id));
    take.forEach(push);
    nRead += take.length;
  }
  return form;
}

// What the page gets: no ids, no keys. Audio + passages are referenced by position only.
export function serveForm(bank, a) {
  const form = JSON.parse(a.form);
  const passages = {}, pidOf = {};
  const items = form.map((f, i) => {
    const it = bank.byId.get(f.id);
    const out = { n: i + 1, skill: it.skill, q: it.q, options: f.perm.map((k) => it.options[k]) };
    if (it.audio) out.audio = `/api/assess/media/${a.id}/${i + 1}`;
    if (it.passage) {
      if (!pidOf[it.passage]) { pidOf[it.passage] = "p" + (Object.keys(pidOf).length + 1); passages[pidOf[it.passage]] = bank.passages[it.passage]; }
      out.passage = pidOf[it.passage];
    }
    return out;
  });
  return { id: a.id, deadline_at: a.deadline_at, started_at: a.started_at, now: Math.floor(Date.now() / 1000), minutes: MINUTES, items, passages };
}

// ---------- scoring: 1-parameter (Rasch) ability per skill and overall, MAP with a normal prior ----------
const B = (level) => (level - 5) * 0.9;
function theta(resp) {
  let t = 0;
  for (let k = 0; k < 30; k++) {
    let g = -t / 4, h = -1 / 4; // prior N(0, 2^2) centred on level 5
    for (const [b, x] of resp) { const p = 1 / (1 + Math.exp(-(t - b))); g += x - p; h -= p * (1 - p); }
    const step = g / h; t -= step;
    if (Math.abs(step) < 1e-6) break;
  }
  return t;
}
const levelOf = (resp) => Math.round(Math.max(1, Math.min(9, 5 + theta(resp) / 0.9)) * 10) / 10;
export const cefrOf = (L) => L < 1.5 ? "A1" : L < 3.5 ? "A2" : L < 5.5 ? "B1" : L < 7.5 ? "B2" : "C1";
const TOEIC = [[1, 100], [2, 200], [3, 300], [4, 450], [5, 550], [6, 650], [7, 785], [8, 900], [9, 970]]; // same table as the course page
export function toeicOf(L) {
  for (let i = 1; i < TOEIC.length; i++) {
    const [l1, s1] = TOEIC[i - 1], [l2, s2] = TOEIC[i];
    if (L <= l2) return Math.round((s1 + (s2 - s1) * (L - l1)) / 5) * 5;
  }
  return 970;
}

export function grade(bank, formJson, answers) {
  const form = JSON.parse(formJson);
  const all = [], per = {};
  form.forEach((f, i) => {
    const it = bank.byId.get(f.id);
    const a = answers[i];
    const ok = Number.isInteger(a) && a >= 0 && a < f.perm.length && f.perm[a] === it.key ? 1 : 0;
    const r = [B(it.level), ok];
    all.push(r);
    (per[it.skill] = per[it.skill] || []).push(r);
  });
  const skills = {};
  for (const s of SKILLS) {
    if (!per[s]) continue;
    const L = levelOf(per[s]);
    skills[s] = { level: L, cefr: cefrOf(L), correct: per[s].reduce((n, r) => n + r[1], 0), total: per[s].length };
  }
  const level = levelOf(all);
  return { level, cefr: cefrOf(level), toeic: toeicOf(level), correct: all.reduce((n, r) => n + r[1], 0), total: all.length, skills };
}
