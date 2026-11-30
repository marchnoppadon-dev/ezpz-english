"""Write GOV-ENG lessons G04 (subject-verb + passive), G05 (vocabulary), G06 (reading).
Usage: python -I -X utf8 make_gov_g04_g06.py <repo root>"""
import json, sys
from collections import Counter
from pathlib import Path

ROOT = Path(sys.argv[1])
OUT = ROOT / "course" / "gov-english" / "lessons"
CEFR = {2: "A2", 3: "A2", 4: "B1", 5: "B1", 6: "B1"}
L = "ABCD"


def sentence_items(lesson, kind, section, qtype, rows):
    items = []
    for (iid, rule, lvl, stem, opts, key, why, notes, trick, tlevel) in rows:
        assert set(notes) == set(L) - {key}, (lesson, iid)
        assert stem.count("______") == 1, (lesson, iid)
        items.append({"item_id": f"GOV-{lesson}-{iid}", "section": section, "question_type": qtype, "rule": rule,
                      "difficulty_level": lvl, "cefr": CEFR[lvl], "domain": "civil_service", "stem": stem,
                      "options": dict(zip(L, opts)), "key": key, "rationale_th": why, "distractor_notes_th": notes,
                      "trick_th": trick, "trick_level": tlevel, "status": "draft", "pool": "course"})
    report(lesson, kind, items)
    return items


def report(lesson, kind, items):
    print(lesson, kind, len(items), dict(sorted(Counter(i["key"] for i in items).items())),
          dict(sorted(Counter(i["difficulty_level"] for i in items).items())))


def reading_sets(lesson, kind, sets):
    out, flat = [], []
    for gid, ptype, title, body, qs in sets:
        words = len(body.split())
        assert 110 <= words <= 230, (gid, words)
        items = []
        for (iid, rule, qtype, lvl, question, opts, key, why, notes, trick, tlevel) in qs:
            assert set(notes) == set(L) - {key}, (lesson, iid)
            items.append({"item_id": f"GOV-{lesson}-{iid}", "section": "reading", "question_type": qtype, "rule": rule,
                          "difficulty_level": lvl, "cefr": CEFR[lvl], "domain": "civil_service", "question": question,
                          "options": dict(zip(L, opts)), "key": key, "rationale_th": why, "distractor_notes_th": notes,
                          "trick_th": trick, "trick_level": tlevel, "status": "draft", "pool": "course"})
        out.append({"group_id": f"GOV-{lesson}-{gid}", "passage_kind": "single",
                    "passages": [{"passage_type": ptype, "title": title, "body": body}], "items": items})
        flat += items
        print("  ", gid, ptype, words, "words")
    report(lesson, kind, flat)
    return out


def write(lesson, rules, prac, mini, mini_mode, part=None, groups=False):
    d = OUT / lesson
    d.mkdir(parents=True, exist_ok=True)
    (d / "rules.json").write_text(json.dumps(rules, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for name, data, mode in (("practice", prac, "practice: untimed, instant feedback" + ("; read the passage, answer, then check" if groups else ", adaptive order (start level 3, +1 after 2 right, -1 after a wrong)")),
                             ("minitest", mini, mini_mode)):
        s = {"set_id": f"GOV-{lesson}-{name[0].upper()}", "lesson": lesson, "version": 1, "created": "2026-11-27", "mode": mode}
        if part:
            s["part"] = part
        s["sets" if groups else "items"] = data
        (d / f"{name}.json").write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- G04
G04_RULES = {
    "SV1": "หาประธานจริง: ตัดวลีคั่นออก (of..., in..., on..., with..., together with..., as well as...) แล้วผันกริยาตามคำหน้าวลี",
    "SV2": "neither...nor / either...or: กริยาตามคำนามตัวที่อยู่ใกล้ช่องที่สุด",
    "SV3": "เอกพจน์เสมอ: each, every, everyone, everything, the number of · พหูพจน์: a number of, both...and",
    "PV1": "passive: ประธานเป็นผู้ถูกกระทำ หลังช่องไม่มีกรรม หรือมี by... → be + V3",
    "PV2": "be ใน passive ผันตามเวลาและประธาน: is/are, was/were, has/have been, will be, is/are being + V3",
    "PV3": "passive ในกฎระเบียบ: must / should / can / will + be + V3 (must be submitted)",
}
G04_P = [
 ("P01", "SV1", 2, "The list of documents ______ on the notice board.", ["are", "is", "were", "be"], "B",
  "ประธานจริงคือ The list (เอกพจน์) ส่วน of documents เป็นวลีคั่น จึงใช้ is",
  {"A": "are ผันตาม documents ซึ่งเป็นแค่วลีคั่น", "C": "were เป็นพหูพจน์ ผันตาม documents เช่นกัน", "D": "be ต้องผันตามประธาน ใช้รูปเดิมไม่ได้"},
  "ตัดวลี of documents ออก เหลือ The list ___ → เอกพจน์ → is ไม่ต้องแปล", "solve"),
 ("P02", "PV1", 2, "The office ______ every evening by the cleaning staff.", ["cleans", "is cleaning", "is cleaned", "clean"], "C",
  "ห้องทำงานถูกทำความสะอาด (มี by the cleaning staff) และ every evening บอกเรื่องประจำ จึงใช้ passive ปัจจุบัน is cleaned",
  {"A": "active แปลว่าห้องทำความสะอาดเอง ขัดกับ by", "B": "active continuous ห้องเป็นผู้ทำไม่ได้", "D": "ไม่เติม s และเป็น active"},
  "เห็น by + คนทำ และหลังช่องไม่มีกรรม → be + V3 ตัดตัวที่ไม่มี be + V3 เหลือข้อเดียว", "solve"),
 ("P03", "SV1", 3, "The officers in the planning division ______ a meeting every Monday.", ["have", "has", "is having", "having"], "A",
  "ประธานจริงคือ The officers (พหูพจน์) ส่วน in the planning division เป็นวลีคั่น every Monday ใช้ present simple: have",
  {"B": "has ผันตาม division ซึ่งอยู่ในวลีคั่น", "C": "is เป็นเอกพจน์ และ continuous ไม่ใช้กับ every Monday", "D": "V-ing อย่างเดียวเป็นกริยาแท้ไม่ได้"},
  "ตัด in the planning division ออก เหลือ The officers ___ → พหูพจน์ → have ระวังคำนามใกล้ช่อง (division) ที่เป็นตัวหลอก", "solve"),
 ("P04", "PV3", 3, "All applications must ______ before 30 June.", ["submit", "submitting", "submitted", "be submitted"], "D",
  "ใบสมัครถูกยื่น (ไม่ได้ยื่นเอง) หลัง must จึงใช้ be + V3: be submitted",
  {"A": "active แปลว่าใบสมัครยื่นเอง และหลังช่องไม่มีกรรม", "B": "หลัง must ต้องเป็นกริยาช่อง 1 ไม่ใช่ V-ing", "C": "หลัง must ใช้ V3 ตรง ๆ ไม่ได้ ต้องมี be"},
  "must / should / can + ___ + ไม่มีกรรมตามหลัง → be + V3 ตัด 3 ตัวที่ไม่มี be ได้ทันที", "solve"),
 ("P05", "SV3", 3, "Each applicant ______ a copy of his or her ID card.", ["need", "needs", "are needing", "have needed"], "B",
  "Each + คำนามเอกพจน์ ใช้กริยาเอกพจน์: needs",
  {"A": "ไม่เติม s ใช้กับพหูพจน์", "C": "are เป็นพหูพจน์ และ need ไม่ใช้รูป continuous", "D": "have เป็นพหูพจน์"},
  "Each / Every → เอกพจน์เสมอ → กริยาเติม s ตัดตัวที่เป็นพหูพจน์", "solve"),
 ("P06", "PV2", 4, "The new regulations ______ last month.", ["announce", "have announced", "were announced", "are announcing"], "C",
  "กฎระเบียบถูกประกาศ (ไม่ได้ประกาศเอง) และ last month บอกอดีต จึงใช้ were announced",
  {"A": "active และเป็นปัจจุบัน", "B": "active และ has/have + V3 ใช้กับ last month ไม่ได้", "D": "active continuous กฎระเบียบประกาศเองไม่ได้"},
  "หลังช่องไม่มีกรรม → passive + last month → อดีต → was/were + V3 ประธานพหูพจน์ → were", "solve"),
 ("P07", "SV2", 4, "Either the manager or his assistants ______ going to attend the seminar.", ["are", "is", "was", "has"], "A",
  "either...or ให้กริยาตามคำนามที่ใกล้ช่องที่สุด คือ assistants (พหูพจน์): are",
  {"B": "is ผันตาม the manager ซึ่งอยู่ไกลช่อง", "C": "was เป็นเอกพจน์และเป็นอดีต", "D": "has ใช้กับ going ไม่ได้"},
  "either...or / neither...nor → ดูคำนามตัวที่ติดช่อง (assistants) → พหูพจน์ → are", "solve"),
 ("P08", "PV2", 4, "The results of the exam ______ on the website next Friday.", ["will post", "posted", "are posting", "will be posted"], "D",
  "ผลสอบถูกประกาศ (ไม่ได้ประกาศเอง) และ next Friday เป็นอนาคต จึงใช้ will be posted",
  {"A": "active แปลว่าผลสอบโพสต์เอง", "B": "อดีต ขัดกับ next Friday และเป็น active", "C": "active ผลสอบเป็นผู้ทำไม่ได้"},
  "next Friday → will + หลังช่องไม่มีกรรม → will be + V3", "solve"),
 ("P09", "SV3", 4, "The number of applicants ______ increased this year.", ["has", "have", "are", "were"], "A",
  "The number of (จำนวน) เป็นเอกพจน์เสมอ จึงใช้ has increased",
  {"B": "have ผันตาม applicants ซึ่งอยู่ในวลีคั่น", "C": "are ใช้กับ increased ในความหมายนี้ไม่ได้ และเป็นพหูพจน์", "D": "were เป็นพหูพจน์และเป็นอดีต"},
  "The number of → เอกพจน์ (has / is) ส่วน A number of → พหูพจน์ (have / are) ดูแค่คำหน้า number", "solve"),
 ("P10", "SV1", 5, "The director, together with two deputy directors, ______ the province next week.", ["are visiting", "is visiting", "visit", "have visited"], "B",
  "ประธานจริงคือ The director (เอกพจน์) ส่วน together with... เป็นวลีคั่นในเครื่องหมายจุลภาค จึงใช้ is visiting",
  {"A": "are ผันตาม two deputy directors ซึ่งอยู่ในวลีคั่น", "C": "ไม่เติม s ใช้กับพหูพจน์", "D": "have เป็นพหูพจน์และ present perfect ขัดกับ next week"},
  "together with / as well as / along with ในเครื่องหมาย , , คือวลีคั่น ตัดออก เหลือ The director → is", "solve"),
 ("P11", "PV2", 5, "Since 2020, more than 50 new schools ______ in the region.", ["have built", "built", "have been built", "are building"], "C",
  "โรงเรียนถูกสร้าง (ไม่ได้สร้างเอง) และ Since 2020 ใช้ present perfect จึงเป็น have been built",
  {"A": "present perfect แต่เป็น active โรงเรียนสร้างเองไม่ได้", "B": "อดีตใช้กับ since ไม่ได้ และเป็น active", "D": "active continuous ขัดกับ since"},
  "Since → have + V3 และหลังช่องไม่มีกรรม → passive → have been + V3", "solve"),
 ("P12", "SV3", 5, "Everyone in the department ______ to wear a name badge.", ["require", "are required", "requiring", "is required"], "D",
  "Everyone เป็นเอกพจน์ และทุกคนถูกกำหนดให้ใส่ป้ายชื่อ จึงใช้ passive is required",
  {"A": "active และไม่เติม s", "B": "are เป็นพหูพจน์ ผันผิดตาม department หรือความหมาย 'ทุกคน'", "C": "V-ing อย่างเดียวเป็นกริยาแท้ไม่ได้"},
  "Everyone / Everybody → เอกพจน์ (is) + be required to = ถูกกำหนดให้ ตัด are ทิ้ง", "solve"),
 ("P13", "PV1", 5, "The committee ______ the budget plan after a long discussion.", ["approved", "was approved", "has been approved", "is approved"], "A",
  "คณะกรรมการเป็นผู้อนุมัติเอง และหลังช่องมีกรรม (the budget plan) จึงใช้ active: approved",
  {"B": "passive แปลว่าคณะกรรมการถูกอนุมัติ และ passive ตามด้วยกรรมไม่ได้", "C": "passive เช่นกัน", "D": "passive เช่นกัน"},
  "หลังช่องมีกรรม (the budget plan) → active ตัดทุกตัวที่เป็น be + V3 ทิ้ง", "solve"),
 ("P14", "SV2", 6, "Neither the form nor the documents ______ been checked yet.", ["has", "have", "is", "was"], "B",
  "neither...nor ให้กริยาตามคำนามที่ใกล้ที่สุด คือ the documents (พหูพจน์) และ been checked ต้องมี has/have นำ จึงใช้ have",
  {"A": "has ผันตาม the form ซึ่งอยู่ไกลช่อง", "C": "is ใช้กับ been ไม่ได้", "D": "was ใช้กับ been ไม่ได้"},
  "หลังช่องมี been → ต้องเป็น has/have ตัด is, was แล้วดูคำนามติดช่อง (documents) → have", "solve"),
]
G04_M = [
 ("M01", "SV1", 3, "The quality of public services ______ improved a lot.", ["has", "have", "are", "were"], "A",
  "ประธานจริงคือ The quality (เอกพจน์) ส่วน of public services เป็นวลีคั่น จึงใช้ has",
  {"B": "have ผันตาม services ซึ่งอยู่ในวลีคั่น", "C": "are เป็นพหูพจน์", "D": "were เป็นพหูพจน์"},
  "ตัด of public services ออก เหลือ The quality → เอกพจน์ → has", "solve"),
 ("M02", "PV1", 3, "Visitors ______ to show their ID cards at the gate.", ["ask", "asking", "are asked", "have asked"], "C",
  "ผู้มาติดต่อถูกขอให้แสดงบัตร (ไม่ได้ขอเอง) จึงใช้ passive are asked",
  {"A": "active แปลว่าผู้มาติดต่อเป็นผู้ขอ", "B": "V-ing อย่างเดียวเป็นกริยาแท้ไม่ได้", "D": "active present perfect ความหมายผิด"},
  "ประธานถูกกระทำ + to + กริยา → be + V3 + to (are asked to)", "solve"),
 ("M03", "SV3", 4, "Every officer ______ a performance review once a year.", ["receive", "are receiving", "have received", "receives"], "D",
  "Every + คำนามเอกพจน์ ใช้กริยาเอกพจน์ และ once a year เป็นเรื่องประจำ จึงใช้ receives",
  {"A": "ไม่เติม s ใช้กับพหูพจน์", "B": "are เป็นพหูพจน์", "C": "have เป็นพหูพจน์"},
  "Every → เอกพจน์ → กริยาเติม s", "solve"),
 ("M04", "PV3", 4, "Smoking ______ in all government buildings.", ["is not allowing", "is not allowed", "does not allow", "not allowed"], "B",
  "การสูบบุหรี่ไม่ได้รับอนุญาต (ถูกห้าม) จึงใช้ passive is not allowed",
  {"A": "active continuous การสูบบุหรี่อนุญาตเองไม่ได้", "C": "active แปลว่าการสูบบุหรี่ไม่อนุญาต", "D": "ขาด be"},
  "ประกาศห้าม / กฎระเบียบ → be (not) + V3 (is not allowed / is prohibited)", "solve"),
 ("M05", "SV2", 4, "Neither the director nor the staff ______ satisfied with the new schedule.", ["is", "was", "are", "has"], "C",
  "neither...nor ให้กริยาตามคำนามที่ใกล้ที่สุด คือ the staff ซึ่งในประโยคนี้หมายถึงพนักงานหลายคน: are",
  {"A": "is ผันตาม the director ซึ่งอยู่ไกลช่อง", "B": "was เป็นเอกพจน์และเป็นอดีต", "D": "has ใช้กับ satisfied ไม่ได้"},
  "neither...nor → ดูคำติดช่อง (the staff = พนักงานหลายคน) → are", "solve"),
 ("M06", "PV2", 5, "The meeting room ______ at the moment, so we will meet in the lobby.", ["is being cleaned", "is cleaning", "cleans", "has cleaned"], "A",
  "at the moment = กำลังเกิดอยู่ และห้องถูกทำความสะอาด จึงใช้ passive continuous is being cleaned",
  {"B": "active แปลว่าห้องทำความสะอาดเอง", "C": "active และเป็นเรื่องประจำ ขัดกับ at the moment", "D": "active present perfect"},
  "at the moment → is/are being + หลังช่องไม่มีกรรม → is being + V3", "solve"),
 ("M07", "SV1", 5, "The documents on the director's desk ______ signed yesterday.", ["was", "is", "has been", "were"], "D",
  "ประธานจริงคือ The documents (พหูพจน์) ส่วน on the director's desk เป็นวลีคั่น yesterday บอกอดีต จึงใช้ were",
  {"A": "was ผันตาม desk ซึ่งอยู่ในวลีคั่น", "B": "is เป็นปัจจุบันและเป็นเอกพจน์", "C": "has been ใช้กับ yesterday ไม่ได้"},
  "ตัด on the director's desk ออก เหลือ The documents → พหูพจน์ + yesterday → were", "solve"),
 ("M08", "PV1", 6, "The project, which ______ by the ministry in 2022, is now complete.", ["funded", "was funded", "has funded", "funds"], "B",
  "โครงการถูกให้ทุน (มี by the ministry) และ in 2022 เป็นอดีต จึงใช้ was funded",
  {"A": "active แปลว่าโครงการให้ทุนเอง", "C": "active และ present perfect ใช้กับ in 2022 ไม่ได้", "D": "active และเป็นปัจจุบัน"},
  "which ___ by... → passive + in 2022 → was + V3 ไม่ต้องสนใจ is now complete ที่อยู่อีกประโยค", "solve"),
]

# ---------------------------------------------------------------- G05
G05_RULES = {
    "V1": "เอกสารและคำร้อง: application, submit, attach, certified copy, approve, fill in, deadline",
    "V2": "งบประมาณและนโยบาย: budget, allocate, expenditure, regulation, policy, implement, reject",
    "V3": "การประชุม: agenda, minutes, chair, postpone, quorum, propose, attend",
    "V4": "บุคลากร: appoint, recruit, retire, transfer, temporary/permanent, applicant",
    "V5": "คำคู่ (collocation): meet a deadline, make a decision, take part in, carry out, fill in a form",
    "V6": "ข้อความหมายเหมือน/ตรงข้าม: เอาตัวเลือกใส่แทนในประโยค ระวังคำที่ความหมายใกล้แต่ไม่ใช่",
}
SYN = "\nThe word \"{w}\" is closest in meaning to ______."
OPP = "\nWhich word is OPPOSITE in meaning to \"{w}\"? ______"
G05_P = [
 ("P01", "V1", 2, "Please attach a copy of your ID card to the form." + SYN.format(w="attach"), ["add", "remove", "photograph", "sign"], "A",
  "attach = แนบ คือเอาสำเนาบัตรใส่ไปพร้อมแบบฟอร์ม ใกล้กับ add (เพิ่มเข้าไป)",
  {"B": "remove = เอาออก ความหมายตรงข้าม", "C": "photograph = ถ่ายรูป ไม่ได้แปลว่าแนบ", "D": "sign = ลงชื่อ ทำกับแบบฟอร์มได้ แต่ไม่ใช่ความหมายของ attach"},
  "เอาตัวเลือกใส่แทน attach ในประโยค: 'add a copy ... to the form' ความหมายไม่เปลี่ยน ตัวลวงประจำคือคำตรงข้าม (remove)", "meaning"),
 ("P02", "V5", 2, "All applicants must ______ the deadline of 15 May.", ["make", "meet", "do", "take"], "B",
  "คู่คำที่ใช้กับ deadline คือ meet the deadline = ส่งทันกำหนด",
  {"A": "make ไม่ใช้กับ deadline", "C": "do ไม่ใช้กับ deadline", "D": "take ไม่ใช้กับ deadline"},
  "deadline คู่กับ meet (ทัน) / miss (ไม่ทัน) จำเป็นคู่ ไม่ต้องแปลกริยาตัวอื่น", "solve"),
 ("P03", "V3", 3, "The ______ of the meeting lists five topics for discussion.", ["minutes", "budget", "agenda", "policy"], "C",
  "agenda = วาระการประชุม คือรายการหัวข้อที่จะคุย",
  {"A": "minutes = รายงานการประชุม บันทึกหลังประชุม ไม่ใช่รายการหัวข้อที่จะคุย", "B": "budget = งบประมาณ", "D": "policy = นโยบาย"},
  "topics for discussion (หัวข้อที่จะคุย) → agenda (ก่อนประชุม) ส่วน minutes คือบันทึกหลังประชุม คู่นี้ออกสอบบ่อย", "meaning"),
 ("P04", "V2", 3, "The government plans to increase the ______ for public health next year.", ["agenda", "applicant", "minutes", "budget"], "D",
  "increase the budget = เพิ่มงบประมาณ เป็นสิ่งที่รัฐบาลเพิ่มให้ด้านสาธารณสุขได้",
  {"A": "agenda = วาระการประชุม", "B": "applicant = ผู้สมัคร เป็นคน", "C": "minutes = รายงานการประชุม"},
  "increase the ___ for + หน่วยงาน/เรื่อง → เงิน (budget) ตัดตัวที่เป็นคนและเอกสารประชุม", "meaning"),
 ("P05", "V4", 3, "He was appointed as the new district chief." + SYN.format(w="appointed"), ["chosen", "fired", "invited", "trained"], "A",
  "appoint = แต่งตั้ง ใกล้กับ chosen (ถูกเลือก) ให้รับตำแหน่ง",
  {"B": "fired = ถูกไล่ออก ความหมายตรงข้าม", "C": "invited = ได้รับเชิญ ไม่ได้แปลว่าได้ตำแหน่ง", "D": "trained = ได้รับการฝึก"},
  "was ___ as the new + ตำแหน่ง → ได้รับตำแหน่ง ใส่ chosen แทนแล้วความหมายเหมือนเดิม", "meaning"),
 ("P06", "V5", 3, "The committee will ______ a decision after the public hearing.", ["do", "make", "give", "bring"], "B",
  "คู่คำที่ใช้กับ decision คือ make a decision = ตัดสินใจ",
  {"A": "do ไม่ใช้กับ decision", "C": "give ไม่ใช้กับ decision", "D": "bring ไม่ใช้กับ decision"},
  "decision คู่กับ make เสมอ (make a decision) จำเป็นคู่", "solve"),
 ("P07", "V2", 4, "The province will allocate 2 million baht to repair local roads." + SYN.format(w="allocate"), ["borrow", "collect", "set aside", "count"], "C",
  "allocate = จัดสรร คือกันเงินไว้สำหรับเรื่องหนึ่ง ใกล้กับ set aside",
  {"A": "borrow = กู้ยืม", "B": "collect = เก็บรวบรวม เช่น เก็บภาษี", "D": "count = นับ"},
  "allocate + เงิน + to + งาน → กันเงินไว้ให้งานนั้น ใส่ set aside แทนแล้วความหมายเหมือนเดิม", "meaning"),
 ("P08", "V3", 4, "The minutes of the last meeting were sent to all members.\nIn this sentence, \"minutes\" means ______.", ["units of time", "short breaks", "the meeting room", "a written record of what was said"], "D",
  "ในบริบทการประชุม minutes = รายงานการประชุม ส่งให้สมาชิกอ่านได้",
  {"A": "ความหมายที่รู้จักกันทั่วไป (นาที) แต่นาทีส่งให้คนอ่านไม่ได้", "B": "ช่วงพัก ส่งให้คนไม่ได้", "C": "ห้องประชุมส่งให้สมาชิกไม่ได้"},
  "ข้อ 'In this sentence ... means' มักใช้ความหมายรอง ไม่ใช่ความหมายที่คุ้น ดูว่าคำนั้นถูก 'ส่งให้สมาชิก' ได้ → เป็นเอกสาร", "meaning"),
 ("P09", "V4", 4, "Mr. Prasit will retire at the end of this year." + OPP.format(w="retire"), ["start work", "resign", "leave", "stop work"], "A",
  "retire = เกษียณ คือหยุดทำงาน ตรงข้ามคือ start work (เริ่มทำงาน)",
  {"B": "resign = ลาออก ความหมายไปทางเดียวกับ retire", "C": "leave = ออกไป ความหมายใกล้กับ retire", "D": "stop work คือความหมายเดียวกับ retire ไม่ใช่ตรงข้าม"},
  "ข้อ OPPOSITE: ตัวลวง 2-3 ตัวมักเป็นคำความหมายเหมือน ตัดคำที่ไปทางเดียวกับ 'หยุดทำงาน' ทิ้ง", "narrow"),
 ("P10", "V1", 4, "Applicants who do not ______ all the required documents will not be considered.", ["receive", "submit", "approve", "cancel"], "B",
  "ผู้สมัครต้องยื่น (submit) เอกสาร ถ้าไม่ยื่นครบจะไม่ได้รับการพิจารณา",
  {"A": "receive = ได้รับ เป็นการกระทำของหน่วยงาน ไม่ใช่ผู้สมัคร", "C": "approve = อนุมัติ เป็นหน้าที่ของหน่วยงาน", "D": "cancel = ยกเลิก ไม่เข้ากับ required documents"},
  "ประธานคือ Applicants (ผู้สมัคร) → สิ่งที่ผู้สมัครทำกับเอกสารคือ submit ส่วน approve / receive เป็นงานของเจ้าหน้าที่", "meaning"),
 ("P11", "V2", 5, "The new ______ requires all staff to work from the office three days a week.", ["revenue", "quorum", "regulation", "applicant"], "C",
  "regulation = ระเบียบ สิ่งที่ 'กำหนดให้' พนักงานทำตาม",
  {"A": "revenue = รายได้ กำหนดให้ใครทำอะไรไม่ได้", "B": "quorum = องค์ประชุม", "D": "applicant = ผู้สมัคร เป็นคน"},
  "The new ___ requires all staff to... → สิ่งที่บังคับคน = กฎ ระเบียบ (regulation / rule / policy)", "meaning"),
 ("P12", "V5", 5, "Ten officers will ______ part in the training course.", ["make", "do", "have", "take"], "D",
  "take part in = เข้าร่วม เป็นคู่คำตายตัว",
  {"A": "make part ไม่ใช่สำนวน", "B": "do part ไม่ใช่สำนวน", "C": "have part ไม่ใช่สำนวน"},
  "เห็น ___ part in → take เท่านั้น จำเป็นคู่", "solve"),
 ("P13", "V4", 5, "She works as a temporary officer at the land office." + OPP.format(w="temporary"), ["permanent", "part-time", "junior", "short-term"], "A",
  "temporary = ชั่วคราว ตรงข้ามคือ permanent (ถาวร ประจำ)",
  {"B": "part-time = ทำงานไม่เต็มเวลา ไม่ได้ตรงข้ามกับชั่วคราว", "C": "junior = ตำแหน่งระดับต้น", "D": "short-term = ระยะสั้น ความหมายเหมือน temporary"},
  "ข้อ OPPOSITE: ตัดคำความหมายเหมือน (short-term) ก่อน แล้วเลือกคู่ตรงข้ามที่ชัดที่สุด temporary ↔ permanent", "narrow"),
 ("P14", "V1", 5, "Your application has been approved by the committee." + SYN.format(w="approved"), ["rejected", "accepted", "received", "reviewed"], "B",
  "approve = อนุมัติ ใกล้กับ accepted (ยอมรับ)",
  {"A": "rejected = ปฏิเสธ ความหมายตรงข้าม", "C": "received = ได้รับ แค่ได้รับเอกสาร ยังไม่ได้อนุมัติ", "D": "reviewed = พิจารณา ยังไม่ได้ตัดสิน"},
  "approve / reject เป็นคู่ตรงข้าม ข้อความหมายเหมือนให้ตัดคำตรงข้ามก่อน แล้วระวังคำขั้นตอนก่อนหน้า (received, reviewed)", "meaning"),
]
G05_M = [
 ("M01", "V5", 3, "Please ______ the form and return it to the front desk.", ["fill in", "fill up", "fill on", "fill at"], "A",
  "fill in the form = กรอกแบบฟอร์ม",
  {"B": "fill up ใช้กับการเติมให้เต็ม เช่น fill up the tank", "C": "fill on ไม่ใช่สำนวน", "D": "fill at ไม่ใช่สำนวน"},
  "form คู่กับ fill in (หรือ fill out) จำเป็นคู่", "solve"),
 ("M02", "V3", 3, "Who will ______ the meeting while the director is away?", ["seat", "charge", "chair", "table"], "C",
  "chair the meeting = เป็นประธานการประชุม chair ใช้เป็นกริยาได้",
  {"A": "seat = ให้นั่ง ไม่ได้แปลว่าเป็นประธาน", "B": "charge = เรียกเก็บเงิน หรือ in charge of ต้องมี in", "D": "table ใช้กับการเสนอเรื่องเข้าที่ประชุม ไม่ใช่การเป็นประธาน"},
  "___ the meeting + ในขณะที่ผู้อำนวยการไม่อยู่ → คนทำหน้าที่ประธาน → chair (ของในห้องประชุมกลายเป็นกริยา)", "meaning"),
 ("M03", "V2", 4, "The ministry reduced its expenditure on travel this year." + SYN.format(w="expenditure"), ["income", "profit", "plans", "spending"], "D",
  "expenditure = รายจ่าย ใกล้กับ spending (การใช้จ่าย)",
  {"A": "income = รายได้ ความหมายตรงข้าม", "B": "profit = กำไร", "C": "plans = แผน"},
  "reduce + ___ + on travel → ลดการใช้เงินด้านเดินทาง → spending ตัด income ที่ตรงข้าม", "meaning"),
 ("M04", "V4", 4, "The department plans to recruit 30 new officers." + SYN.format(w="recruit"), ["train", "hire", "transfer", "dismiss"], "B",
  "recruit = รับสมัครคนเข้าทำงาน ใกล้กับ hire (จ้าง)",
  {"A": "train = ฝึกอบรม", "C": "transfer = ย้าย", "D": "dismiss = ไล่ออก ความหมายตรงข้าม"},
  "recruit + new officers → รับคนใหม่เข้า → hire ตัด dismiss ที่ตรงข้าม", "meaning"),
 ("M05", "V5", 4, "The local office will ______ a survey of residents in March.", ["make up", "take off", "carry out", "put off"], "C",
  "carry out a survey = ทำการสำรวจ",
  {"A": "make up = แต่งเรื่อง หรือแต่งหน้า", "B": "take off = ถอด หรือเครื่องบินขึ้น", "D": "put off = เลื่อน ถ้าเลื่อนจะไม่ระบุว่าทำในเดือนมีนาคม"},
  "survey / project / plan / research คู่กับ carry out (ดำเนินการ)", "solve"),
 ("M06", "V1", 5, "A certified copy of your degree certificate is required.\nIn this sentence, \"certified\" means ______.", ["officially confirmed as true", "printed in colour", "sent by post", "written by hand"], "A",
  "certified copy = สำเนาที่รับรองแล้ว คือมีการยืนยันว่าตรงกับต้นฉบับ",
  {"B": "พิมพ์สี ไม่เกี่ยวกับการรับรอง", "C": "ส่งทางไปรษณีย์ ไม่เกี่ยวกับการรับรอง", "D": "เขียนด้วยมือ ไม่เกี่ยวกับการรับรอง"},
  "certified copy = สำเนารับรองถูกต้อง เจอบ่อยในประกาศรับสมัครงานราชการ", "meaning"),
 ("M07", "V2", 5, "The proposal was rejected because it was too costly." + OPP.format(w="rejected"), ["refused", "delayed", "discussed", "accepted"], "D",
  "rejected = ถูกปฏิเสธ ตรงข้ามคือ accepted (ได้รับการยอมรับ)",
  {"A": "refused = ปฏิเสธ ความหมายเหมือน", "B": "delayed = ถูกเลื่อน", "C": "discussed = ถูกพิจารณา ยังไม่ได้ตัดสิน"},
  "ข้อ OPPOSITE: ตัดคำความหมายเหมือน (refused) ก่อน reject ↔ accept / approve", "narrow"),
 ("M08", "V3", 6, "The meeting could not start because there was no quorum." + SYN.format(w="quorum"), ["agenda", "minimum number of members needed", "meeting room", "chairperson"], "B",
  "quorum = องค์ประชุม คือจำนวนสมาชิกขั้นต่ำที่ต้องมาครบจึงเริ่มประชุมได้",
  {"A": "agenda = วาระการประชุม ถ้าไม่มีวาระยังเริ่มประชุมได้", "C": "ห้องประชุมไม่ใช่ความหมายของ quorum", "D": "ประธานไม่ใช่ความหมายของ quorum"},
  "could not start because there was no ___ → สิ่งที่ขาดแล้วประชุมไม่ได้ = คนไม่ครบ ศัพท์ราชการที่ควรจำ: quorum = องค์ประชุม", "meaning"),
]

# ---------------------------------------------------------------- G06
G06_RULES = {
    "S1": "skim: อ่านหัวเรื่อง ผู้ส่ง ผู้รับ และย่อหน้าแรก เพื่อตอบว่าเป็นเอกสารอะไร เขียนถึงใคร เพื่ออะไร",
    "S2": "scan: อ่านคำถามก่อน จับคำสำคัญ (วัน เวลา ตัวเลข ชื่อ) แล้วหาคำนั้นในบทความ อ่านเฉพาะประโยครอบ ๆ",
    "S3": "paraphrase: คำตอบที่ถูกมักใช้คำต่างจากบทความ (come back the next working day = return another day)",
    "S4": "คำในบริบท: เอาตัวเลือกใส่แทนคำนั้นในประโยค ข้อสอบมักใช้ความหมายรอง",
    "S5": "ข้อ NOT: หาตัวเลือกที่มีในบทความแล้วตัดทิ้ง ตัวที่หาไม่เจอคือคำตอบ",
}
T_S1 = "ข้อจุดประสงค์/ใจความหลัก: อ่านหัวเรื่องและย่อหน้าแรกพอ ตัดตัวเลือกที่เป็นแค่รายละเอียดในย่อหน้าหลัง"
G06_P = [
 ("PG01", "notice", "Provincial Land Office: New service hours",
  "NOTICE TO RESIDENTS\n\nFrom 1 July, the Provincial Land Office will open at 7:30 a.m. on weekdays, one hour earlier than now. Closing time will stay the same at 4:30 p.m. On the last Saturday of each month, the office will also open from 9:00 a.m. to 12:00 p.m., but only for land tax payments.\n\nThe change is being made because many residents work during the day and find it difficult to visit the office. Queue numbers will be given out until 3:30 p.m. Residents who arrive after this time will be asked to come back the next working day.\n\nResidents can also check the status of their applications on the office website. Please note that documents cannot be submitted online at this time.\n\nFor questions, please contact the information counter on the ground floor or call 054-221-300.",
  [("P01", "S1", "main_idea_purpose", 3, "What is the main purpose of the notice?",
    ["To ask residents to pay land tax online", "To announce changes to the office's service hours", "To explain how to apply for land documents", "To introduce a new information counter"], "B",
    "ทั้งประกาศพูดถึงเวลาเปิดทำการแบบใหม่ หัวเรื่องคือ New service hours",
    {"A": "ภาษีที่ดินพูดถึงแค่วันเสาร์ และไม่ได้ให้จ่ายออนไลน์", "C": "ไม่ได้อธิบายวิธียื่นคำขอ", "D": "information counter เป็นแค่ช่องทางติดต่อท้ายประกาศ"},
    T_S1, "strategy"),
   ("P02", "S2", "detail", 2, "What time will the office open on weekdays from 1 July?",
    ["7:30 a.m.", "8:30 a.m.", "9:00 a.m.", "4:30 p.m."], "A",
    "ย่อหน้าแรก: will open at 7:30 a.m. on weekdays",
    {"B": "8:30 คือเวลาเปิดเดิม (เร็วขึ้นหนึ่งชั่วโมงจาก 8:30 เป็น 7:30) ไม่ได้เขียนในบทความตรง ๆ", "C": "9:00 คือเวลาเปิดวันเสาร์", "D": "4:30 p.m. คือเวลาปิด"},
    "scan หา weekdays ในบทความ อ่านแค่ประโยคนั้น ระวังตัวเลขอื่นในบทความ (9:00 = วันเสาร์, 4:30 = เวลาปิด)", "strategy"),
   ("P03", "S3", "detail", 3, "What can residents do at the office on the last Saturday of the month?",
    ["Submit any type of document", "Get help with the website", "Pay land tax", "Collect a new ID card"], "C",
    "ย่อหน้าแรก: วันเสาร์สุดท้ายของเดือนเปิดเฉพาะรับชำระภาษีที่ดิน (only for land tax payments)",
    {"A": "วันเสาร์รับเฉพาะชำระภาษี ไม่ได้รับเอกสารทุกประเภท", "B": "ไม่มีบริการช่วยเรื่องเว็บไซต์วันเสาร์", "D": "บทความไม่ได้พูดถึงบัตรประชาชน"},
    "scan หา Saturday แล้วอ่านประโยคนั้น คำว่า only บอกว่ามีบริการเดียว", "strategy"),
   ("P04", "S3", "detail", 4, "What will happen to a resident who arrives at 4:00 p.m.?",
    ["They will be served before closing time.", "They can submit documents online instead.", "They will receive a queue number for Saturday.", "They will be asked to return on another day."], "D",
    "บัตรคิวแจกถึง 15.30 น. คนที่มาหลังจากนั้นจะถูกขอให้มาวันทำการถัดไป 16.00 น. จึงต้องมาวันอื่น",
    {"A": "16.00 น. เลยเวลาแจกบัตรคิว (15.30 น.) แล้ว แม้ยังไม่ถึงเวลาปิด", "B": "ประกาศบอกว่ายังยื่นเอกสารออนไลน์ไม่ได้", "C": "ไม่ได้บอกว่าจะได้คิวของวันเสาร์"},
    "ตัวเลข 4:00 ไม่มีในบทความ ต้องเทียบกับ 3:30 (เวลาแจกคิว) คำตอบใช้คำต่างจากบทความ: come back the next working day = return on another day", "strategy"),
   ("P05", "S2", "detail", 4, "What is stated about the office website?",
    ["Residents can submit documents there.", "It shows the status of applications.", "It gives out queue numbers.", "It is updated every Saturday."], "B",
    "ย่อหน้าที่ 3: Residents can also check the status of their applications on the office website",
    {"A": "ตัวลวง ประกาศบอกว่า documents cannot be submitted online", "C": "บัตรคิวแจกที่สำนักงาน ไม่ได้แจกบนเว็บ", "D": "ไม่ได้พูดถึงการอัปเดตเว็บ"},
    "scan หา website อ่าน 2 ประโยครอบ ๆ ระวังตัวเลือกที่ใช้คำเดียวกับบทความแต่ความหมายกลับ (cannot be submitted)", "strategy"),
  ]),
 ("PG02", "email", "To: All staff | From: Human Resources Division | Subject: First-aid training",
  "Dear colleagues,\n\nThe Human Resources Division will hold a free first-aid training session for staff on 12 August from 1:00 p.m. to 4:00 p.m. in Meeting Room 2 on the third floor. The session will be led by two nurses from the provincial hospital. Participants will learn how to help people who faint, have a burn or have difficulty breathing.\n\nOnly 30 places are available, so please register by 5 August through the internal system. If you have problems with the system, you can call Khun Wipa at extension 214.\n\nStaff who completed first-aid training in the last two years do not need to attend. Everyone who completes the session will receive a certificate.\n\nBest regards,\nHuman Resources Division",
  [("P06", "S1", "main_idea_purpose", 3, "Why was the email sent?",
    ["To invite staff to sign up for a training session", "To ask nurses to give a talk", "To report an accident at the office", "To announce changes to the internal system"], "A",
    "อีเมลแจ้งว่าจะจัดอบรมปฐมพยาบาลฟรีและให้ลงทะเบียน จึงเป็นการชวนให้พนักงานสมัคร",
    {"B": "พยาบาลเป็นวิทยากรที่ตกลงไว้แล้ว อีเมลไม่ได้เขียนถึงพยาบาล", "C": "ไม่มีการพูดถึงอุบัติเหตุ", "D": "internal system เป็นแค่ช่องทางลงทะเบียน"},
    T_S1, "strategy"),
   ("P07", "S3", "detail", 3, "Who will teach the session?",
    ["Khun Wipa", "Staff from the Human Resources Division", "Medical staff from a local hospital", "Trainers from the internal system"], "C",
    "The session will be led by two nurses from the provincial hospital คำตอบเปลี่ยนคำเป็น medical staff from a local hospital",
    {"A": "คุณวิภาเป็นคนที่ให้โทรหาถ้าลงทะเบียนไม่ได้", "B": "ฝ่ายบุคคลเป็นผู้จัด ไม่ใช่ผู้สอน", "D": "internal system คือระบบลงทะเบียน ไม่ใช่คน"},
    "scan หา led by แล้วเทียบคำ: nurses = medical staff, provincial hospital = local hospital คำตอบที่ถูกมักไม่ใช้คำเดิม", "strategy"),
   ("P08", "S2", "detail", 2, "What is the last day to register?",
    ["12 August", "5 August", "2 August", "30 August"], "B",
    "please register by 5 August",
    {"A": "12 สิงหาคมคือวันอบรม", "C": "ไม่มีวันที่นี้ในบทความ", "D": "30 คือจำนวนที่นั่ง ไม่ใช่วันที่"},
    "คำถามมี register → scan หา register by ระวังตัวเลขอื่น (12 = วันอบรม, 30 = จำนวนที่นั่ง)", "strategy"),
   ("P09", "S4", "word_in_context", 4, "In paragraph 2, the word \"places\" is closest in meaning to",
    ["locations", "cities", "jobs", "seats"], "D",
    "Only 30 places are available หมายถึงรับได้ 30 ที่ คือที่นั่งหรือจำนวนผู้เข้าอบรม",
    {"A": "locations = สถานที่ ความหมายที่คุ้นที่สุด แต่อบรมจัดห้องเดียว", "B": "cities = เมือง ไม่เข้าบริบท", "C": "jobs = ตำแหน่งงาน ไม่เข้าบริบท"},
    "ข้อคำในบริบท: ใส่ตัวเลือกแทนคำในประโยค 'Only 30 seats are available' ข้อสอบมักใช้ความหมายรอง ตัดความหมายที่คุ้นที่สุด (locations)", "narrow"),
   ("P10", "S3", "inference", 5, "Who does NOT need to attend the session?",
    ["Staff who work on the third floor", "Staff who recently completed similar training", "Staff who cannot use the internal system", "Staff who want a certificate"], "B",
    "Staff who completed first-aid training in the last two years do not need to attend ตรงกับ recently completed similar training",
    {"A": "ชั้น 3 เป็นแค่สถานที่จัด", "C": "คนที่ใช้ระบบไม่ได้ให้โทรหาคุณวิภา ไม่ได้ยกเว้นการอบรม", "D": "คนที่อยากได้ใบประกาศต้องเข้าอบรม"},
    "scan หา do not need แล้วเทียบคำ: in the last two years = recently ตัดตัวเลือกที่หยิบคำจากบทความแต่ไม่เกี่ยว (third floor, internal system)", "strategy"),
  ]),
 ("PG03", "notice", "Ban Rai Subdistrict: Free health check",
  "FREE HEALTH CHECK FOR SENIOR RESIDENTS\n\nThe Ban Rai Subdistrict Administrative Organization will hold a free health check for residents aged 60 and over on Saturday, 14 September, from 8:00 a.m. to 12:00 p.m. at the community hall. Doctors and nurses from the district hospital will check blood pressure, blood sugar and eyesight.\n\nPlease bring your national ID card and your house registration book. Because a blood sugar test will be done, participants should not eat or drink anything except water after 10:00 p.m. the night before.\n\nA free van will leave from the temples in Moo 2, Moo 5 and Moo 7 at 7:30 a.m. and return after the health check. Family members may come with elderly residents who need help walking.",
  [("P11", "S1", "audience", 3, "Who is the health check for?",
    ["Residents who are 60 or older", "Doctors at the district hospital", "Families with young children", "Staff of the subdistrict office"], "A",
    "หัวเรื่องและประโยคแรก: for residents aged 60 and over = อายุ 60 ปีขึ้นไป",
    {"B": "หมอเป็นผู้ตรวจ ไม่ใช่ผู้รับการตรวจ", "C": "ครอบครัวมาด้วยได้เพื่อช่วยผู้สูงอายุ แต่ไม่ได้เป็นผู้รับการตรวจ และไม่ได้พูดถึงเด็ก", "D": "ไม่ได้จัดให้พนักงาน"},
    "ข้อ 'สำหรับใคร' ดูหัวเรื่องและประโยคแรก (senior residents, aged 60 and over) aged 60 and over = 60 or older", "strategy"),
   ("P12", "S2", "detail", 3, "What should participants bring?",
    ["A blood test result", "A photo and a medical certificate", "Their ID card and house registration book", "Water and breakfast"], "C",
    "ย่อหน้าที่ 2: Please bring your national ID card and your house registration book",
    {"A": "ผลตรวจเลือดจะตรวจในวันงาน ไม่ต้องนำมา", "B": "ไม่ได้ขอรูปถ่ายหรือใบรับรองแพทย์", "D": "ให้งดอาหาร จึงไม่ต้องนำอาหารเช้ามา"},
    "คำถามมี bring → scan หา bring อ่านแค่ประโยคนั้น", "strategy"),
   ("P13", "S3", "detail", 4, "Why should participants not eat after 10:00 p.m.?",
    ["Because the van leaves early", "Because breakfast will be provided", "Because the hall closes at night", "Because their blood sugar will be tested"], "D",
    "Because a blood sugar test will be done, participants should not eat... = ต้องตรวจน้ำตาลในเลือด",
    {"A": "รถออก 7:30 แต่ไม่ได้เป็นเหตุผลของการงดอาหาร", "B": "ไม่ได้พูดถึงอาหารเช้า", "C": "ไม่ได้พูดถึงเวลาปิดห้อง"},
    "คำถาม Why → scan หา Because / so ในบทความ เหตุผลอยู่ในประโยคเดียวกับ 10:00 p.m.", "strategy"),
   ("P14", "S5", "not_true", 5, "What is NOT mentioned in the notice?",
    ["The cost of medicine", "Where the van leaves from", "Who will do the health check", "When the health check ends"], "A",
    "บทความบอกจุดรถออก (วัด หมู่ 2, 5, 7) ผู้ตรวจ (หมอและพยาบาลจากโรงพยาบาลอำเภอ) และเวลาจบ (12.00 น.) แต่ไม่ได้พูดถึงค่ายา",
    {"B": "มีในบทความ: รถออกจากวัดในหมู่ 2, 5 และ 7", "C": "มีในบทความ: หมอและพยาบาลจากโรงพยาบาลอำเภอ", "D": "มีในบทความ: 8.00–12.00 น."},
    "ข้อ NOT: หาตัวเลือกในบทความทีละตัว เจอแล้วตัด (van, doctors, 12:00) ตัวที่หาไม่เจอคือคำตอบ", "narrow"),
  ]),
]
G06_M = [
 ("MG01", "email", "To: Ms. Kanya Somboon | From: Muang District Office | Subject: Your business license application",
  "Dear Ms. Kanya,\n\nThank you for your application for a food shop license, which we received on 3 March. After checking your documents, we found that your application is not yet complete. A copy of the rental agreement for your shop is missing.\n\nPlease send this document within 15 days of the date of this email. You may send a scanned copy by email to this address or bring a copy to Counter 4 at the district office between 8:30 a.m. and 4:30 p.m. on weekdays.\n\nIf we do not receive the document within this time, your application will be cancelled and you will need to apply again. Once your application is complete, it usually takes about ten working days to issue the license.\n\nSincerely,\nLicensing Section, Muang District Office",
  [("M01", "S1", "main_idea_purpose", 3, "Why did the district office write to Ms. Kanya?",
    ["To tell her that a document is missing", "To give her a food shop license", "To invite her to open a shop", "To ask her to pay a fee"], "A",
    "ย่อหน้าแรก: your application is not yet complete ... is missing จึงเขียนมาแจ้งว่าเอกสารขาด",
    {"B": "ยังออกใบอนุญาตไม่ได้เพราะเอกสารไม่ครบ", "C": "เธอเป็นคนยื่นขออนุญาตเอง ไม่ได้ถูกเชิญ", "D": "ไม่ได้พูดถึงค่าธรรมเนียม"},
    T_S1, "strategy"),
   ("M02", "S3", "detail", 4, "What does Ms. Kanya need to send?",
    ["Her ID card", "A copy of her shop's rental contract", "A photo of her shop", "Her food safety certificate"], "B",
    "A copy of the rental agreement for your shop is missing คำตอบเปลี่ยน agreement เป็น contract",
    {"A": "ไม่ได้ขอบัตรประชาชน", "C": "ไม่ได้ขอรูปร้าน", "D": "ไม่ได้พูดถึงใบรับรองความปลอดภัยอาหาร"},
    "scan หา missing แล้วเทียบคำ rental agreement = rental contract", "strategy"),
   ("M03", "S2", "detail", 4, "How long does Ms. Kanya have to send the document?",
    ["Ten working days", "Until 3 March", "15 days", "Until 4:30 p.m. today"], "C",
    "Please send this document within 15 days of the date of this email",
    {"A": "10 วันทำการคือเวลาออกใบอนุญาตหลังเอกสารครบ", "B": "3 มีนาคมคือวันที่ได้รับใบสมัคร", "D": "16.30 น. คือเวลาปิดเคาน์เตอร์"},
    "คำถาม How long + send → scan หา within ระวังตัวเลขอื่นที่เป็นเรื่องอื่น (ten working days, 3 March)", "strategy"),
   ("M04", "S3", "detail", 5, "What will happen if the document does not arrive in time?",
    ["She will pay a fine.", "The license will take longer.", "Counter 4 will call her.", "She will have to apply again."], "D",
    "your application will be cancelled and you will need to apply again",
    {"A": "ไม่ได้พูดถึงค่าปรับ", "B": "ถ้าไม่ส่งตามเวลา ใบสมัครจะถูกยกเลิก ไม่ใช่แค่ล่าช้า", "C": "Counter 4 เป็นจุดส่งเอกสาร ไม่ได้บอกว่าจะโทรหา"},
    "scan หา If we do not receive อ่านประโยคนั้นจนจบ คำตอบคือส่วนท้ายประโยค (apply again)", "strategy"),
  ]),
 ("MG02", "notice", "Provincial Waterworks: Water supply interruption",
  "NOTICE: WATER SUPPLY INTERRUPTION\n\nThe Provincial Waterworks Authority will repair a main water pipe on Tuesday, 21 October. Water supply will be stopped from 9:00 a.m. to 5:00 p.m. in Zones 3 and 4, including the market area and the district hospital.\n\nResidents in these areas are advised to store enough water for drinking and cooking before 9:00 a.m. The hospital has its own water tank and will not be affected.\n\nA water truck will be parked in front of Wat Si Mueang from 10:00 a.m. to 4:00 p.m. Please bring your own containers. Water pressure may be low for a few hours after the repair is finished.\n\nWe apologize for any inconvenience. For more information, please call 1662.",
  [("M05", "S1", "main_idea_purpose", 3, "Why will the water supply be stopped?",
    ["Because the water is unsafe to drink", "Because a main pipe will be repaired", "Because the market is closing", "Because the hospital needs more water"], "B",
    "ประโยคแรก: will repair a main water pipe",
    {"A": "ไม่ได้บอกว่าน้ำไม่ปลอดภัย", "C": "ตลาดเป็นแค่พื้นที่ที่น้ำไม่ไหล", "D": "โรงพยาบาลมีแท็งก์น้ำของตัวเอง ไม่ได้ต้องการน้ำเพิ่ม"},
    "ข้อเหตุผลหลักของประกาศ → อ่านประโยคแรก ประกาศราชการมักบอกเหตุผลก่อนรายละเอียด", "strategy"),
   ("M06", "S2", "inference", 4, "For how long will there be no water in Zones 3 and 4?",
    ["Eight hours", "Six hours", "Nine hours", "A few hours"], "A",
    "9:00 a.m. ถึง 5:00 p.m. = 8 ชั่วโมง",
    {"B": "6 ชั่วโมงคือเวลาที่รถน้ำจอด (10:00–16:00)", "C": "นับผิด 9 คือเวลาเริ่ม ไม่ใช่จำนวนชั่วโมง", "D": "a few hours คือช่วงที่น้ำอาจไหลอ่อนหลังซ่อมเสร็จ"},
    "คำตอบต้องคำนวณ: scan หาเวลาหยุดน้ำ (9:00–5:00) แล้วนับ ระวังช่วงเวลาอื่น (รถน้ำ 10:00–4:00)", "strategy"),
   ("M07", "S3", "detail", 4, "What are residents advised to do?",
    ["Go to the hospital for water", "Call 1662 before 9:00 a.m.", "Keep water ready in advance", "Buy new containers"], "C",
    "Residents ... are advised to store enough water ... before 9:00 a.m. คำตอบเปลี่ยน store เป็น keep water ready in advance",
    {"A": "โรงพยาบาลไม่ได้แจกน้ำ แค่มีแท็งก์ของตัวเอง", "B": "1662 เป็นเบอร์สอบถาม ไม่ได้บอกให้โทรก่อน 9 โมง", "D": "ให้นำภาชนะของตัวเองมา ไม่ได้บอกให้ซื้อใหม่"},
    "scan หา advised แล้วเทียบคำ: store water before 9:00 = keep water ready in advance", "strategy"),
   ("M08", "S5", "not_true", 5, "What is NOT true about the water truck?",
    ["It will be in front of a temple.", "People should bring their own containers.", "It will stay until 4:00 p.m.", "It will go to the district hospital."], "D",
    "ประกาศบอกว่ารถน้ำจอดหน้าวัดศรีเมือง 10.00–16.00 น. และให้นำภาชนะมาเอง แต่ไม่ได้บอกว่าไปโรงพยาบาล",
    {"A": "จริง: in front of Wat Si Mueang", "B": "จริง: Please bring your own containers", "C": "จริง: from 10:00 a.m. to 4:00 p.m."},
    "ข้อ NOT: เทียบตัวเลือกกับย่อหน้าที่ 3 ทีละตัว 3 ตัวที่เจอคือตัวที่ตัดทิ้ง", "narrow"),
  ]),
]

write("G04", G04_RULES, sentence_items("G04", "practice", "grammar", "agreement_passive", G04_P),
      sentence_items("G04", "minitest", "grammar", "agreement_passive", G04_M),
      "timed: 8 items, 6 min 0 s total (45 s per item, the ก.พ. pace); pass 6/8")
write("G05", G05_RULES, sentence_items("G05", "practice", "vocabulary", "vocabulary", G05_P),
      sentence_items("G05", "minitest", "vocabulary", "vocabulary", G05_M),
      "timed: 8 items, 6 min 0 s total (45 s per item, the ก.พ. pace); pass 6/8")
write("G06", G06_RULES, reading_sets("G06", "practice", G06_P), reading_sets("G06", "minitest", G06_M),
      "timed: 2 passages, 8 items, 9 min 0 s total (about 1 min per item); pass 6/8", part=7, groups=True)
