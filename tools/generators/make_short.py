"""Write the 40-item TOEIC short test as standard item sets (pool "free_short"):
P1-003 (Q1-3), P2-002 (Q4-8), P3-002 (Q9-14), P4-002 (Q15-20), P5-002 (Q21-27), P6-002 (Q28-31), P7-002 (Q32-40).
Options are written key-first and moved to the target letter with place() (graphic items keep table order)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_wk3 import place  # noqa: E402

ITEMS = Path(r"D:\ClaudeCode\ezpz-english\items")
CEFR = lambda l: "A2" if l <= 3 else "B1" if l <= 5 else "B2" if l <= 7 else "C1"
BASE = {"status": "draft", "pool": "free_short"}


def mc(iid, part, skill, qt, lvl, dom, opts, codes, why, notes, target, letters="ABCD", **extra):
    o, nt, dt = place(opts, [None] + notes, [None] + codes, target, letters)
    return {"item_id": iid, "part": part, "skill": skill, "question_type": qt, **extra, "difficulty_level": lvl,
            "cefr": CEFR(lvl), "domain": dom, "options": o, "key": target, "distractor_types": dt,
            "rationale_th": why, "distractor_notes_th": nt, **BASE}


def fixed(iid, part, qt, lvl, dom, options, key, codes, why, notes, **extra):
    """Graphic questions: options stay in the table's order."""
    return {"item_id": iid, "part": part, "skill": "listening", "question_type": qt, **extra, "difficulty_level": lvl,
            "cefr": CEFR(lvl), "domain": dom, "options": dict(zip("ABCD", options)), "key": key,
            "distractor_types": codes, "rationale_th": why, "distractor_notes_th": notes, **BASE}


def write(part, set_id, body):
    d = {"set_id": set_id, "part": part, "version": 1, "created": "2026-11-27",
         "note": "EZPZ TOEIC short test (40 items). Not used by the placement test, the course or the Full Mock.", **body}
    (ITEMS / f"part{part}" / f"{set_id}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


# ---------- Part 1 (Q1-3) ----------
P1 = [
 ("01", "person_action", 3, "dining_catering", "US",
  "A male chef in a white uniform stands at a stainless-steel kitchen counter, slicing carrots on a wooden cutting board with a knife. "
  "A large pot sits on the stove behind him, and two bowls of chopped vegetables are on the counter to his left. No sink visible.",
  ["He's cutting vegetables on a board.", "He's stirring something in a large pot.", "He's washing some bowls in a sink.", "He's tying an apron around his waist."],
  ["meaning", "not_in_stimulus", "meaning"], "C",
  "เชฟกำลังหั่นแครอทบนเขียง (slicing carrots = cutting vegetables)",
  ["มีหม้อบนเตาจริง แต่เขาไม่ได้คนอาหาร", "ไม่มีอ่างล้างจานในภาพ และไม่ได้ล้างชาม", "เขาใส่ชุดเชฟอยู่แล้ว ไม่ได้กำลังผูกผ้ากันเปื้อน"]),
 ("02", "people_action", 5, "office_meetings", "UK",
  "Two women and one man sit at a round table in a bright meeting room, all looking at a laptop screen that one woman is pointing to. "
  "Coffee cups and printed documents lie on the table, and a blank whiteboard hangs on the wall behind them.",
  ["They're looking at a computer screen together.", "They're writing on a whiteboard.", "One of the women is pouring some coffee.", "They're shaking hands across the table."],
  ["association", "meaning", "meaning"], "A",
  "ทั้งสามคนกำลังดูจอแล็ปท็อปด้วยกัน (laptop = computer)",
  ["มีไวท์บอร์ดบนผนัง แต่ไม่มีใครเขียน", "มีแก้วกาแฟบนโต๊ะ แต่ไม่มีใครกำลังรินกาแฟ", "ทุกคนนั่งดูจอ ไม่ได้จับมือกัน"]),
 ("03", "object_position", 6, "travel_hotels", "AU",
  "An empty hotel lobby with three suitcases standing in a row against the front of a long wooden reception desk. "
  "A tall potted plant stands at one end of the desk, and a framed painting hangs on the wall behind it. No people anywhere.",
  ["Some luggage has been placed next to a counter.", "Some suitcases are being carried up the stairs.", "A painting is being hung on the wall.", "Some plants are being watered."],
  ["not_in_stimulus", "meaning", "association"], "D",
  "กระเป๋าเดินทางถูกวางไว้ข้างเคาน์เตอร์ต้อนรับ has been placed บอกสภาพที่วางอยู่แล้ว (luggage = suitcases, counter = desk)",
  ["ไม่มีคนและไม่มีบันได กับดัก being + V3 ต้องมีคนกำลังทำอยู่", "ภาพแขวนอยู่แล้ว ไม่มีคนกำลังแขวน", "มีต้นไม้จริง แต่ไม่มีใครรดน้ำ"]),
]
items = []
for n, qt, lvl, dom, acc, brief, st, codes, key, why, notes in P1:
    s, nt, dt = place(st, [None] + notes, [None] + codes, key, "ABCD")
    items.append({"item_id": f"P1-003-{n}", "part": 1, "skill": "listening", "question_type": qt, "difficulty_level": lvl,
                  "cefr": CEFR(lvl), "domain": dom, "accent": acc, "photo_brief": brief, "photo": f"photos/P1-003-{n}.jpg",
                  "statements": s, "key": key, "distractor_types": dt, "rationale_th": why, "distractor_notes_th": nt, **BASE})
write(1, "P1-003", {"audio": {"start_number": 1, "gap_after_item_sec": 5}, "items": items})

# ---------- Part 2 (Q4-8) ----------
W, R, S, A = "wrong_q_type", "repeated_word", "sound_alike", "association"
P2 = [
 ("01", "wh_when", 3, "purchasing_orders", ("US", "UK"), "When is the new printer being delivered?",
  ["Sometime on Thursday morning.", "To the second floor.", "I'll print it for you."], [W, S], False, "B",
  "ถาม When ต้องตอบเวลา: เช้าวันพฤหัสบดี", ["ตอบสถานที่ เหมือนคำถาม Where", "print เสียงคล้าย printer แต่ไม่ได้ตอบเวลา"]),
 ("02", "wh_who", 5, "hr_recruiting", ("UK", "AU"), "Who's leading tomorrow's training session?",
  ["Check the schedule on the intranet.", "It's leading to the main road.", "Yes, it was very useful."], [R, W], True, "A",
  "ตอบอ้อม: ไม่บอกชื่อ แต่บอกว่าดูได้ในตารางบนอินทราเน็ต", ["leading ซ้ำแต่หมายถึงถนนที่นำไปสู่", "ตอบ Yes ใช้กับคำถาม Who ไม่ได้ และเป็นอดีต"]),
 ("03", "yes_no", 4, "technology_it", ("AU", "CA"), "Have you updated the software on your laptop?",
  ["Not yet. I'll do it after lunch.", "A newer laptop model.", "At the IT help desk."], [R, W], False, "C",
  "ถาม Have you...? ตอบ Not yet = ยังไม่ได้ทำ แล้วบอกว่าจะทำหลังมื้อเที่ยง", ["laptop ซ้ำแต่ไม่ได้ตอบคำถาม", "ตอบสถานที่ เหมือนคำถาม Where"]),
 ("04", "choice", 6, "dining_catering", ("CA", "US"), "Should we order lunch in or eat at the café?",
  ["It's nice out, so let's go to the café.", "I ordered it last week.", "Yes, at twelve thirty."], [R, W], True, "B",
  "คำถามแบบเลือก A or B ตอบเลือกไปคาเฟ่ พร้อมเหตุผลว่าอากาศดี", ["order ซ้ำแต่เป็นเรื่องที่สั่งไปแล้ว", "คำถาม or ตอบ Yes ไม่ได้"]),
 ("05", "statement", 7, "finance_budget", ("US", "AU"), "The quarterly budget report still has a few errors.",
  ["I'll go over the figures again this afternoon.", "A quarterly magazine subscription.", "It was reported in the news."], [R, R], True, "A",
  "เป็นประโยคบอกเล่าว่ารายงานยังมีข้อผิดพลาด คำตอบที่เหมาะคือจะตรวจตัวเลขอีกรอบบ่ายนี้", ["quarterly ซ้ำแต่เป็นนิตยสารรายไตรมาส", "reported เสียงคล้าย report แต่เป็นเรื่องข่าว"]),
]
items = []
for n, qt, lvl, dom, (ap, ar), prompt, opts, codes, indirect, key, why, notes in P2:
    r, nt, dt = place(opts, [None] + notes, [None] + codes, key, "ABC")
    items.append({"item_id": f"P2-002-{n}", "part": 2, "skill": "listening", "question_type": qt, "difficulty_level": lvl,
                  "cefr": CEFR(lvl), "domain": dom, "prompt_text": prompt, "responses": r, "accent_prompt": ap,
                  "accent_response": ar, "indirect_key": indirect, "key": key, "distractor_types": dt,
                  "rationale_th": why, "distractor_notes_th": nt, **BASE})
write(2, "P2-002", {"audio": {"directions": "standard_part2", "gap_after_item_sec": 5, "start_number": 4}, "items": items})

# ---------- Part 3 (Q9-14) ----------
c1 = {"conv_id": "P3-002-C01", "domain": "purchasing_orders",
      "speakers": [{"label": "W", "gender": "F", "accent": "US"}, {"label": "M", "gender": "M", "accent": "AU"}],
      "script": [
          {"speaker": "W", "text": "Hi, this is Laura Chen from Pinewood Accounting. We ordered twenty boxes of printer paper from your store last week, but only ten arrived this morning."},
          {"speaker": "M", "text": "I'm sorry about that, Ms. Chen. Let me check your order. It looks like the rest was out of stock at our warehouse. It should be ready to ship on Friday."},
          {"speaker": "W", "text": "Friday is too late. We have to print our clients' tax reports on Wednesday."},
          {"speaker": "M", "text": "I understand. Our downtown branch has some in stock. If you can pick it up there today, I'll take ten percent off your order."},
          {"speaker": "W", "text": "That works. I'll send someone over this afternoon."}],
      "graphic": None, "items": [
    mc("P3-002-01", 3, "listening", "reason_problem", 4, "purchasing_orders",
       ["Part of an order did not arrive.", "A delivery was damaged.", "She was charged the wrong price.", "A printer is not working."],
       ["association", "not_in_stimulus", "repeated_word"],
       "ผู้หญิงสั่งกระดาษ 20 กล่องแต่ได้มาแค่ 10 กล่อง = ของมาไม่ครบ",
       ["เป็นปัญหาการส่งของเหมือนกัน แต่ไม่ได้พูดว่าของเสียหาย", "ไม่มีการพูดถึงราคาผิด", "มีคำว่า printer แต่เป็นกระดาษพิมพ์ ไม่ใช่เครื่องเสีย"],
       "D", question="What problem does the woman report?"),
    mc("P3-002-02", 3, "listening", "detail", 5, "purchasing_orders",
       ["Some reports will be printed.", "A shipment will arrive.", "A warehouse will reopen.", "Her company will move offices."],
       ["wrong_time", "association", "not_in_stimulus"],
       "ผู้หญิงบอกว่า We have to print our clients' tax reports on Wednesday",
       ["ของที่เหลือจะพร้อมส่งวันศุกร์ ไม่ใช่วันพุธ", "มีคำว่า warehouse แต่ไม่ได้พูดว่าจะเปิดใหม่", "ไม่มีการพูดถึงการย้ายออฟฟิศ"],
       "B", question="According to the woman, what will happen on Wednesday?"),
    mc("P3-002-03", 3, "listening", "next_action", 5, "purchasing_orders",
       ["Send an employee to a store", "Cancel her order", "Visit a client", "Pay for express shipping"],
       ["contradiction", "association", "not_in_stimulus"],
       "ผู้หญิงพูดว่า I'll send someone over this afternoon = จะส่งพนักงานไปรับของที่สาขา",
       ["เธอตกลงไปรับของ ไม่ได้ยกเลิก", "มีคำว่า clients แต่ไม่ได้จะไปพบลูกค้า", "ไม่มีการพูดถึงการจ่ายค่าส่งด่วน"],
       "A", question="What will the woman most likely do this afternoon?"),
]}
c2 = {"conv_id": "P3-002-C02", "domain": "office_meetings",
      "speakers": [{"label": "M", "gender": "M", "accent": "UK"}, {"label": "W", "gender": "F", "accent": "CA"}],
      "script": [
          {"speaker": "M", "text": "Jessica, have you booked a room at the Riverside Hotel for next month's sales training?"},
          {"speaker": "W", "text": "Not yet. I've got their list of meeting rooms right here. How many people did you say are coming?"},
          {"speaker": "M", "text": "Eighteen have confirmed, and I don't expect more than that. The budget is tight this year, so let's not pay for space we don't need."},
          {"speaker": "W", "text": "Then we should take the smallest room that still fits everyone. I'll call the hotel this afternoon. Should I ask about lunch, too?"},
          {"speaker": "M", "text": "Yes, please. Find out whether they can provide sandwiches for the group."}],
      "graphic": {"type": "table", "title": "Riverside Hotel: Meeting Rooms", "columns": ["Room", "Seats"],
                  "rows": [["Maple Room", "12"], ["Cedar Room", "20"], ["Oak Room", "35"], ["Pine Room", "50"]]},
      "items": [
    mc("P3-002-04", 3, "listening", "gist", 3, "office_meetings",
       ["A training session", "A product launch", "A hotel renovation", "A job interview"],
       ["association", "repeated_word", "not_in_stimulus"],
       "ผู้ชายถามเรื่องจองห้องสำหรับ next month's sales training = กำลังเตรียมงานอบรม",
       ["เกี่ยวกับฝ่ายขายแต่ไม่ได้พูดถึงการเปิดตัวสินค้า", "มีคำว่า hotel แต่ไม่ได้พูดถึงการปรับปรุงโรงแรม", "ไม่มีการสัมภาษณ์งาน"],
       "C", question="What are the speakers mainly discussing?"),
    fixed("P3-002-05", 3, "graphic", 6, "office_meetings", ["Maple Room", "Cedar Room", "Oak Room", "Pine Room"], "B",
          {"A": "too_narrow", "C": "too_broad", "D": "too_broad"},
          "มีคน 18 คน และจะเลือกห้องที่เล็กที่สุดที่ยังจุคนได้ทั้งหมด ห้องที่มี 20 ที่นั่งคือ Cedar Room",
          {"A": "12 ที่นั่ง ไม่พอสำหรับ 18 คน", "C": "จุได้ แต่ใหญ่เกินไปและเปลืองงบ", "D": "ใหญ่ที่สุด ขัดกับที่บอกว่างบจำกัด"},
          question="Look at the graphic. Which room will the woman most likely book?"),
    mc("P3-002-06", 3, "listening", "suggestion_request", 5, "office_meetings",
       ["Find out about lunch options", "Send a list of attendees", "Confirm the training budget", "Book hotel rooms for guests"],
       ["association", "repeated_word", "association"],
       "ผู้ชายขอให้ถามโรงแรมว่ามีแซนด์วิชให้กลุ่มได้ไหม = สอบถามเรื่องอาหารกลางวัน",
       ["พูดถึงจำนวนคน แต่ไม่ได้ขอรายชื่อ", "มีคำว่า budget แต่ไม่ได้ขอให้ยืนยันงบ", "จองห้องประชุม ไม่ใช่ห้องพัก"],
       "A", question="What does the man ask the woman to do?"),
]}
write(3, "P3-002", {"audio": {"start_number": 9, "gap_after_question_sec": 8, "gap_after_graphic_question_sec": 12},
                    "conversations": [c1, c2]})

# ---------- Part 4 (Q15-20) ----------
t1 = {"talk_id": "P4-002-T01", "talk_type": "announcement", "domain": "manufacturing",
      "speaker": {"gender": "M", "accent": "US"},
      "script": [
          "Good morning, everyone. Before the first shift starts, I have a quick announcement.",
          "As you know, the new packaging machine on Line Three was installed last weekend. Starting today, it will run at full speed, which means we'll be able to pack about twice as many boxes per hour.",
          "Because the machine is new, a technician from the manufacturer will be here all week. If you notice anything unusual, please stop the line and contact her right away. Don't try to fix it yourself.",
          "Also, everyone working on Line Three needs to complete a short safety course by Friday. It's online. Trust me, it's not long.",
          "The link is on the notice board in the break room. Thanks, and have a good shift."],
      "graphic": None, "items": [
    mc("P4-002-01", 4, "listening", "speaker_or_audience", 3, "manufacturing",
       ["Factory workers", "Machine designers", "Delivery drivers", "Store customers"],
       ["association", "association", "not_in_stimulus"],
       "ผู้พูดพูดถึงกะทำงาน (shift) สายการผลิต Line Three และเครื่องแพ็กของ ผู้ฟังจึงเป็นพนักงานโรงงาน",
       ["มีเครื่องจักรใหม่ แต่ผู้ฟังเป็นคนใช้เครื่อง ไม่ใช่คนออกแบบ", "พูดถึงการแพ็กกล่อง แต่ไม่ได้พูดถึงการขนส่ง", "ไม่มีลูกค้าในเรื่องนี้"],
       "B", question="Who most likely are the listeners?"),
    mc("P4-002-02", 4, "listening", "detail", 5, "manufacturing",
       ["Pack products more quickly", "Reduce energy costs", "Hire fewer staff", "Use smaller boxes"],
       ["not_in_stimulus", "not_in_stimulus", "repeated_word"],
       "ผู้พูดบอกว่าเครื่องใหม่แพ็กกล่องได้ประมาณสองเท่าต่อชั่วโมง = แพ็กสินค้าได้เร็วขึ้น",
       ["ไม่มีการพูดถึงค่าไฟ", "ไม่มีการพูดถึงการลดพนักงาน", "มีคำว่า boxes แต่ไม่ได้พูดถึงขนาดกล่อง"],
       "D", question="According to the speaker, what will the new machine allow the company to do?"),
    mc("P4-002-03", 4, "listening", "implied_meaning", 7, "manufacturing",
       ["To encourage the listeners to complete a course", "To apologize for a delay", "To explain why a meeting was canceled", "To complain about a work schedule"],
       ["not_in_stimulus", "not_in_stimulus", "association"],
       "ผู้พูดบอกว่าต้องทำคอร์สความปลอดภัยให้เสร็จภายในวันศุกร์ แล้วพูดว่ามันไม่ยาวหรอก เพื่อให้ผู้ฟังไม่รู้สึกว่าเป็นภาระและยอมทำ",
       ["ไม่มีอะไรล่าช้า", "ไม่มีการยกเลิกประชุม", "เป็นเรื่องกะทำงาน แต่ผู้พูดไม่ได้บ่นเรื่องตารางงาน"],
       "C", question="Why does the speaker say, \"Trust me, it's not long\"?"),
]}
t2 = {"talk_id": "P4-002-T02", "talk_type": "telephone_message", "domain": "housing_property",
      "speaker": {"gender": "F", "accent": "UK"},
      "script": [
          "Hi, Mr. Patel. This is Olivia from Greenfield Realty, returning your call about the apartments on Elm Street.",
          "You mentioned that you'd really like a place with a balcony. Unfortunately, the two cheapest units don't have one, and the most expensive unit was rented yesterday.",
          "So there's just one apartment left that matches what you're looking for. It's on a high floor, and the building has a small gym for residents.",
          "I can show it to you on Saturday morning. Please call me back to confirm a time.",
          "And when you come, bring a copy of your most recent pay statement, since the landlord asks every applicant for proof of income."],
      "graphic": {"type": "price_list", "title": "Elm Street Apartments: Available Units", "columns": ["Unit", "Monthly Rent"],
                  "rows": [["Unit 2A", "$950"], ["Unit 3C", "$1,100"], ["Unit 4B", "$1,250"], ["Unit 5D", "$1,400"]]},
      "items": [
    mc("P4-002-04", 4, "listening", "purpose", 4, "housing_property",
       ["To respond to a question about housing", "To collect a rent payment", "To announce a building renovation", "To cancel an appointment"],
       ["association", "not_in_stimulus", "contradiction"],
       "ผู้พูดโทรกลับเรื่องที่ Mr. Patel สอบถามเรื่องอพาร์ตเมนต์ (returning your call about the apartments)",
       ["พูดถึงค่าเช่าในตาราง แต่ไม่ได้โทรมาเก็บเงิน", "ไม่มีการพูดถึงการปรับปรุงอาคาร", "เธอเสนอนัดดูห้องวันเสาร์ ไม่ได้ยกเลิกนัด"],
       "A", question="Why is the speaker calling?"),
    fixed("P4-002-05", 4, "graphic", 7, "housing_property", ["$950", "$1,100", "$1,250", "$1,400"], "C",
          {"A": "contradiction", "B": "contradiction", "D": "contradiction"},
          "สองห้องที่ถูกที่สุด (2A, 3C) ไม่มีระเบียง และห้องแพงที่สุด (5D) ถูกเช่าไปแล้ว ห้องที่เหลือคือ Unit 4B ค่าเช่า $1,250",
          {"A": "ห้องถูกที่สุด ไม่มีระเบียง", "B": "ห้องถูกอันดับสอง ไม่มีระเบียง", "D": "ห้องแพงที่สุด ถูกเช่าไปเมื่อวาน"},
          question="Look at the graphic. What is the monthly rent of the apartment the speaker will show?"),
    mc("P4-002-06", 4, "listening", "next_action_request", 5, "housing_property",
       ["Proof of his earnings", "A signed lease", "A security deposit", "A photo ID"],
       ["association", "association", "not_in_stimulus"],
       "ผู้พูดขอให้นำสลิปเงินเดือนล่าสุดมา (pay statement) เพราะเจ้าของต้องการหลักฐานรายได้ = proof of earnings",
       ["เกี่ยวกับการเช่า แต่ยังไม่ถึงขั้นเซ็นสัญญา", "เกี่ยวกับการเช่า แต่ไม่ได้ขอเงินมัดจำ", "ไม่ได้พูดถึงบัตรประจำตัว"],
       "A", question="What does the speaker ask the listener to bring?"),
]}
write(4, "P4-002", {"audio": {"start_number": 15, "gap_after_question_sec": 8, "gap_after_graphic_question_sec": 12},
                    "talks": [t1, t2]})

# ---------- Part 5 (Q21-27) ----------
G = "grammar"
P5 = [
 ("01", "word_form", 3, "marketing_sales", "The marketing team has prepared a ______ report on last year's customer survey results.",
  ["detailed", "detail", "detailing", "details"], ["word_form"] * 3, "B",
  "ช่องว่างอยู่ระหว่าง a กับคำนาม report ต้องใช้คุณศัพท์ detailed = ละเอียด",
  ["detail เป็นคำนามหรือกริยา", "detailing เป็น V-ing ไม่ใช้ขยายคำนามแบบนี้", "details เป็นคำนามพหูพจน์ ใช้กับ a ไม่ได้"]),
 ("02", "tense_voice_agreement", 4, "office_meetings", "Ms. Ruiz ______ this week's department meeting because the manager is away on a business trip.",
  ["is leading", "to lead", "leading", "have led"], [G] * 3, "D",
  "ประโยคต้องมีกริยาแท้ และประธาน Ms. Ruiz เป็นเอกพจน์ is leading = กำลังจะเป็นผู้นำประชุม (ช่วงสัปดาห์นี้)",
  ["to + V1 เป็นกริยาแท้ไม่ได้", "V-ing เป็นกริยาแท้ไม่ได้ถ้าไม่มี is", "have ใช้กับประธานพหูพจน์ Ms. Ruiz ต้องใช้ has"]),
 ("03", "preposition", 5, "shipping_logistics", "All online orders received ______ 3 P.M. will be shipped on the following business day.",
  ["after", "between", "during", "among"], [G] * 3, "A",
  "after 3 P.M. = หลังบ่ายสามโมง คำสั่งซื้อที่เข้ามาหลังเวลานี้จะส่งวันทำการถัดไป",
  ["between ต้องมีสองจุด เช่น between 1 and 3 P.M.", "during ใช้กับช่วงเวลา ไม่ใช้กับเวลาจุดเดียว", "among ใช้กับกลุ่มของสิ่งของหรือคน"]),
 ("04", "conjunction_connector", 6, "finance_budget", "______ the cost of raw materials increased sharply, the company managed to keep its prices the same this year.",
  ["Although", "Because", "Despite", "Unless"], [G, G, G], "C",
  "สองประโยคขัดแย้งกัน (ต้นทุนขึ้น แต่ราคาเท่าเดิม) และตามด้วยประโยคเต็ม จึงใช้ Although",
  ["Because บอกเหตุผล ความหมายไม่เข้ากัน", "Despite ตามด้วยคำนาม ไม่ตามด้วยประโยค", "Unless = ถ้าไม่ ความหมายไม่เข้ากัน"]),
 ("05", "pronoun_determiner", 5, "hr_recruiting", "New employees should bring ______ signed contracts to the orientation session on Monday morning.",
  ["their", "them", "they", "theirs"], [G] * 3, "B",
  "หน้าคำนาม contracts ต้องใช้คำแสดงความเป็นเจ้าของ their",
  ["them เป็นกรรม ใช้หน้าคำนามไม่ได้", "they เป็นประธาน", "theirs ใช้แทนคำนาม ไม่วางหน้าคำนาม"]),
 ("06", "word_form", 7, "technology_it", "The upgraded software allows our support staff to handle customer requests much more ______ than before.",
  ["efficiently", "efficient", "efficiency", "efficiencies"], ["word_form"] * 3, "D",
  "more ______ ขยายกริยา handle จึงต้องใช้กริยาวิเศษณ์ efficiently",
  ["efficient เป็นคุณศัพท์ ขยายกริยาไม่ได้", "efficiency เป็นคำนาม", "efficiencies เป็นคำนามพหูพจน์"]),
 ("07", "vocabulary_collocation", 8, "health_clinic", "Patients are asked to arrive fifteen minutes early so that they can ______ the necessary registration forms.",
  ["complete", "attend", "occupy", "achieve"], ["collocation"] * 3, "A",
  "complete a form = กรอกแบบฟอร์ม เป็นคำที่ใช้คู่กันเสมอ",
  ["attend ใช้กับการเข้าร่วม เช่น attend a meeting", "occupy = ครอบครองพื้นที่", "achieve ใช้กับเป้าหมาย เช่น achieve a goal"]),
]
items = []
for n, qt, lvl, dom, stem, opts, codes, key, why, notes in P5:
    o, nt, dt = place(opts, [None] + notes, [None] + codes, key, "ABCD")
    items.append({"item_id": f"P5-002-{n}", "part": 5, "skill": "reading", "question_type": qt, "difficulty_level": lvl,
                  "cefr": CEFR(lvl), "domain": dom, "stem": stem, "options": o, "key": key, "distractor_types": dt,
                  "rationale_th": why, "distractor_notes_th": nt, **BASE})
write(5, "P5-002", {"items": items})

# ---------- Part 6 (Q28-31) ----------
p6 = {"text_id": "P6-002-T01", "text_type": "notice", "domain": "office_facilities",
      "heading": "Notice to All Tenants: Harbor View Office Tower",
      "body": ("Please be advised that the main elevators in the Harbor View Office Tower will be [1] on Saturday, October 12, "
               "from 8:00 A.M. to 6:00 P.M. Technicians will replace the control systems in all four elevators. [2]\n\n"
               "During this time, tenants who need to enter the building may use the service elevator located [3] the loading dock "
               "on Bay Street. We recognize that this work may cause some inconvenience, and we appreciate your patience. "
               "Once the work is finished, the elevators will be faster and more [4].\n\n"
               "If you have any questions, please contact the building management office at extension 200."),
      "items": [
    mc("P6-002-01", 6, "reading", "vocabulary_collocation", 5, "office_facilities",
       ["unavailable", "unemployed", "uncertain", "unfinished"], ["meaning"] * 3,
       "ลิฟต์จะใช้ไม่ได้ในวันที่ซ่อม unavailable = ไม่พร้อมใช้งาน",
       ["unemployed = ตกงาน ใช้กับคน", "uncertain = ไม่แน่นอน ไม่เข้ากับวันเวลาที่ระบุชัดเจน", "unfinished = ยังไม่เสร็จ ใช้กับงาน ไม่ใช่ลิฟต์"],
       "C", blank=1),
    mc("P6-002-02", 6, "reading", "sentence_insertion", 6, "office_facilities",
       ["The work is expected to take the entire day.", "The elevators were installed only last month.",
        "All tenants must move out of their offices by Friday.", "Visitors may park in the garage free of charge."],
       ["contradiction", "contradiction", "not_in_stimulus"],
       "ประโยคก่อนหน้าพูดถึงงานเปลี่ยนระบบควบคุมลิฟต์ และระบุเวลา 8:00-18:00 ประโยคที่บอกว่างานจะใช้เวลาทั้งวันจึงต่อเนื่องที่สุด",
       ["ถ้าลิฟต์เพิ่งติดตั้งเดือนที่แล้ว ก็ไม่ต้องเปลี่ยนระบบใหม่", "ผู้เช่ายังเข้าอาคารได้ทางลิฟต์ขนของ ไม่ต้องย้ายออก", "ไม่มีเรื่องที่จอดรถในประกาศ"],
       "B", blank=2),
    mc("P6-002-03", 6, "reading", "preposition", 4, "office_facilities",
       ["near", "among", "during", "onto"], [G] * 3,
       "located near the loading dock = ตั้งอยู่ใกล้ลานขนถ่ายสินค้า",
       ["among ใช้กับกลุ่มหลายสิ่ง", "during ใช้กับช่วงเวลา", "onto ใช้กับการเคลื่อนขึ้นไปบนบางสิ่ง"],
       "A", blank=3),
    mc("P6-002-04", 6, "reading", "word_form", 6, "office_facilities",
       ["reliable", "reliably", "rely", "reliability"], ["word_form"] * 3,
       "faster and more ______ ต่อจาก will be ต้องใช้คุณศัพท์คู่กับ faster จึงเป็น reliable",
       ["reliably เป็นกริยาวิเศษณ์ ใช้หลัง be แบบนี้ไม่ได้", "rely เป็นกริยา", "reliability เป็นคำนาม ใช้กับ more ในรูปนี้ไม่ได้"],
       "D", blank=4),
]}
write(6, "P6-002", {"start_number": 28, "texts": [p6]})

# ---------- Part 7 (Q32-40) ----------
g1 = {"group_id": "P7-002-G01", "passage_kind": "single", "domain": "dining_catering",
      "passages": [{"passage_type": "advertisement", "title": "Bella's Kitchen",
                    "body": ("Bella's Kitchen: Now Open in Riverside Mall!\n\nFresh Italian food, made from scratch every morning. "
                             "Join us for our grand opening week, June 3 to 9. All pasta dishes are 20% off, and every table receives a free dessert.\n\n"
                             "Reservations are recommended for dinner, but walk-in guests are always welcome at lunch. "
                             "We also cater office events for groups of 10 to 100 people.\n\n"
                             "Call 555-0148 or visit bellaskitchen.com to book a table or place a catering order.")}],
      "items": [
    mc("P7-002-01", 7, "reading", "main_idea_purpose", 3, "dining_catering",
       ["To announce the opening of a restaurant", "To advertise a cooking class", "To recruit kitchen staff", "To introduce a new shopping mall"],
       ["association", "not_in_stimulus", "repeated_word"],
       "หัวโฆษณาคือ Now Open และพูดถึง grand opening week = ประกาศเปิดร้านอาหารใหม่",
       ["เกี่ยวกับอาหาร แต่ไม่มีคลาสสอนทำอาหาร", "ไม่มีการรับสมัครพนักงาน", "ห้างมีอยู่แล้ว ร้านแค่เปิดในห้าง"],
       "B", needs_passages=[1], question="What is the purpose of the advertisement?"),
    mc("P7-002-02", 7, "reading", "not_true", 5, "dining_catering",
       ["It is open seven days a week.", "It is located in a shopping center.", "It provides food for business events.", "It serves lunch guests without a reservation."],
       ["mentioned_not_answer"] * 3,
       "โฆษณาไม่ได้บอกวันเปิดทำการ ส่วนข้ออื่นมีระบุไว้ทั้งหมด",
       ["มีระบุ: Now Open in Riverside Mall", "มีระบุ: cater office events", "มีระบุ: walk-in guests are always welcome at lunch"],
       "D", needs_passages=[1], question="What is NOT stated about Bella's Kitchen?"),
]}
g2 = {"group_id": "P7-002-G02", "passage_kind": "single", "domain": "hr_recruiting",
      "passages": [{"passage_type": "email", "title": "To: All staff | From: Daniel Moore | Subject: New vacation request process",
                    "body": ("Dear colleagues,\n\nStarting May 1, all vacation requests must be submitted through the new HR portal instead of by e-mail. "
                             "The portal shows how many vacation days you have left, so you no longer need to contact our office to check your balance.\n\n"
                             "Please submit requests at least two weeks before your planned time off. Requests for more than five days in a row "
                             "also require approval from your department head.\n\n"
                             "A short video guide is available on the portal's home page. If you have trouble logging in, please contact the IT help desk rather than HR.\n\n"
                             "Best regards,\nDaniel Moore\nHuman Resources")}],
      "items": [
    mc("P7-002-03", 7, "reading", "vocabulary_in_context", 6, "hr_recruiting",
       ["remaining amount", "steady position", "payment", "comparison"], ["meaning"] * 3,
       "check your balance ในที่นี้คือเช็กจำนวนวันลาที่เหลือ = remaining amount",
       ["balance แปลว่าการทรงตัวได้ แต่ไม่เข้ากับเรื่องวันลา", "balance ในบัญชีเงินอาจเกี่ยวกับเงิน แต่ที่นี่หมายถึงวันลา ไม่ใช่การจ่ายเงิน", "ไม่ได้มีการเปรียบเทียบอะไร"],
       "A", needs_passages=[1], question="In the e-mail, the word \"balance\" in paragraph 1, line 3, is closest in meaning to"),
    mc("P7-002-04", 7, "reading", "inference", 6, "hr_recruiting",
       ["They need an extra approval.", "They must apply one month in advance.", "They must contact the IT help desk.", "They cannot use the new portal."],
       ["contradiction", "mentioned_not_answer", "contradiction"],
       "ลาเกิน 5 วันติดต่อกันต้องได้รับอนุมัติจากหัวหน้าแผนกเพิ่ม การลา 7 วันจึงต้องมีการอนุมัติเพิ่มอีกขั้น",
       ["อีเมลบอกให้ยื่นล่วงหน้าอย่างน้อย 2 สัปดาห์ ไม่ใช่ 1 เดือน", "IT help desk ใช้เมื่อเข้าระบบไม่ได้ ไม่เกี่ยวกับจำนวนวันลา", "ทุกคนต้องยื่นผ่านพอร์ทัลใหม่"],
       "C", needs_passages=[1], question="What is suggested about employees who want to take seven days off?"),
]}
g3 = {"group_id": "P7-002-G03", "passage_kind": "double", "domain": "travel_hotels",
      "passages": [
          {"passage_type": "web_page", "title": "Lakeside Boat Tours: Summer Schedule",
           "body": ("Morning Wildlife Tour | 8:00 A.M. | 2 hours | $35\n"
                    "Island Lunch Cruise | 11:30 A.M. | 3 hours | $60 (lunch included)\n"
                    "Sunset Tour | 6:30 P.M. | 90 minutes | $45\n\n"
                    "Groups of eight or more receive 15% off. All tours depart from Pier 4. Children under 6 ride free. "
                    "Tours may be canceled in strong winds. In that case, tickets are fully refunded or can be used on another date.")},
          {"passage_type": "email", "title": "To: bookings@lakesideboats.com | From: Hannah Ito | Date: July 2 | Subject: Group booking",
           "body": ("Hello,\n\nI'm organizing an outing for my team of ten people on Friday, July 18. We would like a tour that includes a meal, "
                    "so we don't have to arrange food separately, and we need to be back at the office by 3:30 P.M. "
                    "Could you tell me whether your group discount applies to this tour?\n\n"
                    "Also, two of my colleagues get seasick easily. Is the lake usually calm in the middle of the day?\n\n"
                    "Thank you,\nHannah Ito\nOffice Manager, Brightline Design")}],
      "items": [
    mc("P7-002-05", 7, "reading", "detail", 4, "travel_hotels",
       ["They may be canceled because of the weather.", "They leave from different piers.", "They are free for children under 12.", "They must be booked online."],
       ["contradiction", "contradiction", "not_in_stimulus"],
       "เว็บไซต์บอกว่า Tours may be canceled in strong winds = อาจยกเลิกเพราะสภาพอากาศ",
       ["ทุกทัวร์ออกจาก Pier 4 ท่าเดียว", "เด็กที่ขึ้นฟรีคืออายุต่ำกว่า 6 ปี ไม่ใช่ 12", "ไม่ได้บอกว่าต้องจองออนไลน์"],
       "A", needs_passages=[1], question="What is indicated about the tours?"),
    mc("P7-002-06", 7, "reading", "main_idea_purpose", 4, "travel_hotels",
       ["To ask about a group outing", "To complain about a canceled tour", "To request a refund", "To change a reservation date"],
       ["not_in_stimulus", "association", "not_in_stimulus"],
       "Ms. Ito เขียนมาสอบถามเรื่องพาทีม 10 คนไปเที่ยวทางเรือ และถามเรื่องส่วนลดกลุ่ม",
       ["ยังไม่ได้จองหรือถูกยกเลิก", "เว็บไซต์พูดถึงการคืนเงิน แต่เธอไม่ได้ขอคืนเงิน", "เธอยังไม่มีการจอง จึงไม่มีวันที่ต้องเปลี่ยน"],
       "D", needs_passages=[2], question="Why did Ms. Ito write the e-mail?"),
    mc("P7-002-07", 7, "reading", "cross_reference", 7, "travel_hotels",
       ["The Island Lunch Cruise", "The Morning Wildlife Tour", "The Sunset Tour", "A private dinner cruise"],
       ["too_narrow", "wrong_time", "not_in_stimulus"],
       "เธอต้องการทัวร์ที่มีอาหาร และต้องกลับถึงออฟฟิศก่อน 15:30 Island Lunch Cruise มีอาหารกลางวัน ออก 11:30 ใช้เวลา 3 ชั่วโมง กลับถึงประมาณ 14:30",
       ["ทันเวลา แต่ไม่มีอาหาร", "ออก 18:30 หลังเวลาที่ต้องกลับออฟฟิศ", "ไม่มีทัวร์นี้ในตาราง"],
       "B", needs_passages=[1, 2], question="Which tour will Ms. Ito's team most likely take?"),
    mc("P7-002-08", 7, "reading", "cross_reference", 6, "travel_hotels",
       ["15 percent", "10 percent", "20 percent", "No discount"],
       ["repeated_word", "not_in_stimulus", "contradiction"],
       "ทีมมี 10 คน ซึ่งถึงเกณฑ์กลุ่ม 8 คนขึ้นไป จึงได้ส่วนลด 15%",
       ["10 คือจำนวนคนในทีม ไม่ใช่ส่วนลด", "ไม่มีส่วนลด 20% ในเว็บไซต์", "กลุ่ม 10 คนได้ส่วนลดตามเงื่อนไข"],
       "C", needs_passages=[1, 2], question="What discount will Ms. Ito's group most likely receive?"),
    mc("P7-002-09", 7, "reading", "inference", 5, "travel_hotels",
       ["They may feel unwell on a boat.", "They will join the tour later.", "They work near Pier 4.", "They have taken a boat tour before."],
       ["not_in_stimulus", "association", "not_in_stimulus"],
       "get seasick easily = เมาเรือง่าย จึงอาจรู้สึกไม่สบายเมื่ออยู่บนเรือ",
       ["ไม่มีการพูดว่าจะตามมาทีหลัง", "Pier 4 เป็นท่าเรือของทัวร์ ไม่ใช่ที่ทำงาน", "ไม่มีข้อมูลว่าเคยไปทัวร์มาก่อน"],
       "A", needs_passages=[2], question="What is suggested about two of Ms. Ito's colleagues?"),
]}
write(7, "P7-002", {"start_number": 32, "sets": [g1, g2, g3]})
print("wrote 7 sets")
