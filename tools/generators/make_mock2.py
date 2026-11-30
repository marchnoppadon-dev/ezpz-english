"""Write the new Full Mock sets that replace the placement-pool overlap:
P1-004 (6 items, Q1-6), P2-003 (25 items, Q7-31), P5-003 (30 items, Q101-130). Pool "member_mock".
Options are written key-first and moved to the target letter with place()."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_wk3 import place  # noqa: E402

ITEMS = Path(r"D:\ClaudeCode\ezpz-english\items")
CEFR = lambda l: "A2" if l <= 3 else "B1" if l <= 5 else "B2" if l <= 7 else "C1"
BASE = {"status": "draft", "pool": "member_mock"}
NOTE = "EZPZ Full Mock (L24) set; replaces the *-001 set that the placement test also uses."


def write(part, set_id, body):
    d = {"set_id": set_id, "part": part, "version": 1, "created": "2026-11-27", "note": NOTE, **body}
    (ITEMS / f"part{part}" / f"{set_id}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


# ---------- Part 1 (Q1-6) ----------
M, N, A_ = "meaning", "not_in_stimulus", "association"
P1 = [
 ("01", "person_action", 2, "office_facilities", "US",
  "A woman in a business suit stands at an office printer, taking a stack of printed pages out of the output tray with both hands. "
  "A potted plant sits on a shelf beside the printer, and a window with closed blinds is behind her.",
  ["She's removing some papers from a machine.", "She's watering a plant on a shelf.", "She's opening the window blinds.", "She's repairing a broken printer."],
  [A_, M, M], "B",
  "ผู้หญิงกำลังหยิบกระดาษที่พิมพ์ออกจากถาดเครื่องพิมพ์ (printer = machine, pages = papers)",
  ["มีต้นไม้บนชั้นจริง แต่เธอไม่ได้รดน้ำ", "มีหน้าต่างและมู่ลี่ แต่เธอไม่ได้เปิด", "เครื่องพิมพ์ทำงานปกติ เธอไม่ได้ซ่อม"]),
 ("02", "object_state", 3, "dining_catering", "CA",
  "An empty outdoor café terrace with four round metal tables, chairs pushed in neatly under each table, and a large closed patio umbrella "
  "standing folded in the center of every table. The terrace is completely empty and unoccupied, on a cloudy morning.",
  ["The umbrellas have been closed.", "Some chairs are stacked on the tables.", "The tables are being cleared.", "Some customers are sitting outside."],
  [N, N, N], "D",
  "ร่มทุกคันหุบอยู่ have been closed บอกสภาพที่เป็นอยู่",
  ["เก้าอี้ถูกดันเข้าใต้โต๊ะ ไม่ได้ซ้อนอยู่บนโต๊ะ", "ไม่มีคนในภาพ กับดัก being ต้องมีคนกำลังทำอยู่", "ร้านว่างเปล่า ไม่มีลูกค้า"]),
 ("03", "people_action", 4, "shipping_logistics", "UK",
  "Two warehouse workers in yellow safety vests push a flat hand cart loaded with cardboard boxes together down a wide aisle "
  "between tall metal shelves filled with boxes. No ladders in view.",
  ["They're moving some boxes on a cart.", "They're climbing a ladder.", "They're opening some boxes.", "They're putting items on the shelves."],
  [N, M, A_], "A",
  "สองคนกำลังเข็นรถเข็นที่บรรทุกกล่อง (push a hand cart = move boxes on a cart)",
  ["ไม่มีบันไดในภาพ", "กล่องยังปิดอยู่ ไม่มีใครเปิด", "มีชั้นวางจริง แต่พวกเขาไม่ได้วางของขึ้นชั้น"]),
 ("04", "person_action", 5, "health_clinic", "AU",
  "A female doctor in a white coat sits at a desk in a clinic office, typing on a computer keyboard while looking at the monitor. "
  "A stethoscope lies on the desk beside a coffee cup, and an empty examination bed is visible behind her.",
  ["She's using a keyboard.", "She's putting on a stethoscope.", "She's lying on an examination bed.", "She's drinking from a cup."],
  [M, A_, M], "C",
  "หมอกำลังพิมพ์บนคีย์บอร์ดคอมพิวเตอร์ = using a keyboard",
  ["หูฟังแพทย์วางอยู่บนโต๊ะ เธอไม่ได้ใส่", "มีเตียงตรวจจริง แต่ไม่มีใครนอน", "มีแก้วบนโต๊ะ แต่เธอไม่ได้ดื่ม"]),
 ("05", "object_position", 6, "office_meetings", "CA",
  "An empty conference room with a long wooden table, a row of chairs on both sides, a large blank screen mounted on the far wall, "
  "and a glass water pitcher with four glasses placed in the middle of the table. The room is completely empty and unoccupied.",
  ["A pitcher has been set in the middle of a table.", "Some chairs are being arranged.", "A screen is being installed on the wall.", "Some glasses have been stacked on a shelf."],
  [N, N, M], "D",
  "เหยือกน้ำวางอยู่กลางโต๊ะ has been set บอกตำแหน่งที่วางไว้แล้ว",
  ["ไม่มีคนในห้อง กับดัก being", "จอติดอยู่แล้ว ไม่มีใครกำลังติดตั้ง", "แก้ววางบนโต๊ะ ไม่ได้ซ้อนบนชั้น"]),
 ("06", "people_action", 7, "entertainment_community", "UK",
  "At an outdoor weekend market in a park, a man standing behind a folding table hands a paper bag to a woman customer, "
  "who holds out some coins in her other hand. Wooden crates of red apples are on the table, under a white canopy tent that is already set up.",
  ["A vendor is handing a bag to a customer.", "They're setting up a tent.", "A woman is picking apples from a tree.", "They're counting coins on a table."],
  [A_, A_, M], "B",
  "พ่อค้ากำลังส่งถุงกระดาษให้ลูกค้า (man behind the table = vendor)",
  ["เต็นท์กางไว้แล้ว ไม่มีใครกำลังกาง", "มีแอปเปิลในลัง แต่ไม่มีต้นไม้และไม่มีใครเก็บ", "ลูกค้าถือเหรียญอยู่ แต่ไม่ได้นับบนโต๊ะ"]),
]
items = []
for n, qt, lvl, dom, acc, brief, st, codes, key, why, notes in P1:
    s, nt, dt = place(st, [None] + notes, [None] + codes, key, "ABCD")
    items.append({"item_id": f"P1-004-{n}", "part": 1, "skill": "listening", "question_type": qt, "difficulty_level": lvl,
                  "cefr": CEFR(lvl), "domain": dom, "accent": acc, "photo_brief": brief, "photo": f"photos/P1-004-{n}.jpg",
                  "statements": s, "key": key, "distractor_types": dt, "rationale_th": why, "distractor_notes_th": nt, **BASE})
write(1, "P1-004", {"audio": {"start_number": 1, "gap_after_item_sec": 5}, "items": items})

# ---------- Part 2 (Q7-31) ----------
W, R, S, A = "wrong_q_type", "repeated_word", "sound_alike", "association"
ACC = [("US", "UK"), ("UK", "AU"), ("AU", "CA"), ("CA", "US")]
P2 = [
 ("wh_where", 2, "office_facilities", "Where can I find a pair of scissors?",
  ["In the supply cabinet.", "A pair of new shoes.", "Yes, I found them."], [R, W], False,
  "ถาม Where ตอบตำแหน่ง: ในตู้เก็บอุปกรณ์", ["pair ซ้ำแต่พูดถึงรองเท้า", "ตอบ Yes ใช้กับคำถาม Where ไม่ได้"]),
 ("wh_when", 2, "travel_hotels", "When does your flight to Tokyo leave?",
  ["At six tomorrow morning.", "From gate fourteen.", "It was a long flight."], [W, R], False,
  "ถาม When ตอบเวลา: หกโมงเช้าพรุ่งนี้", ["ตอบสถานที่ (ประตูขึ้นเครื่อง) เหมือนคำถาม Where", "flight ซ้ำแต่เล่าเรื่องที่ผ่านมาแล้ว"]),
 ("yes_no", 3, "technology_it", "Has the broken projector been repaired?",
  ["Yes, the technician came this morning.", "It's a project proposal.", "Repair shops close at six."], [S, R], False,
  "ถาม Has...? ตอบ Yes แล้วบอกว่าช่างมาซ่อมเมื่อเช้า", ["project เสียงคล้าย projector", "repair ซ้ำแต่พูดถึงเวลาปิดร้านซ่อม"]),
 ("wh_who", 3, "hr_recruiting", "Who's the new marketing director?",
  ["Someone from our Singapore office.", "Directly to the marketing team.", "It's a new product."], [S, R], False,
  "ถาม Who ตอบเป็นคน: คนจากสาขาสิงคโปร์", ["directly เสียงคล้าย director", "new ซ้ำแต่พูดถึงสินค้า"]),
 ("wh_what", 3, "dining_catering", "What would you like to drink?",
  ["Just water, thanks.", "I'd like to think about it.", "At the corner café."], [S, W], False,
  "ถามว่าอยากดื่มอะไร ตอบน้ำเปล่า", ["think เสียงคล้าย drink", "ตอบสถานที่ เหมือนคำถาม Where"]),
 ("request_offer_suggestion", 3, "office_meetings", "Could you forward me the client's contact details?",
  ["Sure, I'll e-mail them right now.", "The client meeting went very well.", "He's a new mail carrier."], [R, S], False,
  "ขอให้ส่งต่อข้อมูลติดต่อของลูกค้า ตอบตกลงว่าจะอีเมลให้ทันที", ["client ซ้ำแต่เล่าผลการประชุม", "mail เสียงคล้าย e-mail แต่พูดถึงบุรุษไปรษณีย์"]),
 ("choice", 4, "purchasing_orders", "Do you want the blue folders or the black ones?",
  ["Black would be better.", "Yes, I want some.", "They're folded neatly."], [W, S], False,
  "คำถามแบบเลือก A or B ตอบเลือกสีดำ", ["คำถาม or ตอบ Yes ไม่ได้", "folded เสียงคล้าย folders"]),
 ("wh_why", 4, "shipping_logistics", "Why are the delivery trucks leaving late this morning?",
  ["The loading dock was blocked.", "Leave them at the front desk.", "Since early this morning."], [R, W], False,
  "ถาม Why ตอบเหตุผล: ลานขนสินค้าถูกกีดขวาง", ["leave ซ้ำแต่หมายถึงวางของไว้", "ตอบเวลา ไม่ใช่เหตุผล"]),
 ("negative_or_tag", 4, "finance_budget", "Haven't you submitted your expense report yet?",
  ["I'm finishing it now.", "The report was on the news.", "Yes, it's too expensive."], [R, S], True,
  "คำถามปฏิเสธ ตอบอ้อมว่ากำลังทำให้เสร็จ = ยังไม่ได้ส่ง", ["report ซ้ำแต่เป็นรายงานข่าว", "expensive เสียงคล้าย expense"]),
 ("wh_how", 5, "travel_hotels", "How do I get to the conference center from here?",
  ["Take the Number 5 bus.", "It's a three-day conference.", "I got here yesterday."], [R, R], False,
  "ถาม How (ไปอย่างไร) ตอบให้นั่งรถเมล์สาย 5", ["conference ซ้ำแต่ตอบระยะเวลาของงาน", "get/got ซ้ำแต่เล่าว่ามาถึงเมื่อวาน"]),
 ("statement", 5, "office_facilities", "The air conditioner on our floor is making a strange noise.",
  ["I'll call maintenance right away.", "It's on the third floor.", "Air mail is faster."], [R, R], True,
  "บอกปัญหาว่าแอร์มีเสียงแปลก คำตอบที่เหมาะคือจะโทรเรียกฝ่ายซ่อมบำรุง", ["floor ซ้ำแต่บอกตำแหน่ง", "air ซ้ำแต่หมายถึงไปรษณีย์อากาศ"]),
 ("wh_where", 5, "marketing_sales", "Where will the product launch be held?",
  ["We're still comparing a few venues.", "Lunch will be provided.", "A new line of laptops."], [S, A], True,
  "ตอบอ้อม: ยังเปรียบเทียบสถานที่จัดงานอยู่", ["lunch เสียงคล้าย launch", "เกี่ยวกับสินค้าใหม่ แต่ไม่ได้ตอบสถานที่"]),
 ("yes_no", 5, "health_clinic", "Do I need an appointment to see Dr. Lee?",
  ["She accepts walk-in patients on Fridays.", "I'll see you there.", "It's a dental checkup."], [R, A], True,
  "ตอบอ้อม: วันศุกร์หมอรับคนไข้ที่ไม่ได้นัด", ["see ซ้ำแต่หมายถึงเจอกัน", "เกี่ยวกับคลินิก แต่ไม่ได้ตอบว่าต้องนัดไหม"]),
 ("wh_when", 5, "housing_property", "When will the new tenants move in?",
  ["Not until the painting is done.", "Into the apartment upstairs.", "Ten dollars a month."], [W, S], True,
  "ตอบอ้อม: หลังทาสีเสร็จ", ["ตอบสถานที่ เหมือนคำถาม Where", "ten เสียงคล้าย tenants"]),
 ("request_offer_suggestion", 6, "customer_service", "Would you like me to wrap this as a gift?",
  ["That would be lovely, thank you.", "I'd like a refund.", "It's a rap song."], [R, S], False,
  "เสนอห่อของขวัญให้ ตอบรับข้อเสนอพร้อมขอบคุณ", ["like ซ้ำแต่ขอคืนเงิน", "rap เสียงเหมือน wrap"]),
 ("wh_who", 6, "manufacturing", "Who's responsible for checking product quality on this line?",
  ["Ms. Kowalski's team handles that.", "It's a very long line.", "Check the box below."], [R, R], False,
  "ถาม Who ตอบเป็นคน: ทีมของ Ms. Kowalski", ["line ซ้ำแต่หมายถึงแถวยาว", "check ซ้ำแต่เป็นคำสั่งให้ติ๊กช่อง"]),
 ("choice", 6, "entertainment_community", "Should we buy the concert tickets online or at the box office?",
  ["The website charges an extra fee.", "Yes, it was a great concert.", "On the top shelf of the office."], [W, R], True,
  "ตอบอ้อม: ซื้อออนไลน์เสียค่าธรรมเนียมเพิ่ม = ควรซื้อที่ช่องขายตั๋ว", ["คำถาม or ตอบ Yes ไม่ได้ และเป็นอดีต", "office ซ้ำแต่ตอบตำแหน่ง"]),
 ("wh_what", 6, "finance_budget", "What's the deadline for next year's budget proposals?",
  ["The finance director hasn't announced it.", "A proposal for new desks.", "About a year ago."], [R, R], True,
  "ตอบอ้อม: ผู้อำนวยการฝ่ายการเงินยังไม่ประกาศ", ["proposal ซ้ำแต่ไม่ได้ตอบกำหนดส่ง", "year ซ้ำแต่ตอบเวลาในอดีต"]),
 ("negative_or_tag", 6, "purchasing_orders", "The supplier offers free delivery, doesn't it?",
  ["Only for orders over two hundred dollars.", "The delivery truck is green.", "I offered to help."], [R, R], True,
  "Tag question ตอบอ้อม: ส่งฟรีเฉพาะยอดสั่งเกิน 200 ดอลลาร์", ["delivery ซ้ำแต่พูดถึงรถส่งของ", "offered ซ้ำแต่คนละเรื่อง"]),
 ("yes_no", 7, "office_meetings", "Did you hear that the staff meeting was moved?",
  ["Yes, to Thursday afternoon.", "Here's the meeting room.", "I moved here last year."], [S, R], False,
  "ถาม Did you...? ตอบ Yes แล้วบอกวันใหม่ (บ่ายวันพฤหัสบดี)", ["here เสียงเหมือน hear", "moved ซ้ำแต่หมายถึงย้ายบ้าน"]),
 ("wh_how", 7, "technology_it", "How often should we back up the customer database?",
  ["Our policy says once a day.", "Back to the main menu.", "About a hundred customers."], [R, W], False,
  "How often ถามความถี่ ตอบวันละครั้งตามนโยบาย", ["back ซ้ำแต่คนละความหมาย", "ตอบจำนวน เหมือนคำถาม How many"]),
 ("statement", 7, "hr_recruiting", "We've received over a hundred applications for the designer position.",
  ["Then we'll need more time to review them.", "I applied for a position last week.", "Design the new logo first."], [R, R], True,
  "บอกว่ามีใบสมัครมากกว่าร้อยใบ คำตอบที่เหมาะคือต้องใช้เวลาพิจารณามากขึ้น", ["applied/position ซ้ำแต่เป็นเรื่องของผู้พูดเอง", "design ซ้ำจาก designer แต่เป็นคำสั่งทำงาน"]),
 ("request_offer_suggestion", 8, "shipping_logistics", "Why don't we use a different courier for international shipments?",
  ["Let's compare their rates first.", "Because the package was damaged.", "Ship it to the international office."], [W, R], False,
  "Why don't we...? เป็นการเสนอแนะ ไม่ได้ถามเหตุผล ตอบว่าเปรียบเทียบราคาก่อน", ["ตอบ Because ราวกับถามเหตุผลจริง", "international ซ้ำแต่เป็นคำสั่งส่งของ"]),
 ("yes_no", 8, "marketing_sales", "Has the new advertising campaign started yet?",
  ["The client wants to change the slogan first.", "It starts with the letter A.", "Mostly on social media."], [R, A], True,
  "ตอบอ้อม: ลูกค้าต้องการเปลี่ยนสโลแกนก่อน = ยังไม่เริ่ม", ["start ซ้ำแต่หมายถึงขึ้นต้นด้วยตัวอักษร", "เกี่ยวกับโฆษณา แต่ตอบช่องทาง"]),
 ("choice", 8, "dining_catering", "Should we hold Mr. Haddad's farewell dinner at a restaurant or here in the office?",
  ["The office kitchen is too small.", "At seven thirty on Friday.", "We'll hold it for you."], [W, R], True,
  "ตอบอ้อม: ครัวในออฟฟิศเล็กเกินไป = ควรจัดที่ร้านอาหาร", ["ตอบเวลา ไม่ได้เลือก", "hold ซ้ำแต่หมายถึงเก็บของไว้ให้"]),
]
KEYS2 = "BACCABACBBCACABABCACBCABA"
items = []
for k, (qt, lvl, dom, prompt, opts, codes, indirect, why, notes) in enumerate(P2):
    r, nt, dt = place(opts, [None] + notes, [None] + codes, KEYS2[k], "ABC")
    ap, ar = ACC[k % 4]
    items.append({"item_id": f"P2-003-{k + 1:02d}", "part": 2, "skill": "listening", "question_type": qt, "difficulty_level": lvl,
                  "cefr": CEFR(lvl), "domain": dom, "prompt_text": prompt, "responses": r, "accent_prompt": ap,
                  "accent_response": ar, "indirect_key": indirect, "key": KEYS2[k], "distractor_types": dt,
                  "rationale_th": why, "distractor_notes_th": nt, **BASE})
write(2, "P2-003", {"audio": {"directions": "standard_part2", "gap_after_item_sec": 5, "start_number": 7}, "items": items})

# ---------- Part 5 (Q101-130) ----------
WF, G, C = "word_form", "grammar", "collocation"
P5 = [
 ("word_form", 2, "office_facilities", "Employees are reminded to keep the shared kitchen area ______ at all times.",
  ["clean", "cleanly", "cleanliness", "cleans"], [WF] * 3,
  "keep + กรรม + คุณศัพท์ = ทำให้อยู่ในสภาพ... จึงใช้ clean", ["cleanly เป็นกริยาวิเศษณ์ ใช้หลัง keep + กรรม ไม่ได้", "cleanliness เป็นคำนาม", "cleans เป็นกริยา"]),
 ("preposition", 2, "travel_hotels", "Breakfast is served in the hotel restaurant ______ 6:30 and 10:00 A.M. every day.",
  ["between", "among", "from", "until"], [G] * 3,
  "between A and B = ระหว่างเวลา A ถึง B", ["among ใช้กับกลุ่มของสิ่งของหรือคน", "from คู่กับ to (from 6:30 to 10:00) ไม่ใช่ and", "until ใช้กับเวลาสิ้นสุดเพียงจุดเดียว"]),
 ("pronoun_determiner", 3, "hr_recruiting", "Ms. Garcia asked ______ assistant to schedule interviews with the three final candidates.",
  ["her", "she", "hers", "herself"], [G] * 3,
  "หน้าคำนาม assistant ต้องใช้คำแสดงความเป็นเจ้าของ her", ["she เป็นประธาน", "hers ใช้แทนคำนาม ไม่วางหน้าคำนาม", "herself เป็นสรรพนามสะท้อน"]),
 ("tense_voice_agreement", 3, "shipping_logistics", "The shipment of office chairs ______ yesterday afternoon, two days earlier than expected.",
  ["arrived", "arrives", "will arrive", "arriving"], [G] * 3,
  "yesterday afternoon บอกอดีต จึงใช้ past simple arrived", ["arrives เป็นปัจจุบัน", "will arrive เป็นอนาคต ขัดกับ yesterday", "-ing เป็นกริยาแท้ไม่ได้"]),
 ("word_form", 3, "marketing_sales", "Our new advertising campaign has been very ______ in attracting younger customers.",
  ["successful", "success", "succeed", "successfully"], [WF] * 3,
  "หลัง has been very ต้องใช้คุณศัพท์ successful", ["success เป็นคำนาม ใช้กับ very ไม่ได้", "succeed เป็นกริยา", "successfully เป็นกริยาวิเศษณ์"]),
 ("vocabulary_collocation", 4, "customer_service", "Customers who are not satisfied with their purchase may ______ it within thirty days for a full refund.",
  ["return", "repeat", "remain", "reply"], [C] * 3,
  "return a purchase = คืนสินค้า เพื่อรับเงินคืน", ["repeat = ทำซ้ำ", "remain = ยังคงอยู่ ไม่มีกรรม", "reply ต้องตามด้วย to และหมายถึงตอบกลับ"]),
 ("conjunction_connector", 4, "office_meetings", "The quarterly meeting will be moved to Friday ______ the director's flight is delayed again.",
  ["if", "but", "so", "although"], [G] * 3,
  "if = ถ้า ประชุมจะเลื่อนไปวันศุกร์ในกรณีที่เที่ยวบินล่าช้าอีก", ["but ใช้เชื่อมความขัดแย้ง ความหมายไม่เข้ากัน", "so บอกผลลัพธ์ กลับเหตุกับผล", "although = แม้ว่า ความหมายไม่เข้ากัน"]),
 ("word_form", 4, "finance_budget", "The accounting team will ______ review all travel expenses submitted this month.",
  ["carefully", "careful", "care", "carefulness"], [WF] * 3,
  "ช่องว่างอยู่ระหว่าง will กับกริยา review ต้องใช้กริยาวิเศษณ์ carefully", ["careful เป็นคุณศัพท์ ขยายกริยาไม่ได้", "care เป็นกริยา/คำนาม ซ้อนกับ review ไม่ได้", "carefulness เป็นคำนาม"]),
 ("preposition", 4, "housing_property", "The new apartment complex is located ______ the river, just a short walk from the train station.",
  ["along", "during", "among", "onto"], [G] * 3,
  "along the river = เลียบแม่น้ำ", ["during ใช้กับช่วงเวลา", "among ใช้กับกลุ่มหลายสิ่ง", "onto ใช้กับการเคลื่อนขึ้นไปบนบางสิ่ง"]),
 ("tense_voice_agreement", 5, "technology_it", "By the time the IT team arrived, Mr. Chen ______ the problem with the server himself.",
  ["had already solved", "already solves", "will already solve", "has already solving"], [G] * 3,
  "By the time + อดีต แสดงว่าอีกเหตุการณ์เกิดก่อนหน้านั้น จึงใช้ past perfect had already solved", ["ปัจจุบัน ไม่เข้ากับเหตุการณ์ในอดีต", "อนาคต ไม่เข้ากับ arrived", "has + -ing ผิดรูป"]),
 ("word_form", 5, "manufacturing", "The factory has increased its ______ by twenty percent since installing the new equipment.",
  ["production", "produce", "productive", "productively"], [WF] * 3,
  "หลัง its ต้องเป็นคำนาม production = ปริมาณการผลิต", ["produce เป็นกริยา หรือคำนามที่แปลว่าผักผลไม้ ความหมายไม่เข้า", "productive เป็นคุณศัพท์", "productively เป็นกริยาวิเศษณ์"]),
 ("pronoun_determiner", 5, "dining_catering", "The catering staff prepared all of the sandwiches ______, without any help from the hotel kitchen.",
  ["themselves", "them", "their", "they"], [G] * 3,
  "by/without help เน้นว่าทำเองทั้งหมด ใช้สรรพนามสะท้อน themselves", ["them เป็นกรรม ความหมายจะกลายเป็นคนอื่น", "their ต้องมีคำนามตาม", "they เป็นประธาน"]),
 ("vocabulary_collocation", 5, "travel_hotels", "Passengers must ______ their boarding passes to the gate agent before getting on the plane.",
  ["present", "express", "prevent", "propose"], [C] * 3,
  "present a pass/ticket = แสดงบัตร", ["express = แสดงความรู้สึก/ความคิด", "prevent = ป้องกัน", "propose = เสนอแนวคิด"]),
 ("conjunction_connector", 5, "purchasing_orders", "Please confirm the order quantity ______ we can send the request to the supplier today.",
  ["so that", "even though", "unless", "whereas"], [G] * 3,
  "so that = เพื่อที่จะ บอกจุดประสงค์ของการยืนยันจำนวน", ["even though = แม้ว่า ความหมายไม่เข้ากัน", "unless = ถ้าไม่ ความหมายกลับกัน", "whereas ใช้เปรียบเทียบความต่าง"]),
 ("word_form", 5, "health_clinic", "The clinic's new online booking system is ______ to use, even for first-time patients.",
  ["easy", "ease", "easily", "easiness"], [WF] * 3,
  "be + คุณศัพท์ + to V: easy to use = ใช้งานง่าย", ["ease เป็นคำนาม/กริยา", "easily เป็นกริยาวิเศษณ์ ใช้หลัง is แบบนี้ไม่ได้", "easiness เป็นคำนาม"]),
 ("preposition", 5, "entertainment_community", "The community festival was canceled ______ the heavy rain that fell all weekend.",
  ["because of", "instead of", "in spite of", "in addition to"], [G] * 3,
  "because of + คำนาม = เพราะ ฝนตกหนักเป็นสาเหตุที่ยกเลิก", ["instead of = แทนที่จะ", "in spite of = แม้ว่า ความหมายขัดกัน", "in addition to = นอกจาก...แล้ว"]),
 ("tense_voice_agreement", 6, "hr_recruiting", "All new employees ______ to attend a safety training session during their first week.",
  ["are required", "require", "requiring", "have required"], [G] * 3,
  "พนักงานเป็นผู้ถูกกำหนดให้ทำ จึงใช้ passive: are required to", ["active จะแปลว่าพนักงานเป็นคนกำหนด", "-ing เป็นกริยาแท้ไม่ได้", "active ความหมายผิดเช่นกัน"]),
 ("word_form", 6, "office_meetings", "Mr. Sato gave a very ______ presentation on the company's plans for expansion into Asia.",
  ["informative", "inform", "information", "informatively"], [WF] * 3,
  "ระหว่าง very กับคำนาม presentation ต้องใช้คุณศัพท์ informative = ให้ข้อมูลดี", ["inform เป็นกริยา", "information เป็นคำนาม", "informatively เป็นกริยาวิเศษณ์ ขยายคำนามไม่ได้"]),
 ("vocabulary_collocation", 6, "finance_budget", "The company plans to ______ costs by moving some of its operations to a smaller building.",
  ["reduce", "decline", "fall", "descend"], [C] * 3,
  "reduce costs = ลดค่าใช้จ่าย และ reduce ต้องมีกรรม", ["decline ในความหมายลดลงไม่มีกรรม", "fall ไม่มีกรรม", "descend = ลงจากที่สูง"]),
 ("conjunction_connector", 6, "marketing_sales", "The new store will offer not only furniture ______ home decorations and kitchen supplies.",
  ["but also", "as well", "and then", "either"], [G] * 3,
  "not only A but also B เป็นคู่คำเชื่อมที่ใช้ด้วยกันเสมอ", ["as well ไม่คู่กับ not only แบบนี้", "and then บอกลำดับเวลา", "either คู่กับ or"]),
 ("pronoun_determiner", 6, "shipping_logistics", "______ shipment must be checked against the order form before it leaves the warehouse.",
  ["Every", "All", "Many", "Several"], [G] * 3,
  "shipment เป็นคำนามเอกพจน์ และกริยาใช้ it จึงต้องใช้ Every", ["All ต้องตามด้วยคำนามพหูพจน์", "Many ต้องตามด้วยคำนามพหูพจน์", "Several ต้องตามด้วยคำนามพหูพจน์"]),
 ("word_form", 6, "technology_it", "Customers have reported that the latest version of the app is much more ______ than the previous one.",
  ["responsive", "respond", "response", "responsively"], [WF] * 3,
  "much more ______ than เปรียบเทียบคุณศัพท์ หลัง is จึงใช้ responsive = ตอบสนองเร็ว", ["respond เป็นกริยา", "response เป็นคำนาม", "responsively เป็นกริยาวิเศษณ์ ใช้หลัง is ไม่ได้"]),
 ("preposition", 6, "travel_hotels", "Hotel guests can use the fitness center free of charge ______ their stay.",
  ["throughout", "between", "toward", "beside"], [G] * 3,
  "throughout their stay = ตลอดช่วงที่เข้าพัก", ["between ต้องมีสองจุด", "toward = ไปทาง", "beside = ข้างๆ ใช้กับสถานที่"]),
 ("tense_voice_agreement", 7, "manufacturing", "If the new machine ______ as planned, the factory will double its output next year.",
  ["performs", "will perform", "performed", "performing"], [G] * 3,
  "ประโยค If แบบที่ 1: If + present simple, will + V1 จึงใช้ performs", ["ไม่ใช้ will ในประโยค if", "past ใช้กับเงื่อนไขแบบที่ 2 ซึ่งต้องใช้ would", "-ing เป็นกริยาแท้ไม่ได้"]),
 ("word_form", 7, "customer_service", "Our support team responds to all customer complaints ______, usually within two hours.",
  ["promptly", "prompt", "promptness", "prompted"], [WF] * 3,
  "ขยายกริยา responds ต้องใช้กริยาวิเศษณ์ promptly = อย่างรวดเร็ว", ["prompt เป็นคุณศัพท์ ขยายกริยาไม่ได้", "promptness เป็นคำนาม", "prompted เป็นกริยารูปอดีต"]),
 ("vocabulary_collocation", 7, "housing_property", "Tenants are responsible for minor repairs, while the landlord ______ major ones such as roof leaks.",
  ["handles", "holds", "carries", "brings"], [C] * 3,
  "handle repairs = รับผิดชอบจัดการงานซ่อม", ["hold = ถือหรือจัดงาน ไม่ใช้กับการซ่อม", "carry = ถือหรือขนไป", "bring = นำมา"]),
 ("conjunction_connector", 7, "hr_recruiting", "Applicants will be contacted for an interview ______ their documents have been reviewed.",
  ["once", "despite", "during", "unless"], [G] * 3,
  "once = ทันทีที่/หลังจาก ตามด้วยประโยคเต็ม", ["despite เป็นบุพบท ตามด้วยประโยคเต็มไม่ได้", "during เป็นบุพบท ใช้กับช่วงเวลา", "unless = ถ้าไม่ ความหมายผิด"]),
 ("word_form", 8, "finance_budget", "The merger is expected to be highly ______ for the shareholders of both companies.",
  ["profitable", "profit", "profitably", "profitability"], [WF] * 3,
  "be highly + คุณศัพท์ จึงใช้ profitable = ทำกำไรได้มาก", ["profit เป็นคำนาม/กริยา ใช้กับ highly ไม่ได้", "profitably เป็นกริยาวิเศษณ์", "profitability เป็นคำนาม"]),
 ("tense_voice_agreement", 8, "office_facilities", "The renovation of the lobby ______ by the time the new tenants move in next month.",
  ["will have been completed", "has completed", "will complete", "is completing"], [G] * 3,
  "by the time + อนาคต และงานปรับปรุงเป็นผู้ถูกทำ จึงใช้ future perfect passive", ["active ความหมายผิด (การปรับปรุงทำเองไม่ได้) และไม่ใช่อนาคต", "active ความหมายผิด", "active และไม่แสดงว่าจะเสร็จก่อนเวลานั้น"]),
 ("vocabulary_collocation", 8, "entertainment_community", "The museum's new exhibition has ______ record numbers of visitors since it opened in March.",
  ["attracted", "attended", "applied", "appealed"], [C] * 3,
  "attract visitors = ดึงดูดผู้เข้าชม", ["attend = เข้าร่วม ผู้ชมเป็นคน attend ไม่ใช่นิทรรศการ", "apply = สมัครหรือนำไปใช้", "appeal ต้องตามด้วย to"]),
]
KEYS5 = "ACBDBADCABDCBACDADBCACBDBACDCA"
items = []
for k, (qt, lvl, dom, stem, opts, codes, why, notes) in enumerate(P5):
    o, nt, dt = place(opts, [None] + notes, [None] + codes, KEYS5[k], "ABCD")
    items.append({"item_id": f"P5-003-{k + 1:02d}", "part": 5, "skill": "reading", "question_type": qt, "difficulty_level": lvl,
                  "cefr": CEFR(lvl), "domain": dom, "stem": stem, "options": o, "key": KEYS5[k], "distractor_types": dt,
                  "rationale_th": why, "distractor_notes_th": nt, **BASE})
write(5, "P5-003", {"start_number": 101, "items": items})
print("wrote P1-004, P2-003, P5-003", len(P2), len(P5))
