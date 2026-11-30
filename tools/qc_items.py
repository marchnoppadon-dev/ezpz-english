"""Cross-course quality check of every item on the review page (review/review-items.json) + Club game questions.

Usage: python -X utf8 tools/qc_items.py   (run tools/export_review_data.py first)
Checks:
  DUP   near-duplicate sentence stems across sets (token Jaccard >= 0.75), flagged harder when a free test repeats a lesson item
  PAS   near-duplicate passages across sets
  OPT   duplicate options inside an item
  LONG  the key is much longer than every distractor (a test-wise giveaway)
  ECHO  the key repeats a content word from the stem that no distractor repeats (giveaway in sentence items)
  NOTE  missing rationale or missing reason for a wrong option
  KEYS  answer letters badly unbalanced inside a set (one letter > 45% of a set with 8+ items)
  BLANK blank number missing from its passage
  CLUB  Club quiz question that repeats a course stem
Writes review/qc-report.md.
"""
import json
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FREE = {"toeic-free", "gov-free", "uni-free"}
# echoes that are the point of the item (short answers like "Does she...? Yes, she does.")
ECHO_OK = {"STR-S04-P08", "UT-002-05"}
STOP = set("a an the to of in on at for and or but is are was were be been it this that with by as from i you he she we they".split())


def toks(s):
    return [w for w in re.findall(r"[a-z']+", (s or "").lower())]


def jacc(a, b):
    return len(a & b) / len(a | b) if a and b else 0


def main():
    items = json.loads((ROOT / "review" / "review-items.json").read_text(encoding="utf-8"))
    out = defaultdict(list)
    # ---- per item
    for it in items:
        opts = it.get("options") or {}
        vals = [str(v).strip().lower() for v in opts.values()]
        if len(set(vals)) != len(vals):
            out["OPT"].append(f"{it['item_id']}: {list(opts.values())}")
        key = it.get("key")
        # IELTS formats: "gap" carries the accepted answers as its one option; "match" shares one box of letters per task
        fmt = it.get("format")
        if key in opts and len(opts) >= 3 and fmt != "match":
            kl = len(str(opts[key])); others = [len(str(v)) for k, v in opts.items() if k != key]
            if kl > 25 and kl > 1.6 * max(others):
                out["LONG"].append(f"{it['item_id']}: key {kl} chars vs max other {max(others)} · \"{opts[key][:70]}\"")
        if not (it.get("rationale_th") or "").strip():
            out["NOTE"].append(f"{it['item_id']}: no rationale")
        notes = it.get("distractor_notes_th") or {}
        miss = [k for k in opts if k != key and not (notes.get(k) or "").strip()]
        if miss and fmt != "match":
            out["NOTE"].append(f"{it['item_id']}: no reason for {miss}")
        stem = str(it.get("question") or "")
        if ("______" in stem or "___" in stem) and fmt != "gap":
            st = set(toks(stem)) - STOP
            kt = set(toks(opts.get(key, ""))) - STOP
            echo = {w for w in kt & st if len(w) > 3}
            if echo and it["item_id"] not in ECHO_OK and not any(echo & (set(toks(v)) - STOP) for k, v in opts.items() if k != key):
                out["ECHO"].append(f"{it['item_id']}: key repeats {sorted(echo)} from the stem")
        if it.get("blank") is not None and it.get("passages"):
            if not any(f"[{it['blank']}]" in p.get("body", "") for p in it["passages"]):
                out["BLANK"].append(f"{it['item_id']}: [{it['blank']}] not in passage")
    # ---- key balance per set
    by_set = defaultdict(list)
    for it in items:
        if it.get("format") not in ("gap", "match"):
            by_set[it["set_id"]].append(it.get("key"))
    for sid, ks in by_set.items():
        if len(ks) >= 8:
            l, n = Counter(ks).most_common(1)[0]
            if n / len(ks) > 0.45:
                out["KEYS"].append(f"{sid}: {dict(Counter(ks))}")
    # ---- near-duplicate stems (sentence-type only; generic passage questions skipped)
    sent = []
    qfreq = Counter(str(it.get("question") or "") for it in items)
    for it in items:
        q = str(it.get("question") or "")
        if it.get("passages") or it.get("audio") and it.get("script"):
            continue
        if qfreq[q] >= 3:  # template prompt (Part 1 "Choose the statement..."): compare the options instead
            q = " ".join(str(v) for v in (it.get("options") or {}).values())
        t = set(toks(q)) - STOP
        if len(t) >= 5:
            sent.append((it, t))
    for i in range(len(sent)):
        a, ta = sent[i]
        for j in range(i + 1, len(sent)):
            b, tb = sent[j]
            if a["set_id"] == b["set_id"]:
                continue
            if len(ta & tb) < 4:
                continue
            s = jacc(ta, tb)
            if s >= 0.75:
                tag = "FREE-vs-OTHER " if (a.get("group") in FREE) != (b.get("group") in FREE) else ""
                out["DUP"].append(f"{tag}{s:.2f} {a['item_id']} ~ {b['item_id']}: \"{(a.get('question') or '')[:60]}\" | \"{(b.get('question') or '')[:60]}\"")
    # ---- near-duplicate passages
    pas = {}
    for it in items:
        for p in it.get("passages") or []:
            key = (it["set_id"], it.get("group_id"), p.get("body", "")[:40])
            pas.setdefault(key, (it, set(toks(p.get("body")))))
    pl = list(pas.values())
    for i in range(len(pl)):
        a, ta = pl[i]
        for j in range(i + 1, len(pl)):
            b, tb = pl[j]
            if a["set_id"] == b["set_id"] or len(ta) < 15:
                continue
            s = jacc(ta, tb)
            if s >= 0.6:
                out["PAS"].append(f"{s:.2f} {a['group_id']} ~ {b['group_id']}")
    # ---- Club quiz vs course stems
    js = ROOT / "club" / "prototype" / "content.js"
    try:
        club = json.loads(subprocess.run(["node", "-e", f"global.window={{}};require({json.dumps(str(js))});console.log(JSON.stringify(window.CLUB_CONTENT.quiz))"],
                                         capture_output=True, text=True, encoding="utf-8").stdout)
    except Exception:
        club = []
    for q in club:
        tq = set(toks(q["q"])) - STOP
        for it, t in sent:
            if len(tq) >= 4 and jacc(tq, t) >= 0.75:
                out["CLUB"].append(f"club \"{q['q'][:60]}\" ~ {it['item_id']}")
    # ---- report
    order = ["DUP", "PAS", "OPT", "LONG", "ECHO", "NOTE", "KEYS", "BLANK", "CLUB"]
    lines = [f"# QC report ({len(items)} items + {len(club)} Club questions)", ""]
    for k in order:
        lines.append(f"## {k} ({len(out[k])})")
        lines += [f"- {x}" for x in out[k]] or ["- none"]
        lines.append("")
    (ROOT / "review" / "qc-report.md").write_text("\n".join(lines), encoding="utf-8")
    for k in order:
        print(f"{k:6} {len(out[k])}")


if __name__ == "__main__":
    main()
