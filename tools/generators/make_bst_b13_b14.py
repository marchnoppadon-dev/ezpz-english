"""TOEIC Booster B13 (Part 2 fast, tag / embedded / choice), B14 (Part 7 inference, NOT, chat). Usage: python -X utf8 <this> <repo root>"""
import sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from bt_common import p2, p7, write

ROOT = sys.argv[1]
S, N, M, T = "solve", "narrow", "meaning", "strategy"

B13_RULES = {
    "Q1": "คำถามซ้อน: Do you know / Can you tell me + where / when / who... → ตอบข้อมูลของ Wh- นั้น (ไม่จำเป็นต้องมี Yes)",
    "Q2": "tag question: ..., isn't it? / ..., didn't you? → ตอบเหมือนคำถาม Yes / No ธรรมดา หรือแก้ข้อมูล (No, the deadline was extended.)",
    "Q3": "คำถามให้เลือก A or B → เลือกหนึ่ง / Either is fine / ตัวเลือกที่สาม (It's been moved to Friday.) ห้ามตอบ Yes",
    "Q4": "คำถามปฏิเสธ: Didn't you...? / Haven't...? → ตอบเหมือนไม่มี not (ทำแล้ว = Yes / I did)",
    "Q5": "สำเนียง UK / AU และสำนวน: Shall I...? · Fancy...? (= อยากไหม) · Reckon...? (= คิดว่า) · lovely",
}
B13_P = [
 ("A", 5, "Q1", "Do you know where the staff meeting is?", ["In the main conference room.", "Yes, I met the staff.", "It starts at noon."], "ถามซ้อน where → ตอบสถานที่", {"B": "ซ้ำคำ staff / meet", "C": "ตอบเวลา"}, "Do you know where → ฟังคำ where แล้วหาสถานที่", S, "embedded"),
 ("B", 6, "Q2", "The report is due tomorrow, isn't it?", ["Yes, I reported it.", "No, the deadline was extended to Friday.", "Tomorrow is fine for lunch."], "แก้ข้อมูล: เลื่อนไปวันศุกร์", {"A": "ซ้ำรากคำ report", "C": "ซ้ำคำ tomorrow ผิดเรื่อง"}, "tag question → Yes / No + ข้อมูลที่ตรง", N, "tag"),
 ("C", 6, "Q3", "Would you rather sit near the stage or at the back of the hall?", ["Yes, I would rather.", "The hall is very large.", "Either is fine with me."], "เลือกอะไรก็ได้", {"A": "คำถาม or ห้ามตอบ Yes", "B": "ซ้ำคำ hall"}, "A or B → either / neither / เลือกหนึ่ง", S, "choice"),
 ("A", 6, "Q4", "Didn't you order more paper last week?", ["I did, but it hasn't arrived yet.", "The paper is white.", "No, I'm reading it."], "สั่งแล้วแต่ยังไม่มา", {"B": "ซ้ำคำ paper", "C": "No แต่เหตุผลไม่เกี่ยว"}, "Didn't you → ตอบเหมือน Did you (ทำแล้ว = I did)", N, "negative"),
 ("B", 6, "Q1", "Do you happen to know who's replacing Ms. Diaz?", ["She's in the office.", "They haven't announced it yet.", "Yes, the place is nice."], "ยังไม่ประกาศ = ตอบอ้อม", {"A": "พูดถึง Ms. Diaz ไม่ได้ตอบว่าใครแทน", "C": "เสียงคล้าย replace / place"}, "ถามซ้อน + ตอบอ้อมว่ายังไม่รู้ ถูกได้", N, "embedded"),
 ("C", 6, "Q2", "You've been to the new branch, haven't you?", ["The branch opened in May.", "I'm going there by car.", "Not yet, but I'm going next week."], "ยังไม่เคยไป แต่จะไปสัปดาห์หน้า", {"A": "ซ้ำคำ branch", "B": "ตอบวิธีไป ไม่ได้ตอบว่าเคยไปไหม"}, "tag → ตอบว่าเคย / ไม่เคย", S, "tag"),
 ("A", 7, "Q3", "Should we take a taxi, or is the hotel within walking distance?", ["It's only five minutes on foot.", "We walked yesterday.", "The taxi is yellow."], "เดินแค่ 5 นาที = เลือกเดิน", {"B": "ซ้ำรากคำ walk", "C": "ซ้ำคำ taxi"}, "คำถามเลือกที่ยาว → คำตอบเลือกโดยอ้อม", N, "choice"),
 ("B", 7, "Q4", "Haven't the samples been sent to the client?", ["The client is happy.", "They went out this morning.", "A simple sample."], "ส่งออกไปเมื่อเช้า = ส่งแล้ว", {"A": "ซ้ำคำ client", "C": "เสียงคล้าย samples / simple"}, "went out = were sent (paraphrase)", M, "negative"),
 ("C", 6, "Q5", "Shall I book a table for the team dinner?", ["It's a big table.", "We booked last month.", "That would be lovely, thanks."], "ตอบรับข้อเสนอแบบ UK", {"A": "ซ้ำคำ table", "B": "ซ้ำรากคำ book"}, "Shall I...? = เสนอ → That would be lovely / Yes, please", S, "offer"),
 ("A", 6, "Q1", "Can you tell me how to get to the parking garage?", ["Take the elevator to level B2.", "It's free after six.", "I parked my car."], "บอกทาง", {"B": "ตอบค่าจอด", "C": "ซ้ำรากคำ park"}, "how to get to → บอกทาง", S, "embedded"),
 ("B", 7, "Q2", "The client meeting went well, didn't it?", ["We'll meet at three.", "Better than I expected.", "The client is from Seoul."], "ประชุมดีกว่าที่คาด = ตอบรับว่าดี", {"A": "ซ้ำรากคำ meet", "C": "ซ้ำคำ client"}, "went well, didn't it? → ความเห็นว่าดีไหม", N, "tag"),
 ("C", 7, "Q3", "Is the workshop on Tuesday or Thursday?", ["Yes, it's on Tuesday.", "It's a two-hour workshop.", "It's been moved to Friday."], "ตัวเลือกที่สาม: เลื่อนเป็นวันศุกร์", {"A": "คำถาม or ห้ามตอบ Yes", "B": "ซ้ำคำ workshop"}, "A or B → คำตอบที่สามก็ถูกได้", N, "choice"),
 ("A", 7, "Q4", "Don't you need a visa for that trip?", ["Not for stays under thirty days.", "The trip was great.", "Yes, I visited them."], "ไม่ต้องถ้าอยู่ไม่ถึง 30 วัน", {"B": "ซ้ำคำ trip", "C": "เสียงคล้าย visa / visited"}, "Don't you need → ตอบเหมือน Do you need", N, "negative"),
 ("B", 7, "Q5", "Reckon we'll finish the project by Friday?", ["It's on Friday afternoon.", "If nothing else goes wrong.", "The project manager."], "Reckon = คิดว่า... ไหม ตอบมีเงื่อนไข", {"A": "ซ้ำคำ Friday", "C": "ซ้ำคำ project"}, "Reckon...? (AU / UK) = Do you think...?", M, "yes_no"),
]
B13_M = [
 ("C", 5, "Q1", "Do you know what time the bank closes?", ["Yes, I know the bank.", "It's on Main Street.", "I think it's four thirty."], "what time → เวลา", {"A": "ซ้ำคำ bank", "B": "ตอบสถานที่"}, "Do you know what time → เวลา", S, "embedded"),
 ("A", 6, "Q2", "This is your first visit to Seoul, isn't it?", ["No, I was here last year for a conference.", "It's a nice visit.", "Yes, I'll see you."], "แก้ข้อมูล: เคยมาแล้ว", {"B": "ซ้ำคำ visit", "C": "Yes แต่ท้ายไม่เกี่ยว"}, "tag → แก้ข้อมูลได้", N, "tag"),
 ("B", 6, "Q3", "Do you want the report printed or e-mailed?", ["Yes, I want it.", "E-mail is fine.", "It's a long report."], "เลือกส่งอีเมล", {"A": "คำถาม or ห้ามตอบ Yes", "C": "ซ้ำคำ report"}, "A or B → เลือกหนึ่ง", S, "choice"),
 ("A", 6, "Q4", "Didn't Paul lead the training session last year?", ["Yes, and he's doing it again this year.", "The session is in Room 2.", "I trained hard."], "ใช่ และปีนี้ก็สอนอีก", {"B": "ซ้ำคำ session", "C": "ซ้ำรากคำ train"}, "Didn't → ตอบเหมือน Did", N, "negative"),
 ("C", 7, "Q1", "Could you tell me who's in charge of the budget?", ["It's under budget.", "In the finance office.", "That would be Mr. Lin."], "who → คน", {"A": "ซ้ำคำ budget", "B": "ตอบสถานที่"}, "who → ชื่อคน", S, "embedded"),
 ("B", 7, "Q5", "Fancy grabbing lunch after the meeting?", ["The meeting was fancy.", "Sure, how about the café downstairs?", "I grabbed it."], "Fancy...? = ชวน ตอบรับและเสนอที่", {"A": "ซ้ำคำ fancy ความหมายหรูหรา", "C": "ซ้ำคำ grab"}, "Fancy + V-ing? (UK) = Would you like to...?", M, "suggestion"),
 ("A", 7, "Q3", "Are you flying to Tokyo or taking the train?", ["Flying. It's much faster.", "Yes, I'm flying.", "The train station."], "เลือกบิน", {"B": "คำถาม or ห้ามตอบ Yes", "C": "ซ้ำคำ train"}, "A or B → เลือกหนึ่ง + เหตุผล", S, "choice"),
 ("C", 7, "Q2", "The new printer works faster, doesn't it?", ["I work fast.", "It's printed.", "Much faster than the old one."], "ยืนยันว่าเร็วกว่า", {"A": "ซ้ำคำ work / fast", "B": "ซ้ำรากคำ print"}, "tag → ยืนยัน / แย้ง", S, "tag"),
]
B13_SHEET = """
# B13 เอกสารสรุป: Part 2 ความเร็วจริง สำเนียง UK / AU และคำถามซ้อน

| แบบคำถาม | ตัวอย่าง | คำตอบที่ถูก |
|---|---|---|
| ถามซ้อน (Q1) | Do you know where the meeting is? | In the main conference room. |
| tag (Q2) | The report is due tomorrow, isn't it? | No, the deadline was extended to Friday. |
| ให้เลือก (Q3) | Tuesday or Thursday? | It's been moved to Friday. / Either is fine. |
| ปฏิเสธ (Q4) | Didn't you order more paper? | I did, but it hasn't arrived yet. |
| สำนวน UK / AU (Q5) | Shall I...? · Fancy lunch? · Reckon we'll...? | That would be lovely. · Sure. · If nothing goes wrong. |

## ฟังให้ทันในความเร็วจริง
- **ฟังคำที่ 3–5** ในคำถามซ้อน (Do you know **where**...) ไม่ใช่คำแรก
- **tag ท้ายประโยค** ไม่เปลี่ยนวิธีตอบ ให้ฟังข้อมูลหลัก
- **or** = ห้ามตอบ Yes / No

## สำเนียง
- UK: ตัว r ท้ายคำไม่ออกเสียง (water = วอเตอะ) · can't = คานท์
- AU: day = ได · mate · reckon
"""
B13_VIDEO = """
# B13 วิดีโอ: "Part 2 เร็วขึ้น สำเนียงหลากหลาย คำถามซ้อน" (ยาวประมาณ 8 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย เล่นเสียงสำเนียง US / UK / AU เทียบกัน
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึกฟัง 14 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "Do you know where... คำแรกคือ Do แต่คำถามจริงคือ where" | ไฮไลต์คำที่ 4 |
| 0:40–2:20 | ถามซ้อนและ tag (Q1–Q2) | ฟังคำ Wh- ข้างใน · tag ไม่เปลี่ยนวิธีตอบ | ตาราง |
| 2:20–3:30 | ให้เลือกและปฏิเสธ (Q3–Q4) | ห้าม Yes กับ or · Didn't = Did | การ์ด |
| 3:30–4:40 | สำเนียงและสำนวน (Q5) | Shall I / Fancy / Reckon · เสียง r ท้ายคำ | คลื่นเสียง 3 สำเนียง |
| 4:40–7:20 | สาธิต 3 ข้อ | ทำ P05, P12, P14 | ขีดฆ่าตัวลวง |
| 7:20–8:00 | สรุป | "ฟังคำที่สำคัญจริง ไม่ใช่คำแรก" | ปุ่ม "เริ่มแบบฝึก" |
"""

# ============================================================ B14 Part 7 inference / NOT / chat
B14_RULES = {
    "R1": "suggested / implied / most likely: คำตอบไม่เขียนตรง ๆ ต้องรวมข้อมูล (will open on Sundays starting June → ก่อนหน้านี้ไม่เปิดวันอาทิตย์)",
    "R2": "NOT mentioned / NOT true: หาตัวเลือก 3 ตัวในเอกสาร แล้วตัดทิ้ง ตัวที่เหลือคือคำตอบ",
    "R3": "แชท: What does X mean when she writes \"...\"? → อ่านข้อความก่อนหน้า 1–2 ข้อความ ความหมายคือปฏิกิริยาต่อข้อความนั้น",
    "R4": "Who most likely is the writer? → ดูจากสิ่งที่ทำ / สั่งงาน (ห้องพัก 300 ห้อง front desk → hotel manager)",
}
B14_P = [
 ("G1", [("text_message_chain", "Online chat", "Lena Park (10:02): Hi Omar, the client from Osaka just moved our meeting to 3 p.m. today.\nOmar Haddad (10:04): Today? I'm at the warehouse until 2:30.\nLena Park (10:05): Can you make it back in time?\nOmar Haddad (10:06): It'll be tight. Could you start without me and present the sales figures first?\nLena Park (10:07): No problem. I'll print copies of the contract too.\nOmar Haddad (10:08): You're a lifesaver.")], [
  ("A", 5, "R1", "Why did Ms. Park contact Mr. Haddad?", ["To report a schedule change", "To ask about warehouse stock", "To cancel a contract", "To request sales figures"], "the client just moved our meeting to 3 p.m.",
   {"B": "warehouse คือที่ที่เขาอยู่", "C": "ไม่ได้ยกเลิก", "D": "เธอจะนำเสนอเอง"}, "purpose → ข้อความแรก", S, "purpose"),
  ("B", 7, "R3", "At 10:06, what does Mr. Haddad most likely mean when he writes, \"It'll be tight\"?", ["The contract has strict terms", "He may barely arrive on time", "The warehouse is too small", "He is busy all week"], "ตอบคำถาม Can you make it back in time? = เวลาเฉียดมาก",
   {"A": "ความหมายอื่นของ tight", "C": "ความหมายอื่นของ tight", "D": "พูดถึงวันนี้เท่านั้น"}, "อ่านข้อความก่อนหน้า (make it back in time?) แล้วตีความ", N, "intent"),
  ("C", 6, "R1", "What will Ms. Park most likely do first at the meeting?", ["Sign the contract", "Introduce Mr. Haddad", "Present the sales figures", "Give a warehouse tour"], "start without me and present the sales figures first + No problem",
   {"A": "พิมพ์สัญญา ไม่ใช่เซ็น", "B": "เขามาไม่ทัน", "D": "ไม่ได้กล่าวถึง"}, "first → คำว่า first ในข้อความ", S, "inference"),
  ("D", 6, "R3", "At 10:08, what does Mr. Haddad mean when he writes, \"You're a lifesaver\"?", ["Ms. Park works in health care", "He is worried about safety", "He wants to cancel the meeting", "He is grateful for Ms. Park's help"], "ขอบคุณที่ช่วยเริ่มแทนและพิมพ์สัญญา",
   {"A": "ความหมายตรงตัว", "B": "ไม่เกี่ยว", "C": "ไม่เกี่ยว"}, "สำนวนขอบคุณ: You're a lifesaver = Thank you so much", M, "intent")]),
 ("G2", [("article", "City Library Launches Weekend Program", "Starting in June, the Eastside City Library will open on Sundays from 10 a.m. to 4 p.m. The new hours were made possible by a grant from the Morrison Foundation. In addition to regular services, Sunday visitors can join free reading sessions for children, borrow laptops for use in the library, and attend monthly workshops on job applications. Parking will be free on Sundays. Library director Amy Cho said the change responds to a survey in which many residents said they could not visit on weekdays.")], [
  ("D", 6, "R2", "What is NOT mentioned as a Sunday service?", ["Reading sessions for children", "Laptop loans", "Job application workshops", "Language classes"], "บริการ 3 อย่าง ไม่มีคลาสภาษา",
   {"A": "free reading sessions for children", "B": "borrow laptops", "C": "workshops on job applications"}, "NOT → ตัด 3 ตัวที่เจอ", S, "not_true"),
  ("A", 7, "R1", "What is suggested about the library's previous schedule?", ["It was not open on Sundays", "It closed at noon", "It charged for parking every day", "It was open only to students"], "Starting in June ... will open on Sundays = เดิมไม่เปิด",
   {"B": "ไม่ได้กล่าวถึง", "C": "ฟรีวันอาทิตย์ ไม่ได้บอกเรื่องวันอื่น", "D": "ไม่ได้กล่าวถึง"}, "Starting / will now → เดิมไม่เป็นแบบนี้", N, "inference"),
  ("B", 5, "R1", "How was the change funded?", ["Through higher fees", "By a grant", "By the city council", "By local businesses"], "made possible by a grant", {"A": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "เป็นมูลนิธิ"}, "funded = made possible by", M, "detail"),
  ("C", 6, "R1", "Why did the library make the change?", ["To attract tourists", "To compete with another library", "Because many residents could not visit on weekdays", "Because of new parking rules"], "responds to a survey ... could not visit on weekdays",
   {"A": "ไม่ได้กล่าวถึง", "B": "ไม่ได้กล่าวถึง", "D": "ที่จอดฟรีเป็นผล ไม่ใช่เหตุผล"}, "responds to = เพราะ", S, "reason")]),
 ("G3", [("email", "To: All Front Desk Staff | From: Rachel Moore | Subject: Busy weekend ahead", "Hi everyone,\nAs you know, the International Dental Conference begins on Friday, and nearly all of our 300 rooms are booked. Please arrive 15 minutes early for your shifts this weekend. Check-in lines are expected to be long on Friday afternoon, so I have arranged for two staff members from the restaurant to help with luggage. Remember that conference guests receive a 10 percent discount at the spa. Thank you for your hard work.\nRachel")], [
  ("B", 6, "R4", "Who most likely is Ms. Moore?", ["A conference speaker", "A hotel manager", "A dentist", "A restaurant chef"], "สั่งงาน front desk และจัดพนักงาน = ผู้จัดการโรงแรม",
   {"A": "งานประชุมจัดที่โรงแรม", "C": "ทันตแพทย์คือแขก", "D": "พนักงานร้านอาหารมาช่วย"}, "ดูจากสิ่งที่ทำ (สั่งงาน จัดคน)", N, "writer"),
  ("A", 5, "R1", "What are staff asked to do?", ["Arrive early for their shifts", "Work in the restaurant", "Book extra rooms", "Attend the conference"], "Please arrive 15 minutes early", {"B": "พนักงานร้านอาหารมาช่วย ไม่ใช่กลับกัน", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "asked → Please...", S, "detail"),
  ("C", 6, "R1", "What is suggested about Friday afternoon?", ["The spa will be closed", "The conference will end", "Many guests will check in", "Staff will have a meeting"], "Check-in lines are expected to be long",
   {"A": "ไม่ได้กล่าวถึง", "B": "งานเริ่มวันศุกร์", "D": "ไม่ได้กล่าวถึง"}, "long lines = many guests", M, "inference"),
  ("D", 6, "R2", "What is NOT mentioned in the e-mail?", ["A spa discount", "Help with luggage", "The number of rooms", "Free breakfast"], "ไม่มีเรื่องอาหารเช้า", {"A": "10 percent discount at the spa", "B": "help with luggage", "C": "300 rooms"}, "NOT → ตัด 3 ตัวที่เจอ", S, "not_true")]),
]
B14_M = [
 ("G1", [("text_message_chain", "Online chat", "Tom Reyes (2:15): The projector in Room 5 isn't turning on.\nAna Silva (2:16): The training starts in fifteen minutes!\nTom Reyes (2:17): I know. Is there a spare one?\nAna Silva (2:18): IT keeps one on the third floor. I'll run up and get it.\nTom Reyes (2:19): Great. I'll keep the trainees busy with the introduction.")], [
  ("B", 5, "R1", "What problem does Mr. Reyes report?", ["A room is double-booked", "A projector is not working", "Trainees are late", "A file is missing"], "projector isn't turning on", {"A": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "problem → ข้อความแรก", S, "problem"),
  ("A", 6, "R3", "At 2:16, what does Ms. Silva imply when she writes, \"The training starts in fifteen minutes!\"?", ["The problem must be fixed quickly", "She will be late", "The training should be canceled", "She has the wrong time"], "ตอบเรื่องเครื่องเสียด้วยการเตือนว่าเวลาเหลือน้อย",
   {"B": "ไม่ได้กล่าวถึง", "C": "พวกเขาหาทางแก้ ไม่ได้ยกเลิก", "D": "ไม่ได้กล่าวถึง"}, "ข้อความก่อนหน้าเป็นปัญหา → ประโยคนี้ = ต้องรีบแก้", N, "intent"),
  ("D", 5, "R1", "What will Ms. Silva do next?", ["Call the trainees", "Move to another room", "Start the introduction", "Go to the third floor"], "I'll run up and get it (third floor)", {"A": "ไม่ได้กล่าวถึง", "B": "ไม่ได้กล่าวถึง", "C": "Mr. Reyes จะทำ"}, "I'll... ของคนนั้น", S, "next_action"),
  ("C", 6, "R1", "What will Mr. Reyes do?", ["Fix the projector", "Contact IT", "Begin with the introduction", "Reschedule the training"], "keep the trainees busy with the introduction", {"A": "ใช้เครื่องสำรอง", "B": "Ms. Silva ไปเอง", "D": "ไม่ได้เลื่อน"}, "ระวังสลับคนพูด", S, "next_action")]),
 ("G2", [("notice", "Greenway Apartments – Recycling Changes", "Beginning March 1, recycling will be collected on Wednesdays instead of Mondays. Please separate paper, plastic, and glass into the colored bins in the basement. Electronic items will no longer be accepted; residents may take them to the city collection center on Elm Road. Questions may be directed to the building office.")], [
  ("A", 5, "R1", "What is the purpose of the notice?", ["To announce changes to recycling", "To introduce a new manager", "To advertise a city center", "To request repairs"], "Recycling Changes", {"B": "ไม่ได้กล่าวถึง", "C": "แค่แนะนำที่ทิ้ง", "D": "ไม่ได้กล่าวถึง"}, "purpose → หัวเรื่อง + ประโยคแรก", S, "purpose"),
  ("B", 6, "R1", "What is suggested about recycling before March 1?", ["It was collected daily", "It was collected on Mondays", "It was not separated", "It was free"], "on Wednesdays instead of Mondays = เดิมเก็บวันจันทร์",
   {"A": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "instead of X → เดิมคือ X", N, "inference"),
  ("D", 6, "R2", "What is NOT mentioned as a recyclable item?", ["Paper", "Plastic", "Glass", "Metal"], "มี paper, plastic, glass ไม่มี metal", {"A": "มี", "B": "มี", "C": "มี"}, "NOT → ตัดทีละตัว", S, "not_true"),
  ("C", 6, "R1", "Where should residents take electronic items?", ["To the basement", "To the building office", "To a city collection center", "To Elm Apartments"], "the city collection center on Elm Road", {"A": "ถังรีไซเคิลอื่น", "B": "ที่ถามคำถาม", "D": "Elm เป็นชื่อถนน"}, "electronic → ประโยคที่มีคำนี้", S, "detail")]),
]
B14_SHEET = """
# B14 เอกสารสรุป: Part 7 อนุมาน ข้อ NOT และข้อความแชท

| แบบคำถาม | วิธี | ตัวอย่าง |
|---|---|---|
| suggested / implied (R1) | รวมข้อมูล แปลงความหมาย | will open on Sundays starting June → เดิมไม่เปิด · instead of Mondays → เดิมวันจันทร์ |
| NOT (R2) | ตัด 3 ตัวที่เจอ | reading sessions / laptops / workshops → language classes |
| แชท "What does X mean" (R3) | อ่านข้อความก่อนหน้า | "It'll be tight" ตอบ "Can you make it back in time?" → แทบไม่ทัน |
| Who is the writer? (R4) | ดูสิ่งที่ทำ | สั่งงาน front desk 300 rooms → hotel manager |

## สำนวนแชทที่ออกบ่อย
It'll be tight = เวลาเฉียด · You're a lifesaver = ขอบคุณมาก · I'm on it = กำลังจัดการ · No worries = ไม่เป็นไร · That works = ได้เลย · Count me in = เอาด้วย

## ทริค
- ข้อแชทส่วนใหญ่ถามความหมายแฝง ตัวเลือกที่แปลตรงตัว (health care สำหรับ lifesaver) มักเป็นตัวลวง
- ข้อ NOT ใช้เวลามากที่สุด ถ้าเหลือเวลาน้อย ทำข้ออื่นในชุดก่อน
"""
B14_VIDEO = """
# B14 วิดีโอ: "It'll be tight แปลว่าอะไร? ข้ออนุมานและแชท" (ยาวประมาณ 8 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย หน้าจอแชท เน้นข้อความก่อนหน้า
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 3 เอกสาร

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "ข้อแชทไม่ได้ถามว่าแปลว่าอะไร แต่ถามว่าพูดเพื่อตอบอะไร" | ฟองแชท |
| 0:40–2:20 | แชท (R3) | อ่านข้อความก่อนหน้า · สำนวน 6 ตัว | ลูกศรชี้ข้อความก่อนหน้า |
| 2:20–3:40 | suggested (R1) | instead of / starting → เดิมเป็นอย่างไร | การ์ดแปลงข้อมูล |
| 3:40–4:40 | NOT และ writer (R2, R4) | ตัด 3 ตัว · ดูสิ่งที่ทำ | เอกสารไฮไลต์ |
| 4:40–7:20 | สาธิต G1 + G2 | ทำครบ 8 ข้อ | ตัวจับเวลา |
| 7:20–8:00 | สรุป | "อ่านก่อนหน้า แปลงข้อมูล ตัดทีละตัว" | ปุ่ม "เริ่มแบบฝึก" |
"""

if __name__ == "__main__":
    write(ROOT, "B13", 2, B13_SHEET, B13_VIDEO, B13_RULES, p2("BST-B13-P", "office_daily", B13_P), p2("BST-B13-M", "office_daily", B13_M))
    write(ROOT, "B14", 7, B14_SHEET, B14_VIDEO, B14_RULES, p7("BST-B14-P", "business_general", B14_P), p7("BST-B14-M", "business_general", B14_M),
          mini_mode="timed: 8 items, 8 min 0 s total (1 min per item, real Part 7 pace); pass 6/8")
