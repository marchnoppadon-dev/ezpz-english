"""EZPZ Starter S10 (requests listening), S11 (signs and short texts), S12 (review) + exit test ST-001.
Usage: python -X utf8 <this> <repo root>"""
import json
import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from st_common import response_items, reading_sets, write, CEFR

ROOT = sys.argv[1]
S, N, M, T = "solve", "narrow", "meaning", "strategy"

# ============================================================ S10 requests / offers / invitations (listening)
S10_RULES = {
    "R1": "ขอร้อง Can you / Could you + V1? → Sure. / Of course. / No problem. / Sorry, I'm busy. (ไม่ตอบ Yes, I could.)",
    "R2": "ขออนุญาต Can I / May I...? → Sure, go ahead. / Of course. / Here you are.",
    "R3": "เสนอ Would you like (some)...? → Yes, please. / No, thanks. · ชวน Would you like to + V...? → I'd love to.",
    "R4": "ชวนทำด้วยกัน Let's... / Shall we...? / Why don't we...? → Good idea. / Sounds good. (ไม่ตอบ Because)",
    "R5": "นัดหมาย Are you free...? / How about...? / Is Monday OK? → Monday is fine. / Sorry, I'm busy then. How about...?",
}
S10_P = [
 ("A", 1, "R1", "Can you close the window, please?", ["Sure, no problem.", "Yes, it's a window.", "I closed my eyes."], "ขอร้องให้ปิดหน้าต่าง ตอบรับ Sure",
  {"B": "ทวนคำ window ไม่ได้ตอบคำขอ", "C": "ทวนรากคำ close ความหมายไม่เกี่ยว"}, "Can you...? = ขอร้อง → Sure / No problem", S, "request"),
 ("B", 1, "R3", "Would you like some tea?", ["I like tea very much.", "Yes, please. With milk.", "It's a teacup."], "เสนอชา ตอบรับ Yes, please",
  {"A": "ตอบ Do you like...? (ชอบไหม) ไม่ใช่ตอบคำเสนอ", "C": "ทวนคำ tea"}, "Would you like...? → Yes, please / No, thanks · ห้ามตอบ I like", S, "offer"),
 ("C", 1, "R4", "Let's have lunch together.", ["I have it every day.", "Lunch is at noon.", "Good idea. Where?"], "ชวนกินข้าวด้วยกัน ตอบรับ Good idea",
  {"A": "ทวนคำ have", "B": "ทวนคำ lunch บอกเวลา ไม่ได้ตอบคำชวน"}, "Let's... → Good idea / Sounds good", S, "suggestion"),
 ("A", 1, "R2", "May I use your phone?", ["Of course. Here you are.", "It's a new phone.", "I phoned him yesterday."], "ขออนุญาตใช้โทรศัพท์ ตอบรับ Of course",
  {"B": "ทวนคำ phone บอกลักษณะ", "C": "ทวนรากคำ phone"}, "May I / Can I...? → Of course / Sure, go ahead", S, "permission"),
 ("B", 2, "R5", "Are you free on Friday afternoon?", ["It's free.", "Yes, after three o'clock.", "On Friday."], "ถามว่าว่างไหม ตอบว่างหลังบ่ายสาม",
  {"A": "free ในที่นี้ = ฟรี ไม่ใช่ว่าง", "C": "ทวนคำ Friday ไม่ได้ตอบ"}, "Are you free...? = ว่างไหม → Yes / Sorry, I'm busy", S, "arrangement"),
 ("C", 2, "R1", "Could you help me with this box?", ["It's a big box.", "Yes, I could.", "Sure. Where do you want it?"], "ขอให้ช่วย ตอบรับและถามต่อ",
  {"A": "ทวนคำ box", "B": "Could you ใช้ขอร้อง ตอบ Yes, I could ไม่เป็นธรรมชาติ"}, "Could you...? → Sure ห้ามตอบ Yes, I could", N, "request"),
 ("A", 2, "R3", "Would you like to join us for dinner?", ["I'd love to. Thanks.", "I like dinner.", "We joined the club."], "ชวนไปกินข้าว ตอบรับ I'd love to",
  {"B": "ตอบ Do you like", "C": "ทวนรากคำ join"}, "Would you like to + V? = ชวน → I'd love to", S, "invitation"),
 ("B", 2, "R4", "Shall we take a break?", ["I broke it.", "Sure, let's stop for ten minutes.", "We take the bus."], "ชวนพัก ตอบรับและเสนอพัก 10 นาที",
  {"A": "เสียงคล้าย break / broke", "C": "ทวนคำ take"}, "Shall we...? = ชวน → Sure / Good idea ระวังคำเสียงคล้าย", N, "suggestion"),
 ("C", 2, "R2", "Can I sit here?", ["Yes, it's a chair.", "I sit there every day.", "Sure, go ahead."], "ขออนุญาตนั่ง ตอบรับ Sure, go ahead",
  {"A": "ไม่ได้ตอบว่าอนุญาตไหม", "B": "ทวนคำ sit"}, "Can I...? → Sure, go ahead", S, "permission"),
 ("A", 3, "R5", "How about meeting at 10 tomorrow?", ["Sorry, I'm busy then. How about 11?", "I met him yesterday.", "It's ten o'clock."], "ปฏิเสธเวลา 10 โมงอย่างสุภาพ แล้วเสนอ 11 โมง",
  {"B": "ทวนรากคำ meet", "C": "ทวนคำ ten บอกเวลาตอนนี้"}, "How about...? → ตอบรับ หรือปฏิเสธแล้วเสนอเวลาใหม่ก็ถูก", N, "arrangement"),
 ("B", 3, "R3", "Would you like another piece of cake?", ["Yes, I would like.", "No, thanks. I'm full.", "It's a chocolate cake."], "ปฏิเสธคำเสนออย่างสุภาพ",
  {"A": "ขาดกรรม ต้องเป็น Yes, please / Yes, I would", "C": "ทวนคำ cake"}, "Would you like...? → Yes, please / No, thanks", S, "offer"),
 ("C", 3, "R1", "Can you send me the file today?", ["It's a big file.", "Yes, I can send.", "Sure. I'll do it after lunch."], "รับปากว่าจะส่งหลังพักเที่ยง",
  {"A": "ทวนคำ file", "B": "ขาดกรรม ไม่เป็นธรรมชาติ"}, "คำตอบที่ดีมักบอกว่าจะทำเมื่อไร (I'll... after lunch)", N, "request"),
 ("A", 3, "R4", "Why don't we go to the beach this weekend?", ["That sounds great.", "Because it's hot.", "I don't know why."], "Why don't we = ชวน ตอบรับ That sounds great",
  {"B": "แปล Why ตรงตัวว่าทำไม", "C": "แปล Why ตรงตัว"}, "Why don't we...? = ชวน ห้ามตอบ Because", N, "suggestion"),
 ("B", 3, "R5", "When are you free this week?", ["Yes, I'm free.", "Any time on Thursday.", "It's free of charge."], "When ถามเวลา ตอบวันพฤหัส",
  {"A": "คำถาม When ตอบ Yes ไม่ได้", "C": "free = ฟรี ไม่ใช่ว่าง"}, "When are you free? → วัน / เวลา", S, "arrangement"),
]
S10_M = [
 ("B", 1, "R1", "Can you turn on the light?", ["It's very light.", "Sure.", "I turned left."], "ขอร้อง ตอบรับ Sure", {"A": "ทวนคำ light", "C": "ทวนรากคำ turn"}, "Can you...? → Sure", S, "request"),
 ("A", 1, "R3", "Would you like some water?", ["Yes, please.", "I like water.", "It's in the water."], "เสนอน้ำ ตอบรับ", {"B": "ตอบ Do you like", "C": "ทวนคำ water"}, "Would you like → Yes, please", S, "offer"),
 ("C", 2, "R4", "Let's start the meeting.", ["I started it.", "Yes, it's a meeting.", "OK. Everyone is here."], "ชวนเริ่มประชุม ตอบรับว่าทุกคนมาครบแล้ว",
  {"A": "ทวนรากคำ start", "B": "ทวนคำ meeting"}, "Let's... → OK / Good idea", S, "suggestion"),
 ("A", 2, "R2", "Can I borrow your pen?", ["Sure. Here you are.", "Yes, I borrow it.", "It's a pen."], "ขอยืม ตอบรับและยื่นให้", {"B": "ทวนคำ borrow และผิดความหมาย", "C": "ทวนคำ pen"}, "Can I borrow...? → Here you are", S, "permission"),
 ("B", 2, "R5", "Is Monday OK for the meeting?", ["The meeting is long.", "Monday is fine.", "I'm OK, thanks."], "นัดวันจันทร์ ตอบว่าได้", {"A": "ทวนคำ meeting", "C": "ตอบ How are you"}, "Is ... OK? → ... is fine", S, "arrangement"),
 ("C", 2, "R3", "Would you like to see the menu?", ["I'd like it.", "I see.", "Yes, thank you."], "เสนอเมนู ตอบรับและขอบคุณ", {"A": "ไม่เป็นธรรมชาติ", "B": "I see = เข้าใจแล้ว ทวนคำ see"}, "Would you like to...? → Yes, thank you / I'd love to", S, "offer"),
 ("A", 3, "R4", "Shall we order pizza?", ["Sounds good to me.", "We ordered it.", "Yes, we shall."], "ชวนสั่งพิซซ่า ตอบรับ", {"B": "ทวนรากคำ order", "C": "ตอบ shall ตรงตัว ไม่เป็นธรรมชาติ"}, "Shall we...? → Sounds good", N, "suggestion"),
 ("B", 3, "R1", "Could you repeat that, please?", ["Yes, I could.", "Sure. The meeting is at 3.", "It was repeated."], "ขอให้พูดซ้ำ ตอบรับแล้วพูดข้อมูลซ้ำ",
  {"A": "ตอบ could ตรงตัว", "C": "ทวนรากคำ repeat"}, "Could you...? → Sure + ทำตามที่ขอ", N, "request"),
]
S10_SHEET = """
# S10 เอกสารสรุป: ขอร้อง ขออนุญาต เสนอ ชวน นัดหมาย

| ประโยค | หมายถึง | ตอบรับ | ปฏิเสธ |
|---|---|---|---|
| Can you / Could you + V? | ขอร้อง | Sure. / Of course. / No problem. | Sorry, I'm busy right now. |
| Can I / May I + V? | ขออนุญาต | Sure, go ahead. / Here you are. | Sorry, it's not mine. |
| Would you like (some) + คำนาม? | เสนอ | Yes, please. | No, thanks. I'm fine. |
| Would you like to + V? | ชวน | I'd love to. | I'm afraid I can't. |
| Let's / Shall we / Why don't we...? | ชวนทำด้วยกัน | Good idea. / Sounds good. | Maybe next time. |
| Are you free...? / How about...? | นัดหมาย | Friday is fine. | Sorry, I'm busy then. How about 11? |

## คำตอบที่ฟังดูถูกแต่ผิด
- *Yes, I could.* (ตอบ Could you) · *I like tea.* (ตอบ Would you like) · *Because...* (ตอบ Why don't we) · *Yes, we shall.*
- ตัวเลือกที่ทวนคำในคำถาม (window, box, coffee) หรือเสียงคล้าย (break / broke)

## ทริค
ฟังต้นประโยค 2–3 คำแรก (Can you / Would you like / Let's) แล้วรู้ทันทีว่าเป็นคำขอแบบไหน ไม่ต้องเข้าใจท้ายประโยค
"""
S10_VIDEO = """
# S10 วิดีโอ: "ตอบคำขอและคำชวนให้เป็นธรรมชาติ" (ยาวประมาณ 6 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย เล่นเสียงตัวอย่าง ฉากออฟฟิศและร้านอาหาร
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึกฟัง 14 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:30 | Hook | "Could you help me? ตอบ Yes, I could. ฟังดูถูก แต่คนฟังจะงง" | การ์ดถูก-ผิด |
| 0:30–2:00 | ขอร้องและขออนุญาต (R1–R2) | Sure / Of course / Go ahead / Here you are | ตาราง |
| 2:00–3:10 | เสนอและชวน (R3–R4) | Yes, please / I'd love to / Good idea · ห้าม I like / Because | ป้ายห้าม |
| 3:10–3:50 | นัดหมาย (R5) | free = ว่าง · ปฏิเสธแล้วเสนอเวลาใหม่ | ปฏิทิน |
| 3:50–5:30 | สาธิต 3 ข้อ | ทำ P06, P10, P13 | ขีดฆ่าตัวลวง |
| 5:30–6:00 | สรุป | "ฟัง 3 คำแรก รู้ว่าเป็นคำขอแบบไหน ต่อไปแบบฝึก 14 ข้อ" | ปุ่ม "เริ่มแบบฝึก" |
"""

# ============================================================ S11 signs, notices, short messages (reading)
S11_RULES = {
    "E1": "ป้าย: No + V-ing / คำนาม = ห้าม (No parking) · Staff only = เฉพาะพนักงาน · Please do not... = กรุณาอย่า",
    "E2": "ประกาศ: อ่านคำถามก่อน แล้ว scan หาเวลา วันที่ สถานที่ ราคา ที่ถาม",
    "E3": "แชท / อีเมลสั้น: ใครเขียน ถึงใคร ต้องการอะไร (มักอยู่ในประโยค Can you... / Please...)",
    "E4": "คำในตัวเลือกมักต่างจากข้อความแต่ความหมายเท่ากัน (free = cost nothing, staff = workers, one day before = by Monday)",
    "E5": "คิดเลขง่ายๆ ได้ (9 a.m. – 3 p.m. = 6 ชั่วโมง) และระวังตัวเลือกที่ใช้คำเดียวกับข้อความแต่ความหมายผิด",
}
S11_PSETS = [
 ("G1", "sign", "Sign at a gate", "NO PARKING\nIn front of this gate\n7:00 a.m. – 7:00 p.m., Monday to Friday\nCars will be towed.", [
  ("A", 1, "E1", "What does the sign say?", ["You cannot park here on weekdays during the day.", "You can park here all day.", "The gate is closed on Mondays.", "Cars are for sale here."],
   "No parking 7 โมงเช้าถึง 1 ทุ่ม วันจันทร์ถึงศุกร์ = ห้ามจอดวันธรรมดาตอนกลางวัน",
   {"B": "ป้ายบอกห้ามจอด", "C": "ไม่ได้บอกว่าประตูปิด", "D": "ทวนคำ cars แต่ไม่ได้ขายรถ"}, "No + คำนาม = ห้าม · weekdays = Monday to Friday", M, "main_idea"),
  ("B", 2, "E5", "When can people park in front of the gate?", ["At 10 a.m. on Monday", "On Saturday afternoon", "At noon on Friday", "At 8 a.m. on Wednesday"],
   "ห้ามจอดเฉพาะจันทร์ถึงศุกร์ วันเสาร์จึงจอดได้",
   {"A": "วันจันทร์ 10 โมงอยู่ในช่วงห้าม", "C": "วันศุกร์เที่ยงอยู่ในช่วงห้าม", "D": "วันพุธ 8 โมงอยู่ในช่วงห้าม"}, "หาเวลาที่อยู่นอกช่วงห้าม: วันเสาร์-อาทิตย์ หรือหลัง 1 ทุ่ม", N, "detail")]),
 ("G2", "notice", "Notice to all staff", "Notice to all staff\nThe canteen will be closed on Friday, May 9, for cleaning. Lunch boxes will be available in Meeting Room 2 from 11:30 a.m. to 1:00 p.m. They are free for all staff.", [
  ("C", 1, "E2", "Why will the canteen be closed?", ["For a meeting", "For a holiday", "For cleaning", "For a party"], "closed ... for cleaning",
   {"A": "Meeting Room 2 คือที่แจกข้าว ไม่ใช่เหตุผล", "B": "ไม่ได้บอกว่าเป็นวันหยุด", "D": "ไม่มีงานเลี้ยง"}, "Why → หาคำว่า for / because หลังคำว่า closed", S, "detail"),
  ("D", 2, "E2", "Where can staff get lunch on Friday?", ["In the canteen", "At the front desk", "Outside the building", "In Meeting Room 2"], "ข้าวกล่องอยู่ที่ห้องประชุม 2",
   {"A": "โรงอาหารปิด", "B": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง"}, "Where → scan หาชื่อสถานที่", S, "detail"),
  ("A", 2, "E4", "How much are the lunch boxes?", ["They cost nothing.", "They cost 30 baht.", "They are half price.", "They cost 1 baht."], "They are free = ไม่เสียเงิน",
   {"B": "ไม่มีราคา 30 บาท", "C": "ไม่ได้ลดครึ่งราคา แต่ฟรี", "D": "ไม่มีราคานี้"}, "free = cost nothing คำต่างแต่ความหมายเดียวกัน", M, "paraphrase")]),
 ("G3", "text_message_chain", "Chat", "Nok (9:05): Hi Ben, I'm stuck in traffic. I'll be 20 minutes late. Can you tell the client I'm on my way? The meeting file is on my desk.\nBen (9:06): No problem. I'll get the file and wait with the client in the lobby.", [
  ("B", 1, "E3", "Why did Nok send the message?", ["To cancel the meeting", "To say she will be late", "To ask for a new file", "To book a room"], "Nok ติดรถ จะสาย 20 นาที",
   {"A": "ไม่ได้ยกเลิก แค่มาสาย", "C": "ไม่ได้ขอไฟล์ใหม่", "D": "ไม่ได้จองห้อง"}, "Why did ... send → อ่าน 1–2 ประโยคแรก", S, "purpose"),
  ("C", 2, "E3", "What will Ben do?", ["Drive to Nok's house", "Call the client", "Wait with the client", "Cancel the meeting"], "Ben บอกว่าจะรอกับลูกค้าที่ล็อบบี้",
   {"A": "ไม่ได้กล่าวถึง", "B": "ไม่ได้บอกว่าจะโทร", "D": "ไม่ได้ยกเลิก"}, "What will X do → หาประโยค I'll ... ของคนนั้น", S, "detail"),
  ("D", 2, "E2", "Where is the meeting file?", ["In Ben's bag", "In the lobby", "In the car", "On Nok's desk"], "The meeting file is on my desk (โต๊ะของ Nok)",
   {"A": "ไม่ได้กล่าวถึง", "B": "ล็อบบี้คือที่ที่ Ben จะรอ", "C": "ไม่ได้กล่าวถึง"}, "my desk ในข้อความของ Nok = Nok's desk", N, "detail")]),
 ("G4", "email", "To: All tenants | From: Building Manager | Subject: Water off on Sunday", "The water will be turned off on Sunday, June 15, from 9 a.m. to 3 p.m. Workers will repair a pipe on the 4th floor. Please keep some water for cooking and washing. Sorry for the trouble.", [
  ("A", 1, "E2", "What is the email about?", ["A time with no water", "A new building manager", "A party on Sunday", "The rent for June"], "อีเมลแจ้งปิดน้ำวันอาทิตย์",
   {"B": "ผู้จัดการอาคารเป็นคนส่ง ไม่ได้เป็นคนใหม่", "C": "ไม่มีงานเลี้ยง", "D": "ไม่ได้พูดถึงค่าเช่า"}, "เรื่องหลักอยู่ใน Subject และประโยคแรก", S, "main_idea"),
  ("B", 2, "E5", "How long will the water be off?", ["Three hours", "Six hours", "All day", "Nine hours"], "9 โมงเช้าถึงบ่าย 3 = 6 ชั่วโมง",
   {"A": "คิดเลขผิด", "C": "ปิดแค่ 9 a.m. ถึง 3 p.m.", "D": "ใช้เลข 9 จากเวลาเริ่ม"}, "How long → นับจากเวลาเริ่มถึงเวลาจบ", N, "detail"),
  ("C", 2, "E3", "What should people do?", ["Repair their pipes", "Go to the 4th floor", "Save some water", "Call the manager"], "Please keep some water = เก็บน้ำไว้",
   {"A": "ช่างเป็นคนซ่อม", "B": "ชั้น 4 คือที่ที่ซ่อมท่อ", "D": "ไม่ได้ให้โทร"}, "should → หาประโยค Please ... · keep = save", M, "paraphrase"),
  ("D", 3, "E4", "Why will the water be off?", ["The building is closing", "It is a holiday", "The water is dirty", "A pipe needs repair"], "Workers will repair a pipe",
   {"A": "ไม่ได้ปิดอาคาร", "B": "ไม่ได้กล่าวถึงวันหยุด", "C": "ไม่ได้บอกว่าน้ำสกปรก"}, "repair a pipe = a pipe needs repair", M, "detail")]),
 ("G5", "sign", "Library sign", "LIBRARY HOURS\nMon–Fri 8:00–20:00\nSat 9:00–17:00\nSun closed\nPlease keep your phone on silent.", [
  ("B", 1, "E2", "When is the library closed?", ["On Saturday", "On Sunday", "On Friday evening", "On Monday morning"], "Sun closed",
   {"A": "วันเสาร์เปิด 9:00–17:00", "C": "วันศุกร์เปิดถึง 20:00", "D": "วันจันทร์เปิด 8:00"}, "closed → หาวันที่เขียนว่า closed", S, "detail"),
  ("C", 2, "E4", "What must people do in the library?", ["Read for one hour", "Show an ID card", "Turn their phone to silent", "Bring their own books"], "keep your phone on silent",
   {"A": "ไม่ได้กล่าวถึง", "B": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "must → หาประโยค Please ...", M, "paraphrase")]),
]
S11_MSETS = [
 ("H1", "sign", "Sign on a door", "STAFF ONLY\nPlease do not enter.\nVisitors, please go to the reception desk on the ground floor.", [
  ("C", 1, "E4", "Who can go through this door?", ["Visitors", "Customers", "Workers of the company", "Everyone"], "Staff only = เฉพาะพนักงาน",
   {"A": "ป้ายบอกให้ผู้มาติดต่อไปที่แผนกต้อนรับ", "B": "ลูกค้าไม่ใช่พนักงาน", "D": "เฉพาะพนักงาน ไม่ใช่ทุกคน"}, "staff = workers", M, "paraphrase"),
  ("A", 1, "E2", "Where should visitors go?", ["To the reception desk", "To the second floor", "Through this door", "To the parking lot"], "Visitors, please go to the reception desk",
   {"B": "แผนกต้อนรับอยู่ชั้นล่าง (ground floor)", "C": "ห้ามเข้าประตูนี้", "D": "ไม่ได้กล่าวถึง"}, "หาประโยคที่ขึ้นต้นด้วย Visitors", S, "detail")]),
 ("H2", "advertisement", "Shop sign", "SUMMER SALE\nAll T-shirts 50% off\nJuly 1 – July 10\nOpen every day 10 a.m. – 9 p.m.\nFree bag for every order over 1,000 baht", [
  ("D", 2, "E5", "How long is the sale?", ["One day", "Five days", "One month", "Ten days"], "1–10 กรกฎาคม = 10 วัน",
   {"A": "ใช้เลข 1 จาก July 1", "B": "คิดเลขผิด", "C": "ไม่ได้ลดทั้งเดือน"}, "How long → นับวันจากวันแรกถึงวันสุดท้าย", N, "detail"),
  ("B", 2, "E4", "How can customers get a free bag?", ["Buy one T-shirt", "Spend more than 1,000 baht", "Come before 10 a.m.", "Shop on July 1"], "order over 1,000 baht = ซื้อเกิน 1,000 บาท",
   {"A": "ซื้อเสื้อตัวเดียวอาจไม่ถึง 1,000 บาท", "C": "ร้านเปิด 10 โมง", "D": "ไม่ได้กำหนดวัน"}, "over 1,000 = more than 1,000", M, "paraphrase"),
  ("C", 1, "E2", "What time does the shop close?", ["10 a.m.", "1 p.m.", "9 p.m.", "10 p.m."], "เปิด 10 a.m. – 9 p.m. ปิด 3 ทุ่ม",
   {"A": "เวลาเปิด", "B": "ไม่ได้กล่าวถึง", "D": "สลับ 10 กับ p.m."}, "close → ตัวเลขหลังขีด (–)", S, "detail")]),
 ("H3", "text_message", "Text message", "Hi Mr. Wong, this is Siam Dental Clinic. This is a reminder of your appointment on Tuesday, March 4, at 2:30 p.m. If you cannot come, please call us at 02-555-1234 one day before.", [
  ("A", 1, "E3", "Why did the clinic send the message?", ["To remind Mr. Wong about an appointment", "To cancel an appointment", "To change the clinic's phone number", "To ask Mr. Wong to pay"], "This is a reminder of your appointment",
   {"B": "ไม่ได้ยกเลิก", "C": "ไม่ได้เปลี่ยนเบอร์", "D": "ไม่ได้พูดถึงการจ่ายเงิน"}, "reminder = เตือน", S, "purpose"),
  ("B", 3, "E4", "What should Mr. Wong do if he cannot come?", ["Come on Wednesday", "Call the clinic by Monday", "Go to the clinic at 2:30", "Send a text message"], "นัดวันอังคาร โทรล่วงหน้า 1 วัน = ภายในวันจันทร์",
   {"A": "ไม่ได้ให้มาวันพุธ", "C": "ถ้ามาไม่ได้ก็ไม่ต้องไป", "D": "ให้โทร ไม่ใช่ส่งข้อความ"}, "one day before Tuesday = by Monday", M, "paraphrase"),
  ("D", 2, "E2", "When is the appointment?", ["Monday morning", "March 2", "Tuesday morning", "Tuesday afternoon"], "Tuesday, March 4, at 2:30 p.m. = บ่ายวันอังคาร",
   {"A": "วันผิด", "B": "วันที่ผิด", "C": "2:30 p.m. เป็นช่วงบ่าย"}, "p.m. = หลังเที่ยง", N, "detail")]),
]
S11_SHEET = """
# S11 เอกสารสรุป: อ่านป้าย ประกาศ และข้อความสั้น

## ขั้นตอน 3 ขั้น
1. **อ่านคำถามก่อน** ขีดคำสำคัญ (When / Where / How much / Why)
2. **Scan** หาเฉพาะข้อมูลที่ถาม: เวลา วันที่ สถานที่ ราคา ชื่อ
3. **เทียบความหมาย** ไม่ใช่เทียบคำ ตัวเลือกที่ถูกมักใช้คำอื่นแต่ความหมายเท่ากัน

## คำบนป้ายที่เจอบ่อย
| ป้าย | ความหมาย |
|---|---|
| No parking / No smoking | ห้ามจอด / ห้ามสูบ |
| Staff only | เฉพาะพนักงาน |
| Please do not enter | กรุณาอย่าเข้า |
| Closed for cleaning | ปิดทำความสะอาด |
| 50% off / Sale | ลดครึ่งราคา |
| Free | ฟรี (cost nothing) |

## คำต่างแต่ความหมายเดียวกัน
free = cost nothing · staff = workers / employees · keep = save · over 1,000 = more than 1,000 · Mon–Fri = weekdays · repair = fix

## ทริค
- คำถาม Why did ... send / What is ... about → คำตอบอยู่ 1–2 ประโยคแรก
- คำถาม should / must → หาประโยค Please...
- How long → นับเวลาหรือวันจากต้นถึงท้าย
"""
S11_VIDEO = """
# S11 วิดีโอ: "อ่านป้ายและข้อความสั้นใน 1 นาที" (ยาวประมาณ 6 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย ภาพป้ายจริงที่วาดใหม่ ไฮไลต์คำบนจอ
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 14 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:30 | Hook | "ไม่ต้องอ่านทุกคำ อ่านคำถามก่อน แล้วไปหาแค่ตัวเลขหรือชื่อที่ถาม" | ป้าย NO PARKING |
| 0:30–1:40 | คำบนป้าย (E1) | No + คำนาม / Staff only / Please do not | ตารางป้าย |
| 1:40–2:50 | Scan ประกาศ (E2, E5) | หาเวลา สถานที่ ราคา และคิดเลขช่วงเวลา | ไฮไลต์ตัวเลข |
| 2:50–3:40 | แชทและอีเมล (E3) | ใครเขียน ถึงใคร ต้องการอะไร | ฟองแชท |
| 3:40–4:20 | คำต่างความหมายเดียวกัน (E4) | free = cost nothing · staff = workers | การ์ดจับคู่ |
| 4:20–5:30 | สาธิต 3 ข้อ | ทำข้อ G1-2, G2-3, G4-2 | ตัวจับเวลา |
| 5:30–6:00 | สรุป | "อ่านคำถามก่อน scan เทียบความหมาย ต่อไปแบบฝึก 14 ข้อ" | ปุ่ม "เริ่มแบบฝึก" |
"""

# ============================================================ S12 review + exit test
S12_SHEET = """
# S12 เอกสารสรุป: ทบทวนทั้งคอร์ส + แบบทดสอบจบคอร์ส

**บทสุดท้ายของ Starter:** ทวนจุดที่พลาดบ่อยจาก S01–S11 แล้วทำแบบทดสอบ 30 ข้อ 30 นาที ผ่าน 21 ข้อ = พร้อมเรียน TOEIC Foundation

## 10 จุดที่พลาดบ่อยที่สุด
| จุด | ถูก | ผิด | บท |
|---|---|---|---|
| everyone | Everyone **is** here. | Everyone are here. | S01 |
| an + เสียงสระ | **an** hour, **an** engineer | a hour | S03 |
| นามนับไม่ได้ | some information | an information / informations | S03 |
| he / she + V-s | She **works** here. | She work here. | S04 |
| doesn't + V1 | She doesn't **drink**. | She doesn't drinks. | S04 |
| มีกริยาแท้ใช้ Do | **Do** you work...? | Are you work...? | S04 |
| people = พหูพจน์ | There **are** a lot of people. | There is a lot of people. | S07 |
| can + V1 | He can **speak**. | He can speaks. / can to speak | S08 |
| didn't + V1 | I didn't **go**. | I didn't went. | S09 |
| ตอบคำขอ | Sure. / Yes, please. | Yes, I could. / I like tea. | S10 |

## แบบทดสอบจบคอร์ส
| หมวด | ข้อ | ทวนบท |
|---|---|---|
| ไวยากรณ์ | 12 | S01, S03, S04, S07, S08, S09 |
| คำศัพท์ | 8 | S06 |
| บทสนทนา | 5 | S02, S05, S10 |
| การอ่าน | 5 | S11 |

## อ่านผล
- **ผ่าน 21 ข้อขึ้นไป:** เริ่ม TOEIC Foundation ได้เลย ทำแบบทดสอบวัดระดับ 15 ข้อในหน้าแรกอีกครั้งเพื่อดูเส้นทางเรียนใหม่
- **16–20 ข้อ:** ทวนบทของหมวดที่ได้ % ต่ำสุด 2–3 วัน แล้วทำใหม่
- **ต่ำกว่า 16 ข้อ:** เรียนแบบฝึกของบทในหมวดที่อ่อนอีกรอบ ก่อนทำแบบทดสอบใหม่

## เช็กลิสต์
- [ ] ดูตาราง 10 จุดพลาดบ่อย
- [ ] ทำแบบทดสอบ 30 ข้อในเวลา
- [ ] อ่านเฉลยทุกข้อที่ผิด
"""
S12_VIDEO = """
# S12 วิดีโอ: "พร้อมไป TOEIC หรือยัง? ทวน 10 จุดแล้ววัดผล" (ยาวประมาณ 6 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย การ์ดถูก-ผิด 10 ใบ และหน้าผลสอบตัวอย่าง
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบทดสอบจบคอร์ส 30 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:30 | Hook | "4 สัปดาห์ที่ผ่านมา เราปูพื้นครบแล้ว วันนี้มาดูว่าพร้อมไป TOEIC Foundation หรือยัง" | ปฏิทิน 4 สัปดาห์ |
| 0:30–3:30 | ทวน 10 จุดพลาดบ่อย | ไล่การ์ดถูก-ผิดทีละใบ ให้ผู้เรียนตอบในใจก่อนเฉลย | การ์ด 10 ใบ |
| 3:30–4:30 | วิธีทำแบบทดสอบ | 30 ข้อ 30 นาที ไม่เว้นว่าง ข้อไหนไม่แน่ใจข้ามไปก่อน | นาฬิกา 30 นาที |
| 4:30–5:30 | อ่านผลและทำต่อ | ผ่าน 21 → Foundation · 16–20 → ทวนหมวดอ่อน · ต่ำกว่า 16 → ทำแบบฝึกซ้ำ | ตารางผลตัวอย่าง |
| 5:30–6:00 | สรุป | "ขอให้ผ่าน แล้วเจอกันใน TOEIC Foundation" | ปุ่ม "เริ่มแบบทดสอบ" |

## โน้ตการผลิต
- แบบทดสอบ ST-001 เป็นข้อใหม่ ไม่ซ้ำกับแบบฝึกในบท
"""

# ============================================================ ST-001 exit test (30 items)
def st_item(n, section, qtype, lvl, key, kind, text, opts, why, notes, trick, tl):
    assert set(notes) == set("ABCD") - {key} and len(set(opts)) == 4, n
    d = {"item_id": f"ST-001-{n:02d}", "n": n, "section": section, "question_type": qtype, "difficulty_level": lvl, "cefr": CEFR[lvl],
         "domain": "office_general", "options": dict(zip("ABCD", opts)), "key": key, "rationale_th": why, "distractor_notes_th": notes,
         "trick_th": trick, "trick_level": tl, "status": "draft", "pool": "starter_exit"}
    if kind == "stem":
        assert text.count("______") == 1, n
        d["stem"] = text
    else:
        d["question"] = text
    return d

G = "grammar"
ST_ITEMS = [
 st_item(1, G, "verb_to_be", 1, "B", "stem", "My sister ______ a teacher.", ["are", "is", "am", "be"], "My sister คนเดียว ใช้ is", {"A": "are ใช้กับพหูพจน์", "C": "am ใช้กับ I", "D": "be ต้องผันก่อน"}, "ประธานคนเดียว → is", S),
 st_item(2, G, "there_is", 1, "D", "stem", "There ______ five people in my team.", ["is", "am", "be", "are"], "five people พหูพจน์ ใช้ are", {"A": "is ใช้กับเอกพจน์", "B": "am ใช้กับ I", "C": "be ต้องผันก่อน"}, "people → are", S),
 st_item(3, G, "present_simple", 1, "A", "stem", "He ______ to work by bus every day.", ["goes", "go", "going", "is go"], "every day + he → goes", {"B": "he ต้องเติม es", "C": "ต้องมี is", "D": "is ใช้คู่กับ V1 ไม่ได้"}, "he + every day → V-s", S),
 st_item(4, G, "past_simple", 2, "C", "stem", "I ______ my keys yesterday, so I couldn't open the door.", ["lose", "loses", "lost", "losed"], "yesterday → V2 lose → lost", {"A": "ปัจจุบัน", "B": "ปัจจุบัน", "D": "ไม่มีรูป losed"}, "yesterday → V2", S),
 st_item(5, G, "present_simple", 2, "B", "stem", "______ you like coffee?", ["Are", "Do", "Does", "Is"], "like เป็นกริยาแท้ ประธาน you ใช้ Do", {"A": "Are ใช้คู่กับ V1 ไม่ได้", "C": "Does ใช้กับ he / she / it", "D": "Is ใช้คู่กับ V1 ไม่ได้"}, "มีกริยาแท้ → Do / Does", S),
 st_item(6, G, "present_continuous", 2, "A", "stem", "We are ______ for the train now.", ["waiting", "wait", "waits", "waited"], "are + V-ing", {"B": "หลัง are ต้องเป็น V-ing", "C": "หลัง are ต้องเป็น V-ing", "D": "หลัง are ต้องเป็น V-ing"}, "are + now → V-ing", S),
 st_item(7, G, "can", 2, "C", "stem", "She can ______ very fast.", ["types", "typing", "type", "to type"], "can + V1", {"A": "ไม่เติม s", "B": "ไม่ใช้ V-ing", "D": "ไม่มี to"}, "can + V1", S),
 st_item(8, G, "past_simple", 2, "D", "stem", "I didn't ______ the email until this morning.", ["saw", "sees", "seeing", "see"], "didn't + V1", {"A": "หลัง didn't ไม่ใช้ V2", "B": "ไม่เติม s", "C": "ไม่ใช้ V-ing"}, "didn't + V1", S),
 st_item(9, G, "prepositions", 2, "B", "stem", "Please put the cups ______ the table.", ["at", "on", "between", "of"], "วางบนโต๊ะ on", {"A": "at ใช้กับจุด", "C": "between ต้องมี 2 อย่าง", "D": "of ไม่บอกตำแหน่ง"}, "บนผิว → on", S),
 st_item(10, G, "articles", 2, "C", "stem", "Don't forget to take ______ umbrella. It's raining.", ["a", "these", "an", "those"], "umbrella เสียงสระ ใช้ an", {"A": "a ใช้กับเสียงพยัญชนะ", "B": "these ใช้กับพหูพจน์", "D": "those ใช้กับพหูพจน์"}, "เสียงสระ → an", S),
 st_item(11, G, "past_simple", 3, "A", "stem", "The children ______ at school yesterday.", ["were", "was", "are", "is"], "children พหูพจน์ + อดีต → were", {"B": "was ใช้กับเอกพจน์", "C": "ปัจจุบัน", "D": "ปัจจุบันและเอกพจน์"}, "พหูพจน์ + yesterday → were", S),
 st_item(12, G, "present_simple", 3, "D", "stem", "My manager ______ like long meetings.", ["don't", "isn't", "aren't", "doesn't"], "My manager เอกพจน์ + กริยาแท้ like → doesn't", {"A": "don't ใช้กับพหูพจน์", "B": "isn't ใช้คู่กับ V1 ไม่ได้", "C": "aren't ใช้คู่กับ V1 ไม่ได้"}, "เอกพจน์ + กริยาแท้ → doesn't", S),
 st_item(13, "vocabulary", "vocabulary", 1, "C", "stem", "Please write your name on this ______.", ["elevator", "canteen", "form", "parking lot"], "เขียนชื่อในแบบฟอร์ม", {"A": "ลิฟต์", "B": "โรงอาหาร", "D": "ที่จอดรถ"}, "write your name → form", M),
 st_item(14, "vocabulary", "vocabulary", 1, "A", "stem", "The ______ cooks the food in the restaurant.", ["chef", "driver", "accountant", "receptionist"], "คนทำอาหาร = chef", {"B": "คนขับรถ", "C": "นักบัญชี", "D": "พนักงานต้อนรับ"}, "cooks → chef", M),
 st_item(15, "vocabulary", "vocabulary", 2, "D", "stem", "Can I have the ______, please? I want to pay.", ["menu", "chair", "table", "bill"], "จะจ่ายเงินจึงขอใบเรียกเก็บเงิน bill", {"A": "เมนูใช้ตอนสั่ง", "B": "เก้าอี้", "C": "โต๊ะ"}, "pay → bill", M),
 st_item(16, "vocabulary", "vocabulary", 2, "B", "stem", "The meeting is in ______ 204.", ["floor", "room", "desk", "lobby"], "ห้อง 204", {"A": "ไม่มีชั้นที่ 204", "C": "โต๊ะไม่ใช้จัดประชุม", "D": "ล็อบบี้ไม่มีเลข"}, "ตัวเลข 3 หลัก → room", M),
 st_item(17, "vocabulary", "vocabulary", 2, "A", "stem", "My office is on the tenth floor, so I take the ______.", ["elevator", "canteen", "receipt", "envelope"], "ชั้น 10 ขึ้นลิฟต์", {"B": "โรงอาหาร", "C": "ใบเสร็จ", "D": "ซอง"}, "floor + take → elevator", M),
 st_item(18, "vocabulary", "vocabulary", 3, "C", "stem", "Please ______ here and here. Then the contract is complete.", ["print", "order", "sign", "book"], "สัญญาสมบูรณ์เมื่อเซ็น", {"A": "พิมพ์", "B": "สั่ง", "D": "จอง"}, "contract → sign", M),
 st_item(19, "vocabulary", "vocabulary", 3, "D", "stem", "The ______ wants to return the shoes because they are too small.", ["engineer", "chef", "driver", "customer"], "คนคืนสินค้าคือลูกค้า", {"A": "วิศวกร", "B": "พ่อครัว", "C": "คนขับรถ"}, "return + shoes → customer", M),
 st_item(20, "vocabulary", "vocabulary", 3, "B", "stem", "I'd like to ______ a room for two nights.", ["sign", "book", "print", "repair"], "จองห้อง book a room", {"A": "เซ็น", "C": "พิมพ์", "D": "ซ่อม"}, "book a room = จองห้อง", M),
 st_item(21, "conversation", "conversation_fill", 1, "A", "stem", "A: How much is this bag?\nB: ______", ["It's 450 baht.", "It's black.", "It's on the shelf.", "It's a big bag."], "How much → ราคา", {"B": "สี", "C": "ตำแหน่ง", "D": "ทวนคำ bag"}, "How much → ราคา", S),
 st_item(22, "conversation", "conversation_fill", 2, "C", "stem", "A: Would you like some cake?\nB: ______ I'm on a diet.", ["Yes, please.", "I'd love to.", "No, thanks.", "Here you are."], "กำลังลดน้ำหนัก จึงปฏิเสธ", {"A": "ตอบรับ ขัดกับ on a diet", "B": "ตอบรับ ขัดกับ on a diet", "D": "ใช้ตอนยื่นของให้"}, "ดูประโยคหลังช่องก่อนว่าตอบรับหรือปฏิเสธ", N),
 st_item(23, "conversation", "conversation_fill", 2, "B", "stem", "A: Where is the meeting room?\nB: ______", ["At two o'clock.", "On the third floor.", "With Mr. Kim.", "For one hour."], "Where → สถานที่", {"A": "เวลา", "C": "บุคคล", "D": "ระยะเวลา"}, "Where → สถานที่", S),
 st_item(24, "conversation", "conversation_fill", 3, "D", "stem", "A: Can you help me with my bag?\nB: ______", ["Yes, I can help.", "It's heavy.", "I bought it.", "Sure, no problem."], "ขอร้อง ตอบ Sure", {"A": "ไม่เป็นธรรมชาติ", "B": "บอกลักษณะ", "C": "ไม่เกี่ยว"}, "Can you...? → Sure", N),
 st_item(25, "conversation", "conversation_fill", 3, "A", "stem", "A: When does the shop open?\nB: ______", ["At nine o'clock.", "In the mall.", "It's open.", "For ten hours."], "When → เวลา", {"B": "สถานที่", "C": "ทวนคำ open", "D": "ระยะเวลา"}, "When → at + เวลา", S),
]
R1 = [st_item(26, "reading", "detail", 1, "B", "q", "Who can use the fitness room for free?", ["Everyone in the city", "Hotel guests", "Hotel staff only", "Children"], "Free for all hotel guests", {"A": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึงพนักงาน", "D": "ไม่ได้กล่าวถึง"}, "free for → ใคร", S),
      st_item(27, "reading", "detail", 2, "C", "q", "What can people drink in the fitness room?", ["Coffee", "Juice", "Water", "Nothing"], "No food or drinks except water", {"A": "ห้าม", "B": "ห้าม", "D": "น้ำดื่มได้"}, "except = ยกเว้น", M),
      st_item(28, "reading", "detail", 2, "D", "q", "What time does the fitness room close?", ["6 a.m.", "6 p.m.", "10 a.m.", "10 p.m."], "Open 6 a.m. – 10 p.m.", {"A": "เวลาเปิด", "B": "ไม่ได้กล่าวถึง", "C": "สลับ a.m."}, "ตัวเลขหลังขีด = เวลาปิด", S)]
R2 = [st_item(29, "reading", "purpose", 2, "A", "q", "Why did Anan write the email?", ["To say a printer is not working", "To order a new printer", "To ask Ploy to fix the printer", "To invite Ploy to a meeting"], "The printer ... is broken", {"B": "ไม่ได้สั่งใหม่", "C": "ช่างเป็นคนซ่อม", "D": "ไม่ได้เชิญประชุม"}, "broken = not working", M),
      st_item(30, "reading", "detail", 3, "C", "q", "What should Ploy do before Thursday?", ["Fix the printer", "Call the IT department", "Use another printer", "Buy some paper"], "Until then, please use the printer on the 3rd floor", {"A": "ช่างจะซ่อม", "B": "ไม่ได้ให้โทร", "D": "ไม่ได้กล่าวถึง"}, "Until then + Please ... → สิ่งที่ต้องทำ", M)]
ST_SETS = [
 {"group_id": "ST-001-R1", "section": "reading", "passages": [{"passage_type": "sign", "body": "FITNESS ROOM\nOpen: 6 a.m. – 10 p.m. every day\nFree for all hotel guests\nPlease bring a towel and wear sports shoes.\nNo food or drinks except water."}], "items": R1},
 {"group_id": "ST-001-R2", "section": "reading", "passages": [{"passage_type": "email", "body": "Hi Ploy,\nThe printer on our floor is broken. A technician will come to fix it on Thursday morning. Until then, please use the printer on the 3rd floor.\nThanks,\nAnan (IT Department)"}], "items": R2},
]
ST_META = {
    "mode": "pass", "title": "แบบทดสอบจบคอร์ส Starter", "src": "st-exit", "goal": "TOEIC",
    "bar": "EZPZ Starter · แบบทดสอบจบคอร์ส 30 ข้อ 30 นาที · ผ่าน 21 ข้อ",
    "note": "ข้อสอบชุดนี้ EZPZ แต่งขึ้นใหม่ ไม่ซ้ำกับแบบฝึกในบท ผลใช้ดูว่าพร้อมเรียน TOEIC Foundation หรือยัง",
    "pass_head": "พร้อมเรียน TOEIC Foundation แล้ว",
    "pass_advice": "พื้นฐานแน่นพอแล้ว เริ่ม TOEIC Foundation ได้เลย ทำแบบทดสอบวัดระดับ 15 ข้อในหน้าแรกอีกครั้งเพื่อดูเส้นทางเรียนใหม่",
    "near_head": "เกือบพร้อมแล้ว",
    "near_advice": "ทวนบทของหมวดที่ได้ % ต่ำสุดในตารางด้านล่าง 2–3 วัน แล้วทำแบบทดสอบนี้ใหม่",
    "low_head": "ควรทวนพื้นฐานอีกรอบ",
    "low_advice": "ทำแบบฝึกของบทในหมวดที่อ่อนอีกรอบ (ตารางด้านล่างลิงก์ไปที่บท) แล้วค่อยทำแบบทดสอบใหม่",
    "near_from": 16,
    "error_note": "ข้อสอบ 30 ข้อคลาดเคลื่อนได้ประมาณ ±3 ข้อ ใช้ดูความพร้อมคร่าว ๆ",
    "lessons": {"grammar": "S01, S03, S04, S07, S08, S09", "vocabulary": "S06", "conversation": "S02, S05, S10", "reading": "S11"},
}


def write_exit():
    allit = ST_ITEMS + R1 + R2
    assert [i["n"] for i in allit] == list(range(1, 31))
    print("ST-001", len(allit), dict(sorted(Counter(i["key"] for i in allit).items())))
    s = {"set_id": "ST-001", "exam": "starter_exit", "version": 1, "created": "2026-11-27", "minutes": 30, "pass_items": 21,
         "note": "EZPZ Starter exit test (S12). New items, not used in any lesson.",
         "sections": [["grammar", "ไวยากรณ์"], ["vocabulary", "คำศัพท์"], ["conversation", "บทสนทนา"], ["reading", "การอ่าน"]],
         "meta": ST_META, "items": ST_ITEMS, "sets": ST_SETS}
    d = Path(ROOT) / "items" / "starter"
    d.mkdir(parents=True, exist_ok=True)
    (d / "ST-001.json").write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    write(ROOT, "S10", S10_SHEET, S10_VIDEO, S10_RULES, response_items("STR-S10-P", "office_daily", S10_P), response_items("STR-S10-M", "office_daily", S10_M), kind="listening")
    write(ROOT, "S11", S11_SHEET, S11_VIDEO, S11_RULES, reading_sets("STR-S11-P", "signs_notices", S11_PSETS), reading_sets("STR-S11-M", "signs_notices", S11_MSETS), kind="reading")
    d = Path(ROOT) / "course" / "toeic-starter" / "lessons" / "S12"
    d.mkdir(parents=True, exist_ok=True)
    (d / "sheet.md").write_text(S12_SHEET.strip() + "\n", encoding="utf-8")
    (d / "video-script.md").write_text(S12_VIDEO.strip() + "\n", encoding="utf-8")
    write_exit()
