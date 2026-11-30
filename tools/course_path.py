"""Turn a placement result into a course recommendation + personal lesson path.

Usage:
  python tools/course_path.py '{"overall": 3.8, "skills": {"grammar": 4.6, "vocab": 3.9, "listening": 3.1}}'
  python tools/course_path.py --demo        (runs a few example learners)

Levels are the same 1-9 scale as the item bank (placement test EAP output; decimals allowed).
Rules (keep in sync with course/toeic-foundation/README.md, section 4):
  1. Course pick by overall level: <2.5 Starter, 2.5-5.4 Foundation, >=5.5 Booster.
  2. Each lesson takes the learner's level for its skill. Reading lessons use grammar
     (the placement test has no reading items yet). Strategy lessons are always core.
  3. skill level >= lesson level_out + 0.5  -> "test_out" (take the mini test; 8/10 skips the lesson)
     weakest skill (lowest level, gap >= 0.5 to the next) -> "focus" (+50% practice items, review in L23)
     otherwise -> "core"
  4. Lesson order stays as in the syllabus (later lessons build on earlier ones).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SYLLABUS = ROOT / "course" / "toeic-foundation" / "syllabus.json"
SKILL_SOURCE = {"listening": "listening", "grammar": "grammar", "vocab": "vocab", "reading": "grammar"}
TOEIC = [(1, 100), (2, 200), (3, 300), (4, 450), (5, 550), (6, 650), (7, 785), (8, 900), (9, 970)]


def toeic_of(level):
    level = max(1, min(9, level))
    for (l1, s1), (l2, s2) in zip(TOEIC, TOEIC[1:]):
        if level <= l2:
            return round((s1 + (s2 - s1) * (level - l1)) / 5) * 5
    return 970


def pick_course(overall):
    if overall < 2.5:
        return "STARTER", "เริ่มที่ EZPZ Starter (ปูพื้นภาษาอังกฤษทั่วไป) แล้วต่อ TOEIC Foundation"
    if overall < 5.5:
        return "TOEIC-FND", "TOEIC Foundation เหมาะกับระดับของคุณ"
    return "TOEIC-BOOST", "คุณเกินระดับ Foundation แล้ว แนะนำ TOEIC Booster (650+) เรียนบท Foundation เฉพาะจุดอ่อนได้"


def build_path(profile, syllabus=None):
    syllabus = syllabus or json.loads(SYLLABUS.read_text(encoding="utf-8"))
    skills = profile["skills"]
    ranked = sorted(skills.items(), key=lambda kv: kv[1])
    weakest = ranked[0][0] if len(ranked) > 1 and ranked[1][1] - ranked[0][1] >= 0.5 else None
    course, why = pick_course(profile["overall"])
    path, minutes = [], 0
    for les in syllabus["lessons"]:
        src = SKILL_SOURCE.get(les["skill"])
        lvl = skills.get(src) if src else None
        practice = les["practice_items"]
        if lvl is None:
            status = "core"
        elif lvl >= les["level_out"] + 0.5:
            status = "test_out"
        elif src == weakest:
            status = "focus"
            practice = round(practice * 1.5)
        else:
            status = "core"
        mins = 10 if status == "test_out" else syllabus["length"]["minutes_per_lesson"] + (15 if status == "focus" else 0)
        minutes += mins
        path.append({"id": les["id"], "week": les["week"], "title_th": les["title_th"], "skill": les["skill"],
                     "status": status, "practice_items": practice, "minutes": mins})
    return {"course": course, "why_th": why, "weakest_skill": weakest,
            "toeic_now": toeic_of(profile["overall"]), "toeic_goal": max(550, toeic_of(profile["overall"]) + 100),
            "total_hours": round(minutes / 60, 1), "lessons": path}


def show(profile):
    r = build_path(profile)
    print(f"\nprofile {profile}")
    print(f"-> {r['course']}: {r['why_th']}")
    print(f"   TOEIC now ~{r['toeic_now']}, goal {r['toeic_goal']}, weakest: {r['weakest_skill']}, ~{r['total_hours']} h")
    counts = {}
    for les in r["lessons"]:
        counts[les["status"]] = counts.get(les["status"], 0) + 1
    print("   ", counts, "| focus:", [x["id"] for x in r["lessons"] if x["status"] == "focus"],
          "| test_out:", [x["id"] for x in r["lessons"] if x["status"] == "test_out"])


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] != "--demo":
        print(json.dumps(build_path(json.loads(sys.argv[1])), ensure_ascii=False, indent=1))
    else:
        for p in [
            {"overall": 3.8, "skills": {"grammar": 4.6, "vocab": 3.9, "listening": 3.1}},
            {"overall": 4.9, "skills": {"grammar": 5.8, "vocab": 5.0, "listening": 4.2}},
            {"overall": 3.0, "skills": {"grammar": 3.0, "vocab": 3.2, "listening": 2.9}},
            {"overall": 2.0, "skills": {"grammar": 2.2, "vocab": 1.8, "listening": 2.0}},
            {"overall": 6.3, "skills": {"grammar": 6.8, "vocab": 6.0, "listening": 5.9}},
        ]:
            show(p)
