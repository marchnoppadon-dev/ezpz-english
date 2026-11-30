"""Week-8 lessons: L22 (paraphrase, Part 5 format), L23 (mixed review set for the repair step)."""
import json
from pathlib import Path

BASE = Path(r"D:\ClaudeCode\ezpz-english\course\toeic-foundation\lessons")
src = Path(__file__).with_name("make_wk3.py").read_text(encoding="utf-8")
ns = {}
exec(src.split('W = "wrong_q_type"')[0], ns)
place = ns["place"]
CEFR = lambda l: "A2" if l <= 3 else "B1" if l <= 5 else "B2"
QT = {"PA1": "vocabulary_collocation", "PA2": "vocabulary_collocation", "PA3": "vocabulary_collocation", "PA4": "vocabulary_collocation",
      "M1": "word_form", "M2": "tense_voice_agreement", "M3": "pronoun_determiner", "M4": "conjunction_connector",
      "M5": "pronoun_determiner", "M6": "vocabulary_collocation"}
DT = {"vocabulary_collocation": "meaning", "word_form": "word_form"}


def part5(lesson, name, set_id, mode, rows, keys):
    items = []
    for k, (iid, rule, lvl, dom, stem, opts, why, notes) in enumerate(rows):
        qt = QT[rule]
        o, nt, dt = place(opts, [None] + notes, [None] + [DT.get(qt, "grammar")] * 3, keys[k], "ABCD")
        items.append({"item_id": f"{set_id}{iid[1:]}", "part": 5, "skill": "reading", "question_type": qt, "rule": rule,
                      "difficulty_level": lvl, "cefr": CEFR(lvl), "domain": dom, "stem": stem, "options": o, "key": keys[k],
                      "distractor_types": dt, "rationale_th": why, "distractor_notes_th": nt, "status": "draft", "pool": "course"})
    (BASE / lesson).mkdir(exist_ok=True)
    (BASE / lesson / f"{name}.json").write_text(json.dumps(
        {"set_id": set_id, "lesson": lesson, "part": 5, "version": 1, "created": "2026-11-26", "mode": mode, "items": items},
        ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


L22P = [
 ("P01", "PA1", 2, "marketing_sales", "\"We need to push back the product launch.\" = We need to ______ the product launch.", ["postpone", "cancel", "announce", "speed up"],
  "push back = เลื่อนออกไป = postpone", ["cancel = ยกเลิก ไม่จัดเลย", "announce = ประกาศ", "speed up = เร่ง ความหมายกลับกัน"]),
 ("P02", "PA2", 2, "technology_it", "\"My laptop stopped working.\" = A ______ is not working.", ["device", "desk", "document", "delivery"],
  "laptop เป็นอุปกรณ์ชนิดหนึ่ง (คำแคบ → คำกว้าง device)", ["desk = โต๊ะ", "document = เอกสาร", "delivery = การส่งของ"]),
 ("P03", "PA3", 3, "purchasing_orders", "\"We can deliver it at no extra cost.\" = Delivery is ______.", ["free", "expensive", "late", "required"],
  "at no extra cost = ไม่เสียเงินเพิ่ม = free", ["ความหมายกลับกัน", "ไม่ได้พูดถึงเวลา", "required = ต้องมี ความหมายไม่ตรง"]),
 ("P04", "PA1", 3, "hr_recruiting", "\"She turned down the job offer.\" = She ______ the job offer.", ["rejected", "accepted", "wrote", "changed"],
  "turn down = ปฏิเสธ = reject", ["ความหมายกลับกัน", "ไม่ได้เขียน", "ไม่ได้เปลี่ยน"]),
 ("P05", "PA2", 3, "dining_catering", "\"The chef wants to add salmon and tuna to the menu.\" = The chef wants to add ______ to the menu.", ["seafood", "vegetables", "desserts", "drinks"],
  "salmon, tuna = ปลา → คำกว้าง seafood", ["ผัก", "ของหวาน", "เครื่องดื่ม"]),
 ("P06", "PA1", 3, "office_meetings", "\"Can you look into the problem?\" = Can you ______ the problem?", ["investigate", "ignore", "cause", "report"],
  "look into = ตรวจสอบ = investigate", ["ignore = ไม่สนใจ กลับกัน", "cause = ทำให้เกิด", "report = รายงาน ยังไม่ใช่การตรวจสอบ"]),
 ("P07", "PA3", 4, "finance_budget", "\"Our sales went up by 20 percent.\" = Sales ______.", ["increased", "decreased", "stopped", "stayed the same"],
  "went up = increased", ["ลดลง กลับกัน", "หยุด", "เท่าเดิม"]),
 ("P08", "PA1", 4, "customer_service", "\"Please fill out this form.\" = Please ______ this form.", ["complete", "sign", "print", "read"],
  "fill out = กรอกให้ครบ = complete", ["sign = เซ็น เป็นแค่ส่วนหนึ่ง", "print = พิมพ์", "read = อ่าน"]),
 ("P09", "PA4", 4, "travel_hotels", "\"The flight did not leave on time.\" = The flight was ______.", ["delayed", "canceled", "early", "full"],
  "did not leave on time = ออกช้า = delayed", ["canceled = ไม่ได้บิน ไม่ใช่แค่ช้า", "early = กลับกัน", "full = ที่นั่งเต็ม"]),
 ("P10", "PA2", 4, "shipping_logistics", "\"Your boxes, envelopes, and labels have been shipped.\" = Your ______ have been shipped.", ["supplies", "payments", "furniture", "tickets"],
  "กล่อง ซอง ฉลาก = supplies (ของใช้สำนักงาน)", ["การชำระเงิน", "เฟอร์นิเจอร์", "ตั๋ว"]),
 ("P11", "PA3", 4, "hr_recruiting", "\"He has worked here for ten years.\" = He is an ______ employee.", ["experienced", "temporary", "new", "part-time"],
  "ทำงานมา 10 ปี = มีประสบการณ์", ["temporary = ชั่วคราว", "new = ใหม่ กลับกัน", "ไม่ได้บอกเวลาทำงาน"]),
 ("P12", "PA1", 5, "manufacturing", "\"We need to cut down on waste.\" = We need to ______ waste.", ["reduce", "measure", "collect", "sell"],
  "cut down on = ลด = reduce", ["measure = วัด", "collect = เก็บรวบรวม", "sell = ขาย"]),
 ("P13", "PA4", 5, "housing_property", "\"The apartment is not far from the station.\" = The apartment is ______ the station.", ["close to", "across from", "inside", "far from"],
  "not far from = close to", ["across from = ฝั่งตรงข้าม ระบุมากเกินที่ประโยคบอก", "inside = ข้างใน", "ตัดคำว่า not ทิ้ง ความหมายกลับกัน"]),
 ("P14", "PA3", 5, "office_facilities", "\"The elevator will be out of order until Friday.\" = The elevator will be ______ until Friday.", ["unavailable", "crowded", "cleaned", "installed"],
  "out of order = เสีย ใช้ไม่ได้ = unavailable", ["crowded = คนแน่น", "cleaned = ทำความสะอาด", "installed = ติดตั้ง"]),
 ("P15", "PA1", 5, "marketing_sales", "\"Let's go over the results together.\" = Let's ______ the results together.", ["review", "celebrate", "publish", "ignore"],
  "go over = ทบทวน ดูอย่างละเอียด = review", ["celebrate = ฉลอง", "publish = เผยแพร่", "ignore = เพิกเฉย"]),
 ("P16", "PA2", 5, "entertainment_community", "\"Guitars, drums, and pianos are on sale.\" = ______ are on sale.", ["Musical instruments", "Office supplies", "Sports goods", "Kitchen tools"],
  "กีตาร์ กลอง เปียโน = เครื่องดนตรี", ["ของใช้สำนักงาน", "อุปกรณ์กีฬา", "อุปกรณ์ครัว"]),
 ("P17", "PA4", 6, "finance_budget", "\"The project did not go over budget.\" = The project ______.", ["stayed within its budget", "cost more than planned", "was canceled", "received more money"],
  "did not go over budget = ไม่เกินงบ", ["ตัด not ทิ้ง ความหมายกลับกัน", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"]),
 ("P18", "PA1", 6, "hr_recruiting", "\"Ms. Ito will take over the team next month.\" = Ms. Ito will ______ the team next month.", ["start leading", "leave", "join as a trainee", "visit"],
  "take over = รับช่วงดูแล = เริ่มเป็นผู้นำ", ["leave = ออกจาก กลับกัน", "trainee = ผู้ฝึกงาน ไม่ใช่ผู้นำ", "visit = แค่มาเยี่ยม"]),
 ("P19", "PA3", 6, "customer_service", "\"Our store is open around the clock.\" = The store is open ______.", ["24 hours a day", "every weekend", "only in the morning", "around the city"],
  "around the clock = ตลอด 24 ชั่วโมง", ["ไม่ได้บอกวัน", "กลับกัน", "around ซ้ำ แต่ความหมายต่าง"]),
 ("P20", "PA4", 6, "technology_it", "\"None of the files were lost.\" = All of the files were ______.", ["kept safely", "deleted", "sent out", "printed"],
  "None ... lost = ทุกไฟล์ยังอยู่ = kept safely", ["deleted = หาย ความหมายกลับกัน", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"]),
]
L22M = [
 ("M01", "PA1", 3, "office_meetings", "\"The meeting was called off.\" = The meeting was ______.", ["canceled", "postponed", "recorded", "shortened"],
  "call off = ยกเลิก", ["postpone = เลื่อน (put off) คนละคำกับ call off", "recorded = บันทึก", "shortened = ทำให้สั้นลง"]),
 ("M02", "PA2", 3, "dining_catering", "\"We ordered sandwiches, salads, and soup.\" = We ordered ______.", ["food", "uniforms", "equipment", "flowers"],
  "แซนด์วิช สลัด ซุป = อาหาร", ["เครื่องแบบ", "อุปกรณ์", "ดอกไม้"]),
 ("M03", "PA3", 4, "travel_hotels", "\"The hotel is fully booked.\" = The hotel has ______.", ["no rooms available", "many empty rooms", "low prices", "a new owner"],
  "fully booked = ห้องเต็ม", ["กลับกัน", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"]),
 ("M04", "PA1", 4, "purchasing_orders", "\"We ran out of printer ink.\" = We have ______ printer ink.", ["no more", "too much", "new", "cheap"],
  "run out of = หมด", ["กลับกัน", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"]),
 ("M05", "PA4", 4, "hr_recruiting", "\"Not everyone can attend the training.\" = ______ people cannot attend the training.", ["Some", "All", "No", "Most"],
  "Not everyone = บางคนไม่ได้มา = Some", ["All = ทุกคนมาไม่ได้ เกินจริง", "No people cannot = ทุกคนมาได้ กลับกัน", "Most = ส่วนใหญ่ ประโยคไม่ได้บอกจำนวน"]),
 ("M06", "PA2", 5, "shipping_logistics", "\"The truck, the van, and the forklift need repairs.\" = Some ______ need repairs.", ["vehicles", "buildings", "computers", "roads"],
  "รถบรรทุก รถตู้ รถยก = ยานพาหนะ", ["อาคาร", "คอมพิวเตอร์", "ถนน"]),
 ("M07", "PA1", 5, "customer_service", "\"Could you get back to me by Friday?\" = Could you ______ by Friday?", ["reply to me", "return my item", "come back to the office", "pay me"],
  "get back to me = ติดต่อกลับ ตอบกลับ", ["return = คืนของ", "come back = กลับมา ตีความตามตัวอักษร", "ไม่มีการพูดถึงเงิน"]),
 ("M08", "PA3", 5, "marketing_sales", "\"Sales were higher than expected.\" = Sales ______ expectations.", ["exceeded", "missed", "met", "lowered"],
  "higher than expected = เกินความคาดหมาย = exceeded", ["missed = ต่ำกว่าเป้า", "met = เท่ากับ ไม่ใช่สูงกว่า", "lowered = ทำให้ลดลง"]),
 ("M09", "PA4", 6, "finance_budget", "\"The price will remain the same.\" = The price will not ______.", ["change", "stay", "appear", "matter"],
  "remain the same = ไม่เปลี่ยน = will not change", ["will not stay = จะไม่คงที่ กลับกัน", "ความหมายไม่ตรง", "ความหมายไม่ตรง"]),
 ("M10", "PA1", 6, "manufacturing", "\"The factory will phase out the old machines.\" = The factory will ______ the old machines.", ["gradually stop using", "repair", "buy more of", "rent"],
  "phase out = เลิกใช้ทีละน้อย", ["ซ่อม", "กลับกัน", "เช่า"]),
]

L23P = [
 ("P01", "M1", 3, "marketing_sales", "The new campaign was ______ successful.", ["extremely", "extreme", "extremity", "extremes"],
  "หน้าคุณศัพท์ successful ต้องเป็น adverb", ["คุณศัพท์ขยายคุณศัพท์ไม่ได้", "คำนาม", "คำนามพหูพจน์"]),
 ("P02", "M2", 3, "office_meetings", "The board ______ the proposal last Tuesday.", ["approved", "approves", "will approve", "approving"],
  "last Tuesday = อดีต ใช้ V2", ["ปัจจุบัน", "อนาคต", "-ing เป็นกริยาแท้ไม่ได้"]),
 ("P03", "M3", 3, "hr_recruiting", "Each of the applicants ______ an interview next week.", ["has", "have", "having", "are having"],
  "Each of + พหูพจน์ → กริยาเอกพจน์", ["Each ใช้กริยาเอกพจน์", "-ing เป็นกริยาแท้ไม่ได้", "are ใช้กับพหูพจน์"]),
 ("P04", "M4", 3, "travel_hotels", "The museum is closed ______ the holiday.", ["during", "while", "since", "although"],
  "ตามด้วยคำนาม the holiday ใช้บุพบท during", ["while ต้องตามด้วยประโยค", "since = ตั้งแต่ ความหมายไม่เข้า", "although ต้องตามด้วยประโยค"]),
 ("P05", "M5", 4, "customer_service", "Customers ______ orders exceed $100 receive free shipping.", ["whose", "who", "which", "whom"],
  "ตามด้วยคำนาม orders แสดงความเป็นเจ้าของ", ["who ต้องตามด้วยกริยา", "which ใช้กับสิ่งของ", "whom เป็นกรรม"]),
 ("P06", "M6", 4, "finance_budget", "The committee will ______ a decision next week.", ["make", "do", "put", "hold"],
  "make a decision = ตัดสินใจ", ["do ไม่ใช้กับ decision", "put ไม่ใช้", "hold ใช้กับ meeting"]),
 ("P07", "M1", 4, "technology_it", "Ms. Ruiz gave a clear ______ of the new software.", ["explanation", "explain", "explained", "explanatory"],
  "หลัง a clear ต้องเป็นคำนาม", ["กริยา", "V3", "คุณศัพท์"]),
 ("P08", "M2", 4, "manufacturing", "The new machines ______ next month.", ["will be installed", "will install", "installed", "are installing"],
  "เครื่องถูกติดตั้ง + next month = will be + V3", ["active: เครื่องติดตั้งเองไม่ได้", "อดีต", "active ความหมายผิด"]),
 ("P09", "M3", 4, "purchasing_orders", "Mr. Kim asked his assistant to send ______ the invoice.", ["him", "he", "his", "himself"],
  "ตำแหน่งกรรมหลัง send ใช้ him", ["he เป็นประธาน", "his ต้องตามด้วยคำนาม", "himself ใช้เมื่อประธานกับกรรมเป็นคนเดียวกัน"]),
 ("P10", "M4", 5, "shipping_logistics", "______ the heavy rain, the shipment arrived on time.", ["Despite", "Although", "Because", "Unless"],
  "ตามด้วยคำนาม + ความหมายขัดแย้ง = Despite", ["although ต้องตามด้วยประโยค", "ความหมายไม่ใช่เหตุผล", "unless = ถ้าไม่"]),
 ("P11", "M5", 5, "hr_recruiting", "Mr. Lee is considering ______ a second office.", ["opening", "to open", "open", "opened"],
  "consider + V-ing", ["consider ไม่ตามด้วย to V", "ต้องเป็น V-ing", "V3 ใช้ไม่ได้"]),
 ("P12", "M6", 5, "housing_property", "The landlord agreed to ______ the broken heater.", ["replace", "rent", "remind", "refer"],
  "replace the broken heater = เปลี่ยนเครื่องที่เสีย", ["rent = เช่า", "remind = เตือน", "refer = อ้างถึง"]),
 ("P13", "M1", 5, "dining_catering", "The restaurant is known for its ______ service.", ["friendly", "friend", "friendship", "friendliness"],
  "หน้าคำนาม service ต้องเป็นคุณศัพท์ (friendly ลงท้าย -ly แต่เป็นคุณศัพท์)", ["คำนาม", "คำนาม", "คำนาม"]),
 ("P14", "M2", 5, "finance_budget", "By the end of the year, the company ______ three new branches.", ["will have opened", "opens", "opened", "has opened"],
  "By the end of the year (อนาคต) = will have + V3", ["ปัจจุบัน", "อดีต", "ไม่เข้ากับเวลาในอนาคต"]),
 ("P15", "M3", 6, "office_facilities", "Neither the printer nor the scanners ______ working this morning.", ["were", "was", "is", "has"],
  "neither A nor B ผันตามคำที่ใกล้ (scanners พหูพจน์) + this morning = were", ["ผันตาม printer ผิด", "ปัจจุบันและเอกพจน์", "has working ผิดรูป"]),
 ("P16", "M4", 6, "marketing_sales", "Sign up today; ______, the discount will expire.", ["otherwise", "therefore", "moreover", "however"],
  "ถ้าไม่สมัคร ส่วนลดจะหมด = otherwise (มิฉะนั้น)", ["ไม่ใช่ผล", "ไม่ใช่การเพิ่มเรื่อง", "ไม่ใช่การขัดแย้ง"]),
 ("P17", "M5", 6, "entertainment_community", "The concert, ______ was held outdoors, attracted 5,000 people.", ["which", "who", "where", "what"],
  "แทนสิ่งของเป็นประธาน หลังจุลภาค = which", ["who ใช้กับคน", "where ต้องตามด้วยประโยคสมบูรณ์", "what ใช้แบบนี้ไม่ได้"]),
 ("P18", "M6", 6, "technology_it", "Please ______ attention to the safety instructions.", ["pay", "put", "take", "make"],
  "pay attention = ตั้งใจ ใส่ใจ", ["ไม่ใช้กับ attention", "ไม่ใช้กับ attention", "ไม่ใช้กับ attention"]),
 ("P19", "M1", 6, "travel_hotels", "All passengers must show ______ identification.", ["valid", "validate", "validity", "validly"],
  "หน้าคำนาม identification ต้องเป็นคุณศัพท์", ["กริยา", "คำนาม", "คำวิเศษณ์"]),
 ("P20", "M2", 7, "hr_recruiting", "The position ______ since Ms. Park retired in March.", ["has been vacant", "was vacant", "is vacant", "will be vacant"],
  "since + จุดเวลาในอดีต = present perfect", ["since ใช้กับ present perfect", "since ใช้กับ present perfect", "อนาคต"]),
]

part5("L22", "practice", "FND-L22-P", "practice: untimed, instant feedback, adaptive order (start level 3, +1 after 2 right, -1 after a wrong)", L22P, "BDACADCBACDBDACBCADB")
part5("L22", "minitest", "FND-L22-M", "timed: 10 items, 3 min 30 s total (21 s per item); pass 7/10", L22M, "CADBDBACAB")
part5("L23", "practice", "FND-L23-P", "review: untimed; items you got wrong in earlier lessons come first, then this mixed set", L23P, "CADBBDACCADBDBCAACDB")
print("ok")
