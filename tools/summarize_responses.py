"""Summarize the trial Google Form responses (CSV export of the form's response sheet).

Usage: python tools/summarize_responses.py responses.csv [--out review/pilot-report.md]

The form's auto-filled column ("ข้อมูลผลทดสอบ ...") holds a code written by the pages:
  homepage placement:  ezpz1;src=pt;o=..;g=..;v=..;l=..;sd=..;ans=<item>:<r|w|s>:<seconds>,...
  lesson player:       ezpz1;src=<L03-mini|L02-practice|L01-goal|map>;[o;g;v;l];score=a/b;ans=<item>:<r|w|s>[letter],...
Report:
  - respondents, goals, rating, placement level spread, lesson scores
  - per item: answers, % right, expected % right (3PL with each respondent's own level), gap
    A big negative gap = item is harder than its author level; positive = easier. Needs ~20+ answers per item to trust.
Personal fields (name, contact) are counted, never printed.
"""
import csv
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = 1.3
b_of = lambda level: (level - 5) * 0.8


def p3(theta, level, n_opts):
    g = 0.27 if n_opts == 3 else 0.2
    return g + (1 - g) / (1 + math.exp(-A * (theta - b_of(level))))


def item_bank():
    bank = {}
    for r in json.loads((ROOT / "mockup" / "placement-items.json").read_text(encoding="utf-8")):
        bank[r["id"]] = {"level": r["level"], "n": len(r["options"]), "skill": r["skill"], "where": "placement"}
    for f in (ROOT / "course").rglob("lessons/*/*.json"):
        data = json.loads(f.read_text(encoding="utf-8"))
        for it in data.get("items", []):
            opts = it.get("options") or it.get("statements") or {}
            bank[it["item_id"]] = {"level": it["difficulty_level"], "n": len(opts), "skill": f.parent.name, "where": f.stem}
    return bank


def parse(code):
    out = {}
    for part in code.split(";")[1:]:
        if "=" in part:
            k, v = part.split("=", 1)
            out[k] = v
    out["answers"] = []
    for a in filter(None, out.get("ans", "").split(",")):
        bits = a.split(":")
        if len(bits) >= 2 and bits[1]:
            out["answers"].append((bits[0], bits[1][0], bits[2] if len(bits) > 2 else ""))
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(2)
    out_path = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else None
    rows = list(csv.DictReader(open(args[0], encoding="utf-8-sig")))
    if not rows:
        print("no responses")
        return
    cols = rows[0].keys()
    find = lambda word: next((c for c in cols if word in c), None)
    c_code, c_goal, c_rate, c_note = find("ข้อมูลผลทดสอบ"), find("เป้าหมาย"), find("ให้คะแนน"), find("ความเห็น")
    bank = item_bank()
    lines = [f"# Pilot report ({len(rows)} responses)", ""]

    goals = Counter(r.get(c_goal) or "(ไม่ระบุ)" for r in rows)
    rates = [int(r[c_rate]) for r in rows if c_rate and (r.get(c_rate) or "").isdigit()]
    lines += ["## Who answered", "", "| goal | n |", "|---|---|"] + [f"| {g} | {n} |" for g, n in goals.most_common()]
    if rates:
        lines += ["", f"Rating: average {sum(rates) / len(rates):.2f} / 5 from {len(rates)} people"]

    by_src = defaultdict(list)
    item_stats = defaultdict(lambda: {"n": 0, "right": 0, "exp": 0.0, "secs": []})
    for r in rows:
        code = (r.get(c_code) or "").strip()
        if not code.startswith("ezpz1"):
            continue
        d = parse(code)
        by_src[d.get("src", "?")].append(d)
        if "o" not in d:
            continue
        theta = b_of(float(d["o"]))
        for iid, res, sec in d["answers"]:
            it = bank.get(iid)
            if not it:
                continue
            s = item_stats[iid]
            s["n"] += 1
            s["right"] += res == "r"
            s["exp"] += p3(theta, it["level"], it["n"])
            if sec.isdigit():
                s["secs"].append(int(sec))

    lines += ["", "## Sources", "", "| page | responses | scores |", "|---|---|---|"]
    for src, ds in sorted(by_src.items()):
        scores = [d["score"] for d in ds if "score" in d]
        lines.append(f"| {src} | {len(ds)} | {', '.join(scores[:12])}{' …' if len(scores) > 12 else ''} |")
    pts = [float(d["o"]) for d in by_src.get("pt", []) if "o" in d]
    if pts:
        cefr = lambda L: "A1" if L < 1.5 else "A2" if L < 3.5 else "B1" if L < 5.5 else "B2" if L < 7.5 else "C1"
        lines += ["", "Placement levels: " + ", ".join(f"{k} {v}" for k, v in sorted(Counter(cefr(x) for x in pts).items()))]

    lines += ["", "## Items (sorted by gap; trust only rows with n ≥ 20)", "",
              "| item | where | author level | n | % right | expected % | gap | median sec |", "|---|---|---|---|---|---|---|---|"]
    table = []
    for iid, s in item_stats.items():
        it = bank[iid]
        obs, exp = s["right"] / s["n"], s["exp"] / s["n"]
        med = sorted(s["secs"])[len(s["secs"]) // 2] if s["secs"] else ""
        table.append((obs - exp, f"| {iid} | {it['where']} | {it['level']} | {s['n']} | {obs:.0%} | {exp:.0%} | {obs - exp:+.0%} | {med} |"))
    lines += [row for _, row in sorted(table)]

    notes = [r[c_note].strip() for r in rows if c_note and (r.get(c_note) or "").strip()]
    if notes:
        lines += ["", "## Comments", ""] + [f"- {n}" for n in notes]

    report = "\n".join(lines) + "\n"
    if out_path:
        out_path.write_text(report, encoding="utf-8")
        print(f"wrote {out_path}")
    else:
        print(report)


if __name__ == "__main__":
    main()
