"""TOEIC Booster B05 (B2 vocabulary), B06 (Part 4 talks + graphics). Usage: python -X utf8 <this> <repo root>"""
import sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from bt_common import p5, p4, write

ROOT = sys.argv[1]
S, N, M, T = "solve", "narrow", "meaning", "strategy"

B05_RULES = {
    "V1": "คำคล้าย: rise (ขึ้นเอง) / raise (ยกอะไร) · affect (กริยา) / effect (คำนาม) · lend (ให้ยืม) / borrow (ขอยืม) · tell + คน / say + สิ่งที่พูด · economical (ประหยัด) / economic (เศรษฐกิจ)",
    "V2": "คำที่มากับบุพบทเฉพาะ: comply with · responsible for · eligible for · familiar with · in charge of · depend on",
    "V3": "collocation ธุรกิจ: place an order · submit a proposal · conduct a survey · launch a product · meet a deadline · take effect",
    "V4": "คุณศัพท์ธุรกิจ: mandatory (บังคับ) · complimentary (ฟรี) ≠ complementary (เสริมกัน) · tentative (ยังไม่แน่นอน) · outstanding (ค้างจ่าย / ดีเด่น) · affordable (ราคาจับต้องได้)",
    "V5": "เดาจากบริบท: establish (ก่อตั้ง บริษัท / สาขา) · launch (เปิดตัว สินค้า) · ดูกรรมของกริยาก่อนเลือก",
}
B05_P = [
 ("A", 5, "V3", "Customers can ______ an order online or by phone.", ["place", "put", "do", "set"], "place an order = สั่งซื้อ", {"B": "ไม่ใช้กับ order", "C": "ไม่ใช้กับ order", "D": "ไม่ใช้กับ order"}, "place an order จำเป็นคู่", M),
 ("B", 5, "V2", "All visitors must comply ______ the safety rules of the factory.", ["to", "for", "with", "by"], "comply with = ปฏิบัติตาม", {"A": "บุพบทผิด", "C": "บุพบทผิด", "D": "บุพบทผิด"}, "comply with / in compliance with", S),
 ("C", 5, "V1", "The price of fuel has ______ by 10 percent this year.", ["raised", "arisen", "risen", "lifted"], "ราคาขึ้นเอง (ไม่มีกรรม) → risen", {"A": "raise ต้องมีกรรม", "B": "arise = เกิดขึ้น (ปัญหา)", "D": "lift ต้องมีกรรม"}, "ไม่มีกรรมหลังช่อง → rise · มีกรรม → raise", N),
 ("D", 6, "V4", "Attendance at the safety briefing is ______ for all new staff.", ["familiar", "eligible", "affordable", "mandatory"], "การเข้าร่วมเป็นภาคบังคับ", {"A": "familiar with = คุ้นเคย", "B": "eligible for = มีสิทธิ์ ใช้กับคน", "C": "ใช้กับราคา"}, "attendance ... for all → mandatory / required", M),
 ("A", 6, "V3", "The research team will ______ a survey of 500 customers next month.", ["conduct", "make up", "hold up", "carry"], "conduct a survey = ทำการสำรวจ", {"B": "make up = แต่งขึ้น / ชดเชย", "C": "hold up = ทำให้ล่าช้า", "D": "ต้องเป็น carry out"}, "conduct + survey / research / interview", M),
 ("B", 6, "V2", "Ms. Diaz is responsible ______ training new sales representatives.", ["of", "for", "to", "with"], "responsible for", {"A": "บุพบทผิด", "C": "บุพบทผิด", "D": "บุพบทผิด"}, "responsible / eligible / suitable + for", S),
 ("C", 6, "V4", "Hotel guests receive a ______ breakfast as part of their stay.", ["complementary", "compulsory", "complimentary", "competitive"], "complimentary = ฟรี", {"A": "complementary = เสริมกัน (สะกดคล้าย)", "B": "compulsory = บังคับ ไม่ใช้กับอาหารเช้า", "D": "competitive = แข่งขันได้ (ใช้กับราคา)"}, "complimentary (มี i) = ฟรี · complementary (มี e) = เสริมกัน", M),
 ("D", 6, "V1", "The new regulations will ______ all companies that import food.", ["effect", "afford", "infect", "affect"], "affect = มีผลต่อ (กริยา)", {"A": "effect เป็นคำนาม", "B": "afford = มีเงินพอ", "C": "infect = ติดเชื้อ"}, "หลัง will → กริยา → affect", S),
 ("A", 6, "V5", "The schedule for the conference is still ______ and may change.", ["tentative", "outstanding", "eligible", "durable"], "may change = ยังไม่แน่นอน → tentative", {"B": "ดีเด่น / ค้างจ่าย", "C": "มีสิทธิ์", "D": "ทนทาน"}, "may change → tentative / preliminary", M),
 ("B", 7, "V2", "Only full-time employees are ______ for the annual bonus.", ["familiar", "eligible", "capable", "responsible"], "eligible for = มีสิทธิ์ได้รับ", {"A": "familiar with", "C": "capable of", "D": "responsible for = รับผิดชอบ ความหมายไม่เข้ากับ bonus"}, "be eligible for + สิทธิประโยชน์", M),
 ("C", 7, "V3", "The new pricing policy will take ______ on July 1.", ["part", "place", "effect", "action"], "take effect = มีผลบังคับใช้", {"A": "take part = เข้าร่วม", "B": "take place = จัดขึ้น (งาน)", "D": "take action = ลงมือทำ ประธานต้องเป็นคน"}, "policy / law / rule + take effect", M),
 ("D", 7, "V4", "Please pay the ______ balance on your account within 14 days.", ["complimentary", "tentative", "durable", "outstanding"], "outstanding balance = ยอดค้างชำระ", {"A": "ฟรี", "B": "ไม่แน่นอน", "C": "ทนทาน"}, "outstanding + balance / payment / invoice = ค้างจ่าย", M),
 ("A", 7, "V1", "Taking the train was the most ______ option for the team's tight budget.", ["economical", "economic", "economics", "economy"], "ประหยัด → economical", {"B": "economic = เกี่ยวกับเศรษฐกิจ", "C": "วิชาเศรษฐศาสตร์", "D": "คำนาม"}, "tight budget → economical (ประหยัด)", N),
 ("B", 7, "V5", "The company plans to ______ its new smartphone in three Asian markets next spring.", ["found", "launch", "establish", "invent"], "launch a product = เปิดตัวสินค้า", {"A": "found = ก่อตั้ง (บริษัท)", "C": "establish = ก่อตั้ง (องค์กร)", "D": "invent = ประดิษฐ์ ไม่ใช้กับตลาด"}, "สินค้า + in markets → launch", M),
]
B05_M = [
 ("B", 5, "V2", "Are you familiar ______ the new accounting software?", ["to", "with", "of", "at"], "familiar with", {"A": "ผิด", "C": "ผิด", "D": "ผิด"}, "familiar with", S),
 ("A", 5, "V3", "Please ______ your proposal to the committee by Friday.", ["submit", "apply", "propose", "deliver to"], "submit a proposal", {"B": "apply for", "C": "propose a proposal ซ้ำ", "D": "ไม่ต้องมี to"}, "submit + proposal / application / report", M),
 ("D", 6, "V1", "The manager ______ us that the meeting had been canceled.", ["said", "spoke", "talked", "told"], "tell + คน + that", {"A": "said ไม่ตามด้วยคน", "B": "ไม่ตามด้วยคน + that", "C": "ไม่ตามด้วยคน + that"}, "หลังช่องเป็นคน (us) → told", S),
 ("C", 6, "V4", "The store offers ______ prices for students and seniors.", ["mandatory", "tentative", "affordable", "outstanding"], "ราคาที่จับต้องได้", {"A": "บังคับ", "B": "ไม่แน่นอน", "D": "ค้างจ่าย"}, "prices → affordable / competitive", M),
 ("A", 6, "V2", "Mr. Hall will be in charge ______ the new branch.", ["of", "for", "with", "to"], "in charge of", {"B": "ผิด", "C": "ผิด", "D": "ผิด"}, "in charge of", S),
 ("B", 7, "V5", "The firm ______ its first office in Bangkok in 2010.", ["launched", "established", "invented", "raised"], "establish an office = ก่อตั้งสำนักงาน", {"A": "launch ใช้กับสินค้า / แคมเปญ", "C": "ประดิษฐ์", "D": "ยกขึ้น / ระดมทุน"}, "office / company → establish", M),
 ("D", 7, "V1", "Could you ______ me your stapler for a minute?", ["borrow", "rent", "owe", "lend"], "lend me = ให้ฉันยืม", {"A": "borrow from", "B": "เช่า", "C": "ติดหนี้"}, "Could you ___ me → lend", S),
 ("C", 7, "V3", "The factory has to ______ a strict deadline for the holiday orders.", ["reach", "achieve", "meet", "arrive"], "meet a deadline", {"A": "ไม่ใช่ collocation มาตรฐานใน TOEIC", "B": "achieve a goal", "D": "arrive ไม่มีกรรม"}, "meet + deadline / demand / requirements", M),
]
B05_SHEET = """
# B05 เอกสารสรุป: คำศัพท์ใกล้เคียงและ collocation ระดับ B2

## คำคล้ายที่ต้องแยกให้ออก (V1)
| คำ | ใช้ | ตัวอย่าง |
|---|---|---|
| rise / raise | rise ไม่มีกรรม · raise มีกรรม | prices have **risen** · **raise** prices |
| affect / effect | กริยา / คำนาม | **affect** companies · have an **effect** on |
| lend / borrow | ให้ยืม / ขอยืม | **lend** me · **borrow** from |
| tell / say | tell + คน · say + สิ่งที่พูด | **told** us that · **said** that |
| economical / economic | ประหยัด / เศรษฐกิจ | an **economical** option · **economic** growth |

## บุพบทเฉพาะ (V2)
comply **with** · responsible **for** · eligible **for** · familiar **with** · in charge **of** · depend **on** · capable **of**

## collocation (V3)
**place** an order · **submit** a proposal · **conduct** a survey · **launch** a product · **meet** a deadline · take **effect**

## คุณศัพท์ธุรกิจ (V4)
mandatory บังคับ · complimentary ฟรี · complementary เสริมกัน · tentative ยังไม่แน่นอน · outstanding ค้างจ่าย / ดีเด่น · affordable ราคาไม่แพง

## ทริค
ข้อศัพท์ใน Part 5 ส่วนใหญ่ตอบได้จาก**คำที่อยู่ติดช่อง** (คำนามหลังช่อง หรือบุพบทหลังช่อง) ไม่ต้องแปลทั้งประโยค
"""
B05_VIDEO = """
# B05 วิดีโอ: "complimentary หรือ complementary? ศัพท์ที่คน 600 พลาด" (ยาวประมาณ 8 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย การ์ดคำคู่
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 14 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "complimentary breakfast ไม่ได้แปลว่าอาหารเช้าที่ชม แต่แปลว่าฟรี" | การ์ด 2 คำ |
| 0:40–2:20 | คำคล้าย (V1) | rise / raise · affect / effect · lend / borrow · tell / say | ตาราง |
| 2:20–3:30 | บุพบทเฉพาะ (V2) | 7 คำที่ต้องจำพร้อมบุพบท | การ์ดจับคู่ |
| 3:30–4:40 | collocation (V3) | กริยา + คำนามที่มาคู่กัน | แผนภาพคำคู่ |
| 4:40–5:40 | คุณศัพท์ธุรกิจ (V4–V5) | mandatory / tentative / outstanding | ป้ายความหมาย |
| 5:40–7:30 | สาธิต 3 ข้อ | ทำ P03, P07, P11 | ไฮไลต์คำติดช่อง |
| 7:30–8:00 | สรุป | "ดูคำที่ติดช่องก่อนแปลทั้งประโยค" | ปุ่ม "เริ่มแบบฝึก" |
"""

# ============================================================ B06 Part 4 talks + graphics
B06_RULES = {
    "K1": "อ่าน 3 คำถามก่อนเสียงเริ่ม: ขีดคำสำคัญ (Why calling / Who are the listeners / next / graphic)",
    "K2": "ประเภททอล์กบอกโครงเรื่อง: voicemail = ใคร + ทำไม + ขอให้ทำอะไร · announcement = เปลี่ยนแปลง + เหตุผล + สิ่งที่ทำได้ · tour = ใครฟัง + ลำดับ + กฎ",
    "K3": "ข้อกราฟิก: ได้ยินข้อมูลหนึ่ง (ชื่อเที่ยวบิน / ภูมิภาคที่ขายน้อยสุด) แต่คำตอบอยู่อีกคอลัมน์ · ระวังคำเปลี่ยนแผน (instead, now, changed)",
    "K4": "paraphrase: confidential = haven't been released · mid-January = January 15 · return the call = call us back",
    "K5": "What are listeners asked to do? → ประโยคท้าย Please... / Just...",
}
G_GATE = {"type": "departures", "title": "Departures – Terminal 2", "columns": ["Flight", "Destination", "Gate"],
          "rows": [["PX 214", "Singapore", "B4"], ["PX 380", "Tokyo", "B7"], ["PX 512", "Seoul", "C2"], ["PX 609", "Taipei", "C5"]]}
G_SALES = {"type": "table", "title": "Q3 Sales by Region (units)", "columns": ["Region", "Units"],
           "rows": [["North", "4,200"], ["South", "3,100"], ["East", "5,600"], ["West", "2,400"]]}
G_PRINT = {"type": "price_list", "title": "Printing Price List", "columns": ["Item", "Price per 100"],
           "rows": [["Business cards", "$25"], ["Flyers", "$40"], ["Posters", "$90"], ["Brochures", "$120"]]}
B06_P = [
 ("T01", "voicemail", ("F", "US"), [
   "Hi Mr. Novak, this is Grace from Lakeside Dental Clinic, calling about your appointment on Thursday at ten.",
   "Unfortunately, Dr. Hale has to attend a medical conference that day, so we need to reschedule.",
   "She has openings on Friday at nine or on Monday afternoon.",
   "Please call us back at 555-0142 before five today so we can hold the time for you. Thank you."], None, [
  ("A", 5, "K2", "Why is the speaker calling?", ["To change an appointment", "To confirm a payment", "To advertise a service", "To invite Mr. Novak to a conference"], "need to reschedule = เปลี่ยนนัด",
   {"B": "ไม่ได้พูดถึงการจ่ายเงิน", "C": "ไม่ได้โฆษณา", "D": "หมอไปประชุม ไม่ได้เชิญ"}, "voicemail: เหตุผลที่โทรอยู่ 2 ประโยคแรก", S, "purpose"),
  ("B", 5, "K4", "Why is the dentist unavailable on Thursday?", ["She is on vacation", "She will be at a conference", "She is ill", "The clinic is closed"], "attend a medical conference",
   {"A": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "Why ... unavailable → ฟังหลัง Unfortunately", S, "detail"),
  ("C", 6, "K5", "What is the listener asked to do?", ["Arrive early", "Send an e-mail", "Return the call", "Bring a document"], "Please call us back = return the call",
   {"A": "ไม่ได้กล่าวถึง", "B": "ให้โทรกลับ ไม่ใช่ส่งอีเมล", "D": "ไม่ได้กล่าวถึง"}, "asked to do → Please... ท้ายทอล์ก · call back = return the call", M, "request")]),
 ("T02", "announcement", ("M", "UK"), [
   "Attention, passengers on Flight PX 380 to Tokyo.",
   "Because of a maintenance check on the aircraft, your departure gate has been changed.",
   "You will now board from the gate currently listed for the flight to Taipei.",
   "Boarding will begin at 2:40, about twenty minutes later than scheduled.",
   "We apologize for the inconvenience. Passengers may pick up a meal voucher at the service desk next to Gate B5."], G_GATE, [
  ("D", 7, "K3", "Look at the graphic. Which gate will Flight PX 380 now leave from?", ["B4", "B7", "C2", "C5"], "ประตูของเที่ยวบินไป Taipei = C5",
   {"A": "ประตูเที่ยวบินสิงคโปร์", "B": "ประตูเดิมของ PX 380 ก่อนเปลี่ยน", "C": "ประตูเที่ยวบินโซล"}, "ได้ยินชื่อเมือง (Taipei) → ตอบประตูจากตาราง · ระวังประตูเดิม", N, "graphic"),
  ("B", 6, "K2", "Why has the gate changed?", ["Bad weather", "A maintenance check", "A crew change", "A security problem"], "Because of a maintenance check",
   {"A": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "Why → Because of...", S, "detail"),
  ("C", 6, "K4", "What can passengers get at the service desk?", ["A seat upgrade", "A refund", "A meal voucher", "A new ticket"], "pick up a meal voucher at the service desk",
   {"A": "ไม่ได้กล่าวถึง", "B": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "service desk → ฟังประโยคที่มีคำนี้", S, "detail")]),
 ("T03", "tour", ("F", "AU"), [
   "Welcome to Greenleaf Tea's factory tour. I'm Emma, and I'll be your guide this morning.",
   "We'll start in the drying room, where our leaves are processed, and finish in the tasting room, where you can try five of our blends.",
   "For safety reasons, please wear the hairnets you were given at the entrance, and don't touch any of the machines.",
   "Photos are welcome everywhere except the packaging area, because our new product designs haven't been released yet."], None, [
  ("D", 5, "K2", "Who most likely are the listeners?", ["Factory workers", "Tea farmers", "Product designers", "Visitors on a tour"], "factory tour + I'll be your guide",
   {"A": "คนงานไม่ต้องมีไกด์", "B": "ไม่ได้กล่าวถึง", "C": "ดีไซน์ถูกพูดถึงแต่ผู้ฟังไม่ใช่นักออกแบบ"}, "tour + guide → visitors / tourists", S, "listeners"),
  ("A", 6, "K4", "What will listeners do at the end of the tour?", ["Taste some tea", "Watch a video", "Buy a hairnet", "Meet the designers"], "finish in the tasting room, where you can try five of our blends",
   {"B": "ไม่ได้กล่าวถึง", "C": "ได้รับหมวกคลุมผมแล้ว", "D": "ไม่ได้กล่าวถึง"}, "end / finish → ฟังคำว่า finish · try blends = taste tea", M, "detail"),
  ("C", 7, "K4", "Why are photos not allowed in the packaging area?", ["It is dangerous", "The machines are loud", "New designs are confidential", "The room is too dark"], "new product designs haven't been released yet = ยังเป็นความลับ",
   {"A": "ความปลอดภัยเกี่ยวกับเครื่องจักร ไม่ใช่เหตุผลห้ามถ่ายรูป", "B": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "haven't been released = confidential / not public yet", M, "reason")]),
 ("T04", "meeting_excerpt", ("M", "CA"), [
   "Before we finish, let's look at the third-quarter sales figures.",
   "Overall, we did well. The East had another record quarter, thanks to the new distribution center there.",
   "But one region sold fewer units than all the others, and that's where we'll focus next quarter.",
   "I've asked Mia from marketing to visit that region's stores next week and report back on what customers are saying."], G_SALES, [
  ("A", 6, "K4", "What does the speaker say helped the East region?", ["A new distribution center", "A price cut", "A TV advertisement", "More sales staff"], "thanks to the new distribution center",
   {"B": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "thanks to = เพราะ", S, "detail"),
  ("D", 7, "K3", "Look at the graphic. Which region will the company focus on next quarter?", ["North", "South", "East", "West"], "ภูมิภาคที่ขายน้อยที่สุด = West (2,400)",
   {"A": "ขายมากเป็นอันดับ 2", "B": "ไม่ใช่น้อยที่สุด", "C": "ขายมากที่สุด"}, "ได้ยิน fewer than all the others → หาค่าน้อยสุดในตาราง", N, "graphic"),
  ("B", 6, "K5", "What will Mia do next week?", ["Hire new staff", "Visit some stores", "Prepare a budget", "Lead a meeting"], "visit that region's stores next week",
   {"A": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "ชื่อคน + next week → ฟังประโยคที่มีชื่อนั้น", S, "next_action")]),
]
B06_M = [
 ("T01", "advertisement", ("M", "US"), [
   "Is your office ready for the new year? At Brightwork Furniture, we're having our biggest sale ever.",
   "All desks and office chairs are thirty percent off until January 15.",
   "And if you spend more than one thousand dollars, we'll deliver and set up your furniture for free.",
   "Visit our showroom on Park Street, or order online at brightwork dot com."], None, [
  ("A", 5, "K2", "What kind of business is being advertised?", ["A furniture store", "A moving company", "A cleaning service", "An interior design school"], "Brightwork Furniture ขายโต๊ะและเก้าอี้",
   {"B": "ส่งของเป็นบริการเสริม", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "ชื่อธุรกิจมักบอกในประโยคแรก", S, "business"),
  ("B", 6, "K4", "What is offered to customers who spend over $1,000?", ["A free chair", "Free delivery and setup", "A gift card", "An extra 30 percent off"], "deliver and set up your furniture for free",
   {"A": "ไม่ได้แจกเก้าอี้", "C": "ไม่ได้กล่าวถึง", "D": "30% ลดสำหรับทุกคน ไม่ใช่เพิ่ม"}, "spend more than = over", M, "detail"),
  ("C", 6, "K4", "When does the sale end?", ["At the end of December", "Next weekend", "In mid-January", "In February"], "until January 15 = กลางเดือนมกราคม",
   {"A": "new year ถูกพูดถึง แต่ไม่ใช่วันจบ", "B": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "January 15 = mid-January (paraphrase)", M, "detail")]),
 ("T02", "voicemail", ("F", "UK"), [
   "Hi, this is Mei Lin from Crestview Printing, returning your call about the order for your store opening.",
   "You asked for two hundred flyers, but our designer noticed that the file you sent is poster size.",
   "If you'd like posters instead, the price will be higher, so please let me know which you prefer.",
   "I'll hold the order until you confirm. My direct number is 555-0199."], G_PRINT, [
  ("D", 5, "K2", "What event is the listener preparing for?", ["A trade show", "A product launch", "A staff party", "A store opening"], "the order for your store opening",
   {"A": "ไม่ได้กล่าวถึง", "B": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง"}, "ฟังประโยคแรกที่บอกเรื่องที่โทรมา", S, "detail"),
  ("C", 7, "K3", "Look at the graphic. How much would one hundred of the items in the listener's file cost?", ["$25", "$40", "$90", "$120"], "ไฟล์เป็นขนาดโปสเตอร์ → Posters $90",
   {"A": "นามบัตร", "B": "ใบปลิวที่สั่งไว้ แต่ไฟล์เป็นโปสเตอร์", "D": "โบรชัวร์"}, "ระวัง: ที่สั่ง (flyers) ≠ ที่อยู่ในไฟล์ (poster)", N, "graphic"),
  ("B", 6, "K5", "What will the speaker do until the listener confirms?", ["Print the flyers", "Hold the order", "Send a sample", "Redesign the file"], "I'll hold the order until you confirm",
   {"A": "ยังไม่พิมพ์", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "until you confirm → ฟังประโยคที่มีคำนี้", S, "next_action")]),
 ("T03", "announcement", ("M", "AU"), [
   "Good morning, everyone. As many of you know, the parking garage will be closed for repairs starting next Monday.",
   "The work will take about two weeks.",
   "During that time, staff can park in the lot behind the Riverside Mall, and a free shuttle bus will run from there every fifteen minutes.",
   "If you prefer to take public transportation, the company will pay for your train tickets. Just keep your receipts and submit them to Human Resources."], None, [
  ("D", 5, "K2", "What is the announcement mainly about?", ["A new bus route", "A staff meeting", "A mall opening", "A temporary parking change"], "ที่จอดรถปิดซ่อม 2 สัปดาห์ = เปลี่ยนที่จอดชั่วคราว",
   {"A": "รถรับส่งเป็นรายละเอียด", "B": "ไม่ได้กล่าวถึง", "C": "ห้างเป็นที่จอดรถ ไม่ได้เปิดใหม่"}, "mainly about → ประโยคแรก + ระยะเวลา (two weeks = temporary)", M, "main_topic"),
  ("A", 6, "K4", "How often will the shuttle bus run?", ["Every fifteen minutes", "Every five minutes", "Every thirty minutes", "Every hour"], "every fifteen minutes",
   {"B": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "How often → every + เวลา", S, "detail"),
  ("C", 6, "K5", "What should staff who take the train do?", ["Buy a monthly pass", "Park at the mall", "Keep their receipts", "Leave work early"], "Just keep your receipts and submit them",
   {"A": "ไม่ได้กล่าวถึง", "B": "สำหรับคนขับรถ", "D": "ไม่ได้กล่าวถึง"}, "Just... ท้ายทอล์ก = สิ่งที่ต้องทำ", S, "request")]),
]
B06_SHEET = """
# B06 เอกสารสรุป: Part 4 ทอล์กเร็ว + ข้อกราฟิก

## โครงของทอล์ก 4 แบบ (K2)
| ประเภท | ประโยคต้น | กลาง | ท้าย |
|---|---|---|---|
| voicemail | ใครโทร + เรื่องอะไร | ปัญหา / รายละเอียด | Please call back... |
| announcement | ประกาศถึงใคร | เปลี่ยนอะไร + เพราะอะไร | สิ่งที่ทำได้ / ขอโทษ |
| tour | ยินดีต้อนรับ + ไกด์ | ลำดับสถานที่ | กฎ / ข้อห้าม |
| meeting excerpt | หัวข้อ | ตัวเลข / ผล | ใครจะทำอะไรต่อ |

## ข้อกราฟิก (K3)
- อ่านตารางก่อนเสียงเริ่ม 5 วินาที: คอลัมน์ไหนอยู่ในตัวเลือก คอลัมน์ไหนจะได้ยิน
- ได้ยิน "the flight to Taipei" → ตอบประตูของ Taipei
- ได้ยิน "fewer units than all the others" → หาค่าน้อยที่สุด
- **กับดัก:** ค่าเดิมก่อนเปลี่ยน (ประตูเดิม B7) และของที่สั่ง ≠ ของในไฟล์

## paraphrase (K4)
call us back = return the call · haven't been released = confidential · January 15 = mid-January · try our blends = taste tea · thanks to = because of

## ลำดับการทำ
1. ระหว่างเสียงอ่านคำถามของทอล์กก่อนหน้า ให้อ่านคำถาม 3 ข้อของทอล์กถัดไป
2. ตอบทันทีที่ได้ยิน อย่ารอจบทอล์ก
3. ข้อสุดท้ายของทอล์กมักอยู่ใน 1–2 ประโยคสุดท้าย
"""
B06_VIDEO = """
# B06 วิดีโอ: "Part 4 เร็วแค่ไหนก็ตามทัน ถ้ารู้โครงทอล์ก" (ยาวประมาณ 9 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย เล่นทอล์กพร้อมไฮไลต์ตารางกราฟิก
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 4 ทอล์ก

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "ทอล์ก 30 วินาที 3 คำถาม ถ้ารู้ว่าคำตอบอยู่ตรงไหน ไม่ต้องจำทั้งทอล์ก" | แถบเวลา 3 ช่วง |
| 0:40–2:40 | โครงทอล์ก 4 แบบ (K2) | voicemail / announcement / tour / meeting | ตาราง |
| 2:40–4:20 | ข้อกราฟิก (K3) | ได้ยินคอลัมน์หนึ่ง ตอบอีกคอลัมน์ · กับดักค่าเดิม | ตาราง Departures |
| 4:20–5:10 | paraphrase (K4–K5) | 5 คู่ที่เจอในบท | การ์ดคำคู่ |
| 5:10–8:20 | สาธิต 2 ทอล์ก | เล่น T02 และ T04 หยุดตอบทันทีที่ได้ยิน | transcript ไฮไลต์ |
| 8:20–9:00 | สรุป | "อ่านคำถามก่อน ตอบทันทีที่ได้ยิน ข้อท้ายอยู่ท้ายทอล์ก" | ปุ่ม "เริ่มแบบฝึก" |
"""

if __name__ == "__main__":
    write(ROOT, "B05", 5, B05_SHEET, B05_VIDEO, B05_RULES, p5("BST-B05-P", "business_general", B05_P, "vocabulary"), p5("BST-B05-M", "business_general", B05_M, "vocabulary"))
    write(ROOT, "B06", 4, B06_SHEET, B06_VIDEO, B06_RULES, p4("BST-B06-P", "business_general", B06_P), p4("BST-B06-M", "business_general", B06_M))
