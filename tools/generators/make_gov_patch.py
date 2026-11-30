"""Write items/patches/2026-11-29-gov-recalibration.json (ก.พ. recalibration + LONG/DUP/ECHO fixes)."""
import json
from pathlib import Path

OUT = Path(r"D:\ClaudeCode\ezpz-english\items\patches\2026-11-29-gov-recalibration.json")
A2 = {"@cefr": "A2", "@difficulty_level": 3}
L5 = {"@difficulty_level": 5}
P = {"_note": "2026-11-29 ก.พ. recalibration (user: real ก.พ. English is easy). KP-001/002/003 now 16/25 A2 (64%), passages 95-120 words, "
              "no level-6 lesson items. Also fixes the 24 LONG keys, 2 DUP stems and 3 ECHO keys of the ก.พ. course."}

# ---------- passages (95-120 words)
P["KP-001-R1"] = {"@body": """NOTICE TO RESIDENTS

From 1 March, Ban Suan Municipality will start an online booking system for the Civil Registration Office. If you need to register a birth or change your address, please book a time on the municipality website at least one day before your visit. Visitors without a booking can still come, but only between 1:00 p.m. and 3:00 p.m.

The new system will make the office less crowded in the morning, when most people usually come. Staff will also help elderly residents who are not familiar with the internet to book by phone. Please bring your ID card and the original copies of your documents. Photocopies alone will not be accepted.

For more information, call 053-123-456."""}
P["KP-001-R2"] = {"@body": """To: All new officers
From: Human Resources Division
Subject: Orientation training

Welcome to the Department of Provincial Development. All officers who joined the department this year are required to attend a two-day training on 18-19 June in Room 401 of the Training Center. You will learn about the department, official documents and the rules for government officials.

On the afternoon of the second day, you will practise writing official letters in small groups. Lunch and snacks will be provided, but you must travel to the center on your own.

If you cannot come because of urgent work, please tell your supervisor and our division in writing by 10 June. You can join the next training in September."""}
P["KP-002-R1"] = {"@body": """SUMMER READING PROGRAM FOR CHILDREN

Nakhon City Public Library invites children aged 7 to 12 to join its free Summer Reading Program from 1 April to 31 May. Children who read ten books will get a certificate and a small gift. Parents can sign up their children at the front desk or on the library's Facebook page.

Every Saturday at 10:00 a.m., there is a storytelling session in the children's room. Places are limited to 25 children per session, so please come early. The library will be closed from 13 to 15 April for Songkran.

For more information, call 042-511-200."""}
P["KP-002-R2"] = {"@body": """To: All department heads
From: Provincial Governor's Office
Subject: Energy-saving measures

Our electricity bill went up by 18 percent last year. To save money, these rules will start on 1 June. Air conditioners must be set at 26°C or higher and turned off during lunch, from 12:00 to 1:00 p.m. Lights in meeting rooms must be switched off when nobody is using them. Staff are also encouraged to use the stairs instead of the lift for one or two floors.

Each department should choose one officer to check that the rules are followed and send a report to this office every month. The department that saves the most energy by December will get a certificate from the governor."""}
P["KP-003-R1"] = {"@body": """To: Mr. Thanapon Srisuk
From: Recruitment Unit, Provincial Tourism Office
Subject: Written test

Dear Mr. Thanapon,

You have passed the first round for the position of Tourism Officer. Please come to a written test on Monday, 9 March, at 9:00 a.m. in Room 302 of the Provincial Training Center. The test is two hours long and covers English, tourism laws and Thai tourism.

Please bring your ID card and the admission card attached to this email. If you are more than 15 minutes late, you cannot enter the room. Please leave your mobile phone outside.

The results will be on our website on 20 March. People who pass will be invited to an interview."""}
P["KP-003-R2"] = {"@body": """FREE ENGLISH FOR MARKET VENDORS

More and more foreign tourists are visiting the night market, so Mueang Municipality will offer free English classes for market vendors. You will learn useful phrases for greeting customers, telling prices and talking about your products. No previous knowledge of English is required.

Classes are every Tuesday and Thursday from 3:00 to 4:30 p.m. for eight weeks, starting on 4 June, at the municipal meeting hall. This time was chosen so that vendors can come before the market opens at 5:00 p.m.

Only the first 40 people can join. To register, visit the Community Development Section with a copy of your vendor license. Vendors who attend at least 12 of the 16 classes will get a certificate."""}

# ---------- KP-001 (9 -> 16 A2)
P["KP-001-02"] = {**A2, "#key_ok": True, "@stem": "A: Is it OK if I open the window?\nB: ______",
                  "A": "Yes, the window is very old.", "B": "Sure. It's quite warm in here.", "C": "I don't mind the door at all.",
                  "D": "No, I've already opened it.",
                  "@rationale_th": "Is it OK if I...? = ขออนุญาต ตอบ Sure = ได้เลย แล้วบอกเหตุผลว่าห้องร้อน",
                  "@distractor_notes_th": {"A": "ทวนคำ window และพูดเรื่องหน้าต่างเก่า ไม่ได้ตอบว่าอนุญาตไหม",
                                           "C": "พูดถึงประตู ไม่ใช่หน้าต่างที่ถูกขอ",
                                           "D": "ปฏิเสธ แต่บอกว่าตัวเองเปิดไปแล้ว ขัดกันเอง"},
                  "@trick_th": "Is it OK if I...? = ขออนุญาต → Sure / Go ahead ตัดตัวที่ทวนคำ window และตัวที่ขัดกันเอง"}
P["KP-001-07"] = {**A2, "@stem": "The director and his assistant ______ at the seminar right now.",
                  "A": "is", "C": "was", "D": "be",
                  "@rationale_th": "ประธานสองคนเชื่อมด้วย and = พหูพจน์ และ right now = ปัจจุบัน: are",
                  "@distractor_notes_th": {"A": "is ใช้กับประธานเอกพจน์ แต่ A and B เป็นพหูพจน์",
                                           "C": "was เป็นอดีตและเอกพจน์ ขัดกับ right now",
                                           "D": "be ต้องผันก่อนใช้เป็นกริยาแท้"},
                  "@trick_th": "A and B → พหูพจน์ + right now → are"}
P["KP-001-12"] = {**A2, "#key_ok": True, "@stem": "The city will repair the old bridge next year.\nThe word \"repair\" is closest in meaning to ______.",
                  "A": "build", "B": "close", "C": "paint", "D": "fix",
                  "@rationale_th": "repair = ซ่อม ตรงกับ fix",
                  "@distractor_notes_th": {"A": "build = สร้างใหม่ แต่สะพานเก่ามีอยู่แล้ว", "B": "close = ปิด ไม่ใช่ซ่อม",
                                           "C": "paint = ทาสี เป็นแค่งานส่วนหนึ่ง ไม่ใช่ความหมายของ repair"},
                  "@trick_th": "repair = fix คำพื้นฐานในประกาศงานโยธา ตัด build เพราะ the old bridge มีอยู่แล้ว"}
P["KP-001-14"] = {**A2, "A": "problem", "B": "price", "C": "place",
                  "@rationale_th": "The purpose of ... is to + V = จุดประสงค์ของ...คือเพื่อ",
                  "@distractor_notes_th": {"A": "problem = ปัญหา ไม่เข้ากับ is to find out", "B": "price = ราคา ไม่เข้ากับแบบสำรวจ",
                                           "C": "place = สถานที่ ไม่เข้ากับ is to find out"},
                  "@trick_th": "The ___ of ... is to + กริยา → purpose (จุดประสงค์)"}
P["KP-001-20"] = {**A2, "#key_ok": True, "A": "Only photocopies of their documents", "B": "A page printed from the website",
                  "C": "Their ID card and original documents", "D": "A recent photo of themselves",
                  "@distractor_notes_th": {"A": "บทความบอกว่าสำเนาอย่างเดียวไม่รับ", "B": "ไม่ได้บอกให้พิมพ์หน้าเว็บมา",
                                           "D": "ไม่ได้พูดถึงรูปถ่าย"}}
P["KP-001-22"] = {**A2}
P["KP-001-23"] = {"B": "Snacks", "@rationale_th": "บทความบอกว่ามีอาหารกลางวันและขนมให้ และอบรมเรื่องเอกสารราชการ แต่ต้องเดินทางมาเอง (travel to the center on your own)"}
P["KP-001-24"] = {**A2, "A": "allowed", "B": "told they must", "C": "invited", "D": "paid", "#key_ok": True,
                  "@rationale_th": "are required to attend = ต้องเข้าร่วม เป็นข้อบังคับ ตรงกับ told they must",
                  "@distractor_notes_th": {"A": "allowed = อนุญาต ไม่บังคับ", "C": "invited = เชิญ ไม่บังคับ", "D": "paid = ได้รับเงิน ไม่เกี่ยว"},
                  "@trick_th": "required to = ต้อง (บังคับ) ตัดคำที่ไม่บังคับ allowed / invited"}

# ---------- KP-002 (11 -> 16 A2)
P["KP-002-01"] = {"A": "Yes, I could tell you that.", "C": "I'm sorry to hear that, sir.", "D": "You're welcome. Any time."}
P["KP-002-04"] = {**A2, "#key_ok": True, "A": "Fine, thank you. And you?", "B": "I'm helping you right now.",
                  "C": "I'd like to ask about paying my tax.", "D": "Hold on, please. I'll check."}
P["KP-002-05"] = {**A2}
P["KP-002-07"] = {"@stem": "Each of the new officers ______ a desk near the window."}
P["KP-002-08"] = {**A2}
P["KP-002-18"] = {**A2, "#key_ok": True, "@question": "In paragraph 2, \"Places are limited to 25 children per session\" means",
                  "A": "Each session lasts 25 minutes.", "B": "Only 25 children can join each session.",
                  "C": "25 children have already joined.", "D": "Each child can join 25 sessions.",
                  "@rationale_th": "limited to 25 children per session = แต่ละรอบรับได้ไม่เกิน 25 คน",
                  "@distractor_notes_th": {"A": "25 คือจำนวนเด็ก ไม่ใช่นาที", "C": "ไม่ได้บอกว่ามีคนสมัครแล้ว 25 คน",
                                           "D": "สลับความหมาย: 25 คือจำนวนเด็กต่อรอบ ไม่ใช่จำนวนรอบ"},
                  "@trick_th": "limited to + ตัวเลข = ไม่เกินเท่านั้น ระวังตัวเลือกที่เอาตัวเลขไปใช้กับสิ่งอื่น (นาที, จำนวนรอบ)"}
P["KP-002-22"] = {**A2, "@rationale_th": "ประโยคแรก: ค่าไฟขึ้น 18% ตามด้วย To save money",
                  "@trick_th": "คำถาม Why → หา To + กริยา / because ในบทความ (To save money) แล้วดูประโยคก่อนหน้า"}
P["KP-002-23"] = {"@rationale_th": "ข้อ A, B, C ใช้คำว่า must (บังคับ) ส่วนการใช้บันไดใช้ encouraged (สนับสนุน ไม่บังคับ)"}

# ---------- KP-003 (8 -> 16 A2)
P["KP-003-01"] = {"#key_ok": True, "A": "Never mind. It wasn't your fault.", "B": "Help yourself to some coffee.",
                  "C": "My pleasure. Enjoy your first day.", "D": "Same to you. Have a nice day."}
P["KP-003-03"] = {**A2}
P["KP-003-04"] = {**A2}
P["KP-003-05"] = {**A2, "@stem": "A: Shall I send you the report by email?\nB: ______ I'd like to read it before Friday.",
                  "A": "No, thanks. I don't need it.", "B": "I sent it to you.",
                  "@distractor_notes_th": {"A": "ปฏิเสธ ขัดกับประโยคหลัง", "B": "ทวนคำ send และเป็นอดีต", "D": "ตอบคำขอบคุณ"}}
P["KP-003-11"] = {**A2, "#key_ok": True, "@stem": "The city will provide free lunches for all students.\nThe word \"provide\" is closest in meaning to ______.",
                  "A": "sell", "B": "give", "C": "cook", "D": "check",
                  "@rationale_th": "provide = จัดให้ มอบให้ ตรงกับ give",
                  "@distractor_notes_th": {"A": "sell = ขาย ขัดกับ free", "C": "cook = ทำอาหาร ไม่ใช่ความหมายของ provide", "D": "check = ตรวจสอบ"},
                  "@trick_th": "provide ... free → give (ให้) ตัด sell ที่ขัดกับ free"}
P["KP-003-15"] = {**A2, "#key_ok": True, "@stem": "The number of tourists has fallen since last year.\nWhich word is OPPOSITE in meaning to \"fallen\"? ______",
                  "A": "dropped", "B": "risen",
                  "@rationale_th": "fallen = ลดลง ตรงข้ามคือ risen = เพิ่มขึ้น",
                  "@distractor_notes_th": {"A": "ความหมายเหมือน (ลดลง)", "C": "คงที่ ไม่ใช่ตรงข้าม", "D": "เปลี่ยนแปลง กว้างเกินไป"},
                  "@trick_th": "ข้อ OPPOSITE: ตัดคำความหมายเหมือน (dropped) แล้วหาทิศตรงข้าม (ลด ↔ เพิ่ม)"}
P["KP-003-16"] = {"@rationale_th": "ย่อหน้าแรก: Please come to a written test"}
P["KP-003-17"] = {"@rationale_th": "The test is two hours long",
                  "@trick_th": "scan หา hours long (ระยะเวลา) ระวังตัวเลข 15 ที่เป็นเรื่องมาสาย"}
P["KP-003-19"] = {**A2, "D": "Thai tourism",
                  "@rationale_th": "วิชาที่สอบคือ English, tourism laws และ Thai tourism ไม่มีคอมพิวเตอร์"}
P["KP-003-20"] = {**A2, "@rationale_th": "The results will be on our website on 20 March",
                  "@trick_th": "scan หา 20 March แล้วเทียบคำ: on our website = online"}
P["KP-003-21"] = {**A2, "@rationale_th": "ประโยคแรก: More and more foreign tourists are visiting the night market, so ... = นักท่องเที่ยวต่างชาติมากขึ้น จึงเปิดคอร์ส",
                  "@trick_th": "คำถาม Why → ดูประโยคแรก เหตุผลอยู่ก่อน so"}

# ---------- lesson LONG keys: longer distractors (same reason), a few shorter keys
P["GOV-G02-P02"] = {"A": "You're welcome. Come in and sit down.", "C": "Congratulations! That's great news.", "D": "Yes, I'm sorry too. I was late."}
P["GOV-G02-P10"] = {"A": "I'm afraid of pens too, actually.", "C": "You're welcome. Any time at all.", "D": "Yes, you're sorry. That's right."}
P["GOV-G02-M06"] = {"A": "Yes, I can fill. It's easy.", "B": "You're welcome. Have a nice day.", "D": "Not at all, thanks. I'm fine."}
P["GOV-G02-P13"] = {"#key_ok": True, "A": "It was my pleasure. I'm glad you came.", "B": "Never mind. It happens to everyone.",
                    "@rationale_th": "ตอบคำขอบคุณ It was my pleasure = ยินดีครับ/ค่ะ แล้วบอกว่าดีใจที่มา"}
P["GOV-G05-P08"] = {"A": "units of time, like sixty seconds", "B": "short breaks between the talks", "C": "the room where the meeting was held"}
P["GOV-G05-M06"] = {"B": "printed in full colour", "C": "sent to you by post", "D": "written by hand in ink"}
P["GOV-G05-M08"] = {**L5, "A": "the agenda for the day", "C": "the meeting room itself", "D": "the chairperson of the group"}
P["GOV-G07-P03"] = {"A": "Yes, speaking. How can I help?", "B": "Hold on, please. I'll check.", "D": "I'll put you through to them."}
P["GOV-G07-P04"] = {"#key_ok": True, "D": "Please take a queue number first.", "A": "I applied for one last year.",
                    "B": "Nice to meet you too, sir.", "C": "You're welcome. Come again."}
P["GOV-G07-P05"] = {"#key_ok": True, "A": "Your ID card and house registration.", "B": "At Counter 3, on the left.",
                    "C": "It takes about 20 minutes.", "D": "Yes, you need them all."}
P["GOV-G07-P06"] = {"#key_ok": True, "B": "Go straight and turn left at the lights.", "A": "By the district officer, I think.",
                    "C": "It opens at 8:30 every morning.", "D": "I got there yesterday by bus."}
P["GOV-G07-P08"] = {"A": "Yes, I'm ready to go home now.", "B": "The bill, please. It was good.", "C": "I ordered it yesterday, thanks."}
P["GOV-G07-P09"] = {"B": "Yes, you could have one.", "C": "No, thanks. I'm full now.", "D": "Enjoy your meal. It's hot."}
P["GOV-G07-P12"] = {"A": "He's moving to 3 p.m. today.", "B": "Hold on, I'm busy right now.", "C": "Yes, he could tell you later.",
                    "@distractor_notes_th": {"A": "ทวนคำ moved และความหมายผิด", "B": "ไม่สุภาพและไม่ได้รับฝากข้อความ",
                                             "C": "สลับคน: A ขอให้ B ไปบอกเขา ไม่ใช่ให้เขามาบอก A"}}
P["GOV-G07-P13"] = {"B": "It's very old, from 1950.", "C": "You can go there by bus.", "D": "It closes at 4 p.m. today."}
P["GOV-G07-M05"] = {"B": "It goes every day of the week.", "C": "Yes, the bus goes there often.", "D": "I'll go there by car today."}
P["GOV-G07-M06"] = {"A": "Sure, see you there at six.", "B": "Yes, I like English very much.", "D": "I joined it last year, thanks."}
P["GOV-G07-M07"] = {"#key_ok": True, "D": "Please sign it and go to Counter 2.", "A": "Yes, you did. Well done.",
                    "B": "I'm next in the line, sorry.", "C": "The form is right next to you."}
P["GOV-G07-M08"] = {**L5, "#key_ok": True, "B": "Yes, we've already added it,", "A": "No, it isn't, I'm afraid,",
                    "@rationale_th": "so you don't need to leave a tip = ไม่ต้องให้ทิป เพราะบวกค่าบริการไว้ในบิลแล้ว",
                    "@trick_th": "ช่องว่างตามด้วย so... → ช่องคือเหตุผลของประโยคหลัง ไม่ต้องให้ทิป ← บวกค่าบริการแล้ว (Yes)"}
P["GOV-G09-P11"] = {"A": "costing a lot of money", "B": "hard to understand", "D": "very new and modern"}
P["GOV-G09-P13"] = {"#key_ok": True, "A": "not clear at all",
                    "@rationale_th": "so the pharmacist could not read บอกว่าลายมือไม่ชัดจนอ่านไม่ออก illegible = อ่านไม่ออก (il- = ไม่)",
                    "@trick_th": "so + ผลลัพธ์ (could not read) อธิบายคำนั้น + prefix il- = ไม่ → not clear at all"}
P["GOV-G10-M02"] = {"B": "refuse to accept at all", "C": "pay for before delivery", "D": "write down in a list"}
P["GOV-G10-M06"] = {"A": "The schools have only just opened.", "C": "The children cannot read at all yet.", "D": "The teachers are all away on holiday."}

# ---------- DUP: the lesson copy gets a new sentence
P["GOV-G08-P04"] = {"@stem": "All drivers ______ show their licence when the police ask."}

# ---------- no level-6 lesson items (content is standard B1 and taught in the lesson videos)
for i in ["GOV-G02-M07", "GOV-G03-M08", "GOV-G04-M08", "GOV-G04-P14", "GOV-G07-P14", "GOV-G08-M08", "GOV-G08-P14",
          "GOV-G09-M08", "GOV-G09-P14", "GOV-G11-M10", "GOV-G11-P14"]:
    P[i] = {**P.get(i, {}), **L5}

OUT.write_text(json.dumps(P, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(P) - 1, "patches")
