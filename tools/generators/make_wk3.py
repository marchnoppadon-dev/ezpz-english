"""Write week-3 lessons: L07 (Part 2 Wh-), L08 (agreement/pronouns, Part 5), L09 (Part 2 traps) + drills."""
import json
from pathlib import Path

BASE = Path(r"D:\ClaudeCode\ezpz-english\course\toeic-foundation\lessons")
CEFR = lambda l: "A2" if l <= 3 else "B1" if l <= 5 else "B2"
ACC = [("US", "UK"), ("UK", "AU"), ("AU", "CA"), ("CA", "US")]


def place(opts, notes, dts, target, letters):
    """opts/notes/dts are written with the key first (index 0); move it to `target`."""
    n = len(opts)
    order = list(range(n))
    t = letters.index(target)
    order[0], order[t] = order[t], order[0]          # position p shows original option order[p]
    new_opts = [opts[order[p]] for p in range(n)]
    pos_of = {order[p]: p for p in range(n)}
    new_notes = {letters[pos_of[i]]: notes[i] for i in range(1, n)}
    new_dts = {letters[pos_of[i]]: dts[i] for i in range(1, n)}
    return dict(zip(letters, new_opts)), dict(sorted(new_notes.items())), dict(sorted(new_dts.items()))


def part2(lesson, name, set_id, mode, rows, keys):
    items = []
    for k, (iid, qt, lvl, dom, prompt, opts, dts, indirect, why, notes) in enumerate(rows):
        resp, nt, dt = place(opts, [None] + notes, [None] + dts, keys[k], "ABC")
        ap, ar = ACC[k % 4]
        items.append({"item_id": f"{set_id}{iid[1:]}", "part": 2, "skill": "listening", "question_type": qt,
                      "difficulty_level": lvl, "cefr": CEFR(lvl), "domain": dom, "prompt_text": prompt, "responses": resp,
                      "accent_prompt": ap, "accent_response": ar, "indirect_key": indirect, "key": keys[k],
                      "distractor_types": dt, "rationale_th": why, "distractor_notes_th": nt, "status": "draft", "pool": "course"})
    (BASE / lesson).mkdir(exist_ok=True)
    (BASE / lesson / f"{name}.json").write_text(json.dumps(
        {"set_id": set_id, "lesson": lesson, "part": 2, "version": 1, "created": "2026-11-26", "mode": mode,
         "audio": {"directions": "standard_part2", "gap_after_item_sec": 5}, "items": items}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def part5(lesson, name, set_id, mode, rows, keys, qt):
    items = []
    for k, (iid, rule, lvl, dom, stem, opts, why, notes) in enumerate(rows):
        o, nt, dt = place(opts, [None] + notes, [None] + ["grammar"] * 3, keys[k], "ABCD")
        items.append({"item_id": f"{set_id}{iid[1:]}", "part": 5, "skill": "reading", "question_type": qt, "rule": rule,
                      "difficulty_level": lvl, "cefr": CEFR(lvl), "domain": dom, "stem": stem, "options": o, "key": keys[k],
                      "distractor_types": dt, "rationale_th": why, "distractor_notes_th": nt, "status": "draft", "pool": "course"})
    (BASE / lesson).mkdir(exist_ok=True)
    (BASE / lesson / f"{name}.json").write_text(json.dumps(
        {"set_id": set_id, "lesson": lesson, "part": 5, "version": 1, "created": "2026-11-26", "mode": mode, "items": items},
        ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


W = "wrong_q_type"; R = "repeated_word"; S = "sound_alike"; A = "association"
# Part 2 rows: (id, type, level, domain, prompt, [key, d1, d2], [dt1, dt2], indirect, rationale, [note1, note2])
L07P = [
 ("P01", "wh_where", 2, "office_facilities", "Where can I find the stapler?", ["In the top drawer.", "Yes, I can.", "At about two o'clock."], [W, W], False,
  "ถาม Where ตอบสถานที่: ในลิ้นชักบนสุด", ["ตอบ Yes ใช้กับคำถาม Yes/No", "ตอบเวลา เหมือนคำถาม When"]),
 ("P02", "wh_when", 2, "travel_hotels", "When does the train to Bangkok leave?", ["At ten fifteen.", "From platform three.", "I'll train the new staff."], [W, R], False,
  "ถาม When ตอบเวลา", ["ตอบสถานที่ เหมือนคำถาม Where", "train ซ้ำแต่เป็นกริยา (ฝึกอบรม)"]),
 ("P03", "wh_who", 3, "hr_recruiting", "Who's interviewing the job applicants today?", ["The HR manager is.", "In conference room B.", "I applied last week."], [W, R], False,
  "ถาม Who ตอบคน", ["ตอบสถานที่", "applied ล่อจาก applicants"]),
 ("P04", "wh_why", 3, "shipping_logistics", "Why was the delivery late?", ["Because of heavy traffic.", "Late in the afternoon.", "To the main office."], [R, W], False,
  "ถาม Why ตอบเหตุผล", ["late ซ้ำแต่ตอบเวลา", "ตอบสถานที่"]),
 ("P05", "wh_how", 4, "technology_it", "How do I connect to the office Wi-Fi?", ["The password is on the board.", "Yes, it's connected.", "Several times a day."], [W, W], True,
  "ถาม How (ทำอย่างไร) ตอบอ้อมว่ารหัสผ่านอยู่บนกระดาน", ["ตอบ Yes และ connected ซ้ำ", "ตอบความถี่ เหมือน How often"]),
 ("P06", "wh_what", 3, "dining_catering", "What time does the cafeteria close?", ["It closes at three.", "Some sandwiches and salads.", "Please close the door."], [A, R], False,
  "What time = กี่โมง ตอบเวลา", ["เรื่องอาหารในโรงอาหาร แต่ไม่ได้ตอบเวลา", "close ซ้ำแต่หมายถึงปิดประตู"]),
 ("P07", "wh_where", 4, "purchasing_orders", "Where should I send the invoice?", ["Directly to accounting.", "Next Monday at the latest.", "It's an invoice for printer paper."], [W, R], False,
  "ถาม Where ตอบสถานที่: ส่งตรงไปฝ่ายบัญชี", ["ตอบเวลา", "invoice ซ้ำแต่ไม่ได้ตอบว่าส่งที่ไหน"]),
 ("P08", "wh_when", 5, "office_meetings", "When will the meeting room be available?", ["It's booked until four.", "Yes, it's very large.", "A meeting with the clients."], [W, R], True,
  "ตอบอ้อม: ห้องถูกจองถึงสี่โมง (แปลว่าว่างหลังสี่โมง)", ["ตอบ Yes ใช้กับคำถาม When ไม่ได้", "meeting ซ้ำแต่ไม่ตอบเวลา"]),
 ("P09", "wh_who", 5, "finance_budget", "Who approved this budget request?", ["It hasn't been approved yet.", "About five thousand dollars.", "A request for new computers."], [W, R], True,
  "ตอบอ้อม: ยังไม่มีใครอนุมัติ", ["ตอบจำนวนเงิน", "request ซ้ำแต่ไม่บอกคน"]),
 ("P10", "wh_why", 5, "marketing_sales", "Why did sales drop last month?", ["We're still looking into that.", "Drop it off at reception.", "Mostly online."], [R, A], True,
  "ตอบอ้อม: ยังตรวจสอบสาเหตุอยู่", ["drop ซ้ำแต่หมายถึงเอาไปวาง", "เรื่องการขายแต่ไม่ใช่เหตุผล"]),
 ("P11", "wh_how", 6, "housing_property", "How long is the lease on the new office?", ["Two years, with an option to renew.", "It's about fifty meters long.", "On the fifth floor."], [R, W], False,
  "How long ถามระยะเวลาสัญญาเช่า ตอบ 2 ปี", ["long ซ้ำแต่หมายถึงความยาว", "ตอบสถานที่"]),
 ("P12", "wh_what", 6, "health_clinic", "What should I bring to my first appointment?", ["Just your ID and insurance card.", "I'll point you to the waiting room.", "At nine thirty on Tuesday."], [S, W], False,
  "ถามว่าต้องนำอะไรไป ตอบสิ่งของ", ["point เสียงคล้าย appointment", "ตอบเวลา"]),
]
L07M = [
 ("M01", "wh_where", 3, "office_meetings", "Where's the training session being held?", ["In the large conference room.", "Every Thursday morning.", "Yes, it was very helpful."], [W, W], False,
  "ถาม Where ตอบสถานที่", ["ตอบเวลา", "ตอบ Yes"]),
 ("M02", "wh_when", 3, "shipping_logistics", "When will my package arrive?", ["By Friday at the latest.", "At the front gate.", "I packed it myself."], [W, R], False,
  "ถาม When ตอบเวลา", ["ตอบสถานที่", "packed ล่อจาก package"]),
 ("M03", "wh_who", 4, "customer_service", "Who should I talk to about a refund?", ["The customer service desk can help you.", "About twenty dollars.", "I'll fund the project."], [W, S], False,
  "ถาม Who ตอบว่าใคร/ฝ่ายไหน", ["ตอบจำนวนเงิน", "fund เสียงคล้าย refund"]),
 ("M04", "wh_why", 4, "office_facilities", "Why is the elevator closed today?", ["It's being repaired.", "Close to the stairs.", "Until tomorrow evening."], [R, W], False,
  "ถาม Why ตอบเหตุผล: กำลังซ่อม", ["close ซ้ำแต่แปลว่าใกล้", "ตอบเวลา"]),
 ("M05", "wh_how", 4, "travel_hotels", "How are you getting to the airport?", ["I'm taking a taxi.", "At six in the morning.", "It's a big airport."], [W, R], False,
  "ถาม How (ไปอย่างไร) ตอบวิธีเดินทาง", ["ตอบเวลา", "airport ซ้ำแต่ไม่ตอบ"]),
 ("M06", "wh_what", 5, "marketing_sales", "What did the clients think of our proposal?", ["They want to discuss the price first.", "I think so, too.", "By express mail."], [R, W], True,
  "ตอบอ้อม: ลูกค้าอยากคุยเรื่องราคาก่อน", ["think ซ้ำแต่เป็นการเห็นด้วย", "ตอบวิธีส่ง"]),
 ("M07", "wh_where", 5, "hr_recruiting", "Where did you put the new employee handbooks?", ["Ms. Lee took them to orientation.", "Put it on my calendar.", "Last Wednesday."], [R, W], True,
  "ตอบอ้อม: คุณลีเอาไปที่งานปฐมนิเทศ", ["put ซ้ำแต่หมายถึงลงปฏิทิน", "ตอบเวลา"]),
 ("M08", "wh_when", 5, "finance_budget", "When is the tax report due?", ["Let me check with the accountant.", "Due to the weather.", "In the finance office."], [R, W], True,
  "ตอบอ้อม: ขอเช็กกับนักบัญชีก่อน", ["due ซ้ำแต่ due to = เนื่องจาก", "ตอบสถานที่"]),
 ("M09", "wh_who", 6, "technology_it", "Who's responsible for updating the website?", ["That's handled by an outside company.", "Yes, it's up to date.", "Every two weeks."], [W, W], True,
  "ตอบอ้อม: บริษัทภายนอกดูแล", ["ตอบ Yes และล่อด้วย up to date", "ตอบความถี่"]),
 ("M10", "wh_how", 6, "manufacturing", "How many units can the new machine produce per hour?", ["About three hundred.", "It's a new production line.", "Yes, it can."], [R, W], False,
  "How many ตอบจำนวน", ["production ล่อจาก produce", "ตอบ Yes"]),
]
L09P = [
 ("P01", "yes_no", 2, "office_facilities", "Is the copier working again?", ["Yes, it was fixed this morning.", "I'll make a copy for you.", "He's walking to the station."], [R, S], False,
  "ตอบ Yes แล้วบอกว่าซ่อมแล้ว", ["copy ล่อจาก copier", "walking เสียงคล้าย working"]),
 ("P02", "wh_where", 3, "dining_catering", "Where did you leave the menu?", ["On the front counter.", "I live near the office.", "The new menu looks great."], [S, R], False,
  "ถาม Where ตอบสถานที่", ["live เสียงคล้าย leave", "menu ซ้ำแต่ไม่ตอบ"]),
 ("P03", "wh_when", 3, "purchasing_orders", "When did you order the supplies?", ["Last Tuesday.", "In alphabetical order.", "It's a surprise."], [R, S], False,
  "ถาม When ตอบเวลา", ["order ซ้ำแต่แปลว่าลำดับ", "surprise เสียงคล้าย supplies"]),
 ("P04", "yes_no", 3, "hr_recruiting", "Did you hire a new assistant?", ["Yes, she starts on Monday.", "It's higher than last year.", "The assistant manager is out."], [S, R], False,
  "ตอบ Yes แล้วบอกวันเริ่มงาน", ["higher เสียงคล้าย hire", "assistant ซ้ำแต่คนละเรื่อง"]),
 ("P05", "wh_who", 4, "shipping_logistics", "Who's checking the shipment?", ["Mr. Diaz from receiving.", "I'll ship it today.", "He's chatting with a client."], [R, S], False,
  "ถาม Who ตอบคน", ["ship ล่อจาก shipment", "chatting เสียงคล้าย checking"]),
 ("P06", "wh_what", 4, "travel_hotels", "What's the fare to the city center?", ["About twelve dollars.", "It's not very far.", "The city is beautiful."], [S, R], False,
  "fare = ค่าโดยสาร ตอบราคา", ["far เสียงคล้าย fare", "city ซ้ำแต่ไม่ตอบ"]),
 ("P07", "statement", 4, "office_meetings", "I can't find my meeting notes.", ["Did you check your bag?", "Nice to meet you.", "I noticed that, too."], [S, S], True,
  "ตอบประโยคบอกเล่าด้วยคำแนะนำ: ลองดูในกระเป๋าหรือยัง", ["meet เสียงคล้าย meeting", "noticed เสียงคล้าย notes"]),
 ("P08", "choice", 5, "marketing_sales", "Should we advertise online or in newspapers?", ["Online would reach more people.", "I read the paper every morning.", "Yes, we should."], [R, W], False,
  "คำถามให้เลือก ตอบเลือกหนึ่งทาง", ["paper ล่อจาก newspapers", "ตอบ Yes กับคำถามให้เลือกไม่ได้"]),
 ("P09", "yes_no", 5, "technology_it", "Have you installed the new printer?", ["The technician is coming at two.", "In stall number three.", "I printed ten copies."], [S, R], True,
  "ตอบอ้อม: ช่างจะมาตอนบ่ายสอง (ยังไม่ได้ติดตั้ง)", ["in stall เสียงคล้าย install", "printed ล่อจาก printer"]),
 ("P10", "wh_why", 5, "finance_budget", "Why was the bill so high?", ["We added a new service.", "Hi, how are you?", "I'll pay the bill."], [S, R], False,
  "ถาม Why ตอบเหตุผล", ["Hi เสียงเหมือน high", "bill ซ้ำแต่ไม่ตอบเหตุผล"]),
 ("P11", "negative_or_tag", 6, "housing_property", "Isn't the rent due on the first of the month?", ["It changed to the fifth this year.", "The tent is in the garage.", "First, sign the lease."], [S, R], True,
  "ตอบอ้อม: เปลี่ยนเป็นวันที่ห้าแล้ว", ["tent เสียงคล้าย rent", "first ซ้ำแต่แปลว่าอันดับแรก"]),
 ("P12", "wh_how", 6, "health_clinic", "How did the patient feel after the treatment?", ["Much better, according to the nurse.", "Please be patient.", "She felt the fabric."], [R, R], False,
  "ตอบอาการ: ดีขึ้นมาก", ["patient ซ้ำแต่แปลว่าอดทน", "felt ซ้ำแต่แปลว่าจับดู"]),
]
L09M = [
 ("M01", "yes_no", 3, "office_meetings", "Are you coming to the staff meeting?", ["Yes, I'll be there.", "The stuff is in the box.", "We're meeting a client."], [S, R], False,
  "ตอบ Yes ว่าจะไป", ["stuff เสียงคล้าย staff", "meeting ซ้ำแต่คนละเรื่อง"]),
 ("M02", "wh_where", 3, "travel_hotels", "Where's the nearest gas station?", ["Two blocks north.", "I guessed the answer.", "The station is crowded."], [S, R], False,
  "ถาม Where ตอบทิศทาง", ["guessed เสียงคล้าย gas", "station ซ้ำแต่ไม่ตอบ"]),
 ("M03", "wh_when", 4, "hr_recruiting", "When does the training start?", ["Right after lunch.", "The train leaves at five.", "It's a start-up company."], [S, R], False,
  "ถาม When ตอบเวลา", ["train ล่อจาก training", "start ซ้ำแต่คนละความหมาย"]),
 ("M04", "yes_no", 4, "purchasing_orders", "Did you sign the purchase order?", ["Not yet, I'm still reviewing it.", "The sign is on the door.", "In alphabetical order."], [R, R], True,
  "ตอบอ้อม: ยัง กำลังตรวจอยู่", ["sign ซ้ำแต่แปลว่าป้าย", "order ซ้ำแต่แปลว่าลำดับ"]),
 ("M05", "wh_who", 4, "customer_service", "Who answered the customer's call?", ["Kevin did.", "I'll answer it later.", "She's very tall."], [R, S], False,
  "ถาม Who ตอบคน", ["answer ซ้ำแต่ไม่ตอบว่าใคร", "tall เสียงคล้าย call"]),
 ("M06", "statement", 5, "office_facilities", "The air conditioner in this room is too cold.", ["I'll ask maintenance to adjust it.", "He has a bad cold.", "There's no air in the tire."], [R, R], True,
  "ตอบประโยคบอกเล่าด้วยการเสนอแก้ปัญหา", ["cold ซ้ำแต่แปลว่าหวัด", "air ซ้ำแต่คนละเรื่อง"]),
 ("M07", "choice", 5, "dining_catering", "Would you like tea or coffee?", ["Whichever is easier.", "The copy is ready.", "Yes, I would."], [S, W], True,
  "ตอบอ้อม: อะไรก็ได้ที่สะดวก", ["copy เสียงคล้าย coffee", "ตอบ Yes กับคำถามให้เลือกไม่ได้"]),
 ("M08", "wh_why", 5, "technology_it", "Why is the website down?", ["The server is being updated.", "Down the hall on the left.", "She's a web designer."], [R, R], False,
  "ถาม Why ตอบเหตุผล", ["down ซ้ำแต่บอกทาง", "web ล่อจาก website"]),
 ("M09", "negative_or_tag", 6, "finance_budget", "You've reviewed the contract, haven't you?", ["I'm halfway through it.", "The contact list is on the server.", "We reviewed the movie."], [S, R], True,
  "ตอบอ้อม: อ่านไปได้ครึ่งหนึ่งแล้ว", ["contact เสียงคล้าย contract", "reviewed ซ้ำแต่คนละเรื่อง"]),
 ("M10", "wh_how", 6, "manufacturing", "How often is the equipment inspected?", ["Every three months.", "The inspector is here.", "It's used quite often."], [R, R], False,
  "How often ตอบความถี่", ["inspector ล่อจาก inspected", "often ซ้ำแต่ไม่ตอบ"]),
]
# Part 5 rows: (id, rule, level, domain, stem, [key, d1, d2, d3], rationale, [note1..3])
L08P = [
 ("P01", "G1", 2, "office_facilities", "The printer on the third floor ______ not working.", ["is", "are", "were", "be"],
  "ประธานคือ printer (เอกพจน์) ส่วน on the third floor แค่ขยาย จึงใช้ is", ["are ใช้กับประธานพหูพจน์", "were เป็นอดีตพหูพจน์", "be ต้องมีกริยาช่วยนำหน้า"]),
 ("P02", "G3", 2, "hr_recruiting", "Ms. Ward will send ______ the interview schedule tomorrow.", ["you", "your", "yours", "yourself"],
  "send + คน + สิ่งของ ตำแหน่งคนเป็นกรรม: you", ["your ต้องมีคำนามตาม", "yours = ของคุณ (ไม่มีคำนามตาม)", "yourself ใช้เมื่อประธานกับกรรมเป็นคนเดียวกัน"]),
 ("P03", "G1", 3, "shipping_logistics", "The boxes in the storage room ______ to be moved before Friday.", ["need", "needs", "needing", "has needed"],
  "ประธานคือ boxes (พหูพจน์) ไม่ใช่ room จึงใช้ need", ["needs ใช้กับเอกพจน์", "needing ขาดกริยาช่วย", "has ใช้กับเอกพจน์"]),
 ("P04", "G3", 3, "marketing_sales", "The company announced ______ new product line at the trade fair.", ["its", "it", "it's", "itself"],
  "หน้าคำนาม (product line) ใช้คำแสดงเจ้าของ: its", ["it เป็นประธาน/กรรม", "it's = it is", "itself ใช้หน้าคำนามไม่ได้"]),
 ("P05", "G2", 3, "travel_hotels", "Each room at the hotel ______ a balcony with a sea view.", ["has", "have", "having", "are having"],
  "Each + คำนามเอกพจน์ ใช้กริยาเอกพจน์: has", ["have ใช้กับพหูพจน์", "ขาดกริยาช่วย", "พหูพจน์และ have ในความหมายมีไม่ใช้รูป ing"]),
 ("P06", "G4", 4, "office_meetings", "Mr. Ross prepared the presentation slides by ______.", ["himself", "he", "him", "his"],
  "by + สรรพนามสะท้อน = ทำเองคนเดียว: by himself", ["he เป็นประธาน", "by him = โดยเขา (คนอื่น) ความหมายไม่ถูก", "his ต้องมีคำนามตาม"]),
 ("P07", "G2", 4, "finance_budget", "One of the accountants ______ on vacation this week.", ["is", "are", "were", "be"],
  "One of + พหูพจน์ ประธานจริงคือ One (เอกพจน์): is", ["are ล่อจาก accountants", "were พหูพจน์และอดีต", "be ต้องมีกริยาช่วย"]),
 ("P08", "G3", 4, "customer_service", "If you have any questions, please contact ______ at extension 230.", ["us", "we", "our", "ours"],
  "หลังกริยา contact เป็นกรรม: us", ["we เป็นประธาน", "our ต้องมีคำนามตาม", "ours = ของเรา"]),
 ("P09", "G1", 5, "manufacturing", "The quality of the new materials ______ much better than before.", ["is", "are", "were", "have been"],
  "ประธานคือ quality (เอกพจน์) ไม่ใช่ materials: is", ["are ล่อจาก materials", "were พหูพจน์", "have ใช้กับพหูพจน์"]),
 ("P10", "G2", 5, "hr_recruiting", "Neither the manager nor her assistants ______ available on Monday.", ["are", "is", "was", "has been"],
  "neither ... nor ให้กริยาตามคำนามที่อยู่ใกล้ที่สุด (assistants พหูพจน์): are", ["is ตาม manager ซึ่งอยู่ไกล", "was เอกพจน์", "has เอกพจน์"]),
 ("P11", "G3", 5, "technology_it", "The engineers tested the software, and ______ found two minor errors.", ["they", "them", "their", "themselves"],
  "ตำแหน่งประธานของประโยคหลัง and: they", ["them เป็นกรรม", "their ต้องมีคำนามตาม", "themselves เป็นประธานไม่ได้"]),
 ("P12", "G5", 6, "purchasing_orders", "Every order over $100 ______ free delivery.", ["receives", "receive", "are receiving", "have received"],
  "Every + เอกพจน์ ใช้กริยาเอกพจน์: receives", ["receive ใช้กับพหูพจน์", "are พหูพจน์", "have พหูพจน์"]),
 ("P13", "G4", 6, "entertainment_community", "The volunteers decorated the hall ______ before the event.", ["themselves", "them", "their", "theirs"],
  "เน้นว่าทำเอง ใช้สรรพนามสะท้อนท้ายประโยค: themselves", ["them = พวกเขา (คนอื่น)", "their ต้องมีคำนามตาม", "theirs = ของพวกเขา"]),
 ("P14", "G5", 6, "health_clinic", "The number of patients visiting the clinic ______ increased this year.", ["has", "have", "are", "were"],
  "The number of ... ประธานคือ number (เอกพจน์): has (ต่างจาก A number of ที่เป็นพหูพจน์)", ["have ล่อจาก patients", "are พหูพจน์และไม่ใช่ present perfect", "were พหูพจน์"]),
]
L08M = [
 ("M01", "G1", 3, "office_meetings", "The meeting room on this floor ______ a large screen.", ["has", "have", "having", "are"],
  "ประธาน room เอกพจน์: has", ["have พหูพจน์", "ขาดกริยาช่วย", "are พหูพจน์และความหมายผิด"]),
 ("M02", "G3", 3, "hr_recruiting", "Please give ______ your completed forms by noon.", ["me", "I", "my", "mine"],
  "give + คน (กรรม): me", ["I เป็นประธาน", "my ต้องมีคำนามตาม", "mine = ของฉัน"]),
 ("M03", "G2", 4, "travel_hotels", "Every guest ______ a free breakfast during the stay.", ["receives", "receive", "are receiving", "have received"],
  "Every + เอกพจน์: receives", ["receive พหูพจน์", "are พหูพจน์", "have พหูพจน์"]),
 ("M04", "G3", 4, "marketing_sales", "The team presented ______ ideas to the director.", ["their", "they", "them", "theirs"],
  "หน้าคำนาม ideas ใช้คำแสดงเจ้าของ: their", ["they ประธาน", "them กรรม", "theirs ไม่มีคำนามตาม"]),
 ("M05", "G4", 4, "technology_it", "Ms. Ito fixed the network problem ______.", ["herself", "she", "her", "hers"],
  "ทำเองท้ายประโยค: herself", ["she ประธาน", "her ไม่สื่อว่าทำเอง และไม่มีคำนามตาม", "hers = ของเธอ"]),
 ("M06", "G2", 5, "finance_budget", "Either the managers or the director ______ going to sign the contract.", ["is", "are", "were", "be"],
  "either ... or ให้กริยาตามคำนามที่ใกล้ที่สุด (director เอกพจน์): is", ["are ตาม managers ซึ่งอยู่ไกล", "were พหูพจน์", "be ต้องมีกริยาช่วย"]),
 ("M07", "G1", 5, "office_facilities", "The results of the annual survey ______ been sent to all departments.", ["have", "has", "is", "was"],
  "ประธาน results พหูพจน์ (ไม่ใช่ survey): have", ["has ล่อจาก survey", "is ใช้กับ been ไม่ได้", "was ใช้กับ been ไม่ได้"]),
 ("M08", "G5", 5, "office_meetings", "Everyone in the office ______ to attend the safety training.", ["needs", "need", "needing", "are needed"],
  "Everyone ถือเป็นเอกพจน์: needs", ["need พหูพจน์", "ขาดกริยาช่วย", "are พหูพจน์"]),
 ("M09", "G3", 6, "customer_service", "Customers ______ orders arrive late will receive a discount coupon.", ["whose", "who", "whom", "which"],
  "ตามด้วยคำนาม (orders) แสดงความเป็นเจ้าของ: whose", ["who ต้องตามด้วยกริยา", "whom เป็นกรรม", "which ใช้กับสิ่งของ"]),
 ("M10", "G4", 6, "housing_property", "The tenants painted the apartment ______ to save money.", ["themselves", "them", "their", "theirs"],
  "ทำเองเพื่อประหยัด: themselves", ["them = คนอื่น", "their ต้องมีคำนามตาม", "theirs ไม่มีคำนามตาม"]),
]

PM2 = "practice: untimed, play up to 3 times, transcript shown after answering"
MM2 = "timed like the real Part 2: each item plays once, 5 s to answer; 10 items; pass 7/10"
PM5 = "practice: untimed, instant feedback, adaptive order (start level 3, +1 after 2 right, -1 after a wrong)"
MM5 = "timed: 10 items, 3 min 30 s total (21 s per item, real Part 5 pace); pass 7/10"
part2("L07", "practice", "FND-L07-P", PM2, L07P, "BACBCABACBCA")
part2("L07", "minitest", "FND-L07-M", MM2, L07M, "CABACBCABA")
part2("L09", "practice", "FND-L09-P", PM2, L09P, "CABACBACBABC")
part2("L09", "minitest", "FND-L09-M", MM2, L09M, "BCABACBCAB")
part5("L08", "practice", "FND-L08-P", PM5, L08P, "BADBCDBCDCABCA", "pronoun_determiner")
part5("L08", "minitest", "FND-L08-M", MM5, L08M, "BDACDABACB", "pronoun_determiner")
print("ok")
