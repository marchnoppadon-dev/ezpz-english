"""Bundle the TOEIC Foundation course for the lesson player page (player/).

Usage: python tools/export_lesson_player.py   (needs: pip install markdown)
Writes:
  player/course.json          syllabus + content of every built lesson (sheet HTML, video chapters, items)
  player/photos/<id>.jpg      photos used by built lessons
  player/audio/<id>.mp3       item audio (Part 1 practice tracks) and drill audio (+ _slow)
A lesson counts as built when course/toeic-foundation/lessons/<id>/ has a sheet.md.
"""
import json
import re
import shutil
from pathlib import Path

import markdown

from tricks import trick_for

ROOT = Path(__file__).resolve().parent.parent
COURSE = ROOT / "course" / "toeic-foundation"
GOV = ROOT / "course" / "gov-english"
UNI = ROOT / "course" / "uni-english"
STARTER = ROOT / "course" / "toeic-starter"
BOOSTER = ROOT / "course" / "toeic-booster"
GRAMMAR = ROOT / "course" / "grammar-zero"
KRU = ROOT / "course" / "kru-english"
JOB = ROOT / "course" / "job-english"
ABR = ROOT / "course" / "abroad-english"
OUT = ROOT / "player"


def md_html(text):
    text = re.sub(r"^- \[ \] ", "- ☐ ", text, flags=re.M)
    return markdown.markdown(text, extensions=["tables", "fenced_code"])  # ``` blocks: Grammar Zero timelines


def video_parts(path):
    text = path.read_text(encoding="utf-8")
    title = re.search(r'^# .*?"(.+?)".*?(\d+) นาที', text, re.M)
    chapters = []
    for row in re.findall(r"^\| (\d+:\d\d)[–-](\d+:\d\d) \| (.+?) \| (.+?) \| (.+?) \|$", text, re.M):
        chapters.append({"start": row[0], "end": row[1], "title": row[2],
                         "say": md_html(row[3]).removeprefix("<p>").removesuffix("</p>"), "screen": row[4]})
    demo = ""
    m = re.search(r"^## สคริปต์ช่วงสาธิต.*?(?=^## โน้ตการผลิต|\Z)", text, re.M | re.S)
    if m:
        demo = md_html(m.group(0).split("\n", 1)[1])
    return {"title": title.group(1) if title else "", "minutes": int(title.group(2)) if title else None,
            "chapters": chapters, "demo_html": demo}


def trick(it, kind=None):
    """Exam shortcut shown under the answer explanation (tools/tricks.py)."""
    t = trick_for(it, kind)
    return {"level": t["level"], "text": t["text"]} if t else None


def item_record(it, set_dir, assets):
    rec = {"id": it["item_id"], "level": it["difficulty_level"], "why": it["rationale_th"],
           "notes": it.get("distractor_notes_th", {}), "rule": it.get("rule"), "trick": trick(it)}
    if it.get("part") == 1:
        letters = list(it["statements"])
        assets["photos"].add(it["photo"])
        src = ROOT / "audio" / "part1" / set_dir / "items" / f"{it['item_id']}.mp3"
        assets["audio"].append((src, f"{it['item_id']}.mp3"))
        rec.update(kind="photo", photo=it["photo"], audio=f"audio/{it['item_id']}.mp3", letters=letters,
                   options=[it["statements"][l] for l in letters], key=letters.index(it["key"]))
    elif it.get("part") == 2:
        letters = list(it["responses"])
        src = ROOT / "audio" / "part2" / set_dir / "items" / f"{it['item_id']}.mp3"
        assets["audio"].append((src, f"{it['item_id']}.mp3"))
        rec.update(kind="response", audio=f"audio/{it['item_id']}.mp3", prompt=it["prompt_text"], letters=letters,
                   options=[it["responses"][l] for l in letters], key=letters.index(it["key"]))
    else:
        letters = list(it["options"])
        rec.update(kind="sentence", stem=it["stem"], letters=letters,
                   options=[it["options"][l] for l in letters], key=letters.index(it["key"]))
    return rec


def conv_record(cv, set_dir, assets):
    """Question group (kind "conv"): a Part 3 conversation, a Part 4 talk (both with one audio track)
    or a Part 6 text (passage with [1]-[4] blanks, no audio), plus its printed questions."""
    if "conv_id" in cv:
        cid, sub, speakers = cv["conv_id"], ("part3", "conversations"), len(cv["speakers"])
        script = [[ln["speaker"], ln["text"]] for ln in cv["script"]]
    elif "talk_id" in cv:
        cid, sub, speakers = cv["talk_id"], ("part4", "talks"), 1
        script = [["Speaker", ln] for ln in cv["script"]]
    else:  # Part 6 text (text_id) or Part 7 set (group_id)
        cid, sub, speakers, script = cv.get("text_id") or cv["group_id"], None, 0, None
    rec = {"id": cid, "speakers": speakers, "script": script, "graphic": cv.get("graphic"), "audio": None}
    if sub:
        assets["audio"].append((ROOT / "audio" / sub[0] / set_dir / sub[1] / f"{cid}.mp3", f"{cid}.mp3"))
        rec["audio"] = f"audio/{cid}.mp3"
        rec["talk_type"] = cv.get("talk_type")
    elif "passages" in cv:
        rec["passages"] = [{"type": p.get("passage_type"), "title": p.get("title", ""), "body": p["body"]} for p in cv["passages"]]
    else:
        rec["passages"] = [{"type": cv.get("text_type"), "title": cv.get("heading", ""), "body": cv["body"]}]
    qs = []
    for it in cv["items"]:
        letters = list(it["options"])
        qs.append({"id": it["item_id"], "level": it["difficulty_level"], "why": it["rationale_th"],
                   "notes": it.get("distractor_notes_th", {}), "rule": it.get("rule"), "kind": "conv", "conv": cid,
                   "trick": trick(it, "group"),
                   "question": it.get("question"), "blank": it.get("blank"),
                   "graphic": it["question_type"] == "graphic", "letters": letters,
                   "options": [it["options"][l] for l in letters], "key": letters.index(it["key"])})
    rec["qs"] = qs
    return rec


# L24 Full Mock. Parts 1, 2 and 5 use sets written for the mock (the *-001 ones are in the placement pool);
# Parts 3, 4, 6 and 7 use the trial *-001 sets, which nothing else uses.
MOCK_SETS = ["part1/P1-004", "part2/P2-003", "part3/P3-001", "part4/P4-001", "part5/P5-003", "part6/P6-001", "part7/P7-001"]
# Free 40-item short test (page route #short, linked from the homepage). New items, not used anywhere else.
BOOSTER_MOCK_SETS = ["part1/P1-005", "part2/P2-004", "part3/P3-003", "part4/P4-003", "part5/P5-004", "part6/P6-003", "part7/P7-003"]
BOOSTER_PART_LESSONS = {1: [], 2: ["B02", "B13"], 3: ["B04", "B10"], 4: ["B06", "B15"], 5: ["B03", "B05", "B09", "B12"], 6: ["B07"],
                        7: ["B08", "B11", "B14"]}
SHORT_SETS = ["part1/P1-003", "part2/P2-002", "part3/P3-002", "part4/P4-002", "part5/P5-002", "part6/P6-002", "part7/P7-002"]


# Free tests ship without explanations: the page has no server, so anything in the JSON is readable by anyone.
# Learners see their score and section/Part breakdown only; the explained answer key is for the paid course.
# Set FREE_TESTS_EXPLAINED = True only once the tests are served from behind a login.
FREE_TESTS_EXPLAINED = False
EXPLANATION_FIELDS = ("why", "notes", "trick", "rule")


def strip_explanations(o):
    if isinstance(o, dict):
        if "options" in o and "key" in o:
            for k in EXPLANATION_FIELDS:
                o.pop(k, None)
        for v in o.values():
            strip_explanations(v)
    elif isinstance(o, list):
        for v in o:
            strip_explanations(v)
    return o


def export_mock(assets, sets=MOCK_SETS, name="mock", prefix="MOCK", reading_minutes=75, reading_tip=None, explained=True):
    """A full-format test -> player/<name>.json. L24 Full Mock uses the 200-item trial test; the short test
    uses SHORT_SETS. Listening uses each Part's continuous exam track (copied as audio/<prefix>-P<n>.mp3);
    per-item and per-conversation clips are not shipped.
    explained: the course Full Mocks (mock, bmock) keep explanations: members get the detailed answer key
    (REQUIREMENTS: สมาชิก = เฉลยละเอียด). tools/build_site.py strips mock.json for the free page, and phase 2 serves
    mock/bmock only from site-private/. The free short test is exported with explained=False."""
    scratch = {"photos": set(), "audio": []}  # item/conversation clips land here and are dropped
    out, n = {"listening": [], "reading": []}, 1
    for rel in sets:
        s = json.loads((ROOT / "items" / f"{rel}.json").read_text(encoding="utf-8"))
        part, sid = s["part"], s["set_id"]
        sec = {"part": part}
        groups = s.get("conversations") or s.get("talks") or s.get("texts") or s.get("sets")
        if groups:
            sec["convs"] = [conv_record(g, sid, scratch) for g in groups]
            for g in sec["convs"]:
                g["audio"] = None  # the exam track carries the audio
                for q in g["qs"]:
                    q["n"] = n; n += 1
        else:
            sec["items"] = [item_record(it, sid, scratch) for it in s["items"]]
            for it in sec["items"]:
                it["n"] = n; n += 1
                it.pop("audio", None)  # Part 1/2 text stays for the review; the test screen shows letters only
        if part <= 4:
            man = json.loads((ROOT / "audio" / rel / "manifest.json").read_text(encoding="utf-8"))
            assets["audio"].append((ROOT / "audio" / rel / man["exam_file"], f"{prefix}-P{part}.mp3"))
            sec["audio"], sec["duration"] = f"audio/{prefix}-P{part}.mp3", round(man["exam_duration_sec"])
            out["listening"].append(sec)
        else:
            out["reading"].append(sec)
    assets["photos"] |= scratch["photos"]
    out["reading_seconds"] = reading_minutes * 60
    if reading_tip:
        out["reading_tip"] = reading_tip
    out["total"] = n - 1
    if not (explained or FREE_TESTS_EXPLAINED):
        strip_explanations(out)
    (OUT / f"{name}.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    return {"file": f"{name}.json", "items": n - 1,
            "listening_minutes": round(sum(x["duration"] for x in out["listening"]) / 60)}


def export_ielts_mock(assets, rel, name, prefix, title):
    """IELTS-style mock (items/<rel>.json with "ielts" layout) -> player/<name>.json, same screens as the TOEIC Full
    Mock (viewMock) with style "ielts": listening sections are parts 1-4 (one continuous track each, built by
    tools/build_audio_ielts.py), reading passages are parts 5-7; results show an estimated band."""
    s = json.loads((ROOT / "items" / f"{rel}.json").read_text(encoding="utf-8"))
    sid, lay = s["set_id"], s["ielts"]
    groups = {g["conv_id"]: g for g in s.get("conversations", [])} | {g["talk_id"]: g for g in s.get("talks", [])} \
        | {g["group_id"]: g for g in s.get("sets", [])}
    man = json.loads((ROOT / "audio" / "ielts" / sid / "manifest.json").read_text(encoding="utf-8"))
    dur = {x["part"]: x for x in man["sections"]}

    def rec(it, gid):
        # fmt: gap (typed answer, any of "answers" counts), match (letter from the task's shared box), mc / tfng / ynng
        fmt = it.get("format", "mc")
        r = {"id": it["item_id"], "n": it["n"], "kind": "conv", "fmt": fmt, "level": it["difficulty_level"], "qtype": it["question_type"],
             "why": it["rationale_th"], "notes": it.get("distractor_notes_th", {}), "rule": None,
             "trick": trick(it, "group"), "conv": gid, "question": it["question"], "blank": None, "graphic": False}
        if fmt == "gap":
            return {**r, "letters": [], "options": [], "key": None, "answers": it["answers"], "trap": it.get("trap_th"), "head": it.get("note_head")}
        letters = list(it["options"])
        return {**r, "letters": letters, "options": [it["options"][l] for l in letters], "key": letters.index(it["key"])}

    def grp(gid):
        g = groups[gid]
        r = {"id": gid, "speakers": len(g.get("speakers") or [1]) if "script" in g else 0, "script": None, "graphic": None,
             "audio": None, "qs": [rec(q, gid) for q in g["items"]]}
        if g.get("tasks"):
            r["tasks"] = g["tasks"]
        if g.get("passages"):
            r["passages"] = [{"type": p["passage_type"], "title": p.get("title", ""), "body": p["body"]} for p in g["passages"]]
        return r

    out = {"style": "ielts", "listening": [], "reading": []}
    for sec in lay["listening"]:
        p = sec["part"]
        assets["audio"].append((ROOT / "audio" / "ielts" / sid / dur[p]["file"], f"{prefix}-S{p}.mp3"))
        out["listening"].append({"part": p, "label": sec["label"], "tip": sec["tip"], "audio": f"audio/{prefix}-S{p}.mp3",
                                 "duration": round(dur[p]["duration_sec"]), "convs": [grp(g) for g in sec["groups"]]})
    for sec in lay["reading"]:
        out["reading"].append({"part": sec["part"], "label": sec["label"], "convs": [grp(g) for g in sec["groups"]]})
    out["reading_seconds"] = lay["reading_minutes"] * 60
    out["reading_tip"] = "งบเวลา " + ", ".join(f"{x['label']} {x['advice_min']} นาที" for x in lay["reading"])
    out["total"] = sum(len(g["qs"]) for x in out["listening"] + out["reading"] for g in x["convs"])
    assert out["total"] == 80, out["total"]
    (OUT / f"{name}.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    return {"file": f"{name}.json", "items": out["total"], "title": title, "style": "ielts",
            "listening_minutes": round(sum(x["duration"] for x in out["listening"]) / 60),
            "part_lessons": {x["part"]: x["lessons"] for x in lay["listening"] + lay["reading"]}}


KP_SECTIONS = [("conversation", "บทสนทนา"), ("grammar", "ไวยากรณ์"), ("vocabulary", "คำศัพท์"), ("reading", "การอ่าน")]


def export_kp(set_rel="gov/KP-001", name="kp.json"):
    """A free sectioned test -> player/<name>. Text only, no assets. #kp = ก.พ. (KP-001), #tgat = TGAT1 short (UT-001)."""
    out = kp_bundle(set_rel)
    if not FREE_TESTS_EXPLAINED:
        strip_explanations(out)
    (OUT / name).write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")


def kp_bundle(set_rel):
    """A sectioned test (items/<set_rel>.json) in the page's KP format: tabs per section, one timer.
    Sections come from the set's "sections" ([id, Thai title]) or the 4 ก.พ. sections. A section with passage
    sets in "sets" becomes passage groups; questions in a set use "question" or a numbered "blank" ([n] in the text).
    "meta" (optional) tells the page how to score and word the results (e.g. TGAT1: score out of 100, national mean).
    Used by the free tests (#kp, #tgat; explanations stripped) and the G12 course mocks (explanations kept)."""
    s = json.loads((ROOT / "items" / f"{set_rel}.json").read_text(encoding="utf-8"))

    def rec(it, kind, conv=None):
        letters = list(it["options"])
        r = {"id": it["item_id"], "n": it["n"], "kind": kind, "level": it["difficulty_level"], "qtype": it["question_type"],
             "why": it["rationale_th"], "notes": it.get("distractor_notes_th", {}), "rule": None, "letters": letters,
             "trick": trick(it, "group" if kind == "conv" else None),
             "options": [it["options"][l] for l in letters], "key": letters.index(it["key"])}
        if kind == "sentence":
            r["stem"] = it["stem"]
        else:
            r.update(conv=conv, question=it.get("question"), blank=it.get("blank"), graphic=False)
        return r

    secs = []
    for sid, th in s.get("sections") or KP_SECTIONS:
        sec = {"id": sid, "title": th}
        groups = [g for g in s.get("sets", []) if g.get("section", "reading") == sid]
        if groups:
            sec["convs"] = [{"id": g["group_id"], "speakers": 0, "script": None, "graphic": g.get("graphic"), "audio": None,
                             "passages": [{"type": p["passage_type"], "title": "", "body": p["body"]} for p in g["passages"]],
                             "qs": [rec(q, "conv", g["group_id"]) for q in g["items"]]} for g in groups]
        else:
            sec["items"] = [rec(it, "sentence") for it in s["items"] if it["section"] == sid]
        secs.append(sec)
    out = {"set_id": s["set_id"], "sections": secs, "seconds": s["minutes"] * 60, "pass": s["pass_items"],
           "total": sum(len(x.get("items") or [q for g in x["convs"] for q in g["qs"]]) for x in secs)}
    if s.get("meta"):
        out["meta"] = s["meta"]
    assert out["total"] == len(s["items"]) + sum(len(g["items"]) for g in s.get("sets", [])), (set_rel, out["total"])
    return out


# Course lessons with full-length mocks (page steps "Mock ..."); explanations kept: course content
GOV_MOCKS = {"G12": ["gov/KP-002", "gov/KP-003"], "U16": ["uni/UT-002", "uni/UA-001", "uni/UT-003", "uni/UA-003"], "S12": ["starter/ST-001"], "B16": ["booster/BT-001"],
             "K10": ["kru/KR-002"], "J08": ["job/JR-001"],
             "A12": ["abroad/AB-002"], "Z20": ["grammar/GZ-001"]}
# Intro lessons that run the free pre-test as a step: same file and saved result as the free route (#kp / #tgat)
PRETEST = {"G01": {"file": "kp.json", "key": "ezpz-kp", "label": "แบบทดสอบ 25 ข้อ", "next": "G02"},
           "U01": {"file": "tgat.json", "key": "ezpz-tgat", "label": "แบบทดสอบ 30 ข้อ", "next": "U02"},
           "K01": {"file": "kru.json", "key": "ezpz-kru", "label": "แบบวัดพื้นฐาน 30 ข้อ", "next": "K02"},
           "A01": {"file": "abroad-test.json", "key": "ezpz-abroad", "label": "แบบวัดพื้นฐาน 24 ข้อ", "next": "A02"}}


def build_lessons(course_dir, syllabus, assets):
    """content of every built lesson (one with a sheet.md) in course_dir/lessons/<id>/."""
    content = {}
    for les in syllabus["lessons"]:
        d = course_dir / "lessons" / les["id"]
        if not (d / "sheet.md").exists():
            continue
        c = {"sheet_html": md_html((d / "sheet.md").read_text(encoding="utf-8")),
             "video": video_parts(d / "video-script.md")}
        if (d / "rules.json").exists():
            c["rules"] = json.loads((d / "rules.json").read_text(encoding="utf-8"))
        for name in ("practice", "minitest"):
            f = d / f"{name}.json"
            if f.exists():
                s = json.loads(f.read_text(encoding="utf-8"))
                groups = s.get("conversations") or s.get("talks") or s.get("texts") or s.get("sets")
                if groups:
                    convs = [conv_record(cv, s["set_id"], assets) for cv in groups]
                    c[name] = {"mode": s.get("mode", ""), "part": s["part"], "convs": convs,
                               "items": [q for cv in convs for q in cv["qs"]]}
                    if "audio" in s:
                        c[name]["gaps"] = [s["audio"]["gap_after_question_sec"], s["audio"]["gap_after_graphic_question_sec"]]
                else:
                    c[name] = {"mode": s.get("mode", ""),
                               "items": [item_record(it, s["set_id"], assets) for it in s["items"]]}
                if name == "minitest":
                    c[name]["pass"] = les.get("mini_test_pass") or round(len(c[name]["items"]) * 0.7)
                    m = re.search(r"(\d+) min (\d+) s", s.get("mode", ""))
                    c[name]["seconds"] = int(m.group(1)) * 60 + int(m.group(2)) if m else None
        f = d / "drill.json"
        if f.exists():
            dr = json.loads(f.read_text(encoding="utf-8"))
            secs = []
            for sec in dr["sections"]:
                items = []
                for it in sec["items"]:
                    base = ROOT / "audio" / "course" / dr["set_id"]
                    # Only the 1.0x file ships; the page plays it at 0.8x for the slow option
                    # (an artifact version holds at most 511 files).
                    assets["audio"].append((base / f"{it['id']}.mp3", f"{it['id']}.mp3"))
                    items.append({k: v for k, v in it.items() if k not in ("accent",)} |
                                 {"audio": f"audio/{it['id']}.mp3"})
                secs.append({"id": sec["id"], "title": sec["title_th"], "instructions": sec["instructions_th"],
                             "prompt": sec.get("prompt_th"), "items": items})
            c["drill"] = secs
        if les["id"] == "L24":
            c["mock"] = export_mock(assets)
        if les["id"] == "B16":  # Booster Full Mock: new 200-item sets at Booster level (photos via Flow batch 04)
            c["mock"] = export_mock(assets, BOOSTER_MOCK_SETS, "bmock", "BMOCK", 75, "งบเวลา Part 5 10 นาที, Part 6 8 นาที, Part 7 55 นาที")
            c["mock"].update(title="Booster Full Mock 200 ข้อ", part_lessons=BOOSTER_PART_LESSONS)
        if les["id"] == "A12":  # ไปเรียนต่อ Full Mock: IELTS-style Listening 4 Sections + Reading 3 Passages (AB-003)
            c["mock"] = export_ielts_mock(assets, "abroad/AB-003", "abmock", "ABMOCK", "Full Mock แนว IELTS 80 ข้อ")
        if les["id"] in PRETEST:
            c["kptest"] = PRETEST[les["id"]]
        if les["id"] in GOV_MOCKS:
            # mocks added later (UT-003 / UA-003: calibrated to real TCAS means) join once their item file exists
            c["kpmock"] = [kp_bundle(rel) for rel in GOV_MOCKS[les["id"]] if (ROOT / "items" / f"{rel}.json").exists()]
        content[les["id"]] = c
    return content


def write_bundle(syllabus, content, name):
    bundle = {"course": {k: v for k, v in syllabus.items() if k != "lessons"},
              "lessons": syllabus["lessons"], "content": content}
    (OUT / name).write_text(json.dumps(bundle, ensure_ascii=False), encoding="utf-8")


def main():
    syllabus = json.loads((COURSE / "syllabus.json").read_text(encoding="utf-8"))
    assets = {"photos": set(), "audio": []}
    content = build_lessons(COURSE, syllabus, assets)
    # GOV-ENG (ก.พ. course, page routes #gov and #g01-#g12): text only, no assets
    gov_syllabus = json.loads((GOV / "syllabus.json").read_text(encoding="utf-8"))
    gov_content = build_lessons(GOV, gov_syllabus, assets)
    write_bundle(gov_syllabus, gov_content, "gov.json")
    # UNI-ENG (TCAS course, page routes #uni and #u01-#u16): text only, no assets
    uni_syllabus = json.loads((UNI / "syllabus.json").read_text(encoding="utf-8"))
    uni_content = build_lessons(UNI, uni_syllabus, assets)
    write_bundle(uni_syllabus, uni_content, "uni.json")
    # STARTER (EZPZ Starter, page routes #starter and #s01-#s12): listening lessons S02/S05/S10 ship audio
    str_syllabus = json.loads((STARTER / "syllabus.json").read_text(encoding="utf-8"))
    str_content = build_lessons(STARTER, str_syllabus, assets)
    write_bundle(str_syllabus, str_content, "starter.json")
    # TOEIC-BOOST (#booster, #b01-#b16): published as its own artifact (index.html + booster.json + audio/BST-*),
    # because the main lesson page is near the 511-file limit
    bst_syllabus = json.loads((BOOSTER / "syllabus.json").read_text(encoding="utf-8"))
    bst_content = build_lessons(BOOSTER, bst_syllabus, assets)
    write_bundle(bst_syllabus, bst_content, "booster.json")
    export_mock(assets, SHORT_SETS, "short", "SHORT", 16, "งบเวลา Part 5 3 นาที, Part 6 2 นาที, Part 7 11 นาที", explained=False)
    export_kp()
    export_kp("uni/UT-001", "tgat.json")
    export_kp("uni/UA-002", "alevel.json")
    export_kp("kru/KR-001", "kru.json")   # ครูผู้ช่วย diagnostic, page route #krutest and step of K01
    # KRU-ENG (ครูผู้ช่วย วิชาเอกอังกฤษ, page routes #kru and #k01-#k10): text only, no assets
    kru_syllabus = json.loads((KRU / "syllabus.json").read_text(encoding="utf-8"))
    write_bundle(kru_syllabus, build_lessons(KRU, kru_syllabus, assets), "kru-course.json")
    # JOB-ENG (Job Ready English, page routes #job and #j01-#j08): text only
    job_syllabus = json.loads((JOB / "syllabus.json").read_text(encoding="utf-8"))
    write_bundle(job_syllabus, build_lessons(JOB, job_syllabus, assets), "job.json")
    # ABR-ENG (Study Abroad, #abroad, #a01-#a12): own artifact (abroad-page/) because A06-A08 ship audio and the
    # main lesson page is near the 511-file limit. Diagnostic AB-001 = abroad-test.json (A01 step, route #abroadtest)
    export_kp("abroad/AB-001", "abroad-test.json")
    abr_syllabus = json.loads((ABR / "syllabus.json").read_text(encoding="utf-8"))
    write_bundle(abr_syllabus, build_lessons(ABR, abr_syllabus, assets), "abroad.json")
    # GRAMMAR ZERO (#grammar, #z01-#z20): text only, own artifact (grammar-page/); exit test GZ-001 in Z20
    grm_syllabus = json.loads((GRAMMAR / "syllabus.json").read_text(encoding="utf-8"))
    write_bundle(grm_syllabus, build_lessons(GRAMMAR, grm_syllabus, assets), "grammar.json")

    (OUT / "photos").mkdir(parents=True, exist_ok=True)
    (OUT / "audio").mkdir(parents=True, exist_ok=True)
    for p in sorted(assets["photos"]):
        shutil.copy2(ROOT / p, OUT / p)
    for src, name in assets["audio"]:
        shutil.copy2(src, OUT / "audio" / name)
    write_bundle(syllabus, content, "course.json")
    size = sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file() and f.suffix != ".html")
    print(f"built lessons: {list(content)} + gov {list(gov_content)} + uni {list(uni_content)} + starter {list(str_content)} + booster {list(bst_content)}; photos {len(assets['photos'])}, audio {len(assets['audio'])}; "
          f"{size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
