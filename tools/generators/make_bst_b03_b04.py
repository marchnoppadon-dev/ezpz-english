"""TOEIC Booster B03 (B2 grammar), B04 (Part 3 inference). Usage: python -X utf8 <this> <repo root>"""
import sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from bt_common import p5, p3, write

ROOT = sys.argv[1]
S, N, M, T = "solve", "narrow", "meaning", "strategy"

B03_RULES = {
    "G1": "participle ขยายคำนาม: V-ing = ทำเอง (the woman standing, passengers waiting) · V3 = ถูกกระทำ (documents attached, orders received) · adjective -ing / -ed (a surprising increase)",
    "G2": "ประโยคย่อ: Once / If / When / While / Unless + V3 หรือ V-ing (Once approved, ... · While inspecting, ... · Unless otherwise noted)",
    "G3": "subjunctive: request / recommend / suggest / insist / require that + ประธาน + V1 (ไม่เติม s) · It is essential / important that + be V3",
    "G4": "whoever = คนไหนก็ตามที่ (ประธาน) · whichever + คำนาม = อันไหนก็ได้ · whose + คำนาม = ของคนนั้น",
    "G5": "get / be used to + V-ing · look forward to + V-ing · would rather + V1",
}
B03_P = [
 ("A", 5, "G1", "Please review the documents ______ to this e-mail.", ["attached", "attaching", "attach", "attaches"], "เอกสารถูกแนบ → V3 ขยายคำนาม",
  {"B": "V-ing = เอกสารแนบเอง ความหมายผิด", "C": "กริยา V1 วางตรงนี้ไม่ได้", "D": "กริยาผัน ประโยคมีกริยาแท้ review แล้ว"}, "คำนาม + ___ + to / by → V3 (attached, enclosed)", S),
 ("B", 5, "G1", "The woman ______ next to the window is our new director.", ["stands", "standing", "stood", "to stand"], "ผู้หญิงยืนเอง → V-ing ขยายคำนาม (กริยาแท้คือ is)",
  {"A": "ประโยคจะมีกริยาแท้ 2 ตัว", "C": "ประโยคจะมีกริยาแท้ 2 ตัว", "D": "to stand = เพื่อยืน ความหมายผิด"}, "มีกริยาแท้แล้ว (is) → ช่องเป็น V-ing / V3 ขยายคำนาม", S),
 ("C", 6, "G2", "Once ______, the new budget will be sent to all department heads.", ["approve", "approving", "approved", "approval"], "งบถูกอนุมัติ → Once + V3",
  {"A": "V1 ไม่มีประธาน", "B": "V-ing = งบอนุมัติเอง ความหมายผิด", "D": "คำนาม ต้องเป็น Once the approval is given"}, "Once / If / When + ___ , ประธาน... → ถ้าประธานถูกกระทำ ใช้ V3", N),
 ("D", 6, "G3", "The manager requested that every employee ______ the safety training by Friday.", ["completes", "completed", "will complete", "complete"], "requested that + ประธาน + V1 (subjunctive)",
  {"A": "ห้ามเติม s หลัง request that", "B": "ห้ามใช้อดีต", "C": "ห้ามใช้ will"}, "request / recommend / insist that → V1 เสมอ แม้ประธานเอกพจน์", S),
 ("A", 6, "G4", "______ wins the design contest will receive a cash prize of $500.", ["Whoever", "Whatever", "Who", "Whom"], "คนไหนก็ตามที่ชนะ → Whoever (เป็นประธานของ wins และ will receive)",
  {"B": "ใช้กับสิ่งของ", "C": "Who ขึ้นต้นประโยคแบบนี้ไม่ได้ ต้องเป็น Anyone who", "D": "ใช้เป็นกรรม"}, "___ + กริยา ... + กริยา → Whoever", S),
 ("B", 6, "G5", "New employees will soon get used to ______ the internal software.", ["use", "using", "used", "uses"], "get used to + V-ing",
  {"A": "to ตรงนี้เป็นบุพบท ต้องตามด้วย V-ing", "C": "ผิดรูป", "D": "ผิดรูป"}, "get / be used to + V-ing · used to + V1 = เคย", S),
 ("C", 6, "G1", "All orders ______ after 3 p.m. will be shipped the next day.", ["receive", "receiving", "received", "receives"], "คำสั่งซื้อถูกรับ → V3",
  {"A": "V1 ไม่ได้ขยายคำนาม", "B": "V-ing = คำสั่งซื้อรับเอง", "D": "ประโยคมีกริยาแท้ will be shipped แล้ว"}, "สิ่งของ + ___ → ส่วนใหญ่ V3 (ถูกกระทำ)", S),
 ("D", 7, "G2", "While ______ the warehouse, the inspectors found several safety issues.", ["inspect", "inspected", "inspection", "inspecting"], "ผู้ตรวจตรวจเอง → While + V-ing",
  {"A": "V1 ไม่มีประธาน", "B": "V3 = ถูกตรวจ แต่ inspectors เป็นผู้ตรวจ", "C": "คำนามต้องมี the: While on inspection"}, "ประธานหลัก (inspectors) ทำเอง → V-ing", N),
 ("A", 7, "G3", "It is essential that the contract ______ by both parties before the project begins.", ["be signed", "is signed", "signs", "will sign"], "It is essential that + subjunctive (be V3)",
  {"B": "หลัง essential that ใช้ be ไม่ผัน", "C": "สัญญาเซ็นเองไม่ได้", "D": "ห้ามใช้ will และความหมายผิด"}, "It is essential / important / necessary that → be V3 / V1", S),
 ("B", 7, "G4", "Customers can choose ______ payment method is most convenient for them.", ["whoever", "whichever", "whom", "whose"], "เลือกวิธีไหนก็ได้ + คำนาม → whichever",
  {"A": "ใช้กับคน", "C": "ใช้กับคนในตำแหน่งกรรม", "D": "whose = ของใคร ความหมายผิด"}, "___ + คำนามสิ่งของ (method) → whichever", N),
 ("C", 7, "G1", "The company announced a ______ increase in sales for the third quarter.", ["surprised", "surprise", "surprising", "surprisingly"], "ยอดขายที่ทำให้แปลกใจ → -ing adjective",
  {"A": "-ed = คนรู้สึก", "B": "คำนาม", "D": "adverb ขยายคำนามไม่ได้"}, "สิ่งที่ทำให้รู้สึก → -ing · คนที่รู้สึก → -ed", S),
 ("D", 7, "G5", "We look forward to ______ with you on future projects.", ["work", "worked", "works", "working"], "look forward to + V-ing", {"A": "to เป็นบุพบท", "B": "ผิดรูป", "C": "ผิดรูป"}, "look forward to + V-ing (ท้ายอีเมลธุรกิจ)", S),
 ("A", 7, "G2", "Unless otherwise ______, all meetings will be held in Conference Room B.", ["noted", "noting", "note", "notes"], "Unless otherwise noted = เว้นแต่จะแจ้งเป็นอย่างอื่น",
  {"B": "ต้องเป็นรูปถูกกระทำ", "C": "V1 ไม่มีประธาน", "D": "ไม่มีประธาน"}, "จำวลี: unless otherwise noted / stated / specified", S),
 ("B", 7, "G3", "The consultant recommended that the firm ______ its marketing budget.", ["increases", "increase", "increased", "increasing"], "recommend that + V1", {"A": "ห้ามเติม s", "C": "ห้ามใช้อดีต", "D": "ต้องมีกริยาแท้"}, "recommend that → V1", S),
]
B03_M = [
 ("C", 5, "G1", "The new policy ______ last month has reduced costs.", ["introduce", "introducing", "introduced", "introduces"], "นโยบายถูกนำมาใช้ → V3", {"A": "V1", "B": "V-ing = นโยบายทำเอง", "D": "กริยาแท้ซ้อน"}, "สิ่งของ + ___ + เวลา → V3", S),
 ("A", 6, "G2", "If ______, the system will restart automatically.", ["needed", "needing", "need", "needs"], "If needed = ถ้าจำเป็น", {"B": "รูปผิด", "C": "ไม่มีประธาน", "D": "ไม่มีประธาน"}, "If needed / If necessary", S),
 ("D", 6, "G3", "Ms. Lee insisted that the report ______ before the meeting.", ["is revised", "was revised", "revises", "be revised"], "insist that + be V3", {"A": "ต้องใช้ be ไม่ผัน", "B": "ห้ามใช้อดีต", "C": "รายงานแก้เองไม่ได้"}, "insist that → be V3 / V1", S),
 ("B", 6, "G4", "Please contact ______ is on duty at the front desk.", ["whatever", "whoever", "whom", "whose"], "ใครก็ตามที่เข้าเวร → whoever", {"A": "ใช้กับสิ่งของ", "C": "ไม่ใช่ประธาน", "D": "ต้องตามด้วยคำนาม"}, "___ + is → whoever", S),
 ("A", 7, "G5", "Mr. Kato would rather ______ by train than by plane.", ["travel", "traveling", "to travel", "traveled"], "would rather + V1", {"B": "ไม่ใช้ V-ing", "C": "ไม่มี to", "D": "ไม่ใช้ V2"}, "would rather + V1 + than", S),
 ("C", 7, "G1", "Passengers ______ for Flight 207 should proceed to Gate 12.", ["wait", "waited", "waiting", "waits"], "ผู้โดยสารรอเอง → V-ing", {"A": "กริยาแท้ซ้อน", "B": "V3 = ถูกรอ", "D": "กริยาแท้ซ้อน"}, "คน + ___ (ทำเอง) → V-ing", S),
 ("D", 7, "G2", "When ______ a complaint, staff should remain polite and calm.", ["handled", "handle", "handles", "handling"], "พนักงานจัดการเอง → When + V-ing", {"A": "V3 = ถูกจัดการ", "B": "ไม่มีประธาน", "C": "ไม่มีประธาน"}, "ประธานหลัก (staff) ทำเอง → V-ing", N),
 ("B", 7, "G4", "The award goes to the employee ______ ideas saved the most money.", ["who", "whose", "whom", "which"], "ไอเดียของพนักงาน → whose + คำนาม", {"A": "ต้องตามด้วยกริยา", "C": "ใช้เป็นกรรม", "D": "ใช้กับสิ่งของ"}, "___ + คำนาม (ideas) → whose", S),
]
B03_SHEET = """
# B03 เอกสารสรุป: Part 5 ระดับ B2

| เรื่อง | รูป | ตัวอย่าง |
|---|---|---|
| participle (G1) | คำนาม + V-ing (ทำเอง) / V3 (ถูกกระทำ) | the woman **standing** · documents **attached** · orders **received** |
| -ing / -ed adjective (G1) | สิ่งที่ทำให้รู้สึก -ing · คนรู้สึก -ed | a **surprising** increase · **surprised** staff |
| ประโยคย่อ (G2) | Once / If / When / While + V3 / V-ing | **Once approved**, ... · **While inspecting**, ... · **Unless otherwise noted** |
| subjunctive (G3) | request / recommend / insist that + V1 · It is essential that + be V3 | requested that every employee **complete** · that the contract **be signed** |
| whoever / whichever / whose (G4) | | **Whoever** wins... · **whichever** method... · the employee **whose** ideas... |
| to + V-ing (G5) | get used to / look forward to + V-ing · would rather + V1 | look forward to **working** |

## วิธีเลือก V-ing / V3 ใน 5 วินาที
1. ประโยคมีกริยาแท้แล้วหรือยัง? ถ้ามี ช่องว่างคือส่วนขยาย
2. คำนามข้างหน้า "ทำเอง" → V-ing · "ถูกทำ" → V3
3. ประโยคย่อหน้าคอมม่า: ดูประธานหลังคอมม่า แล้วถามคำถามเดียวกัน

## กับดัก subjunctive
*The manager requested that every employee **completes**...* ✗ → **complete** (ห้ามเติม s ห้าม will ห้ามอดีต)
"""
B03_VIDEO = """
# B03 วิดีโอ: "V-ing หรือ V3? และ that + V1 ที่คนระดับ 600 พลาด" (ยาวประมาณ 9 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย กระดานแยกส่วนประโยค
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 14 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "documents attached หรือ attaching? ข้อนี้ออกเกือบทุกชุด" | ตัวเลือก 4 ตัว |
| 0:40–2:40 | participle (G1) | หากริยาแท้ก่อน · ทำเอง / ถูกทำ · -ing / -ed adjective | ลูกศรชี้คำนาม |
| 2:40–4:00 | ประโยคย่อ (G2) | Once approved / While inspecting / Unless otherwise noted | ประโยคเต็ม → ประโยคย่อ |
| 4:00–5:20 | subjunctive (G3) | request / recommend / insist that + V1 · It is essential that be V3 | การ์ดห้ามเติม s |
| 5:20–6:20 | whoever / whichever / whose (G4–G5) | ดูหลังช่อง: กริยา / คำนามสิ่งของ / คำนามที่เป็นเจ้าของ | ตาราง |
| 6:20–8:20 | สาธิต 3 ข้อ | ทำ P03, P08, P10 | ตัวจับเวลา 20 วินาที |
| 8:20–9:00 | สรุป | "หากริยาแท้ก่อน แล้วถามว่าทำเองหรือถูกทำ" | ปุ่ม "เริ่มแบบฝึก" |
"""

# ============================================================ B04 Part 3 inference
B04_RULES = {
    "F1": "Why does the man say \"...\"? / What does she mean when she says...? → ฟังประโยคก่อนและหลังคำพูดนั้น ความหมายจริงมักเป็นเหตุผล การปฏิเสธ หรือการยอมรับแบบอ้อม",
    "F2": "What does the woman imply / suggest? → ไม่มีคำตอบตรง ๆ ต้องรวมข้อมูล 2 ประโยค",
    "F3": "What will the speakers probably do next? / What will the man do? → ฟัง 1–2 ประโยคสุดท้าย (I'll... / Let's...)",
    "F4": "Who is the man? / Where are the speakers? / What is the conversation about? → ฟังคำศัพท์เฉพาะงานใน 2 ประโยคแรก",
    "F5": "paraphrase: ตัวเลือกที่ถูกใช้คำอื่น (at no extra charge = free · two times = twice) ตัวเลือกที่ใช้คำเดียวกับที่ได้ยินมักเป็นตัวลวง",
    "F6": "ข้อกราฟิก: ได้ยินข้อมูลคอลัมน์หนึ่ง แต่คำตอบอยู่อีกคอลัมน์ (ได้ยินชื่อวิชา → ตอบเวลา)",
}
G_WS = {"type": "schedule", "title": "Workshop Schedule – Room 4", "columns": ["Time", "Session"],
        "rows": [["9:00", "Digital Marketing"], ["10:30", "Customer Service"], ["1:00", "Data Security"], ["2:30", "Team Leadership"]]}
G_TR = {"type": "timetable", "title": "Bangkok – Hua Hin Trains", "columns": ["Departs", "Arrives"],
        "rows": [["7:10", "10:55"], ["8:30", "12:15"], ["9:45", "13:20"], ["11:05", "14:50"]]}
B04_P = [
 ("C01", [("W", "F", "US"), ("M", "M", "UK")], [
   ("W", "Hi Raj, the movers are coming on Saturday to pack up the second floor. Have you labeled your boxes yet?"),
   ("M", "Not yet. I've been on calls with the Singapore office all week."),
   ("W", "Well, the movers won't take anything that isn't labeled. And we're running low on stickers."),
   ("M", "I'll stay late tonight, then. Could you leave a few stickers on my desk?"),
   ("W", "Sure. I'll also send you the floor plan, so you know which room your boxes should go to.")], None, [
  ("A", 5, "F4", "What is the conversation mainly about?", ["An office move", "A sales meeting", "A delivery problem", "A job interview"], "movers, pack up, boxes = ย้ายออฟฟิศ",
   {"B": "ไม่ได้พูดถึงการขาย", "C": "ไม่มีปัญหาการส่งของ", "D": "ไม่ได้สัมภาษณ์งาน"}, "หัวข้อหลักอยู่ใน 1–2 ประโยคแรก (movers, pack up)", S, "main_topic"),
  ("B", 6, "F1", "Why does the man say, \"I've been on calls with the Singapore office all week\"?", ["To suggest a meeting time", "To explain why he hasn't finished a task", "To ask for a business trip", "To complain about a client"],
   "ตอบคำถามว่าติดป้ายกล่องหรือยัง: Not yet + เหตุผลว่ายุ่งทั้งสัปดาห์",
   {"A": "ไม่ได้เสนอเวลา", "C": "ไม่ได้ขอไปสิงคโปร์", "D": "ไม่ได้บ่นลูกค้า"}, "ประโยคที่ถามมักตามหลัง Not yet / No → เป็นการให้เหตุผล", N, "implication"),
  ("C", 6, "F3", "What will the woman send the man?", ["A list of movers", "Some packing boxes", "A floor plan", "A new schedule"], "I'll also send you the floor plan",
   {"A": "พูดถึง movers แต่ไม่ได้ส่งรายชื่อ", "B": "ให้สติกเกอร์ ไม่ใช่กล่อง", "D": "ไม่ได้กล่าวถึง"}, "What will X do / send → ฟัง I'll... ของคนนั้นท้ายบทสนทนา", S, "next_action")]),
 ("C02", [("M", "M", "AU"), ("W", "F", "UK")], [
   ("M", "Good evening. I have a reservation under Daniel Moss. Three nights."),
   ("W", "Welcome, Mr. Moss. I see you requested a room with a city view. Unfortunately, those are all taken tonight because of the trade fair."),
   ("M", "Oh. Well, I'll be working most of the time anyway."),
   ("W", "Thank you for understanding. We can move you to a city-view room tomorrow, and breakfast is included at no extra charge."),
   ("M", "That's very kind. What time does breakfast start?"),
   ("W", "At six thirty, in the restaurant on the ground floor.")], None, [
  ("D", 5, "F4", "Where most likely are the speakers?", ["At a trade fair", "At an airport", "At a restaurant", "At a hotel"], "reservation, three nights, room = โรงแรม",
   {"A": "งานแสดงสินค้าเป็นเหตุผลที่ห้องเต็ม", "B": "ไม่ได้กล่าวถึง", "C": "ร้านอาหารเป็นที่กินมื้อเช้า"}, "ศัพท์เฉพาะสถานที่ (reservation, nights, room) บอกสถานที่", S, "location"),
  ("B", 6, "F1", "What does the man mean when he says, \"I'll be working most of the time anyway\"?", ["He is unhappy with his job", "He does not mind the change", "He wants a quieter room", "He needs a desk in the room"],
   "ไม่ได้ห้องวิวเมืองก็ไม่เป็นไร เพราะส่วนใหญ่ทำงานอยู่ดี และพนักงานตอบ Thank you for understanding",
   {"A": "ไม่ได้บ่นงาน", "C": "ไม่ได้ขอห้องเงียบ", "D": "ไม่ได้ขอโต๊ะ"}, "ประโยคถัดไปของอีกคน (Thank you for understanding) ยืนยันความหมาย = ยอมรับ", N, "implication"),
  ("D", 6, "F5", "What does the woman offer the man?", ["A late checkout", "A discount on his room", "A ticket to the trade fair", "Free breakfast"], "breakfast is included at no extra charge = อาหารเช้าฟรี",
   {"A": "ไม่ได้กล่าวถึง", "B": "ไม่ได้ลดราคาห้อง", "C": "งานแสดงสินค้าถูกพูดถึงแต่ไม่ได้ให้ตั๋ว"}, "at no extra charge = free (paraphrase)", M, "detail")]),
 ("C03", [("W", "F", "CA"), ("M", "M", "US")], [
   ("W", "Kevin, did you see the numbers from the online ad campaign? We had twice as many website visits as last quarter."),
   ("M", "That's great. But did sales go up as well?"),
   ("W", "Only slightly. People are visiting, but they're leaving before they buy anything."),
   ("M", "Hmm. Maybe the checkout page is the problem. The last time I ordered something on our site, it took me five steps."),
   ("W", "Good point. I'll ask the web team to test a shorter version next week.")], None, [
  ("A", 5, "F4", "What are the speakers discussing?", ["The results of an advertising campaign", "A new product design", "A hiring plan", "Problems with a delivery"], "numbers from the online ad campaign",
   {"B": "ไม่ได้ออกแบบสินค้า", "C": "ไม่ได้จ้างคน", "D": "ไม่ได้พูดถึงการส่งของ"}, "ad campaign = advertising campaign", S, "main_topic"),
  ("C", 7, "F2", "What does the man suggest about the checkout page?", ["It looks old-fashioned", "It is too slow to load", "It has too many steps", "It is not secure"], "it took me five steps = ขั้นตอนเยอะเกินไป",
   {"A": "ไม่ได้พูดถึงหน้าตา", "B": "ไม่ได้พูดถึงความเร็ว", "D": "ไม่ได้พูดถึงความปลอดภัย"}, "suggest = บอกเป็นนัย ต้องแปลงข้อมูล (five steps → too many steps)", N, "inference"),
  ("D", 6, "F3", "What will the woman do next week?", ["Hire a designer", "Meet with the sales team", "Increase the ad budget", "Have a simpler page tested"], "ask the web team to test a shorter version = ให้ทดสอบหน้าที่สั้นลง",
   {"A": "ไม่ได้จ้าง", "B": "ไม่ได้นัดทีมขาย", "C": "ไม่ได้เพิ่มงบ"}, "shorter version = simpler page · ask someone to test = have it tested", M, "next_action")]),
 ("C04", [("M", "M", "US"), ("W", "F", "AU")], [
   ("M", "Hi Anna, are you going to the workshops in Room 4 tomorrow?"),
   ("W", "I signed up for the customer service one, but my flight from Osaka doesn't land until eleven."),
   ("M", "Then you'll miss it. Why don't you go to the session right after lunch instead? It's about protecting company data, and our department needs someone to attend anyway."),
   ("W", "Good idea. I'll change my registration tonight.")], G_WS, [
  ("A", 5, "F2", "What problem does the woman mention?", ["Her flight arrives late", "Her room is too small", "She lost her registration", "She has to work late"], "flight doesn't land until eleven",
   {"B": "Room 4 คือห้องเวิร์กช็อป", "C": "จะเปลี่ยนการลงทะเบียน ไม่ได้ทำหาย", "D": "ไม่ได้กล่าวถึง"}, "problem → ฟัง but... หลังประโยคแรกของคนนั้น", S, "problem"),
  ("C", 7, "F6", "Look at the graphic. What time will the woman most likely attend a session?", ["9:00", "10:30", "1:00", "2:30"], "หลังพักเที่ยง เรื่องปกป้องข้อมูล = Data Security เวลา 1:00",
   {"A": "Digital Marketing", "B": "Customer Service ที่เธอจะพลาด", "D": "Team Leadership"}, "ได้ยินชื่อหัวข้อ (protecting data) → ตอบเวลาจากอีกคอลัมน์", N, "graphic"),
  ("B", 6, "F3", "What will the woman do tonight?", ["Book a new flight", "Change her registration", "Call the speaker", "Prepare a presentation"], "I'll change my registration tonight",
   {"A": "ไม่ได้เปลี่ยนเที่ยวบิน", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "tonight / tomorrow ในคำถาม → ประโยค I'll... ที่มีคำนั้น", S, "next_action")]),
]
B04_M = [
 ("C01", [("W", "F", "UK"), ("M", "M", "US")], [
   ("W", "Tom, my laptop keeps freezing whenever I open the sales database."),
   ("M", "You're the third person today. We installed an update last night, and I think that's what's causing it."),
   ("W", "I have a client presentation at two. I really need those figures."),
   ("M", "I can lend you a spare laptop until we fix it. It already has the database installed.")], None, [
  ("B", 5, "F4", "Who most likely is the man?", ["A sales manager", "An IT technician", "A client", "A trainer"], "ติดตั้งอัปเดตและจะซ่อม = ฝ่ายไอที",
   {"A": "ผู้หญิงใช้ฐานข้อมูลการขาย", "C": "ลูกค้าคือคนที่ฟังพรีเซนต์", "D": "ไม่ได้กล่าวถึง"}, "installed an update / fix it → IT", S, "speaker_job"),
  ("A", 6, "F1", "Why does the man say, \"You're the third person today\"?", ["To show the problem is common", "To complain about his workload", "To ask her to wait in line", "To praise her for reporting it"], "มีคนเจอแล้ว 3 คน และเขารู้สาเหตุ = ปัญหาเกิดกับหลายคน",
   {"B": "ไม่ได้บ่น", "C": "เขาเสนอช่วยทันที ไม่ได้ให้รอ", "D": "ไม่ได้ชม"}, "ประโยคต่อมาอธิบายสาเหตุ → ปัญหาเกิดกับทุกคน", N, "implication"),
  ("C", 6, "F3", "What will the man probably do next?", ["Cancel the presentation", "Install another update", "Lend the woman a laptop", "Call the client"], "I can lend you a spare laptop",
   {"A": "ไม่ได้ยกเลิก", "B": "อัปเดตคือสาเหตุ", "D": "ไม่ได้กล่าวถึง"}, "ประโยคสุดท้าย → สิ่งที่จะทำต่อ", S, "next_action")]),
 ("C02", [("M", "M", "CA"), ("W", "F", "US")], [
   ("M", "Hi, this is Leo from Brightline Events. I'm calling about the lunch order for Friday's seminar."),
   ("W", "Yes, Mr. Grant. We have you down for forty sandwiches and salads."),
   ("M", "Actually, registration closed yesterday, and we have fifty-five people now."),
   ("W", "No problem, but we'll need the final number by Wednesday noon to prepare everything."),
   ("M", "Understood. I'll e-mail it to you this afternoon.")], None, [
  ("C", 5, "F4", "Why is the man calling?", ["To cancel an order", "To book a venue", "To update an order", "To complain about food"], "สั่งไว้ 40 แต่ตอนนี้มี 55 คน = แก้คำสั่งซื้อ",
   {"A": "ไม่ได้ยกเลิก", "B": "ไม่ได้จองสถานที่", "D": "ไม่ได้บ่นอาหาร"}, "Why is X calling → ประโยค I'm calling about... + ประโยคถัดไป", N, "purpose"),
  ("B", 6, "F2", "What does the man imply about the seminar?", ["It has been moved", "More people will attend than expected", "It will start late", "It needs a new speaker"], "จาก 40 เป็น 55 คน = คนมากกว่าที่คาด",
   {"A": "ไม่ได้ย้าย", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "imply → รวมตัวเลข 2 ตัวที่ได้ยิน", N, "inference"),
  ("D", 6, "F3", "What does the man say he will do this afternoon?", ["Visit the restaurant", "Pay a deposit", "Close registration", "Send an e-mail"], "I'll e-mail it to you this afternoon",
   {"A": "ไม่ได้กล่าวถึง", "B": "ไม่ได้กล่าวถึง", "C": "ปิดไปแล้วเมื่อวาน"}, "this afternoon → ฟังประโยคที่มีคำนี้", S, "next_action")]),
 ("C03", [("W", "F", "AU"), ("M", "M", "UK")], [
   ("W", "We need to be in Hua Hin by one o'clock for the hotel inspection."),
   ("M", "The seven-ten train is too early for me. I have to drop my son at school at seven thirty."),
   ("W", "Then let's take the next one after that. It still gets us there before one."),
   ("M", "Great. I'll buy the tickets online now.")], G_TR, [
  ("A", 5, "F4", "Why are the speakers going to Hua Hin?", ["To inspect a hotel", "To meet a client", "To attend a wedding", "To visit the man's son"], "for the hotel inspection",
   {"B": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "ลูกชายไปโรงเรียน"}, "Why going → ฟัง for... ในประโยคแรก", S, "purpose"),
  ("B", 7, "F6", "Look at the graphic. What time will the speakers' train arrive?", ["10:55", "12:15", "13:20", "14:50"], "ขบวนถัดจาก 7:10 คือ 8:30 ถึง 12:15",
   {"A": "ขบวน 7:10 ที่เช้าเกินไป", "C": "ขบวน 9:45 ไม่ใช่ขบวนถัดไป และถึงหลังบ่ายโมง", "D": "ถึงหลังบ่ายโมง"}, "ได้ยินเวลาออก → ตอบเวลาถึงจากอีกคอลัมน์", N, "graphic"),
  ("D", 6, "F3", "What will the man do next?", ["Call the hotel", "Drop off his son", "Check the weather", "Buy tickets"], "I'll buy the tickets online now",
   {"A": "ไม่ได้กล่าวถึง", "B": "ทำตอนเช้า ไม่ใช่ตอนนี้", "C": "ไม่ได้กล่าวถึง"}, "now → สิ่งที่จะทำต่อ", S, "next_action")]),
]
B04_SHEET = """
# B04 เอกสารสรุป: Part 3 อนุมานและเจตนาผู้พูด

| คำถาม | หาคำตอบที่ไหน | ตัวอย่าง |
|---|---|---|
| Why does the man say "..."? (F1) | ประโยคก่อนหน้า + ปฏิกิริยาของอีกคน | "I've been on calls all week" หลัง Not yet → ให้เหตุผลว่าทำไมยังไม่เสร็จ |
| What does she imply / suggest? (F2) | รวมข้อมูล 2 ส่วน | 40 → 55 คน = คนมากกว่าที่คาด |
| What will they do next? (F3) | 1–2 ประโยคสุดท้าย | I'll change my registration tonight. |
| Who / Where / What about? (F4) | ศัพท์เฉพาะใน 2 ประโยคแรก | reservation, three nights → hotel |
| graphic (F6) | ได้ยินคอลัมน์หนึ่ง ตอบอีกคอลัมน์ | protecting data → 1:00 |

## paraphrase ที่ได้ยินบ่อย (F5)
at no extra charge = free · twice as many = double · a shorter version = a simpler page · land = arrive · spare = extra

## ลำดับการทำ
1. อ่านคำถาม 3 ข้อก่อนเสียงเริ่ม ขีดคำสำคัญ (Why ... say, next, graphic)
2. ข้อ "Why does X say" อ่านประโยคในเครื่องหมายคำพูดก่อน แล้วรอฟังตอนที่มันถูกพูด
3. ตัวเลือกที่ใช้คำตรงกับที่ได้ยินทุกคำ ระวังเป็นตัวลวง
"""
B04_VIDEO = """
# B04 วิดีโอ: "Why does the man say...? ข้อที่ต้องฟังรอบประโยค" (ยาวประมาณ 9 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย เล่นบทสนทนาพร้อมไฮไลต์ประโยคบนจอ
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 4 บทสนทนา

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "ข้อ Why does the man say ไม่ได้ถามความหมายของประโยค แต่ถามว่าพูดไปเพื่ออะไร" | ประโยคในเครื่องหมายคำพูด |
| 0:40–2:40 | เจตนาผู้พูด (F1) | ฟังประโยคก่อนหน้า + ปฏิกิริยาของอีกคน · 4 เจตนาที่ออกบ่อย: ให้เหตุผล ยอมรับ ปฏิเสธ ชี้ปัญหา | แผนภาพ ก่อน-ประโยค-หลัง |
| 2:40–3:50 | อนุมาน (F2, F5) | รวมข้อมูล + paraphrase | การ์ดคำคู่ |
| 3:50–4:50 | ข้อ next และ graphic (F3, F6) | ประโยคสุดท้าย · ได้ยินคอลัมน์หนึ่ง ตอบอีกคอลัมน์ | ตารางเวิร์กช็อป |
| 4:50–8:20 | สาธิต 2 บทสนทนา | เล่น C02 และ C04 ทีละประโยค หยุดคิดออกเสียง | transcript ไฮไลต์ |
| 8:20–9:00 | สรุป | "อ่านคำถามก่อน รอฟังประโยคนั้น ดูปฏิกิริยาของอีกคน" | ปุ่ม "เริ่มแบบฝึก" |
"""

if __name__ == "__main__":
    write(ROOT, "B03", 5, B03_SHEET, B03_VIDEO, B03_RULES, p5("BST-B03-P", "business_general", B03_P), p5("BST-B03-M", "business_general", B03_M))
    write(ROOT, "B04", 3, B04_SHEET, B04_VIDEO, B04_RULES, p3("BST-B04-P", "office_daily", B04_P), p3("BST-B04-M", "office_daily", B04_M))
