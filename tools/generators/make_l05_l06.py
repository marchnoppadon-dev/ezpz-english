"""Write L05 (tenses) and L06 (office vocabulary) Part 5 item sets."""
import json
from pathlib import Path

BASE = Path(r"D:\ClaudeCode\ezpz-english\course\toeic-foundation\lessons")
CEFR = lambda l: "A2" if l <= 3 else "B1" if l <= 5 else "B2"

# (id, rule, level, domain, stem, [A,B,C,D], key, rationale, {letter: note})
L05P = [
 ("P01", "T2", 2, "office_meetings", "The marketing team ______ the new product last Tuesday.", ["launch", "launched", "will launch", "launches"], "B",
  "last Tuesday บอกอดีต ใช้ past simple: launched", {"A": "ช่อง 1 ใช้กับปัจจุบัน", "C": "will ใช้กับอนาคต", "D": "เติม s ใช้กับปัจจุบัน"}),
 ("P02", "T1", 2, "travel_hotels", "The hotel shuttle bus ______ guests to the airport every hour.", ["take", "taking", "takes", "taken"], "C",
  "every hour บอกสิ่งที่ทำเป็นประจำ ใช้ present simple ประธานเอกพจน์ (bus) จึงเติม s: takes", {"A": "ประธานเอกพจน์ต้องเติม s", "B": "V-ing ใช้เป็นกริยาหลักไม่ได้ถ้าไม่มี is", "D": "V3 ใช้เป็นกริยาหลักไม่ได้ถ้าไม่มี has/is"}),
 ("P03", "T3", 3, "purchasing_orders", "We ______ the order to your office tomorrow morning.", ["will deliver", "delivered", "have delivered", "delivering"], "A",
  "tomorrow บอกอนาคต ใช้ will + V1", {"B": "อดีต", "C": "present perfect ใช้กับ tomorrow ไม่ได้", "D": "ขาดกริยาช่วย"}),
 ("P04", "T5", 3, "technology_it", "The IT team ______ the new software at the moment.", ["install", "installed", "has installed", "is installing"], "D",
  "at the moment = ตอนนี้ ใช้ present continuous: is installing", {"A": "ประธาน team เป็นเอกพจน์ และไม่บอกว่ากำลังทำ", "B": "อดีต", "C": "ทำเสร็จแล้ว ไม่เข้ากับ at the moment"}),
 ("P05", "T4", 3, "hr_recruiting", "Ms. Kim ______ at the company since 2019.", ["works", "worked", "has worked", "will work"], "C",
  "since 2019 = ตั้งแต่ปี 2019 จนถึงตอนนี้ ใช้ present perfect: has worked", {"A": "ไม่บอกช่วงเวลาต่อเนื่อง", "B": "past simple ใช้กับ since ไม่ได้", "D": "อนาคต"}),
 ("P06", "T6", 4, "shipping_logistics", "All packages ______ before they leave the warehouse.", ["inspect", "inspecting", "are inspecting", "are inspected"], "D",
  "กล่องพัสดุเป็นสิ่งที่ถูกตรวจ จึงใช้ passive: are inspected", {"A": "active: กล่องตรวจเองไม่ได้", "B": "ขาดกริยาช่วย", "C": "active: กล่องกำลังตรวจ ความหมายผิด"}),
 ("P07", "T3", 4, "dining_catering", "Please call the restaurant when you ______ at the station.", ["arrive", "will arrive", "arrived", "arriving"], "A",
  "หลัง when ที่พูดถึงอนาคต ใช้ present simple ไม่ใช้ will: when you arrive", {"B": "หลัง when/after/before ห้ามใช้ will", "C": "อดีต", "D": "ขาดกริยาช่วย"}),
 ("P08", "T2", 4, "finance_budget", "Sales ______ by 12 percent in the third quarter of last year.", ["rise", "rose", "have risen", "will rise"], "B",
  "last year บอกอดีตที่จบแล้ว ใช้ past simple: rose (rise - rose - risen)", {"A": "ปัจจุบัน", "C": "present perfect ใช้กับเวลาในอดีตที่ระบุชัดไม่ได้", "D": "อนาคต"}),
 ("P09", "T4", 5, "office_facilities", "So far this year, the company ______ three new branches.", ["opens", "opened", "will open", "has opened"], "D",
  "so far this year = ถึงตอนนี้ในปีนี้ (ยังไม่จบ) ใช้ present perfect: has opened", {"A": "ไม่ใช่สิ่งที่ทำเป็นประจำ", "B": "past simple ไม่เข้ากับ so far", "C": "อนาคต"}),
 ("P10", "T6", 5, "manufacturing", "The new safety rules ______ to all factory workers next week.", ["will be explained", "will explain", "explained", "are explaining"], "A",
  "กฎถูกอธิบาย (passive) ในอนาคต (next week): will be explained", {"B": "active: กฎอธิบายเองไม่ได้", "C": "อดีต", "D": "active และเป็นปัจจุบัน"}),
 ("P11", "T5", 5, "customer_service", "While the manager ______ with a customer, the phone rang.", ["talked", "is talking", "was talking", "talks"], "C",
  "เหตุการณ์ที่กำลังเกิดในอดีตแล้วมีอีกเหตุการณ์แทรก (the phone rang) ใช้ past continuous: was talking", {"A": "ไม่บอกว่ากำลังทำอยู่ตอนนั้น", "B": "ปัจจุบัน ไม่เข้ากับ rang", "D": "ปัจจุบัน"}),
 ("P12", "T6", 6, "marketing_sales", "The results of the customer survey ______ at yesterday's meeting.", ["presented", "were presented", "have presented", "are presenting"], "B",
  "ผลสำรวจถูกนำเสนอ (passive) เมื่อวาน (อดีต): were presented", {"A": "active: ผลสำรวจนำเสนอเองไม่ได้", "C": "active และไม่ใช่อดีต", "D": "active และเป็นปัจจุบัน"}),
 ("P13", "T6", 6, "housing_property", "The building ______ by the city inspector twice since it opened.", ["has been inspected", "inspected", "was inspecting", "inspects"], "A",
  "since + ถูกตรวจ (มี by the city inspector) ใช้ present perfect passive: has been inspected", {"B": "active และ past simple ใช้กับ since ไม่ได้", "C": "active: ตึกตรวจเองไม่ได้", "D": "active ปัจจุบัน"}),
 ("P14", "T1", 4, "health_clinic", "The clinic usually ______ at 8 a.m., but it opens later on holidays.", ["open", "opens", "opened", "is opening"], "B",
  "usually บอกสิ่งที่เป็นประจำ ใช้ present simple ประธานเอกพจน์: opens", {"A": "ต้องเติม s", "C": "อดีต ไม่เข้ากับ usually และประโยคหลังที่เป็นปัจจุบัน", "D": "กำลังเกิดขึ้น ไม่ใช่ประจำ"}),
]
L05M = [
 ("M01", "T2", 3, "entertainment_community", "The city ______ its first jazz festival in 2015.", ["hold", "held", "has held", "holds"], "B",
  "in 2015 = อดีตที่ระบุชัด ใช้ past simple: held", {"A": "ปัจจุบัน", "C": "present perfect ใช้กับปีในอดีตที่ระบุไม่ได้", "D": "ปัจจุบัน"}),
 ("M02", "T1", 3, "office_meetings", "The sales team ______ every Monday morning to review the weekly targets.", ["meet", "met", "meeting", "meets"], "D",
  "every Monday = ประจำ ใช้ present simple ประธานเอกพจน์ (team): meets", {"A": "ต้องเติม s", "B": "อดีต", "C": "ขาดกริยาช่วย"}),
 ("M03", "T4", 4, "hr_recruiting", "Mr. Lee ______ in the accounting department for over ten years.", ["has worked", "works", "will work", "working"], "A",
  "for over ten years (จนถึงตอนนี้) ใช้ present perfect: has worked", {"B": "ไม่บอกช่วงเวลาต่อเนื่อง", "C": "อนาคต", "D": "ขาดกริยาช่วย"}),
 ("M04", "T3", 4, "travel_hotels", "If the weather is good, the flight ______ on time.", ["leave", "left", "will leave", "leaving"], "C",
  "If + present simple, ประโยคหลังใช้ will: will leave", {"A": "ประธานเอกพจน์และควรเป็นอนาคต", "B": "อดีต", "D": "ขาดกริยาช่วย"}),
 ("M05", "T6", 4, "purchasing_orders", "Your order ______ yesterday and should arrive within three days.", ["shipped", "was shipped", "is shipping", "ships"], "B",
  "คำสั่งซื้อถูกส่ง (passive) เมื่อวาน: was shipped", {"A": "active: order ส่งเองไม่ได้", "C": "active ปัจจุบัน", "D": "active ปัจจุบัน"}),
 ("M06", "T5", 5, "technology_it", "Our technicians ______ the network when the power went out.", ["were upgrading", "upgrade", "upgraded", "are upgrading"], "A",
  "กำลังทำอยู่ในอดีตแล้วไฟดับแทรก ใช้ past continuous: were upgrading", {"B": "ปัจจุบัน", "C": "ไม่บอกว่ากำลังทำตอนไฟดับ", "D": "ปัจจุบัน"}),
 ("M07", "T3", 5, "shipping_logistics", "Once the shipment ______, we will send you a confirmation email.", ["will arrive", "arrived", "arriving", "arrives"], "D",
  "หลัง once ที่พูดถึงอนาคต ใช้ present simple: arrives", {"A": "หลัง once ห้ามใช้ will", "B": "อดีต", "C": "ขาดกริยาช่วย"}),
 ("M08", "T4", 5, "finance_budget", "The company's profits ______ steadily since the new CEO joined.", ["increase", "have increased", "increased", "will increase"], "B",
  "since + เหตุการณ์ในอดีต ใช้ present perfect: have increased", {"A": "ไม่บอกช่วงเวลา", "C": "past simple ใช้กับ since ไม่ได้", "D": "อนาคต"}),
 ("M09", "T6", 6, "housing_property", "The old warehouse ______ into apartments next year.", ["will convert", "converted", "will be converted", "is converting"], "C",
  "โกดังถูกดัดแปลง (passive) ในอนาคต: will be converted", {"A": "active: โกดังดัดแปลงเองไม่ได้", "B": "อดีต", "D": "active ปัจจุบัน"}),
 ("M10", "T6", 6, "health_clinic", "More than 500 patients ______ at the new clinic since it opened in March.", ["have been treated", "treated", "are treating", "treat"], "A",
  "ผู้ป่วยถูกรักษา (passive) + since: have been treated", {"B": "past simple ใช้กับ since ไม่ได้ และอ่านเป็น active", "C": "active: ผู้ป่วยกำลังรักษาคนอื่น", "D": "active ปัจจุบัน"}),
]

L06P = [
 ("P01", "W1", 2, "office_meetings", "Please ______ a meeting room for Thursday afternoon.", ["book", "read", "write", "open"], "A",
  "book a room = จองห้อง", {"B": "read = อ่าน", "C": "write = เขียน", "D": "open = เปิด ใช้กับห้องที่จองไม่ได้"}),
 ("P02", "W2", 2, "office_facilities", "The photocopier on the second floor is out of ______ today.", ["work", "order", "time", "date"], "B",
  "out of order = เสีย ใช้งานไม่ได้", {"A": "out of work = ตกงาน", "C": "out of time = หมดเวลา", "D": "out of date = ล้าสมัย"}),
 ("P03", "W3", 3, "hr_recruiting", "Please ______ the attached form and return it by Friday.", ["fill in", "turn on", "look at", "give up"], "A",
  "fill in a form = กรอกแบบฟอร์ม", {"B": "turn on = เปิดเครื่อง", "C": "look at = ดู ไม่เข้ากับ return it", "D": "give up = เลิก"}),
 ("P04", "W1", 3, "office_meetings", "The quarterly meeting has been ______ until next Wednesday.", ["postponed", "canceled", "attended", "scheduled"], "A",
  "postpone until = เลื่อนไปจนถึง (until บอกว่าเลื่อน)", {"B": "canceled = ยกเลิก ใช้กับ until ไม่ได้", "C": "attended = เข้าร่วม", "D": "scheduled until ความหมายไม่เข้า"}),
 ("P05", "W4", 3, "finance_budget", "All travel expenses must be ______ by your department manager.", ["approved", "applied", "appeared", "arrived"], "A",
  "approve expenses = อนุมัติค่าใช้จ่าย", {"B": "apply ต้องมี for/to", "C": "appear = ปรากฏ", "D": "arrive = มาถึง"}),
 ("P06", "W3", 4, "office_facilities", "Visitors must ______ in at the front desk before entering the building.", ["sign", "write", "draw", "fill"], "A",
  "sign in = ลงชื่อเข้า", {"B": "write in ไม่ใช่วลีนี้", "C": "draw in = ดึงดูด", "D": "fill in ต้องมีกรรม เช่น fill in a form"}),
 ("P07", "W2", 4, "technology_it", "Please ______ your password every three months for security reasons.", ["update", "upgrade", "uphold", "upload"], "A",
  "update a password = เปลี่ยนรหัสผ่านให้เป็นปัจจุบัน", {"B": "upgrade = อัปเกรดระบบหรือเครื่อง", "C": "uphold = ยึดถือ", "D": "upload = อัปโหลดไฟล์"}),
 ("P08", "W4", 4, "office_meetings", "Mr. Tan will ______ the meeting in place of the director.", ["chair", "seat", "table", "desk"], "A",
  "chair a meeting = เป็นประธานการประชุม", {"B": "seat = จัดที่นั่ง", "C": "table a proposal = เสนอวาระ ไม่ใช้กับ meeting ในความหมายนี้", "D": "desk ไม่ใช้เป็นกริยา"}),
 ("P09", "W5", 5, "purchasing_orders", "Please submit the report ______ the end of the month.", ["by", "until", "since", "during"], "A",
  "by + เวลา = ภายใน (เส้นตาย) ใช้กับ submit", {"B": "until ใช้กับสิ่งที่ทำต่อเนื่อง", "C": "since ใช้กับ present perfect", "D": "during ใช้กับช่วงเวลา"}),
 ("P10", "W5", 5, "office_meetings", "Could you ______ me a copy of the agenda before the meeting?", ["send", "say", "tell", "speak"], "A",
  "send someone a copy = ส่งสำเนาให้", {"B": "say ไม่มีกรรมคนตามหลังโดยตรง", "C": "tell me a copy ไม่ใช่", "D": "speak = พูด"}),
 ("P11", "W6", 5, "hr_recruiting", "The new employee ______ will take place in the main conference room.", ["orientation", "direction", "location", "position"], "A",
  "employee orientation = การปฐมนิเทศพนักงาน", {"B": "direction = ทิศทาง", "C": "location = สถานที่ (take place in ... ซ้ำความ)", "D": "position = ตำแหน่งงาน"}),
 ("P12", "W6", 6, "office_facilities", "Due to ______ work, the east elevator will be closed on Saturday.", ["maintenance", "maintain", "remaining", "attendance"], "A",
  "maintenance work = งานซ่อมบำรุง", {"B": "maintain เป็นกริยา", "C": "remaining = ที่เหลือ", "D": "attendance = การเข้าร่วม"}),
 ("P13", "W4", 6, "finance_budget", "The finance team needs the final ______ by Monday to prepare the budget.", ["figures", "faces", "facts", "forms"], "A",
  "figures = ตัวเลข (final figures = ตัวเลขสุดท้าย)", {"B": "faces = ใบหน้า", "C": "facts ไม่ใช้กับ final ... to prepare the budget ในความหมายตัวเลข", "D": "forms = แบบฟอร์ม ไม่สื่อถึงตัวเลขงบ"}),
 ("P14", "W2", 6, "technology_it", "Employees should ______ all confidential documents in the locked cabinet.", ["store", "stay", "stand", "stop"], "A",
  "store documents = เก็บเอกสาร", {"B": "stay = อยู่", "C": "stand = ยืน", "D": "stop = หยุด"}),
]
L06M = [
 ("M01", "W1", 3, "office_meetings", "Ms. Garcia called to ______ her appointment for 2 p.m. tomorrow.", ["confirm", "conform", "contain", "consist"], "A",
  "confirm an appointment = ยืนยันนัด", {"B": "conform = ทำตาม (กฎ)", "C": "contain = บรรจุ", "D": "consist ต้องมี of"}),
 ("M02", "W2", 3, "office_facilities", "The printer is out of paper, so please ______ the tray.", ["refill", "repeat", "reply", "remind"], "A",
  "refill the tray = เติมถาดกระดาษ", {"B": "repeat = ทำซ้ำ", "C": "reply = ตอบกลับ", "D": "remind = เตือน"}),
 ("M03", "W3", 4, "hr_recruiting", "Please ______ your résumé to the human resources department by email.", ["forward", "foreword", "forget", "form"], "A",
  "forward = ส่งต่อ", {"B": "foreword = คำนำหนังสือ", "C": "forget = ลืม", "D": "form = ก่อตั้ง"}),
 ("M04", "W4", 4, "office_meetings", "The director asked everyone to ______ their phones during the presentation.", ["turn off", "turn up", "turn over", "turn into"], "A",
  "turn off = ปิด", {"B": "turn up = เพิ่มเสียง/ปรากฏตัว", "C": "turn over = พลิก", "D": "turn into = กลายเป็น"}),
 ("M05", "W5", 4, "purchasing_orders", "We need to ______ more office supplies before the end of the week.", ["order", "make", "take", "do"], "A",
  "order supplies = สั่งซื้ออุปกรณ์", {"B": "make supplies = ผลิต", "C": "take supplies = เอาไป", "D": "do ไม่ใช้กับ supplies"}),
 ("M06", "W1", 5, "office_meetings", "The ______ for Friday's meeting includes a budget review and a staff update.", ["agenda", "calendar", "schedule", "minutes"], "A",
  "agenda = วาระการประชุม (สิ่งที่จะคุย)", {"B": "calendar = ปฏิทิน", "C": "schedule = ตารางเวลา ไม่บอกหัวข้อ", "D": "minutes = บันทึกการประชุมหลังประชุม"}),
 ("M07", "W6", 5, "office_facilities", "Staff members must show their ID ______ to enter the server room.", ["badges", "bags", "bills", "boxes"], "A",
  "ID badge = บัตรพนักงาน", {"B": "bags = กระเป๋า", "C": "bills = ใบแจ้งหนี้", "D": "boxes = กล่อง"}),
 ("M08", "W3", 5, "hr_recruiting", "Applicants should ______ a cover letter with their application.", ["include", "involve", "invite", "invest"], "A",
  "include = แนบรวมไว้ด้วย", {"B": "involve = เกี่ยวข้อง", "C": "invite = เชิญ", "D": "invest = ลงทุน"}),
 ("M09", "W6", 6, "office_meetings", "Mr. Park will ______ the minutes of the meeting to all participants.", ["distribute", "discuss", "describe", "decide"], "A",
  "distribute = แจกจ่าย (distribute the minutes)", {"B": "discuss = อภิปราย ไม่ใช้กับ to all participants", "C": "describe = บรรยาย", "D": "decide = ตัดสินใจ"}),
 ("M10", "W4", 6, "finance_budget", "Please keep all ______ for business expenses so that you can be reimbursed.", ["receipts", "recipes", "receptions", "recipients"], "A",
  "receipts = ใบเสร็จ (be reimbursed = ได้รับเงินคืน)", {"B": "recipes = สูตรอาหาร", "C": "receptions = งานเลี้ยงรับรอง", "D": "recipients = ผู้รับ"}),
]


def shuffle_keys(rows, keys):
    """Move the correct option to the target key letter (L06 rows are written with the key at A)."""
    out = []
    for row, target in zip(rows, keys):
        iid, rule, lvl, dom, stem, opts, key, why, notes = row
        if key == target:
            out.append(row)
            continue
        letters = "ABCD"
        ki, ti = letters.index(key), letters.index(target)
        opts = opts[:]
        opts[ki], opts[ti] = opts[ti], opts[ki]
        new_notes = {}
        for l, n in notes.items():
            j = letters.index(l)
            j = ti if j == ki else ki if j == ti else j
            new_notes[letters[j]] = n
        out.append((iid, rule, lvl, dom, stem, opts, target, why, dict(sorted(new_notes.items()))))
    return out


L06P = shuffle_keys(L06P, "ABCADBCDBCADCB")
L06M = shuffle_keys(L06M, "CABDACBDAB")


def write(lesson, name, set_id, mode, rows, qtype):
    items = []
    for iid, rule, lvl, dom, stem, opts, key, why, notes in rows:
        items.append({"item_id": f"{set_id}{iid[1:]}", "part": 5, "skill": "reading", "question_type": qtype, "rule": rule,
                      "difficulty_level": lvl, "cefr": CEFR(lvl), "domain": dom, "stem": stem,
                      "options": dict(zip("ABCD", opts)), "key": key,
                      "distractor_types": {l: ("grammar" if qtype == "tense_voice_agreement" else "collocation") for l in "ABCD" if l != key},
                      "rationale_th": why, "distractor_notes_th": notes, "status": "draft", "pool": "course"})
    d = BASE / lesson
    d.mkdir(exist_ok=True)
    (d / f"{name}.json").write_text(json.dumps({"set_id": set_id, "lesson": lesson, "part": 5, "version": 1, "created": "2026-11-26",
                                                "mode": mode, "items": items}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


PM = "practice: untimed, instant feedback, adaptive order (start level 3, +1 after 2 right, -1 after a wrong)"
MM = "timed: 10 items, 3 min 30 s total (21 s per item, real Part 5 pace); pass 7/10"
write("L05", "practice", "FND-L05-P", PM, L05P, "tense_voice_agreement")
write("L05", "minitest", "FND-L05-M", MM, L05M, "tense_voice_agreement")
write("L06", "practice", "FND-L06-P", PM, L06P, "vocabulary_collocation")
write("L06", "minitest", "FND-L06-M", MM, L06M, "vocabulary_collocation")
print("ok")

