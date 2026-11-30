"""Week-5 lessons: L13 (Part 3 gist), L14 (relative clause, V-ing / to V, Part 5), L15 (Part 3 details, 3 speakers, graphics)."""
import json
from pathlib import Path

BASE = Path(r"D:\ClaudeCode\ezpz-english\course\toeic-foundation\lessons")
src = Path(__file__).with_name("make_wk3.py").read_text(encoding="utf-8")
ns = {}
exec(src.split('W = "wrong_q_type"')[0], ns)
place, part5 = ns["place"], ns["part5"]
CEFR = lambda l: "A2" if l <= 3 else "B1" if l <= 5 else "B2"
MN = "mentioned_not_answer"; AS = "association"; NI = "not_in_stimulus"; CO = "contradiction"; WS = "wrong_speaker"; WT = "wrong_time"; RW = "repeated_word"


def spk(*xs):
    return [{"label": l, "gender": g, "accent": a} for l, g, a in xs]


def part3(lesson, name, set_id, mode, convs, keys):
    out, k = [], 0
    for ci, c in enumerate(convs):
        items = []
        for qi, (qt, lvl, question, opts, dts, why, notes, fixed) in enumerate(c["qs"]):
            iid = f"{set_id}{ci * 3 + qi + 1:02d}"
            if fixed:  # graphic item: options keep the graphic's order, key given
                o = dict(zip("ABCD", opts)); key = fixed
                nt = {l: n for l, n in zip([x for x in "ABCD" if x != key], notes)}
                dt = {l: d for l, d in zip([x for x in "ABCD" if x != key], dts)}
            else:
                o, nt, dt = place(opts, [None] + notes, [None] + dts, keys[k], "ABCD"); key = keys[k]
            k += 1
            items.append({"item_id": iid, "part": 3, "skill": "listening", "question_type": qt, "difficulty_level": lvl,
                          "cefr": CEFR(lvl), "domain": c["domain"], "question": question, "options": o, "key": key,
                          "distractor_types": dt, "rationale_th": why, "distractor_notes_th": nt, "status": "draft", "pool": "course"})
        out.append({"conv_id": f"{set_id}C{ci + 1:02d}", "domain": c["domain"], "speakers": c["speakers"],
                    "script": [{"speaker": s, "text": t} for s, t in c["script"]], "graphic": c.get("graphic"), "items": items})
    (BASE / lesson).mkdir(exist_ok=True)
    (BASE / lesson / f"{name}.json").write_text(json.dumps(
        {"set_id": set_id, "lesson": lesson, "part": 3, "version": 1, "created": "2026-11-26", "mode": mode,
         "audio": {"start_number": 1, "gap_after_question_sec": 8, "gap_after_graphic_question_sec": 12}, "conversations": out},
        ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def Q(qt, lvl, q, opts, dts, why, notes, fixed=None):
    return (qt, lvl, q, opts, dts, why, notes, fixed)


L13P = [
 {"domain": "travel_hotels", "speakers": spk(("W", "F", "US"), ("M", "M", "UK")), "script": [
  ("W", "Good evening. I have a reservation under the name Diaz. I'm here for the sales conference."),
  ("M", "Welcome, Ms. Diaz. Yes, I see your booking for three nights. Your room is on the eighth floor, and breakfast is served in the lobby cafe from six thirty."),
  ("W", "Great. Is there somewhere I can print a few documents before tomorrow's session?"),
  ("M", "Of course. Our business center is next to the elevators, and it's open all night. I'll write the access code on your key card envelope.")],
  "qs": [
   Q("gist", 3, "Where most likely are the speakers?", ["At a hotel front desk", "At a conference hall", "In a cafe", "At a print shop"], [MN, MN, AS],
     "มีการเช็กอินห้องพัก (reservation, three nights, your room) จึงอยู่ที่เคาน์เตอร์โรงแรม", ["งานสัมมนาถูกพูดถึง แต่ยังไม่ได้ไป", "คาเฟ่เป็นที่เสิร์ฟอาหารเช้า ไม่ใช่ที่คุยกัน", "พูดถึงการพิมพ์เอกสาร แต่ไม่ใช่ร้านพิมพ์"]),
   Q("detail", 3, "Why is the woman visiting the city?", ["To attend a conference", "To open a new office", "To interview for a job", "To visit a client"], [NI, NI, AS],
     "ผู้หญิงบอกว่ามาร่วม sales conference (attend a conference)", ["ไม่มีการพูดถึง", "ไม่มีการพูดถึง", "เกี่ยวกับงานขายแต่ไม่ได้พูดถึงลูกค้า"]),
   Q("next_action", 4, "What will the man give the woman?", ["An access code", "A breakfast voucher", "A conference schedule", "A printed document"], [AS, AS, RW],
     "ผู้ชายจะเขียนรหัสเข้าห้องธุรกิจให้ (write the access code)", ["พูดถึงอาหารเช้าแต่ไม่มีคูปอง", "ไม่มีการให้ตารางงาน", "print ซ้ำ แต่ผู้หญิงเป็นคนจะพิมพ์เอง"])]},
 {"domain": "office_meetings", "speakers": spk(("M", "M", "AU"), ("W", "F", "CA")), "script": [
  ("M", "Hi Grace, the projector in Conference Room B still isn't working, so I don't think we can hold the marketing review there this afternoon."),
  ("W", "That's a problem. The new campaign designs need to be shown on a big screen."),
  ("M", "Room D has a new screen, but it's booked until three. Should we push the review back an hour?"),
  ("W", "Let's do that. I'll send everyone an updated invitation now.")],
  "qs": [
   Q("gist", 3, "What are the speakers mainly discussing?", ["Changing a meeting arrangement", "Buying a new projector", "Designing a campaign", "Booking a business trip"], [AS, MN, NI],
     "ทั้งบทคุยเรื่องเปลี่ยนห้องและเวลาประชุม", ["โปรเจกเตอร์เสีย แต่ไม่ได้คุยเรื่องซื้อ", "แคมเปญถูกพูดถึงแต่ไม่ใช่เรื่องหลัก", "ไม่มีการพูดถึง"]),
   Q("reason_problem", 4, "What problem does the man mention?", ["A device is not working", "A room is too small", "Some designs are late", "A colleague is absent"], [NI, NI, NI],
     "โปรเจกเตอร์เสีย (projector = device)", ["ไม่มีการพูดถึง", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"]),
   Q("next_action", 4, "What will the woman do next?", ["Send a revised invitation", "Repair the projector", "Call the design team", "Book a room for tomorrow"], [AS, NI, WT],
     "ผู้หญิงจะส่งคำเชิญที่อัปเดตแล้ว (updated = revised)", ["เป็นเรื่องในบทสนทนาแต่ไม่มีใครจะซ่อม", "ไม่มีการพูดถึง", "เลื่อนแค่ชั่วโมงเดียว ไม่ใช่พรุ่งนี้"])]},
 {"domain": "dining_catering", "speakers": spk(("W", "F", "UK"), ("M", "M", "US")), "script": [
  ("W", "Hello, this is Laura from Pine Street Bakery. I'm calling about the lunch order for your company's training day on Friday."),
  ("M", "Yes, thanks for calling. We ordered sandwiches for forty people, right?"),
  ("W", "That's right. But our supplier just told us they're out of whole-wheat bread this week. Would white or multigrain be OK instead?"),
  ("M", "Multigrain is fine. And could you add a few vegetarian options? A couple of new staff members don't eat meat.")],
  "qs": [
   Q("gist", 4, "Where does the woman work?", ["At a bakery", "At a training center", "At a supermarket", "At a farm"], [MN, AS, AS],
     "ผู้หญิงแนะนำตัวว่ามาจาก Pine Street Bakery", ["งานอบรมเป็นของบริษัทผู้ชาย", "เกี่ยวกับอาหารแต่ไม่ได้พูดถึง", "เกี่ยวกับวัตถุดิบแต่ไม่ได้พูดถึง"]),
   Q("reason_problem", 4, "What is the problem?", ["An ingredient is unavailable", "An order was canceled", "A delivery truck broke down", "The price has increased"], [NI, NI, NI],
     "ขนมปังโฮลวีตหมด (out of whole-wheat bread = an ingredient is unavailable)", ["ไม่มีการยกเลิก", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"]),
   Q("suggestion_request", 5, "What does the man request?", ["Additional menu choices", "A discount", "An earlier delivery", "Whole-wheat bread"], [NI, NI, CO],
     "ขอเพิ่มเมนูมังสวิรัติ (add vegetarian options = additional menu choices)", ["ไม่มีการพูดถึง", "ไม่มีการพูดถึง", "ขนมปังโฮลวีตหมดแล้ว"])]},
 {"domain": "technology_it", "speakers": spk(("M", "M", "CA"), ("W", "F", "AU")), "script": [
  ("M", "Hi, I'm having trouble logging into the new expense system. It keeps saying my password has expired."),
  ("W", "That happens to everyone the first time. The system requires a new password every ninety days. Did you get an email from IT last week?"),
  ("M", "I might have deleted it by mistake. I get so many messages."),
  ("W", "No problem. I'll reset it from here. You'll receive a temporary password by text message in a minute.")],
  "qs": [
   Q("gist", 5, "Who most likely is the woman?", ["An IT support worker", "An accountant", "A sales manager", "A new employee"], [AS, NI, NI],
     "ผู้หญิงรีเซ็ตรหัสผ่านให้ได้ จึงน่าจะเป็นฝ่ายไอที", ["ระบบเป็นเรื่องค่าใช้จ่าย แต่เธอไม่ได้ทำบัญชี", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"]),
   Q("detail", 5, "According to the woman, how often must passwords be changed?", ["Every three months", "Every week", "Once a year", "Every month"], [NI, NI, NI],
     "every ninety days = ทุก 3 เดือน", ["ไม่ใช่", "ไม่ใช่", "ไม่ใช่"]),
   Q("detail", 5, "How will the man receive a temporary password?", ["By text message", "By email", "By phone call", "In person"], [MN, NI, NI],
     "ผู้หญิงบอกว่าจะส่งรหัสชั่วคราวทาง text message", ["อีเมลคือที่ IT ส่งมาก่อนหน้า", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"])]},
]
L13M = [
 {"domain": "shipping_logistics", "speakers": spk(("W", "F", "US"), ("M", "M", "AU")), "script": [
  ("W", "Hi, I'm calling about an order I placed online last Tuesday. The tracking page still says it's processing, and I need the printer ink by Thursday."),
  ("M", "Let me check. I see. One of the items in your order is on back order, so the whole package is being held."),
  ("W", "Can you send the ink separately? The other items aren't urgent."),
  ("M", "Certainly. I'll split the order and ship the ink by express today at no extra charge.")],
  "qs": [
   Q("gist", 4, "Why is the woman calling?", ["To ask about a delayed order", "To cancel an order", "To complain about damaged goods", "To change a delivery address"], [CO, NI, NI],
     "โทรถามเรื่องคำสั่งซื้อที่ยังไม่ได้ส่ง", ["เธอไม่ได้ยกเลิก", "ไม่มีการพูดถึงของเสียหาย", "ไม่มีการพูดถึง"]),
   Q("reason_problem", 5, "Why has the package been held?", ["One item is not in stock", "The address was incorrect", "Payment was not received", "The ink was discontinued"], [NI, NI, AS],
     "มีสินค้าชิ้นหนึ่งค้างส่ง (on back order = ยังไม่มีของ)", ["ไม่มีการพูดถึง", "ไม่มีการพูดถึง", "หมึกพูดถึงแต่ไม่ได้เลิกผลิต"]),
   Q("next_action", 5, "What does the man offer to do?", ["Ship part of the order quickly", "Give a refund", "Cancel the back-ordered item", "Call the woman on Thursday"], [NI, AS, RW],
     "แยกส่งหมึกแบบด่วนวันนี้ (split the order, ship by express)", ["ไม่มีการพูดถึง", "เกี่ยวข้องแต่ไม่ได้เสนอ", "Thursday ซ้ำ แต่เป็นวันที่เธอต้องใช้หมึก"])]},
 {"domain": "hr_recruiting", "speakers": spk(("M", "M", "UK"), ("W", "F", "CA")), "script": [
  ("M", "Ms. Kwan, thanks for coming in. I've looked over your resume, and your experience managing online stores is impressive."),
  ("W", "Thank you. I really enjoyed building the online shop at my last company. We doubled our sales in two years."),
  ("M", "That's exactly what we need. Our stores are doing well, but our website hasn't been updated in a long time. When could you start if we offered you the position?"),
  ("W", "I'd need to give my current employer a month's notice, so early next month.")],
  "qs": [
   Q("gist", 4, "What is the purpose of the conversation?", ["A job interview", "A sales presentation", "A store opening", "A performance review"], [AS, AS, AS],
     "คุยเรื่องเรซูเม่และวันเริ่มงาน จึงเป็นการสัมภาษณ์งาน", ["พูดถึงยอดขายแต่ไม่ใช่การนำเสนอ", "พูดถึงร้านแต่ไม่มีการเปิดร้าน", "ประเมินผลงานใช้กับพนักงานปัจจุบัน"]),
   Q("detail", 5, "What does the man say about his company's website?", ["It is out of date", "It sells more than the stores", "It was built last year", "It is too expensive"], [CO, NI, NI],
     "hasn't been updated in a long time = ล้าสมัย", ["กลับกัน: ร้านขายดี", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"]),
   Q("reason_problem", 6, "Why can't the woman start immediately?", ["She must inform her current employer first", "She is moving to a new city", "She is finishing a degree", "She needs more training"], [NI, NI, NI],
     "ต้องแจ้งลาออกล่วงหน้าหนึ่งเดือน (give notice)", ["ไม่มีการพูดถึง", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"])]},
 {"domain": "entertainment_community", "speakers": spk(("W", "F", "AU"), ("M", "M", "US")), "script": [
  ("W", "Excuse me, are there still tickets available for tonight's concert in the park?"),
  ("M", "The concert is actually free, but because of the rain forecast, it's been moved indoors to the community center on Elm Street."),
  ("W", "Oh, I didn't know. Is there parking at the community center?"),
  ("M", "There's a small lot, but it fills up quickly. Most people take the number twelve bus, which stops right in front.")],
  "qs": [
   Q("gist", 5, "What is the conversation mainly about?", ["Changes to an event", "Buying concert tickets", "A new bus route", "Joining a community center"], [MN, AS, AS],
     "คอนเสิร์ตถูกย้ายสถานที่ (changes to an event)", ["ผู้หญิงถามเรื่องตั๋ว แต่คอนเสิร์ตฟรี", "รถเมล์พูดถึงตอนท้ายเท่านั้น", "ไม่มีการสมัครสมาชิก"]),
   Q("reason_problem", 5, "Why was the concert moved?", ["Bad weather is expected", "Not enough tickets were sold", "The park is under repair", "The performers requested it"], [AS, NI, NI],
     "rain forecast = คาดว่าฝนจะตก", ["คอนเสิร์ตฟรีไม่มีขายตั๋ว", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"]),
   Q("suggestion_request", 6, "What does the man suggest?", ["Taking public transportation", "Arriving early to find parking", "Buying tickets online", "Bringing an umbrella"], [AS, AS, AS],
     "บอกว่าคนส่วนใหญ่นั่งรถเมล์สาย 12 ซึ่งจอดหน้างาน (แนะนำทางอ้อม)", ["ที่จอดรถเต็มเร็ว เขาไม่ได้แนะนำให้มาเร็ว", "คอนเสิร์ตฟรี", "เกี่ยวกับฝนแต่ไม่ได้พูดถึง"])]},
]
L15P = [
 {"domain": "purchasing_orders", "speakers": spk(("W", "F", "CA"), ("M", "M", "US")), "script": [
  ("W", "Hi Ben. I'm placing our monthly order for office supplies. Do we need more printer paper?"),
  ("M", "Yes, we're almost out. Last month we ordered ten boxes, but let's get fifteen this time. The training department is printing a lot of handouts."),
  ("W", "OK. The supplier is offering free delivery on orders over two hundred dollars, so I'll add some toner cartridges to reach that amount."),
  ("M", "Good idea. Please have it delivered by Wednesday, though. The training starts on Thursday.")],
  "qs": [
   Q("detail", 4, "How many boxes of paper will the woman order?", ["Fifteen", "Ten", "Two hundred", "Twelve"], [MN, MN, NI],
     "let's get fifteen this time", ["สิบกล่องคือเดือนที่แล้ว", "สองร้อยคือยอดเงินขั้นต่ำส่งฟรี", "ไม่มีการพูดถึง"]),
   Q("reason_problem", 5, "Why will the woman add toner cartridges?", ["To qualify for free delivery", "Because they are on sale", "Because the printer is new", "To prepare for the training"], [NI, NI, AS],
     "เพิ่มของให้ถึง 200 ดอลลาร์เพื่อได้ส่งฟรี", ["ไม่มีการพูดถึง", "ไม่มีการพูดถึง", "อบรมใช้กระดาษ ไม่ใช่เหตุผลเรื่องหมึก"]),
   Q("detail", 5, "When does the training begin?", ["On Thursday", "On Wednesday", "Next month", "On Monday"], [MN, NI, NI],
     "The training starts on Thursday", ["วันพุธคือวันส่งของ", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"])]},
 {"domain": "manufacturing", "speakers": spk(("M1", "M", "UK"), ("W", "F", "US"), ("M2", "M", "AU")), "script": [
  ("M1", "Before we finish, let's talk about the new packaging machine. Sophie, how's the installation going?"),
  ("W", "It's on schedule. The technicians will finish on Friday, and we can start testing on Monday."),
  ("M2", "Will our staff need training to operate it?"),
  ("W", "Yes. The manufacturer is sending a trainer next week. Daniel, could you choose four people from your shift to attend?"),
  ("M2", "Sure. I'll send you their names by tomorrow.")],
  "qs": [
   Q("gist", 4, "What are the speakers mainly discussing?", ["A new machine", "A product design", "A factory tour", "A hiring plan"], [NI, NI, AS],
     "คุยเรื่องติดตั้งและอบรมเครื่องบรรจุภัณฑ์ใหม่", ["ไม่มีการพูดถึง", "ไม่มีการพูดถึง", "เลือกพนักงานไปอบรม ไม่ใช่จ้างใหม่"]),
   Q("detail", 5, "When will testing start?", ["On Monday", "On Friday", "Next month", "Tomorrow"], [MN, NI, MN],
     "we can start testing on Monday", ["วันศุกร์คือวันติดตั้งเสร็จ", "ไม่มีการพูดถึง", "พรุ่งนี้คือวันส่งรายชื่อ"]),
   Q("next_action", 5, "What does Daniel agree to do?", ["Select some employees for training", "Contact the manufacturer", "Install the machine", "Lead a training session"], [AS, WS, WS],
     "Daniel (M2) จะเลือกคน 4 คนและส่งชื่อ", ["ผู้ผลิตเป็นคนส่งเทรนเนอร์มาเอง", "ช่างเป็นคนติดตั้ง", "เทรนเนอร์จากผู้ผลิตเป็นคนสอน"])]},
 {"domain": "travel_hotels", "speakers": spk(("W", "F", "UK"), ("M", "M", "CA")),
  "graphic": {"type": "schedule", "title": "Riverside Ferry: Departures to Green Island", "columns": ["Ferry", "Departs"],
              "rows": [["Ferry A", "8:30 A.M."], ["Ferry B", "10:00 A.M."], ["Ferry C", "11:30 A.M."], ["Ferry D", "1:00 P.M."]]},
  "script": [
  ("W", "Hi, we're a group of twelve from Bright Path Travel. We'd like to take a ferry to Green Island this morning."),
  ("M", "Sure. Unfortunately, the ten o'clock ferry is fully booked, but there's plenty of space on the next one."),
  ("W", "That works. Our tour guide on the island isn't meeting us until noon anyway."),
  ("M", "Great. Tickets are fifteen dollars each, but groups of ten or more get a twenty percent discount.")],
  "qs": [
   Q("graphic", 6, "Look at the graphic. Which ferry will the group most likely take?", ["Ferry A", "Ferry B", "Ferry C", "Ferry D"], [AS, MN, AS],
     "เรือ 10 โมงเต็ม จึงไปลำถัดไป ดูตารางคือ 11:30 = Ferry C", ["ออกเช้าเกินและไม่ได้พูดถึง", "ลำ 10 โมงเต็มแล้ว", "ไม่ใช่ลำถัดไป"], fixed="C"),
   Q("detail", 5, "When will the group meet their tour guide?", ["At noon", "At ten o'clock", "At eight thirty", "At one o'clock"], [MN, AS, AS],
     "isn't meeting us until noon", ["10 โมงคือเรือที่เต็ม", "เวลาในตาราง ไม่ใช่เวลานัด", "เวลาในตาราง ไม่ใช่เวลานัด"]),
   Q("detail", 6, "What does the man say about the tickets?", ["Groups receive a discount", "They are sold out", "They must be bought online", "Prices increased this year"], [CO, NI, NI],
     "กลุ่ม 10 คนขึ้นไปลด 20%", ["มีที่ว่างในลำถัดไป", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"])]},
 {"domain": "finance_budget", "speakers": spk(("M", "M", "US"), ("W", "F", "AU")), "script": [
  ("M", "Rachel, I've just reviewed the quarterly report. Our travel costs were thirty percent higher than planned."),
  ("W", "I noticed that too. Most of it came from last-minute flights for the client visits in March."),
  ("M", "We need to book trips earlier. Could you remind the team that flights should be booked at least three weeks in advance?"),
  ("W", "I'll put it in Monday's team email. I'll also ask the travel agency whether they offer a corporate rate.")],
  "qs": [
   Q("reason_problem", 5, "What problem does the man mention?", ["Spending was higher than expected", "A client visit was canceled", "A report was submitted late", "A flight was delayed"], [AS, RW, AS],
     "ค่าเดินทางสูงกว่าแผน 30%", ["ลูกค้าพูดถึงแต่ไม่ได้ยกเลิก", "report ซ้ำแต่ไม่ได้ส่งช้า", "พูดถึงเที่ยวบินแต่ไม่ได้ล่าช้า"]),
   Q("detail", 6, "According to the woman, what caused the problem?", ["Flights booked at the last minute", "Higher hotel prices", "A new travel agency", "Longer business trips"], [NI, AS, NI],
     "last-minute flights", ["ไม่มีการพูดถึง", "agency พูดถึงตอนท้าย แต่ไม่ใช่สาเหตุ", "ไม่มีการพูดถึง"]),
   Q("next_action", 6, "What will the woman ask the travel agency about?", ["A special business price", "Earlier flight times", "Changing a booking", "A refund"], [AS, NI, NI],
     "corporate rate = ราคาพิเศษสำหรับบริษัท", ["เกี่ยวกับเที่ยวบินแต่ไม่ได้ถาม", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"])]},
]
L15M = [
 {"domain": "office_facilities", "speakers": spk(("M", "M", "AU"), ("W", "F", "US")),
  "graphic": {"type": "table", "title": "Westgate Tower: Floor Directory", "columns": ["Floor", "Company"],
              "rows": [["Floor 2", "Nova Design"], ["Floor 3", "Orbit Legal"], ["Floor 4", "Summit Accounting"], ["Floor 5", "Bluewave Media"]]},
  "script": [
  ("M", "Hi, I'm here for a two o'clock meeting with Ms. Rivera at Summit Accounting. I was told her office is on the fourth floor."),
  ("W", "Actually, Summit Accounting moved last week. They switched floors with the design company, so they're now where Nova Design used to be."),
  ("M", "I see. And the directory hasn't been updated yet?"),
  ("W", "Not yet. The new signs arrive on Monday. You can take the elevator on your left.")],
  "qs": [
   Q("graphic", 6, "Look at the graphic. Which floor will the man go to?", ["Floor 2", "Floor 3", "Floor 4", "Floor 5"], [AS, MN, AS],
     "Summit สลับชั้นกับบริษัทดีไซน์ ไปอยู่ที่เดิมของ Nova Design ดูตารางคือชั้น 2", ["Orbit Legal ไม่เกี่ยว", "ชั้น 4 คือที่เดิมก่อนย้าย", "Bluewave Media ไม่เกี่ยว"], fixed="A"),
   Q("reason_problem", 5, "Why is the directory incorrect?", ["New signs have not arrived yet", "A company has closed", "The elevator was repaired", "The building was renamed"], [NI, AS, NI],
     "ป้ายใหม่จะมาวันจันทร์", ["ไม่มีบริษัทปิด", "ลิฟต์พูดถึงแต่ไม่เกี่ยว", "ไม่มีการพูดถึง"]),
   Q("detail", 4, "What time is the man's meeting?", ["At two o'clock", "At four o'clock", "On Monday", "At noon"], [RW, MN, NI],
     "two o'clock meeting", ["four ล่อจาก fourth floor", "วันจันทร์คือวันป้ายมา", "ไม่มีการพูดถึง"])]},
 {"domain": "marketing_sales", "speakers": spk(("W1", "F", "CA"), ("M", "M", "UK"), ("W2", "F", "US")), "script": [
  ("W1", "Thanks for joining. As you know, our new smartwatch launches next month. Kevin, are the online ads ready?"),
  ("M", "Almost. The video ad is finished, but we're still waiting for the product photos from the design team."),
  ("W2", "I can help with that. I'll call the photographer this afternoon and ask her to send the files by Wednesday."),
  ("W1", "Perfect. Then let's aim to have everything online by Friday.")],
  "qs": [
   Q("gist", 4, "What product are the speakers discussing?", ["A smartwatch", "A video camera", "A phone app", "A photo printer"], [AS, NI, AS],
     "our new smartwatch", ["เกี่ยวกับวิดีโอโฆษณา ไม่ใช่สินค้า", "ไม่มีการพูดถึง", "เกี่ยวกับรูปภาพ ไม่ใช่สินค้า"]),
   Q("detail", 5, "What is the team waiting for?", ["Product photos", "A video ad", "Customer reviews", "Budget approval"], [MN, NI, NI],
     "still waiting for the product photos", ["วิดีโอเสร็จแล้ว", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"]),
   Q("next_action", 6, "What will the second woman do this afternoon?", ["Contact a photographer", "Finish a video", "Post the ads online", "Meet with the design team"], [WS, WT, AS],
     "W2 จะโทรหาช่างภาพบ่ายนี้", ["วิดีโอเสร็จแล้วโดยทีม Kevin", "ขึ้นออนไลน์คือวันศุกร์", "ทีมดีไซน์ถูกพูดถึงแต่ไม่ได้นัดประชุม"])]},
 {"domain": "housing_property", "speakers": spk(("M", "M", "CA"), ("W", "F", "UK")), "script": [
  ("M", "Hello, I'm calling about the two-bedroom apartment on Maple Avenue. Is it still available?"),
  ("W", "It is. The rent is twelve hundred dollars a month, and that includes water and internet."),
  ("M", "That sounds good. I work from home, so fast internet is important. When could I see it?"),
  ("W", "The current tenant moves out on the fifteenth, but I can show it to you this Saturday morning if you don't mind seeing it furnished.")],
  "qs": [
   Q("detail", 5, "What is included in the rent?", ["Water and internet", "Electricity and parking", "Furniture", "A cleaning service"], [NI, AS, NI],
     "includes water and internet", ["ไม่มีการพูดถึง", "furnished คือเฟอร์นิเจอร์ของผู้เช่าเดิม", "ไม่มีการพูดถึง"]),
   Q("reason_problem", 5, "Why is internet important to the man?", ["He works from home", "He streams movies", "He studies online", "He runs a website"], [NI, NI, NI],
     "I work from home", ["ไม่มีการพูดถึง", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"]),
   Q("detail", 6, "What does the woman say about Saturday's visit?", ["The apartment will still have furniture in it", "It must be in the afternoon", "The tenant will be absent", "It is the only available day"], [CO, NI, NI],
     "seeing it furnished = ห้องยังมีเฟอร์นิเจอร์ของผู้เช่าเดิม", ["เธอเสนอตอนเช้า", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"])]},
]

L14P = [
 ("P01", "K1", 2, "hr_recruiting", "The candidate ______ we interviewed yesterday has accepted the offer.", ["whom", "which", "whose", "where"],
  "แทนคน (candidate) ในตำแหน่งกรรม: whom", ["which ใช้กับสิ่งของ", "whose ต้องตามด้วยคำนาม", "where ใช้กับสถานที่"]),
 ("P02", "K3", 2, "office_meetings", "Ms. Lin plans ______ the proposal to the board on Monday.", ["to present", "presenting", "presented", "present"],
  "plan + to V", ["plan ไม่ตามด้วย V-ing", "V3 ใช้ไม่ได้", "ต้องมี to"]),
 ("P03", "K2", 3, "customer_service", "Thank you for ______ our customer survey.", ["completing", "complete", "to complete", "completed"],
  "หลังบุพบท for ใช้ V-ing", ["ต้องเป็น V-ing หลังบุพบท", "for + to V ไม่ได้", "V3 ใช้ไม่ได้"]),
 ("P04", "K1", 3, "travel_hotels", "The hotel, ______ is located near the beach, offers free breakfast.", ["which", "who", "whose", "what"],
  "แทนสิ่งของ (hotel) เป็นประธาน หลังจุลภาค: which", ["who ใช้กับคน", "whose ต้องตามด้วยคำนาม", "what ใช้แบบนี้ไม่ได้"]),
 ("P05", "K4", 3, "marketing_sales", "The results of the campaign were very ______.", ["encouraging", "encouraged", "encourage", "encouragement"],
  "ผลลัพธ์ทำให้รู้สึก (สิ่งที่ก่อความรู้สึก): -ing", ["-ed ใช้กับคนที่รู้สึก", "กริยา", "คำนาม"]),
 ("P06", "K2", 4, "technology_it", "Please avoid ______ large files during business hours.", ["downloading", "to download", "download", "downloaded"],
  "avoid + V-ing", ["avoid ไม่ตามด้วย to V", "ต้องเป็น V-ing", "V3 ใช้ไม่ได้"]),
 ("P07", "K1", 4, "purchasing_orders", "Suppliers ______ products fail inspection will not be paid.", ["whose", "who", "which", "whom"],
  "ตามด้วยคำนาม (products) แสดงความเป็นเจ้าของ: whose", ["who ต้องตามด้วยกริยา", "which ใช้กับสิ่งของ", "whom เป็นกรรม"]),
 ("P08", "K3", 4, "finance_budget", "The company decided ______ its spending on advertising.", ["to reduce", "reducing", "reduced", "reduce"],
  "decide + to V", ["decide ไม่ตามด้วย V-ing", "V3 ใช้ไม่ได้", "ต้องมี to"]),
 ("P09", "K4", 5, "entertainment_community", "Visitors were ______ by the size of the new art museum.", ["impressed", "impressing", "impressive", "impression"],
  "คนรู้สึกประทับใจ (be + -ed + by)", ["-ing ใช้กับสิ่งที่ทำให้ประทับใจ", "คุณศัพท์บรรยายสิ่งของ ใช้กับ by ไม่ได้", "คำนาม"]),
 ("P10", "K5", 5, "manufacturing", "All equipment needs ______ before the factory reopens.", ["to be inspected", "to inspect", "inspected", "inspect"],
  "อุปกรณ์ถูกตรวจ: need + to be + V3", ["active: อุปกรณ์ตรวจเองไม่ได้", "ขาด to be", "ขาด to"]),
 ("P11", "K2", 5, "hr_recruiting", "Mr. Park is responsible for ______ new employees.", ["training", "train", "to train", "trained"],
  "หลัง for ใช้ V-ing", ["ต้องเป็น V-ing", "for + to V ไม่ได้", "V3 ใช้ไม่ได้"]),
 ("P12", "K1", 6, "office_facilities", "The room ______ the training will take place has been reserved.", ["where", "which", "whose", "what"],
  "แทนสถานที่ตามด้วยประโยคสมบูรณ์: where (= in which)", ["which ต้องมีบุพบท in which", "whose ต้องตามด้วยคำนาม", "what ใช้แบบนี้ไม่ได้"]),
 ("P13", "K5", 6, "housing_property", "The building is currently ______ and will reopen in May.", ["being renovated", "renovating", "renovate", "to renovate"],
  "ตึกกำลังถูกปรับปรุง: is being + V3", ["active: ตึกปรับปรุงเองไม่ได้", "ใช้หลัง is ไม่ได้", "ความหมายไม่ถูก"]),
 ("P14", "K3", 6, "shipping_logistics", "The new system allows customers ______ their packages in real time.", ["to track", "tracking", "track", "tracked"],
  "allow + คน + to V", ["allow คน + V-ing ไม่ได้", "ต้องมี to", "V3 ใช้ไม่ได้"]),
]
L14M = [
 ("M01", "K1", 3, "office_meetings", "The manager ______ organized the event will give a short speech.", ["who", "which", "whose", "whom"],
  "แทนคนในตำแหน่งประธาน: who", ["which ใช้กับสิ่งของ", "whose ต้องตามด้วยคำนาม", "whom เป็นกรรม"]),
 ("M02", "K2", 3, "travel_hotels", "Guests look forward to ______ the new pool.", ["using", "use", "used", "uses"],
  "look forward to + V-ing (to ตรงนี้เป็นบุพบท)", ["to ในวลีนี้ไม่ใช่ to V", "V3 ใช้ไม่ได้", "ใช้หลังบุพบทไม่ได้"]),
 ("M03", "K3", 4, "hr_recruiting", "Ms. Ito agreed ______ the late shift this week.", ["to work", "working", "worked", "work"],
  "agree + to V", ["agree ไม่ตามด้วย V-ing", "V3 ใช้ไม่ได้", "ต้องมี to"]),
 ("M04", "K4", 4, "customer_service", "Customers were ______ with the slow delivery.", ["disappointed", "disappointing", "disappoint", "disappointment"],
  "คนรู้สึกผิดหวัง: -ed", ["-ing ใช้กับสิ่งที่ทำให้ผิดหวัง", "กริยา", "คำนาม"]),
 ("M05", "K1", 4, "purchasing_orders", "This is the supplier ______ prices are the lowest in the region.", ["whose", "who", "which", "that"],
  "ตามด้วยคำนาม (prices) แสดงความเป็นเจ้าของ: whose", ["who ต้องตามด้วยกริยา", "which ต้องตามด้วยกริยา", "that ต้องตามด้วยกริยา"]),
 ("M06", "K2", 5, "technology_it", "Before ______ the office, please turn off your computer.", ["leaving", "leave", "to leave", "left"],
  "หลัง before (บุพบท) ใช้ V-ing", ["ต้องเป็น V-ing", "before + to V ไม่ได้", "V2 ใช้ไม่ได้"]),
 ("M07", "K5", 5, "finance_budget", "The report is expected ______ by the end of the week.", ["to be completed", "completing", "to complete", "completed"],
  "รายงานถูกทำให้เสร็จ: to be + V3", ["ต้องเป็น to V", "active: รายงานทำเองไม่ได้", "ขาด to be"]),
 ("M08", "K3", 5, "marketing_sales", "We hired an agency ______ our brand image.", ["to improve", "improving", "improved", "improves"],
  "to V บอกจุดประสงค์ (เพื่อ)", ["ความหมายไม่ใช่จุดประสงค์", "V3 ใช้ไม่ได้", "กริยาผันใช้ไม่ได้"]),
 ("M09", "K4", 6, "entertainment_community", "The festival offered an ______ program of music and dance.", ["exciting", "excited", "excite", "excitement"],
  "สิ่งที่ทำให้ตื่นเต้น: -ing", ["-ed ใช้กับคนที่รู้สึก", "กริยา", "คำนาม"]),
 ("M10", "K1", 6, "health_clinic", "The clinic, ______ opened last year, now has twelve doctors.", ["which", "who", "where", "whose"],
  "แทนสิ่งของเป็นประธาน หลังจุลภาค: which", ["who ใช้กับคน", "where ต้องตามด้วยประโยคสมบูรณ์", "whose ต้องตามด้วยคำนาม"]),
]

PM3 = "practice: untimed; read the 3 questions, play the conversation (up to 2 times), answer, then see the transcript"
MM3 = "timed like the real Part 3: each conversation plays once; 8 s per question (12 s for graphic) after it ends; pass 7/9"
PM5 = "practice: untimed, instant feedback, adaptive order (start level 3, +1 after 2 right, -1 after a wrong)"
MM5 = "timed: 10 items, 3 min 30 s total (21 s per item, real Part 5 pace); pass 7/10"
part3("L13", "practice", "FND-L13-P", PM3, L13P, "BCADCABDDACB")
part3("L13", "minitest", "FND-L13-M", MM3, L13M, "CADBACDBA")
part3("L15", "practice", "FND-L15-P", PM3, L15P, "ADBCBACDABDC")
part3("L15", "minitest", "FND-L15-M", MM3, L15M, "ACDBDABCB")
part5("L14", "practice", "FND-L14-P", PM5, L14P, "BADCABDCBACDAB", "pronoun_determiner")
part5("L14", "minitest", "FND-L14-M", MM5, L14M, "CABDBADCAB", "pronoun_determiner")
print("ok")
