"""items/uni/UA-001.json: full A-Level English mock (80 items, 90 min) in the mytcas blueprint 82 layout.
Listening & speaking 20 (written dialogues, as in the blueprint samples) · Reading 40 · Writing 20.
Usage: python -I -X utf8 <this> <repo root>"""
import json, sys
from collections import Counter
from pathlib import Path

ROOT = Path(sys.argv[1])
L = "ABCD"
CEFR = {2: "A2", 3: "A2", 4: "B1", 5: "B1", 6: "B2"}
S, N, M, ST = "solve", "narrow", "meaning", "strategy"
P = "UA-001"


def item(n, section, qtype, rule, lvl, text, correct, wrongs, why, wnotes, trick, tlevel, kind):
    key = L[(n - 1) % 4]
    assert len(wrongs) == 3 and len(wnotes) == 3, n
    opts, notes, w = [], {}, 0
    for letter in L:
        if letter == key:
            opts.append(correct)
        else:
            opts.append(wrongs[w]); notes[letter] = wnotes[w]; w += 1
    d = {"item_id": f"{P}-{n:02d}", "n": n, "section": section, "question_type": qtype, "rule": rule, "difficulty_level": lvl, "cefr": CEFR[lvl],
         "domain": "student_life", "options": dict(zip(L, opts)), "key": key, "rationale_th": why, "distractor_notes_th": notes,
         "trick_th": trick, "trick_level": tlevel, "status": "draft", "pool": "course"}
    d["blank" if kind == "blank" else "question"] = text
    return d


sets, counter = [], [0]


def add_set(gid, section, ptype, body, rows, kind, qtype, graphic=None, title=""):
    its = []
    for r in rows:
        counter[0] += 1
        n = counter[0]
        rule, lvl, text, c, w, why, wn, tr, tl = r
        if kind == "blank":
            assert text == n and f"[{n}]" in body, (gid, n)
        its.append(item(n, section, qtype if isinstance(qtype, str) else qtype[rule], rule, lvl, text, c, w, why, wn, tr, tl, kind))
    g = {"group_id": f"{P}-{gid}", "section": section, "passages": [{"passage_type": ptype, "title": title, "body": body}], "items": its}
    if graphic:
        g["graphic"] = graphic
    sets.append(g)
    print("  ", gid, section, len(body.split()), "words,", len(its), "items")


TA = "ประโยคหลังช่องตัดสินคำตอบ"
TQ = "ช่องอยู่ก่อนคำตอบ → ดูคำตอบแล้วหาคำถาม"
TI = "สำนวนและท่าทีต้องตรงกับสิ่งที่อีกฝ่ายเพิ่งพูด"

# ============================================================ Part 1 listening & speaking (1-20)
SC1 = ("Fern: You look worried. What's up?\nMark: [1] I think I left it on the bus this morning.\nFern: Oh no. Did you call the bus company?\nMark: [2] They said they'd check and call me back.\n"
       "Fern: Well, at least they're looking. [3]\nMark: Yeah, I had about 300 baht and my student card in it.\nFern: [4] You can borrow some money from me for lunch today.\nMark: Thanks, Fern. You're a lifesaver.")
add_set("SC1", "ls", "dialogue", SC1, [
 ("D1", 3, 1, "I can't find my wallet anywhere.", ["I found a wallet on the bus.", "I'm just tired of buses.", "My bus was late again."], "ประโยคหลังบอกว่าลืม it ไว้บนรถเมล์ it คือกระเป๋าเงินที่หาไม่เจอ",
  ["ถ้าเจอแล้วจะไม่กังวล", "ไม่ได้บอกว่าลืมอะไร", "ไม่เกี่ยวกับ I left it"], TA, S),
 ("D2", 3, 2, "Yes, I called them an hour ago.", ["No, I don't have their number, so I called.", "I'm going to buy a new one.", "The bus company is very big."], "ประโยคหลังบอกว่าบริษัทจะตรวจสอบแล้วโทรกลับ แปลว่าโทรไปแล้ว",
  ["ขัดกันเอง (ไม่มีเบอร์แต่โทรได้)", "ไม่ได้ตอบคำถาม", "ไม่ได้ตอบคำถาม"], TA, S),
 ("D2", 4, 3, "Was there much in it?", ["Where did you buy it?", "Do you like the bus?", "Who's calling you?"], "มาร์กตอบว่ามีเงิน 300 บาทกับบัตรนักศึกษา คำถามจึงถามว่ามีอะไรอยู่ข้างใน",
  ["คำตอบไม่ใช่สถานที่ซื้อ", "คำตอบไม่เกี่ยว", "คำตอบไม่ใช่ชื่อคน"], TQ, S),
 ("I2", 4, 4, "Don't worry about lunch.", ["That's your problem.", "No wonder you're rich.", "Let's call it a day."], "เฟิร์นปลอบและเสนอให้ยืมเงินกินข้าว",
  ["ไม่สุภาพ ขัดกับการเสนอช่วย", "ไม่เกี่ยว และไม่สุภาพ", "ใช้เมื่อเลิกทำงาน"], TI, S)], "dialogue", "conversation_fill")
SC2 = ("Guest: Hi, I booked a room for two nights under the name Lee.\nReceptionist: [5] Yes, here it is – a double room with a city view.\nGuest: Great. [6]\n"
       "Receptionist: Breakfast is served from 6:30 to 10:00 on the second floor.\nGuest: And is there Wi-Fi in the room?\nReceptionist: [7] The password is on the card in your room.\n"
       "Guest: Perfect. Oh, and could I check out a bit later on Sunday?\nReceptionist: [8] We can let you stay until 1 p.m. at no extra cost.")
add_set("SC2", "ls", "dialogue", SC2, [
 ("D1", 3, 5, "Let me check for you.", ["Sorry, we're full.", "Who is Lee?", "Two nights is too long."], "พนักงานตรวจการจอง แล้วบอกว่าเจอแล้ว",
  ["ขัดกับ here it is", "ไม่สุภาพ และขัดกับที่หาเจอ", "ไม่เกี่ยว"], TA, S),
 ("D2", 3, 6, "What time is breakfast?", ["Where is the city?", "How much is the view?", "Can I cancel?"], "พนักงานตอบเวลาอาหารเช้า",
  ["คำตอบไม่ใช่สถานที่ของเมือง", "คำตอบไม่ใช่ราคา", "คำตอบไม่เกี่ยวกับการยกเลิก"], TQ, S),
 ("D1", 3, 7, "Yes, of course.", ["No, but there's a phone.", "I don't know Wi-Fi.", "It's on the second floor."], "ประโยคหลังบอกรหัสผ่าน แปลว่ามี Wi-Fi",
  ["ขัดกับการบอกรหัสผ่าน", "ไม่สุภาพและไม่เป็นธรรมชาติ", "ทวนข้อมูลอาหารเช้า"], TA, S),
 ("D1", 4, 8, "That shouldn't be a problem.", ["I'm afraid that's impossible.", "You must leave at 6 a.m.", "That's out of the question."], "ประโยคหลังอนุญาตให้อยู่ถึงบ่ายโมงฟรี",
  ["ขัดกับประโยคหลัง", "ขัดกับประโยคหลัง", "ปฏิเสธเด็ดขาด ขัดกับประโยคหลัง"], TA, S)], "dialogue", "conversation_fill")
SC3 = ("Tum: Are you ready for the chemistry exam on Monday?\nBee: Not really. [9]\nTum: Me too. Why don't we study together this weekend?\nBee: [10] Where should we meet?\n"
       "Tum: How about the library café? It's quiet in the morning.\nBee: [11] It's always full of people talking.\nTum: OK, then let's meet at my house. My mum can make us lunch.\n"
       "Bee: [12] I'll bring my notes and some snacks.")
add_set("SC3", "ls", "dialogue", SC3, [
 ("D1", 3, 9, "The chapter on acids is so confusing.", ["I've already finished studying.", "Chemistry is my easiest subject.", "I'm not taking chemistry."], "บีตอบว่ายังไม่พร้อม และตุ้มตอบ Me too ช่องจึงบอกปัญหา",
  ["ขัดกับ Not really", "ขัดกับ Not really", "ขัดกับที่คุยเรื่องสอบเคมี"], TA, S),
 ("I3", 3, 10, "That's a great idea.", ["I'd rather study alone.", "I can't this weekend.", "Why should we?"], "บีถามต่อว่าจะเจอกันที่ไหน แปลว่าตอบรับคำชวน",
  ["ขัดกับที่ถามสถานที่", "ขัดกับที่ถามสถานที่", "ไม่สุภาพและขัดกับประโยคหลัง"], TA, S),
 ("I2", 4, 11, "Are you sure about that?", ["That sounds perfect.", "I love that café.", "Let's go there."], "ประโยคหลังบอกว่าคาเฟ่มีคนคุยตลอด แปลว่าบีไม่เห็นด้วยว่าเงียบ",
  ["ขัดกับประโยคหลัง", "ขัดกับประโยคหลัง", "ขัดกับประโยคหลัง"], "ประโยคหลังช่องค้าน → แสดงความสงสัย/ไม่เห็นด้วยอย่างสุภาพ", S),
 ("I3", 4, 12, "That sounds great.", ["I'm not hungry.", "Your house is too far.", "Let's call the whole thing off."], "บีบอกว่าจะเอาโน้ตและขนมไป แปลว่าตกลง",
  ["ไม่เกี่ยวกับการตกลง", "ขัดกับที่จะเอาของไป", "ยกเลิก ขัดกับประโยคหลัง"], TA, S)], "dialogue", "conversation_fill")
LC = ("Counsellor: Hi, Arm. Come in and sit down. [13]\nArm: Well, I'm trying to decide what to study at university, and I'm a bit lost.\nCounsellor: [14] What subjects do you enjoy at school?\n"
      "Arm: I like biology and I'm good at maths, but I also love making videos.\nCounsellor: Interesting combination. [15]\nArm: I've thought about medicine, but I'm not sure I want to study for six years.\n"
      "Counsellor: [16] Have you heard of biomedical engineering? It combines biology and maths.\nArm: No, I haven't. [17]\n"
      "Counsellor: Engineers in that field design medical equipment, like machines that help doctors see inside the body.\nArm: That sounds really interesting. [18]\n"
      "Counsellor: It's usually four years. And you could still make videos – many students run science channels online.\nArm: [19] I'll look into it this weekend.\n"
      "Counsellor: Good. [20] Then we can talk about the admission requirements.\nArm: Thanks so much. I feel much better now.")
add_set("LC1", "ls", "dialogue", LC, [
 ("D2", 3, 13, "What can I help you with today?", ["How was your weekend trip?", "Please close the door when you leave.", "Did you pass the exam?"], "อาร์มตอบเรื่องที่มาปรึกษา",
  ["อาร์มไม่ได้ตอบเรื่องเที่ยว", "เพิ่งเชิญเข้ามา", "อาร์มไม่ได้ตอบเรื่องสอบ"], TQ, S),
 ("I2", 4, 14, "That's very common at your age.", ["You should already know.", "Then I can't help you.", "That's not my business."], "ครูแนะแนวปลอบว่าเรื่องนี้ปกติ แล้วถามต่อ",
  ["ไม่สุภาพ ขัดกับที่ถามต่อ", "ขัดกับที่ถามต่อ", "ไม่สุภาพ"], TI, S),
 ("D2", 4, 15, "Have you thought about any particular careers?", ["Why do you like videos?", "When is your birthday?", "Are you good at sport?"], "อาร์มตอบว่าเคยคิดเรื่องแพทย์ คำถามจึงถามเรื่องอาชีพ",
  ["คำตอบไม่ใช่เหตุผลที่ชอบวิดีโอ", "ไม่เกี่ยว", "ไม่เกี่ยว"], TQ, S),
 ("I2", 4, 16, "That's a big commitment.", ["Six years is very short.", "Medicine is easy.", "You should start tomorrow."], "ครูเห็นใจว่าหกปีเป็นการผูกมัดที่ใหญ่ แล้วเสนอทางเลือกอื่น",
  ["ขัดกับความกังวล", "ไม่ตอบความกังวลเรื่องเวลา", "ไม่เกี่ยว"], TI, M),
 ("D2", 4, 17, "What do people in that field actually do?", ["Where is the university?", "How much does it cost?", "Is it a sport?"], "ครูตอบว่าวิศวกรสาขานี้ทำอะไร",
  ["คำตอบไม่ใช่สถานที่", "คำตอบไม่ใช่ราคา", "ไม่เกี่ยว"], TQ, S),
 ("D2", 4, 18, "How long does the program take?", ["Is it far from here?", "Do I need a camera?", "Who teaches it?"], "ครูตอบว่าเรียน 4 ปี",
  ["คำตอบไม่ใช่ระยะทาง", "คำตอบแรกเป็นระยะเวลา", "คำตอบไม่ใช่ชื่อคน"], TQ, S),
 ("I1", 5, 19, "That's a relief!", ["That's a shame.", "No wonder I'm lost.", "It's not my cup of tea."], "อาร์มกังวลเรื่องเรียนหกปี พอรู้ว่าเรียนสี่ปีและยังทำวิดีโอได้จึงโล่งใจ",
  ["ขัดกับที่จะไปหาข้อมูลต่อ", "ไม่ตรงสถานการณ์", "ขัดกับ That sounds really interesting"], "สำนวน That's a relief = โล่งอก ใช้หลังได้ยินว่าเรื่องที่กังวลไม่เป็นปัญหา", M),
 ("D1", 4, 20, "Come back and see me next week.", ["Don't come back.", "You should give up.", "I'm leaving tomorrow."], "ประโยคหลังบอกว่าแล้วจะคุยเรื่องเกณฑ์รับสมัคร แปลว่านัดเจอกันอีก",
  ["ขัดกับ Then we can talk", "ขัดกับการให้กำลังใจ", "ขัดกับการนัดคุยต่อ"], TA, S)], "dialogue", "conversation_fill")

# ============================================================ Part 2 reading (21-60)
TD = "scan หาคำสำคัญจากคำถาม อ่านแค่ประโยคนั้น"
AD1 = ("CITYRIDE E-SCOOTERS – NOW ON CAMPUS!\n\nGet to class faster with CityRide. Unlock a scooter with our app and ride anywhere on campus.\n"
       "• Students: 5 baht to unlock + 1 baht per minute\n• Monthly pass: 299 baht for unlimited 30-minute rides\n• Riders must be 16 or older and wear the helmet provided.\n\n"
       "Scooters must be parked in marked CityRide zones. Riders who leave scooters outside these zones will be charged a 100-baht fee.\n\n"
       "Download the app and use the code NEWSTUDENT to get your first three rides free.")
add_set("AD1", "ra", "advertisement", AD1, [
 ("A1", 3, "What is the advertisement mainly for?", "An e-scooter rental service for students", ["A shop that sells scooters", "A new bus route on campus", "A driving school"],
  "โฆษณาบริการเช่าสกู๊ตเตอร์ไฟฟ้าผ่านแอป", ["เช่า ไม่ได้ขาย", "ไม่ใช่รถเมล์", "ไม่เกี่ยว"], "หัวโฆษณา + ประโยคแรก = สิ่งที่ขาย", ST),
 ("A4", 4, "How much would a student pay for one 20-minute ride without a pass?", "25 baht", ["20 baht", "5 baht", "299 baht"],
  "ค่าปลดล็อก 5 + นาทีละ 1 × 20 = 25 บาท", ["ลืมค่าปลดล็อก", "เฉพาะค่าปลดล็อก", "ราคาบัตรรายเดือน"], "คำนวณครบทุกส่วนของราคา (ค่าเริ่ม + ต่อนาที)", ST),
 ("A1", 3, "What happens if a rider leaves a scooter outside a marked zone?", "They must pay a 100-baht fee.", ["They lose their monthly pass.", "They get a free ride.", "Nothing happens."],
  "Riders who leave scooters outside these zones will be charged a 100-baht fee", ["ไม่ได้พูดถึง", "ไม่ได้พูดถึง", "ขัดกับโฆษณา"], TD, ST),
 ("A5", 4, "Who can NOT use the scooters?", "A 15-year-old student", ["A university student with a monthly pass", "A new student using the code", "A rider who wears the helmet"],
  "Riders must be 16 or older", ["ใช้ได้", "ใช้ได้", "ใช้ได้"], "ข้อ NOT: หาเงื่อนไขในโฆษณา (16 or older) แล้วเทียบทีละตัวเลือก", N)], "", {"A1": "detail", "A4": "detail_number", "A5": "inference"})
AD2 = ("FREE LANGUAGE EXCHANGE NIGHTS\n\nPractise English, Japanese or Korean with native speakers in a relaxed setting! Every Wednesday, 6–8 p.m., at The Corner Café, Siam Square.\n\n"
       "How it works: You spend 30 minutes speaking in your target language, then 30 minutes helping a partner with Thai. Snacks are provided; drinks are available to buy.\n\n"
       "Spaces are limited to 40 people each week. Register on our Facebook page by Tuesday noon. Beginners welcome – but please be ready to try!")
add_set("AD2", "ra", "advertisement", AD2, [
 ("A1", 2, "How often are the events held?", "Once a week", ["Every day", "Once a month", "Twice a week"], "Every Wednesday = สัปดาห์ละครั้ง",
  ["ไม่ใช่ทุกวัน", "ไม่ใช่เดือนละครั้ง", "มีแค่วันพุธ"], "Every + วัน = สัปดาห์ละครั้ง", S),
 ("A1", 3, "What do participants do in the second half hour?", "Help someone practise Thai", ["Eat dinner", "Take a test", "Speak only English"],
  "then 30 minutes helping a partner with Thai", ["ไม่ได้พูดถึงมื้อเย็น", "ไม่มีการสอบ", "ครึ่งชั่วโมงแรกเท่านั้นที่พูดภาษาที่ฝึก"], "scan หา then (ลำดับที่สอง)", ST),
 ("A1", 3, "What is NOT free at the event?", "Drinks", ["Snacks", "The language practice", "Registration"],
  "drinks are available to buy = ต้องซื้อ", ["Snacks are provided", "งานฟรี (FREE)", "ลงทะเบียนทางเพจ ไม่ได้บอกว่าเสียเงิน"], "ข้อ NOT free: หาคำ available to buy / extra", N),
 ("A5", 4, "What can be inferred about someone who tries to register on Wednesday morning?", "They will probably be too late to join that week.", ["They will get a free drink.", "They will be put in a beginners' group.", "They can bring a friend."],
  "ต้องลงทะเบียนภายในเที่ยงวันอังคาร วันพุธเช้าจึงช้าไป", ["ไม่มีหลักฐาน", "ไม่มีการแบ่งกลุ่ม", "ไม่มีหลักฐาน"], "โยงเวลาในคำถาม (Wednesday) กับกำหนด (Tuesday noon)", ST)], "", {"A1": "detail", "A5": "inference"})
RV = ("App review: StudyBuddy ★★★★☆\n\nI started using StudyBuddy two months ago to prepare for my final exams, and overall I'm impressed. The flashcard feature is excellent – you can make "
      "your own cards or use sets made by other students, and the app reminds you to review cards just before you are likely to forget them.\n\n"
      "The free version, however, shows an advert after every ten cards, which quickly becomes annoying. The premium version removes adverts and adds practice tests, but at 149 baht "
      "a month it is not cheap for students.\n\nMy biggest complaint is the timer. It often stops working when you switch to another app, so I lost track of how long I had studied.\n\n"
      "Still, my vocabulary scores have improved a lot, and I would recommend it – just be ready to pay if you hate adverts. – Pim T.")
add_set("RV1", "ra", "review", RV, [
 ("A2", 4, "What is the writer's overall opinion of the app?", "Mostly positive, with a few problems", ["Completely negative", "She regrets downloading it", "She has not tried it yet"],
  "4 ดาว overall I'm impressed และแนะนำ แต่บ่นเรื่องโฆษณาและตัวจับเวลา", ["ชมหลายอย่าง", "เธอแนะนำ", "ใช้มาสองเดือน"], "รีวิว: ดาว + overall + Still → บวกแบบมีข้อติ", ST),
 ("A2", 3, "What does the writer like most?", "The flashcard feature", ["The adverts", "The timer", "The price of premium"],
  "The flashcard feature is excellent", ["บ่นว่าน่ารำคาญ", "ข้อติที่ใหญ่ที่สุด", "บอกว่าไม่ถูก"], "หาคำชมที่แรงที่สุด (excellent)", ST),
 ("A1", 3, "What does the premium version include?", "Practice tests and no adverts", ["A timer that always works", "Flashcards made by teachers", "A discount on exam fees"],
  "The premium version removes adverts and adds practice tests", ["ไม่ได้พูดถึง", "การ์ดทำเองหรือของนักเรียนคนอื่น", "ไม่ได้พูดถึง"], TD, ST),
 ("A5", 4, "In paragraph 2, the word \"annoying\" is closest in meaning to", "irritating", ["useful", "funny", "expensive"],
  "โฆษณาขึ้นทุก 10 การ์ด จึงน่ารำคาญ", ["ตรงข้าม", "ไม่เข้าบริบท", "ไม่ใช่ความหมาย"], "ใส่ตัวเลือกแทนคำในประโยค บริบท (โฆษณาขึ้นบ่อย) บอกว่าเป็นคำลบ", M),
 ("A5", 5, "Who would the writer probably NOT recommend the free version to?", "Someone who hates adverts", ["Someone who wants to learn vocabulary", "Someone preparing for exams", "Someone who makes their own flashcards"],
  "just be ready to pay if you hate adverts = ถ้าเกลียดโฆษณาควรจ่ายเงินซื้อเวอร์ชันพรีเมียม", ["ผู้เขียนบอกว่าศัพท์ดีขึ้น", "ผู้เขียนใช้เตรียมสอบ", "แอปให้ทำการ์ดเองได้"], "อนุมานจากประโยคสุดท้าย (คำแนะนำมีเงื่อนไข)", ST)],
 "", {"A1": "detail", "A2": "attitude", "A5": "inference"})
NW = ("Ban on Single-Use Plastic Bags Extended to Markets\n\nPHUKET – Fresh markets across the province will stop giving out free single-use plastic bags from 1 July, the provincial governor "
      "announced yesterday. The rule already applies to supermarkets and convenience stores.\n\nVendors who continue to give out plastic bags may be fined up to 2,000 baht. Shoppers are "
      "encouraged to bring their own bags, and the province will hand out 50,000 reusable cotton bags at major markets during June.\n\nSome vendors have welcomed the move, saying plastic "
      "bags cost them about 500 baht a week. Others worry that customers may shop elsewhere. \"Many of my customers are elderly and forget their bags,\" said a vegetable seller.\n\n"
      "Officials say the ban will be reviewed after six months.")
add_set("NW1", "ra", "news", NW, [
 ("A3", 3, "What is the news mainly about?", "A plastic bag ban being extended to fresh markets", ["A new supermarket opening in Phuket", "Elderly shoppers in Phuket", "The price of vegetables"],
  "พาดหัวและย่อหน้าแรก: ตลาดสดจะเลิกแจกถุงพลาสติก", ["ไม่ใช่ข่าวเปิดห้าง", "เป็นแค่รายละเอียด", "ไม่ได้พูดถึงราคาผัก"], "พาดหัว + ย่อหน้าแรก = ใจความหลัก", ST),
 ("A4", 3, "When will the rule start for markets?", "On 1 July", ["In June", "In six months", "It has already started."],
  "from 1 July", ["มิถุนายนคือช่วงแจกถุงผ้า", "หกเดือนคือเวลาทบทวน", "ใช้กับซูเปอร์มาร์เก็ตแล้ว ไม่ใช่ตลาด"], "ข่าวมีหลายเวลา (1 July, June, six months) จับให้ตรงคำถาม", ST),
 ("A1", 3, "What will the province give shoppers during June?", "Reusable cotton bags", ["Plastic bags", "2,000 baht", "Discounts at supermarkets"],
  "will hand out 50,000 reusable cotton bags at major markets during June", ["ตรงข้าม", "2,000 บาทคือค่าปรับ", "ไม่ได้พูดถึง"], TD, ST),
 ("A1", 4, "Why do some vendors support the ban?", "It will save them money.", ["Their customers asked for it.", "They sell cotton bags.", "They will receive 2,000 baht."],
  "plastic bags cost them about 500 baht a week", ["ไม่ได้พูดถึง", "ไม่ได้พูดถึง", "2,000 บาทคือค่าปรับ ไม่ใช่เงินที่ได้"], "scan หา welcomed แล้วอ่านเหตุผลหลัง saying", ST),
 ("A5", 5, "Why does the vegetable seller mention elderly customers?", "To explain a possible problem with the ban", ["To show that the ban is popular", "To ask for free bags", "To complain about prices"],
  "อยู่ต่อจาก Others worry ... เป็นตัวอย่างปัญหาที่อาจเกิด", ["อยู่ฝั่งคนที่กังวล", "ไม่ได้ขอ", "ไม่ได้พูดถึงราคา"], "คำพูดที่ยกมาอยู่หลัง Others worry → เป็นเหตุผลของความกังวล", ST)],
 "", {"A1": "detail", "A3": "main_idea_purpose", "A4": "detail_number", "A5": "inference"})
GR1 = ("A university published the number of applications for its five most popular majors. The admissions office said the growth in technology-related majors was \"expected,\" "
       "while the drop in one major was \"surprising.\"")
GR1_T = {"type": "table", "title": "Applications to the Five Most Popular Majors", "columns": ["Major", "2025", "2026"],
         "rows": [["Computer Science", "3,200", "4,100"], ["Medicine", "2,900", "3,000"], ["Business", "2,600", "2,400"], ["Data Science", "1,100", "1,900"], ["Psychology", "1,500", "1,650"]]}
TT = "ข้อ TRUE กับตาราง: เทียบตัวเลขทุกตัวในตัวเลือก ระวังคำ most / largest / more"
add_set("GR1", "rg", "text", GR1, [
 ("G2", 2, "Which major had the most applications in 2026?", "Computer Science", ["Medicine", "Business", "Data Science"], "4,100 มากที่สุดในคอลัมน์ 2026",
  ["3,000", "2,400", "1,900"], "ดูคอลัมน์ปีที่ถาม แล้วหาตัวเลขมากสุด", S),
 ("G3", 3, "By how many did applications for Data Science increase?", "800", ["1,900", "1,100", "900"], "1,900 − 1,100 = 800",
  ["จำนวนปี 2026", "จำนวนปี 2025", "ส่วนต่างของ Computer Science"], "ส่วนต่าง = ปีหลัง − ปีก่อน ตัวลวงคือตัวเลขในตาราง", S),
 ("G2", 3, "Which major received fewer applications in 2026 than in 2025?", "Business", ["Medicine", "Psychology", "Computer Science"], "Business ลดจาก 2,600 เหลือ 2,400",
  ["เพิ่มขึ้น 100", "เพิ่มขึ้น 150", "เพิ่มขึ้น 900"], "หาแถวที่ตัวเลขปีหลังน้อยกว่าปีก่อน", S),
 ("G4", 4, "Which change did the admissions office most likely call \"surprising\"?", "The fall in Business applications", ["The rise in Computer Science", "The rise in Medicine", "The rise in Psychology"],
  "ข้อความบอกว่า the drop in one major was surprising และมีสาขาเดียวที่ลดคือ Business", ["เป็นสาขาเทคโนโลยีที่ expected", "เพิ่มขึ้น ไม่ใช่ drop", "เพิ่มขึ้น ไม่ใช่ drop"], "โยงคำในข้อความ (drop) กับแถวในตาราง", ST),
 ("G5", 4, "Which statement is TRUE?", "Psychology applications rose by 150.", ["Medicine had the largest increase.", "Data Science had more applications than Psychology in 2025.", "Business was the most popular major in 2026."],
  "1,650 − 1,500 = 150", ["Computer Science เพิ่มมากสุด (900)", "2025: Data Science 1,100 น้อยกว่า Psychology 1,500", "Computer Science นิยมสุด"], TT, N)],
 "", {"G2": "graphic_detail", "G3": "graphic_calculation", "G4": "graphic_text_link", "G5": "true_statement"}, graphic=GR1_T)
GR2 = ("Last semester, a university dormitory installed new low-flow showers on Floors 3 and 4 only. The table compares average weekly water use per resident before and after the change. "
       "The dormitory plans to install the showers on all floors if the results are good.")
GR2_T = {"type": "table", "title": "Weekly Water Use per Resident (litres)", "columns": ["Floor", "Before", "After"],
         "rows": [["Floor 1", "980", "970"], ["Floor 2", "1,010", "1,000"], ["Floor 3", "990", "720"], ["Floor 4", "1,020", "750"]]}
add_set("GR2", "rg", "text", GR2, [
 ("G4", 2, "On which floors were the new showers installed?", "Floors 3 and 4", ["Floors 1 and 2", "All floors", "Floor 1 only"], "ข้อความบอกว่าติดตั้งที่ชั้น 3 และ 4 เท่านั้น",
  ["ไม่ได้ติดตั้ง", "จะติดตั้งทุกชั้นในอนาคต", "ไม่ได้ติดตั้ง"], "ข้อมูลบางอย่างอยู่ในข้อความ ไม่ใช่ตาราง", S),
 ("G3", 3, "How much less water did a Floor 3 resident use per week after the change?", "270 litres", ["720 litres", "10 litres", "990 litres"], "990 − 720 = 270 ลิตร",
  ["ปริมาณหลังเปลี่ยน", "ส่วนต่างของชั้น 1", "ปริมาณก่อนเปลี่ยน"], "ส่วนต่าง = ก่อน − หลัง ในแถวที่ถาม", S),
 ("G4", 4, "Why did water use on Floors 1 and 2 hardly change?", "Their showers were not replaced.", ["Nobody lives there.", "They used less water before.", "Their showers were broken."],
  "ฝักบัวใหม่ติดเฉพาะชั้น 3–4 ชั้น 1–2 จึงใช้น้ำเท่าเดิม", ["ตารางมีการใช้น้ำ", "ใช้ใกล้เคียงชั้นอื่น", "ไม่มีหลักฐาน"], "เหตุผลมาจากข้อความ (only Floors 3 and 4)", ST),
 ("G5", 4, "Which statement is TRUE?", "Floor 4 used the most water before the change.", ["Floor 1 used the least water after the change.", "Water use rose on Floor 2.", "Floor 3 used more water after the change."],
  "ก่อนเปลี่ยน ชั้น 4 ใช้ 1,020 มากที่สุด", ["หลังเปลี่ยน ชั้น 3 ใช้น้อยสุด (720)", "ลดลง 10", "ลดลง"], TT, N),
 ("G4", 4, "What will the dormitory most likely do next?", "Install the new showers on all floors", ["Remove the new showers", "Close Floors 1 and 2", "Raise the price of water"],
  "ผลดี (ลดเกือบ 300 ลิตร) และข้อความบอกว่าจะติดทุกชั้นถ้าผลดี", ["ขัดกับผลดี", "ไม่มีหลักฐาน", "ไม่มีหลักฐาน"], "โยงเงื่อนไขในข้อความ (if the results are good) กับผลในตาราง", ST)],
 "", {"G2": "graphic_detail", "G3": "graphic_calculation", "G4": "graphic_text_link", "G5": "true_statement"}, graphic=GR2_T)
LA1 = ("[1] Most students prepare for exams by reading their notes again and again. It feels productive, but research suggests that it is one of the least effective ways to learn. "
       "Highlighting important sentences is similarly popular, and similarly weak: it makes the page look studied without making the ideas any clearer. "
       "A far better method may be surprisingly simple: teach what you are learning to someone else.\n\n"
       "[2] Psychologists call this the protégé effect. In one well-known experiment, students were asked to study a short text. Half of them were told they would be tested on it, while "
       "the other half were told they would have to teach it to another student. In the end, nobody actually taught anyone – yet the group that expected to teach remembered more and "
       "organised the information better. Similar experiments with different age groups and subjects, from science to history, have produced similar results.\n\n"
       "[3] Why does this happen? When people prepare to teach, they read in a different way. Instead of trying to memorise everything, they look for the main ideas and the connections "
       "between them. They also ask themselves questions that a learner might ask, such as \"Why is this true?\" or \"What is an example?\" This deeper kind of thinking helps "
       "information stay in long-term memory. In other words, preparing to teach turns a passive reader into an active one, and students begin to notice which details are important "
       "and which are only examples.\n\n"
       "[4] Actually explaining something out loud has further benefits. It quickly shows learners which parts they do not really understand. A student who can repeat a definition may "
       "find that she cannot explain it in her own words, and this gap is a useful signal of what to study next. Teaching also requires learners to put ideas in a logical order, which "
       "makes them easier to remember later. Many teachers say the same about their own careers: they did not truly understand their subject until they had to explain it to a "
       "class of curious students.\n\n"
       "[5] The good news is that the method does not require a real student. Some learners explain topics to a younger brother or sister, while others record short videos or simply "
       "talk to an empty chair. Even writing a one-page explanation for an imaginary classmate can work. Some schools now pair older students with younger ones for this reason, and "
       "both groups seem to benefit. What matters is the effort to make the ideas clear to someone who knows less.\n\n"
       "[6] Of course, teaching takes more time than rereading, and it can feel uncomfortable at first, especially when we realise how much we do not know. But that discomfort is "
       "exactly what makes it valuable. Researchers suggest starting small: after each study session, try to explain the main points in two or three minutes without looking at your "
       "notes. If you get stuck, you have found exactly what to review. For students facing important exams, a few minutes of teaching may be worth hours of rereading.")
TL = "บทความยาว: อ่านคำถามก่อน จดใจความรายย่อหน้า แล้วตอบข้อภาพรวมท้ายสุด"
add_set("LA1", "rl", "article", LA1, [
 ("L2", 4, "What is the main idea of the passage?", "Teaching others is an effective way to learn.", ["Rereading notes is the best way to prepare for exams.", "Students should become teachers after university.", "Experiments about memory are often wrong."],
  "ย่อหน้าแรกเสนอว่าการสอนคนอื่นดีกว่าการอ่านซ้ำ และย่อหน้าสุดท้ายสรุปเหมือนกัน", ["บทความบอกตรงข้าม", "ไม่ได้พูดถึงอาชีพ", "ไม่ได้บอกว่าการทดลองผิด"], TL, ST),
 ("L1", 4, "In the experiment described in paragraph 2, what was different between the two groups?", "What they expected to do after studying", ["The text they studied", "How long they studied", "Whether they actually taught someone"],
  "กลุ่มหนึ่งคิดว่าจะสอบ อีกกลุ่มคิดว่าจะต้องสอน", ["ทั้งสองกลุ่มอ่านข้อความเดียวกัน", "ไม่ได้พูดถึง", "ไม่มีใครสอนจริง (nobody actually taught anyone)"], "อ่านเฉพาะย่อหน้าที่ระบุ ระวังตัวเลือกที่บทความปฏิเสธไว้", ST),
 ("L3", 4, "Which paragraph explains how preparing to teach changes the way people read?", "Paragraph 3", ["Paragraph 2", "Paragraph 4", "Paragraph 5"],
  "ย่อหน้า 3: When people prepare to teach, they read in a different way", ["อธิบายการทดลอง", "พูดถึงการอธิบายออกเสียง", "พูดถึงการไม่ต้องมีนักเรียนจริง"], "ใช้โน้ตรายย่อหน้า", ST),
 ("L6", 5, "In paragraph 4, the word \"gap\" refers to", "the difference between repeating something and understanding it", ["a space between two words", "a break between classes", "the time between two exams"],
  "นักเรียนท่องนิยามได้แต่อธิบายเองไม่ได้ ช่องว่างนี้บอกว่าต้องอ่านอะไรต่อ", ["แปลตรงตัว", "ไม่เข้าบริบท", "ไม่เข้าบริบท"], "คำอ้างอิง: this gap อ้างถึงสิ่งที่เพิ่งบอกในประโยคเดียวกัน", M),
 ("L5", 5, "What can be inferred from paragraph 5?", "Learners can benefit even without a real audience.", ["Only teachers can use this method.", "Talking to a chair is not useful.", "Younger children learn faster than older ones."],
  "the method does not require a real student และยกตัวอย่างพูดกับเก้าอี้ว่าง", ["ขัดกับบทความ", "ขัดกับบทความ", "ไม่มีหลักฐาน"], "อนุมาน: ประโยคแรกของย่อหน้าคือหลักฐาน", ST),
 ("L4", 4, "What is the writer's attitude toward the method?", "Supportive", ["Doubtful", "Uninterested", "Angry"],
  "ผู้เขียนเรียกว่า far better method และจบว่าคุ้มกว่าการอ่านซ้ำหลายชั่วโมง", ["ไม่ได้สงสัย", "เขียนสนับสนุนละเอียด", "ไม่มีน้ำเสียงโกรธ"], "ทัศนคติ: ดูคำที่ผู้เขียนเลือก (far better, valuable) และประโยคสุดท้าย", ST)],
 "", {"L1": "detail", "L2": "main_idea_purpose", "L3": "paragraph_function", "L4": "attitude", "L5": "inference", "L6": "word_in_context"}, title="Learning by teaching")
LA2 = ("[1] A T-shirt that costs less than a meal at a food court seems like a good deal. Over the past twenty years, cheap clothes have become available almost everywhere, and many "
       "people now buy new outfits every month. Some international brands release new designs every week, encouraging shoppers to keep buying in order to stay in fashion. This trend, known as fast fashion, has made clothing affordable for millions. However, its true cost may be much higher than the price "
       "tag suggests.\n\n"
       "[2] The first cost is environmental. Making clothes uses large amounts of water and energy. Producing a single cotton T-shirt can require around 2,700 litres of water – about what "
       "one person drinks in two and a half years. Dyeing fabrics also uses chemicals that, in some countries, flow into rivers without proper treatment, harming fish and the people "
       "who depend on them. Many cheap clothes are also made from polyester, a type of plastic that releases tiny fibres into rivers and oceans each time it is washed.\n\n"
       "[3] The second cost is waste. Because fast-fashion clothes are cheap and often low in quality, they are worn only a few times before being thrown away, and some are thrown away with their price tags still attached. Around the world, the "
       "equivalent of one rubbish truck full of clothes is burned or buried every second. Only a small percentage of old clothing is recycled into new clothes, partly because many fabrics "
       "are made from mixed materials that are difficult to separate. In many cities, second-hand markets are already full, so donated clothes are often shipped abroad, where many of "
       "them end up in landfills.\n\n"
       "[4] There is also a human cost. To keep prices low, many factories pay workers very little and expect them to work long hours. Some factories have poor safety standards. In one "
       "disaster in 2013, more than a thousand garment workers died when a factory building collapsed. Many of these workers are young women, and some earn less than a living wage.\n\n"
       "[5] Some companies have responded by launching \"green\" collections made from recycled materials, but critics say these are often small and used mainly for advertising. Real "
       "change, they argue, means producing fewer clothes, not just slightly better ones. They also point out that recycled polyester is still plastic and still sheds fibres when washed. A few brands have gone further, offering free repairs or buying back old clothes from customers.\n\n"
       "[6] Consumers can make a difference too. Buying fewer but better-quality items, repairing clothes instead of replacing them, and shopping at second-hand stores all reduce demand for "
       "new production. Small actions like these may seem minor, but if millions of young shoppers change their habits, the industry will have to change too. Clothes-swapping events, where people exchange items they no longer wear, have become popular among university students in Bangkok and Chiang Mai. As one "
       "organiser explained, \"The most sustainable piece of clothing is the one that's already in your wardrobe.\"")
add_set("LA2", "rl", "article", LA2, [
 ("L2", 4, "What is the passage mainly about?", "The hidden costs of cheap clothing", ["How to make a cotton T-shirt", "Why food courts are cheap", "The history of polyester"],
  "บทความไล่ต้นทุนแฝง 3 ด้าน (สิ่งแวดล้อม ขยะ คน) และวิธีแก้", ["เป็นแค่รายละเอียด", "เป็นแค่การเปรียบเทียบในประโยคแรก", "เป็นแค่รายละเอียด"], TL, ST),
 ("L1", 3, "According to paragraph 2, what happens when polyester clothes are washed?", "Tiny plastic fibres enter the water.", ["They use 2,700 litres of water.", "They turn into cotton.", "They lose their colour."],
  "releases tiny fibres into rivers and oceans each time it is washed", ["2,700 ลิตรคือการผลิตเสื้อฝ้าย", "ไม่สมเหตุผล", "ไม่ได้พูดถึง"], "อ่านเฉพาะย่อหน้าที่ระบุ ระวังตัวเลขจากประโยคอื่น", ST),
 ("L1", 4, "According to paragraph 3, why is little old clothing recycled into new clothes?", "Many fabrics mix materials that are hard to separate.", ["People prefer to burn clothes.", "Recycling clothes is illegal.", "Old clothes are too expensive."],
  "because many fabrics are made from mixed materials that are difficult to separate", ["ไม่ได้บอกว่าคนชอบเผา", "ไม่ได้พูดถึง", "ไม่ได้พูดถึง"], "คำถาม why → หา because ในย่อหน้าที่ระบุ", ST),
 ("L5", 5, "Why do critics doubt \"green\" collections?", "They think the collections are small and mostly for advertising.", ["They think recycled materials are dangerous.", "They think the clothes are too expensive to make.", "They want companies to stop advertising."],
  "critics say these are often small and used mainly for advertising", ["ไม่ได้พูดถึง", "ไม่ได้พูดถึง", "ไม่ได้ขอให้เลิกโฆษณา"], "scan หา critics แล้วอ่านประโยคนั้น", ST),
 ("L6", 4, "In paragraph 6, the word \"demand\" is closest in meaning to", "people's wish to buy something", ["a strong order", "a type of fabric", "a second-hand store"],
  "reduce demand for new production = ลดความต้องการซื้อของใหม่", ["ความหมายหนึ่งของ demand แต่ไม่เข้าบริบท", "ไม่เข้าบริบท", "ไม่เข้าบริบท"], "ใส่ตัวเลือกแทนในประโยค ข้อสอบชอบใช้ความหมายด้านเศรษฐกิจ (อุปสงค์)", M),
 ("L5", 5, "What does the organiser's quote suggest?", "Using clothes you already own is better than buying new ones.", ["Wardrobes should be bigger.", "Second-hand clothes are dirty.", "New clothes are more sustainable."],
  "เสื้อผ้าที่ยั่งยืนที่สุดคือตัวที่มีอยู่แล้ว", ["แปลตรงตัวผิด", "ไม่มีหลักฐาน", "ตรงข้าม"], "คำพูดปิดบทความมักสรุปข้อความหลัก", ST)],
 "", {"L1": "detail", "L2": "main_idea_purpose", "L5": "inference", "L6": "word_in_context"}, title="The true cost of fast fashion")

# ============================================================ Part 3 writing (61-80)
TC1 = ("Every year, thousands of sea turtles [61] on Thailand's beaches. Female turtles return to the same beach [62] they were born to lay their eggs. Unfortunately, many nests [63] by "
       "people or animals before the eggs can hatch. To protect them, volunteers move the eggs to safe areas [64] are guarded day and night. Thanks to these efforts, the number of baby "
       "turtles reaching the sea has [65] in recent years.")
QW = {"R1": "text_completion", "R2": "text_completion", "R3": "text_completion", "R4": "text_completion", "K1": "text_completion", "G1": "text_completion", "W1": "text_completion"}
add_set("TC1", "wt", "article", TC1, [
 ("R2", 4, 61, "are born", ["born", "bear", "are bearing"], "เต่าเกิด ใช้ passive be born", ["ขาด be", "active ความหมายผิด", "active ความหมายผิด"], "เกิด = be born เสมอ", S),
 ("R1", 4, 62, "where", ["which", "when", "whose"], "the same beach เป็นสถานที่ และหลังช่องเป็นประโยคครบ (they were born)", ["ประโยคหลังครบแล้ว", "ใช้กับเวลา", "ต้องตามด้วยคำนาม"], "สถานที่ + ประโยคครบ → where", S),
 ("R2", 4, 63, "are destroyed", ["destroy", "destroying", "have destroyed"], "รังถูกทำลาย (by people or animals)", ["active รังทำลายเองไม่ได้", "V-ing เป็นกริยาแท้ไม่ได้", "active ความหมายผิด"], "มี by + ผู้ทำ → be + V3", S),
 ("R1", 4, 64, "that", ["who", "where", "what"], "safe areas เป็นสิ่งของ/สถานที่ แต่หลังช่องขาดประธาน (are guarded) จึงใช้ that/which", ["ใช้กับคน", "ต้องตามด้วยประโยคครบ", "ไม่ใช้ขยายคำนาม"], "หลังช่องเป็นกริยาทันที → which/that ไม่ใช่ where", S),
 ("R2", 4, 65, "increased", ["increase", "increasing", "increases"], "has + V3 (present perfect) และ in recent years", ["หลัง has ต้องเป็น V3", "หลัง has ต้องเป็น V3", "หลัง has ต้องเป็น V3"], "has + ___ → V3", S)], "blank", QW)
TC2 = ("Many students feel [66] before giving a presentation. [67] this is normal, there are ways to reduce the feeling. First, practise [68] in front of a mirror or a friend. "
       "Second, focus on your message [69] on your fear. Finally, remember that the audience wants you [70].")
add_set("TC2", "wt", "article", TC2, [
 ("W1", 3, 66, "nervous", ["nervously", "nervousness", "nerve"], "feel + คำคุณศัพท์", ["คำวิเศษณ์", "คำนาม", "คำนาม"], "feel / look / seem + คำคุณศัพท์", S),
 ("K1", 4, 67, "Although", ["Because", "Despite", "Unless"], "เป็นเรื่องปกติ แต่ก็มีวิธีลด ขัดกัน และหลังช่องเป็นประโยค", ["เหตุผล ความหมายผิด", "ต้องตามด้วยคำนาม", "ความหมายผิด"], "ขัดกัน + ประโยค → Although", N),
 ("G1", 4, 68, "speaking", ["to speaking", "speak", "spoke"], "practise ตามด้วย V-ing", ["ผิดไวยากรณ์", "ขาด -ing", "อดีต"], "practise / avoid / finish + V-ing", S),
 ("K1", 5, 69, "rather than", ["because of", "so that", "such as"], "เน้นที่เนื้อหาแทนที่จะเน้นความกลัว", ["ความหมายผิด", "ต้องตามด้วยประโยค", "ใช้ยกตัวอย่าง"], "A rather than B = A แทนที่จะเป็น B", N),
 ("G1", 4, 70, "to succeed", ["succeed", "succeeding", "success"], "want + คน + to V", ["ขาด to", "ไม่ใช่รูปหลัง want + คน", "คำนาม"], "want / ask / allow + คน + to V", S)], "blank", QW)
TC3 = ("Bangkok's Chao Phraya Express Boat is one of the [71] ways to travel around the old city. The boats, [72] carry thousands of passengers every day, stop at piers near famous sights "
       "such as the Grand Palace. Tickets are cheap, and the journey is often [73] than travelling by road during rush hour. However, passengers [74] to check the flag colour on each boat, "
       "because different boats stop at different piers. [75], tourists who take the wrong boat may miss their stop.")
add_set("TC3", "wt", "article", TC3, [
 ("R4", 4, 71, "most convenient", ["more convenient", "convenient", "convenience"], "one of the + ขั้นสุด + คำนามพหูพจน์", ["ขั้นกว่า", "ไม่ใช่ขั้นสุด", "คำนาม"], "one of the ___ + พหูพจน์ → ขั้นสุด", S),
 ("R1", 4, 72, "which", ["who", "where", "whose"], "The boats เป็นสิ่งของ อยู่หลังจุลภาค ตามด้วยกริยา carry", ["ใช้กับคน", "ต้องตามด้วยประโยคครบ", "ต้องตามด้วยคำนาม"], "สิ่งของ + , ___ + กริยา → which", S),
 ("R4", 3, 73, "faster", ["fast", "fastest", "more fast"], "มี than จึงใช้ขั้นกว่า", ["ไม่ใช่ขั้นกว่า", "ขั้นสุด", "ผิดรูป"], "than → ขั้นกว่า", S),
 ("R2", 4, 74, "are advised", ["advise", "advising", "are advising"], "ผู้โดยสารได้รับคำแนะนำ (ถูกแนะนำ) ใช้ passive", ["active ผู้โดยสารเป็นผู้แนะนำ", "V-ing เป็นกริยาแท้ไม่ได้", "active ความหมายผิด"], "ประธาน + ถูกแนะนำ + to V → are advised to", S),
 ("K1", 5, 75, "Otherwise", ["Therefore", "Moreover", "For example"], "ถ้าไม่ดูสีธง ก็อาจลงผิดท่า Otherwise = ไม่อย่างนั้น",
  ["บอกผลของประโยคก่อน แต่ประโยคนี้คือผลถ้าไม่ทำตาม", "เพิ่มข้อมูล ไม่ใช่ผลถ้าไม่ทำ", "ไม่ใช่ตัวอย่าง"], "ประโยคก่อนบอกให้ทำ + ประโยคหลังบอกผลเสียถ้าไม่ทำ → Otherwise", N)], "blank", QW)


def paragraph(gid, sents, disp, wrong_orders, lvl):
    num = {ch: i + 1 for i, ch in enumerate(disp)}
    body = "\n".join(f"({i + 1}) {sents['abcd'.index(ch)]}" for i, ch in enumerate(disp))
    seq = lambda letters: "-".join(str(num[c]) for c in letters)
    fmt = lambda t: t.format(**num)
    row = ("O2", lvl, "Which is the best order of the sentences?", seq("abcd"), [seq(o) for o, _ in wrong_orders],
           "ลำดับที่ถูกคือ " + " → ".join(f"({num[c]})" for c in "abcd") + f" เริ่มที่ ({num['a']}) ซึ่งบอกหัวข้อ แล้วแต่ละประโยคต่อด้วยคำโยงหรือลำดับเวลา",
           [fmt(t) for _, t in wrong_orders], "หาประโยคแรก (ไม่มีคำโยงไปข้างหน้า) แล้วต่อคู่ที่ชัดที่สุด ตัดตัวเลือกที่ขัดกับคู่นั้น", N)
    add_set(gid, "wp", "paragraph", body, [row], "question", "paragraph_organisation")


paragraph("PO1", ["Applying for a Thai passport is quite simple.", "First, make an appointment online at a passport office.",
                  "On the day, bring your ID card and arrive a little early.", "After your photo and fingerprints are taken, the passport is usually ready within a few days."], "cadb",
          [("acbd", "On the day ({c}) ต้องหลังการนัดหมาย ({b})"), ("abdc", "After your photo ({d}) ต้องหลังวันที่ไปตามนัด ({c})"), ("bacd", "First ({b}) มาก่อนประโยคหัวข้อ ({a}) ไม่ได้")], 3)
paragraph("PO2", ["When Nok opened her café two years ago, she had only five tables.", "At first, very few customers came, and she almost closed the business.",
                  "Then a food blogger wrote about her coconut cake, and the post was shared thousands of times.", "Today, the café is so busy that she has hired four more staff."], "dbca",
          [("acbd", "Then ({c}) ต้องหลัง At first ({b})"), ("abdc", "Today ({d}) เป็นปัจจุบัน ต้องอยู่ท้าย"), ("bacd", "At first ({b}) ต้องหลังประโยคที่บอกว่าเปิดร้าน ({a})")], 4)
paragraph("PO3", ["Many students complain that the school library has become too noisy.", "This is mainly because group work now takes place in the same room as quiet reading.",
                  "To solve the problem, the school has turned a storage room into a group study area.", "Since the change, students say the main library is much calmer."], "bdac",
          [("acbd", "To solve the problem ({c}) ต้องหลังสาเหตุใน ({b})"), ("bacd", "This ({b}) อ้างถึงปัญหาใน ({a}) จึงขึ้นต้นไม่ได้"), ("abdc", "Since the change ({d}) ต้องหลังการเปลี่ยนแปลงใน ({c})")], 4)
paragraph("PO4", ["Electric cars are becoming more common in Thailand.", "They produce no exhaust fumes and are cheap to run.",
                  "However, they are still more expensive to buy than petrol cars.", "As a result, many people wait for prices to fall before switching."], "acdb",
          [("acbd", "However ({c}) ต้องหลังข้อดีใน ({b})"), ("abdc", "As a result ({d}) เป็นผลของราคาแพงใน ({c}) จึงต้องมาหลัง"), ("bacd", "They ({b}) ขึ้นต้นไม่ได้")], 4)
paragraph("PO5", ["Planting a tree correctly helps it grow strong.", "Begin by digging a hole twice as wide as the roots.",
                  "Next, place the tree in the hole and fill it with soil.", "Finally, water the tree well and add a layer of leaves around it."], "dcba",
          [("acbd", "Next ({c}) ต้องหลังการขุดหลุมใน ({b})"), ("abdc", "Finally ({d}) ต้องอยู่ท้ายสุด"), ("bacd", "Begin by ({b}) ต้องหลังประโยคหัวข้อ ({a})")], 3)

allq = [q for s in sets for q in s["items"]]
assert len(allq) == 80 and [q["n"] for q in allq] == list(range(1, 81)), len(allq)
print("UA-001", len(allq), dict(sorted(Counter(q["key"] for q in allq).items())), dict(sorted(Counter(q["difficulty_level"] for q in allq).items())))
mock = {"set_id": P, "exam": "tcas_a_level_82_english_style", "version": 1, "created": "2026-11-27",
        "note": "EZPZ original full-length mock in the A-Level 82 English format (mytcas blueprint: 80 items, 90 minutes; listening & speaking 20, reading 40, writing 20). "
                "Listening & speaking items are written dialogues, as in the blueprint samples. Used in UNI-ENG U16. Not an official TCAS paper.",
        "minutes": 90, "pass_items": None,
        "sections": [["ls", "ฟัง-พูด"], ["ra", "อ่าน: โฆษณา รีวิว ข่าว"], ["rg", "อ่าน: ตาราง"], ["rl", "อ่าน: บทความยาว"], ["wt", "เขียน: เติมข้อความ"], ["wp", "เขียน: เรียงประโยค"]],
        "meta": {"title": "Mock A-Level อังกฤษ 80 ข้อ", "bar": "Mock A-Level 80 ข้อ 90 นาที · แนะนำ: ฟัง-พูด 15 · อ่าน 50 · เขียน 25 นาที",
                 "note": "ข้อสอบชุดนี้ EZPZ แต่งขึ้นใหม่ จำนวนข้อ เวลา และสัดส่วนเท่ากับ A-Level ภาษาอังกฤษตาม Blueprint ส่วนฟัง-พูดเป็นบทสนทนาแบบอ่านเหมือนตัวอย่างใน Blueprint ไม่ใช่ข้อสอบจริงและไม่ได้มาจาก ทปอ.",
                 "error_note": "ทุกข้อคะแนนเท่ากัน (1.25 คะแนน) ตามสัดส่วนใน Blueprint จำนวนข้อและเวลาเท่าข้อสอบจริง แต่ข้อสอบจริงแต่ละปียากไม่เท่ากัน ใช้ดูระดับ ไม่ใช่การทำนายคะแนนจริง",
                 "scale": 100, "national_mean": 42.42, "mean_year": "2569",
                 "top_advice": "คะแนนระดับนี้แข่งคณะที่ใช้ A-Level อังกฤษสูงได้ ทำ Mock ซ้ำเพื่อรักษาความเร็ว โดยเฉพาะบทความยาว",
                 "quick_win": "บทสนทนาและการเติมข้อความ (สำนวนและโครงสร้าง)",
                 "low_advice": "เริ่มจากส่วนที่ตอบได้ด้วยโครงสร้าง: บทสนทนา (U14) และเติมข้อความ (U09) ก่อนฝึกบทความยาว",
                 "lessons": {"ls": "U14", "ra": "U11", "rg": "U12", "rl": "U13", "wt": "U09", "wp": "U10"},
                 "goal": "สอบเข้ามหาวิทยาลัย (TGAT / A-Level)", "src": "u16-alevel-mock"},
        "items": [], "sets": sets}
(ROOT / "items" / "uni" / "UA-001.json").write_text(json.dumps(mock, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("wrote UA-001")
