"""Shared helpers for EZPZ Grammar Zero (course/grammar-zero/lessons/Zxx/).

Row format (easier to write than letter-keyed rows; the key letter rotates so answers stay balanced):
  (level, rule, stem, right, [(wrong, why_wrong), (wrong, why_wrong), (wrong, why_wrong)], why_right, trick, trick_level)
"""
import json
import random
from collections import Counter
from pathlib import Path

CEFR = {1: "A1", 2: "A1", 3: "A2", 4: "A2", 5: "B1"}
PRAC = "practice: untimed, instant feedback, adaptive order (start level 2, +1 after 2 right, -1 after a wrong)"
MINI = "timed: 8 items, 6 min 0 s total (45 s per item); pass 6/8"
S, N, M = "solve", "narrow", "meaning"


def items(prefix, qtype, rows, seed, pool="course", start=1):
    rnd = random.Random(seed)
    keys = list("ABCD") * (len(rows) // 4 + 1)
    keys = keys[:len(rows)]
    rnd.shuffle(keys)
    out = []
    for i, (row, key) in enumerate(zip(rows, keys)):
        lvl, rule, stem, right, wrongs, why, trick, tl = row
        assert stem.count("______") == 1, stem
        assert len(wrongs) == 3, stem
        opts = [w for w, _ in wrongs]
        rnd.shuffle(opts)
        letters = list("ABCD")
        ki = letters.index(key)
        opts.insert(ki, right)
        assert len(set(o.lower() for o in opts)) == 4, stem
        notes = {letters[j]: dict(wrongs)[o] for j, o in enumerate(opts) if j != ki}
        out.append({"item_id": f"{prefix}{i + start:02d}", "part": 5, "skill": "grammar", "question_type": qtype,
                    "difficulty_level": lvl, "cefr": CEFR[lvl], "domain": "daily_life", "rule": rule,
                    "stem": stem, "options": dict(zip(letters, opts)), "key": key, "rationale_th": why,
                    "distractor_notes_th": notes, "trick_th": trick, "trick_level": tl, "status": "draft", "pool": pool})
    c = Counter(i["key"] for i in out)
    print(f"{prefix:14} {len(out):2} items keys {dict(sorted(c.items()))} levels {dict(sorted(Counter(i['difficulty_level'] for i in out).items()))}")
    return out


def write(root, lesson, qtype, sheet, video, rules, prac_rows, mini_rows):
    d = Path(root) / "course" / "grammar-zero" / "lessons" / lesson
    d.mkdir(parents=True, exist_ok=True)
    assert len(prac_rows) == 14 and len(mini_rows) == 8, (lesson, len(prac_rows), len(mini_rows))
    used = {(r[2], r[3]) for r in prac_rows}
    assert not used & {(r[2], r[3]) for r in mini_rows}, lesson
    for r in prac_rows + mini_rows:
        assert r[1] in rules, (lesson, r[1])
    (d / "sheet.md").write_text(sheet.strip() + "\n", encoding="utf-8")
    (d / "video-script.md").write_text(video.strip() + "\n", encoding="utf-8")
    (d / "rules.json").write_text(json.dumps(rules, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for name, rows, mode, tag in (("practice", prac_rows, PRAC, "P"), ("minitest", mini_rows, MINI, "M")):
        its = items(f"GZ-{lesson}-{tag}", qtype, rows, seed=f"{lesson}{tag}")
        s = {"set_id": f"GZ-{lesson}-{tag}", "lesson": lesson, "part": 5, "version": 1, "created": "2026-11-30", "mode": mode, "items": its}
        (d / f"{name}.json").write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def video(lesson, title, minutes, chapters, demo):
    """Thai video script in the layout tools/export_lesson_player.py reads: title line, chapter table
    (start, end, heading, what is said, on screen), then the demo section."""
    lines = [f'# {lesson} วิดีโอ: "{title}" (ยาวประมาณ {minutes} นาที)', "",
             "**รูปแบบ:** ผู้สอนพูดภาษาไทย กระดานตาราง / ไทม์ไลน์ / ตัวต่อบล็อก",
             "**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 14 ข้อ", "",
             "| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |", "|---|---|---|---|"]
    lines += [f"| {a}–{b} | {h} | {say} | {scr} |" for a, b, h, say, scr in chapters]
    lines += ["", "## สคริปต์ช่วงสาธิต (คิดออกเสียง)", demo.strip(), ""]
    return "\n".join(lines)
