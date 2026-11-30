"""UNI-ENG U16 second full TGAT1 mock UT-003 (60 items), calibrated to the real TGAT1 national mean (~40%).
Target mix: A2 6 / B1 30 / B2 21 / C1 3 (average difficulty_level about 5.0). Same layout as UT-002.
Rows give the correct option first; the key letter cycles A-D by item number.
Usage: python -I -X utf8 tools/generators/make_ut3.py [repo root]"""
import json, sys
from collections import Counter
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2]
L = "ABCD"
CEFR = {2: "A2", 3: "A2", 4: "B1", 5: "B1", 6: "B2", 7: "B2", 8: "C1", 9: "C1"}
S, N, M, ST = "solve", "narrow", "meaning", "strategy"
P = "UT-003"


def place(n, correct, wrongs, wnotes):
    """Item n (1-based) gets key L[(n-1) % 4]; wrong options keep their order in the other slots."""
    key = L[(n - 1) % 4]
    opts, notes, w = [], {}, 0
    for letter in L:
        if letter == key:
            opts.append(correct)
        else:
            opts.append(wrongs[w]); notes[letter] = wnotes[w]; w += 1
    return key, dict(zip(L, opts)), notes


def item(n, section, qtype, rule, lvl, text, correct, wrongs, why, wnotes, trick, tlevel, kind):
    iid = f"{P}-{n:02d}"
    assert len(wrongs) == 3 and len(wnotes) == 3, iid
    longest = max(len(w) for w in wrongs)
    assert not (len(correct) > 25 and len(correct) > 1.6 * longest), (iid, "LONG")
    key, opts, notes = place(n, correct, wrongs, wnotes)
    d = {"item_id": iid, "section": section, "question_type": qtype, "rule": rule, "difficulty_level": lvl, "cefr": CEFR[lvl],
         "domain": "student_life", "options": opts, "key": key, "rationale_th": why, "distractor_notes_th": notes,
         "trick_th": trick, "trick_level": tlevel, "status": "draft", "pool": "course"}
    if kind == "stem":
        assert text.count("______") == 1, iid
        d["stem"] = text
    elif kind == "blank":
        d["blank"] = text
    else:
        d["question"] = text
    d["n"] = n
    return d


TQ = "ช่องอยู่ก่อนคำตอบ → ดูคำตอบแล้วหาคำถาม"
TA = "ประโยคหลังช่องตัดสินคำตอบ"
TM = "ใจความหลัก: ย่อหน้าแรก + ประโยคสรุป ตัดตัวที่เป็นแค่รายละเอียด"
TD = "scan หาคำสำคัญจากคำถาม อ่านแค่ประโยคนั้น"
TI = "อนุมาน: ต้องชี้ประโยคในบทความที่รองรับได้ ตัดตัวที่ฟังดูดีแต่ไม่มีหลักฐาน"

# ------------------------------------------------------------ 1-10 question-response
QR = [
 ("Q1", 2, "A: How often does your badminton club meet?\nB: ______", "Twice a week, usually.", ["For about two hours.", "In the sports hall.", "Yes, it meets."],
  "How often ถามความถี่ ตอบจำนวนครั้ง", ["ตอบระยะเวลา (How long)", "ตอบสถานที่ (Where)", "ตอบ Yes กับคำถาม Wh- ไม่ได้"], "How often → กี่ครั้ง (twice a week)", S),
 ("Q3", 3, "A: Would you mind keeping an eye on my bag for a minute?\nB: ______", "Not at all. Go ahead.", ["Yes, I mind. Go ahead.", "No, my eyes are tired.", "It's a very heavy bag."],
  "Would you mind = รังเกียจไหม ถ้ายอมช่วยต้องตอบปฏิเสธ (Not at all)", ["Yes, I mind = ไม่ยอม แต่ต่อด้วย Go ahead ขัดกันเอง", "แปล keep an eye ตรงตัว (ช่วยดูแล ไม่ใช่ดวงตา)", "ไม่ได้ตอบว่าจะช่วยหรือไม่"],
  "Would you mind...? ยอม = Not at all / No problem", S),
 ("Q2", 4, "A: You haven't seen my calculator anywhere, have you?\nB: ______ It was next to the printer a minute ago.", "Yes, I have.", ["No, I have.", "Yes, I haven't.", "No, I didn't see it."],
  "B เห็นเครื่องคิดเลข (อยู่ข้างเครื่องพิมพ์) จึงตอบ Yes, I have", ["No ต้องคู่กับ haven't", "Yes ต้องคู่กับ have", "ขัดกับประโยคหลังที่บอกว่าเห็น"],
  "คำถามท้ายประโยค ตอบตามความจริง: เห็น = Yes, I have / ไม่เห็น = No, I haven't", S),
 ("Q4", 4, "A: I'm heading to the canteen. Can I get you anything?\nB: ______", "An iced tea would be great, thanks.", ["Yes, you can get anything.", "The canteen closes at three.", "Sure, I'll get you something."],
  "A เสนอจะซื้อของมาให้ B บอกสิ่งที่อยากได้และขอบคุณ", ["แปล Can I ตรงตัว ไม่ได้บอกว่าอยากได้อะไร", "ไม่ได้ตอบข้อเสนอ", "เป็นประโยคของคนเสนอ (A) ไม่ใช่คนรับ"],
  "Can I get you anything? = เสนอ → บอกของที่อยากได้ + thanks / No, thanks", S),
 ("Q5", 5, "A: I didn't get the scholarship after all.\nB: ______ You put so much work into that application.", "Oh no, that's a real shame.", ["Well done! You deserve it.", "Never mind, it's my fault.", "Lucky you! When do you start?"],
  "ไม่ได้ทุน = ข่าวร้าย ต้องแสดงความเสียใจ และประโยคหลังเห็นใจที่ทำงานหนัก", ["ใช้กับข่าวดี", "B ไม่ได้ทำผิดอะไร", "ใช้กับข่าวดี (ได้ทุน)"],
  "after all = สุดท้ายก็... + didn't → ข่าวร้าย → What a shame / I'm sorry to hear that", S),
 ("Q6", 4, "A: I don't think online classes are as effective as face-to-face ones.\nB: ______ I find it much harder to concentrate at home.", "I'm with you on that.", ["Neither am I.", "I couldn't disagree more.", "So do I."],
  "ประโยคหลังบอกว่าเรียนที่บ้านไม่มีสมาธิ = เห็นด้วยกับ A · I'm with you on that = เห็นด้วย", ["A ใช้ don't think ต้องเป็น Neither do I ไม่ใช่ am", "= ไม่เห็นด้วยอย่างยิ่ง ขัดกับประโยคหลัง", "So do I ใช้กับประโยคบอกเล่า แต่ A พูดปฏิเสธ"],
  "ประโยคหลังช่องบอกท่าที (เห็นด้วย) แล้วตัดตัวที่กริยาช่วยไม่ตรง", S),
 ("I1", 6, "A: How did your presentation go? You were so nervous yesterday.\nB: ______ The teacher even asked for a copy of my slides.", "Better than I expected, actually.", ["I'm afraid it was a disaster.", "It went on for hours.", "It's going to be fine, don't worry."],
  "ครูขอสไลด์ไปด้วย = ผลออกมาดี ดีกว่าที่คิดไว้", ["ขัดกับที่ครูขอสไลด์ (even = ถึงขั้น ในทางดี)", "go on = ยืดเยื้อ ไม่ได้ตอบว่าผลเป็นอย่างไร", "พูดถึงอนาคต แต่การนำเสนอจบไปแล้ว"],
  "How did it go? = ผลเป็นยังไง → ดูประโยคหลังว่าดีหรือแย่", M),
 ("Q1", 5, "A: Do you happen to know where the nearest ATM is?\nB: ______", "There's one inside the mall.", ["Yes, I happen to know.", "It takes about ten minutes.", "No, I don't have any cash."],
  "Do you happen to know where...? = ถามสถานที่แบบสุภาพ ตอบสถานที่", ["ตอบ Yes แต่ไม่บอกที่ ไม่ได้ช่วยอะไร", "ตอบเวลาเดินทาง ไม่ใช่ที่", "A ไม่ได้ขอยืมเงิน"],
  "คำถามซ้อน (Do you know where...?) → คำตอบจริงคือ where = สถานที่", S),
 ("I1", 6, "A: Should we start the group report tonight?\nB: ______ We have three other deadlines this week, so let's not leave it until the last minute.", "The sooner, the better.", ["There's no rush at all.", "Better late than never.", "Let's sleep on it."],
  "B ไม่อยากทิ้งงานไว้ถึงนาทีสุดท้าย จึงเห็นว่าเริ่มเร็วยิ่งดี", ["= ไม่ต้องรีบ ขัดกับประโยคหลัง", "= ช้าดีกว่าไม่ทำ ใช้เมื่อทำช้าไปแล้ว", "= ขอคิดถึงพรุ่งนี้ ขัดกับที่อยากเริ่มเลย"],
  "ประโยคหลัง (don't leave it until the last minute) = รีบทำ → เลือกสำนวนที่แปลว่ายิ่งเร็วยิ่งดี", M),
 ("I1", 7, "A: Did you manage to talk Ploy into joining the volunteer trip?\nB: ______ She'd signed up before I even asked.", "It didn't take any persuading.", ["No, she turned me down flat.", "I'm still working on her.", "She wouldn't hear of it."],
  "พลอยสมัครเองก่อนจะถูกชวน จึงไม่ต้องเกลี้ยกล่อมเลย", ["turn down flat = ปฏิเสธทันที ขัดกับที่เธอสมัครแล้ว", "= ยังเกลี้ยกล่อมอยู่ แต่เธอสมัครไปแล้ว", "wouldn't hear of it = ไม่ยอมเด็ดขาด ขัดกับที่สมัคร"],
  "talk someone into = เกลี้ยกล่อม · ประโยคหลังบอกว่าสมัครเองแล้ว → ตัดทุกตัวที่แปลว่าปฏิเสธ", M),
]
items = [item(i, "qr", "question_response", r, lv, st, c, w, why, wn, tr, tl, "stem") for i, (r, lv, st, c, w, why, wn, tr, tl) in enumerate(QR, 1)]

# ------------------------------------------------------------ 11-30 conversations
SC1 = ("Officer: Good morning. [11]\nStudent: Hi. I'd like to change my dorm room. My roommate and I have very different schedules.\n"
       "Officer: I see. [12] Most rooms are full until the end of the semester.\nStudent: Oh. Is there a waiting list I could join?\n"
       "Officer: Yes. [13] We'll email you if something comes up.\nStudent: That's fine. Thanks for your help.")
SC2 = ("Nok: I heard you're thinking of quitting the basketball team.\nTon: [14] My grades have dropped since I joined, and my parents aren't happy.\n"
       "Nok: That's a pity. You're one of our best players. [15]\nTon: I've thought about that, but the coach says everyone must attend all four practices a week.\n"
       "Nok: [16] Maybe you could talk to him about it after the exams.\nTon: Maybe. I'll see how it goes.")
SC3 = ("Agent: Thank you for calling ShopEasy. How can I help?\nCustomer: [17]\nAgent: I'm sorry to hear that. Could you give me your order number?\n"
       "Customer: It's 58214.\nAgent: Thanks. [18]\nCustomer: Yes, the jacket arrived on Monday, but it's a size too small.\n"
       "Agent: [19] We can send you a larger one free of charge, or give you a full refund.\nCustomer: [20] I really like the colour.\n"
       "Agent: No problem. A courier will collect the old one on Thursday.")
LC1 = ("Advisor: Come in, Kan. You wanted to see me?\nKan: [21] I need some advice about next semester.\nAdvisor: Of course. What's on your mind?\n"
       "Kan: I've been offered an internship at a design company, but I've also applied for the exchange programme in Japan. [22]\n"
       "Advisor: When do you need to give the company an answer?\nKan: By Friday. The exchange results won't be out until next month.\n"
       "Advisor: [23] Have you asked the company whether they could wait?\nKan: Not yet. I was worried they'd think I wasn't serious.\n"
       "Advisor: [24] Most companies respect honesty, and the worst they can say is no.\nKan: I suppose you're right. [25]\n"
       "Advisor: Good. And whatever happens, you'll have gained useful experience.")
LC2 = ("Mai: So, how are the plans for the charity concert going?\nJay: Not great, to be honest. [26]\nMai: Really? But we sold nearly 300 tickets last year.\n"
       "Jay: I know, but this year the hall costs twice as much. [27]\nMai: What if we held it outdoors, on the football field?\n"
       "Jay: [28] But what happens if it rains?\nMai: We could rent a few large tents. They're much cheaper than the hall.\n"
       "Jay: [29] I'll ask the sports department tomorrow.\nMai: Great. And let's ask some local cafés to sponsor us, too.\nJay: [30] Every little bit helps.")
CONV = {
 11: ("D4", 2, "What can I do for you?", ["I'd like to change my room.", "Where is the dorm office?", "Thanks for your help."],
      "เจ้าหน้าที่ทักแล้วถามว่าให้ช่วยอะไร นักศึกษาจึงบอกธุระ", ["เป็นประโยคของนักศึกษา ไม่ใช่เจ้าหน้าที่", "เจ้าหน้าที่อยู่ในสำนักงานแล้ว", "ใช้ตอนจบการสนทนา"], "บทบาท: เจ้าหน้าที่ → What can I do for you?", S),
 12: ("D1", 4, "I'm afraid that might take a while.", ["Sure, you can move today.", "Your roommate seems nice.", "That's a great schedule."],
      "ประโยคหลังบอกว่าห้องเต็มถึงปลายเทอม แปลว่าต้องรอนาน", ["ขัดกับ Most rooms are full", "ไม่เกี่ยวกับเรื่องย้ายห้อง", "ไม่ได้ตอบคำขอ"], TA + " (rooms are full → ข่าวไม่ดี → I'm afraid...)", S),
 13: ("D1", 5, "Just fill in this form with your details.", ["No, there isn't one.", "Your new room is ready.", "You'll have to move out today."],
      "เจ้าหน้าที่ตอบ Yes ว่ามีรายชื่อรอ แล้วจะอีเมลไปหา จึงต้องให้กรอกข้อมูลติดต่อ", ["ขัดกับ Yes ที่เพิ่งตอบ", "ขัดกับที่ห้องยังเต็มและต้องรอ", "ไม่มีเหตุให้ต้องย้ายออก"], "Yes + We'll email you → ต้องมีข้อมูลติดต่อ (fill in a form)", S),
 14: ("D1", 4, "I'm seriously considering it.", ["No way, I love it too much.", "Who told you that? It's not true.", "I've already joined another team."],
      "ประโยคหลังให้เหตุผลว่าทำไมอยากออก (เกรดตก พ่อแม่ไม่พอใจ) จึงยอมรับว่ากำลังคิดจะออกจริง", ["ขัดกับเหตุผลที่ตามมา", "ปฏิเสธข่าว แต่ประโยคหลังอธิบายเหตุผลที่จะออก", "เหตุผลคือเกรดตก ย้ายทีมไม่ช่วยอะไร"], TA, S),
 15: ("I3", 6, "Couldn't you skip some of the practices?", ["Why don't you just quit, then?", "Have your grades gone up since?", "Who's the new coach this year?"],
      "ต้นตอบว่าโค้ชบังคับให้มาซ้อมครบทั้ง 4 ครั้ง แปลว่านกเสนอให้ซ้อมน้อยลง", ["ขัดกับ That's a pity ที่นกไม่อยากให้ออก", "ต้นเพิ่งบอกว่าเกรดตก", "คำตอบไม่ใช่เรื่องโค้ชคนใหม่"], TQ + " (attend all four → ข้อเสนอเรื่องจำนวนครั้งที่ซ้อม)", N),
 16: ("I2", 5, "That seems a bit strict.", ["That's very generous of him.", "Then you have no problem.", "I'm glad to hear that."],
      "กฎต้องซ้อมครบทุกครั้งทำให้ต้นลำบาก นกจึงว่ากฎเข้มไป แล้วแนะนำให้ไปคุยกับโค้ช", ["กฎนี้ไม่ใช่ความใจดี", "ต้นยังมีปัญหาอยู่", "ข่าวนี้ไม่ใช่ข่าวดีสำหรับต้น"], "ประโยคหลัง (talk to him about it) = มองว่ากฎเป็นปัญหา → ท่าทีเชิงลบ", M),
 17: ("D4", 3, "I've got a problem with my order.", ["I'd like to order a jacket.", "Can I speak to the courier?", "Thank you for calling."],
      "พนักงานตอบ I'm sorry to hear that และขอเลขคำสั่งซื้อ แปลว่าลูกค้ามีปัญหากับของที่สั่ง", ["ถ้าจะสั่งใหม่ พนักงานจะไม่ขอโทษ", "พนักงานไม่ได้โอนสายไปหาคนส่งของ", "เป็นประโยคของพนักงาน"], "บทบาท + คำตอบหลังช่อง (I'm sorry to hear that) → ลูกค้าแจ้งปัญหา", S),
 18: ("D2", 4, "Has the item been delivered?", ["What colour would you like?", "How would you like to pay?", "Is this your first order?"],
      "ลูกค้าตอบ Yes, the jacket arrived on Monday คำถามจึงถามว่าของส่งถึงหรือยัง", ["คำตอบไม่ใช่สี", "คำตอบไม่ใช่วิธีจ่ายเงิน", "Yes แล้วเล่าว่าของมาถึง ไม่เข้ากับคำถามนี้"], TQ, S),
 19: ("I2", 6, "We apologise for the inconvenience.", ["I'm afraid we can't help with that.", "That's good news.", "Then you'll have to pay for a new one."],
      "ได้ของผิดไซซ์ พนักงานขอโทษก่อน แล้วเสนอทางแก้", ["ขัดกับที่เสนอเปลี่ยนหรือคืนเงินทันที", "ของผิดไซซ์ไม่ใช่ข่าวดี", "ขัดกับ free of charge"], TA + " (มีทางแก้ให้ → ขอโทษ ไม่ใช่ปฏิเสธ)", S),
 20: ("D1", 5, "I'd prefer an exchange, please.", ["I'd rather have my money back.", "I don't want it any more.", "Can I change the colour?"],
      "ลูกค้าชอบสีนี้มาก จึงขอเปลี่ยนเป็นตัวใหญ่ขึ้น (exchange) ไม่ขอคืนเงิน", ["= ขอคืนเงิน ขัดกับที่ชอบสี", "ขัดกับที่ชอบเสื้อตัวนี้", "ขัดกับ I really like the colour"], TA + " (ชอบสี → เก็บตัวเดิมแต่เปลี่ยนไซซ์)", N),
 21: ("D4", 3, "Yes, if you have a few minutes.", ["Sorry, I'm in a hurry.", "Come in and sit down.", "No, I'm just passing by."],
      "กานต์ตอบว่าใช่ แล้วบอกว่าอยากได้คำแนะนำ", ["ขัดกับที่ขอคำปรึกษาต่อ", "เป็นประโยคของอาจารย์", "ขัดกับ I need some advice"], "บทบาท: นักศึกษามาหาอาจารย์ → ตอบรับแบบสุภาพ", S),
 22: ("D1", 5, "I'm not sure which to go for.", ["I've already accepted the internship.", "Japan is my favourite country.", "The company has rejected me."],
      "มีสองทางเลือก (ฝึกงาน กับ แลกเปลี่ยน) และมาขอคำแนะนำ จึงยังเลือกไม่ได้", ["ถ้ารับแล้วไม่ต้องขอคำแนะนำ และอาจารย์ยังถามว่าต้องตอบบริษัทเมื่อไร", "ไม่ใช่ปัญหาที่มาปรึกษา", "ขัดกับ I've been offered an internship"], "go for = เลือก · มี but + 2 ทางเลือก → ลังเล", N),
 23: ("I2", 6, "So the timing is a problem.", ["Then the choice is easy.", "Congratulations on getting in!", "So you'll be in Japan by Friday."],
      "ต้องตอบบริษัทวันศุกร์ แต่ผลแลกเปลี่ยนออกเดือนหน้า เวลาจึงไม่ลงกัน", ["ยังเลือกไม่ได้เพราะไม่รู้ผล", "ผลยังไม่ออก", "ผลยังไม่ออกและไม่ได้ไปวันศุกร์"], "เทียบสองเวลา (By Friday ↔ next month) → ปัญหาเรื่องเวลา", N),
 24: ("D1", 4, "I don't think you need to worry about that.", ["You're right to be worried.", "They will probably say no.", "Then don't ask them anything."],
      "ประโยคหลังบอกว่าบริษัทส่วนใหญ่ชอบความตรงไปตรงมา จึงบอกว่าไม่ต้องกังวล", ["ขัดกับ Most companies respect honesty", "อาจารย์บอกแค่ว่าแย่ที่สุดคือเขาปฏิเสธ ไม่ได้บอกว่าน่าจะปฏิเสธ", "ขัดกับที่อาจารย์แนะนำให้ถาม"], TA, S),
 25: ("D1", 7, "I'll raise it with them today.", ["I'll turn down both offers.", "I'll wait until next month to reply.", "I'll keep it to myself for now."],
      "กานต์ยอมรับคำแนะนำ (you're right) ว่าจะไปถามบริษัทวันนี้ raise it with = ยกเรื่องขึ้นมาคุย", ["ยังไม่รู้ผลแลกเปลี่ยน และอาจารย์ตอบ Good", "เลยกำหนดวันศุกร์", "= ไม่บอกใคร ขัดกับคำแนะนำให้ถาม"], "I suppose you're right → ทำตามคำแนะนำ (ถามบริษัท)", M),
 26: ("D1", 4, "We might not be able to cover our costs.", ["Everything is going perfectly.", "We've already sold out.", "The band cancelled yesterday."],
      "ใหม่แย้งว่าปีที่แล้วขายบัตรได้ 300 ใบ แปลว่าเจย์กังวลเรื่องเงิน", ["ขัดกับ Not great", "ขายหมดแล้วจะไม่บอกว่า Not great", "ใหม่ตอบเรื่องยอดขายบัตร ไม่ใช่เรื่องวง"], "ประโยคหลังช่อง (But we sold 300 tickets) โต้แย้งเรื่องเงิน → ช่องคือความกังวลเรื่องเงิน", N),
 27: ("D1", 6, "Ticket sales alone won't be enough.", ["So we'll make twice as much profit.", "That's why the hall is so popular.", "Luckily, the price has come down."],
      "ค่าหอประชุมแพงขึ้นเท่าตัว เงินจากขายบัตรอย่างเดียวจึงไม่พอ", ["ค่าใช้จ่ายเพิ่ม กำไรไม่เพิ่ม", "ไม่เกี่ยวกับปัญหาเงิน", "ขัดกับ costs twice as much"], "เหตุ (แพงขึ้น 2 เท่า) → ผล (เงินไม่พอ)", N),
 28: ("D3", 5, "That's not a bad idea.", ["That's out of the question.", "No, the field is too small.", "I've never been there."],
      "But what happens if it rains? = เห็นด้วยแต่มีข้อกังวล จึงต้องตอบรับก่อน", ["= เป็นไปไม่ได้เลย ไม่ต้องถามต่อเรื่องฝน", "ปฏิเสธแล้วไม่ต้องห่วงเรื่องฝน", "ไม่เกี่ยวกับข้อเสนอ"], "[ช่อง] + But... → ช่องคือการยอมรับบางส่วน", S),
 29: ("I3", 6, "It's worth looking into.", ["Tents are far too expensive.", "Let's book the hall, then.", "I'd rather cancel the concert."],
      "เจย์จะไปถามฝ่ายกีฬาพรุ่งนี้ แปลว่าเห็นว่าน่าลองดู", ["ขัดกับ much cheaper than the hall", "ขัดกับที่จะไปขอใช้สนาม", "ขัดกับที่จะไปติดต่อต่อ"], TA + " (I'll ask... → เห็นด้วย)", M),
 30: ("I1", 8, "It can't hurt to ask.", ["It's not worth the effort.", "They'll never agree to it.", "Let's not push our luck."],
      "Every little bit helps = ได้นิดหน่อยก็ยังดี จึงเห็นด้วยว่าลองขอดู ไม่เสียอะไร", ["ขัดกับ Every little bit helps", "มองแง่ร้าย ขัดกับประโยคหลัง", "push our luck = เสี่ยงเกินไป จึงไม่ควรขอ ขัดกับประโยคหลัง"],
      "can't hurt = ไม่เสียหาย (ปฏิเสธแต่ความหมายบวก) · ประโยคหลังบวก → เลือกตัวบวก", M),
}
GROUPS = []
for gid, sec, body, nums in (("SC1", "sconv", SC1, range(11, 14)), ("SC2", "sconv", SC2, range(14, 17)), ("SC3", "sconv", SC3, range(17, 21)),
                             ("LC1", "lconv", LC1, range(21, 26)), ("LC2", "lconv", LC2, range(26, 31))):
    its = []
    for n in nums:
        rule, lvl, c, w, why, wn, tr, tl = CONV[n]
        assert f"[{n}]" in body
        its.append(item(n, sec, "conversation_fill", rule, lvl, n, c, w, why, wn, tr, tl, "blank"))
    GROUPS.append({"group_id": f"{P}-{gid}", "section": sec, "passages": [{"passage_type": "dialogue", "title": "", "body": body}], "items": its})

# ------------------------------------------------------------ 31-45 text completion
TC1 = ("Cities are often several degrees hotter than the countryside around them, an effect known as the \"urban heat island.\" "
       "Concrete and asphalt absorb heat during the day and [31] it slowly at night, so temperatures stay high long after sunset. "
       "In Bangkok, researchers [32] that some districts can be up to 7°C warmer than nearby farmland. Planting trees is one of the simplest ways to [33] this problem. "
       "A single large tree can cool the air around it as much as several air conditioners, [34] it provides shade and releases water through its leaves. "
       "[35], trees are not a quick fix. A young tree may need ten years or more to grow large enough to make a real difference, and many die before they reach that size "
       "because of poor soil or [36] maintenance. For this reason, experts argue that cities should not only plant more trees but also protect the old ones [37] already exist. "
       "Green roofs and lighter-coloured buildings, which reflect sunlight [38] absorbing it, can also help in the meantime.")
TC2 = ("Buying second-hand clothes used to be something people did only when they [39] afford new ones. Today, it has become a popular choice, especially among young shoppers "
       "[40] care about the environment. The fashion industry produces a huge amount of waste: millions of tonnes of clothing end up in landfills every year, and making "
       "a single pair of jeans can [41] thousands of litres of water. By buying used items, shoppers can [42] the life of clothes that would otherwise be thrown away. "
       "Online platforms have made this easier than ever. Sellers simply upload photos, and buyers can browse thousands of items [43] leaving home. "
       "Critics, however, point out that the trend is not entirely positive. Some people buy far more than they need simply because the prices are low, which [44] "
       "the very purpose of shopping second-hand. [45], the most sustainable option is still to buy less and keep clothes for longer.")
TCQ = {
 31: ("G1", 4, "release", ["releasing", "released", "releases"], "and เชื่อมกริยา 2 ตัวของประธานเดียวกัน (Concrete and asphalt absorb ... and release) ใช้รูปเดียวกับ absorb",
      ["ไม่ขนานกับ absorb", "ไม่ขนานกับ absorb (ประโยคเป็นปัจจุบัน)", "ประธานพหูพจน์ (2 สิ่ง) ไม่เติม s"], "and เชื่อมกริยา → รูปเดียวกับตัวหน้า (absorb → release)", S),
 32: ("T1", 5, "have found", ["has found", "finding", "have been found"], "researchers พหูพจน์ และค้นพบมาจนถึงตอนนี้ ใช้ have found ตามด้วย that-clause (เป็น active)",
      ["has ใช้กับประธานเอกพจน์", "V-ing เป็นกริยาแท้ไม่ได้", "passive ผิด: นักวิจัยเป็นคนค้นพบ และมี that ตามเป็นกรรม"], "ประธานพหูพจน์ + กรรมเป็น that... → active (have found)", S),
 33: ("E7", 6, "tackle", ["deal", "cope", "struggle"], "tackle a problem = จัดการปัญหา ตามด้วยกรรมได้ทันที",
      ["ต้องเป็น deal with", "ต้องเป็น cope with", "ต้องเป็น struggle with และแปลว่าดิ้นรน"], "หลังช่องเป็นกรรมเลย ไม่มีบุพบท → ตัดกริยาที่ต้องมี with", N),
 34: ("K2", 4, "because", ["because of", "so that", "although"], "ต้นไม้ทำให้เย็นได้ เพราะให้ร่มเงาและคายน้ำ และหลังช่องเป็นประโยค",
      ["ต้องตามด้วยคำนาม แต่หลังช่องเป็นประโยค", "= เพื่อที่จะ ความหมายไม่ใช่จุดประสงค์", "ไม่ได้ขัดกัน"], "หลังช่องเป็นประโยค + ให้เหตุผล → because", N),
 35: ("K1", 6, "That said", ["In other words", "As a result", "Even though"], "ก่อนหน้าชมว่าต้นไม้ช่วยได้ แต่ประโยคนี้บอกข้อเสีย (not a quick fix) = ขัดกัน That said = อย่างไรก็ตาม",
      ["ใช้อธิบายซ้ำด้วยคำอื่น ไม่ได้ขัดกัน", "ไม่ใช่ผลของประโยคก่อน", "ต้องเชื่อม 2 ประโยคในประโยคเดียว ใช้ขึ้นต้นแล้วตามด้วยจุลภาคไม่ได้"], "ดีมาก → แต่ไม่เร็ว = ขัดกัน · มีจุลภาคตามหลัง → That said / However", N),
 36: ("V1", 7, "inadequate", ["sufficient", "regular", "careful"], "ต้นไม้ตายเพราะดินไม่ดี หรือการดูแลที่ไม่เพียงพอ (inadequate) ต้องเป็นคำเชิงลบคู่กับ poor soil",
      ["= เพียงพอ ไม่ทำให้ต้นไม้ตาย", "การดูแลสม่ำเสมอไม่ทำให้ตาย", "การดูแลอย่างดีไม่ทำให้ตาย"], "or เชื่อมเหตุผลแนวเดียวกับ poor → คำเชิงลบ", N),
 37: ("R1", 5, "that", ["what", "where", "they"], "the old ones (ต้นไม้เก่า) + กริยา exist ใช้ that ขยายคำนาม",
      ["what ไม่ตามหลังคำนาม", "where ต้องตามด้วยประโยคครบ แต่ที่นี่ขาดประธาน", "ทำให้มีกริยาแท้ 2 ตัวโดยไม่มีคำเชื่อม"], "คำนาม + ___ + กริยา → who/which/that", S),
 38: ("V1", 6, "instead of", ["instead", "because of", "as long as"], "สะท้อนแสงแดด แทนที่จะดูดซับ และหลังช่องเป็น V-ing",
      ["ขาด of จึงตามด้วย V-ing ไม่ได้", "ความหมายผิด สะท้อนแสงไม่ได้เกิดจากการดูดซับ", "ต้องตามด้วยประโยค ไม่ใช่ V-ing"], "หลังช่องเป็น V-ing → ต้องเป็นบุพบท (instead of) แล้วค่อยดูความหมาย", N),
 39: ("T1", 2, "couldn't", ["could", "mustn't", "needn't"], "ซื้อของมือสองเมื่อไม่มีเงินซื้อของใหม่ และเล่าอดีต (used to)",
      ["ความหมายกลับ: มีเงินซื้อของใหม่ก็ไม่ต้องซื้อมือสอง", "= ห้าม ความหมายไม่เข้า", "= ไม่จำเป็น ความหมายไม่เข้า"], "afford = มีเงินพอ · ซื้อมือสองเพราะไม่มีเงิน → couldn't afford", S),
 40: ("R1", 4, "who", ["whose", "which", "what"], "young shoppers เป็นคน และหลังช่องเป็นกริยา care",
      ["ต้องตามด้วยคำนาม", "ใช้กับสิ่งของ", "ไม่ตามหลังคำนาม"], "คน + กริยา → who", S),
 41: ("E7", 6, "consume", ["spend", "contain", "save"], "การผลิตกางเกงยีนส์ใช้น้ำหลายพันลิตร (consume = ใช้ทรัพยากร)",
      ["spend ใช้กับเงินหรือเวลา ไม่ใช้กับน้ำ", "กางเกงไม่ได้บรรจุน้ำไว้", "ความหมายกลับ ย่อหน้ากำลังพูดถึงความสิ้นเปลือง"], "คำคู่: consume water / energy · spend money / time", N),
 42: ("E7", 5, "extend", ["expand", "widen", "rise"], "extend the life of = ยืดอายุการใช้งาน",
      ["= ขยายขนาด ไม่ใช้กับอายุ", "= ทำให้กว้างขึ้น", "เป็นกริยาไม่มีกรรม ตามด้วย the life ไม่ได้"], "คำคู่: extend the life / extend a deadline", N),
 43: ("V1", 6, "without", ["unless", "except", "instead"], "ดูของได้หลายพันชิ้นโดยไม่ต้องออกจากบ้าน และ without ตามด้วย V-ing ได้",
      ["ต้องตามด้วยประโยค", "= ยกเว้น ความหมายไม่เข้า", "ขาด of จึงตามด้วย V-ing ไม่ได้"], "บุพบท + V-ing · ซื้อออนไลน์ = ไม่ต้องออกจากบ้าน", N),
 44: ("V1", 8, "defeats", ["fulfils", "serves", "reflects"], "ซื้อเยอะเกินจำเป็นทำให้เป้าหมายของการซื้อมือสอง (ลดขยะ) ไร้ความหมาย defeat the purpose = ทำลายจุดประสงค์",
      ["= ทำให้สำเร็จ ขัดกับคำวิจารณ์ (not entirely positive)", "= ตอบจุดประสงค์ ความหมายบวก ขัดกับคำวิจารณ์", "= สะท้อน ไม่ได้บอกว่าเป็นผลเสีย"], "ย่อหน้าเป็นคำวิจารณ์ (Critics, not positive) → ต้องเป็นคำเชิงลบ · defeat the purpose", M),
 45: ("K4", 5, "Ultimately", ["For example", "Otherwise", "Meanwhile"], "ประโยคสุดท้ายสรุปว่าทางที่ยั่งยืนที่สุดคือซื้อให้น้อยลง Ultimately = ท้ายที่สุดแล้ว",
      ["ไม่ใช่ตัวอย่างของประโยคก่อน", "= ไม่อย่างนั้น ความหมายไม่เข้า", "= ในขณะเดียวกัน ไม่ใช่การสรุป"], "ประโยคสุดท้ายของบทความ + most ... still → คำสรุป (Ultimately / In the end)", N),
}
for gid, body, nums in (("T1", TC1, range(31, 39)), ("T2", TC2, range(39, 46))):
    its = []
    for n in nums:
        rule, lvl, c, w, why, wn, tr, tl = TCQ[n]
        assert f"[{n}]" in body
        its.append(item(n, "tc", "text_completion", rule, lvl, n, c, w, why, wn, tr, tl, "blank"))
    GROUPS.append({"group_id": f"{P}-{gid}", "section": "tc", "passages": [{"passage_type": "article", "title": "", "body": body}], "items": its})
    print("  ", gid, len(body.split()), "words")

# ------------------------------------------------------------ 46-60 reading
RC1 = ("Most students prepare for exams the same way: they read their notes again and again, often highlighting the most important lines. It feels productive, and after a few "
       "readings the material starts to look familiar. The problem is that familiarity is not the same as memory. Recognising a page when you see it tells you very little "
       "about whether you could recall the information on a blank sheet of paper.\n\n"
       "Psychologists have known for decades that a different method works far better. Known as \"retrieval practice,\" it simply means trying to bring information back "
       "from memory, for example by answering practice questions or explaining a topic aloud without looking at notes. In one common type of experiment, two groups study "
       "the same text. One group rereads it several times, while the other reads it once and then tries to write down everything they remember. A week later, the second "
       "group usually remembers considerably more, even though they spent less time looking at the text.\n\n"
       "Why, then, do so few students use it? Part of the answer is that retrieval practice feels harder. Struggling to remember something is uncomfortable, and many "
       "learners take that discomfort as a sign that the method is not working. In fact, the opposite is true: the effort of recalling is exactly what strengthens memory. "
       "Teachers can help by giving short, low-stakes quizzes that do not count towards final grades, so that students get used to testing themselves without fear.")
RC2 = ("Subject: Changes to Building C during the renovation\n\nDear Residents of Building C,\n\n"
       "As announced last month, the renovation of the bathrooms on floors 2 to 4 will begin on Monday, 9 June, and is expected to last three weeks. During this period, "
       "residents of these floors will not be able to use the bathrooms on their own floors. Temporary shower rooms will be set up next to the bicycle parking area and will "
       "be open from 6 a.m. to midnight. Residents of floors 5 and 6 are not affected and should continue to use their usual facilities.\n\n"
       "Please note that there may be noise between 9 a.m. and 5 p.m. on weekdays. Work will not take place at weekends. If you have an exam during this period and need "
       "a quiet place to study, the reading room on the ground floor of Building A will stay open 24 hours until the renovation is finished.\n\n"
       "Residents who would prefer to move to another building for the three weeks may apply for a temporary room. However, only 20 rooms are available, and they will be "
       "given out in the order in which applications are received. Applications must be made through the housing website, not by email, no later than 2 June.\n\n"
       "We apologise for any inconvenience and thank you for your patience.\n\nHousing Services Office")
RC3 = ("For most of human history, a clear night sky was full of stars. Today, more than a third of the world's population cannot see the Milky Way from where they live, "
       "and in many large cities only a handful of the brightest stars remain visible. The cause is light pollution: artificial light that is wasted, misdirected or "
       "simply unnecessary.\n\n"
       "Light pollution is often dismissed as a problem only for astronomers, but its effects reach much further. Many animals depend on natural patterns of light and "
       "darkness. Newly hatched sea turtles, for instance, find the ocean by moving towards the brightest horizon, which on an undeveloped beach is the sea reflecting the "
       "moon. Near brightly lit coastal roads, many head inland instead and never reach the water. Migrating birds can also become confused by illuminated buildings, "
       "sometimes circling them until they are exhausted.\n\n"
       "Humans are not immune either. Exposure to bright light late in the evening can delay the release of melatonin, a hormone that helps regulate sleep. Some "
       "researchers suspect that this may contribute to poor sleep in people who live in heavily lit areas, although the evidence is still being debated.\n\n"
       "Unlike many environmental problems, however, light pollution is relatively easy to reverse. Shielding street lamps so that they point downwards, using "
       "warmer-coloured bulbs and switching off decorative lighting after midnight can make a noticeable difference almost immediately. Several towns that have adopted "
       "such measures report that residents can once again see stars from their own gardens, without any increase in crime or road accidents.")
RCQ = {
 46: ("M2", "main_idea_purpose", 4, "What is the passage mainly about?", "Why testing yourself works better than rereading",
      ["How highlighting helps students remember key ideas", "Why students should spend more hours studying", "How teachers should design final examinations"],
      "ทั้งบทความเทียบการอ่านซ้ำกับการดึงความจำ (retrieval practice) และบอกว่าแบบหลังดีกว่า", ["บทความบอกว่าการไฮไลต์แค่ทำให้รู้สึกคุ้น", "กลุ่มที่จำได้มากกว่าใช้เวลาน้อยกว่า", "พูดถึงแบบทดสอบสั้นที่ไม่นับคะแนน ไม่ใช่ข้อสอบปลายภาค"], TM, ST),
 47: ("M5", "detail", 4, "According to the passage, what is the problem with rereading notes?", "It creates familiarity rather than real memory.",
      ["It takes more time than most students have.", "It makes students feel anxious and tired.", "It only works for students who highlight."],
      "familiarity is not the same as memory = ความคุ้นตาไม่ใช่ความจำจริง", ["ไม่ได้พูดถึงเวลาไม่พอ", "ความรู้สึกไม่สบายใจเป็นเรื่องของ retrieval practice", "ไม่มีในบทความ"], TD + " (problem → The problem is that...)", ST),
 48: ("N1", "true_statement", 5, "Which statement is TRUE according to the passage?", "The group that recalled the text spent less time on it.",
      ["Retrieval practice is a recently discovered method.", "Rereading works well if it is done several times.", "Quizzes should count towards students' final grades."],
      "even though they spent less time looking at the text = กลุ่มที่เขียนสิ่งที่จำได้ใช้เวลาน้อยกว่า", ["รู้มาหลายสิบปีแล้ว (for decades)", "กลุ่มที่อ่านซ้ำหลายรอบจำได้น้อยกว่า", "บทความบอกให้ไม่นับคะแนน (do not count)"], "ข้อ TRUE: ตัวลวงผิดคำเดียว (recently ↔ for decades, should count ↔ do not count)", N),
 49: ("N3", "inference", 6, "What can be inferred about students who find retrieval practice difficult?", "They may wrongly think they are learning less.",
      ["They should go back to rereading their notes.", "They are not ready to take real exams.", "They usually remember less than other students."],
      "ผู้เรียนมองความยากว่าเป็นสัญญาณว่าวิธีไม่ได้ผล แต่ the opposite is true จึงเข้าใจผิด", ["ขัดกับใจความของบทความ", "ไม่มีหลักฐาน", "ความพยายามนึกทำให้จำได้ดีขึ้น"], TI + " (In fact, the opposite is true)", ST),
 50: ("N5", "word_in_context", 6, "In paragraph 3, the phrase \"low-stakes\" is closest in meaning to", "having few serious consequences",
      ["very short and simple", "given without any warning", "designed for weak students"],
      "low-stakes quizzes that do not count towards final grades = ผลไม่ร้ายแรง ไม่มีผลต่อเกรด", ["short อยู่ในประโยคแล้ว เป็นคำคนละคำ", "ไม่มีในบทความ", "ไม่มีในบทความ"], "หาคำอธิบายข้าง ๆ (that do not count towards final grades) แล้วเทียบตัวเลือก", M),
 51: ("M4", "main_idea_purpose", 4, "What is the main purpose of the email?", "To explain how a building project will affect residents",
      ["To invite residents to help renovate the bathrooms", "To announce that Building C will close permanently", "To remind residents to pay for their rooms on time"],
      "ทั้งอีเมลบอกว่าการซ่อมห้องน้ำกระทบผู้พักอย่างไร และมีทางเลือกอะไรบ้าง", ["ผู้พักไม่ได้ไปช่วยซ่อม", "ซ่อมแค่ 3 สัปดาห์", "ไม่ได้พูดถึงค่าห้อง"], "จุดประสงค์: หัวเรื่อง (Changes ... during the renovation) + ย่อหน้าแรก", ST),
 52: ("M5", "detail", 4, "Where should a resident of the third floor take a shower during the renovation?", "Near the bicycle parking area",
      ["On the fifth or sixth floor", "In Building A", "In a bathroom on the second floor"],
      "ชั้น 2–4 ใช้ห้องน้ำชั้นตัวเองไม่ได้ ต้องใช้ห้องอาบน้ำชั่วคราวข้างที่จอดจักรยาน", ["ห้องน้ำชั้น 5–6 สำหรับผู้พักชั้นนั้น", "ตึก A มีห้องอ่านหนังสือ ไม่ใช่ห้องอาบน้ำ", "ชั้น 2 อยู่ในช่วงซ่อมด้วย"], "โยงเลขชั้นในคำถาม (3) กับช่วง floors 2 to 4", ST),
 53: ("N2", "not_true", 5, "Which statement is NOT true according to the email?", "Construction noise may continue on Saturdays.",
      ["The work is expected to take about three weeks.", "The reading room in Building A will be open all night.", "Residents of the sixth floor need not change anything."],
      "Work will not take place at weekends = เสาร์อาทิตย์ไม่มีงาน จึงไม่มีเสียง", ["จริง: last three weeks", "จริง: open 24 hours", "จริง: floors 5 and 6 are not affected"], "ข้อ NOT: เทียบทีละตัว ระวังคำเวลา (weekdays ↔ Saturdays)", N),
 54: ("N3", "inference", 6, "What can be inferred about applying for a temporary room?", "Applying early gives a better chance of getting one.",
      ["Every resident who applies will receive a room.", "Applications sent by email are accepted until 2 June.", "Only students with exams are allowed to apply."],
      "ห้องมีแค่ 20 ห้อง และให้ตามลำดับใบสมัคร คนสมัครก่อนจึงมีโอกาสมากกว่า", ["มีแค่ 20 ห้อง", "ต้องสมัครทางเว็บไซต์ ไม่ใช่อีเมล", "ใครก็สมัครได้ (Residents who would prefer)"], TI + " (only 20 + in the order received)", ST),
 55: ("N4", "reference", 5, "In paragraph 3, the word \"they\" in \"they will be given out\" refers to", "the available rooms",
      ["the residents", "the applications", "the three weeks"],
      "สิ่งที่ถูกแจก (given out) คือห้อง 20 ห้อง", ["ผู้พักเป็นคนรับ ไม่ได้ถูกแจก", "ใบสมัครเป็นตัวกำหนดลำดับ ไม่ได้ถูกแจก", "เวลาแจกไม่ได้"], "คำอ้างอิง: ใส่ตัวเลือกแทน they (the rooms will be given out)", N),
 56: ("M3", "title", 5, "Which of the following is the best title for the passage?", "Losing the Dark: A Problem We Can Fix",
      ["How Sea Turtles Find the Ocean", "The Best Places to Watch the Stars", "Why Astronomers Need Bigger Telescopes"],
      "บทความเล่าปัญหามลพิษทางแสง ผลกระทบ และปิดท้ายว่าแก้ได้ง่าย", ["แคบไป เป็นแค่ตัวอย่างในย่อหน้า 2", "ไม่ได้แนะนำสถานที่ดูดาว", "ไม่ได้พูดถึงกล้องโทรทรรศน์"], "ชื่อเรื่อง: ต้องครอบคลุมทั้งปัญหาและทางแก้ (ย่อหน้าแรก + ย่อหน้าสุดท้าย)", ST),
 57: ("L5", "writer_purpose", 6, "Why does the writer mention sea turtles?", "To show that light pollution affects wildlife, not only astronomers",
      ["To explain why turtles are becoming popular with tourists", "To prove that the moon is brighter than artificial lights", "To describe how beaches are developed for tourism"],
      "ประโยคแรกของย่อหน้าบอกว่าผลกระทบไปไกลกว่านักดาราศาสตร์ แล้วยกเต่าทะเลเป็นตัวอย่าง (for instance)", ["ไม่ได้พูดถึงนักท่องเที่ยว", "ไฟถนนสว่างกว่าจนเต่าหลงทาง ความหมายกลับ", "ชายหาดเป็นแค่ฉาก ไม่ใช่ประเด็น"], "Why mention X? → อ่านประโยคแรกของย่อหน้า X คือตัวอย่างของประโยคนั้น", ST),
 58: ("N3", "inference", 7, "What does the passage suggest about the link between artificial light and poor sleep?", "It is possible but not yet fully proven.",
      ["It has been clearly proven by researchers.", "It only affects people who live near the coast.", "It is less serious than its effect on astronomers."],
      "suspect, may contribute, evidence is still being debated = เป็นไปได้แต่ยังไม่ยืนยัน", ["ขัดกับ still being debated", "พูดถึงคนในพื้นที่ที่มีแสงมาก ไม่ใช่ชายฝั่ง", "ไม่มีการเปรียบเทียบนี้"], "ดูคำที่บอกความไม่แน่นอน (suspect, may, debated) → ยังไม่พิสูจน์", ST),
 59: ("L5", "writer_purpose", 8, "The writer adds \"without any increase in crime or road accidents\" most likely in order to", "answer a likely objection to dimmer street lighting",
      ["show that the towns were already very safe", "argue that more lights cause more accidents", "explain why residents wanted to see stars"],
      "คนมักกังวลว่าลดไฟแล้วจะไม่ปลอดภัย ผู้เขียนจึงบอกไว้ก่อนว่าไม่มีปัญหานี้ เพื่อตอบข้อโต้แย้ง", ["ไม่ได้บอกว่าเมืองปลอดภัยอยู่แล้ว", "บอกแค่ว่าไม่เพิ่มขึ้น ไม่ได้บอกว่าไฟทำให้เกิดอุบัติเหตุ", "ไม่เกี่ยวกับเหตุผลที่อยากดูดาว"], "ข้อมูลที่เติมท้าย (without any...) มักใช้ตอบความกังวลของผู้อ่าน", ST),
 60: ("N2", "not_true", 6, "Which is NOT mentioned as a way to reduce light pollution?", "Replacing street lamps with solar-powered ones",
      ["Making street lamps point downwards", "Using bulbs with a warmer colour", "Turning off decorative lights late at night"],
      "ย่อหน้าสุดท้ายพูดถึงการบังไฟให้ส่องลง หลอดสีอุ่น และปิดไฟตกแต่งหลังเที่ยงคืน ไม่มีพลังงานแสงอาทิตย์", ["มีในบทความ (Shielding ... point downwards)", "มีในบทความ (warmer-coloured bulbs)", "มีในบทความ (switching off ... after midnight)"], "ข้อ NOT: หาตัวเลือกในย่อหน้าสุดท้ายทีละตัว เจอแล้วตัด", N),
}
for gid, ptype, body, nums in (("R1", "article", RC1, range(46, 51)), ("R2", "email", RC2, range(51, 56)), ("R3", "article", RC3, range(56, 61))):
    its = []
    for n in nums:
        rule, qtype, lvl, q, c, w, why, wn, tr, tl = RCQ[n]
        its.append(item(n, "rc", qtype, rule, lvl, q, c, w, why, wn, tr, tl, "question"))
    GROUPS.append({"group_id": f"{P}-{gid}", "section": "rc", "passages": [{"passage_type": ptype, "title": "", "body": body}], "items": its})
    print("  ", gid, len(body.split()), "words")

allq = items + [q for s in GROUPS for q in s["items"]]
assert len(allq) == 60 and [q["n"] for q in allq] == list(range(1, 61))
cefr = Counter(q["cefr"] for q in allq)
assert cefr == {"A2": 6, "B1": 30, "B2": 21, "C1": 3}, cefr
keys = Counter(q["key"] for q in allq)
print("UT-003 CEFR", dict(sorted(cefr.items())), "levels", dict(sorted(Counter(q["difficulty_level"] for q in allq).items())))
print("UT-003 avg level", round(sum(q["difficulty_level"] for q in allq) / 60, 2), "keys", dict(sorted(keys.items())))
mock = {"set_id": P, "exam": "tcas_tgat1_english_style", "version": 1, "created": "2026-12-01",
        "note": "EZPZ original full-length mock 2 in the TGAT1 format (mytcas blueprint 91: 60 items, 60 minutes), calibrated to the real national mean "
                "(about 40%; target mix A2 6 / B1 30 / B2 21 / C1 3). Used in UNI-ENG U16. Not an official TCAS paper.",
        "minutes": 60, "pass_items": None,
        "sections": [["qr", "ถาม-ตอบ"], ["sconv", "บทสนทนาสั้น"], ["lconv", "บทสนทนายาว"], ["tc", "เติมข้อความ"], ["rc", "อ่านจับใจความ"]],
        "meta": {"title": "Mock TGAT1 ชุด 2 · ระดับข้อสอบจริง", "bar": "Mock TGAT1 60 ข้อ 60 นาที · แนะนำ: ถาม-ตอบ 7 · บทสนทนา 18 · เติมข้อความ 15 · อ่าน 20 นาที",
                 "note": "ข้อสอบชุดนี้ EZPZ แต่งขึ้นใหม่ จำนวนข้อ เวลา และรูปแบบเท่ากับ TGAT1 การสื่อสารภาษาอังกฤษ ไม่ใช่ข้อสอบจริงและไม่ได้มาจาก ทปอ. "
                         "ชุดนี้ปรับความยากให้ใกล้ข้อสอบจริง (ค่าเฉลี่ยระดับประเทศราว 40%) คะแนนจึงมักต่ำกว่าชุด 1 ไม่ต้องตกใจ",
                 "error_note": "จำนวนข้อและเวลาเท่าข้อสอบจริง แต่ข้อสอบจริงแต่ละปียากไม่เท่ากัน ใช้ดูระดับและส่วนที่ต้องทวน ไม่ใช่การทำนายคะแนนจริง",
                 "scale": 100, "national_mean": 40.17, "mean_year": "2569",
                 "lessons": {"qr": "U02", "sconv": "U03", "lconv": "U03", "tc": "U04, U05", "rc": "U07, U08"},
                 "goal": "สอบเข้ามหาวิทยาลัย (TGAT / A-Level)", "src": "u16-mock2"},
        "items": items, "sets": GROUPS}
(ROOT / "items" / "uni" / "UT-003.json").write_text(json.dumps(mock, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("wrote UT-003")
