"""Flatten every item set into review/review-items.json for the review page.

Usage: python tools/export_review_data.py
Each record carries its item plus the context a reviewer needs (script, speakers, graphic, trick,
and the audio/photo paths as published beside the page). Also writes review/assets.json: the list of
{published path: source path} files the page needs, for the publish's `files` map.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tricks import trick_for  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "review" / "review-items.json"
ASSETS = ROOT / "review" / "assets.json"

ITEM_KEYS = ["item_id", "part", "skill", "question_type", "difficulty_level", "cefr", "domain", "key",
             "distractor_types", "rationale_th", "distractor_notes_th", "status", "format"]
AUDIO_SUB = {1: "items", 2: "items", 3: "conversations", 4: "talks"}


def base(it):
    return {k: it.get(k) for k in ITEM_KEYS}


def trick(it, kind=None):
    t = {"text": it["trick_th"], "level": it.get("trick_level")} if it.get("trick_th") else trick_for(it, kind)
    return {"text": t["text"], "level": t.get("level")} if t else None


# TOEIC sets, in review priority order. group = filter value on the page.
TOEIC_TESTS = [("toeic-free", "Short test", ["part1/P1-003", "part2/P2-002", "part3/P3-002", "part4/P4-002",
                                             "part5/P5-002", "part6/P6-002", "part7/P7-002"]),
               ("toeic-mock", "Full Mock", ["part1/P1-004", "part2/P2-003", "part5/P5-003"]),
               ("toeic-bmock", "Booster Full Mock", ["part1/P1-005", "part2/P2-004", "part3/P3-003", "part4/P4-003",
                                                     "part5/P5-004", "part6/P6-003", "part7/P7-003"]),
               ("toeic-trial", "Trial test", ["part1/P1-001", "part1/P1-002", "part2/P2-001", "part3/P3-001",
                                              "part4/P4-001", "part5/P5-001", "part6/P6-001", "part7/P7-001"])]


def toeic_set_records(data, group, label, assets, lesson=False):
    """One record per item of a TOEIC-format set (items/partN schema; lesson sets use the same schema)."""
    set_id, part = data["set_id"], data["part"]
    out = []
    numbered = not lesson  # lesson sets are numbered 1..n; test sets keep their exam numbers

    def audio(name):
        src = ROOT / "audio" / f"part{part}" / set_id / AUDIO_SUB[part] / f"{name}.mp3"
        assert src.exists(), src
        assets[f"audio/{name}.mp3"] = str(src.relative_to(ROOT))
        return f"audio/{name}.mp3"

    def rec(it, n, kind=None, **extra):
        r = {**base(it), "course": "toeic", "group": group, "set_id": set_id, "set_label": label, "number": n,
             "rule": it.get("rule"), "trick": trick(it, kind)}
        r.update(extra)
        return r

    if part == 1:
        n = data.get("audio", {}).get("start_number", 1) if numbered else 1
        for it in data["items"]:
            ph = it.get("photo")
            if ph:
                assert (ROOT / ph).exists(), ph
                assets[ph] = ph
            out.append(rec(it, n, question="Choose the statement that best describes the picture.",
                           options=it["statements"], photo_brief=it.get("photo_brief"), photo=ph,
                           audio=audio(it["item_id"]), speakers=[{"label": "Statements", "accent": it.get("accent")}]))
            n += 1
    elif part == 2:
        n = data.get("start_number", 7) if numbered else 1
        for it in data["items"]:
            out.append(rec(it, n, question=it["prompt_text"], options=it["responses"], audio=audio(it["item_id"]),
                           speakers=[{"label": "Q", "accent": it.get("accent_prompt")}, {"label": "A", "accent": it.get("accent_response")}],
                           indirect_key=it.get("indirect_key")))
            n += 1
    elif part == 3:
        n = data.get("audio", {}).get("start_number", 32) if numbered else 1
        for c in data["conversations"]:
            a = audio(c["conv_id"])
            for it in c["items"]:
                out.append(rec(it, n, "group", group_id=c["conv_id"], question=it["question"], options=it["options"],
                               audio=a, speakers=c["speakers"],
                               script=[{"speaker": t["speaker"], "text": t["text"]} for t in c["script"]], graphic=c.get("graphic")))
                n += 1
    elif part == 4:
        n = data.get("audio", {}).get("start_number", 71) if numbered else 1
        for t in data["talks"]:
            a = audio(t["talk_id"])
            for it in t["items"]:
                out.append(rec(it, n, "group", group_id=t["talk_id"], talk_type=t.get("talk_type"), question=it["question"],
                               options=it["options"], audio=a, speakers=[{"label": "Speaker", **t["speaker"]}],
                               script=[{"speaker": "Speaker", "text": s} for s in t["script"]], graphic=t.get("graphic")))
                n += 1
    elif part == 5:
        n = 101 if numbered else 1
        for it in data["items"]:
            out.append(rec(it, n, question=it["stem"], options=it["options"]))
            n += 1
    elif part == 6:
        n = data.get("start_number", 131) if numbered else 1
        for t in data["texts"]:
            for it in t["items"]:
                out.append(rec(it, n, "group", group_id=t["text_id"], text_type=t.get("text_type"), blank=it["blank"],
                               question=f"Blank [{it['blank']}]", options=it["options"],
                               passages=[{"title": t.get("heading", ""), "body": t["body"], "passage_type": t.get("text_type") or "text"}]))
                n += 1
    elif part == 7:
        n = data.get("start_number", 147) if numbered else 1
        for s in data["sets"]:
            for it in s["items"]:
                out.append(rec(it, n, "group", group_id=s["group_id"], passage_kind=s.get("passage_kind"),
                               needs_passages=it.get("needs_passages"), question=it["question"], options=it["options"],
                               passages=s["passages"]))
                n += 1
    else:
        raise ValueError(f"Part {part} not supported")
    return out


def toeic_records(assets):
    records = []
    for group, label, sets in TOEIC_TESTS:
        for rel in sets:
            data = json.loads((ROOT / "items" / f"{rel}.json").read_text(encoding="utf-8"))
            records += toeic_set_records(data, group, f"{data['set_id']} {label}", assets)
    for folder, course, group in (("toeic-foundation", "toeic", "toeic-lessons"), ("toeic-starter", "starter", "starter-lessons"),
                                  ("toeic-booster", "booster", "booster-lessons"),
                                  ("grammar-zero", "grammar", "grammar-lessons")):
        for les in sorted((ROOT / "course" / folder / "lessons").iterdir()):
            for name, th in (("practice", "แบบฝึก"), ("minitest", "Mini Test")):
                f = les / f"{name}.json"
                if f.exists():
                    data = json.loads(f.read_text(encoding="utf-8"))
                    recs = toeic_set_records(data, group, f"{les.name} {th}", assets, lesson=True)
                    for r in recs:
                        r["course"] = course
                    records += recs
    return records


KP_SECTIONS = {"conversation": "บทสนทนา", "grammar": "ไวยากรณ์", "vocabulary": "คำศัพท์", "reading": "การอ่าน"}
# ก.พ. and university sets, in review priority order: free tests, then mocks, then lesson practice
COURSE_TESTS = [("gov", "gov-free", "gov/KP-001", "แบบทดสอบฟรี"), ("uni", "uni-free", "uni/UT-001", "แบบทดสอบฟรี TGAT1"),
                ("uni", "uni-free", "uni/UA-002", "แบบทดสอบฟรี A-Level"),
                ("gov", "gov-mock", "gov/KP-002", "Mock"), ("gov", "gov-mock", "gov/KP-003", "Mock"),
                ("uni", "uni-mock", "uni/UT-002", "Mock TGAT1"), ("uni", "uni-mock", "uni/UA-001", "Mock A-Level"),
                ("uni", "uni-mock", "uni/UT-003", "Mock TGAT1 ชุด 2 (ระดับข้อสอบจริง)"), ("uni", "uni-mock", "uni/UA-003", "Mock A-Level ชุด 2 (ระดับข้อสอบจริง)"),
                ("starter", "starter-exit", "starter/ST-001", "แบบทดสอบจบคอร์ส"),
                ("booster", "booster-exit", "booster/BT-001", "แบบทดสอบท้ายคอร์ส"),
                ("kru", "kru-free", "kru/KR-001", "แบบวัดพื้นฐาน"), ("kru", "kru-mock", "kru/KR-002", "Mock"),
                ("job", "job-exit", "job/JR-001", "แบบทดสอบท้ายคอร์ส"),
                ("abroad", "abroad-free", "abroad/AB-001", "แบบวัดพื้นฐาน"), ("abroad", "abroad-mock", "abroad/AB-002", "Mock"),
                ("abroad", "abroad-mock", "abroad/AB-003", "Full Mock แนว IELTS"), ("grammar", "grammar-exit", "grammar/GZ-001", "แบบทดสอบจบคอร์ส")]
COURSE_LESSONS = [("gov", "gov-english"), ("uni", "uni-english"), ("kru", "kru-english"), ("job", "job-english"),
                  ("abroad", "abroad-english")]


def course_set_records(course, group, label, s):
    """One record per item of a ก.พ. / university set (sentence items in "items", passage groups in "sets")."""
    sections = dict(s.get("sections") or []) or KP_SECTIONS
    out, n = [], 1

    def rec(it, g=None):
        nonlocal n
        r = {**base(it), "course": course, "group": group, "set_id": s["set_id"], "set_label": label,
             "number": it.get("n", n), "section_label": sections.get(it.get("section"), it.get("section")),
             "options": it.get("options"), "rule": it.get("rule"), "trick": trick(it, "group" if g else None)}
        if it.get("format") == "gap":  # IELTS typed answer: show the accepted answers as the single "option"
            r.update(options={"A": " / ".join(it["answers"]) + (f"  (กับดัก: {it['trap_th']})" if it.get("trap_th") else "")}, key="A")
        if it.get("stem"):
            r["question"] = it["stem"]
        elif it.get("blank") is not None:
            r["question"], r["blank"] = f"Blank [{it['blank']}]", it["blank"]
        else:
            r["question"] = it.get("question") or ""
        if g:
            r.update(group_id=g["group_id"], passage_kind=g.get("passage_kind") or g.get("section"),
                     passages=[{"title": p.get("title", ""), "body": p["body"], "passage_type": p.get("passage_type") or "text"}
                               for p in g["passages"]], graphic=g.get("graphic"))
        n += 1
        return r

    out += [rec(it) for it in s.get("items", [])]
    # Listening lessons (talks / conversations): reviewed from the transcript, no audio on the review page
    heard = [{"group_id": g["talk_id"], "passage_kind": "lecture / talk",
              "passages": [{"title": "Transcript", "passage_type": "transcript", "body": "\n".join(g["script"])}], "items": g["items"]}
             for g in s.get("talks", [])]
    heard += [{"group_id": g["conv_id"], "passage_kind": "conversation",
               "passages": [{"title": "Transcript", "passage_type": "transcript",
                             "body": "\n".join(f"{ln['speaker']}: {ln['text']}" for ln in g["script"])}], "items": g["items"]}
              for g in s.get("conversations", [])]
    for g in s.get("sets", []) + heard:
        out += [rec(it, g) for it in g["items"]]
    out.sort(key=lambda r: r["number"])
    return out


def course_records():
    records = []
    for course, group, rel, label in COURSE_TESTS:
        if not (ROOT / "items" / f"{rel}.json").exists():  # a mock still being written
            continue
        s = json.loads((ROOT / "items" / f"{rel}.json").read_text(encoding="utf-8"))
        records += course_set_records(course, group, f"{s['set_id']} {label}", s)
    for course, folder in COURSE_LESSONS:
        for les in sorted((ROOT / "course" / folder / "lessons").iterdir()):
            for name, th in (("practice", "แบบฝึก"), ("minitest", "Mini Test")):
                f = les / f"{name}.json"
                if f.exists():
                    s = json.loads(f.read_text(encoding="utf-8"))
                    records += course_set_records(course, f"{course}-lessons", f"{les.name} {th}", s)
    return records


def main():
    assets = {}
    records = toeic_records(assets) + course_records()
    ids = [r["item_id"] for r in records]
    dup = {i for i in ids if ids.count(i) > 1}
    assert not dup, f"duplicate item_id: {sorted(dup)[:5]}"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in records) + "\n]\n", encoding="utf-8")
    ASSETS.write_text(json.dumps(dict(sorted(assets.items())), indent=1), encoding="utf-8")
    print(f"{len(records)} items -> {OUT}; {len(assets)} asset files -> {ASSETS}")


if __name__ == "__main__":
    main()
