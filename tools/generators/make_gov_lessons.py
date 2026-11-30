"""Write GOV-ENG lessons G02 (conversation) and G03 (tense): rules, practice, minitest JSON.
Usage: python -I -X utf8 make_gov_lessons.py <repo root>"""
import json, sys
from collections import Counter
from pathlib import Path

ROOT = Path(sys.argv[1])
OUT = ROOT / "course" / "gov-english" / "lessons"
CEFR = {2: "A2", 3: "A2", 4: "B1", 5: "B1", 6: "B1"}

# (id, rule, level, stem, [A,B,C,D], key, why, {wrong: note}, trick, trick_level)
G02_RULES = {
    "C1": "ตอบคำขอบคุณ: You're welcome / It was my pleasure / Don't mention it / No problem",
    "C2": "ตอบคำขอโทษ: That's all right / Never mind / Don't worry about it / No problem",
    "C3": "ขอร้อง Could you / Can you...? รับ: Sure / Of course / Certainly · ปฏิเสธ: I'm sorry, but... / I'm afraid I can't",
    "C4": "ขออนุญาต May I / Can I / Could I...? ให้: Sure, go ahead / Of course / Here you are · ไม่ให้: I'm afraid not",
    "C5": "Would you mind / Do you mind...? (รังเกียจไหม) ยอม: No / Not at all / Of course not · ไม่ยอม: I'd rather you didn't",
    "C6": "ชวน เสนอ อวยพร: Would you like...? / How about...? / Help yourself / Same to you / Congratulations",
}

G02_P = [
 ("P01", "C1", 2, "A: Thank you for helping me carry these boxes.\nB: ______",
  ["You're welcome.", "Same to you.", "Never mind.", "Help yourself."], "A",
  "A ขอบคุณ B ต้องตอบรับคำขอบคุณ You're welcome = ยินดีครับ/ค่ะ",
  {"B": "Same to you ใช้ตอบคำอวยพร เช่น Have a nice day", "C": "Never mind ใช้ตอบคำขอโทษ", "D": "Help yourself ใช้เชิญให้หยิบอาหารเอง"},
  "เห็น Thank you → หาคำตอบรับคำขอบคุณ (You're welcome / My pleasure / Don't mention it) ตัวเลือกอื่นเป็นสำนวนของสถานการณ์อื่นทั้งหมด", "solve"),
 ("P02", "C2", 2, "A: I'm sorry I'm late. The traffic was terrible.\nB: ______",
  ["You're welcome.", "That's all right. We haven't started yet.", "Congratulations!", "Yes, I'm sorry too."], "B",
  "A ขอโทษที่มาสาย B ต้องตอบรับคำขอโทษ That's all right = ไม่เป็นไร",
  {"A": "You're welcome ใช้ตอบคำขอบคุณ ไม่ใช่คำขอโทษ", "C": "Congratulations ใช้แสดงความยินดี", "D": "B ไม่ได้ทำผิด จึงไม่ต้องขอโทษ ตัวลวงทวนคำ sorry"},
  "เห็น I'm sorry → หาคำตอบรับคำขอโทษ (That's all right / Never mind / Don't worry) ตัวที่ทวนคำ sorry มักผิด", "solve"),
 ("P03", "C3", 3, "A: Could you close the door, please?\nB: ______",
  ["Yes, I could.", "No, I don't mind.", "Sure. No problem.", "The door is closed."], "C",
  "Could you...? เป็นการขอร้อง ไม่ได้ถามความสามารถ คำตอบที่เหมาะคือ Sure / No problem",
  {"A": "Yes, I could ตอบเรื่องความสามารถ แต่ Could you ในที่นี้คือขอร้อง จึงไม่เป็นธรรมชาติ", "B": "No, I don't mind ใช้ตอบ Do you mind...? ไม่ใช่ Could you", "D": "ถ้าประตูปิดอยู่แล้ว A จะไม่ขอให้ปิด"},
  "Could you / Can you + please = ขอร้อง → ตอบ Sure / Of course / Certainly ตัดตัวที่ตอบ Yes, I could (ตอบคำถามตรงตัวแบบนี้ผิดเสมอ)", "solve"),
 ("P04", "C4", 3, "A: May I use your phone for a minute?\nB: ______",
  ["Yes, you might.", "Thank you very much.", "No, I'm not using it.", "Of course. Here you are."], "D",
  "May I...? เป็นการขออนุญาต ให้ยืมจึงตอบ Of course. Here you are (นี่ครับ/ค่ะ)",
  {"A": "ไม่มีใครตอบขออนุญาตด้วย you might", "B": "Thank you เป็นคำพูดของคนที่ได้รับความช่วยเหลือ ไม่ใช่เจ้าของโทรศัพท์", "C": "ขึ้นต้น No แปลว่าไม่ให้ แต่เหตุผลกลับบอกว่าไม่ได้ใช้ ขัดกันเอง"},
  "May I / Can I / Could I = ขออนุญาต → ให้: Of course / Sure, go ahead / Here you are ตัด Thank you (เป็นคำของคนขอ ไม่ใช่คนให้)", "solve"),
 ("P05", "C5", 4, "A: Do you mind if I sit here?\nB: ______ The seat is free.",
  ["Not at all.", "Yes, I do.", "Yes, please sit down.", "I mind it very much."], "A",
  "Do you mind...? ถามว่า 'รังเกียจไหม' ประโยคหลังบอกว่าที่นั่งว่าง แปลว่ายอม จึงตอบ Not at all (ไม่รังเกียจเลย)",
  {"B": "Yes, I do = รังเกียจ ขัดกับ The seat is free", "C": "ขึ้นต้น Yes = รังเกียจ แต่ตามด้วยเชิญนั่ง ขัดกันเอง", "D": "I mind it very much = รังเกียจมาก ขัดกับประโยคหลัง"},
  "Do you mind / Would you mind → ยอมต้องตอบปฏิเสธ (No / Not at all / Of course not) ตัดทุกตัวที่ขึ้นต้นด้วย Yes ได้ทันที", "solve"),
 ("P06", "C5", 5, "A: Would you mind turning down the music? I'm trying to study.\nB: ______",
  ["Yes, I would. Let me turn it down.", "Oh, sorry. Of course not.", "No, I wouldn't like to.", "Yes, I mind the music."], "B",
  "Would you mind + V-ing = ช่วย...ได้ไหม ถ้ายอมทำตอบ Of course not (ไม่รังเกียจ) พร้อมขอโทษที่เสียงดัง",
  {"A": "Yes, I would = รังเกียจ แต่กลับจะเบาเสียงให้ ขัดกันเอง", "C": "wouldn't like to ใช้ตอบคำชวน Would you like to...?", "D": "Yes, I mind = รังเกียจ และทวนคำ mind กับ music"},
  "Would you mind + V-ing → ยอมทำต้องตอบ No / Not at all / Of course not ตัดตัวที่ขึ้นต้น Yes และตัวที่ทวนคำ mind", "solve"),
 ("P07", "C6", 3, "A: Would you like some more coffee?\nB: ______",
  ["Yes, I like coffee.", "Help yourself.", "No, thanks. I've had enough.", "Same to you."], "C",
  "Would you like...? เป็นการเสนอ ตอบรับ Yes, please หรือปฏิเสธสุภาพ No, thanks",
  {"A": "Would you like (ต้องการไหม) ไม่ใช่ Do you like (ชอบไหม) ตัวลวงทวนคำ like", "B": "Help yourself เป็นคำของเจ้าบ้าน ไม่ใช่คนที่ถูกเสนอ", "D": "Same to you ใช้ตอบคำอวยพร"},
  "Would you like...? = เสนอ → Yes, please / No, thanks ตัดตัวที่ทวนคำ like (I like...) เพราะตอบคำถาม Do you like", "solve"),
 ("P08", "C6", 3, "A: Please help yourself to the snacks on the table.\nB: ______",
  ["You're welcome.", "No, I can help myself.", "Never mind.", "Thanks. They look delicious."], "D",
  "Help yourself = เชิญหยิบเองตามสบาย เป็นการเชิญ จึงตอบด้วยการขอบคุณ",
  {"A": "You're welcome ใช้ตอบคำขอบคุณ แต่ A ไม่ได้ขอบคุณ", "B": "ทวนคำ help และแปลตรงตัวว่าช่วยตัวเอง ซึ่งผิดความหมาย", "C": "Never mind ใช้ตอบคำขอโทษ"},
  "Help yourself ไม่ได้แปลว่า 'ช่วยตัวเอง' แต่คือ 'เชิญหยิบเอง' → ตอบ Thanks / Thank you ตัดตัวที่ทวนคำ help", "solve"),
 ("P09", "C6", 4, "A: Have a nice weekend!\nB: ______",
  ["Same to you!", "Yes, I have.", "It was my pleasure.", "Never mind."], "A",
  "Have a nice weekend เป็นคำอวยพร ตอบ Same to you / You too (ขอให้คุณเช่นกัน)",
  {"B": "Have ในที่นี้ไม่ใช่คำถามว่ามีไหม ตอบ Yes, I have จึงผิด", "C": "It was my pleasure ใช้ตอบคำขอบคุณ", "D": "Never mind ใช้ตอบคำขอโทษ"},
  "Have a nice... / Good luck / Happy... = คำอวยพร → Same to you / You too / Thanks ตัด Yes, I have ที่แปลตรงตัว", "solve"),
 ("P10", "C2", 4, "A: I'm afraid I broke your pen. I'm really sorry.\nB: ______",
  ["I'm afraid of pens too.", "Don't worry about it. I have another one.", "You're welcome.", "Yes, you're sorry."], "B",
  "A ขอโทษที่ทำปากกาพัง B ตอบรับคำขอโทษ Don't worry about it = ไม่ต้องห่วง",
  {"A": "I'm afraid ในประโยค A แปลว่า 'เสียใจที่ต้องบอก' ไม่ใช่ 'กลัว' ตัวลวงทวนคำ afraid", "C": "You're welcome ใช้ตอบคำขอบคุณ", "D": "ไม่ใช่สำนวนตอบคำขอโทษ และฟังดูไม่สุภาพ"},
  "I'm afraid... = 'เสียใจที่ต้องบอกว่า' + I'm sorry → หาคำตอบรับคำขอโทษ ตัดตัวที่ทวนคำ afraid", "solve"),
 ("P11", "C3", 5, "A: Could you send me the report by Friday?\nB: ______ I'm on leave until Monday.",
  ["Sure, I'll send it tomorrow.", "Yes, I could send it.", "I'm sorry, but I can't.", "Not at all."], "C",
  "ประโยคหลังช่องบอกว่าลางานถึงวันจันทร์ จึงส่งภายในวันศุกร์ไม่ได้ ต้องปฏิเสธอย่างสุภาพ",
  {"A": "ตอบรับว่าจะส่งพรุ่งนี้ ขัดกับที่บอกว่าลางานถึงวันจันทร์", "B": "Yes, I could ตอบเรื่องความสามารถ และขัดกับประโยคหลัง", "D": "Not at all ใช้ตอบ Would you mind หรือคำขอบคุณ"},
  "อ่านประโยคหลังช่องก่อน: on leave (ลางาน) = ทำให้ไม่ได้ → หาคำปฏิเสธสุภาพ I'm sorry, but... / I'm afraid I can't", "solve"),
 ("P12", "C4", 5, "A: Can I park my car here?\nB: ______ This space is for the director only.",
  ["Of course. Go ahead.", "Yes, you can drive.", "Thank you for asking.", "I'm afraid not."], "D",
  "ที่จอดสงวนไว้ให้ผู้อำนวยการ จึงไม่อนุญาต I'm afraid not = เสียใจด้วย ไม่ได้",
  {"A": "อนุญาตให้จอด ขัดกับประโยคหลังที่บอกว่าเป็นที่ของผู้อำนวยการ", "B": "ตอบเรื่องขับรถได้ ไม่ใช่เรื่องที่จอด", "C": "ไม่ได้ตอบว่าอนุญาตหรือไม่"},
  "ประโยคหลังช่องบอกว่า 'for the director only' → ไม่อนุญาต ตัด Of course / Go ahead เหลือ I'm afraid not", "solve"),
 ("P13", "C1", 4, "A: Thank you for inviting me to the meeting.\nB: ______",
  ["It was my pleasure. Thank you for coming.", "Never mind.", "I'm sorry to hear that.", "Help yourself to the meeting."], "A",
  "ตอบคำขอบคุณ It was my pleasure = ยินดีครับ/ค่ะ และขอบคุณกลับที่มาร่วม",
  {"B": "Never mind ใช้ตอบคำขอโทษ", "C": "I'm sorry to hear that ใช้เมื่อได้ยินข่าวร้าย", "D": "Help yourself ใช้กับอาหารหรือของ ไม่ใช้กับการประชุม"},
  "Thank you for... → My pleasure / You're welcome ตัด I'm sorry to hear that (ข่าวร้าย) และ Never mind (คำขอโทษ)", "solve"),
 ("P14", "C6", 5, "A: How about meeting at 10 o'clock tomorrow?\nB: ______ I have a training session in the morning.",
  ["That sounds great.", "Sorry, I can't make it then.", "How about 10 o'clock.", "I'm on my way."], "B",
  "How about...? เป็นการชวน ประโยคหลังบอกว่าตอนเช้ามีอบรม จึงต้องปฏิเสธ can't make it = ไปไม่ได้",
  {"A": "ตอบรับคำชวน ขัดกับที่บอกว่าตอนเช้าติดอบรม", "C": "ทวนคำถามของ A ไม่ได้ตอบ", "D": "I'm on my way = กำลังไป ใช้ตอนนัดเริ่มแล้ว"},
  "How about / Why don't we = ชวน → ดูประโยคหลังช่อง ติดธุระ = ปฏิเสธ (Sorry, I can't make it) ตัดตัวที่ทวนคำถาม", "solve"),
]

G02_M = [
 ("M01", "C1", 3, "A: Thanks a lot for the ride home.\nB: ______",
  ["Same to you.", "That's all right, I'll walk.", "Don't mention it.", "Help yourself."], "C",
  "ตอบคำขอบคุณ Don't mention it = ไม่เป็นไร ไม่ต้องขอบคุณ",
  {"A": "Same to you ใช้ตอบคำอวยพร", "B": "B เป็นคนขับไปส่งแล้ว จะเดินเองไม่ได้ ขัดกับสถานการณ์", "D": "Help yourself ใช้เชิญหยิบอาหาร"},
  "Thanks → Don't mention it / You're welcome ตัดสำนวนของสถานการณ์อื่น", "solve"),
 ("M02", "C2", 3, "A: Sorry, I forgot to call you back yesterday.\nB: ______",
  ["Never mind. Let's talk now.", "You're welcome.", "Yes, call me yesterday.", "I'm sorry to hear that."], "A",
  "A ขอโทษที่ลืมโทรกลับ ตอบรับคำขอโทษ Never mind = ไม่เป็นไร",
  {"B": "You're welcome ใช้ตอบคำขอบคุณ", "C": "ใช้ yesterday กับคำสั่งไม่ได้ ทวนคำจากประโยค A", "D": "I'm sorry to hear that ใช้กับข่าวร้าย ไม่ใช่ตอบคำขอโทษ"},
  "Sorry, I... → Never mind / That's all right ระวัง I'm sorry to hear that ที่ใช้กับข่าวร้าย", "solve"),
 ("M03", "C5", 5, "A: Would you mind waiting here for a moment?\nB: ______",
  ["Yes, please wait.", "I'm waiting for a moment.", "Yes, I would. Thank you.", "No, not at all."], "D",
  "Would you mind...? ถ้ายอมรอต้องตอบปฏิเสธ No, not at all (ไม่รังเกียจเลย)",
  {"A": "B เป็นคนถูกขอให้รอ จะสั่งให้ A รอไม่ได้", "B": "ทวนคำ waiting และ for a moment จาก A", "C": "Yes, I would = รังเกียจ แล้วขอบคุณ ขัดกันเอง"},
  "Would you mind → ยอมต้องตอบ No / Not at all ตัดตัวที่ขึ้นต้น Yes ทั้งหมด", "solve"),
 ("M04", "C4", 4, "A: Could I borrow your stapler?\nB: ______",
  ["Yes, you could borrow.", "Sure, go ahead.", "No, thank you.", "You're welcome."], "B",
  "Could I...? เป็นการขออนุญาต ให้ยืมตอบ Sure, go ahead (ได้เลย)",
  {"A": "ไม่ตอบขออนุญาตด้วย you could และประโยคไม่ครบ (ขาดกรรม)", "C": "No, thank you ใช้ปฏิเสธเมื่อมีคนเสนอของให้", "D": "You're welcome ใช้ตอบคำขอบคุณ"},
  "Could I / May I = ขออนุญาต → Sure, go ahead / Of course ตัด No, thank you (ใช้ตอบคำเสนอ)", "solve"),
 ("M05", "C6", 4, "A: Would you like to join us for lunch?\nB: ______",
  ["I'd love to. Thank you.", "Yes, I like lunch.", "Help yourself.", "Same to you."], "A",
  "Would you like to...? เป็นการชวน ตอบรับ I'd love to (อยากไปมาก)",
  {"B": "ตอบคำถาม Do you like ไม่ใช่ Would you like ตัวลวงทวนคำ like", "C": "Help yourself เป็นคำเชิญของเจ้าบ้าน", "D": "Same to you ใช้ตอบคำอวยพร"},
  "Would you like to = ชวน → I'd love to / I'm sorry, I can't ตัด I like... ที่ทวนคำ like", "solve"),
 ("M06", "C3", 4, "A: Can you help me fill in this form?\nB: ______",
  ["Yes, I can fill.", "You're welcome.", "Of course. Which part is difficult?", "Not at all, thanks."], "C",
  "Can you help me...? เป็นการขอร้อง ตอบรับ Of course แล้วถามต่อว่าส่วนไหนยาก",
  {"A": "ตอบความสามารถแบบตรงตัว และ fill ต้องมีกรรม", "B": "You're welcome ใช้ตอบคำขอบคุณ", "D": "Not at all ใช้ตอบ Would you mind หรือคำขอบคุณ"},
  "Can you help...? = ขอร้อง → Sure / Of course ตัด Yes, I can + กริยา ที่ตอบตรงตัว", "solve"),
 ("M07", "C5", 6, "A: Do you mind if I open the window?\nB: ______ It's quite cold in here.",
  ["No, not at all.", "Yes, please open it.", "Of course not. Go ahead.", "Actually, I'd rather you didn't."], "D",
  "ประโยคหลังบอกว่าในห้องหนาวอยู่แล้ว จึงไม่อยากให้เปิด I'd rather you didn't = ขออย่าเลย",
  {"A": "Not at all = ยอมให้เปิด ขัดกับที่บอกว่าหนาว", "B": "Yes ต่อ Do you mind = รังเกียจ แต่กลับเชิญให้เปิด ขัดกันเอง", "C": "Of course not = ยอม ขัดกับที่บอกว่าหนาว"},
  "Do you mind + ประโยคหลังช่องบอกเหตุผลไม่เห็นด้วย (cold) → ไม่ยอม: I'd rather you didn't ข้อนี้ No/Not at all กลายเป็นตัวลวง", "solve"),
 ("M08", "C6", 5, "A: I've just passed the civil service exam!\nB: ______",
  ["Same to you!", "Congratulations! Well done.", "Never mind.", "I'm sorry to hear that."], "B",
  "A บอกข่าวดีว่าสอบผ่าน จึงแสดงความยินดี Congratulations",
  {"A": "Same to you ใช้ตอบคำอวยพร A ไม่ได้อวยพร", "C": "Never mind ใช้ตอบคำขอโทษ", "D": "I'm sorry to hear that ใช้กับข่าวร้าย"},
  "ข่าวดี (passed, got a promotion) → Congratulations ข่าวร้าย → I'm sorry to hear that", "solve"),
]

G03_RULES = {
    "T1": "present simple: นิสัย ตาราง ความจริง (every, usually, always, often) ประธานเอกพจน์เติม s/es",
    "T2": "past simple: จบแล้วในอดีต (yesterday, last..., ...ago, in + ปีที่ผ่านแล้ว, when + อดีต)",
    "T4": "present perfect has/have + V3: เริ่มในอดีตและยังเกี่ยวกับตอนนี้ (since, for + ยังทำอยู่, so far, already, yet)",
    "SF": "since + จุดเริ่มต้น (2019, Monday, he joined) · for + ระยะเวลา (three years, two weeks)",
}

G03_P = [
 ("P01", "T1", 2, "The office ______ at 8:30 a.m. every day.", ["open", "opens", "opened", "has opened"], "B",
  "every day บอกสิ่งที่ทำเป็นประจำ ใช้ present simple และ office เป็นเอกพจน์ จึงเติม s: opens",
  {"A": "ประธานเอกพจน์ (the office) ต้องเติม s", "C": "อดีต ขัดกับ every day", "D": "present perfect ไม่ใช้กับ every day"},
  "เห็น every day → present simple ประธานเอกพจน์ → เติม s ตัดตัวที่ไม่เติม s และตัวที่เป็นอดีต เหลือ opens", "solve"),
 ("P02", "T2", 2, "The minister ______ the new hospital last week.", ["visits", "has visited", "visited", "visit"], "C",
  "last week บอกอดีตที่จบแล้ว ใช้ past simple: visited",
  {"A": "present simple ขัดกับ last week", "B": "present perfect ใช้กับเวลาที่ระบุในอดีต (last week) ไม่ได้", "D": "รูปปัจจุบันและไม่เติม s"},
  "เห็น last → อดีต V2 ตัด has + V3 (ห้ามใช้กับ last/ago/yesterday) เหลือ visited", "solve"),
 ("P03", "T4", 3, "She ______ at the district office since 2019.", ["has worked", "works", "worked", "is work"], "A",
  "since 2019 = ตั้งแต่ปี 2019 จนถึงตอนนี้ ใช้ present perfect: has worked",
  {"B": "present simple ใช้กับ since ไม่ได้", "C": "past simple บอกว่าจบแล้ว แต่ since บอกว่ายังทำอยู่", "D": "is + กริยาช่อง 1 ผิดไวยากรณ์"},
  "เห็น since → has/have + V3 เท่านั้น ตัดอีก 3 ตัวได้ทันทีโดยไม่ต้องแปล", "solve"),
 ("P04", "SF", 3, "Mr. Anan has been the head of the department ______ five years.", ["since", "ago", "in", "for"], "D",
  "five years เป็นระยะเวลา ใช้ for",
  {"A": "since ต้องตามด้วยจุดเริ่มต้น เช่น since 2020", "B": "ago ใช้กับ past simple และวางหลังระยะเวลา (five years ago)", "C": "in ใช้กับปีหรือเดือน (in 2020)"},
  "หลังช่องเป็นระยะเวลา (five years) → for ถ้าเป็นจุดเวลา (2020, Monday) → since", "solve"),
 ("P05", "SF", 3, "We have lived in Khon Kaen ______ 2015.", ["for", "since", "ago", "during"], "B",
  "2015 เป็นจุดเริ่มต้น ใช้ since",
  {"A": "for ต้องตามด้วยระยะเวลา เช่น for ten years", "C": "ago ใช้กับ past simple และวางหลังระยะเวลา", "D": "during ตามด้วยช่วงเหตุการณ์ เช่น during the meeting"},
  "หลังช่องเป็นปี (จุดเวลา) และมี have + V3 → since", "solve"),
 ("P06", "T2", 3, "The department ______ to its new building two years ago.", ["has moved", "moves", "moved", "is moving"], "C",
  "two years ago บอกอดีตที่จบแล้ว ใช้ past simple: moved",
  {"A": "present perfect ใช้กับ ago ไม่ได้", "B": "present simple ขัดกับ ago", "D": "กำลังย้าย ขัดกับ ago"},
  "เห็น ago → V2 ตัด has + V3 ทันที", "solve"),
 ("P07", "T1", 3, "Government officers usually ______ a uniform on Mondays.", ["wear", "wears", "wore", "have worn"], "A",
  "usually บอกนิสัยหรือสิ่งที่ทำประจำ ใช้ present simple ประธานพหูพจน์ (officers) จึงไม่เติม s: wear",
  {"B": "เติม s ใช้กับประธานเอกพจน์ แต่ officers เป็นพหูพจน์", "C": "อดีต ขัดกับ usually", "D": "present perfect ไม่ใช้กับ usually"},
  "เห็น usually → present simple แล้วดูประธาน officers ลงท้าย s (พหูพจน์) → กริยาไม่เติม s", "solve"),
 ("P08", "T4", 4, "We ______ the documents to the provincial office already.", ["send", "have sent", "will send", "are sending"], "B",
  "already = เรียบร้อยแล้ว ใช้กับ present perfect: have sent",
  {"A": "present simple ไม่ใช้กับ already ในความหมายทำเสร็จแล้ว", "C": "will ใช้กับอนาคต ขัดกับ already", "D": "กำลังส่ง ขัดกับที่ส่งเรียบร้อยแล้ว"},
  "เห็น already / just / yet / so far → has/have + V3", "solve"),
 ("P09", "T2", 4, "Our office ______ its first online exam in 2021.", ["holds", "has held", "is holding", "held"], "D",
  "in 2021 คือปีที่ผ่านไปแล้วและระบุชัด ใช้ past simple: held",
  {"A": "present simple ขัดกับปีที่ผ่านแล้ว", "B": "present perfect ใช้กับเวลาที่ระบุชัดในอดีต (in 2021) ไม่ได้", "C": "กำลังจัด ขัดกับปี 2021"},
  "in + ปีที่ผ่านแล้ว → V2 ระวัง: since 2021 → has + V3 แต่ in 2021 → V2", "solve"),
 ("P10", "T4", 4, "So far, more than 300 people ______ for the position.", ["have applied", "applied", "apply", "are applying"], "A",
  "So far = จนถึงตอนนี้ ใช้ present perfect: have applied",
  {"B": "past simple บอกว่าจบแล้ว แต่ so far นับถึงปัจจุบัน", "C": "present simple ไม่ใช้กับ so far", "D": "continuous ไม่ใช้กับจำนวนที่นับถึงตอนนี้"},
  "เห็น So far → has/have + V3 ประธาน people พหูพจน์ → have", "solve"),
 ("P11", "T1", 4, "The director often ______ the staff meeting on Friday afternoons.", ["attend", "attended", "attends", "is attend"], "C",
  "often บอกความถี่ ใช้ present simple และ the director เป็นเอกพจน์ จึงเติม s: attends",
  {"A": "ประธานเอกพจน์ต้องเติม s", "B": "อดีต ขัดกับ often และ afternoons ที่บอกว่าทำประจำ", "D": "is + กริยาช่อง 1 ผิดไวยากรณ์"},
  "เห็น often / usually / always → present simple ประธานเอกพจน์ → เติม s", "solve"),
 ("P12", "T4", 5, "Since he joined the ministry, Somchai ______ three training courses.", ["completed", "has completed", "completes", "was completing"], "B",
  "Since + จุดเริ่มต้น (he joined the ministry) ประโยคหลักใช้ present perfect: has completed",
  {"A": "past simple ใช้กับประโยคหลักที่มี since ไม่ได้ ตัวลวงคือ joined ที่เป็นอดีต", "C": "present simple ขัดกับ since", "D": "past continuous ไม่ใช้กับ since"},
  "Since + ประโยคอดีต (he joined) → ประโยคหลักยังเป็น has/have + V3 อย่าตามกริยาอดีตในประโยค since", "solve"),
 ("P13", "T2", 5, "When I ______ in Bangkok, I took the BTS to work every day.", ["live", "have lived", "am living", "lived"], "D",
  "ประโยคหลังใช้ took (อดีต) จึงเป็นเรื่องในอดีต ประโยค when ก็ใช้อดีต: lived",
  {"A": "present simple ไม่เข้ากับ took ที่เป็นอดีต", "B": "present perfect ใช้กับ when ที่เล่าเรื่องในอดีตไม่ได้", "C": "กำลังอยู่ ขัดกับ took"},
  "ดูกริยาอีกประโยค took = อดีต → ช่องก็ต้องเป็นอดีต (V2) ทั้งสองฝั่งของ when ใช้เวลาเดียวกัน", "solve"),
 ("P14", "T4", 5, "The road ______ closed for two weeks, and it is still closed now.", ["has been", "was", "is", "will be"], "A",
  "for two weeks และ still closed now แปลว่าปิดมา 2 สัปดาห์และยังปิดอยู่ ใช้ present perfect: has been",
  {"B": "was ... for two weeks แปลว่าปิดไปแล้วและเปิดแล้ว ขัดกับ still closed now", "C": "is ใช้กับ for + ระยะเวลาที่นับถึงตอนนี้ไม่ได้", "D": "อนาคต ขัดกับ still ... now"},
  "for + ระยะเวลา + ยังเป็นอยู่ (still ... now) → has/have been ถ้าจบไปแล้วถึงใช้ was", "solve"),
]

G03_M = [
 ("M01", "T2", 3, "The governor ______ the flood area yesterday.", ["visited", "visits", "has visited", "will visit"], "A",
  "yesterday บอกอดีตที่จบแล้ว ใช้ past simple: visited",
  {"B": "present simple ขัดกับ yesterday", "C": "present perfect ใช้กับ yesterday ไม่ได้", "D": "อนาคต ขัดกับ yesterday"},
  "เห็น yesterday → V2", "solve"),
 ("M02", "SF", 3, "I have worked here ______ three months.", ["since", "ago", "for", "in"], "C",
  "three months เป็นระยะเวลา ใช้ for",
  {"A": "since ต้องตามด้วยจุดเริ่มต้น", "B": "ago ใช้กับ past simple และวางหลังระยะเวลา", "D": "in ใช้กับปีหรือเดือน"},
  "ระยะเวลา (three months) → for", "solve"),
 ("M03", "T1", 3, "The bus to the city hall ______ every 20 minutes.", ["leave", "left", "has left", "leaves"], "D",
  "every 20 minutes บอกตารางเวลาที่ทำซ้ำ ใช้ present simple ประธาน the bus เอกพจน์จึงเติม s: leaves",
  {"A": "ประธานเอกพจน์ต้องเติม s", "B": "อดีต ขัดกับ every", "C": "present perfect ไม่ใช้กับ every"},
  "every → present simple ประธานเอกพจน์ → เติม s", "solve"),
 ("M04", "T4", 4, "My sister ______ a teacher since 2018.", ["was", "has been", "is", "be"], "B",
  "since 2018 ใช้ present perfect ของ be: has been",
  {"A": "past simple ใช้กับ since ไม่ได้", "C": "present simple ใช้กับ since ไม่ได้", "D": "be ต้องผันตามประธาน"},
  "since → has/have + V3 (V3 ของ be คือ been)", "solve"),
 ("M05", "T2", 4, "The province ______ a new public library ten years ago.", ["builds", "has built", "built", "is building"], "C",
  "ten years ago บอกอดีต ใช้ past simple: built",
  {"A": "present simple ขัดกับ ago", "B": "present perfect ใช้กับ ago ไม่ได้", "D": "กำลังสร้าง ขัดกับ ago"},
  "ago → V2 ตัด has + V3", "solve"),
 ("M06", "T4", 5, "We ______ any complaints about the new system so far.", ["haven't received", "didn't receive", "don't receive", "won't receive"], "A",
  "so far = จนถึงตอนนี้ ใช้ present perfect รูปปฏิเสธ: haven't received",
  {"B": "past simple ไม่ใช้กับ so far", "C": "present simple ไม่ใช้กับ so far", "D": "อนาคต ขัดกับ so far"},
  "so far → has/have (not) + V3 any ในประโยคบอกว่าเป็นรูปปฏิเสธ", "solve"),
 ("M07", "T1", 4, "Most government offices ______ on Saturdays and Sundays.", ["closed", "has closed", "is closing", "close"], "D",
  "เป็นความจริงทั่วไปที่เกิดทุกสัปดาห์ ใช้ present simple ประธานพหูพจน์ (offices) จึงไม่เติม s: close",
  {"A": "อดีต แต่ประโยคบอกสิ่งที่เป็นประจำ", "B": "has ใช้กับเอกพจน์ และ present perfect ไม่ใช้กับเรื่องประจำ", "C": "is ใช้กับเอกพจน์ และไม่ใช่เรื่องที่กำลังเกิด"},
  "on Saturdays (ลงท้าย s = ทุกวันเสาร์) → present simple ประธาน offices พหูพจน์ → ไม่เติม s", "solve"),
 ("M08", "T2", 6, "Ms. Darin ______ in the finance division for ten years. She retired last year.", ["has worked", "worked", "works", "is working"], "B",
  "เธอเกษียณไปแล้ว การทำงาน 10 ปีจึงจบในอดีต ใช้ past simple: worked",
  {"A": "has worked for ten years แปลว่ายังทำอยู่ ขัดกับ She retired", "C": "present simple ขัดกับที่เกษียณแล้ว", "D": "กำลังทำงาน ขัดกับที่เกษียณแล้ว"},
  "for + ระยะเวลา ไม่ได้แปลว่าต้อง has + V3 เสมอ ดูว่าเรื่องจบหรือยัง: retired last year = จบแล้ว → V2", "solve"),
]


def build(lesson, section, qtype, rows, kind):
    items = []
    for (iid, rule, lvl, stem, opts, key, why, notes, trick, tlevel) in rows:
        letters = "ABCD"
        assert set(notes) == set(letters) - {key}, (lesson, iid)
        assert stem.count("______") == 1, (lesson, iid)
        items.append({"item_id": f"GOV-{lesson}-{iid}", "section": section, "question_type": qtype, "rule": rule,
                      "difficulty_level": lvl, "cefr": CEFR[lvl], "domain": "civil_service", "stem": stem,
                      "options": dict(zip(letters, opts)), "key": key, "rationale_th": why,
                      "distractor_notes_th": notes, "trick_th": trick, "trick_level": tlevel,
                      "status": "draft", "pool": "course"})
    c = Counter(i["key"] for i in items)
    print(lesson, kind, len(items), dict(sorted(c.items())), dict(Counter(i["difficulty_level"] for i in items)))
    return items


def write(lesson, rules, section, qtype, P, M):
    d = OUT / lesson
    d.mkdir(parents=True, exist_ok=True)
    (d / "rules.json").write_text(json.dumps(rules, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    prac = {"set_id": f"GOV-{lesson}-P", "lesson": lesson, "version": 1, "created": "2026-11-27",
            "mode": "practice: untimed, instant feedback, adaptive order (start level 3, +1 after 2 right, -1 after a wrong)",
            "items": build(lesson, section, qtype, P, "practice")}
    mini = {"set_id": f"GOV-{lesson}-M", "lesson": lesson, "version": 1, "created": "2026-11-27",
            "mode": "timed: 8 items, 6 min 0 s total (45 s per item, the ก.พ. pace of about 25 items in 20 minutes); pass 6/8",
            "items": build(lesson, section, qtype, M, "minitest")}
    for name, s in (("practice", prac), ("minitest", mini)):
        (d / f"{name}.json").write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


write("G02", G02_RULES, "conversation", "function", G02_P, G02_M)
write("G03", G03_RULES, "grammar", "tense", G03_P, G03_M)
