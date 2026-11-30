"""Shared helpers for the ครูผู้ช่วย วิชาเอกอังกฤษ course (KRU-ENG) generators.

Item tuple (key-first): (rule, qtype, level, cefr, stem, [key, d1, d2, d3], rationale_th, [note1, note2, note3], trick_th, trick_level)
The key is written first; mk_set() places keys so each set uses A-D evenly (deterministic), unless keep=True on the tuple
via a 11th element "keep" (options kept in the written order, key = A... use for ordered options like numbers).
"""
import json
import random
from pathlib import Path

ROOT = Path(r"D:\ClaudeCode\ezpz-english")
LES = ROOT / "course" / "kru-english" / "lessons"   # set kr_common.LES / PREFIX / SECTIONS from another course generator
PREFIX = "KRU"
CREATED = "2026-11-28"
SECTIONS = [["grammar", "ไวยากรณ์ขั้นสูง"], ["vocabulary", "คำศัพท์และ collocation"], ["conversation", "บทสนทนาและการใช้ภาษา"],
            ["linguistics", "สัทศาสตร์และภาษาศาสตร์"], ["teaching", "วิธีสอนและการวัดผล"], ["reading", "การอ่านเชิงวิชาการ"]]
L = "ABCD"


def key_plan(n, seed):
    """n key letters, as even as possible, shuffled with a fixed seed."""
    ks = [L[i % 4] for i in range(n)]
    random.Random(seed).shuffle(ks)
    return ks


def item(item_id, section, t, key_letter, pool="course"):
    rule, qt, lvl, cefr, stem, opts, rat, notes, trick, tl = t[:10]
    keep = len(t) > 10 and t[10] == "keep"
    n = len(opts)   # 4, or 3 for True / False / Not Given (always "keep")
    assert n in (3, 4) and len(notes) == n - 1 and len(set(opts)) == n and (n == 4 or keep), item_id
    if keep:
        # options in written order; key is the one at index given by t[11] (default 0)
        ki = t[11] if len(t) > 11 else 0
        key_letter = L[ki]
        letters = {L[i]: opts[i] for i in range(n)}
        dn = {}
        others = [i for i in range(n) if i != ki]
        for j, i in enumerate(others):
            dn[L[i]] = notes[j]
    else:
        ki = L.index(key_letter)
        rest = [1, 2, 3]
        letters, dn = {}, {}
        pos = 0
        for i in range(4):
            if i == ki:
                letters[L[i]] = opts[0]
            else:
                letters[L[i]] = opts[rest[pos]]
                dn[L[i]] = notes[rest[pos] - 1]
                pos += 1
    d = {"item_id": item_id, "section": section, "question_type": qt, "rule": rule, "difficulty_level": lvl, "cefr": cefr,
         "domain": "education", "options": letters, "key": key_letter, "rationale_th": rat, "distractor_notes_th": dn,
         "trick_th": trick, "trick_level": tl, "status": "draft", "pool": pool}
    if stem is not None:
        d["stem"] = stem
    return d


def sentence_set(set_id, lesson, section, tuples, mode, seed):
    ks = key_plan(len(tuples), seed)
    tag = "P" if set_id.endswith("-P") else "M"
    items = [item(f"{PREFIX}-{lesson}-{tag}{i + 1:02d}", section if isinstance(section, str) else section[i], t, ks[i])
             for i, t in enumerate(tuples)]
    return {"set_id": set_id, "lesson": lesson, "version": 1, "created": CREATED, "mode": mode, "sections": SECTIONS,
            "items": items}


def reading_set(set_id, lesson, groups, mode, seed):
    """groups: [(passage_type, title, body, [question tuples with stem=None and question text in t[4]])]"""
    n = sum(len(g[3]) for g in groups)
    ks = key_plan(n, seed)
    tag = "P" if set_id.endswith("-P") else "M"
    sets, k = [], 0
    for gi, (ptype, title, body, qs) in enumerate(groups):
        its = []
        for t in qs:
            q = t[4]
            d = item(f"{PREFIX}-{lesson}-{tag}{k + 1:02d}", "reading", t[:4] + (None,) + t[5:], ks[k])
            d["question"] = q
            its.append(d)
            k += 1
        sets.append({"group_id": f"{PREFIX}-{lesson}-{tag}G{gi + 1:02d}", "passage_kind": "single",
                     "passages": [{"passage_type": ptype, "title": title, "body": body}], "items": its})
    return {"set_id": set_id, "lesson": lesson, "version": 1, "created": CREATED, "mode": mode, "part": 7,
            "sections": SECTIONS, "sets": sets}


def write_lesson(lesson, rules, sheet, video, practice=None, minitest=None):
    d = LES / lesson
    d.mkdir(parents=True, exist_ok=True)
    if rules:
        (d / "rules.json").write_text(json.dumps(rules, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (d / "sheet.md").write_text(sheet.strip() + "\n", encoding="utf-8")
    (d / "video-script.md").write_text(video.strip() + "\n", encoding="utf-8")
    for name, s in (("practice", practice), ("minitest", minitest)):
        if s:
            (d / f"{name}.json").write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            all_items = s.get("items", []) + [q for g in s.get("sets", []) for q in g["items"]]
            keys = [q["key"] for q in all_items]
            print(f"{lesson} {name}: {len(all_items)} items, keys {dict((x, keys.count(x)) for x in L)}")


MINI8 = "timed: 8 items, 8 min 0 s total (1 min per item, about the pace of ภาค ข วิชาเอก); pass 6/8"
PRAC = "untimed practice, explanation after each item"
