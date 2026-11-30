"""Helpers for UNI-ENG A-Level lessons (U09-U14). Rows give the correct option first; the key letter cycles A-D
over the items of a practice/minitest (or is given explicitly), and options are placed so the key lands there.
row = (rule, lvl, text, correct, [w1, w2, w3], why, [n1, n2, n3], trick, tlevel[, key])"""
import json
from collections import Counter
from pathlib import Path

L = "ABCD"
CEFR = {2: "A2", 3: "A2", 4: "B1", 5: "B1", 6: "B2"}


def _place(key, correct, wrongs, wnotes):
    opts, notes, w = [], {}, 0
    for letter in L:
        if letter == key:
            opts.append(correct)
        else:
            opts.append(wrongs[w]); notes[letter] = wnotes[w]; w += 1
    return dict(zip(L, opts)), notes


class Builder:
    def __init__(self, prefix, section, qtype_of):
        self.prefix, self.section, self.qtype_of, self.n = prefix, section, qtype_of, 0

    def item(self, iid, row, kind):
        rule, lvl, text, correct, wrongs, why, wnotes, trick, tlevel = row[:9]
        self.n += 1
        key = row[9] if len(row) > 9 else L[(self.n - 1) % 4]
        assert len(wrongs) == 3 and len(wnotes) == 3, iid
        opts, notes = _place(key, correct, wrongs, wnotes)
        d = {"item_id": f"{self.prefix}-{iid}", "section": self.section, "question_type": self.qtype_of(rule, kind), "rule": rule,
             "difficulty_level": lvl, "cefr": CEFR[lvl], "domain": "student_life", "options": opts, "key": key,
             "rationale_th": why, "distractor_notes_th": notes, "trick_th": trick, "trick_level": tlevel, "status": "draft", "pool": "course"}
        if kind == "stem":
            assert text.count("______") == 1, iid
            d["stem"] = text
        elif kind == "blank":
            d["blank"] = text
        else:
            d["question"] = text
        return d

    def sentences(self, rows, tag):
        self.n = 0
        out = [self.item(f"{tag}{i:02d}", r, "stem") for i, r in enumerate(rows, 1)]
        report(f"{self.prefix} {tag}", out)
        return out

    def sets(self, sets, tag, blanks, max_words=240):
        """sets: [(gid, ptype, title, body, rows[, graphic])]"""
        self.n = 0
        out, flat = [], []
        for s in sets:
            gid, ptype, title, body, rows = s[:5]
            words = len(body.split())
            assert (15 if len(s) > 5 and s[5] else 40) <= words <= max_words, (gid, words)  # table sets: short lead-in text
            its = []
            for i, r in enumerate(rows, 1):
                if blanks:
                    assert f"[{r[2]}]" in body, (gid, r[2])
                its.append(self.item(f"{gid}-{i}", r, "blank" if blanks else "question"))
            g = {"group_id": f"{self.prefix}-{gid}", "passage_kind": "single", "passages": [{"passage_type": ptype, "title": title, "body": body}], "items": its}
            if len(s) > 5 and s[5]:
                g["graphic"] = s[5]
            out.append(g)
            flat += its
            print("   ", gid, ptype, words, "words")
        report(f"{self.prefix} {tag}", flat)
        return out


def report(tag, its):
    print(tag, len(its), dict(sorted(Counter(i["key"] for i in its).items())), dict(sorted(Counter(i["difficulty_level"] for i in its).items())))


def write(root, lesson, rules, prac, mini, mini_mode, groups):
    d = Path(root) / "course" / "uni-english" / "lessons" / lesson
    d.mkdir(parents=True, exist_ok=True)
    (d / "rules.json").write_text(json.dumps(rules, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    k = "sets" if groups else "items"
    pm = "practice: untimed; read the text, answer, then check" if groups else "practice: untimed, instant feedback, adaptive order (start level 3, +1 after 2 right, -1 after a wrong)"
    for name, data, mode in (("practice", prac, pm), ("minitest", mini, mini_mode)):
        s = {"set_id": f"UNI-{lesson}-{name[0].upper()}", "lesson": lesson, "version": 1, "created": "2026-11-27", "mode": mode}
        if groups:
            s["part"] = 7
        s[k] = data
        (d / f"{name}.json").write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
