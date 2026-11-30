"""Week-4 lessons: L10 (Part 2 Yes/No, choice, requests, statements), L11 (prepositions/conjunctions), L12 (HR/finance vocab)."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("wk3", Path(__file__).with_name("make_wk3.py"))
src = Path(__file__).with_name("make_wk3.py").read_text(encoding="utf-8")
# reuse only the helpers from make_wk3 (not its data / writes)
helpers = src.split('W = "wrong_q_type"')[0]
ns = {}
exec(helpers, ns)
part2, part5 = ns["part2"], ns["part5"]

W = "wrong_q_type"; R = "repeated_word"; S = "sound_alike"; A = "association"
L10P = [
 ("P01", "yes_no", 2, "office_facilities", "Is the meeting room free now?", ["Yes, you can use it.", "It's free of charge.", "In the meeting room."], [R, R], False,
  "ตอบ Yes แล้วบอกว่าใช้ได้", ["free ซ้ำแต่แปลว่าไม่เสียเงิน", "meeting room ซ้ำแต่ตอบสถานที่"]),
 ("P02", "choice", 2, "dining_catering", "Do you want soup or salad?", ["Salad, please.", "Yes, I do.", "The soap is in the bathroom."], [W, S], False,
  "คำถามให้เลือก ตอบเลือกหนึ่งอย่าง", ["ตอบ Yes กับคำถามให้เลือกไม่ได้", "soap เสียงคล้าย soup"]),
 ("P03", "request_offer_suggestion", 3, "office_meetings", "Could you send me the agenda?", ["Sure, I'll email it now.", "The agent is on the phone.", "At the end of the day."], [S, W], False,
  "คำขอร้อง ตอบรับ: ได้เลย จะอีเมลให้ตอนนี้", ["agent เสียงคล้าย agenda", "ตอบเวลา ไม่ได้ตอบรับหรือปฏิเสธ"]),
 ("P04", "negative_or_tag", 3, "travel_hotels", "Didn't you book a window seat?", ["Yes, I'm in 14A.", "The book is on the shelf.", "Please close the window."], [R, R], False,
  "ตอบ Yes แล้วบอกเลขที่นั่ง", ["book ซ้ำแต่แปลว่าหนังสือ", "window ซ้ำแต่คนละเรื่อง"]),
 ("P05", "request_offer_suggestion", 4, "customer_service", "Would you like me to call a taxi for you?", ["That would be great, thanks.", "I like taxis.", "He called yesterday."], [R, R], False,
  "ข้อเสนอช่วย ตอบรับ: ดีมากเลย ขอบคุณ", ["like ซ้ำแต่ไม่ได้ตอบข้อเสนอ", "called ซ้ำแต่คนละเรื่อง"]),
 ("P06", "statement", 4, "office_facilities", "The printer is out of paper again.", ["I'll get some from the supply room.", "Print five copies, please.", "It's in the newspaper."], [R, S], False,
  "ประโยคบอกเล่าแจ้งปัญหา ตอบเสนอแก้: จะไปหยิบกระดาษให้", ["print ล่อจาก printer", "newspaper ล่อจาก paper"]),
 ("P07", "yes_no", 4, "hr_recruiting", "Has the new manager started yet?", ["She starts next Monday.", "Start the engine, please.", "Yes, he managed it well."], [R, R], True,
  "ตอบอ้อม: เริ่มวันจันทร์หน้า (แปลว่ายังไม่เริ่ม)", ["start ซ้ำแต่คนละเรื่อง", "managed ล่อจาก manager"]),
 ("P08", "choice", 5, "shipping_logistics", "Should we ship it by air or by sea?", ["Which is cheaper?", "Yes, we should.", "The ship is very large."], [W, R], True,
  "ตอบอ้อมด้วยคำถามกลับ: อันไหนถูกกว่า", ["ตอบ Yes กับคำถามให้เลือกไม่ได้", "ship ซ้ำแต่แปลว่าเรือ"]),
 ("P09", "negative_or_tag", 5, "finance_budget", "The budget meeting is on Thursday, isn't it?", ["It was moved to Friday.", "Yes, it's a big budget.", "Thirsty? Here's some water."], [R, S], True,
  "ตอบอ้อม: ถูกเลื่อนไปวันศุกร์แล้ว", ["budget ซ้ำแต่ไม่ตอบวัน", "thirsty เสียงคล้าย Thursday"]),
 ("P10", "request_offer_suggestion", 5, "technology_it", "Can you help me set up the projector?", ["I'm in a meeting until three.", "The project is on schedule.", "Set it on the table."], [S, R], True,
  "ตอบอ้อม: ติดประชุมถึงบ่ายสาม (ยังช่วยตอนนี้ไม่ได้)", ["project เสียงคล้าย projector", "set ซ้ำแต่คนละความหมาย"]),
 ("P11", "yes_no", 6, "marketing_sales", "Did the client sign the contract?", ["They want their lawyer to review it first.", "The sign is outside.", "Yes, it's on the contact list."], [R, S], True,
  "ตอบอ้อม: ลูกค้าขอให้ทนายตรวจก่อน (ยังไม่เซ็น)", ["sign ซ้ำแต่แปลว่าป้าย", "contact เสียงคล้าย contract"]),
 ("P12", "statement", 6, "housing_property", "I think the heating isn't working.", ["I'll call the building manager.", "Yes, I'm working late.", "The meeting is at noon."], [R, S], False,
  "ประโยคบอกเล่าแจ้งปัญหา ตอบเสนอแก้: จะโทรหาผู้จัดการอาคาร", ["working ซ้ำแต่คนละเรื่อง", "meeting เสียงคล้าย heating"]),
]
L10M = [
 ("M01", "yes_no", 3, "travel_hotels", "Is this the train to Chiang Mai?", ["No, that's on platform two.", "I'll train hard.", "The rain stopped."], [R, S], False,
  "ตอบ No แล้วบอกชานชาลาที่ถูก", ["train ซ้ำแต่แปลว่าฝึก", "rain เสียงคล้าย train"]),
 ("M02", "choice", 3, "office_meetings", "Do you prefer a morning or afternoon meeting?", ["Morning works better.", "Yes, I do.", "Good afternoon!"], [W, R], False,
  "คำถามให้เลือก ตอบเลือกช่วงเช้า", ["ตอบ Yes กับคำถามให้เลือกไม่ได้", "afternoon ซ้ำแต่เป็นคำทักทาย"]),
 ("M03", "request_offer_suggestion", 4, "purchasing_orders", "Could you order more envelopes?", ["How many do we need?", "In alphabetical order.", "Yes, the envelope is white."], [R, R], True,
  "ตอบอ้อมด้วยคำถามกลับ: ต้องการกี่ซอง", ["order ซ้ำแต่แปลว่าลำดับ", "envelope ซ้ำแต่คนละเรื่อง"]),
 ("M04", "negative_or_tag", 4, "hr_recruiting", "You've met the new intern, haven't you?", ["Yes, at lunch yesterday.", "The meat was delicious.", "Internet access is free."], [S, S], False,
  "ตอบ Yes แล้วบอกว่าเจอตอนไหน", ["meat เสียงเหมือน met", "internet เสียงคล้าย intern"]),
 ("M05", "statement", 4, "customer_service", "This coat is too small for me.", ["Let me get you a larger size.", "It's a small world.", "We only take cash."], [R, A], False,
  "ประโยคบอกเล่าแจ้งปัญหา ตอบเสนอแก้: จะหาไซซ์ใหญ่ให้", ["small ซ้ำแต่เป็นสำนวน", "เรื่องร้านค้าแต่ไม่แก้ปัญหา"]),
 ("M06", "yes_no", 5, "technology_it", "Did you back up the files?", ["I'm doing it right now.", "Back to the office.", "Please fill out the file."], [R, R], True,
  "ตอบอ้อม: กำลังทำอยู่ตอนนี้", ["back ซ้ำแต่แปลว่ากลับ", "file ซ้ำแต่คนละเรื่อง"]),
 ("M07", "choice", 5, "finance_budget", "Will you pay by card or in cash?", ["Do you accept mobile payments?", "Yes, I will.", "The card was beautiful."], [W, R], True,
  "ตอบอ้อมด้วยคำถามกลับ: รับจ่ายผ่านมือถือไหม", ["ตอบ Yes กับคำถามให้เลือกไม่ได้", "card ซ้ำแต่แปลว่าการ์ดอวยพร"]),
 ("M08", "request_offer_suggestion", 5, "dining_catering", "Why don't we order pizza for lunch?", ["Good idea, I'll call now.", "Because I'm hungry.", "Lunch is at twelve."], [W, R], False,
  "Why don't we = ข้อเสนอ ไม่ได้ถามเหตุผล ตอบรับ: ไอเดียดี", ["ตอบเหตุผล เข้าใจผิดว่าถาม Why", "lunch ซ้ำแต่ตอบเวลา"]),
 ("M09", "negative_or_tag", 6, "shipping_logistics", "Hasn't the shipment arrived yet?", ["It's being held at customs.", "Yes, it's a big ship.", "Arrive early tomorrow."], [R, R], True,
  "ตอบอ้อม: ติดอยู่ที่ศุลกากร", ["ship ล่อจาก shipment", "arrive ซ้ำแต่เป็นคำสั่ง"]),
 ("M10", "statement", 6, "marketing_sales", "Our sales were lower than expected this quarter.", ["The new campaign starts next month, though.", "The quarter is on the table.", "I expected you earlier."], [R, R], False,
  "ตอบประโยคบอกเล่าด้วยข้อมูลที่เกี่ยวข้อง: แคมเปญใหม่เริ่มเดือนหน้า", ["quarter ซ้ำแต่แปลว่าเหรียญ", "expected ซ้ำแต่คนละเรื่อง"]),
]
L11P = [
 ("P01", "C1", 2, "travel_hotels", "______ the heavy rain, the flight left on time.", ["Despite", "Although", "Because", "Unless"],
  "ตามด้วยคำนาม (the heavy rain) และความหมายขัดแย้ง: Despite", ["Although ต้องตามด้วยประโยค", "Because ต้องตามด้วยประโยค และความหมายไม่ขัดแย้ง", "Unless ต้องตามด้วยประโยค"]),
 ("P02", "C2", 2, "office_meetings", "The meeting will start ______ 9 a.m.", ["at", "on", "in", "for"],
  "at + เวลาเป็นโมง", ["on ใช้กับวัน", "in ใช้กับเดือน ปี ช่วงเวลา", "for ใช้กับระยะเวลา"]),
 ("P03", "C1", 3, "office_facilities", "The elevator was closed ______ the repairs.", ["during", "while", "when", "since"],
  "ตามด้วยคำนาม (the repairs) บอกช่วงเวลา: during", ["while ต้องตามด้วยประโยค", "when ต้องตามด้วยประโยค", "since ใช้กับ present perfect"]),
 ("P04", "C2", 3, "purchasing_orders", "Please submit your order ______ Friday at noon.", ["by", "until", "since", "within"],
  "by + เวลา = ไม่เกิน (เส้นตาย) ใช้กับ submit", ["until ใช้กับสิ่งที่ทำต่อเนื่อง", "since ใช้กับ present perfect", "within ใช้กับช่วงเวลา (within two days)"]),
 ("P05", "C5", 3, "dining_catering", "The café is located ______ from the train station.", ["across", "along", "among", "between"],
  "across from = ฝั่งตรงข้าม", ["along = ไปตามแนว", "among = ท่ามกลาง (3 สิ่งขึ้นไป)", "between ใช้กับ and"]),
 ("P06", "C1", 4, "hr_recruiting", "______ she had little experience, Ms. Chen was hired for the position.", ["Although", "Despite", "Because of", "In spite"],
  "ตามด้วยประโยค (she had ...) และความหมายขัดแย้ง: Although", ["Despite ตามด้วยคำนาม", "Because of ตามด้วยคำนาม", "In spite ต้องมี of"]),
 ("P07", "C3", 4, "finance_budget", "The project is over budget; ______, we need to reduce costs.", ["therefore", "however", "although", "despite"],
  "เป็นผลจากประโยคแรก: therefore = ดังนั้น", ["however = อย่างไรก็ตาม (ขัดแย้ง)", "although ใช้หลัง ; ไม่ได้", "despite ตามด้วยคำนาม"]),
 ("P08", "C4", 4, "technology_it", "You cannot access the system ______ you enter the correct password.", ["unless", "if", "because", "so"],
  "unless = ถ้าไม่ (เข้าระบบไม่ได้ถ้าไม่ใส่รหัสที่ถูก)", ["if ทำให้ความหมายกลับกัน", "because ไม่ใช่เงื่อนไข", "so = ดังนั้น"]),
 ("P09", "C1", 5, "shipping_logistics", "The delivery was delayed ______ a problem with the truck.", ["because of", "because", "although", "so that"],
  "ตามด้วยคำนาม (a problem) บอกสาเหตุ: because of", ["because ตามด้วยประโยค", "although ความหมายขัดแย้ง", "so that = เพื่อที่จะ"]),
 ("P10", "C3", 5, "marketing_sales", "Sales increased in March; ______, profits remained low.", ["however", "therefore", "moreover", "otherwise"],
  "ขัดแย้งกัน (ยอดขายเพิ่ม แต่กำไรต่ำ): however", ["therefore = ดังนั้น", "moreover = นอกจากนี้", "otherwise = มิฉะนั้น"]),
 ("P11", "C2", 5, "hr_recruiting", "The office will remain closed ______ further notice.", ["until", "by", "since", "during"],
  "until further notice = จนกว่าจะแจ้งต่อไป (ต่อเนื่อง)", ["by ใช้กับเส้นตาย", "since ใช้กับ present perfect", "during ใช้กับช่วงเวลาที่มีขอบเขต"]),
 ("P12", "C5", 6, "entertainment_community", "The festival will be held at various venues ______ the city.", ["throughout", "between", "among", "across from"],
  "throughout = ทั่วทั้ง", ["between ใช้กับ 2 สิ่ง", "among ใช้กับกลุ่มคนหรือสิ่งของ ไม่ใช้กับเมือง", "across from = ฝั่งตรงข้าม"]),
 ("P13", "C4", 6, "customer_service", "Customers may return items within 30 days ______ they keep the receipt.", ["as long as", "unless", "even though", "in case of"],
  "as long as = ตราบใดที่ (เงื่อนไข)", ["unless ทำให้ความหมายกลับกัน", "even though = แม้ว่า", "in case of ตามด้วยคำนาม"]),
 ("P14", "C1", 6, "manufacturing", "______ the new machines were installed, production has doubled.", ["Since", "During", "Despite", "Due to"],
  "ตามด้วยประโยค + present perfect (has doubled): Since = ตั้งแต่", ["During ตามด้วยคำนาม", "Despite ตามด้วยคำนาม", "Due to ตามด้วยคำนาม"]),
]
L11M = [
 ("M01", "C1", 3, "office_meetings", "______ the meeting, please turn off your phones.", ["During", "While", "When", "Although"],
  "ตามด้วยคำนาม (the meeting): During", ["While ตามด้วยประโยค", "When ตามด้วยประโยค", "Although ตามด้วยประโยค"]),
 ("M02", "C2", 3, "travel_hotels", "The hotel shuttle runs every 30 minutes ______ the morning.", ["in", "at", "on", "by"],
  "in the morning", ["at ใช้กับเวลาเป็นโมง", "on ใช้กับวัน", "by = ไม่เกิน"]),
 ("M03", "C1", 4, "finance_budget", "______ the bad weather, the conference attracted 500 visitors.", ["Despite", "Although", "Because", "Even though"],
  "ตามด้วยคำนาม + ขัดแย้ง: Despite", ["Although ตามด้วยประโยค", "Because ตามด้วยประโยค", "Even though ตามด้วยประโยค"]),
 ("M04", "C3", 4, "hr_recruiting", "Ms. Lee has excellent skills; ______, she speaks three languages.", ["moreover", "however", "therefore", "otherwise"],
  "เพิ่มข้อมูลด้านดี: moreover = นอกจากนี้", ["however = ขัดแย้ง", "therefore = ผล", "otherwise = มิฉะนั้น"]),
 ("M05", "C4", 4, "purchasing_orders", "Please contact us ______ your order does not arrive within a week.", ["if", "unless", "although", "despite"],
  "if = ถ้า (เงื่อนไข)", ["unless + does not ซ้อนปฏิเสธ ความหมายผิด", "although = แม้ว่า", "despite ตามด้วยคำนาม"]),
 ("M06", "C2", 5, "technology_it", "The software update must be completed ______ the end of the day.", ["by", "until", "since", "from"],
  "by = ไม่เกิน (เส้นตาย)", ["until ใช้กับสิ่งที่ทำต่อเนื่อง", "since ใช้กับ present perfect", "from ต้องมี to"]),
 ("M07", "C1", 5, "housing_property", "The building is popular ______ its convenient location.", ["because of", "because", "although", "despite"],
  "ตามด้วยคำนาม บอกเหตุผล: because of", ["because ตามด้วยประโยค", "although ตามด้วยประโยค", "despite ความหมายขัดแย้ง"]),
 ("M08", "C5", 5, "office_facilities", "The supply room is ______ the copy room and the kitchen.", ["between", "among", "across", "through"],
  "between A and B = ระหว่าง", ["among ไม่ใช้กับ and สองสิ่ง", "across ต้องมี from", "through = ผ่าน"]),
 ("M09", "C3", 6, "marketing_sales", "Please confirm your attendance by Friday; ______, your seat may be given to someone else.", ["otherwise", "therefore", "moreover", "however"],
  "otherwise = มิฉะนั้น (ถ้าไม่ยืนยัน จะเสียที่นั่ง)", ["therefore = ดังนั้น", "moreover = นอกจากนี้", "however = อย่างไรก็ตาม"]),
 ("M10", "C4", 6, "health_clinic", "Patients should arrive early ______ they need to fill out forms.", ["in case", "unless", "despite", "so as"],
  "in case = เผื่อว่า", ["unless = ถ้าไม่", "despite ตามด้วยคำนาม", "so as ต้องมี to"]),
]
L12P = [
 ("P01", "V1", 2, "hr_recruiting", "Please ______ for the position by sending your résumé.", ["apply", "ask", "answer", "appear"],
  "apply for a position = สมัครงาน", ["ask for = ขอ", "answer ไม่ใช้กับ for", "appear = ปรากฏ"]),
 ("P02", "V3", 2, "purchasing_orders", "We would like to ______ an order for 50 office chairs.", ["place", "take", "keep", "find"],
  "place an order = สั่งซื้อ", ["take an order = รับออเดอร์ (ฝั่งผู้ขาย)", "keep = เก็บ", "find = หา"]),
 ("P03", "V2", 3, "finance_budget", "The company's annual ______ increased by 8 percent.", ["revenue", "review", "revenge", "reveal"],
  "revenue = รายได้", ["review = การทบทวน", "revenge = การแก้แค้น", "reveal เป็นกริยา"]),
 ("P04", "V4", 3, "hr_recruiting", "All new ______ must attend a two-day training session.", ["employees", "employers", "employment", "employs"],
  "employees = พนักงาน (คนที่ต้องเข้าอบรม)", ["employers = นายจ้าง", "employment = การจ้างงาน", "employs เป็นกริยา"]),
 ("P05", "V3", 3, "purchasing_orders", "The supplier offered us a 10 percent ______ for bulk orders.", ["discount", "discover", "display", "distance"],
  "discount = ส่วนลด", ["discover = ค้นพบ", "display = การจัดแสดง", "distance = ระยะทาง"]),
 ("P06", "V2", 4, "finance_budget", "Travel ______ will be reimbursed within two weeks.", ["expenses", "expanses", "experts", "extensions"],
  "travel expenses = ค่าเดินทาง", ["expanses = พื้นที่กว้างใหญ่", "experts = ผู้เชี่ยวชาญ", "extensions = ส่วนต่อขยาย"]),
 ("P07", "V1", 4, "hr_recruiting", "Ms. Patel was ______ to regional manager last month.", ["promoted", "produced", "protected", "provided"],
  "be promoted to = ได้เลื่อนตำแหน่งเป็น", ["produced = ผลิต", "protected = ปกป้อง", "provided = จัดหาให้"]),
 ("P08", "V5", 4, "office_meetings", "Our team worked late to ______ the project deadline.", ["meet", "join", "visit", "fill"],
  "meet a deadline = ทำทันกำหนด", ["join = เข้าร่วม", "visit = เยี่ยม", "fill = เติม"]),
 ("P09", "V3", 5, "purchasing_orders", "Please review the ______ and pay the amount due by the 15th.", ["invoice", "invention", "invitation", "inventory"],
  "invoice = ใบแจ้งหนี้ (pay the amount due)", ["invention = สิ่งประดิษฐ์", "invitation = คำเชิญ", "inventory = สินค้าคงคลัง"]),
 ("P10", "V4", 5, "hr_recruiting", "Each ______ will be contacted by email after the interview.", ["applicant", "application", "applying", "applied"],
  "applicant = ผู้สมัคร (คน ถูกติดต่อ)", ["application = ใบสมัคร", "applying เป็น V-ing", "applied เป็นกริยาช่อง 2/3"]),
 ("P11", "V2", 5, "finance_budget", "The board approved the ______ for next year's marketing activities.", ["budget", "badge", "bridge", "budge"],
  "budget = งบประมาณ", ["badge = ป้ายชื่อ", "bridge = สะพาน", "budge = ขยับ"]),
 ("P12", "V5", 6, "hr_recruiting", "Employees who wish to take leave must ______ a request two weeks in advance.", ["submit", "admit", "commit", "permit"],
  "submit a request = ยื่นคำขอ", ["admit = ยอมรับ", "commit = กระทำ/ผูกมัด", "permit = อนุญาต"]),
 ("P13", "V3", 6, "shipping_logistics", "We keep a large ______ of spare parts in the warehouse.", ["inventory", "invention", "investment", "invitation"],
  "inventory = สินค้าคงคลัง", ["invention = สิ่งประดิษฐ์", "investment = การลงทุน", "invitation = คำเชิญ"]),
 ("P14", "V2", 6, "finance_budget", "The company will ______ the cost of your training course.", ["cover", "recover", "discover", "uncover"],
  "cover the cost = ออกค่าใช้จ่ายให้", ["recover = ฟื้นตัว/ได้คืน", "discover = ค้นพบ", "uncover = เปิดเผย"]),
]
L12M = [
 ("M01", "V1", 3, "hr_recruiting", "The company plans to ______ ten new sales staff this year.", ["hire", "higher", "hide", "hike"],
  "hire = จ้าง", ["higher = สูงกว่า", "hide = ซ่อน", "hike = เดินป่า/ขึ้นราคา"]),
 ("M02", "V2", 3, "finance_budget", "Employees receive their ______ on the last day of each month.", ["salary", "celery", "salad", "sale"],
  "salary = เงินเดือน", ["celery = ผักขึ้นฉ่าย", "salad = สลัด", "sale = การขาย"]),
 ("M03", "V4", 4, "purchasing_orders", "The ______ will deliver the new desks on Monday.", ["supplier", "supply", "supplied", "supplying"],
  "supplier = ผู้จัดส่งสินค้า (คนที่ทำหน้าที่ส่ง)", ["supply = สินค้า/การจัดหา", "supplied เป็นกริยา", "supplying เป็น V-ing"]),
 ("M04", "V5", 4, "hr_recruiting", "Applicants must ______ an application form online.", ["complete", "compete", "compare", "compose"],
  "complete a form = กรอกแบบฟอร์มให้ครบ", ["compete = แข่งขัน", "compare = เปรียบเทียบ", "compose = แต่ง"]),
 ("M05", "V2", 4, "office_facilities", "The ______ of renovating the new office was much higher than expected.", ["cost", "coast", "cast", "custom"],
  "cost = ค่าใช้จ่าย", ["coast = ชายฝั่ง", "cast = นักแสดง", "custom = ธรรมเนียม"]),
 ("M06", "V1", 5, "hr_recruiting", "Mr. Kim will ______ from the company after 30 years of service.", ["retire", "retain", "retail", "return"],
  "retire = เกษียณ", ["retain = รักษาไว้", "retail = ขายปลีก", "return ไม่ใช้กับ after 30 years of service"]),
 ("M07", "V3", 5, "shipping_logistics", "Orders over $200 qualify for free ______.", ["shipping", "shopping", "sharing", "shaping"],
  "free shipping = ส่งฟรี", ["shopping = การช้อปปิ้ง", "sharing = การแบ่งปัน", "shaping = การขึ้นรูป"]),
 ("M08", "V4", 5, "finance_budget", "The finance department is responsible for ______ all payments.", ["processing", "process", "processed", "procession"],
  "หลัง for ใช้ V-ing: processing payments = ดำเนินการจ่ายเงิน", ["process เป็นกริยาช่อง 1/คำนาม", "processed เป็น V2/V3", "procession = ขบวนแห่"]),
 ("M09", "V2", 6, "marketing_sales", "The company had to ______ its spending due to falling sales.", ["reduce", "reproduce", "refuse", "reuse"],
  "reduce spending = ลดค่าใช้จ่าย", ["reproduce = ผลิตซ้ำ", "refuse = ปฏิเสธ", "reuse = ใช้ซ้ำ"]),
 ("M10", "V5", 6, "purchasing_orders", "Please ______ your purchase order number in all correspondence.", ["include", "conclude", "exclude", "intrude"],
  "include = ใส่ไว้ด้วย", ["conclude = สรุป", "exclude = ไม่รวม", "intrude = บุกรุก"]),
]

PM2 = "practice: untimed, play up to 3 times, transcript shown after answering"
MM2 = "timed like the real Part 2: each item plays once, 5 s to answer; 10 items; pass 7/10"
PM5 = "practice: untimed, instant feedback, adaptive order (start level 3, +1 after 2 right, -1 after a wrong)"
MM5 = "timed: 10 items, 3 min 30 s total (21 s per item, real Part 5 pace); pass 7/10"
part2("L10", "practice", "FND-L10-P", PM2, L10P, "BACCABACBACB")
part2("L10", "minitest", "FND-L10-M", MM2, L10M, "ACBABCACBA")
part5("L11", "practice", "FND-L11-P", PM5, L11P, "ABCDCABDACBDCA", "conjunction_connector")
part5("L11", "minitest", "FND-L11-M", MM5, L11M, "BADCABDCBA", "conjunction_connector")
part5("L12", "practice", "FND-L12-P", PM5, L12P, "CADBACBDCABDBA", "vocabulary_collocation")
part5("L12", "minitest", "FND-L12-M", MM5, L12M, "DBACBDACAB", "vocabulary_collocation")
print("ok")
