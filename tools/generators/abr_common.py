"""Shared bits for the Study Abroad English (ABR-ENG) generators."""
import json
import kr_common as kc
from kr_common import ROOT, item, key_plan

kc.LES = ROOT / "course" / "abroad-english" / "lessons"
kc.PREFIX = "ABR"
kc.SECTIONS = [["reading", "การอ่านวิชาการ"], ["vocabulary", "คำศัพท์วิชาการ"], ["listening", "การฟังวิชาการ"],
               ["writing", "ภาษาสำหรับเขียน"], ["speaking", "ภาษาสำหรับพูด"]]
PRAC = "untimed practice, explanation after each item"
MINI8 = "timed: 8 items, 8 min 0 s total (1 min per item); pass 6/8"
TFNG = ["True", "False", "Not Given"]


def T(rule, qt, lvl, cefr, stem, opts, rat, notes, trick, tl="narrow", *extra):
    return (rule, qt, lvl, cefr, stem, opts, rat, notes, trick, tl) + tuple(extra)


def TF(rule, lvl, cefr, statement, ki, rat, notes, trick):
    """True / False / Not Given item; ki = index of the key (0 True, 1 False, 2 Not Given); notes for the other two in order."""
    return (rule, "tfng", lvl, cefr, statement, TFNG, rat, notes, trick, "narrow", "keep", ki)


def video(code, title, minutes, rows, demo):
    head = (f"# {code} วิดีโอ: \"{title}\" (ยาวประมาณ {minutes} นาที)\n\n**รูปแบบ:** ผู้สอนพูดภาษาไทย ตัวอย่างบทความ/เลกเชอร์บนจอ\n"
            "**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก\n\n| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |\n|---|---|---|---|\n")
    body = "\n".join(f"| {a} | {b} | {c} | {d} |" for a, b, c, d in rows)
    return (head + body + "\n\n## สคริปต์ช่วงสาธิต\n\n" + demo +
            "\n\n## โน้ตการผลิต\n- ทุกข้อและทุกบทความ EZPZ เขียนขึ้นเอง เป็นแนวข้อสอบ IELTS ไม่ใช่ข้อสอบจริงของ IELTS\n")


def kp_set(set_id, sections, blocks, passages, minutes, pass_items, meta, seed, pool):
    """Sectioned test (kp_bundle format). blocks = [(sec, [tuples])]; passages = [(sec, ptype, title, body, [question tuples])]."""
    total = sum(len(t) for _, t in blocks) + sum(len(p[4]) for p in passages)
    ks = key_plan(total, seed)
    items, sets, n = [], [], 0
    for sec, tuples in blocks:
        for t in tuples:
            d = item(f"{set_id}-{n + 1:02d}", sec, t, ks[n], pool=pool)
            d["n"] = n + 1
            items.append(d)
            n += 1
    for gi, (sec, ptype, title, body, qs) in enumerate(passages):
        its = []
        for t in qs:
            d = item(f"{set_id}-{n + 1:02d}", sec, t[:4] + (None,) + t[5:], ks[n], pool=pool)
            d["question"], d["n"] = t[4], n + 1
            its.append(d)
            n += 1
        sets.append({"group_id": f"{set_id}-RD{gi + 1}", "section": sec,
                     "passages": [{"passage_type": ptype, "title": title, "body": body}], "items": its})
    s = {"set_id": set_id, "exam": "ielts_academic_style", "version": 1, "created": "2026-11-28", "minutes": minutes,
         "pass_items": pass_items, "sections": sections, "meta": meta, "items": items, "sets": sets}
    keys = [i["key"] for i in items] + [q["key"] for g in sets for q in g["items"]]
    print(set_id, total, "items, keys", {k: keys.count(k) for k in "ABCD"})
    out = ROOT / "items" / "abroad" / f"{set_id}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
