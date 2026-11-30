"""Shared helpers for EZPZ Starter lesson files (course/toeic-starter/lessons/Sxx/)."""
import json
from collections import Counter
from pathlib import Path

CEFR = {1: "A1", 2: "A1", 3: "A2", 4: "A2"}
PRAC = "practice: untimed, instant feedback, adaptive order (start level 2, +1 after 2 right, -1 after a wrong)"
MINI_S = "timed: 8 items, 6 min 0 s total (45 s per item); pass 6/8"
PRAC_L = "practice: untimed, play up to 3 times, transcript shown after answering"
MINI_L = "timed like the real Part 2: each item plays once, 5 s to answer; 8 items; pass 6/8"
PRAC_R = "practice: untimed; read the text, answer, then check"
MINI_R = "timed: 8 items, 8 min 0 s total (1 min per item); pass 6/8"
ACC = [("US", "UK"), ("UK", "US"), ("AU", "US"), ("US", "AU"), ("CA", "UK"), ("UK", "CA")]


def _base(iid, part, skill, qtype, domain, row):
    key, lvl, rule = row[0], row[1], row[2]
    return {"item_id": iid, "part": part, "skill": skill, "question_type": qtype, "difficulty_level": lvl, "cefr": CEFR[lvl],
            "domain": domain, "rule": rule}


def _tail(row, letters):
    key, why, notes, trick, tl = row[0], row[5], row[6], row[7], row[8]
    assert key in letters and set(notes) == set(letters) - {key}, (row[3], key, notes)
    return {"key": key, "rationale_th": why, "distractor_notes_th": notes, "trick_th": trick, "trick_level": tl,
            "status": "draft", "pool": "course"}


def sentence_items(prefix, qtype, domain, rows):
    out = []
    for i, r in enumerate(rows):
        assert r[3].count("______") == 1, r[3]
        assert len(r[4]) == 4 and len(set(r[4])) == 4, r[3]
        d = _base(f"{prefix}{i + 1:02d}", 5, "grammar" if qtype != "vocabulary" else "vocab", qtype, domain, r)
        d.update(stem=r[3], options=dict(zip("ABCD", r[4])))
        d.update(_tail(r, "ABCD"))
        out.append(d)
    report(prefix, out, "ABCD")
    return out


def response_items(prefix, domain, rows):
    """Part 2 style: spoken prompt + 3 spoken responses."""
    out = []
    for i, r in enumerate(rows):
        assert len(r[4]) == 3 and len(set(r[4])) == 3, r[3]
        d = _base(f"{prefix}{i + 1:02d}", 2, "listening", r[9] if len(r) > 9 else "wh_question", domain, r)
        ap, ar = ACC[i % len(ACC)]
        d.update(prompt_text=r[3], responses=dict(zip("ABC", r[4])), accent_prompt=ap, accent_response=ar, indirect_key=False)
        d.update(_tail(r, "ABC"))
        out.append(d)
    report(prefix, out, "ABC")
    return out


def reading_sets(prefix, domain, sets):
    """sets: [(gid, ptype, title, body, rows)]; row[3] = question."""
    out, flat = [], []
    for gid, ptype, title, body, rows in sets:
        n = len(body.split())
        assert 12 <= n <= 160, (gid, n)
        its = []
        for i, r in enumerate(rows):
            assert len(r[4]) == 4 and len(set(r[4])) == 4, r[3]
            d = _base(f"{prefix}{gid}-{i + 1}", 7, "reading", r[9] if len(r) > 9 else "detail", domain, r)
            d.update(question=r[3], options=dict(zip("ABCD", r[4])), needs_passages=[1])
            d.update(_tail(r, "ABCD"))
            its.append(d)
        out.append({"group_id": f"{prefix}{gid}", "passage_kind": "single", "domain": domain,
                    "passages": [{"passage_type": ptype, "title": title, "body": body}], "items": its})
        flat += its
    report(prefix, flat, "ABCD")
    return out


def report(tag, its, letters):
    c = Counter(i["key"] for i in its)
    print(f"{tag:12} {len(its):2} items keys {dict(sorted(c.items()))} levels {dict(sorted(Counter(i['difficulty_level'] for i in its).items()))}")


def write(root, lesson, sheet, video, rules, prac, mini, kind="sentence"):
    d = Path(root) / "course" / "toeic-starter" / "lessons" / lesson
    d.mkdir(parents=True, exist_ok=True)
    (d / "sheet.md").write_text(sheet.strip() + "\n", encoding="utf-8")
    (d / "video-script.md").write_text(video.strip() + "\n", encoding="utf-8")
    if rules:
        (d / "rules.json").write_text(json.dumps(rules, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    modes = {"sentence": (PRAC, MINI_S, 5, "items"), "listening": (PRAC_L, MINI_L, 2, "items"), "reading": (PRAC_R, MINI_R, 7, "sets")}[kind]
    for name, data, mode in (("practice", prac, modes[0]), ("minitest", mini, modes[1])):
        s = {"set_id": f"STR-{lesson}-{name[0].upper()}", "lesson": lesson, "part": modes[2], "version": 1, "created": "2026-11-27", "mode": mode}
        if kind == "listening":
            s["audio"] = {"directions": "standard_part2", "gap_after_item_sec": 5}
        s[modes[3]] = data
        (d / f"{name}.json").write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
