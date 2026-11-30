"""Write items/uni/UT-001.json: free 30-item TGAT1-style English test (original items).
Usage: python -I -X utf8 make_ut1.py <repo root>"""
import json, sys
from collections import Counter
from pathlib import Path

ROOT = Path(sys.argv[1])
L = "ABCD"
CEFR = {2: "A2", 3: "A2", 4: "B1", 5: "B1", 6: "B2"}
n = 0


def mk(kind, qtype, lvl, opts, key, why, notes, trick, tlevel, stem=None, blank=None, question=None, rule=None):
    global n
    n += 1
    assert set(notes) == set(L) - {key}, n
    d = {"item_id": f"UT-001-{n:02d}", "n": n, "question_type": qtype, "rule": rule, "difficulty_level": lvl, "cefr": CEFR[lvl],
         "options": dict(zip(L, opts)), "key": key, "rationale_th": why, "distractor_notes_th": notes,
         "trick_th": trick, "trick_level": tlevel, "status": "draft", "pool": "free_tgat_diag"}
    if stem is not None:
        assert stem.count("______") == 1, n
        d["stem"] = stem
    if blank is not None:
        d["blank"] = blank
    if question is not None:
        d["question"] = question
    d["section"] = kind
    return d


qr = [
 mk("qr", "question_response", 2, ["Yes, it's just around the corner.", "No, I don't like reading.", "It opens at nine.", "I go there too often."], "A",
    "Is this the way to...? ถามทาง ตอบ Yes/No แล้วบอกทาง", {"B": "ตอบเรื่องชอบอ่านหนังสือ ไม่ได้ตอบเรื่องทาง", "C": "ตอบเวลาเปิด ไม่ได้ถาม", "D": "ทวนคำ go ไม่ได้ตอบคำถาม"},
    "Is this the way to...? → Yes/No + ทาง ตัดคำตอบเรื่องเวลาและตัวที่ทวนคำ", "solve",
    stem="A: Excuse me, is this the way to the library?\nB: ______"),
 mk("qr", "question_response", 3, ["Same to you. Good luck.", "Never mind. It's fine.", "Thanks. I practised a lot.", "You're welcome. Any time."], "C",
    "A แสดงความยินดี B ตอบขอบคุณ", {"A": "ใช้ตอบคำอวยพรที่ใช้กับทั้งคู่ แต่ A ไม่ได้ชนะ", "B": "ใช้ตอบคำขอโทษ", "D": "ใช้ตอบคำขอบคุณ"},
    "Congratulations → Thanks / Thank you ตัด You're welcome (ตอบคำขอบคุณ) และ Never mind (ตอบคำขอโทษ)", "solve",
    stem="A: Congratulations on winning the speech contest!\nB: ______"),
 mk("qr", "question_response", 4, ["Yes, I mind.", "Not at all.", "Yes, please don't.", "I'm afraid I do."], "B",
    "Do you mind...? ประโยคหลังบอกว่าจะเอาสมุดมาให้ แปลว่ายอม จึงตอบ Not at all",
    {"A": "Yes = รังเกียจ ขัดกับประโยคหลัง", "C": "Yes + ห้ามทำ ขัดกับประโยคหลัง", "D": "I do = รังเกียจ ขัดกับประโยคหลัง"},
    "Do you mind → ยอม = No / Not at all ตัดทุกตัวที่แปลว่ารังเกียจ (Yes, I do)", "solve",
    stem="A: Do you mind if I borrow your notes from yesterday's class?\nB: ______ I'll bring them tomorrow."),
 mk("qr", "question_response", 3, ["For two hours.", "Next to the canteen.", "With my friends.", "About twice a week."], "D",
    "How often = บ่อยแค่ไหน ตอบด้วยความถี่", {"A": "ตอบระยะเวลา (How long)", "B": "ตอบสถานที่ (Where)", "C": "ตอบว่ากับใคร (Who with)"},
    "ฟังคำแรก How often → ความถี่ (twice a week / every day) ตัดคำตอบของ How long / Where / Who", "solve",
    stem="A: How often do you go to the school library?\nB: ______"),
 mk("qr", "question_response", 4, ["Don't worry.", "Congratulations!", "Help yourself.", "That's a good idea."], "A",
    "A บอกปัญหา B ปลอบและบอกทางแก้", {"B": "ใช้กับข่าวดี", "C": "ใช้เชิญหยิบอาหาร", "D": "ใช้ตอบคำแนะนำ แต่ A ไม่ได้แนะนำอะไร"},
    "A บอกปัญหา + ประโยคหลังช่องบอกทางแก้ → ปลอบใจ (Don't worry) ตัดคำตอบข่าวดีและคำเชิญ", "solve",
    stem="A: I've lost my student ID card.\nB: ______ You can get a new one at the registration office."),
]

CONV1 = ("Student: Excuse me, Ms. Linda. Do you have a minute?\nTeacher: Sure, [6]\n"
         "Student: It's about the science project. I was sick last week, so I couldn't finish it on time.\nTeacher: [7] Are you feeling better now?\n"
         "Student: Yes, much better, thank you. [8]\nTeacher: Let me see... You can hand it in next Monday, but not later than that.\n"
         "Student: [9] I'll work on it this weekend.\nTeacher: Good. And if you need help with the experiment, [10]\nStudent: Thank you so much, Ms. Linda.")
conv1 = [
 mk("conv", "conversation_fill", 2, ["I'm busy.", "what can I do for you?", "see you later.", "it's my pleasure."], "B",
    "Sure ตอบรับว่ามีเวลา แล้วถามต่อว่าให้ช่วยอะไร", {"A": "ขัดกับ Sure ที่ตอบรับไปแล้ว", "C": "ใช้ตอนลา", "D": "ใช้ตอบคำขอบคุณ"},
    "Do you have a minute? + Sure → ถามต่อว่าต้องการอะไร (What can I do for you?)", "solve", blank=6),
 mk("conv", "conversation_fill", 3, ["Congratulations.", "That's a great idea.", "I'm sorry to hear that.", "You're welcome."], "C",
    "นักเรียนบอกว่าป่วย ครูแสดงความเห็นใจ", {"A": "ใช้กับข่าวดี", "B": "ใช้ตอบข้อเสนอ", "D": "ใช้ตอบคำขอบคุณ"},
    "ข่าวร้าย (I was sick) → I'm sorry to hear that ประโยคหลังช่องถามว่าดีขึ้นไหม ยืนยันว่าเป็นเรื่องป่วย", "solve", blank=7),
 mk("conv", "conversation_fill", 4, ["How are you feeling today, Ms. Linda?", "Did you finish marking our projects?", "I don't really like science very much.", "Could I have a few more days to finish it?"], "D",
    "ครูตอบว่าส่งได้วันจันทร์หน้า แปลว่านักเรียนขอเวลาเพิ่ม", {"A": "ครูเพิ่งถามเรื่องนี้ไป และคำตอบของครูไม่เข้ากัน", "B": "นักเรียนเป็นคนทำงาน จะถามครูไม่ได้", "C": "ไม่เกี่ยวกับคำตอบของครู"},
    "ช่องว่างอยู่ก่อนคำตอบของครู → ดูคำตอบ (You can hand it in next Monday) แล้วหาคำขอที่ตอบแบบนั้นได้", "solve", blank=8),
 mk("conv", "conversation_fill", 4, ["That's very kind of you.", "No, I can't.", "Monday is too late.", "Never mind."], "A",
    "ครูให้เวลาเพิ่ม นักเรียนขอบคุณ และบอกว่าจะทำช่วงสุดสัปดาห์", {"B": "ขัดกับ I'll work on it this weekend", "C": "นักเรียนเป็นคนขอเวลาเพิ่มเอง", "D": "ใช้ตอบคำขอโทษ"},
    "ได้รับความช่วยเหลือ → ขอบคุณ (That's very kind of you) ประโยคหลังช่องยืนยันว่ารับข้อเสนอ", "solve", blank=9),
 mk("conv", "conversation_fill", 5, ["you must do it alone.", "I'm not here.", "just come and see me.", "don't ask anyone."], "C",
    "if you need help ... ครูเสนอความช่วยเหลือ และนักเรียนขอบคุณ", {"A": "ขัดกับ if you need help", "B": "ไม่สมเหตุผล", "D": "ขัดกับ if you need help และนักเรียนคงไม่ขอบคุณ"},
    "if you need help, ___ → ส่วนหลังต้องเป็นการเสนอช่วย ประโยคถัดไปมี Thank you so much ยืนยัน", "solve", blank=10),
]

CONV2 = ("Nok: Hi, Tom. Are you free this Saturday?\nTom: [11] Why?\nNok: Some of us are going to Khao Yai. Would you like to come?\n"
         "Tom: That sounds fun! [12]\nNok: We'll take the 7 a.m. train and come back on Sunday evening.\n"
         "Tom: Hmm, I have a part-time job on Sunday afternoon. [13]\nNok: No problem. There's a bus back on Sunday morning. You can take that one.\n"
         "Tom: Great. [14]\nNok: About 800 baht, including the train ticket and the room.\nTom: OK. [15]\nNok: Sure. I'll send you the details tonight.")
conv2 = [
 mk("conv", "conversation_fill", 3, ["I think so.", "Yes, I was.", "It's Saturday.", "I'm not sure why."], "A",
    "ตอบคำถาม Are you free...? ว่าน่าจะว่าง แล้วถามกลับว่าทำไม", {"B": "was เป็นอดีต แต่คำถามถามถึงเสาร์นี้", "C": "ทวนคำ Saturday ไม่ได้ตอบว่าว่างไหม", "D": "ตามด้วย Why? ซ้ำกันเอง"},
    "Are you...? → ตอบ Yes/No หรือ I think so ต้องตรงเวลา (are ไม่ใช่ was)", "solve", blank=11),
 mk("conv", "conversation_fill", 4, ["I went there last year.", "How are you getting there?", "I don't like fun.", "Who is Khao Yai?"], "B",
    "นกตอบเรื่องการเดินทาง (นั่งรถไฟ 7 โมง) คำถามก่อนหน้าจึงถามว่าไปอย่างไร", {"A": "ไม่เข้ากับคำตอบของนกที่บอกวิธีเดินทาง", "C": "ขัดกับ That sounds fun", "D": "เขาใหญ่เป็นสถานที่ ไม่ใช่คน"},
    "ช่องว่างอยู่ก่อนคำตอบของอีกฝ่าย → ดูคำตอบ (take the train) แล้วหาคำถามที่ได้คำตอบนั้น (How...getting there?)", "solve", blank=12),
 mk("conv", "conversation_fill", 5, ["I'll stay with you until Sunday evening.", "I don't have a job.", "Can you take the train?", "Can I come back earlier?"], "D",
    "ทอมทำงานบ่ายวันอาทิตย์ และนกตอบว่ามีรถกลับเช้าวันอาทิตย์ จึงเป็นการขอกลับก่อน",
    {"A": "ขัดกับที่ต้องทำงานบ่ายวันอาทิตย์", "B": "ขัดกับประโยคก่อนหน้าที่บอกว่ามีงาน", "C": "นกบอกแล้วว่าจะนั่งรถไฟ"},
    "ดูทั้งประโยคก่อน (มีงานบ่ายวันอาทิตย์) และหลัง (มีรถกลับเช้า) → ขอกลับเร็ว", "solve", blank=13),
 mk("conv", "conversation_fill", 4, ["When does the train leave?", "Who's coming?", "How much will it cost?", "What time is it?"], "C",
    "นกตอบเป็นราคา (About 800 baht) คำถามจึงเป็น How much", {"A": "นกบอกเวลารถไฟไปแล้ว และคำตอบเป็นราคา", "B": "คำตอบไม่ใช่ชื่อคน", "D": "คำตอบไม่ใช่เวลา"},
    "คำตอบถัดไปเป็นราคา (800 baht) → How much ไม่ต้องแปลประโยคอื่น", "solve", blank=14),
 mk("conv", "conversation_fill", 5, ["Can you add me to the group chat?", "I can't come.", "800 baht is too cheap.", "See you on Monday."], "A",
    "นกตอบ Sure และจะส่งรายละเอียดให้คืนนี้ ทอมจึงขอให้เพิ่มเข้ากลุ่มแชต", {"B": "ขัดกับ OK ที่ตอบรับ", "C": "ไม่มีใครบ่นว่าถูกเกินไป และนกจะไม่ตอบ Sure", "D": "จะเจอกันวันเสาร์ ไม่ใช่วันจันทร์"},
    "ช่องว่างก่อน Sure → ต้องเป็นคำขอ (Can you...?) ตัดประโยคบอกเล่าที่ตอบ Sure ไม่ได้", "solve", blank=15),
]

TC = ("Many Thai students now use their phones to study. [16] apps can be very useful, they can also be a distraction. "
      "A recent survey of 1,200 high school students [17] that more than half of them check social media while doing homework. "
      "Students who did this [18] lower scores on their tests than those who kept their phones in another room.\n\n"
      "Experts suggest a simple method. First, decide how long you want to study, [19] 25 minutes. Then put your phone out of reach and focus only on your work. "
      "After that, take a short [20] before you start again. This method, [21] is often called the Pomodoro Technique, helps students stay focused for longer.\n\n"
      "Of course, phones are not the [22] problem. Getting enough sleep is also important. Students who sleep less than six hours a night often find it [23] to remember what they have learned.")
tc = [
 mk("tc", "text_completion", 4, ["Because", "So", "Although", "Unless"], "C",
    "apps มีประโยชน์ แต่ก็ทำให้เสียสมาธิ สองส่วนขัดกัน จึงใช้ Although", {"A": "Because บอกเหตุผล แต่สองส่วนขัดกัน", "B": "So ไม่ใช้ขึ้นต้นประโยคย่อยแบบนี้ และบอกผล", "D": "Unless = ถ้าไม่ ความหมายไม่เข้า"},
    "ดูความสัมพันธ์ 2 ส่วน: useful ↔ distraction (ขัดกัน) → Although / While", "narrow", blank=16, rule="connector"),
 mk("tc", "text_completion", 3, ["find", "found", "finding", "has find"], "B",
    "survey ทำไปแล้ว (recent) และ Students who did this เป็นอดีต จึงใช้ found",
    {"A": "ประธาน survey เอกพจน์ต้องเติม s และเรื่องนี้เป็นอดีต", "C": "V-ing เป็นกริยาแท้ไม่ได้", "D": "has ต้องตามด้วย V3 (found) ไม่ใช่ find"},
    "ช่องว่างคือกริยาแท้ของ A recent survey → ตัด V-ing และรูปผิด (has find) ย่อหน้าเล่าเป็นอดีต (did) → found", "solve", blank=17, rule="tense"),
 mk("tc", "text_completion", 3, ["get", "getting", "gets", "got"], "D",
    "Students who did this เป็นเรื่องที่เกิดแล้วในการสำรวจ จึงใช้อดีต got",
    {"A": "ปัจจุบัน ไม่เข้ากับ did ในประโยคเดียวกัน", "B": "V-ing เป็นกริยาแท้ไม่ได้", "C": "เติม s ใช้กับประธานเอกพจน์ แต่ Students เป็นพหูพจน์"},
    "ประโยคเดียวกันมี did (อดีต) → กริยาแท้ก็อดีต (got)", "solve", blank=18, rule="tense"),
 mk("tc", "text_completion", 4, ["for example", "however", "in addition", "as a result"], "A",
    "25 minutes เป็นตัวอย่างของระยะเวลาที่ตั้งไว้ จึงใช้ for example",
    {"B": "however บอกความขัดแย้ง", "C": "in addition = นอกจากนี้ เพิ่มเรื่องใหม่", "D": "as a result บอกผลลัพธ์"},
    "หลังช่องเป็นตัวอย่างสั้น ๆ (25 minutes) ของสิ่งก่อนหน้า (how long) → for example / such as", "narrow", blank=19, rule="connector"),
 mk("tc", "text_completion", 3, ["work", "test", "break", "class"], "C",
    "take a short break = พักสั้น ๆ ก่อนเริ่มใหม่", {"A": "take a short work ไม่ใช่สำนวน", "B": "สอบไม่ใช่สิ่งที่ทำระหว่างช่วงอ่านหนังสือ", "D": "take a class = ลงเรียน ไม่เข้ากับ before you start again"},
    "take a short ___ before you start again → พัก (break) คู่คำ take a break", "meaning", blank=20, rule="vocabulary"),
 mk("tc", "text_completion", 4, ["who", "which", "where", "whose"], "B",
    "This method เป็นสิ่งของ และอยู่ในเครื่องหมายจุลภาค ช่องว่างตามด้วยกริยา is จึงใช้ which",
    {"A": "who ใช้กับคน", "C": "where ต้องตามด้วยประโยคครบ", "D": "whose ต้องตามด้วยคำนาม"},
    "คำนามสิ่งของ + , ___ + กริยา → which", "solve", blank=21, rule="relative"),
 mk("tc", "text_completion", 5, ["only", "alone", "single", "lonely"], "A",
    "the only problem = ปัญหาเดียว ประโยคถัดไปบอกปัญหาอีกเรื่อง (การนอน)",
    {"B": "alone = ลำพัง ไม่ใช้หน้าคำนามแบบนี้", "C": "the single problem ไม่ใช่สำนวนที่ใช้ในความหมายนี้", "D": "lonely = เหงา ใช้กับคน"},
    "the ___ problem + ประโยคถัดไป also important → ไม่ใช่ปัญหาเดียว = the only", "meaning", blank=22, rule="vocabulary"),
 mk("tc", "text_completion", 5, ["easy", "difficulty", "difficultly", "difficult"], "D",
    "find it + คำคุณศัพท์ และนอนน้อยทำให้จำยาก จึงใช้ difficult",
    {"A": "รูปถูก แต่นอนน้อยไม่ได้ทำให้จำง่าย", "B": "คำนาม ใช้หลัง find it ไม่ได้", "C": "ไม่มีคำนี้ใช้ในภาษาอังกฤษ"},
    "find it + ___ + to V → คำคุณศัพท์ ตัดคำนามและรูปผิด แล้วดูความหมาย (นอนน้อย → จำยาก)", "narrow", blank=23, rule="word_form"),
]

RC = ("When Pim Sirisuk was in Grade 11, she noticed that the food stalls near her school threw away large amounts of unsold food every evening. "
      "At the same time, she knew that many families in her neighborhood could not afford enough to eat. So she and two classmates created a simple LINE group called \"Leftover Heroes\".\n\n"
      "The idea was easy. Before closing, stall owners posted photos of food they had not sold. Group members could reserve it and pick it up for free or for a small price. "
      "The money collected was used to buy containers so that people did not need to use plastic bags.\n\n"
      "At first, only five stalls joined. Many owners worried that customers would stop buying food at the normal price and wait for the free food instead. "
      "However, this did not happen, because the leftover food was only available after 8 p.m. Within a year, more than forty stalls had joined, and the group had about 900 members.\n\n"
      "Pim, who is now studying environmental science at university, says the project taught her that small ideas can solve real problems. "
      "\"You don't need a big budget,\" she says. \"You need to notice what is around you.\"")
TP = "ข้อใจความหลัก: อ่านย่อหน้าแรกและประโยคสรุปท้ายบทความ ตัดตัวเลือกที่เป็นแค่รายละเอียด"
rc = [
 mk("rc", "main_idea_purpose", 3, ["Why food stalls close early", "A student project that reduces food waste", "How to use LINE groups", "Environmental science at university"], "B",
    "ทั้งบทความเล่าโครงการของนักเรียนที่นำอาหารเหลือไปให้คนอื่น ลดอาหารเหลือทิ้ง",
    {"A": "ไม่ได้พูดถึงการปิดร้านเร็ว", "C": "LINE เป็นแค่เครื่องมือของโครงการ", "D": "เป็นแค่รายละเอียดว่าตอนนี้พิมเรียนอะไร"}, TP, "strategy", question="What is the passage mainly about?"),
 mk("rc", "detail", 3, ["Her teacher asked her to do it for a class grade.", "She wanted to open her own food stall at the market.", "She needed to save money for her university fees.", "She saw food being wasted while some families needed food."], "D",
    "ย่อหน้าแรก: ร้านทิ้งอาหารทุกเย็น ในขณะที่หลายครอบครัวไม่มีเงินซื้ออาหาร",
    {"A": "ไม่ได้พูดถึงครู", "B": "เธอไม่ได้อยากเปิดร้าน", "C": "ไม่ได้พูดถึงค่าเรียน"},
    "คำถาม Why...start → ดูย่อหน้าแรกก่อนคำว่า So (So she and two classmates created...)", "strategy", question="Why did Pim start the project?"),
 mk("rc", "reference", 4, ["the unsold food", "the photo", "the price", "the stall"], "A",
    "สมาชิกจองอาหารที่ขายไม่หมด แล้วไปรับ it จึงหมายถึงอาหาร",
    {"B": "จองรูปแล้วไปรับไม่ได้", "C": "ราคาอยู่หลัง it และไปรับราคาไม่ได้", "D": "จองร้านแล้วไปรับไม่ได้"},
    "คำอ้างอิง: เอาตัวเลือกใส่แทน it ในประโยค (reserve the unsold food and pick it up) ตัวที่ความหมายเข้าคือคำตอบ", "narrow",
    question="In paragraph 2, the word \"it\" in \"reserve it\" refers to"),
 mk("rc", "detail", 3, ["Paying the stall owners", "Buying food for members", "Buying containers", "Advertising the group"], "C",
    "The money collected was used to buy containers", {"A": "ไม่ได้บอกว่าจ่ายให้เจ้าของร้าน", "B": "อาหารมาจากร้าน ไม่ได้ซื้อ", "D": "ไม่ได้พูดถึงโฆษณา"},
    "scan หา money แล้วอ่านประโยคนั้น", "strategy", question="What was the money used for?"),
 mk("rc", "detail", 4, ["They thought the food would go bad.", "They thought customers would wait for cheaper food.", "They did not know how to use LINE.", "They had to stay open after 8 p.m."], "B",
    "Many owners worried that customers would stop buying food at the normal price and wait for the free food instead",
    {"A": "ไม่ได้พูดถึงอาหารเสีย", "C": "ไม่ได้พูดถึงการใช้ LINE ไม่เป็น", "D": "8 p.m. คือเวลาที่อาหารเหลือเริ่มมีให้ ไม่ได้บอกว่าต้องเปิดร้านถึงดึก"},
    "scan หา worried แล้วเทียบคำ: wait for the free food = wait for cheaper food", "strategy", question="Why were some stall owners worried at first?"),
 mk("rc", "inference", 5, ["The owners lowered their normal prices.", "Customers did not like leftover food.", "The group had only five members.", "The leftover food was available only after 8 p.m."], "D",
    "However, this did not happen, because the leftover food was only available after 8 p.m. ลูกค้าที่อยากกินมื้อเย็นจึงยังซื้อตามปกติ",
    {"A": "ไม่ได้บอกว่าลดราคา", "B": "ไม่ได้บอกว่าลูกค้าไม่ชอบ", "C": "5 คือจำนวนร้านตอนแรก ไม่ใช่สมาชิก"},
    "คำถามถามเหตุผล → scan หา because ประโยคเดียวกับ this did not happen", "strategy", question="Why did the owners' worry not come true?"),
 mk("rc", "word_in_context", 5, ["find", "cook", "have enough money for", "share"], "C",
    "could not afford enough to eat = ไม่มีเงินพอซื้ออาหาร", {"A": "find = หา", "B": "cook = ทำอาหาร", "D": "share = แบ่งปัน"},
    "ใส่ตัวเลือกแทนในประโยค 'could not have enough money for enough to eat' และบริบท families ที่ต้องการอาหาร → ไม่มีเงิน", "meaning",
    question="In paragraph 1, the word \"afford\" is closest in meaning to"),
]

allq = qr + conv1 + conv2 + tc + rc
assert len(allq) == 30
print("keys", dict(sorted(Counter(i["key"] for i in allq).items())), "levels", dict(sorted(Counter(i["difficulty_level"] for i in allq).items())))
for body in (CONV1, CONV2, TC, RC):
    print("words", len(body.split()))

out = {"set_id": "UT-001", "exam": "tcas_tgat1_english_style", "version": 1, "created": "2026-11-27",
       "note": "EZPZ original 30-item short test in the style of TGAT1 (mytcas blueprint 91). Not an official TCAS paper.",
       "minutes": 30, "pass_items": None,
       "sections": [["qr", "ถาม-ตอบ"], ["conv", "บทสนทนา"], ["tc", "เติมข้อความ"], ["rc", "อ่านจับใจความ"]],
       "meta": {"title": "TGAT1 ภาษาอังกฤษ แบบสั้น", "bar": "TGAT1 แบบสั้น 30 ข้อ · แนะนำ: ถาม-ตอบ + บทสนทนา 12 นาที เติมข้อความ + อ่าน 18 นาที",
                "note": "ข้อสอบชุดนี้ EZPZ แต่งขึ้นใหม่ตามโครงสร้าง TGAT1 การสื่อสารภาษาอังกฤษ (ครึ่งหนึ่งของข้อสอบจริง) ไม่ใช่ข้อสอบจริงและไม่ได้มาจาก ทปอ. คะแนนที่ได้เป็นค่าประมาณ",
                "scale": 100, "national_mean": 40.17, "mean_year": "2569",
                "lessons": {"qr": "U02", "conv": "U03", "tc": "U04, U05", "rc": "U07, U08"},
                "goal": "สอบเข้ามหาวิทยาลัย (TGAT / A-Level)", "src": "tgat"},
       "items": qr,
       "sets": [
           {"group_id": "UT-001-C1", "section": "conv", "passages": [{"passage_type": "dialogue", "title": "", "body": CONV1}], "items": conv1},
           {"group_id": "UT-001-C2", "section": "conv", "passages": [{"passage_type": "dialogue", "title": "", "body": CONV2}], "items": conv2},
           {"group_id": "UT-001-T1", "section": "tc", "passages": [{"passage_type": "article", "title": "", "body": TC}], "items": tc},
           {"group_id": "UT-001-R1", "section": "rc", "passages": [{"passage_type": "article", "title": "", "body": RC}], "items": rc},
       ]}
p = ROOT / "items" / "uni" / "UT-001.json"
p.parent.mkdir(parents=True, exist_ok=True)
p.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("wrote", p)
