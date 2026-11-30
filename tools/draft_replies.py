"""Draft a personal Thai reply (result + study plan) for each tester who sent the trial Google Form.

Usage: python tools/draft_replies.py responses.csv [--out pilot/replies.md] [--kha]   (--kha: end with ค่ะ instead of ครับ)

One message per contact (latest placement result wins). Uses the same path rules as the lesson page
(tools/course_path.py) and links each person to the lesson page with their own path (#p-OO-GG-VV-LL).
The output file holds names and contacts: keep it local, do not commit or share it.
"""
import csv
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from course_path import build_path, toeic_of  # noqa: E402
from summarize_responses import parse  # noqa: E402

PLAYER = "https://claude.ai/artifact/XxT76552xF42R5NRUwJTHX"
SKILL_TH = {"grammar": "ไวยากรณ์", "vocab": "คำศัพท์", "listening": "การฟัง"}
STATUS_LINE = {"focus": "เน้น", "test_out": "ข้ามได้ถ้าผ่าน Mini Test"}


def cefr(level):
    return "A1" if level < 1.5 else "A2" if level < 3.5 else "B1" if level < 5.5 else "B2" if level < 7.5 else "C1"


def two(level):
    return f"{round(max(1, min(9, level)) * 10):02d}"


def message(nick, goal, target, d):
    o, g, v, l = (float(d[k]) for k in ("o", "g", "v", "l"))
    sd = float(d.get("sd", 0.9))
    path = build_path({"overall": o, "skills": {"grammar": g, "vocab": v, "listening": l}})
    focus = [x for x in path["lessons"] if x["status"] == "focus"]
    out = [x for x in path["lessons"] if x["status"] == "test_out"]
    first = [x for x in path["lessons"] if x["status"] != "test_out"][:3]
    lo, hi = toeic_of(o - sd), toeic_of(o + sd)
    lines = [
        f"สวัสดีครับ คุณ{nick} ขอบคุณที่ลองวัดระดับกับ EZPZ English นะครับ 🙏",
        "",
        f"📊 ผลของคุณ: ระดับ {cefr(o)} (คะแนน TOEIC โดยประมาณ {lo}–{hi})",
        f"• ไวยากรณ์ {cefr(g)} · คำศัพท์ {cefr(v)} · การฟัง {cefr(l)}",
    ]
    if path["weakest_skill"]:
        lines.append(f"• ทักษะที่ควรเน้นที่สุด: {SKILL_TH[path['weakest_skill']]}")
    else:
        lines.append("• ทุกทักษะใกล้เคียงกัน เรียนตามลำดับได้เลย")
    lines += ["", "📅 แผนเรียนของคุณ"]
    if path["course"] == "STARTER":
        lines.append("• แนะนำปูพื้นภาษาอังกฤษทั่วไปก่อน แล้วค่อยเริ่ม TOEIC Foundation (เริ่มบท L01–L03 ฟรีได้เลย แต่บางข้ออาจยาก)")
    elif path["course"] == "TOEIC-BOOST":
        lines.append("• ระดับของคุณเกินคอร์ส Foundation แล้ว แนะนำเรียนเฉพาะบทที่เป็นจุดอ่อน ระหว่างรอคอร์ส 650+")
    else:
        lines.append(f"• คอร์ส TOEIC Foundation 8 สัปดาห์ ใช้เวลาประมาณ {path['total_hours']} ชั่วโมงสำหรับคุณ")
    lines.append("• เริ่มที่: " + ", ".join(f"{x['id']} {x['title_th']}" for x in first))
    if focus:
        lines.append(f"• บทที่ควรเน้น ({len(focus)} บท): " + ", ".join(x["id"] for x in focus))
    if out:
        lines.append(f"• ข้ามได้ถ้าผ่าน Mini Test ({len(out)} บท): " + ", ".join(x["id"] for x in out))
    if target:
        lines.append(f"• เป้าหมายของคุณ: {target}")
    if goal and goal != "สอบ TOEIC":
        lines.append(f"• เป้าหมายหลักคือ \"{goal}\" ตอนนี้เปิดคอร์ส TOEIC ก่อน คอร์สตามเป้าหมายนี้กำลังทำ จะแจ้งเมื่อพร้อมครับ")
    lines += ["", "👉 เปิดเส้นทางเรียนของคุณ (บทฟรี L01–L03 เรียนได้เลย):",
              f"{PLAYER}#p-{two(o)}-{two(g)}-{two(v)}-{two(l)}",
              "", "ถ้าลองแล้วตรงไหนยากหรือแปลก ตอบกลับข้อความนี้ได้เลยนะครับ ช่วงทดลองนี้ทุกความเห็นช่วยได้มาก"]
    return "\n".join(lines)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(2)
    out_path = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else \
        Path(__file__).resolve().parent.parent / "pilot" / f"replies-{date.today()}.md"
    rows = list(csv.DictReader(open(args[0], encoding="utf-8-sig")))
    cols = rows[0].keys() if rows else []
    find = lambda w: next((c for c in cols if w in c), None)
    c_nick, c_contact, c_goal = find("ชื่อเล่น"), find("อีเมล"), find("เป้าหมายหลัก")
    c_target, c_code = find("คะแนน TOEIC ที่ต้องการ"), find("ข้อมูลผลทดสอบ")
    people = {}
    for r in rows:
        contact = (r.get(c_contact) or "").strip()
        if not contact:
            continue
        p = people.setdefault(contact, {"nick": (r.get(c_nick) or "").strip() or "ผู้ทดสอบ", "goal": "", "target": "", "pt": None})
        p["goal"] = (r.get(c_goal) or "").strip() or p["goal"]
        p["target"] = (r.get(c_target) or "").strip() or p["target"]
        d = parse((r.get(c_code) or "").strip()) if (r.get(c_code) or "").startswith("ezpz1") else {}
        if all(k in d for k in ("o", "g", "v", "l")):
            p["pt"] = d  # rows are in time order, so the latest result wins
    blocks = [f"# ข้อความตอบกลับผู้ทดสอบ ({len(people)} คน) · {date.today()}",
              "", "> ไฟล์นี้มีชื่อและช่องทางติดต่อ เก็บไว้ในเครื่อง ห้ามแชร์หรือ commit", ""]
    for contact, p in people.items():
        blocks.append(f"## {p['nick']} · {contact}")
        if p["pt"]:
            blocks += ["```", message(p["nick"], p["goal"], p["target"], p["pt"]), "```", ""]
        else:
            blocks += ["```", f"สวัสดีครับ คุณ{p['nick']} ขอบคุณที่ลองบทเรียน EZPZ English และส่งความเห็นมานะครับ 🙏 "
                       f"ถ้าอยากได้แผนเรียนส่วนตัว ลองทำแบบทดสอบวัดระดับ 15 ข้อ แล้วกดปุ่ม \"รับผลละเอียด + แผนเรียน\" ได้เลยครับ "
                       "https://claude.ai/artifact/CcJkBpkrXueDrTZxhXxVNb#test", "```", ""]
    text = "\n".join(blocks)
    if "--kha" in sys.argv:  # sender's polite particle (default ครับ)
        text = text.replace("ครับ", "ค่ะ")
    out_path.write_text(text, encoding="utf-8")
    print(f"{len(people)} replies -> {out_path}")


if __name__ == "__main__":
    main()
