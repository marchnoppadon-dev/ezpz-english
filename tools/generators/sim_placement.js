// Simulate the homepage placement test: same engine as mockup/home.html, simulated test-takers.
const fs = require("fs");
const html = fs.readFileSync(process.argv[2], "utf8");
const pool = JSON.parse(fs.readFileSync(process.argv[3], "utf8"));
const js = html.match(/<script>([\s\S]*)<\/script>/)[1];
// Pull the engine block (constants + estimate + pick) out of the page so the test runs the real code.
const start = js.indexOf("const PLAN =");
const end = js.indexOf("let pool = [], rs = []");
const engine = js.slice(start, end);
const pickSrc = js.slice(js.indexOf("function pick(skill)"), js.indexOf("function start()"));
const mk = new Function("pool", "rs", "used", "Math", engine + pickSrc + "return { PLAN, estimate, pick, cefrOf, toeicOf, p3, bOf, GRID };");

function run(trueLevel, seedRand) {
  const rs = [], used = new Set();
  const E = mk(pool, rs, used, Math);
  let monotonicOK = true;
  for (let n = 0; n < E.PLAN.length; n++) {
    const it = E.pick(E.PLAN[n]);
    used.add(it.id);
    const last = rs[rs.length - 1];
    if (last) {
      const remainingDir = pool.filter(c => c.skill === it.skill && !used.has(c.id) || c.id === it.id)
        .filter(c => last.result === "right" ? c.level >= last.item.level : c.level < last.item.level);
      if (remainingDir.length && (last.result === "right" ? it.level < last.item.level : it.level >= last.item.level)) monotonicOK = false;
    }
    const p = E.p3(E.bOf(trueLevel), it);
    rs.push({ item: it, result: seedRand() < p ? "right" : "wrong", w: 1 });
  }
  const est = E.estimate(rs);
  return { est, monotonicOK, E };
}

let s = 42; const rand = () => (s = (s * 16807) % 2147483647) / 2147483647;
console.log("true | mean est | MAE (levels) | within ±1 | mean TOEIC range width | rule kept");
for (const T of [2, 3, 4, 5, 6, 7, 8]) {
  let sum = 0, mae = 0, within = 0, width = 0, ok = 0, N = 400;
  for (let k = 0; k < N; k++) {
    const { est, monotonicOK, E } = run(T, rand);
    sum += est.level; mae += Math.abs(est.level - T); within += Math.abs(est.level - T) <= 1 ? 1 : 0;
    width += E.toeicOf(est.level + est.sdLevel) - E.toeicOf(est.level - est.sdLevel); ok += monotonicOK ? 1 : 0;
  }
  console.log(`  ${T}  |   ${(sum / N).toFixed(2)}   |    ${(mae / N).toFixed(2)}      |   ${Math.round(within / N * 100)}%    |       ${Math.round(width / N)}        | ${Math.round(ok / N * 100)}%`);
}
// Random clicker: answers at chance
let cl = 0, N = 400; const r2 = () => rand();
for (let k = 0; k < N; k++) {
  const rs = [], used = new Set(); const E = mk(pool, rs, used, Math);
  for (let n = 0; n < 15; n++) { const it = E.pick(E.PLAN[n]); used.add(it.id); rs.push({ item: it, result: r2() < 1 / it.options.length ? "right" : "wrong", w: 1 }); }
  cl += E.estimate(rs).level;
}
console.log(`random clicker -> mean level ${(cl / N).toFixed(2)}`);
