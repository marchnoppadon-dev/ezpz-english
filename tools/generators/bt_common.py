"""Shared helpers for TOEIC Booster lesson files (course/toeic-booster/lessons/Bxx/), TOEIC part schema."""
import json
from collections import Counter
from pathlib import Path

CEFR = {4: "B1", 5: "B1", 6: "B2", 7: "B2", 8: "C1"}
ACC = [("UK", "US"), ("AU", "UK"), ("US", "AU"), ("CA", "UK"), ("UK", "CA"), ("US", "UK")]
MODES = {
    5: ("practice: untimed, instant feedback, adaptive order (start level 6, +1 after 2 right, -1 after a wrong)",
        "timed: 8 items, 2 min 48 s total (21 s per item, real Part 5 pace); pass 6/8"),
    2: ("practice: untimed, play up to 3 times, transcript shown after answering",
        "timed like the real Part 2: each item plays once, 5 s to answer; 8 items; pass 6/8"),
    3: ("practice: untimed; read the 3 questions, play the conversation (up to 2 times), answer, then see the transcript",
        "timed like the real Part 3: 8 s to read the questions, the conversation plays once, 8 s per question (12 s for graphic); pass 6/9"),
    4: ("practice: untimed; read the 3 questions, play the talk (up to 2 times), answer, then see the transcript",
        "timed like the real Part 4: 8 s to read the questions, the talk plays once, 8 s per question (12 s for graphic); pass 6/9"),
    6: ("practice: untimed; read the text, answer, then check", "timed: 8 items, 4 min 0 s total (30 s per item, real Part 6 pace); pass 6/8"),
    7: ("practice: untimed; read the questions first, then the documents", None),
}


def _tail(r, letters):
    key, why, notes, trick, tl = r[0], r[5], r[6], r[7], r[8]
    assert key in letters and set(notes) == set(letters) - {key}, (r[3], key)
    return {"key": key, "rationale_th": why, "distractor_notes_th": notes, "trick_th": trick, "trick_level": tl,
            "status": "draft", "pool": "course"}


def _it(iid, part, skill, qtype, domain, r):
    return {"item_id": iid, "part": part, "skill": skill, "question_type": qtype, "difficulty_level": r[1], "cefr": CEFR[r[1]],
            "domain": domain, "rule": r[2]}


def p5(prefix, domain, rows, qtype="grammar"):
    out = []
    for i, r in enumerate(rows):
        assert r[3].count("______") == 1 and len(set(r[4])) == 4, r[3]
        d = _it(f"{prefix}{i + 1:02d}", 5, "vocab" if qtype == "vocabulary" else "grammar", r[9] if len(r) > 9 else qtype, domain, r)
        d.update(stem=r[3], options=dict(zip("ABCD", r[4])))
        d.update(_tail(r, "ABCD"))
        out.append(d)
    report(prefix, out)
    return out


def p2(prefix, domain, rows):
    out = []
    for i, r in enumerate(rows):
        assert len(set(r[4])) == 3, r[3]
        d = _it(f"{prefix}{i + 1:02d}", 2, "listening", r[9] if len(r) > 9 else "indirect", domain, r)
        ap, ar = ACC[i % len(ACC)]
        d.update(prompt_text=r[3], responses=dict(zip("ABC", r[4])), accent_prompt=ap, accent_response=ar,
                 indirect_key=r[10] if len(r) > 10 else False)
        d.update(_tail(r, "ABC"))
        out.append(d)
    report(prefix, out)
    return out


def _qs(prefix, gid, part, domain, rows, extra=None):
    its = []
    for i, r in enumerate(rows):
        assert len(set(r[4])) == 4, r[3]
        d = _it(f"{prefix}{gid}-{i + 1}", part, "listening" if part in (3, 4) else "reading", r[9] if len(r) > 9 else "detail", domain, r)
        if part == 6:
            d.update(blank=r[3], options=dict(zip("ABCD", r[4])))
        else:
            d.update(question=r[3], options=dict(zip("ABCD", r[4])))
        if extra:
            d.update(extra(r))
        d.update(_tail(r, "ABCD"))
        its.append(d)
    return its


def p3(prefix, domain, convs):
    """convs: [(gid, speakers [(label, gender, accent)], script [(label, text)], graphic|None, rows)]"""
    out, flat = [], []
    for gid, spk, script, graphic, rows in convs:
        labels = {s[0] for s in spk}
        assert all(l in labels for l, _ in script), gid
        its = _qs(prefix, gid, 3, domain, rows)
        if graphic:
            cells = {c for row in graphic["rows"] for c in row}
            for it in its:
                if it["question_type"] == "graphic":
                    assert set(it["options"].values()) <= cells, (gid, it["options"])
        out.append({"conv_id": f"{prefix}{gid}", "domain": domain, "speakers": [{"label": l, "gender": g, "accent": a} for l, g, a in spk],
                    "script": [{"speaker": l, "text": t} for l, t in script], "graphic": graphic, "items": its})
        flat += its
    report(prefix, flat)
    return out


def p4(prefix, domain, talks):
    """talks: [(gid, talk_type, (gender, accent), [sentences], graphic|None, rows)]"""
    out, flat = [], []
    for gid, ttype, (g, a), script, graphic, rows in talks:
        its = _qs(prefix, gid, 4, domain, rows)
        if graphic:
            cells = {c for row in graphic["rows"] for c in row}
            for it in its:
                if it["question_type"] == "graphic":
                    assert set(it["options"].values()) <= cells, (gid, it["options"])
        out.append({"talk_id": f"{prefix}{gid}", "talk_type": ttype, "domain": domain, "speaker": {"gender": g, "accent": a},
                    "script": script, "graphic": graphic, "items": its})
        flat += its
    report(prefix, flat)
    return out


def p6(prefix, domain, texts):
    """texts: [(gid, text_type, heading, body with [1]-[4], rows)]; row[3] = blank number"""
    out, flat = [], []
    for gid, ttype, heading, body, rows in texts:
        for r in rows:
            assert f"[{r[3]}]" in body, (gid, r[3])
        its = _qs(prefix, gid, 6, domain, rows)
        out.append({"text_id": f"{prefix}{gid}", "text_type": ttype, "heading": heading, "domain": domain, "body": body, "items": its})
        flat += its
    report(prefix, flat)
    return out


def p7(prefix, domain, sets):
    """sets: [(gid, [(ptype, title, body)], rows)]; row[10] (optional) = needs_passages"""
    out, flat = [], []
    for gid, passages, rows in sets:
        its = _qs(prefix, gid, 7, domain, rows, extra=lambda r: {"needs_passages": r[10] if len(r) > 10 else [1]})
        kind = {1: "single", 2: "double", 3: "triple"}[len(passages)]
        out.append({"group_id": f"{prefix}{gid}", "passage_kind": kind, "domain": domain,
                    "passages": [{"passage_type": t, "title": ti, "body": b} for t, ti, b in passages], "items": its})
        flat += its
    report(prefix, flat)
    return out


def report(tag, its):
    print(f"{tag:12} {len(its):2} items keys {dict(sorted(Counter(i['key'] for i in its).items()))} levels {dict(sorted(Counter(i['difficulty_level'] for i in its).items()))}")


def write(root, lesson, part, sheet, video, rules, prac, mini, mini_mode=None):
    d = Path(root) / "course" / "toeic-booster" / "lessons" / lesson
    d.mkdir(parents=True, exist_ok=True)
    (d / "sheet.md").write_text(sheet.strip() + "\n", encoding="utf-8")
    (d / "video-script.md").write_text(video.strip() + "\n", encoding="utf-8")
    if rules:
        (d / "rules.json").write_text(json.dumps(rules, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    key = {5: "items", 2: "items", 3: "conversations", 4: "talks", 6: "texts", 7: "sets"}[part]
    pm, mm = MODES[part]
    for name, data, mode in (("practice", prac, pm), ("minitest", mini, mini_mode or mm)):
        s = {"set_id": f"BST-{lesson}-{name[0].upper()}", "lesson": lesson, "part": part, "version": 1, "created": "2026-11-27", "mode": mode}
        if part == 2:
            s["audio"] = {"directions": "standard_part2", "gap_after_item_sec": 5}
        if part in (3, 4):
            s["audio"] = {"start_number": 1, "gap_after_question_sec": 8, "gap_after_graphic_question_sec": 12}
        s[key] = data
        (d / f"{name}.json").write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
