"""Shared helpers for writing UNI-ENG lesson files (course/uni-english/lessons/Uxx/)."""
import json
from collections import Counter
from pathlib import Path

L = "ABCD"
CEFR = {2: "A2", 3: "A2", 4: "B1", 5: "B1", 6: "B2"}
PRAC_S = "practice: untimed, instant feedback, adaptive order (start level 3, +1 after 2 right, -1 after a wrong)"
PRAC_G = "practice: untimed; read the text, answer, then check"


def _item(prefix, iid, section, qtype, row, extra):
    key, lvl, rule, text, opts, why, notes, trick, tlevel = row
    assert set(notes) == set(L) - {key}, (prefix, iid)
    d = {"item_id": f"{prefix}-{iid}", "section": section, "question_type": qtype, "rule": rule, "difficulty_level": lvl,
         "cefr": CEFR[lvl], "domain": "student_life", "options": dict(zip(L, opts)), "key": key, "rationale_th": why,
         "distractor_notes_th": notes, "trick_th": trick, "trick_level": tlevel, "status": "draft", "pool": "course"}
    d.update(extra(text))
    return d


def sentence_items(prefix, kind, section, qtype, rows):
    def ex(text):
        assert text.count("______") == 1, text
        return {"stem": text}
    out = [_item(prefix, f"{kind}{i + 1:02d}", section, qtype, r, ex) for i, r in enumerate(rows)]
    report(prefix + " " + kind, out)
    return out


def group_sets(prefix, kind, section, sets, blanks, qtype_of=None):
    """sets: [(gid, ptype, title, body, rows)]. blanks=True: row text is the blank number ([n] in the body);
    else row text is the question and qtype_of(rule) gives the question type."""
    out, flat = [], []
    for gid, ptype, title, body, rows in sets:
        n = len(body.split())
        assert 50 <= n <= 240, (gid, n)
        its = []
        for i, r in enumerate(rows):
            if blanks:
                assert f"[{r[3]}]" in body, (gid, r[3])
                qtype, ex = ("conversation_fill" if section == "conversation" else "text_completion"), (lambda t: {"blank": t})
            else:
                qtype, ex = qtype_of(r[2]), (lambda t: {"question": t})
            its.append(_item(prefix, f"{gid}-{i + 1}", section, qtype, r, ex))
        out.append({"group_id": f"{prefix}-{gid}", "passage_kind": "single", "passages": [{"passage_type": ptype, "title": title, "body": body}], "items": its})
        flat += its
        print("   ", gid, ptype, n, "words")
    report(prefix + " " + kind, flat)
    return out


def report(tag, its):
    print(tag, len(its), dict(sorted(Counter(i["key"] for i in its).items())), dict(sorted(Counter(i["difficulty_level"] for i in its).items())))


def write(root, lesson, rules, prac, mini, mini_mode, groups=False):
    d = Path(root) / "course" / "uni-english" / "lessons" / lesson
    d.mkdir(parents=True, exist_ok=True)
    (d / "rules.json").write_text(json.dumps(rules, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    k = "sets" if groups else "items"
    for name, data, mode in (("practice", prac, PRAC_G if groups else PRAC_S), ("minitest", mini, mini_mode)):
        s = {"set_id": f"UNI-{lesson}-{name[0].upper()}", "lesson": lesson, "version": 1, "created": "2026-11-27", "mode": mode}
        if groups:
            s["part"] = 7
        s[k] = data
        (d / f"{name}.json").write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
