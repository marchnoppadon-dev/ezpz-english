"""TOEIC Booster B15 (Part 4 implied meaning), B16 (sheet + video) + exit test items/booster/BT-001.json.
Usage: python -X utf8 <this> <repo root>"""
import json
import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from bt_common import p4, write, CEFR

ROOT = sys.argv[1]
S, N, M, T = "solve", "narrow", "meaning", "strategy"

B15_RULES = {
    "L1": "Why does the speaker say \"...\"? → ประโยคก่อน-หลัง: เปรียบเทียบเพื่อชี้ปัญหา · เตือน · แนะนำ · ให้กำลังใจ",
    "L2": "What will listeners do next / be asked to do? → ประโยคท้าย (After that, ... / Before then, please... / follow me)",
    "L3": "What does the speaker imply? → รวมข้อมูล (we can't wait for late passengers → คนมาช้าจะถูกทิ้ง)",
    "L4": "ประเภททอล์กที่ยากขึ้น: ข่าวท้องถิ่น · ทัวร์ · ประกาศเปลี่ยนแผน · ข้อความเสียงที่เสนอทางเลือก",
    "L5": "กราฟิกแบบ 'ขั้นถัดไป': the next package up / one floor above us → นับจากตำแหน่งที่ได้ยิน",
}
G_CAT = {"type": "table", "title": "Catering Packages", "columns": ["Package", "Price per person"],
         "rows": [["Basic", "$18"], ["Standard", "$25"], ["Premium", "$32"], ["Deluxe", "$40"]]}
G_DIR = {"type": "directory", "title": "Building Directory", "columns": ["Floor", "Department"],
         "rows": [["2", "Accounting"], ["3", "Human Resources"], ["4", "IT Support"], ["5", "Legal"]]}
B15_P = [
 ("T01", "meeting_excerpt", ("F", "UK"), [
   "Thanks for coming, everyone. I want to talk about the customer survey results.",
   "Overall, ratings went up, but many people commented on our delivery times.",
   "Now, our competitor guarantees delivery in two days. We currently take five.",
   "So I've asked the logistics team to look into a new courier service. They'll present their findings at next Monday's meeting.",
   "Before then, please read through the survey comments I've shared in the team folder."], None, [
  ("A", 5, "L4", "What is the talk mainly about?", ["Customer survey results", "A new product", "Staff training", "An office move"], "talk about the customer survey results", {"B": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "หัวข้อในประโยคแรก", S, "main_topic"),
  ("B", 7, "L1", "Why does the speaker say, \"our competitor guarantees delivery in two days\"?", ["To praise a partner company", "To show that their own delivery is too slow", "To announce a new service", "To suggest hiring the competitor"], "ประโยคถัดไป We currently take five = เทียบเพื่อชี้ว่าช้า",
   {"A": "คู่แข่ง ไม่ใช่พาร์ทเนอร์", "C": "ไม่ได้ประกาศบริการใหม่", "D": "จะหาบริษัทขนส่งใหม่ ไม่ใช่จ้างคู่แข่ง"}, "เปรียบเทียบกับคู่แข่ง → ชี้ปัญหาของตัวเอง", N, "implication"),
  ("C", 6, "L2", "What are listeners asked to do before Monday?", ["Contact a courier", "Prepare a presentation", "Read survey comments", "Call customers"], "Before then, please read through the survey comments",
   {"A": "ทีมโลจิสติกส์ทำ", "B": "ทีมโลจิสติกส์นำเสนอ", "D": "ไม่ได้กล่าวถึง"}, "Before then, please... → สิ่งที่ผู้ฟังต้องทำ", S, "request")]),
 ("T02", "news_report", ("M", "US"), [
   "And now for local business news. Bay City's oldest bookstore, Page and Quill, will close its doors at the end of the month after sixty years.",
   "Owner Ruth Kim says rising rent made it impossible to stay at its current downtown location.",
   "But fans shouldn't worry too much. Kim plans to reopen in a smaller space near the university next spring, with a café inside.",
   "Until the store closes, all books are forty percent off."], None, [
  ("D", 6, "L4", "What is the news report mainly about?", ["A university event", "A new café chain", "A city rent law", "A change at a local bookstore"], "ร้านหนังสือปิดที่เดิมและจะเปิดใหม่",
   {"A": "มหาวิทยาลัยเป็นที่ตั้งใหม่", "B": "คาเฟ่อยู่ในร้านใหม่", "C": "ค่าเช่าเป็นเหตุผล ไม่ใช่กฎหมาย"}, "ข่าว → ประโยคแรกบอกเรื่องหลัก", N, "main_topic"),
  ("A", 7, "L1", "Why does the speaker say, \"fans shouldn't worry too much\"?", ["The store will reopen elsewhere", "The rent will be lowered", "Books will be sold online", "The owner will retire"], "ประโยคหลัง: จะเปิดใหม่ใกล้มหาวิทยาลัย",
   {"B": "ค่าเช่าขึ้น", "C": "ไม่ได้กล่าวถึง", "D": "เจ้าของจะเปิดร้านใหม่"}, "ประโยคปลอบใจ → ข่าวดีในประโยคถัดไป", N, "implication"),
  ("B", 5, "L5", "What is offered until the store closes?", ["Free coffee", "A discount on books", "Free delivery", "Membership cards"], "all books are forty percent off", {"A": "คาเฟ่อยู่ร้านใหม่", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "percent off = discount", M, "detail")]),
 ("T03", "tour", ("F", "AU"), [
   "Before we go into the next gallery, a quick reminder: flash photography isn't allowed in there, because it can damage the old paintings.",
   "The gallery is also quite dark, so watch your step on the way in.",
   "We'll spend about twenty minutes inside. After that, we'll head to the gift shop, where you can use the coupon you got with your ticket.",
   "OK, follow me, please."], None, [
  ("C", 5, "L4", "Where most likely are the listeners?", ["At a photography class", "At a theater", "At a museum", "At an airport shop"], "gallery, old paintings = พิพิธภัณฑ์", {"A": "ถ่ายรูปเป็นข้อห้าม", "B": "ไม่ได้กล่าวถึง", "D": "ร้านของที่ระลึกในพิพิธภัณฑ์"}, "gallery + paintings → museum", S, "location"),
  ("D", 6, "L1", "Why does the speaker mention that the gallery is dark?", ["To explain why photos are bad", "To ask for a flashlight", "To recommend a different gallery", "To warn listeners to be careful"], "so watch your step = ระวัง",
   {"A": "เหตุผลห้ามแฟลชคือภาพเสียหาย", "B": "ไม่ได้ขอไฟฉาย", "C": "ไม่ได้แนะนำห้องอื่น"}, "so + คำสั่ง → เตือน", N, "implication"),
  ("B", 5, "L2", "What will listeners do after the gallery?", ["Take photos", "Visit the gift shop", "Buy tickets", "Watch a film"], "After that, we'll head to the gift shop", {"A": "ห้ามแฟลช", "C": "มีตั๋วแล้ว", "D": "ไม่ได้กล่าวถึง"}, "After that → สิ่งที่ทำต่อ", S, "next_action")]),
 ("T04", "voicemail", ("M", "CA"), [
   "Hi Sophie, it's Mark from Eastgate Events, about your company dinner on the fifteenth.",
   "You asked for the Standard package, but it doesn't include dessert, and you mentioned that dessert was important to your team.",
   "The next package up does include it, and it's only seven dollars more per person.",
   "I'll hold the booking until Friday. Let me know which one you'd like."], G_CAT, [
  ("A", 5, "L4", "Why is the speaker calling?", ["To discuss a catering choice", "To confirm a payment", "To cancel an event", "To change a date"], "แพ็กเกจที่เลือกไม่มีของหวาน เสนออีกแพ็กเกจ",
   {"B": "ไม่ได้กล่าวถึง", "C": "ไม่ได้ยกเลิก", "D": "วันที่เดิม"}, "voicemail → เหตุผลที่โทรใน 2 ประโยคแรก", S, "purpose"),
  ("C", 7, "L5", "Look at the graphic. Which price does the speaker recommend?", ["$18", "$25", "$32", "$40"], "ขั้นถัดจาก Standard ($25) คือ Premium $32 (+$7)",
   {"A": "Basic", "B": "Standard ที่ไม่มีของหวาน", "D": "Deluxe ไม่ใช่ขั้นถัดไป"}, "the next package up → แถวถัดไปในตาราง (ยืนยันด้วย +$7)", N, "graphic"),
  ("D", 5, "L2", "What will the speaker do until Friday?", ["Send a menu", "Visit the venue", "Prepare a sample", "Hold the booking"], "I'll hold the booking until Friday", {"A": "ไม่ได้กล่าวถึง", "B": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง"}, "until Friday → ประโยคที่มีคำนี้", S, "next_action")]),
]
B15_M = [
 ("T01", "announcement", ("F", "US"), [
   "Attention, all staff. The fire alarm test scheduled for this afternoon has been moved to tomorrow at ten a.m.",
   "The technicians are still waiting for a replacement part.",
   "When the alarm sounds tomorrow, you do not need to leave the building. It will last about two minutes.",
   "However, please make sure all hallway doors are kept clear today, as the inspectors may arrive early to check them."], None, [
  ("D", 5, "L4", "What has been changed?", ["The location of a meeting", "The office hours", "A safety rule", "The time of an alarm test"], "ทดสอบสัญญาณไฟไหม้เลื่อนเป็นพรุ่งนี้", {"A": "ไม่ได้กล่าวถึง", "B": "ไม่ได้กล่าวถึง", "C": "ไม่ได้เปลี่ยนกฎ"}, "has been moved → สิ่งที่เปลี่ยน", S, "main_topic"),
  ("B", 6, "L3", "Why was the test moved?", ["The inspectors were sick", "A part has not arrived", "The building was closed", "Staff were busy"], "still waiting for a replacement part", {"A": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "still waiting for = has not arrived", M, "reason"),
  ("C", 6, "L2", "What are listeners asked to do today?", ["Leave the building", "Call the technicians", "Keep hallway doors clear", "Test the alarms"], "please make sure all hallway doors are kept clear today", {"A": "ไม่ต้องออกจากอาคาร", "B": "ไม่ได้กล่าวถึง", "D": "ช่างทดสอบ"}, "However, please... today", S, "request")]),
 ("T02", "tour", ("M", "UK"), [
   "Good morning, and welcome aboard the Riverside Ferry tour. The trip will take about ninety minutes.",
   "On your left, you'll see the old customs house, built in 1880. It's now a popular restaurant, so if you're hungry later, I'd recommend it.",
   "We'll make one stop at Lotus Island, where you'll have thirty minutes to explore.",
   "Please be back on the boat by eleven fifteen, because we can't wait for late passengers."], None, [
  ("C", 5, "L5", "How long is the tour?", ["Thirty minutes", "About an hour", "About ninety minutes", "Two hours"], "about ninety minutes", {"A": "เวลาเดินเกาะ", "B": "ไม่ถูก", "D": "ไม่ถูก"}, "ระวังตัวเลขอื่นในทอล์ก (30 นาที)", S, "detail"),
  ("A", 6, "L1", "Why does the speaker say, \"if you're hungry later, I'd recommend it\"?", ["To suggest a place to eat", "To announce lunch on the boat", "To explain the history of a building", "To sell tickets"], "อาคารเป็นร้านอาหาร แนะนำให้ไปกิน",
   {"B": "ไม่มีอาหารบนเรือ", "C": "ประวัติพูดก่อนหน้า ไม่ใช่เหตุผลของประโยคนี้", "D": "ไม่ได้ขายตั๋ว"}, "I'd recommend = แนะนำ", S, "implication"),
  ("B", 7, "L3", "What does the speaker imply about late passengers?", ["They will pay a fee", "They will be left behind", "They can take a bus", "They will get a refund"], "we can't wait for late passengers = คนมาช้าจะถูกทิ้ง",
   {"A": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "imply → แปลงข้อมูล (can't wait → left behind)", N, "inference")]),
 ("T03", "instructions", ("F", "AU"), [
   "Welcome to your first day at Norton and Lee. I'm Priya from Human Resources.",
   "This morning you'll fill out some forms with me here, and then you'll need to collect your laptop.",
   "The team that handles computers is one floor above us.",
   "After lunch, your managers will meet you in the lobby to show you around."], G_DIR, [
  ("D", 5, "L4", "Who most likely are the listeners?", ["Job applicants", "Clients", "Visitors from another company", "New employees"], "your first day = พนักงานใหม่", {"A": "ได้งานแล้ว", "B": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง"}, "first day → new employees", S, "listeners"),
  ("C", 7, "L5", "Look at the graphic. Which floor will the listeners go to for their laptops?", ["2", "3", "4", "5"], "HR อยู่ชั้น 3 ทีมคอมพิวเตอร์อยู่ชั้นถัดขึ้นไป = ชั้น 4",
   {"A": "Accounting", "B": "ชั้นของ HR ที่อยู่ตอนนี้", "D": "สองชั้นขึ้นไป"}, "one floor above us → หาชั้นของ 'us' (HR) ก่อน แล้ว +1", N, "graphic"),
  ("A", 5, "L2", "What will happen after lunch?", ["Managers will meet the listeners", "Forms will be collected", "A training session will start", "Laptops will be returned"], "After lunch, your managers will meet you", {"B": "ตอนเช้า", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "After lunch → ประโยคท้าย", S, "next_action")]),
]
B15_SHEET = """
# B15 เอกสารสรุป: Part 4 ความหมายแฝงและสิ่งที่จะเกิดต่อ

| คำถาม | หาที่ไหน | ตัวอย่าง |
|---|---|---|
| Why does the speaker say "..."? (L1) | ประโยคถัดไปมักอธิบาย | "competitor ... two days" → "We take five" = ชี้ว่าช้า |
| imply (L3) | แปลงข้อมูล | can't wait for late passengers → ถูกทิ้ง |
| next / asked to do (L2) | ประโยคท้าย | Before then, please read... · After that, gift shop |
| กราฟิกขั้นถัดไป (L5) | หาจุดเริ่มก่อน แล้วนับ | next package up from Standard → Premium · one floor above HR → 4 |

## เจตนา 5 แบบที่ออกบ่อยในข้อ Why does the speaker say
1. ชี้ปัญหา (เทียบกับคู่แข่ง)
2. ปลอบใจ / บอกข่าวดีตามมา (shouldn't worry too much)
3. เตือน (it's dark → watch your step)
4. แนะนำ (I'd recommend it)
5. ขอความร่วมมือ (please...)

## ทริค
ข้อ "Why does the speaker say" ให้อ่านประโยคในเครื่องหมายคำพูดก่อนเสียงเริ่ม และรอฟัง**ประโยคถัดไป** ซึ่งมักบอกคำตอบ
"""
B15_VIDEO = """
# B15 วิดีโอ: "ฟังเจตนา ไม่ใช่แค่คำ: Part 4 ข้อยาก" (ยาวประมาณ 8 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย เล่นทอล์กพร้อมลูกศรชี้ประโยคถัดไป
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 4 ทอล์ก

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "คู่แข่งส่งของ 2 วัน ผู้พูดไม่ได้ชมคู่แข่ง แต่กำลังบอกว่าเราช้า" | ประโยคในเครื่องหมายคำพูด |
| 0:40–2:40 | เจตนา 5 แบบ (L1) | ไล่ตัวอย่างทีละแบบ | การ์ด 5 ใบ |
| 2:40–3:40 | imply และ next (L2–L3) | แปลงข้อมูล · ประโยคท้าย | ลูกศร |
| 3:40–4:40 | กราฟิกขั้นถัดไป (L5) | หาจุดเริ่มแล้วนับ | ตาราง |
| 4:40–7:20 | สาธิต T01 + T04 | ตอบทันทีที่ได้ยิน | transcript |
| 7:20–8:00 | สรุป | "ประโยคถัดไปบอกเจตนา" | ปุ่ม "เริ่มแบบฝึก" |
"""

B16_SHEET = """
# B16 เอกสารสรุป: แบบทดสอบท้ายคอร์ส Booster + แผน 14 วันก่อนสอบจริง

**แบบทดสอบ Reading 40 ข้อ 25 นาที:** Part 5 20 ข้อ · Part 6 8 ข้อ · Part 7 12 ข้อ ผ่าน 30 ข้อ (75%) = พร้อมสอบเป้า 750+

## งบเวลาในแบบทดสอบนี้
| Part | ข้อ | เวลา |
|---|---|---|
| 5 | 20 | 7 นาที |
| 6 | 8 | 4 นาที |
| 7 | 12 | 14 นาที |

## อ่านผล
| คะแนน | ความหมาย | ทำต่อ |
|---|---|---|
| 34–40 | พร้อมสำหรับ 800+ | ทำ Full Mock 200 ข้อ (L24) จับเวลาจริง |
| 30–33 | พร้อมสำหรับ 750 | ทวน Part ที่ % ต่ำสุดในตารางผล |
| 26–29 | ใกล้แล้ว | ทวนบทที่ตารางผลลิงก์ไป แล้วทำใหม่ใน 1 สัปดาห์ |
| ต่ำกว่า 26 | ยังรั่วอยู่ | กลับไปทำ Mini Test ของ B01, B03, B09, B12 ให้ผ่าน |

## แผน 14 วันก่อนสอบจริง
| วัน | ทำอะไร |
|---|---|
| 14 | Full Mock ครั้งที่ 1 (L24 ในคอร์ส Foundation) |
| 13–10 | Part ที่อ่อนที่สุด: Mini Test ของบท Booster ที่ตรงกัน |
| 9–7 | Listening: B02, B04, B06, B10, B13, B15 ฟังซ้ำ 1.0x |
| 6–5 | Reading จับเวลา: แบบทดสอบนี้อีกครั้ง |
| 4 | Full Mock ครั้งที่ 2 |
| 3–2 | ทวนเฉพาะข้อที่ยังผิด |
| 1 | พัก ทวนแผนเวลา 10 / 8 / 55 นาที |

## เช็กลิสต์วันสอบ
- [ ] Part 5 ไม่เกิน 10 นาที
- [ ] ข้อแทรกประโยค Part 6 ทำทีหลัง
- [ ] Part 7 ชุดเอกสาร 3 ชิ้น ทำข้อเดี่ยวก่อน
"""
B16_VIDEO = """
# B16 วิดีโอ: "ก่อนสอบจริง: แบบทดสอบ 40 ข้อ + แผน 14 วัน" (ยาวประมาณ 7 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย หน้าผลตัวอย่าง ปฏิทิน 14 วัน
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบทดสอบท้ายคอร์ส

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "15 บทที่ผ่านมาแก้คะแนนรั่วทีละจุด วันนี้ดูว่าอุดได้หรือยัง" | กราฟคะแนน |
| 0:40–2:00 | วิธีทำแบบทดสอบ | 25 นาที งบเวลา 7 / 4 / 14 | นาฬิกา |
| 2:00–3:30 | อ่านผล | 4 ช่วงคะแนนและสิ่งที่ทำต่อ | ตาราง |
| 3:30–6:20 | แผน 14 วัน | ไล่ทีละช่วง | ปฏิทิน |
| 6:20–7:00 | สรุป | "ทำแบบทดสอบวันนี้ แล้วเริ่มแผน 14 วัน" | ปุ่ม "เริ่มแบบทดสอบ" |
"""


# ============================================================ BT-001 (40 items: Part 5 x20, Part 6 x8, Part 7 x12)
def it(n, section, qtype, lvl, key, kind, text, opts, why, notes, trick, tl):
    assert set(notes) == set("ABCD") - {key} and len(set(opts)) == 4, n
    d = {"item_id": f"BT-001-{n:02d}", "n": n, "section": section, "question_type": qtype, "difficulty_level": lvl, "cefr": CEFR[lvl],
         "domain": "business_general", "options": dict(zip("ABCD", opts)), "key": key, "rationale_th": why, "distractor_notes_th": notes,
         "trick_th": trick, "trick_level": tl, "status": "draft", "pool": "booster_exit"}
    if kind == "stem":
        assert text.count("______") == 1, n
        d["stem"] = text
    elif kind == "blank":
        d["blank"] = text
    else:
        d["question"] = text
    return d

P5 = "part5"
BT_P5 = [
 it(1, P5, "word_form", 5, "A", "stem", "The marketing director will ______ the proposal before it is sent to the client.", ["review", "reviews", "reviewing", "reviewed"], "will + V1", {"B": "หลัง will ไม่เติม s", "C": "ผิดรูป", "D": "ผิดรูป"}, "will + V1", S),
 it(2, P5, "word_form", 5, "C", "stem", "The new software is ______ easier to use than the old version.", ["consider", "considerate", "considerably", "consideration"], "ขยายขั้นกว่า easier → adverb", {"A": "กริยา", "B": "adjective (เกรงใจ)", "D": "คำนาม"}, "___ + ขั้นกว่า → much / considerably", S),
 it(3, P5, "subjunctive", 6, "D", "stem", "Ms. Ito asked that all invoices ______ by the end of the week.", ["are approved", "approved", "approving", "be approved"], "ask that + be V3", {"A": "ต้องใช้ be", "B": "ขาด be", "C": "ผิดรูป"}, "ask / request that → be V3", S),
 it(4, P5, "preposition_conjunction", 5, "A", "stem", "______ the storm, all flights from the airport were canceled.", ["Because of", "Although", "Since", "While"], "คำนาม + เหตุผล", {"B": "ต้องตามด้วยประโยค", "C": "ต้องตามด้วยประโยคเมื่อแปลว่าเพราะ", "D": "ต้องตามด้วยประโยค"}, "คำนาม + เหตุผล → because of", S),
 it(5, P5, "paired_conjunction", 6, "B", "stem", "Neither the CEO ______ the board members attended the press conference.", ["or", "nor", "and", "but"], "neither ... nor", {"A": "คู่กับ either", "C": "คู่กับ both", "D": "ไม่ใช่คู่"}, "neither → nor", S),
 it(6, P5, "vocabulary", 6, "C", "stem", "The hotel offers a ______ shuttle service to and from the airport.", ["complimented", "compliment", "complimentary", "complimenting"], "complimentary = ฟรี", {"A": "ได้รับคำชม", "B": "คำนาม / กริยา", "D": "ผิดรูป"}, "complimentary + service / breakfast = ฟรี", M),
 it(7, P5, "relative_clause", 6, "D", "stem", "Applicants who ______ the online test will be invited to an interview.", ["passing", "passed", "to pass", "pass"], "who + กริยาแท้ พหูพจน์ปัจจุบัน", {"A": "ไม่ใช่กริยาแท้", "B": "อดีต ไม่เข้ากับ will be invited", "C": "ไม่ใช่กริยาแท้"}, "who ___ → กริยาแท้ตามประธาน applicants", N),
 it(8, P5, "vocabulary", 6, "A", "stem", "The conference room on the fifth floor can ______ up to 80 people.", ["accommodate", "contain in", "include with", "fit to"], "accommodate = จุ", {"B": "ไม่มี in", "C": "ไม่มี with", "D": "ไม่มี to"}, "room + up to + คน → accommodate / hold", M),
 it(9, P5, "preposition", 5, "B", "stem", "Mr. Ruiz has worked for the company ______ more than ten years.", ["since", "for", "during", "while"], "for + ช่วงเวลา", {"A": "since + จุดเวลา", "C": "during + ช่วงเหตุการณ์", "D": "ตามด้วยประโยค"}, "for + จำนวนเวลา", S),
 it(10, P5, "preposition", 6, "C", "stem", "Please make sure the documents are signed ______ submitting them.", ["prior", "before of", "before", "previously"], "before + V-ing", {"A": "ต้องเป็น prior to", "B": "ไม่มี of", "D": "adverb"}, "before / prior to + V-ing", S),
 it(11, P5, "word_form", 6, "D", "stem", "The ______ of the new branch will be announced next week.", ["locate", "locating", "located", "location"], "The ___ of → คำนาม", {"A": "กริยา", "B": "V-ing ไม่ใช้กับ The ... of ในที่นี้", "C": "V3"}, "The ___ of → คำนาม (-tion)", S),
 it(12, P5, "preposition", 7, "A", "stem", "All employees are required to attend the training, ______ their position.", ["regardless of", "despite of", "in spite", "although"], "ไม่ว่าตำแหน่งอะไร → regardless of + คำนาม", {"B": "despite ไม่มี of", "C": "ขาด of", "D": "ต้องตามด้วยประโยค"}, "regardless of + คำนาม = ไม่ว่า...", M),
 it(13, P5, "comparative", 5, "B", "stem", "The shipment was delivered ______ than expected.", ["early", "earlier", "earliest", "more early"], "than → ขั้นกว่า", {"A": "ไม่ใช่ขั้นกว่า", "C": "ขั้นสุด", "D": "early ใช้ -er"}, "than → -er", S),
 it(14, P5, "preposition", 5, "C", "stem", "Mr. Chen is responsible ______ managing the company's social media accounts.", ["of", "to", "for", "with"], "responsible for", {"A": "ผิด", "B": "ผิด", "D": "ผิด"}, "responsible for", S),
 it(15, P5, "gerund", 6, "D", "stem", "The board is considering ______ a new factory in Vietnam.", ["build", "to build", "built", "building"], "consider + V-ing", {"A": "ผิดรูป", "B": "consider ไม่ตามด้วย to V", "C": "ผิดรูป"}, "consider + V-ing", S),
 it(16, P5, "relative_clause", 7, "A", "stem", "Members ______ points total more than 1,000 will receive a free gift.", ["whose", "who", "whom", "which"], "คะแนนสะสมของสมาชิก → whose + คำนาม", {"B": "ต้องตามด้วยกริยา", "C": "กรรม", "D": "สิ่งของ"}, "___ + คำนาม → whose", N),
 it(17, P5, "determiner", 6, "B", "stem", "The seminar was so popular that ______ session had to be added.", ["other", "another", "others", "the others"], "อีก 1 รอบ (เอกพจน์) → another", {"A": "ต้องตามด้วยพหูพจน์", "C": "ไม่มีคำนามตาม", "D": "พหูพจน์"}, "another + เอกพจน์", S),
 it(18, P5, "verb_tense", 7, "C", "stem", "By the time the auditors arrive, the finance team ______ all the reports.", ["prepares", "prepared", "will have prepared", "has prepared"], "By the time + present → future perfect", {"A": "ไม่บอกว่าเสร็จก่อน", "B": "อดีต", "D": "ไม่ใช้กับเหตุการณ์อนาคต"}, "By the time + V1 (อนาคต) → will have V3", N),
 it(19, P5, "gerund", 6, "D", "stem", "The manager praised the team for ______ the project ahead of schedule.", ["complete", "completed", "completion", "completing"], "for + V-ing (มีกรรม the project)", {"A": "หลังบุพบทไม่ใช้ V1", "B": "ผิดรูป", "C": "คำนามตามด้วยกรรมตรงไม่ได้"}, "บุพบท + V-ing + กรรม", N),
 it(20, P5, "vocabulary", 6, "A", "stem", "The price increase will take ______ on the first of next month.", ["effect", "place", "part", "care"], "take effect = มีผล", {"B": "จัดขึ้น (งาน)", "C": "เข้าร่วม", "D": "ดูแล"}, "price / policy + take effect", M),
]
P6, P7 = "part6", "part7"
BT_SETS = [
 {"group_id": "BT-001-T1", "section": P6, "passages": [{"passage_type": "email", "body": "To: All employees\nFrom: Human Resources\nDate: September 2\nSubject: Annual health check\n\nThe company's annual health check [21] on September 18 and 19 in the training center on the ground floor. Appointments are available between 8:30 a.m. and 4:00 p.m. [22] Please book your time slot through the HR portal by September 10. [23], employees who cannot attend on those dates may visit an approved clinic and submit the receipt for [24]."}],
  "items": [
   it(21, P6, "verb_tense", 6, "C", "blank", 21, ["was held", "has been held", "will be held", "holds"], "อีเมลวันที่ 2 ก.ย. งาน 18–19 ก.ย. = อนาคต + passive", {"A": "อดีต", "B": "เกิดแล้ว", "D": "active"}, "เทียบวันที่หัวอีเมล", N),
   it(22, P6, "sentence_insertion", 7, "A", "blank", 22, ["Each check takes about thirty minutes.", "The training center was renovated last year.", "Our cafeteria serves healthy meals.", "The company was founded in 1990."], "ต่อจากเวลานัดและก่อนการจอง → บอกระยะเวลาตรวจ", {"B": "ผิดเรื่อง", "C": "ผิดเรื่อง", "D": "ผิดเรื่อง"}, "ประโยคแทรกต่อเรื่องนัดหมาย", N),
   it(23, P6, "connector", 6, "B", "blank", 23, ["Therefore", "Alternatively", "Similarly", "For example"], "ทางเลือกสำหรับคนมาไม่ได้", {"A": "ผลลัพธ์", "C": "คล้ายกัน", "D": "ยกตัวอย่าง"}, "ทางเลือกอื่น → Alternatively", S),
   it(24, P6, "vocabulary", 7, "D", "blank", 24, ["repayment plan", "refund policy", "payment due", "reimbursement"], "ส่งใบเสร็จเพื่อเบิกเงินคืน = reimbursement", {"A": "แผนผ่อนชำระ", "B": "นโยบายคืนเงิน (ร้านค้า)", "C": "ยอดที่ต้องจ่าย"}, "submit the receipt for reimbursement", M)]},
 {"group_id": "BT-001-T2", "section": P6, "passages": [{"passage_type": "notice", "body": "Notice to Customers\nWe are pleased to announce that Brightway Supermarket on Lake Road [25] by 500 square meters. The renovation will begin on November 1 and is expected to last six weeks. During this period, the store will remain open, [26] some aisles may be temporarily closed. [27] We apologize for any inconvenience and thank you for your [28]."}],
  "items": [
   it(25, P6, "verb_tense", 6, "B", "blank", 25, ["is expanded", "will be expanded", "expanded", "has expanded"], "การปรับปรุงจะเริ่ม 1 พ.ย. = อนาคต", {"A": "ปัจจุบัน", "C": "อดีต", "D": "เสร็จแล้ว"}, "will begin → ขยายในอนาคต", N),
   it(26, P6, "connector", 5, "C", "blank", 26, ["so", "because", "but", "unless"], "เปิดตามปกติ แต่บางช่องปิด", {"A": "ดังนั้น", "B": "เพราะ", "D": "ถ้าไม่"}, "ขัดแย้ง → but", S),
   it(27, P6, "sentence_insertion", 7, "D", "blank", 27, ["The supermarket was built in 1975.", "Prices of fresh fruit have risen.", "Parking is not available on weekends.", "Our staff will be happy to help you find any items you need."], "ต่อจากช่องทางเดินปิด → พนักงานช่วยหาของ", {"A": "ผิดเรื่อง", "B": "ผิดเรื่อง", "C": "ผิดเรื่อง"}, "ประโยคแทรกแก้ปัญหาที่เพิ่งพูดถึง", N),
   it(28, P6, "word_form", 5, "B", "blank", 28, ["patient", "patience", "patiently", "patients"], "your + คำนาม → patience", {"A": "adjective", "C": "adverb", "D": "ผู้ป่วย"}, "thank you for your patience", S)]},
 {"group_id": "BT-001-R1", "section": P7, "passages": [{"passage_type": "advertisement", "body": "Summit Language Center\nBusiness English Courses – Winter Term\nStarting January 8, Summit Language Center will offer evening courses for working professionals. Classes meet twice a week, from 6:30 to 8:30 p.m., at our downtown campus. Course topics include presentations, negotiations, and e-mail writing. Students who register before December 15 receive a 15 percent discount. Class sizes are limited to 12 students. A free placement test is available online."}],
  "items": [
   it(29, P7, "detail", 5, "B", "q", "Who is the course designed for?", ["University students", "Working adults", "Children", "Language teachers"], "working professionals", {"A": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "working professionals = working adults", M),
   it(30, P7, "detail", 5, "A", "q", "How often do classes meet?", ["Twice a week", "Once a week", "Every day", "On weekends"], "twice a week", {"B": "ผิด", "C": "ผิด", "D": "ไม่ได้กล่าวถึง"}, "How often → twice a week", S),
   it(31, P7, "not_true", 6, "D", "q", "What is NOT mentioned as a course topic?", ["Presentations", "Negotiations", "E-mail writing", "Telephone skills"], "มี 3 หัวข้อ ไม่มีโทรศัพท์", {"A": "มี", "B": "มี", "C": "มี"}, "NOT → ตัดทีละตัว", S),
   it(32, P7, "detail", 6, "C", "q", "How can students get a discount?", ["Take the placement test", "Join a small class", "Register before December 15", "Bring a friend"], "register before December 15", {"A": "ฟรีแต่ไม่ได้ลด", "B": "ขนาดชั้นเรียน", "D": "ไม่ได้กล่าวถึง"}, "discount → ประโยคที่มี percent", S)]},
 {"group_id": "BT-001-R2", "section": P7, "passages": [{"passage_type": "text_message_chain", "body": "Mina Cho (9:15): Hi Jake, the printing company just called. They can deliver the new brochures on Thursday instead of Friday.\nJake Ross (9:17): That's great news. The trade show starts Friday morning.\nMina Cho (9:18): Exactly. Should I have them sent straight to the exhibition hall?\nJake Ross (9:20): No, send them to the office. I want to check the colors before we take them.\nMina Cho (9:21): Got it. I'll let them know."}],
  "items": [
   it(33, P7, "main_topic", 5, "A", "q", "What are the writers mainly discussing?", ["A delivery of brochures", "A printer repair", "A new office", "A sales report"], "deliver the new brochures", {"B": "บริษัทพิมพ์ ไม่ใช่ซ่อมเครื่อง", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "หัวข้อในข้อความแรก", S),
   it(34, P7, "intent", 7, "B", "q", "At 9:17, why does Mr. Ross write, \"The trade show starts Friday morning\"?", ["To complain about the schedule", "To explain why the change is helpful", "To ask for a new date", "To cancel the order"], "ส่งวันพฤหัสทันงานเช้าวันศุกร์ = ดีขึ้น", {"A": "เขาบอกว่า great news", "C": "ไม่ได้ขอวันใหม่", "D": "ไม่ได้ยกเลิก"}, "อ่านข้อความก่อนหน้า + great news", N),
   it(35, P7, "detail", 6, "D", "q", "Why does Mr. Ross want the brochures sent to the office?", ["The hall is closed", "The office is closer", "Ms. Cho will be away", "He wants to check them first"], "I want to check the colors before we take them", {"A": "ไม่ได้กล่าวถึง", "B": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง"}, "reason → I want to...", S),
   it(36, P7, "next_action", 6, "C", "q", "What will Ms. Cho most likely do next?", ["Go to the exhibition hall", "Check the colors", "Contact the printing company", "Print more copies"], "I'll let them know (บริษัทพิมพ์)", {"A": "ไม่ได้กล่าวถึง", "B": "Mr. Ross จะตรวจ", "D": "ไม่ได้กล่าวถึง"}, "them = printing company", N)]},
 {"group_id": "BT-001-R3", "section": P7, "passages": [
   {"passage_type": "email", "body": "To: Kenji Sato\nFrom: Alice Wong\nSubject: Factory visit\n\nDear Mr. Sato,\nThank you for agreeing to show our team around your factory next week. There will be four of us, and we would prefer to visit on a day when the packaging line is running. Also, one of our team members uses a wheelchair, so please let us know if any areas are difficult to access.\nBest regards,\nAlice Wong"},
   {"passage_type": "schedule", "body": "Factory Operations – Week of May 5\nMonday: Packaging line closed for maintenance\nTuesday: Packaging line running; elevator under repair\nWednesday: Packaging line running; all areas accessible\nThursday: Packaging line running; elevator under repair\nFriday: Factory closed (holiday)"}],
  "items": [
   it(37, P7, "purpose", 5, "B", "q", "Why did Ms. Wong write the e-mail?", ["To order packaging", "To arrange a factory visit", "To report a problem", "To cancel a meeting"], "show our team around your factory", {"A": "ไม่ได้สั่งของ", "C": "ไม่ได้รายงานปัญหา", "D": "ไม่ได้ยกเลิก"}, "purpose → ประโยคแรก", S),
   it(38, P7, "detail", 5, "C", "q", "How many people will visit?", ["Two", "Three", "Four", "Five"], "There will be four of us", {"A": "ผิด", "B": "ผิด", "D": "ผิด"}, "scan ตัวเลข", S),
   it(39, P7, "cross_reference", 7, "C", "q", "On which day will the team most likely visit?", ["Monday", "Tuesday", "Wednesday", "Thursday"], "ต้องการวันที่สายบรรจุทำงาน + ลิฟต์ใช้ได้ (มีผู้ใช้วีลแชร์) = วันพุธ",
    {"A": "สายบรรจุปิด", "B": "ลิฟต์ซ่อม", "D": "ลิฟต์ซ่อม"}, "เงื่อนไข 2 ข้อจากอีเมล → กรองตาราง", N),
   it(40, P7, "detail", 5, "A", "q", "What is indicated about the factory on Friday?", ["It is closed", "Only the elevator works", "The packaging line runs", "Tours are free"], "Factory closed (holiday)", {"B": "ไม่ได้กล่าวถึง", "C": "ปิด", "D": "ไม่ได้กล่าวถึง"}, "scan วัน Friday", S)]},
]
BT_META = {
    "mode": "pass", "title": "แบบทดสอบท้ายคอร์ส Booster", "src": "bt-exit", "goal": "TOEIC",
    "bar": "TOEIC Booster · Reading 40 ข้อ 25 นาที · ผ่าน 30 ข้อ",
    "note": "ข้อสอบชุดนี้ EZPZ แต่งขึ้นใหม่ตามรูปแบบ TOEIC Part 5–7 ไม่ใช่ข้อสอบจริงของ ETS และไม่ซ้ำกับแบบฝึกในบท",
    "pass_head": "พร้อมสำหรับเป้า 750+",
    "pass_advice": "Reading ของคุณอยู่ในระดับที่ต้องการแล้ว ทำ Full Mock 200 ข้อ (L24 ในคอร์ส Foundation) จับเวลาจริง แล้วเริ่มแผน 14 วันในเอกสารสรุป",
    "near_head": "ใกล้เป้าแล้ว",
    "near_advice": "ทวนบทของ Part ที่ได้ % ต่ำสุดในตารางด้านล่าง แล้วทำแบบทดสอบนี้ใหม่ใน 1 สัปดาห์",
    "low_head": "ยังมีจุดรั่วที่ต้องอุด",
    "low_advice": "กลับไปทำ Mini Test ของบท Part 5 (B01, B03, B09, B12) ให้ผ่านก่อน แล้วค่อยฝึก Part 6–7",
    "near_from": 26,
    "error_note": "ข้อสอบ 40 ข้อคลาดเคลื่อนได้ประมาณ ±3 ข้อ และวัดเฉพาะ Reading",
    "lessons": {"part5": "B01, B03, B05, B09, B12", "part6": "B07", "part7": "B08, B11, B14"},
}


def write_exit():
    allit = BT_P5 + [q for s in BT_SETS for q in s["items"]]
    assert [i["n"] for i in allit] == list(range(1, 41))
    print("BT-001", len(allit), dict(sorted(Counter(i["key"] for i in allit).items())))
    s = {"set_id": "BT-001", "exam": "booster_exit", "version": 1, "created": "2026-11-27", "minutes": 25, "pass_items": 30,
         "note": "TOEIC Booster exit test (B16). Reading only. New items, not used in any lesson.",
         "sections": [["part5", "Part 5"], ["part6", "Part 6"], ["part7", "Part 7"]], "meta": BT_META, "items": BT_P5, "sets": BT_SETS}
    d = Path(ROOT) / "items" / "booster"
    d.mkdir(parents=True, exist_ok=True)
    (d / "BT-001.json").write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    write(ROOT, "B15", 4, B15_SHEET, B15_VIDEO, B15_RULES, p4("BST-B15-P", "business_general", B15_P), p4("BST-B15-M", "business_general", B15_M))
    d = Path(ROOT) / "course" / "toeic-booster" / "lessons" / "B16"
    d.mkdir(parents=True, exist_ok=True)
    (d / "sheet.md").write_text(B16_SHEET.strip() + "\n", encoding="utf-8")
    (d / "video-script.md").write_text(B16_VIDEO.strip() + "\n", encoding="utf-8")
    write_exit()
