"""TOEIC Booster B07 (Part 6 insertion + context), B08 (Part 7 triple passages). Usage: python -X utf8 <this> <repo root>"""
import sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from bt_common import p6, p7, write

ROOT = sys.argv[1]
S, N, M, T = "solve", "narrow", "meaning", "strategy"

B07_RULES = {
    "X1": "ข้อแทรกประโยค: ประโยคที่ถูกต้องโยงกับประโยคก่อนหน้า (เรื่องเดียวกัน) และไม่ขัดกับประโยคหลัง · ตัวลวงมักเป็นประโยคที่ถูกไวยากรณ์แต่ผิดเรื่อง",
    "X2": "tense จากวันที่ในหัวเอกสาร: เหตุการณ์หลังวันที่ส่ง → อนาคต · as soon as / when + present (ไม่ใช้ will)",
    "X3": "คำเชื่อมระหว่างประโยค: However (ขัดแย้ง) · In addition (เพิ่ม) · As a result / Therefore (ผล) · Alternatively (ทางเลือก)",
    "X4": "คำศัพท์และรูปคำที่ต้องอ่านทั้งประโยค: appreciate your patience · look forward to + V-ing · cause inconvenience",
    "X5": "สรรพนามอ้างถึง: บริษัท (เอกพจน์) → its · หลัง can ... or → V1 ขนานกัน",
}
B07_P = [
 ("G1", "email", "To: All staff | From: Facilities | Subject: Elevator maintenance | Date: March 3",
  "Please note that the main elevators in our building [1] on Saturday, March 8, for scheduled maintenance. The work will take most of the day. [2] Staff who need to come in on Saturday may use the freight elevator at the back of the building. [3], it can carry only four people at a time, so please allow extra time. We [4] your patience while this important work is completed.", [
  ("B", 5, "X2", 1, ["were inspected", "will be inspected", "have been inspected", "inspect"], "อีเมลลงวันที่ 3 มี.ค. งานวันที่ 8 มี.ค. = อนาคต + ลิฟต์ถูกตรวจ",
   {"A": "อดีต ขัดกับวันที่", "C": "present perfect = ตรวจแล้ว", "D": "ลิฟต์ตรวจเองไม่ได้"}, "เทียบวันที่ในหัวเอกสารกับวันที่ในเนื้อหา → อนาคต", N, "verb_tense"),
  ("A", 6, "X1", 2, ["We expect the elevators to be back in service by 6 p.m.", "The elevators were installed in 1998.", "Please submit your timesheet by Friday.", "Thank you for attending the meeting."],
   "ต่อจาก The work will take most of the day ด้วยเวลาที่จะกลับมาใช้ได้",
   {"B": "ถูกไวยากรณ์แต่ไม่โยงกับเรื่องซ่อม", "C": "ผิดเรื่อง", "D": "ผิดเรื่อง"}, "ประโยคแทรกต้องต่อเรื่องจากประโยคก่อนหน้า (most of the day → back by 6 p.m.)", N, "sentence_insertion"),
  ("B", 6, "X3", 3, ["Therefore", "However", "For example", "Similarly"], "ใช้ลิฟต์ขนของได้ แต่ขึ้นได้แค่ 4 คน = ขัดแย้ง",
   {"A": "ผลลัพธ์ ไม่เข้ากับข้อจำกัด", "C": "ยกตัวอย่าง", "D": "คล้ายกัน"}, "ข้อดี → ข้อจำกัด = However", S, "connector"),
  ("D", 6, "X4", 4, ["apologize", "require", "deserve", "appreciate"], "appreciate your patience = ขอบคุณที่อดทน",
   {"A": "apologize ต้องมี for", "B": "require your patience ไม่สุภาพในบริบทนี้", "C": "ความหมายผิด"}, "ท้ายประกาศ: We appreciate your patience / understanding", M, "vocabulary")]),
 ("G2", "advertisement", "Riverside Fitness Center",
  "Riverside Fitness Center is pleased to announce the opening of [1] second location on Pine Avenue. The new center features a heated pool, a yoga studio, and over 50 exercise machines. [2], members who join before May 31 will receive a 20 percent discount on their first year. [3] Classes will be led by certified instructors, many of whom [4] at our original location for over five years.", [
  ("C", 5, "X5", 1, ["it", "their", "its", "his"], "Riverside Fitness Center เป็นบริษัทเดียว → its",
   {"A": "it วางหน้าคำนามไม่ได้", "B": "บริษัทเป็นเอกพจน์", "D": "ใช้กับผู้ชาย"}, "บริษัท / องค์กร → its", S, "pronoun"),
  ("A", 6, "X3", 2, ["In addition", "Instead", "Otherwise", "Nevertheless"], "เพิ่มข้อมูลข้อดี (ส่วนลด) ต่อจากสิ่งอำนวยความสะดวก",
   {"B": "แทนที่ ไม่เข้ากับการเพิ่ม", "C": "มิฉะนั้น", "D": "แม้กระนั้น (ขัดแย้ง)"}, "ข้อดี + ข้อดี → In addition / Moreover", S, "connector"),
  ("A", 7, "X1", 3, ["Membership forms are available at the front desk and on our website.", "The pool was closed for repairs last year.", "Many gyms have raised their prices recently.", "Yoga is a popular activity among office workers."],
   "ต่อจากส่วนลดสำหรับคนสมัคร → บอกว่าสมัครได้ที่ไหน",
   {"B": "ขัดกับศูนย์ใหม่ที่เพิ่งเปิด", "C": "พูดถึงคู่แข่ง ไม่เข้ากับโฆษณา", "D": "ทั่วไปเกินไป ไม่โยงกับประโยครอบข้าง"}, "หลังพูดถึงการสมัครสมาชิก → ประโยคเรื่องวิธีสมัคร", N, "sentence_insertion"),
  ("C", 7, "X2", 4, ["teach", "will teach", "have taught", "were taught"], "for over five years จนถึงตอนนี้ → present perfect",
   {"A": "ไม่มีช่วงเวลา", "B": "อนาคต ขัดกับ for over five years", "D": "passive = ถูกสอน"}, "for + ช่วงเวลา (ถึงปัจจุบัน) → have V3", S, "verb_tense")]),
 ("G3", "letter", "Letter to Ms. Romero",
  "Dear Ms. Romero,\nThank you for your order of 300 custom notebooks. Unfortunately, the blue cover material you selected is [1] out of stock. Our supplier has informed us that new stock will not arrive until the end of next month. [2] If you would prefer to wait for the blue material, we will ship your order as soon as it [3]. Please let us know your decision by Friday so that we can [4] accordingly.\nSincerely,\nPaul Ng, Customer Service", [
  ("C", 5, "X4", 1, ["recently", "lately", "currently", "formerly"], "currently out of stock = ตอนนี้ของหมด",
   {"A": "recently ไม่ใช้กับ is out of stock", "B": "lately ใช้กับ present perfect", "D": "formerly = เมื่อก่อน ขัดกับปัญหาตอนนี้"}, "is + ___ + out of stock → currently", M, "vocabulary"),
  ("B", 7, "X1", 2, ["Our company was founded in 1985.", "Alternatively, we can make your notebooks in navy, which is available now.", "Your payment has already been refunded.", "We hope you enjoyed your visit."],
   "ประโยคต่อไปพูดว่า ถ้าอยากรอสีฟ้า... แปลว่าก่อนหน้าต้องเสนอทางเลือกอื่น",
   {"A": "ไม่เกี่ยวกับปัญหา", "C": "ขัดกับข้อเสนอให้รอสินค้า", "D": "ผิดเรื่อง"}, "ดูประโยคหลังช่อง (If you would prefer to wait...) → ก่อนหน้าต้องมีทางเลือก", N, "sentence_insertion"),
  ("D", 6, "X2", 3, ["arrive", "will arrive", "arrived", "arrives"], "as soon as + present simple (it → arrives)",
   {"A": "it ต้องเติม s", "B": "as soon as ไม่ใช้ will", "C": "อดีต ไม่เข้ากับเหตุการณ์อนาคต"}, "as soon as / when / after + present (ไม่ใช้ will)", S, "verb_tense"),
  ("D", 6, "X4", 4, ["plans", "planning", "planned", "plan"], "can + V1", {"A": "หลัง can ไม่เติม s", "B": "หลัง can ไม่ใช้ V-ing", "C": "หลัง can ไม่ใช้ V3"}, "can + V1", S, "word_form")]),
]
B07_M = [
 ("G1", "memo", "To: Sales Team | From: Laura Kim | Re: Quarterly meeting",
  "Our quarterly sales meeting has been moved from Thursday to Friday, June 14, because the conference room [1] for a client presentation on Thursday. The meeting will start at 9 a.m. as planned. [2] Please bring your sales figures for April and May. [3], if you have any ideas for the summer promotion, prepare a short summary to share. I look forward to [4] everyone there.", [
  ("B", 6, "X2", 1, ["has booked", "has been booked", "books", "is booking"], "ห้องถูกจอง → passive", {"A": "ห้องจองเองไม่ได้", "C": "active", "D": "active"}, "สิ่งของ + จอง → has been booked", S, "verb_tense"),
  ("A", 6, "X1", 2, ["Lunch will be provided afterward.", "The client was very satisfied.", "Our sales fell in March.", "Please submit your vacation requests."], "ต่อจากเวลาเริ่มประชุม → รายละเอียดการประชุม",
   {"B": "พูดถึงลูกค้า ไม่เกี่ยวกับการประชุม", "C": "ข้อมูลเดือนอื่น ไม่โยง", "D": "ผิดเรื่อง"}, "ประโยครอบข้างเป็นรายละเอียดการประชุม", N, "sentence_insertion"),
  ("C", 6, "X3", 3, ["However", "Instead", "In addition", "As a result"], "เพิ่มสิ่งที่ต้องเตรียม", {"A": "ไม่ขัดแย้ง", "B": "ไม่ได้แทนที่", "D": "ไม่ใช่ผลลัพธ์"}, "ของที่ต้องเตรียม + ของที่ต้องเตรียม → In addition", S, "connector"),
  ("D", 6, "X4", 4, ["see", "saw", "to see", "seeing"], "look forward to + V-ing", {"A": "to เป็นบุพบท", "B": "อดีต", "C": "ซ้ำ to"}, "look forward to + V-ing", S, "word_form")]),
 ("G2", "notice", "Notice to Customers",
  "Starting October 1, Greenway Bank [1] its branch opening hours on Saturdays. Branches will now open at 10 a.m. instead of 9 a.m. [2] Customers who need assistance before 10 a.m. can use our 24-hour online banking service or [3] our call center. We apologize for any inconvenience this change may [4].", [
  ("C", 5, "X2", 1, ["changed", "has changed", "will change", "changing"], "Starting October 1 = อนาคต", {"A": "อดีต", "B": "เปลี่ยนแล้ว ขัดกับ Starting", "D": "ต้องมีกริยาแท้"}, "Starting + วันที่ → will", S, "verb_tense"),
  ("D", 6, "X1", 2, ["Our bank was founded in 1950.", "Thank you for opening an account.", "The ATM is out of order today.", "Closing times will remain the same."], "บอกเวลาเปิดใหม่ แล้วบอกว่าเวลาปิดเหมือนเดิม",
   {"A": "ไม่เกี่ยว", "B": "ไม่เกี่ยว", "C": "ปัญหาอื่น"}, "เปลี่ยนเวลาเปิด → ประโยคเรื่องเวลาปิด", N, "sentence_insertion"),
  ("A", 6, "X5", 3, ["contact", "contacting", "contacted", "to contacting"], "can use ... or contact (V1 ขนานกัน)", {"B": "ไม่ขนาน", "C": "ไม่ขนาน", "D": "ผิดรูป"}, "can A or B → A และ B เป็น V1", S, "parallel"),
  ("B", 6, "X4", 4, ["make", "cause", "do", "take"], "cause inconvenience = ก่อให้เกิดความไม่สะดวก", {"A": "ไม่ใช่ collocation", "C": "ไม่ใช่ collocation", "D": "ไม่ใช่ collocation"}, "inconvenience this change may cause จำเป็นวลี", M, "vocabulary")]),
]
B07_SHEET = """
# B07 เอกสารสรุป: Part 6 ข้อแทรกประโยคและ tense จากบริบท

## ข้อแทรกประโยค (X1)
1. อ่านประโยค**ก่อน**และ**หลัง**ช่องว่าง
2. ประโยคที่ถูกต้อง "ต่อเรื่อง" จากประโยคก่อน และ "ปูทาง" ให้ประโยคหลัง
3. ตัวลวง: ประโยคที่ถูกไวยากรณ์แต่พูดเรื่องอื่น (ประวัติบริษัท คำขอบคุณทั่วไป)
4. หลังช่องขึ้นต้นด้วย *If you would prefer to wait...* → ก่อนหน้าต้องเสนอทางเลือก

## tense จากเอกสาร (X2)
| สัญญาณ | tense |
|---|---|
| วันที่ในเนื้อหาหลังวันที่ส่ง | will / will be V3 |
| Starting + วันที่ | will |
| for + ช่วงเวลาถึงปัจจุบัน | have V3 |
| as soon as / when / after | present simple (ห้าม will) |

## คำเชื่อม (X3)
However ขัดแย้ง · In addition / Moreover เพิ่ม · As a result / Therefore ผล · Alternatively ทางเลือก · Instead แทนที่

## ทริค
ข้อแทรกประโยคทำ**ทีหลัง**ข้ออื่นในชุดเดียวกัน เพราะเมื่อตอบข้ออื่นแล้วจะเข้าใจเรื่องทั้งย่อหน้า
"""
B07_VIDEO = """
# B07 วิดีโอ: "ข้อแทรกประโยค Part 6 ไม่ต้องเดา" (ยาวประมาณ 8 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย หน้าจอเอกสาร ไฮไลต์ประโยคก่อน-หลังช่อง
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 3 เอกสาร

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "ข้อแทรกประโยคมี 4 ข้อต่อชุด Part 6 ถ้าใช้วิธีก่อน-หลัง จะเหลือตัวเลือกเดียว" | ช่องว่างกลางย่อหน้า |
| 0:40–2:40 | วิธีก่อน-หลัง (X1) | ตัดตัวลวงที่ถูกไวยากรณ์แต่ผิดเรื่อง | ไฮไลต์ 2 สี |
| 2:40–3:50 | tense จากวันที่ (X2) | เทียบวันที่หัวเอกสาร · as soon as + present | ปฏิทิน |
| 3:50–4:40 | คำเชื่อม (X3) | 5 คำที่ออกบ่อย | ตาราง |
| 4:40–7:20 | สาธิต 2 เอกสาร | ทำ G1 และ G3 ทั้งชุด | เอกสารเต็ม |
| 7:20–8:00 | สรุป | "ข้อแทรกประโยคทำทีหลัง อ่านก่อน-หลังช่อง" | ปุ่ม "เริ่มแบบฝึก" |
"""

# ============================================================ B08 Part 7 triple passages
B08_RULES = {
    "Y1": "อ่านคำถามก่อน แล้วแยกว่าข้อไหนตอบได้จากเอกสารเดียว (มักเป็นข้อ 1–2) ข้อไหนต้องโยง",
    "Y2": "โยงข้อมูล: ชื่อ หัวข้อ ราคา วันที่ในเอกสารหนึ่ง → หาค่าที่ตรงกันในตาราง / เอกสารอื่น (his colleague → speaker ผู้ชาย → session ไหน)",
    "Y3": "ตาราง / ฟอร์ม / รายการราคา อ่านแบบ scan · อีเมลอ่านละเอียดตรงที่มี However / Unfortunately",
    "Y4": "ข้อ suggested / most likely ต้องแปลงข้อมูล (planning to accept next year = does not currently accept)",
    "Y5": "ข้อ NOT / true: ตัดตัวเลือกที่เจอในเอกสารทีละตัว · ข้อคำศัพท์: แทนคำในประโยคแล้วอ่านใหม่",
}
B08_P = [
 ("G1", [
   ("web_page", "Asia Retail Forum – Day 2 Sessions (May 21)", "Morning sessions (9:00–11:30)\nRoom A: Building Customer Loyalty – speaker: Nadia Rahman\nRoom B: Mobile Payments in Southeast Asia – speaker: Victor Lim\nRoom C: Managing Seasonal Staff – speaker: Grace Ito\n\nAfternoon sessions (1:30–4:00)\nRoom A: Social Media for Small Shops – speaker: Diana Park\nRoom B: Reducing Packaging Waste – speaker: Sara Okafor\n\nAll sessions include a 15-minute question-and-answer period. Registered attendees may attend one morning and one afternoon session."),
   ("email", "To: registration@asiaretailforum.com | From: Kanya Suwan | Date: May 2 | Subject: Session choices", "Hello,\nI am registered for the Asia Retail Forum (registration number 4471). For Day 2, I would like to attend the session on mobile payments in the morning and the one on social media in the afternoon. Our company is planning to accept mobile payments in our stores next year, so the morning session is especially important for me.\nBest regards,\nKanya Suwan\nOperations Manager, Baan Craft Stores"),
   ("email", "To: Kanya Suwan | From: Asia Retail Forum | Date: May 15 | Subject: Change to your schedule", "Dear Ms. Suwan,\nWe regret to inform you that the speaker for one of your selected sessions has had to cancel because of a family emergency. The session will instead be given by his colleague, Mei Tan, at the same time and in the same room. All other details of your registration remain unchanged. We look forward to seeing you on May 21.\nForum Registration Team")], [
  ("A", 5, "Y1", "What is the purpose of the first e-mail?", ["To choose sessions", "To cancel a registration", "To request a refund", "To propose a new topic"], "I would like to attend the session on...",
   {"B": "ยังลงทะเบียนอยู่", "C": "ไม่ได้ขอเงินคืน", "D": "ไม่ได้เสนอหัวข้อ"}, "purpose → ประโยค I would like to... ในเอกสารนั้น", S, "purpose", [2]),
  ("C", 6, "Y2", "In which room will Ms. Suwan's morning session be held?", ["Room A", "Room C", "Room B", "The main hall"], "เลือก mobile payments ตอนเช้า → Room B",
   {"A": "Customer Loyalty", "B": "Seasonal Staff", "D": "ไม่มีในตาราง"}, "หัวข้อในอีเมล → หาห้องในตาราง", S, "cross_reference", [1, 2]),
  ("C", 7, "Y4", "What is suggested about Baan Craft Stores?", ["It is hosting the forum", "It sells products online only", "It does not currently accept mobile payments", "It has reduced its packaging"], "planning to accept mobile payments next year = ตอนนี้ยังไม่รับ",
   {"A": "ผู้จัดคือ Asia Retail Forum", "B": "มีหน้าร้าน (in our stores)", "D": "ไม่ได้กล่าวถึง"}, "planning to ... next year → does not ... yet", N, "inference", [2]),
  ("D", 7, "Y2", "Who will lead the session on mobile payments?", ["Victor Lim", "Diana Park", "Grace Ito", "Mei Tan"], "วิทยากรที่ยกเลิกเป็นผู้ชาย (his) ในสองหัวข้อที่เธอเลือก คือ Victor Lim → Mei Tan สอนแทน",
   {"A": "ยกเลิกแล้ว", "B": "สอนเรื่อง social media", "C": "ไม่ใช่หัวข้อที่เลือก"}, "ข้อ 3 เอกสาร: his + หัวข้อที่เลือก + ชื่อในตาราง", N, "cross_reference", [1, 2, 3]),
  ("A", 6, "Y5", "According to the web page, what is true about all sessions?", ["They include time for questions", "They are held in Room A", "They last one hour", "They require an extra fee"], "All sessions include a 15-minute question-and-answer period",
   {"B": "มีหลายห้อง", "C": "2 ชั่วโมงครึ่ง", "D": "ไม่ได้กล่าวถึง"}, "All ... → ประโยคท้ายตาราง", S, "detail", [1])]),
 ("G2", [
   ("price_list", "Sunrise Catering – Office Lunch Menu (price per person)", "Sandwich Box ... $8\nThai Rice Set ... $10\nSalad Bowl ... $9\nPremium Bento ... $15\n\nOrders of 30 or more meals receive a 10% discount. Free delivery within the city center."),
   ("form", "Order #2218", "Customer: Lotus Design Co.\nDelivery date: Tuesday, August 12, 11:45 a.m.\nItem: Thai Rice Set x 25\nItem: Salad Bowl x 10\nSpecial request: 5 of the rice sets vegetarian\nDelivery address: 88 Silom Road (city center)"),
   ("email", "To: orders@sunrisecatering.com | From: Arthit Chai, Lotus Design Co. | Date: August 12 | Subject: Today's order #2218", "Hello,\nOur lunch order arrived on time, and the food was excellent. However, none of the rice sets were vegetarian, so several of our guests could not eat them. I would appreciate it if you could refund the cost of the sets we requested to be vegetarian.\nThank you,\nArthit Chai")], [
  ("A", 6, "Y2", "Why most likely did Lotus Design Co. receive a discount?", ["It ordered 35 meals", "It is a new customer", "It ordered online", "It paid in advance"], "25 + 10 = 35 มื้อ เกิน 30 จึงได้ส่วนลด",
   {"B": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "รวมจำนวนในฟอร์ม → เทียบเงื่อนไขในรายการราคา", N, "cross_reference", [1, 2]),
  ("B", 6, "Y2", "What is indicated about the delivery?", ["It cost extra", "It was free of charge", "It arrived late", "It was made on Monday"], "ที่อยู่ใน city center → ส่งฟรี",
   {"A": "ส่งฟรีในเมือง", "C": "arrived on time", "D": "ส่งวันอังคาร"}, "ที่อยู่ในฟอร์ม (city center) → เงื่อนไขส่งฟรี", N, "cross_reference", [1, 2]),
  ("C", 5, "Y3", "What problem does Mr. Chai mention?", ["The food was cold", "The delivery was late", "A special request was not followed", "Some items were missing"], "However, none of the rice sets were vegetarian",
   {"A": "อาหารดีมาก", "B": "มาตรงเวลา", "D": "ไม่ได้กล่าวถึง"}, "ปัญหาอยู่หลัง However", S, "problem", [3]),
  ("B", 7, "Y2", "How much money does Mr. Chai most likely want returned, before any discount?", ["$40", "$50", "$90", "$150"], "ขอเงินคืนชุดมังสวิรัติ 5 ชุด × $10 = $50",
   {"A": "คิดจากสลัดผิด", "C": "ราคาสลัด 10 ชาม", "D": "คิดจาก bento"}, "จำนวนจากฟอร์ม × ราคาจากรายการ", N, "calculation", [1, 2, 3]),
  ("D", 6, "Y5", "In the e-mail, the word \"appreciate\" in paragraph 1, line 3, is closest in meaning to", ["understand", "increase in value", "recognize", "be grateful for"], "I would appreciate it if... = จะขอบคุณมากถ้า...",
   {"A": "ความหมายอื่นของ appreciate", "B": "ความหมายด้านมูลค่า", "C": "ไม่เข้ากับคำขอ"}, "แทนคำในประโยค: I would be grateful if you could...", M, "vocabulary", [3])]),
]
B08_M = [
 ("G1", [
   ("advertisement", "Job Opening – Coral Bay Resort", "Coral Bay Resort is hiring a Guest Relations Supervisor.\nRequirements: at least 3 years of hotel experience; fluent English; a second language (Chinese or Japanese preferred).\nResponsibilities: training front desk staff, handling VIP guests, and resolving complaints.\nApply by June 30 to hr@coralbayresort.com. Interviews will be held in the first week of July."),
   ("email", "To: hr@coralbayresort.com | From: Pim Rattana | Date: June 18 | Subject: Guest Relations Supervisor", "Dear Hiring Manager,\nI would like to apply for the Guest Relations Supervisor position. I have worked at the front desk of the Harbor View Hotel for four years, and I speak English, Thai, and Japanese. I am available for an interview any day except July 3, when I will be attending a training course.\nSincerely,\nPim Rattana"),
   ("schedule", "Interview Schedule – Guest Relations Supervisor", "July 1: Ken Wu (10:00), Sara Lee (14:00)\nJuly 2: Pim Rattana (11:00)\nJuly 3: Lisa Mori (09:30)\nJuly 4: Ahmad Noor (13:00)\nInterviewer: David Cole, Front Office Manager")], [
  ("D", 5, "Y5", "What is NOT listed as a responsibility of the position?", ["Training staff", "Handling VIP guests", "Resolving complaints", "Managing the budget"], "หน้าที่มี 3 อย่าง ไม่มีงบประมาณ",
   {"A": "training front desk staff", "B": "handling VIP guests", "C": "resolving complaints"}, "NOT → ตัดตัวที่เจอทีละตัว", S, "not_true", [1]),
  ("B", 6, "Y2", "What qualification does Ms. Rattana have that the resort prefers?", ["A university degree", "Knowledge of Japanese", "Experience in sales", "A driver's license"], "ประกาศชอบภาษาจีน / ญี่ปุ่น และเธอพูดญี่ปุ่นได้",
   {"A": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "preferred ในประกาศ → หาในอีเมล", N, "cross_reference", [1, 2]),
  ("A", 6, "Y2", "Why most likely was Ms. Rattana not scheduled on July 3?", ["She will be at a training course", "The interviewer is away", "She applied late", "She asked for a morning slot"], "except July 3, when I will be attending a training course",
   {"B": "ไม่ได้กล่าวถึง", "C": "สมัคร 18 มิ.ย. ก่อนกำหนด", "D": "ไม่ได้กล่าวถึง"}, "วันที่ในตาราง → เงื่อนไขในอีเมล", N, "cross_reference", [2, 3]),
  ("C", 5, "Y3", "When is Ms. Rattana's interview?", ["July 1 at 10:00", "July 4 at 13:00", "July 2 at 11:00", "July 3 at 9:30"], "July 2: Pim Rattana (11:00)", {"A": "Ken Wu", "B": "Ahmad Noor", "D": "Lisa Mori"}, "ชื่อ → scan ตาราง", S, "detail", [3]),
  ("D", 5, "Y3", "Who will interview Ms. Rattana?", ["Ken Wu", "Ahmad Noor", "Lisa Mori", "David Cole"], "Interviewer: David Cole", {"A": "ผู้สมัคร", "B": "ผู้สมัคร", "C": "ผู้สมัคร"}, "interviewer → ท้ายตาราง", S, "detail", [3])]),
]
B08_SHEET = """
# B08 เอกสารสรุป: Part 7 เอกสาร 3 ชิ้น

**ชุดเอกสาร 3 ชิ้นมี 5 คำถาม** ปกติ 2–3 ข้อตอบได้จากเอกสารเดียว และ 1–2 ข้อต้องโยง 2–3 เอกสาร

## ลำดับการทำ (Y1)
1. อ่านคำถาม 5 ข้อ ขีดคำสำคัญ (ชื่อ ห้อง ราคา most likely)
2. ทำข้อที่ระบุเอกสาร (first e-mail, web page) ก่อน
3. ข้อโยง: เริ่มจากเอกสารที่มี "ตัวเชื่อม" (ชื่อคน หัวข้อ เลขคำสั่งซื้อ)

## รูปแบบการโยงที่เจอบ่อย (Y2)
| เอกสาร A | เอกสาร B | คำตอบ |
|---|---|---|
| หัวข้อที่เลือก (อีเมล) | ตารางห้อง | ห้อง / เวลา |
| จำนวนที่สั่ง (ฟอร์ม) | เงื่อนไขส่วนลด (รายการราคา) | ได้ส่วนลดเพราะ... |
| "his colleague" (อีเมลแจ้งเปลี่ยน) | ชื่อวิทยากร (ตาราง) | ใครสอนแทน |
| วันที่ไม่ว่าง (อีเมล) | ตารางสัมภาษณ์ | ทำไมไม่ได้วันนั้น |

## คิดเลขง่าย ๆ ได้
5 ชุด × $10 = $50 · 25 + 10 = 35 มื้อ (เกิน 30 → ส่วนลด)

## ทริค
ข้อ "most likely / suggested" ห้ามเลือกตัวที่เอกสารไม่ได้สนับสนุน แม้จะฟังดูสมเหตุผล
"""
B08_VIDEO = """
# B08 วิดีโอ: "เอกสาร 3 ชิ้น 5 ข้อ ใน 5 นาที" (ยาวประมาณ 9 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย หน้าจอเอกสาร 3 ชิ้นเรียงกัน ลากเส้นโยงข้อมูล
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 2 ชุด

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "ชุดเอกสาร 3 ชิ้นดูยาว แต่ครึ่งหนึ่งตอบได้จากเอกสารเดียว" | เอกสาร 3 ชิ้น |
| 0:40–2:00 | ลำดับการทำ (Y1) | อ่านคำถาม แยกข้อเดี่ยว-ข้อโยง | ป้ายสี 2 สี |
| 2:00–4:00 | การโยง 4 แบบ (Y2) | ไล่ตาราง | เส้นโยงข้อมูล |
| 4:00–4:50 | ข้อ suggested และ NOT (Y4–Y5) | แปลงข้อมูล · ตัดทีละตัว | ตัวอย่าง |
| 4:50–8:20 | สาธิตชุด G1 | ทำครบ 5 ข้อ จับเวลา | ตัวจับเวลา 5 นาที |
| 8:20–9:00 | สรุป | "ทำข้อเดี่ยวก่อน ข้อโยงเริ่มจากตัวเชื่อม" | ปุ่ม "เริ่มแบบฝึก" |
"""

if __name__ == "__main__":
    write(ROOT, "B07", 6, B07_SHEET, B07_VIDEO, B07_RULES, p6("BST-B07-P", "business_general", B07_P), p6("BST-B07-M", "business_general", B07_M))
    write(ROOT, "B08", 7, B08_SHEET, B08_VIDEO, B08_RULES, p7("BST-B08-P", "business_general", B08_P), p7("BST-B08-M", "business_general", B08_M),
          mini_mode="timed: 5 items, 5 min 0 s total (1 min per item, real Part 7 pace); pass 4/5")
