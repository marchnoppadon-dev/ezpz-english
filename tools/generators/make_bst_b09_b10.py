"""TOEIC Booster B09 (advanced connectors), B10 (Part 3 three speakers + graphics). Usage: python -X utf8 <this> <repo root>"""
import sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from bt_common import p5, p3, write

ROOT = sys.argv[1]
S, N, M, T = "solve", "narrow", "meaning", "strategy"

B09_RULES = {
    "J1": "เงื่อนไข + ประโยค: provided that / as long as = ถ้า (มีเงื่อนไข) · unless = ถ้าไม่ · in case = เผื่อ",
    "J2": "ขัดแย้ง: despite / in spite of / notwithstanding + คำนาม · although / even though + ประโยค",
    "J3": "adverb เชื่อมประโยค (หลัง . หรือ ;): however / nevertheless = แต่ · consequently / therefore = ดังนั้น · otherwise = มิฉะนั้น",
    "J4": "prior to / following / upon + คำนาม หรือ V-ing = ก่อน / หลัง / เมื่อ",
    "J5": "คู่คำเชื่อม: either ... or · neither ... nor · not only ... but also · both ... and",
}
B09_P = [
 ("A", 5, "J1", "You may leave early ______ you finish your report by 3 p.m.", ["provided that", "unless", "despite", "in spite of"], "กลับก่อนได้ถ้าทำรายงานเสร็จ → provided that",
  {"B": "unless = ถ้าไม่ ความหมายกลับ", "C": "despite + คำนาม", "D": "in spite of + คำนาม"}, "หลังช่องเป็นประโยค + เงื่อนไข → provided that / as long as", N),
 ("B", 5, "J2", "______ the high cost, the board approved the new equipment.", ["Although", "Notwithstanding", "Unless", "Whereas"], "คำนาม + ขัดแย้ง → Notwithstanding",
  {"A": "ต้องตามด้วยประโยค", "C": "ต้องตามด้วยประโยค", "D": "ต้องตามด้วยประโยค"}, "notwithstanding = despite (ระดับทางการ)", S),
 ("C", 6, "J3", "Please submit the form by Friday; ______, your request will not be processed.", ["therefore", "meanwhile", "otherwise", "moreover"], "ถ้าไม่ส่ง คำขอจะไม่ถูกดำเนินการ → otherwise",
  {"A": "ผลลัพธ์ ความหมายผิด", "B": "ระหว่างนั้น", "D": "นอกจากนี้"}, "คำสั่ง ; ___, ผลเสีย → otherwise", M),
 ("D", 6, "J4", "______ arriving at the hotel, guests will receive a welcome drink.", ["Prior", "Following to", "During", "Upon"], "Upon + V-ing = เมื่อ",
  {"A": "ต้องเป็น Prior to", "B": "following ไม่มี to", "C": "during + คำนาม ไม่ใช้กับ V-ing"}, "Upon + V-ing = ทันทีที่", S),
 ("A", 6, "J5", "The package can be sent ______ by air or by sea.", ["either", "neither", "nor", "so"], "either ... or", {"B": "neither คู่กับ nor", "C": "nor คู่กับ neither", "D": "ไม่ใช่คู่คำเชื่อม"}, "เห็น or → either", S),
 ("B", 6, "J1", "Bring an umbrella ______ it rains during the outdoor tour.", ["unless", "in case", "provided that", "so"], "พกร่มเผื่อฝนตก → in case",
  {"A": "ถ้าไม่ตก ความหมายผิด", "C": "ถ้าฝนตก (เงื่อนไข) ไม่ใช่เผื่อ", "D": "ดังนั้น"}, "เตรียมไว้ก่อน → in case", M),
 ("C", 6, "J2", "______ the store was busy, the staff remained friendly and helpful.", ["Despite", "In spite of", "Even though", "Because of"], "ประโยค + ขัดแย้ง → Even though",
  {"A": "ต้องตามด้วยคำนาม", "B": "ต้องตามด้วยคำนาม", "D": "ต้องตามด้วยคำนาม และความหมายเป็นเหตุผล"}, "หลังช่องมีประธาน + กริยา → although / even though", S),
 ("D", 6, "J3", "Sales fell in the first quarter. ______, the company hired 20 new employees.", ["Therefore", "Otherwise", "Consequently", "Nevertheless"], "ยอดขายตก แต่ยังจ้างคนเพิ่ม → ขัดแย้ง",
  {"A": "ผลลัพธ์", "B": "มิฉะนั้น", "C": "ผลลัพธ์"}, "เหตุการณ์ไม่สอดคล้องกัน → however / nevertheless", M),
 ("A", 7, "J4", "All visitors must sign in at reception ______ entering the laboratory.", ["prior to", "before of", "until", "by"], "ก่อนเข้า → prior to + V-ing",
  {"B": "before ไม่มี of", "C": "until = จนกระทั่ง", "D": "by + V-ing = โดยการ"}, "prior to = before (ทางการ)", S),
 ("B", 7, "J5", "The new model is not only lighter ______ more powerful than the old one.", ["and", "but also", "or", "nor"], "not only ... but also", {"A": "ไม่ใช่คู่", "C": "คู่กับ either", "D": "คู่กับ neither"}, "not only → but also", S),
 ("C", 7, "J1", "The discount applies to all orders ______ they are placed before midnight.", ["unless", "whereas", "as long as", "so that"], "ได้ส่วนลดตราบใดที่สั่งก่อนเที่ยงคืน",
  {"A": "ความหมายกลับ", "B": "ในขณะที่ (เปรียบเทียบ)", "D": "เพื่อที่"}, "เงื่อนไข → as long as / provided that", N),
 ("D", 7, "J3", "The flight was delayed by three hours; ______, Mr. Grant missed his connecting flight.", ["nevertheless", "otherwise", "meanwhile", "consequently"], "เครื่องบินล่าช้า จึงตกเครื่อง → ผลลัพธ์",
  {"A": "ขัดแย้ง", "B": "มิฉะนั้น", "C": "ระหว่างนั้น"}, "เหตุ ; ___, ผล → consequently / as a result", M),
 ("A", 7, "J4", "______ the merger, the two companies will share one headquarters.", ["Following", "After that", "Afterwards", "Since then"], "หลังการควบรวม + คำนาม → Following",
  {"B": "ต้องตามด้วยประโยคใหม่ ไม่ตามด้วยคำนาม", "C": "adverb ไม่ตามด้วยคำนาม", "D": "ใช้กับ present perfect"}, "___ + คำนาม (the merger) → following / after", N),
 ("B", 7, "J5", "Neither the manager ______ her assistant was available to answer the question.", ["or", "nor", "and", "but"], "neither ... nor", {"A": "คู่กับ either", "C": "คู่กับ both", "D": "ไม่ใช่คู่"}, "neither → nor", S),
]
B09_M = [
 ("C", 5, "J2", "______ the delay, the shipment arrived in good condition.", ["Although", "Even if", "Despite", "Unless"], "คำนาม + ขัดแย้ง", {"A": "ต้องตามด้วยประโยค", "B": "ต้องตามด้วยประโยค", "D": "ต้องตามด้วยประโยค"}, "คำนาม → despite", S),
 ("A", 6, "J1", "The event will be held outdoors ______ it rains, in which case it will move inside.", ["unless", "provided", "despite", "so that"], "จัดกลางแจ้ง ถ้าฝนไม่ตก", {"B": "ความหมายกลับ", "C": "ต้องตามด้วยคำนาม", "D": "เพื่อที่"}, "ถ้า ... ไม่ → unless", M),
 ("D", 6, "J3", "Please save your work often; ______, you may lose data if the system crashes.", ["therefore", "moreover", "however", "otherwise"], "ถ้าไม่บันทึก อาจเสียข้อมูล", {"A": "ผลลัพธ์", "B": "นอกจากนี้", "C": "ขัดแย้ง"}, "คำแนะนำ ; ___, ผลเสีย → otherwise", M),
 ("B", 6, "J4", "Employees should contact HR ______ taking extended leave.", ["prior", "prior to", "before of", "previous"], "prior to + V-ing", {"A": "ขาด to", "C": "ผิด", "D": "adjective"}, "prior to + V-ing", S),
 ("A", 7, "J5", "Applicants may submit their documents either online ______ in person.", ["or", "nor", "and", "but"], "either ... or", {"B": "คู่กับ neither", "C": "คู่กับ both", "D": "ไม่ใช่คู่"}, "either → or", S),
 ("C", 7, "J1", "Keep a copy of the contract ______ any questions arise later.", ["unless", "provided that", "in case", "so that"], "เก็บสำเนาเผื่อมีคำถาม", {"A": "ความหมายผิด", "B": "เงื่อนไข ไม่ใช่เผื่อ", "D": "เพื่อให้มีคำถาม ความหมายผิด"}, "เผื่อ → in case", M),
 ("D", 7, "J3", "The project was complex. ______, the team finished it ahead of schedule.", ["Consequently", "Otherwise", "Therefore", "Nevertheless"], "ยาก แต่เสร็จก่อนกำหนด → ขัดแย้ง", {"A": "ผลลัพธ์", "B": "มิฉะนั้น", "C": "ผลลัพธ์"}, "ไม่สอดคล้อง → nevertheless", M),
 ("B", 7, "J2", "The company expanded overseas ______ the economic downturn.", ["although", "in spite of", "even though", "whereas"], "คำนาม + ขัดแย้ง", {"A": "ต้องตามด้วยประโยค", "C": "ต้องตามด้วยประโยค", "D": "ต้องตามด้วยประโยค"}, "คำนาม → in spite of", S),
]
B09_SHEET = """
# B09 เอกสารสรุป: คำเชื่อม บุพบท และ adverb ระดับสูง

## ขั้นที่ 1: ดูหลังช่อง
| หลังช่องเป็น | ใช้ |
|---|---|
| ประโยค (ประธาน + กริยา) | although, even though, provided that, as long as, unless, in case |
| คำนาม / V-ing | despite, in spite of, notwithstanding, prior to, following, upon |
| คอมม่า (ต้นประโยค) หรือหลัง ; | however, nevertheless, consequently, therefore, otherwise, meanwhile |

## ขั้นที่ 2: ดูความหมาย
| ความหมาย | คำ |
|---|---|
| ถ้า (มีเงื่อนไข) | provided that, as long as |
| ถ้าไม่ | unless |
| เผื่อ | in case |
| แม้ว่า / แต่ | although, despite, notwithstanding, nevertheless |
| ดังนั้น | consequently, therefore, as a result |
| มิฉะนั้น | otherwise |
| ก่อน / หลัง / เมื่อ | prior to, following, upon |

## คู่คำเชื่อม
either ... **or** · neither ... **nor** · not only ... **but also** · both ... **and**

## ทริค
ตัวเลือกคำเชื่อมมักมี 2 ตัวที่ความหมายถูกแต่ชนิดผิด (despite vs although) ดูหลังช่องก่อนแปลเสมอ
"""
B09_VIDEO = """
# B09 วิดีโอ: "provided that, notwithstanding, otherwise: คำเชื่อมที่แยกคน 600 กับ 800" (ยาวประมาณ 8 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย ตาราง 2 ขั้น
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 14 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "ตัวเลือก 4 ตัวความหมายคล้ายกัน แต่ใช้ได้แค่ตัวเดียว เพราะสิ่งที่อยู่หลังช่อง" | ตัวเลือก 4 ตัว |
| 0:40–2:30 | ขั้นที่ 1: หลังช่อง | ประโยค / คำนาม / ต้นประโยค | ตาราง |
| 2:30–4:30 | ขั้นที่ 2: ความหมาย (J1–J4) | เงื่อนไข · ขัดแย้ง · ผล · มิฉะนั้น · ก่อน-หลัง | การ์ดความหมาย |
| 4:30–5:20 | คู่คำเชื่อม (J5) | either / neither / not only / both | จับคู่ |
| 5:20–7:30 | สาธิต 3 ข้อ | ทำ P03, P08, P13 | ตัวจับเวลา 20 วินาที |
| 7:30–8:00 | สรุป | "ดูหลังช่องก่อน แล้วค่อยดูความหมาย" | ปุ่ม "เริ่มแบบฝึก" |
"""

# ============================================================ B10 Part 3 three speakers + graphics
B10_RULES = {
    "Z1": "ผู้พูด 3 คน: จำชื่อที่ถูกเรียก (Ken, Linda) และเสียง · คำถามที่ถาม 'the man' เมื่อมีผู้ชาย 2 คน มักระบุชื่อหรือบทบาท",
    "Z2": "Who is the man / woman? → ดูจากสิ่งที่เขาทำหรือพูด (ต้อนรับ ถามใบเสร็จ) ไม่ใช่ชื่อตำแหน่งที่ได้ยิน",
    "Z3": "กราฟิกแบบเปลี่ยนแผน: ได้ยินแผนเดิมก่อน แล้วมีการสลับ / เลื่อน → ตอบหลังเปลี่ยน",
    "Z4": "กราฟิกแบบเปรียบเทียบ / คำนวณ: ได้ยินเงื่อนไข (มากกว่า 140 คน, ไม่เกิน $130, ถูกที่สุดที่เหลือ) แล้วกรองตาราง",
    "Z5": "What does X ask / agree / offer to do? → ฟังประโยค Could you... / I'll... ของคนนั้น",
}
G_VEN = {"type": "table", "title": "Venue Options", "columns": ["Venue", "Capacity", "Price"],
         "rows": [["Garden Hall", "80", "$1,200"], ["Lakeview Room", "120", "$1,800"], ["Sky Terrace", "150", "$2,500"], ["Harbor Suite", "200", "$3,000"]]}
G_DEL = {"type": "schedule", "title": "Delivery Schedule – Week of March 10", "columns": ["Day", "Store"],
         "rows": [["Monday", "Central Plaza"], ["Tuesday", "River Mall"], ["Wednesday", "Park Avenue"], ["Thursday", "Station Square"]]}
G_RATE = {"type": "table", "title": "Room Rates – Hotel Aster", "columns": ["Room type", "Price per night"],
          "rows": [["Standard", "$95"], ["Superior", "$120"], ["Deluxe", "$150"], ["Suite", "$240"]]}
B10_P = [
 ("C01", [("W", "F", "UK"), ("M1", "M", "US"), ("M2", "M", "AU")], [
   ("W", "So, we need a venue for the year-end party. Last year about a hundred people came."),
   ("M1", "This year we have new staff in the Osaka office, so I'd plan for about a hundred and forty."),
   ("M2", "Then the two smaller rooms are out. I'd go with the cheaper of the remaining two."),
   ("W", "Agreed. Ken, could you call them today to check whether December twentieth is available?"),
   ("M1", "Sure, I'll do that after lunch.")], G_VEN, [
  ("B", 5, "Z1", "Why does Ken expect more guests this year?", ["The party will be longer", "The company has new staff", "Clients will be invited", "Families can attend"], "new staff in the Osaka office",
   {"A": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "Ken = ผู้ชายที่ถูกเรียกชื่อ และเป็นคนพูดเรื่องจำนวนคน", S, "reason"),
  ("C", 7, "Z4", "Look at the graphic. Which venue will the speakers most likely choose?", ["Garden Hall", "Lakeview Room", "Sky Terrace", "Harbor Suite"], "ต้องจุ 140 คน เหลือ Sky Terrace กับ Harbor Suite เลือกตัวที่ถูกกว่า = Sky Terrace",
   {"A": "จุแค่ 80", "B": "จุแค่ 120", "D": "แพงกว่า"}, "กรอง 2 ขั้น: ความจุ ≥ 140 → ราคาถูกกว่า", N, "graphic"),
  ("A", 5, "Z5", "What does the woman ask Ken to do?", ["Check a date", "Send invitations", "Order food", "Visit the venue"], "check whether December twentieth is available",
   {"B": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "ให้โทร ไม่ใช่ไปดู"}, "ask X to do → Could you...", S, "request")]),
 ("C02", [("M", "M", "CA"), ("W", "F", "US")], [
   ("M", "Hi, I'm here for the two o'clock interview with Ms. Ortega. My name is Jun Ito."),
   ("W", "Welcome, Mr. Ito. Ms. Ortega is running a little late from another meeting. Can I get you some water while you wait?"),
   ("M", "No, thank you. Is there somewhere I can review my notes?"),
   ("W", "Sure, you can use the small meeting room by the window. I'll let you know as soon as she's ready.")], None, [
  ("B", 5, "Z2", "Who most likely is the woman?", ["A job applicant", "A receptionist", "A human resources director", "A taxi driver"], "ต้อนรับผู้มาสัมภาษณ์และพาไปรอ = พนักงานต้อนรับ",
   {"A": "ผู้ชายเป็นผู้สมัคร", "C": "Ms. Ortega น่าจะเป็นผู้สัมภาษณ์", "D": "ไม่เกี่ยว"}, "ดูจากสิ่งที่ทำ (ต้อนรับ ให้รอ) ไม่ใช่ชื่อที่ได้ยิน", N, "speaker_job"),
  ("C", 5, "Z1", "What does the woman say about Ms. Ortega?", ["She has left the office", "She has canceled the interview", "She is in another meeting", "She will call Mr. Ito later"], "running a little late from another meeting",
   {"A": "ยังอยู่ในออฟฟิศ", "B": "แค่ช้า", "D": "ผู้หญิงจะเป็นคนแจ้ง"}, "running late from another meeting = still in a meeting", S, "detail"),
  ("D", 6, "Z5", "Where will the man wait?", ["In the lobby", "In Ms. Ortega's office", "At a café", "In a meeting room"], "use the small meeting room by the window",
   {"A": "ไม่ได้กล่าวถึง", "B": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง"}, "ประโยคสุดท้ายบอกที่รอ", S, "detail")]),
 ("C03", [("M1", "M", "UK"), ("W", "F", "AU"), ("M2", "M", "US")], [
   ("M1", "Linda, the River Mall store just called. They're closed on Tuesday for renovation."),
   ("W", "Then we'll have to move their delivery. What about switching with the Thursday store?"),
   ("M2", "That won't work. Station Square needs its stock before the weekend sale. But Park Avenue told me they have plenty of stock, so they could wait."),
   ("W", "OK, then River Mall gets Park Avenue's day, and Park Avenue moves to Tuesday. I'll update the drivers.")], G_DEL, [
  ("A", 5, "Z1", "What problem is mentioned?", ["A store will be closed", "A truck has broken down", "A shipment was lost", "A driver is sick"], "closed on Tuesday for renovation",
   {"B": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "ปัญหาอยู่ในประโยคแรก", S, "problem"),
  ("C", 7, "Z3", "Look at the graphic. On which day will River Mall now receive its delivery?", ["Monday", "Tuesday", "Wednesday", "Thursday"], "River Mall ได้วันของ Park Avenue = วันพุธ",
   {"A": "Central Plaza", "B": "วันเดิมที่ปิด", "D": "Station Square ไม่สลับ"}, "แผนเดิม → ข้อเสนอที่ถูกปฏิเสธ → แผนสุดท้าย (ตอบแผนสุดท้าย)", N, "graphic"),
  ("D", 6, "Z1", "Why can't Station Square's delivery be changed?", ["It is closed for renovation", "It has plenty of stock", "It is too far away", "It is having a sale soon"], "needs its stock before the weekend sale",
   {"A": "River Mall ปิด", "B": "Park Avenue มีสต็อกพอ", "C": "ไม่ได้กล่าวถึง"}, "ระวังข้อมูลของร้านอื่นในตัวเลือก", N, "reason")]),
 ("C04", [("W1", "F", "US"), ("M", "M", "UK"), ("W2", "F", "CA")], [
   ("W1", "Have you two tried the new expense app yet?"),
   ("M", "I have. Submitting receipts is much faster now. You just take a photo."),
   ("W2", "I haven't. I'm still using the old paper forms. Is there a guide somewhere?"),
   ("W1", "There's a short training session on Thursday at four. I'll send you the link."),
   ("W2", "Perfect. Thursday works for me.")], None, [
  ("A", 5, "Z1", "What are the speakers mainly discussing?", ["A new expense app", "A travel policy", "A photography class", "A budget meeting"], "the new expense app",
   {"B": "ไม่ได้กล่าวถึง", "C": "ถ่ายรูปใบเสร็จ ไม่ใช่คลาสถ่ายภาพ", "D": "ไม่ได้กล่าวถึง"}, "หัวข้ออยู่ในประโยคแรก", S, "main_topic"),
  ("B", 6, "Z1", "What does the man say about the app?", ["It is expensive", "It saves time", "It needs an update", "It is hard to install"], "much faster now = ประหยัดเวลา",
   {"A": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "much faster = saves time (paraphrase)", M, "detail"),
  ("D", 6, "Z5", "What will one of the women do?", ["Lead a training session", "Collect paper forms", "Take some photos", "Send a link"], "I'll send you the link",
   {"A": "บอกว่ามีอบรม ไม่ได้บอกว่าจะสอน", "B": "ไม่ได้กล่าวถึง", "C": "ผู้ชายพูดถึงการถ่ายรูป"}, "I'll... = สิ่งที่จะทำ", S, "next_action")]),
]
B10_M = [
 ("C01", [("M", "M", "US"), ("W1", "F", "UK"), ("W2", "F", "AU")], [
   ("M", "I'm booking rooms for the Hanoi trip. Our travel policy allows up to a hundred and thirty dollars a night."),
   ("W1", "The standard rooms don't have a desk, though, and we'll need to work in the evenings."),
   ("W2", "Then let's take the most expensive option that's still within the policy."),
   ("M", "OK. I'll book three of those now.")], G_RATE, [
  ("A", 5, "Z1", "Where are the speakers going?", ["To Hanoi", "To Bangkok", "To a hotel conference", "To a client's office"], "the Hanoi trip", {"B": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "ฟังชื่อสถานที่ในประโยคแรก", S, "detail"),
  ("C", 6, "Z1", "What is the problem with the standard rooms?", ["They are too expensive", "They are fully booked", "They have no desk", "They are far from the office"], "don't have a desk", {"A": "ถูกที่สุด", "B": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "problem → though / but", S, "problem"),
  ("B", 7, "Z4", "Look at the graphic. How much will each room cost per night?", ["$95", "$120", "$150", "$240"], "แพงสุดที่ไม่เกิน $130 = Superior $120",
   {"A": "Standard ไม่มีโต๊ะ", "C": "เกินนโยบาย", "D": "เกินนโยบาย"}, "เงื่อนไข: ≤ $130 + แพงที่สุด → $120", N, "graphic")]),
 ("C02", [("W", "F", "CA"), ("M", "M", "AU")], [
   ("W", "Excuse me, I bought this blender here last week, and it stopped working yesterday."),
   ("M", "I'm sorry to hear that. Do you have your receipt?"),
   ("W", "Yes, here it is. I'd like a replacement, not a refund."),
   ("M", "No problem. We have the same model in stock. I'll bring one from the back.")], None, [
  ("B", 5, "Z2", "Who most likely is the man?", ["A delivery driver", "A store clerk", "A repair technician", "A factory manager"], "ขอใบเสร็จ มีสินค้าในสต็อก = พนักงานร้าน",
   {"A": "ไม่เกี่ยว", "C": "ไม่ได้ซ่อม", "D": "ไม่เกี่ยว"}, "ถามใบเสร็จ + in stock → store clerk", S, "speaker_job"),
  ("C", 5, "Z5", "What does the woman want?", ["A refund", "A discount", "A replacement", "A repair"], "I'd like a replacement, not a refund", {"A": "ปฏิเสธ refund", "B": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "ระวัง not a refund", N, "detail"),
  ("D", 5, "Z5", "What will the man do next?", ["Call the manufacturer", "Fill out a form", "Repair the blender", "Get a product from the back"], "I'll bring one from the back", {"A": "ไม่ได้กล่าวถึง", "B": "ไม่ได้กล่าวถึง", "C": "เปลี่ยนเครื่องใหม่"}, "I'll... ท้ายบทสนทนา", S, "next_action")]),
 ("C03", [("M1", "M", "UK"), ("W", "F", "US"), ("M2", "M", "CA")], [
   ("M1", "The ads for the new juice are ready, but the bottles won't arrive from the factory until May twelfth."),
   ("W", "So launching on May tenth is impossible. Let's push it back a week."),
   ("M2", "That's fine with me. I'll tell the TV station to move our commercial slots.")], None, [
  ("A", 5, "Z1", "What product are the speakers launching?", ["A new juice", "A TV show", "A water bottle", "A cooking app"], "the ads for the new juice", {"B": "สถานีทีวีเป็นช่องทางโฆษณา", "C": "ขวดเป็นบรรจุภัณฑ์", "D": "ไม่ได้กล่าวถึง"}, "สินค้าอยู่ในประโยคแรก", S, "detail"),
  ("C", 7, "Z3", "When will the product most likely be launched?", ["May 10", "May 12", "May 17", "May 24"], "เลื่อนจาก 10 พ.ค. ไปหนึ่งสัปดาห์ = 17 พ.ค.",
   {"A": "วันเดิม", "B": "วันที่ขวดมาถึง", "D": "เลื่อน 2 สัปดาห์"}, "push back a week จากวันเดิม → +7 วัน", N, "inference"),
  ("D", 6, "Z5", "What will one of the men do?", ["Visit the factory", "Design new bottles", "Cancel the ads", "Contact a TV station"], "I'll tell the TV station", {"A": "ไม่ได้กล่าวถึง", "B": "ไม่ได้กล่าวถึง", "C": "แค่เลื่อน"}, "I'll tell = contact", M, "next_action")]),
]
B10_SHEET = """
# B10 เอกสารสรุป: Part 3 ผู้พูด 3 คนและกราฟิกที่ยากขึ้น

## ผู้พูด 3 คน (Z1)
- ฟังชื่อที่ถูกเรียก (Ken, Linda) และจับเสียงว่าใครพูดอะไร
- ถ้ามีผู้ชาย 2 คน คำถามมักใช้ชื่อหรือบทบาท (Why does Ken... / What will one of the men do?)
- ข้อมูลของคนหนึ่ง (ร้านที่ปิด) มักถูกนำมาเป็นตัวลวงของอีกคน (ร้านที่มีเซล)

## Who is the man / woman? (Z2)
ดูจาก**สิ่งที่ทำ**: ต้อนรับ ให้รอ → receptionist · ถามใบเสร็จ มีของในสต็อก → store clerk

## กราฟิก 2 แบบที่ยากขึ้น
| แบบ | ได้ยิน | วิธี |
|---|---|---|
| เปลี่ยนแผน (Z3) | switch / instead / push back / moves to | ตอบ**แผนสุดท้าย** ไม่ใช่ข้อเสนอแรก |
| เปรียบเทียบ / คำนวณ (Z4) | about 140 people · up to $130 · cheaper of the remaining | กรองตารางทีละเงื่อนไข |

## ทริค
ข้อกราฟิกที่มีเงื่อนไข 2 ชั้น ให้จดตัวเลขลงกระดาษ (140 / ≤130) ทันทีที่ได้ยิน
"""
B10_VIDEO = """
# B10 วิดีโอ: "3 คนพูด 1 ตาราง: ตอบแผนสุดท้าย" (ยาวประมาณ 9 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย ไอคอนผู้พูด 3 สี ตารางกราฟิกเคลื่อนไหว
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 4 บทสนทนา

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "ผู้พูด 3 คน ทุกคนเสนอความคิด คำตอบคือความคิดที่ทุกคนตกลงกันสุดท้าย" | ไอคอน 3 สี |
| 0:40–2:20 | จับผู้พูด (Z1–Z2) | ชื่อที่ถูกเรียก · ดูจากสิ่งที่ทำ | ป้ายชื่อ |
| 2:20–4:00 | กราฟิกเปลี่ยนแผน (Z3) | แผนเดิม → ข้อเสนอที่ถูกปฏิเสธ → แผนสุดท้าย | ตารางจัดส่ง |
| 4:00–5:20 | กราฟิกเปรียบเทียบ (Z4) | กรอง 2 ชั้น จดตัวเลข | ตารางสถานที่ |
| 5:20–8:20 | สาธิต 2 บทสนทนา | C01 และ C03 | transcript |
| 8:20–9:00 | สรุป | "จับชื่อ จดตัวเลข ตอบแผนสุดท้าย" | ปุ่ม "เริ่มแบบฝึก" |
"""

if __name__ == "__main__":
    write(ROOT, "B09", 5, B09_SHEET, B09_VIDEO, B09_RULES, p5("BST-B09-P", "business_general", B09_P), p5("BST-B09-M", "business_general", B09_M))
    write(ROOT, "B10", 3, B10_SHEET, B10_VIDEO, B10_RULES, p3("BST-B10-P", "office_daily", B10_P), p3("BST-B10-M", "office_daily", B10_M))
