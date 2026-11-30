"""UNI-ENG U15 (time strategy: mixed practice + speed round) and the U16 full TGAT1 mock UT-002 (60 items).
Rows give the correct option first; the key letter cycles A-D and the options are placed so the key lands there.
Usage: python -I -X utf8 <this> <repo root>"""
import json, sys
from collections import Counter
from pathlib import Path

ROOT = Path(sys.argv[1])
L = "ABCD"
CEFR = {2: "A2", 3: "A2", 4: "B1", 5: "B1", 6: "B2"}
S, N, M, ST = "solve", "narrow", "meaning", "strategy"


def place(n, correct, wrongs, wnotes):
    """Item n (1-based) gets key L[(n-1) % 4]; wrong options keep their order in the other slots."""
    key = L[(n - 1) % 4]
    opts, notes, w = [], {}, 0
    for i, letter in enumerate(L):
        if letter == key:
            opts.append(correct)
        else:
            opts.append(wrongs[w]); notes[letter] = wnotes[w]; w += 1
    return key, dict(zip(L, opts)), notes


def item(item_id, n, section, qtype, rule, lvl, text, correct, wrongs, why, wnotes, trick, tlevel, kind, extra=None):
    assert len(wrongs) == 3 and len(wnotes) == 3, item_id
    key, opts, notes = place(n, correct, wrongs, wnotes)
    d = {"item_id": item_id, "section": section, "question_type": qtype, "rule": rule, "difficulty_level": lvl, "cefr": CEFR[lvl],
         "domain": "student_life", "options": opts, "key": key, "rationale_th": why, "distractor_notes_th": notes,
         "trick_th": trick, "trick_level": tlevel, "status": "draft", "pool": "course"}
    if kind == "stem":
        assert text.count("______") == 1, item_id
        d["stem"] = text
    elif kind == "blank":
        d["blank"] = text
    else:
        d["question"] = text
    d.update(extra or {})
    return d


def report(tag, its):
    print(tag, len(its), dict(sorted(Counter(i["key"] for i in its).items())), dict(sorted(Counter(i["difficulty_level"] for i in its).items())))


SYN = "\nThe word \"{w}\" is closest in meaning to ______."
OPP = "\nWhich word is OPPOSITE in meaning to \"{w}\"? ______"

# ============================================================ U15
U15_P_ROWS = [
 ("conversation", "Q1", 2, "A: How often does the shuttle bus run?\nB: ______", "Every fifteen minutes.", ["For fifteen minutes.", "From the main gate.", "By shuttle."],
  "How often ถามความถี่", ["ตอบระยะเวลา (How long)", "ตอบสถานที่", "ทวนคำ shuttle ตอบวิธีเดินทาง"], "How often → ความถี่ (U02 กฎ Q1)", S),
 ("grammar", "T1", 2, "Last semester, our club ______ a charity concert for the hospital.", "organised", ["organises", "has organised", "will organise"],
  "Last semester บอกอดีต ใช้ V2", ["ปัจจุบัน ขัดกับ Last semester", "has + V3 ใช้กับเวลาที่ระบุในอดีตไม่ได้", "อนาคต ขัดกับ Last semester"], "Last ... → V2 (U04 กฎ T1)", S),
 ("conversation", "Q5", 3, "A: I'm afraid I lost the book you lent me.\nB: ______ I can buy another one.", "Don't worry about it.", ["You're welcome.", "Congratulations.", "Yes, you're afraid."],
  "A ขอโทษที่ทำหนังสือหาย B บอกว่าไม่เป็นไร", ["ตอบคำขอบคุณ", "ใช้กับข่าวดี", "แปล I'm afraid ตรงตัว"], "ขอโทษ → Don't worry / That's OK (U02 กฎ Q5)", S),
 ("grammar", "W1", 3, "The new library is very ______ for students who live in the dormitory.", "convenient", ["convenience", "conveniently", "conveniences"],
  "very + คำคุณศัพท์", ["คำนาม", "คำวิเศษณ์", "คำนามพหูพจน์"], "is very ___ for → คำคุณศัพท์ (U04 กฎ W1)", S),
 ("grammar", "K1", 3, "______ the heavy traffic, we arrived at the exam centre on time.", "Despite", ["Although", "Because", "Unless"],
  "หลังช่องเป็นคำนาม (the heavy traffic) และความหมายขัดกัน", ["ต้องตามด้วยประโยค", "ต้องตามด้วยประโยค และความหมายผิด", "ต้องตามด้วยประโยค"], "หลังช่องเป็นคำนาม + ขัดกัน → Despite (U05 กฎ K1)", S),
 ("vocabulary", "E7", 3, "Please ______ attention to the safety instructions.", "pay", ["make", "take", "do"],
  "pay attention = ใส่ใจ", ["ไม่ใช้กับ attention", "ไม่ใช้กับ attention", "ไม่ใช้กับ attention"], "attention คู่กับ pay (U06 กฎ E7)", S),
 ("conversation", "Q6", 4, "A: I don't think the exam was very difficult.\nB: ______ I finished early too.", "Neither do I.", ["So do I.", "Yes, it was very hard.", "I don't agree."],
  "A พูดประโยคปฏิเสธ และ B เห็นด้วย (ทำเสร็จเร็วเหมือนกัน) จึงใช้ Neither do I", ["ใช้กับประโยคบอกเล่า", "ขัดกับ I finished early", "ไม่เห็นด้วย ขัดกับประโยคหลัง"],
  "ประโยคปฏิเสธ + เห็นด้วย → Neither do I / Me neither (U02 กฎ Q6)", S),
 ("grammar", "S1", 4, "Each of the candidates ______ to bring a pencil and an eraser.", "is required", ["are required", "require", "requiring"],
  "Each of + พหูพจน์ ยังเป็นเอกพจน์ และผู้สมัครถูกกำหนดให้นำ", ["พหูพจน์", "active และไม่เติม s", "V-ing เป็นกริยาแท้ไม่ได้"], "Each (of) → เอกพจน์ + ถูกกำหนด → is required (U04 กฎ S1)", S),
 ("grammar", "G1", 4, "My teacher suggested ______ the reading passage before answering the questions.", "skimming", ["to skim", "skim", "skimmed"],
  "suggest ตามด้วย V-ing", ["suggest ไม่ตามด้วย to V", "ขาดรูป V-ing", "ไม่ใช่รูปที่ใช้หลัง suggest"], "suggest / avoid / finish + V-ing (U04 กฎ G1)", S),
 ("grammar", "K3", 4, "The library was full. ______, we studied in the canteen.", "Therefore", ["However", "Although", "For example"],
  "ห้องสมุดเต็ม ผลคือไปอ่านที่โรงอาหาร", ["ไม่ได้ขัดกัน", "ใช้ต้นประโยคที่มีจุลภาคแบบนี้ไม่ได้", "ไม่ใช่ตัวอย่าง"], "เหตุ → ผล + ต้นประโยค → Therefore (U05 กฎ K3)", N),
 ("conversation", "Q4", 4, "A: Shall we take a short break before the next section?\nB: ______ I need some water.", "Good idea.", ["No, let's not stop.", "I broke it.", "The next section is reading."],
  "ประโยคหลังบอกว่าต้องการน้ำ จึงตอบรับคำชวนพัก", ["ขัดกับที่ต้องการน้ำ", "แปล break ว่าทำแตก", "ไม่ได้ตอบคำชวน"], "Shall we...? = ชวน + ประโยคหลังช่องสนับสนุน → ตอบรับ (U02 กฎ Q4)", S),
 ("vocabulary", "E6", 5, "The instructions on the exam paper were unclear." + OPP.format(w="unclear"), "clear", ["confusing", "short", "difficult"],
  "ตัด un- ได้ clear คำตรงข้าม", ["ความหมายเหมือน unclear", "สั้น ไม่ใช่ตรงข้าม", "ยาก ไปทางเดียวกับ unclear"], "un- → ตัดได้คำตรงข้าม (U06 กฎ E6)", S),
 ("grammar", "P1", 5, "The exam results ______ on the website next Monday.", "will be announced", ["announce", "will announce", "announced"],
  "ผลสอบถูกประกาศ และ next Monday เป็นอนาคต", ["active และเป็นปัจจุบัน", "active ผลสอบประกาศเองไม่ได้", "อดีตและขาด be"], "next + ประธานถูกกระทำ → will be + V3 (U04 กฎ P1)", S),
 ("vocabulary", "V1", 6, "The question was so tricky that almost everyone chose the wrong answer." + SYN.format(w="tricky"), "difficult and likely to trick people", ["very easy", "very long", "funny"],
  "so ... that เกือบทุกคนตอบผิด บอกว่าคำถามหลอกและยาก", ["ขัดกับที่คนตอบผิด", "ยาวไม่ได้ทำให้ทุกคนตอบผิด", "ตลก ไม่เกี่ยว"], "so ... that + ผล อธิบายคำนั้น (U05 กฎ V1)", N),
]
U15_M_ROWS = [
 ("conversation", "Q1", 3, "A: Where should we meet before the exam?\nB: ______", "In front of Building 2.", ["At 7:30.", "For an hour.", "Yes, we should."],
  "Where ถามสถานที่", ["ตอบเวลา", "ตอบระยะเวลา", "ตอบ Yes กับคำถาม Where ไม่ได้"], "Where → สถานที่", S),
 ("grammar", "T1", 3, "She ______ English since she was six years old.", "has studied", ["studies", "studied", "is studying"],
  "since ใช้ present perfect", ["ปัจจุบันใช้กับ since ไม่ได้", "อดีตใช้กับ since ไม่ได้", "continuous ใช้กับ since ไม่ได้ในข้อนี้"], "since → has/have + V3", S),
 ("conversation", "Q3", 3, "A: Could you lend me a pencil?\nB: ______", "Sure. Here you are.", ["Yes, I could lend.", "No, thanks.", "I like pencils."],
  "ขอยืม ตอบรับและยื่นให้", ["ตอบ could ตรงตัว", "ใช้ปฏิเสธคำเสนอ", "ทวนคำ pencil ไม่ได้ตอบ"], "Could you...? → Sure / Here you are", S),
 ("grammar", "W1", 4, "We need to find a ______ to this problem quickly.", "solution", ["solve", "solved", "solvable"],
  "a + ___ ต้องเป็นคำนาม", ["กริยา", "กริยาช่อง 2/3", "คำคุณศัพท์"], "a / the + ___ + to/of → คำนาม (-tion)", S),
 ("grammar", "K2", 4, "The match was cancelled ______ the storm.", "because of", ["because", "although", "despite"],
  "หลังช่องเป็นคำนาม (the storm) และเป็นเหตุผล", ["ต้องตามด้วยประโยค", "ต้องตามด้วยประโยคและความหมายผิด", "ความหมายผิด (แม้จะมีพายุ)"], "หลังช่องเป็นคำนาม + เหตุผล → because of", S),
 ("vocabulary", "E1", 4, "Students must ______ their applications before 30 June.", "submit", ["admit", "permit", "commit"],
  "submit an application = ยื่นใบสมัคร", ["admit = ยอมรับ / รับเข้า", "permit = อนุญาต", "commit = กระทำ / ผูกมัด"], "application คู่กับ submit ระวังคำ -mit ที่หน้าตาคล้าย", M),
 ("conversation", "Q2", 5, "A: Didn't you bring your ID card?\nB: ______ It's in my bag.", "Yes, I did.", ["No, I didn't.", "No, it isn't.", "Yes, I'm not."],
  "ประโยคหลังบอกว่าบัตรอยู่ในกระเป๋า แปลว่านำมา ตอบ Yes, I did", ["ขัดกับ It's in my bag", "ไม่ตรงกริยาช่วยของคำถาม", "ผิดไวยากรณ์"], "Didn't you...? ตอบตามความจริง นำมา = Yes, I did", S),
 ("grammar", "S1", 5, "The number of students who passed the test ______ increased this year.", "has", ["have", "are", "were"],
  "The number of เป็นเอกพจน์ ใช้ has", ["ผันตาม students", "are ใช้กับ increased ไม่ได้", "อดีตและพหูพจน์"], "The number of → เอกพจน์", S),
 ("grammar", "K1", 5, "The test was difficult. ______, most students passed.", "However", ["Therefore", "Because", "For example"],
  "ยาก แต่ส่วนใหญ่ผ่าน ขัดกัน", ["บอกผล ไม่ขัดกัน", "ใช้ต้นประโยคแบบนี้ไม่ได้", "ไม่ใช่ตัวอย่าง"], "ยาก ↔ ผ่าน (ขัดกัน) + ต้นประโยค → However", N),
 ("grammar", "G1", 6, "We decided ______ the train because the roads were flooded.", "to take", ["taking", "take", "took"],
  "decide ตามด้วย to V", ["decide ไม่ตามด้วย V-ing", "ขาด to", "ไม่ใช่รูปหลัง decide"], "decide / plan / want + to V", S),
]


def sentence_set(prefix, rows):
    out = []
    for i, (sec, rule, lvl, stem, c, w, why, wn, tr, tl) in enumerate(rows, 1):
        out.append(item(f"{prefix}{i:02d}", i, sec, "mixed_review", rule, lvl, stem, c, w, why, wn, tr, tl, "stem"))
    report(prefix, out)
    return out


u15p = sentence_set("UNI-U15-P", U15_P_ROWS)
u15m = sentence_set("UNI-U15-M", U15_M_ROWS)
rules = {
    "ST1": "ลำดับทำ TGAT1: ถาม-ตอบ → บทสนทนา → เติมข้อความ → อ่านจับใจความ (ส่วนที่เร็วก่อน)",
    "ST2": "งบเวลา TGAT1 60 นาที: ถาม-ตอบ 7 · บทสนทนา 18 · เติมข้อความ 15 · อ่าน 20 นาที",
    "ST3": "ห้ามเว้นว่าง: ข้อที่ไม่รู้ให้ตัดตัวเลือกแล้วเดา",
    "ST4": "ข้อที่คิดเกิน 1 นาที: เดาจากตัวที่เหลือ ทำเครื่องหมาย แล้วไปต่อ",
    "ST5": "A-Level 90 นาที: ฟัง-พูด 20 ข้อตามเสียง · อ่าน 40 ข้อ 50 นาที · เขียน 20 ข้อ 25 นาที (ประมาณ)",
}
for it in u15p + u15m:
    r = it["rule"]
    if r not in rules:
        for f in sorted((ROOT / "course" / "uni-english" / "lessons").glob("U0*/rules.json")):
            got = json.loads(f.read_text(encoding="utf-8"))
            if r in got:
                rules[r] = got[r] + f" (ทวนที่ {f.parent.name})"
                break
assert all(it["rule"] in rules for it in u15p + u15m)
d = ROOT / "course" / "uni-english" / "lessons" / "U15"
d.mkdir(parents=True, exist_ok=True)
(d / "rules.json").write_text(json.dumps(rules, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
for name, its, mode in (("practice", u15p, "practice: untimed, instant feedback, adaptive order (start level 3, +1 after 2 right, -1 after a wrong)"),
                        ("minitest", u15m, "timed: 10 items, 7 min 30 s total (45 s per item: faster than TGAT1, for speed); pass 7/10")):
    (d / f"{name}.json").write_text(json.dumps({"set_id": f"UNI-U15-{name[0].upper()}", "lesson": "U15", "version": 1, "created": "2026-11-27",
                                               "mode": mode, "items": its}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ============================================================ U16 mock UT-002 (60 items, TGAT1 format)
P = "UT-002"
TQ = "ช่องอยู่ก่อนคำตอบ → ดูคำตอบแล้วหาคำถาม"
TA = "ประโยคหลังช่องตัดสินคำตอบ"
TM = "ใจความหลัก: ย่อหน้าแรก + ประโยคสรุป ตัดรายละเอียดย่อย"
TD = "scan หาคำสำคัญจากคำถาม อ่านแค่ประโยคนั้น"
TN = "ข้อ NOT/TRUE: เทียบตัวเลือกกับบทความทีละตัว"
TI = "อนุมาน: ต้องชี้ประโยคในบทความที่รองรับได้"
TR = "คำอ้างอิง: ใส่ตัวเลือกแทนคำนั้นในประโยค"
QR = [
 ("Q1", 2, "A: What time does the bookshop close?\nB: ______", "At eight on weekdays.", ["It's near the station.", "For two hours.", "Yes, it closes."], "What time ถามเวลา", ["ตอบสถานที่", "ตอบระยะเวลา", "ตอบ Yes กับ Wh- ไม่ได้"], "What time → เวลา", S),
 ("Q3", 2, "A: Could you help me move these chairs?\nB: ______", "Sure. Where do you want them?", ["Yes, I could move.", "No, thanks. I'm full.", "They're very heavy chairs."], "ขอให้ช่วย ตอบรับแล้วถามต่อ", ["ตอบ could ตรงตัว", "ใช้ตอบคำเสนออาหาร", "ทวนคำ chairs ไม่ได้ตอบ"], "Could you...? → Sure ตัด Yes, I could", S),
 ("Q5", 3, "A: I'm so sorry I missed your call last night.\nB: ______", "Don't worry. It wasn't important.", ["You're welcome.", "Congratulations!", "Yes, you missed it."], "ตอบรับคำขอโทษ", ["ตอบคำขอบคุณ", "ใช้กับข่าวดี", "ทวนคำและไม่สุภาพ"], "I'm sorry → Don't worry / That's OK", S),
 ("Q1", 3, "A: How far is the stadium from your dorm?\nB: ______", "About fifteen minutes on foot.", ["By motorbike.", "It holds 20,000 people.", "Every Saturday."], "How far ถามระยะทาง ตอบระยะทางหรือเวลาเดินทาง", ["ตอบวิธีเดินทาง", "ตอบความจุ", "ตอบความถี่"], "How far → ระยะทาง / เวลาเดินทาง", S),
 ("Q4", 3, "A: Would you like me to explain the homework again?\nB: ______ I didn't understand the last question.", "Yes, please. That would help.", ["No, thanks. I understand everything.", "I'd like to do homework.", "You're welcome."],
  "ประโยคหลังบอกว่าไม่เข้าใจข้อสุดท้าย จึงรับข้อเสนอ", ["ขัดกับประโยคหลัง", "ทวนคำ would like ไม่ได้ตอบ", "ตอบคำขอบคุณ"], "Would you like me to...? = เสนอ + ประโยคหลังช่อง → รับ", S),
 ("Q6", 4, "A: I can't stand waiting in long queues.\nB: ______ It's such a waste of time.", "Neither can I.", ["So can I.", "Yes, I can.", "I don't think so."], "A พูดปฏิเสธ (can't) B เห็นด้วย", ["ใช้กับประโยคบอกเล่า", "ขัดกับประโยคหลัง", "ไม่เห็นด้วย ขัดกับประโยคหลัง"], "ประโยคปฏิเสธ + เห็นด้วย → Neither + กริยาช่วยเดียวกัน (can)", S),
 ("Q2", 4, "A: Haven't you finished your lunch yet?\nB: ______ I'm still eating my dessert.", "No, not yet.", ["Yes, I finished an hour ago.", "Yes, it's a delicious lunch.", "I haven't lunch."], "ยังกินอยู่ = ยังไม่เสร็จ ตอบ No", ["ขัดกับ still eating", "ไม่ได้ตอบว่าเสร็จหรือยัง", "ผิดไวยากรณ์"], "คำถามปฏิเสธ ตอบตามความจริง ยังไม่เสร็จ = No", S),
 ("Q5", 4, "A: Our team won the debate competition!\nB: ______", "Congratulations! You all worked so hard.", ["I'm sorry to hear that.", "Never mind.", "Same to you."], "ข่าวดี แสดงความยินดี", ["ใช้กับข่าวร้าย", "ตอบคำขอโทษ", "ตอบคำอวยพร"], "ข่าวดี → Congratulations", S),
 ("Q4", 4, "A: Why don't we take a taxi? It's raining heavily.\nB: ______", "Good idea. I'll call one now.", ["Because it's raining.", "I don't know why.", "The taxi is yellow."], "Why don't we = ชวน ตอบรับ", ["แปล Why ตรงตัว", "แปล Why ตรงตัว", "ทวนคำ taxi"], "Why don't we...? ห้ามตอบ Because", S),
 ("Q6", 5, "A: What do you think about wearing school uniforms?\nB: ______", "I think they make mornings easier, but they're a bit hot.", ["I wear one every day.", "Yes, I think so.", "At the school shop."], "ถามความเห็น ตอบด้วยความเห็น", ["บอกนิสัย ไม่ใช่ความเห็น", "ตอบ Yes กับ What ไม่ได้", "ตอบสถานที่"], "What do you think about...? → ความเห็น", S),
]
items = []
for i, (rule, lvl, stem, c, w, why, wn, tr, tl) in enumerate(QR, 1):
    items.append(item(f"{P}-{i:02d}", i, "qr", "question_response", rule, lvl, stem, c, w, why, wn, tr, tl, "stem", {"n": i}))

SC1 = "Librarian: Hi. [11]\nStudent: I'd like to borrow this book, but I left my student card at home.\nLibrarian: [12] You can show your ID card instead.\nStudent: Oh, great. Here it is.\nLibrarian: Thanks. [13]\nStudent: Two weeks? Perfect. Thank you."
SC2 = "Bank: Do you want to see the new Thai horror movie tonight?\nFah: [14] I get scared too easily.\nBank: [15] There's a comedy at 7:30, too.\nFah: [16] I love comedies.\nBank: Great. I'll book the tickets."
SC3 = ("Staff: Good afternoon. What's the problem with your phone?\nCustomer: [17]\nStaff: I see. It probably needs a new screen.\nCustomer: [18]\n"
       "Staff: About 1,500 baht, including labour.\nCustomer: [19]\nStaff: It'll be ready tomorrow afternoon.\nCustomer: OK. [20]\nStaff: No problem. We'll call you when it's done.")
LC1 = ("Junior: Pim, can I ask you something about university?\nPim: [21]\nJunior: I'm trying to decide between engineering and architecture. Which one is harder?\n"
       "Pim: [22] Both need a lot of time. Architecture students often stay up late to finish their models.\nJunior: Really? [23]\n"
       "Pim: Yes, I'm in my third year of engineering. We have a lot of lab work, but I enjoy it.\nJunior: [24]\n"
       "Pim: Think about what you enjoy most. If you love drawing and design, architecture might be better.\nJunior: [25] I'll talk to my parents tonight.\nPim: Good luck! Let me know what you decide.")
LC2 = ("Receptionist: Smile Dental Clinic. Good morning.\nCaller: Good morning. [26]\nReceptionist: Sure. Is this your first visit to our clinic?\nCaller: [27] I came here last year.\n"
       "Receptionist: May I have your name, please?\nCaller: It's Nattapong Sri-on.\nReceptionist: Thank you. [28]\nCaller: Saturday morning would be best for me.\n"
       "Receptionist: [29] How about Saturday at 11 a.m.?\nCaller: [30]\nReceptionist: Great. See you on Saturday.")
CONV = {
 11: ("D4", 2, "How can I help you?", ["Where is the library?", "I'd like to borrow a book.", "See you tomorrow."], "บรรณารักษ์ทักแล้วถามว่าให้ช่วยอะไร", ["บรรณารักษ์อยู่ในห้องสมุดแล้ว", "เป็นประโยคของนักเรียน", "ใช้ตอนลา"], "บทบาท: เจ้าหน้าที่ → How can I help you?"),
 12: ("D1", 3, "That's no problem.", ["Then you can't borrow it.", "I left mine too.", "Congratulations."], "ประโยคหลังเสนอทางแก้ (ใช้บัตรประชาชนแทน) จึงบอกว่าไม่เป็นไร", ["ขัดกับ You can show your ID card instead", "ไม่เกี่ยว", "ใช้กับข่าวดี"], TA),
 13: ("D2", 3, "Please return it within two weeks.", ["You can keep it forever.", "Please pay 500 baht.", "The library is closed."], "นักเรียนตอบ Two weeks? แปลว่าบรรณารักษ์บอกกำหนดคืน 2 สัปดาห์", ["ขัดกับ Two weeks?", "นักเรียนไม่ได้พูดถึงเงิน", "ขัดกับที่กำลังยืมหนังสือ"], "คำตอบทวนข้อมูล (Two weeks?) → ช่องคือประโยคที่มีข้อมูลนั้น"),
 14: ("D1", 3, "I'd rather not.", ["Sure, I love horror movies.", "Yes, tonight is Friday.", "I watched it twice."], "ประโยคหลังบอกว่ากลัวง่าย จึงปฏิเสธสุภาพ", ["ขัดกับ I get scared too easily", "ไม่ได้ตอบคำชวน", "หนังเพิ่งเข้า และขัดกับที่กลัว"], TA),
 15: ("D2", 4, "How about something else, then?", ["Then let's watch the horror movie.", "I'm scared too.", "Horror movies are the best."], "บังก์เสนอหนังเรื่องอื่น (comedy) แทน", ["ขัดกับที่ฟ้าไม่อยากดู", "ไม่ได้นำไปสู่การเสนอหนังตลก", "ขัดกับการเสนอเรื่องอื่น"], "ประโยคหลังช่องเสนอทางเลือกใหม่ → How about something else?"),
 16: ("D3", 3, "That sounds much better.", ["No, I hate comedies.", "It's too scary.", "I'd rather not."], "ฟ้าบอกว่าชอบหนังตลก จึงตอบรับ", ["ขัดกับ I love comedies", "หนังตลกไม่น่ากลัว", "ขัดกับ I love comedies"], TA),
 17: ("D2", 3, "I dropped it, and now the screen won't turn on.", ["It's a new phone.", "I'd like to buy a phone.", "My phone is black."], "พนักงานถามปัญหาและตอบว่าต้องเปลี่ยนจอ ช่องจึงบอกปัญหาเรื่องจอ", ["ไม่ได้บอกปัญหา", "ลูกค้ามาซ่อม ไม่ได้มาซื้อ", "บอกสี ไม่ใช่ปัญหา"], "คำถามก่อน (What's the problem?) + คำตอบหลัง (needs a new screen) → ปัญหาเรื่องจอ"),
 18: ("D2", 4, "How much will that cost?", ["When will it be ready?", "Can I pay by card?", "Is it new?"], "พนักงานตอบราคา คำถามจึงถาม How much", ["คำตอบไม่ใช่เวลา", "คำตอบไม่ได้พูดถึงบัตร", "คำตอบไม่ใช่ Yes/No"], TQ + " (ราคา → How much)"),
 19: ("D2", 4, "How long will it take?", ["That's too cheap.", "How much is it?", "Where is your shop?"], "พนักงานตอบว่าเสร็จบ่ายพรุ่งนี้ คำถามจึงถามว่าใช้เวลานานแค่ไหน", ["ไม่มีใครบ่นว่าถูกเกินไป และคำตอบไม่เกี่ยว", "ถามราคาไปแล้ว", "ลูกค้าอยู่ที่ร้านแล้ว"], TQ + " (เวลาเสร็จ → How long)"),
 20: ("D2", 5, "Could you call me when it's ready?", ["I'll never come back.", "Can I have a refund?", "It's ready now."], "พนักงานตอบว่าจะโทรหาเมื่อเสร็จ แปลว่าลูกค้าขอให้โทรบอก", ["ขัดกับ OK", "ยังไม่ได้ซ่อม จะคืนเงินไม่ได้", "ขัดกับ ready tomorrow"], TQ),
 21: ("D2", 2, "Of course. What do you want to know?", ["I'm busy, sorry. Bye.", "Yes, I asked you.", "University is far."], "พิมตอบรับ แล้วน้องถามต่อ", ["ขัดกับที่คุยต่อ", "พิมไม่ได้เป็นคนถาม", "ไม่ได้ตอบ"], "can I ask...? → Of course"),
 22: ("D1", 4, "That's hard to say.", ["Engineering is very easy.", "I don't know architecture.", "Yes, it is."], "ประโยคหลังบอกว่าทั้งสองใช้เวลามาก จึงตอบว่าบอกยาก", ["ขัดกับ Both need a lot of time", "พิมเล่าเรื่องสถาปัตย์ต่อ แปลว่ารู้", "Which ตอบ Yes ไม่ได้"], TA),
 23: ("D2", 4, "Are you studying engineering?", ["Do you like models?", "Is architecture easy?", "When do you sleep?"], "พิมตอบ Yes, I'm in my third year of engineering", ["คำตอบไม่ได้พูดถึงโมเดล", "คำตอบไม่ได้พูดถึงสถาปัตย์", "คำตอบไม่ใช่เวลา"], TQ),
 24: ("D2", 4, "So how should I choose?", ["I don't like lab work.", "Engineering is my favourite.", "Is it expensive?"], "พิมแนะนำวิธีเลือก (Think about what you enjoy most)", ["คำตอบไม่ได้ตอบเรื่องนี้", "ถ้ารู้แล้วไม่ต้องถามวิธีเลือก", "คำตอบไม่ใช่ราคา"], TQ),
 25: ("D1", 5, "That's really helpful advice.", ["I hate drawing.", "I've already decided.", "That's not true."], "น้องขอบคุณคำแนะนำ แล้วจะไปคุยกับพ่อแม่", ["ไม่ได้ต่อกับคำแนะนำ", "ขัดกับ Let me know what you decide", "ไม่สุภาพและขัดกับที่จะไปคุยต่อ"], TA),
 26: ("D4", 3, "I'd like to make an appointment for a check-up.", ["I'd like to cancel my appointment.", "I'm a dentist.", "My teeth are fine."], "พนักงานตอบ Sure แล้วถามข้อมูลเพื่อนัด", ["ถ้ายกเลิก พนักงานจะไม่ถามว่ามาครั้งแรกไหม", "ผู้โทรเป็นคนไข้", "ไม่ได้บอกจุดประสงค์ที่โทรมา"], "บทบาท: ผู้โทรหาคลินิก → ขอนัด"),
 27: ("D1", 3, "No, it isn't.", ["Yes, it is.", "Yes, it's my first.", "I don't know."], "ประโยคหลังบอกว่าเคยมาปีที่แล้ว จึงไม่ใช่ครั้งแรก", ["ขัดกับ I came here last year", "ขัดกับ I came here last year", "เขารู้ว่าเคยมา"], TA),
 28: ("D2", 4, "When would you like to come in?", ["How old are you?", "What's wrong with your teeth?", "How much do you want to pay?"], "ผู้โทรตอบวันเสาร์ตอนเช้า คำถามจึงถามว่าอยากมาเมื่อไร", ["คำตอบไม่ใช่อายุ", "คำตอบไม่ใช่อาการ", "คำตอบไม่ใช่ราคา"], TQ),
 29: ("D1", 5, "I'm afraid 9 and 10 a.m. are already booked.", ["Saturday is perfect. See you at 9.", "We're closed on Saturdays.", "Please come on Sunday."], "พนักงานเสนอ 11 โมงแทน แปลว่าช่วงเช้าก่อนหน้าเต็ม", ["ถ้านัด 9 โมงได้ จะไม่เสนอ 11 โมง", "ขัดกับที่เสนอวันเสาร์", "ขัดกับที่เสนอวันเสาร์"], TA),
 30: ("D3", 4, "That's fine. Thank you.", ["No, I can't come on Saturday.", "Is it free?", "I'd like a different clinic."], "พนักงานตอบ Great. See you on Saturday แปลว่าตกลง", ["ขัดกับ See you on Saturday", "ไม่ได้ตอบรับเวลา", "ขัดกับที่นัดได้"], TA),
}
TC1 = ("Thailand's street food is famous around the world. In 2017, Bangkok [31] the best city for street food by an international news channel. "
       "However, in recent years, some street food areas [32] smaller. One reason is that the city has tried to keep pavements clear for people [33] walk. "
       "Many vendors [34] to move to markets or food courts. [35] this change makes streets safer, some visitors miss the lively atmosphere. "
       "Vendors also say that their [36] has dropped because fewer tourists pass by. To solve this problem, some markets now offer cheaper rent and [37] events at night. "
       "Supporters hope these ideas will help street food [38] an important part of city life.")
TC2 = ("Learning a new language as an adult is not easy, [39] it is certainly possible. Research shows that adults often learn grammar [40] than children because they can understand rules. "
       "[41], children usually develop better pronunciation. The most important factor, according to many teachers, is regular practice. "
       "Studying for ten minutes every day is more [42] than studying for two hours once a week. Language apps can help, but they work best [43] learners also speak with real people. "
       "Joining a conversation club or [44] a language partner online are good ways to do this. [45], the key is not to be afraid of making mistakes.")
TCQ = {
 31: ("P1", 4, "was named", ["named", "has named", "names"], "กรุงเทพฯ ถูกยกให้เป็น (by a news channel) และ In 2017 เป็นอดีต", ["active และขาด be", "active และใช้กับ 2017 ไม่ได้", "active ปัจจุบัน"], "มี by + ปีที่ผ่านแล้ว → was + V3"),
 32: ("T1", 4, "have become", ["become", "becomes", "becoming"], "in recent years ใช้ present perfect และ areas เป็นพหูพจน์", ["ไม่เข้ากับ in recent years", "เอกพจน์", "V-ing เป็นกริยาแท้ไม่ได้"], "in recent years → has/have + V3"),
 33: ("RC", 3, "who", ["which", "whose", "where"], "people เป็นคน และหลังช่องเป็นกริยา walk", ["ใช้กับสิ่งของ", "ต้องตามด้วยคำนาม", "ต้องตามด้วยประโยคครบ"], "คน + กริยา → who"),
 34: ("P1", 5, "have been asked", ["have asked", "asking", "asks"], "พ่อค้าแม่ค้าถูกขอให้ย้าย (ไม่ได้ขอเอง)", ["active ความหมายผิด", "V-ing เป็นกริยาแท้ไม่ได้", "เอกพจน์และ active"], "ประธานถูกขอให้ทำ + to V → be asked to"),
 35: ("K1", 4, "Although", ["Because", "Despite", "Therefore"], "ถนนปลอดภัยขึ้น แต่นักท่องเที่ยวคิดถึงบรรยากาศ ขัดกัน และหลังช่องเป็นประโยค", ["เหตุผล ความหมายผิด", "ต้องตามด้วยคำนาม", "ใช้ขึ้นต้นประโยคย่อยแบบนี้ไม่ได้"], "ขัดกัน + หลังช่องเป็นประโยค → Although"),
 36: ("V1", 5, "income", ["expenses", "rent", "customer"], "นักท่องเที่ยวน้อยลง รายได้จึงลดลง", ["รายจ่ายไม่ได้ลดเพราะนักท่องเที่ยวน้อยลง และเป็นพหูพจน์ใช้กับ has ไม่ได้", "ค่าเช่าไม่ได้ขึ้นกับนักท่องเที่ยว", "ต้องเป็นพหูพจน์และใช้ the number of"], "เหตุ (นักท่องเที่ยวน้อยลง) → ผล (รายได้ลด)"),
 37: ("G1", 4, "organise", ["organising", "organised", "organisation"], "and เชื่อมกับ offer จึงใช้รูปเดียวกัน organise", ["ไม่ขนานกับ offer", "ไม่ขนานกับ offer", "คำนาม"], "and เชื่อมกริยารูปเดียวกัน (offer ... and organise)"),
 38: ("G1", 5, "remain", ["remains", "to remaining", "remained"], "help + กรรม + V1", ["help + กรรม ตามด้วย V1 ไม่เติม s", "ผิดไวยากรณ์", "ไม่ใช่รูปหลัง help + กรรม"], "help + someone/something + V1"),
 39: ("K1", 3, "but", ["so", "because", "unless"], "ไม่ง่าย แต่ก็เป็นไปได้ ขัดกัน", ["บอกผล", "บอกเหตุผล", "= ถ้าไม่"], "not easy ↔ possible → but"),
 40: ("W1", 3, "faster", ["fast", "fastest", "more fast"], "มี than จึงใช้ขั้นกว่า faster", ["ไม่ใช่ขั้นกว่า", "ขั้นสุด", "ผิดรูป (คำสั้นเติม -er)"], "เห็น than → ขั้นกว่า"),
 41: ("K1", 4, "On the other hand", ["As a result", "For example", "In addition"], "ผู้ใหญ่เรียนไวยากรณ์เร็วกว่า แต่เด็กออกเสียงดีกว่า เป็นการเทียบอีกด้าน", ["ไม่ใช่ผลลัพธ์", "ไม่ใช่ตัวอย่าง", "ไม่ใช่การเพิ่มข้อมูลด้านเดียวกัน"], "เทียบสองกลุ่มคนละด้าน → On the other hand"),
 42: ("W1", 4, "effective", ["effect", "effectively", "effectiveness"], "is more + คำคุณศัพท์ + than", ["คำนาม", "คำวิเศษณ์", "คำนาม"], "is more ___ than → คำคุณศัพท์"),
 43: ("K5", 5, "when", ["unless", "although", "because of"], "ใช้แอปได้ผลดีที่สุดเมื่อได้พูดกับคนจริงด้วย", ["ความหมายกลับ", "ขัดแย้ง ความหมายผิด", "ต้องตามด้วยคำนาม"], "work best ___ + ประโยค (เงื่อนไข) → when"),
 44: ("G1", 4, "finding", ["find", "found", "to finding"], "Joining ... or ___ ใช้ V-ing ให้ขนานกัน", ["ไม่ขนานกับ Joining", "ไม่ขนานกับ Joining", "ผิดไวยากรณ์"], "or เชื่อมรูปเดียวกัน (Joining ... or finding)"),
 45: ("K4", 5, "Above all", ["However", "Instead", "Otherwise"], "ประโยคสุดท้ายสรุปสิ่งที่สำคัญที่สุด", ["ไม่ได้ขัดกับประโยคก่อน", "ไม่ใช่การเลือกแทน", "= ไม่อย่างนั้น"], "ประโยคสรุปสิ่งที่สำคัญที่สุด → Above all / Most importantly"),
}
RC1 = ("When people think of libraries, they often imagine quiet rooms full of old books. But many libraries in Thailand are changing. A provincial library in Khon Kaen "
       "recently opened a \"maker space\" where visitors can use 3D printers, laptops and sewing machines for free. Teenagers come after school to build robots, while older "
       "residents learn to make videos for their small businesses.\n\nThe library's director says the change was necessary. \"Ten years ago, we had about 200 visitors a day. "
       "Last year, the number fell to under 80,\" she explains. \"People can find information online, so we had to offer something the internet cannot: a place to make things together.\"\n\n"
       "Since the maker space opened, the number of daily visitors has more than doubled. The library still lends books, but it now runs workshops every weekend, "
       "and many of them are fully booked weeks in advance.")
RC2 = ("Dear applicant,\n\nCongratulations on being selected for an interview for the Bachelor of Communication Arts program. Interviews will take place on Saturday, 20 January, "
       "at the Faculty of Communication Arts, Building 3.\n\nPlease arrive at least 30 minutes before your interview time, which is shown in the attached schedule. "
       "You will be interviewed by two lecturers for about 15 minutes. Part of the interview will be in English, so be ready to introduce yourself and talk about why you want "
       "to study communication arts.\n\nBring your national ID card and your portfolio. Applicants who are more than 15 minutes late will lose their place, unless they inform the "
       "faculty office beforehand.\n\nResults will be announced on the faculty website on 5 February.\n\nAdmissions Office")
RC3 = ("Energy drinks are popular among Thai students, especially during exam periods. A single can may contain as much caffeine as two cups of coffee. While caffeine can help "
       "people feel more awake for a short time, doctors warn that too much of it can cause headaches, a fast heartbeat and trouble sleeping.\n\n"
       "A study of 1,500 high school students in Bangkok found that those who drank energy drinks more than three times a week slept about one hour less per night than those "
       "who did not. Many of them said they drank the drinks to stay awake while studying late, which then made it harder to sleep, creating a cycle.\n\n"
       "Doctors recommend that teenagers have no more than 100 milligrams of caffeine a day. Instead of energy drinks, they suggest short breaks, drinking water and getting enough sleep before exams.")
RCQ = {
 46: ("M2", "main_idea_purpose", 3, "What is the passage mainly about?", "A library that attracted more visitors by offering new activities", ["How to use a 3D printer", "Why people stopped reading books", "A new robot competition for teenagers"],
      "ทั้งบทความเล่าว่าห้องสมุดเปิดพื้นที่ทำของและคนกลับมาเพิ่มขึ้น", ["เป็นแค่อุปกรณ์หนึ่ง", "บทความไม่ได้บอกว่าคนเลิกอ่าน", "ไม่มีการแข่งขัน"], TM, ST),
 47: ("M5", "detail", 3, "Why did the library decide to change?", "It had fewer visitors than before.", ["It received money from a company.", "Teenagers asked for robots.", "Its books were too old."],
      "ผู้อำนวยการบอกว่าคนมาลดจาก 200 เหลือไม่ถึง 80 คนต่อวัน", ["ไม่ได้พูดถึง", "ไม่ได้บอกว่าวัยรุ่นขอ", "ไม่ได้บอกว่าหนังสือเก่า"], TD, ST),
 48: ("N1", "true_statement", 4, "Which statement is TRUE about the library?", "It still lends books.", ["Visitors must pay to use the machines.", "Only teenagers use the maker space.", "It has fewer visitors now than ten years ago."],
      "The library still lends books", ["ใช้ฟรี (for free)", "ผู้สูงอายุก็มาใช้", "จำนวนคนเพิ่มขึ้นกว่าเท่าตัวหลังเปิดพื้นที่ทำของ"], TN, N),
 49: ("N3", "inference", 4, "What can be inferred about the weekend workshops?", "They are popular.", ["They are only for children.", "They are expensive.", "They will stop soon."],
      "many of them are fully booked weeks in advance = เต็มล่วงหน้าหลายสัปดาห์", ["ไม่มีหลักฐาน", "ไม่มีหลักฐาน", "ไม่มีหลักฐาน"], TI, ST),
 50: ("M4", "writer_purpose", 5, "Why does the writer mention older residents?", "To show that people of different ages use the space", ["To show that they dislike technology", "To explain why visitors fell", "To advertise small businesses"],
      "ประโยคเดียวกันพูดถึงวัยรุ่นและผู้สูงอายุ เพื่อให้เห็นว่าทุกวัยใช้", ["พวกเขามาเรียนทำวิดีโอ ไม่ได้ไม่ชอบเทคโนโลยี", "สาเหตุคืออินเทอร์เน็ต", "ไม่ได้โฆษณา"], "Why mention X? → ดูว่า X อยู่คู่กับอะไรในประโยค (teenagers ... while older residents)", ST),
 51: ("M4", "main_idea_purpose", 3, "What is the main purpose of the email?", "To give applicants information about their interview", ["To announce the final results", "To invite students to apply", "To ask applicants to send a portfolio by email"],
      "ทั้งอีเมลบอกวัน สถานที่ เวลา และสิ่งที่ต้องเตรียมสำหรับสัมภาษณ์", ["ผลจะประกาศ 5 ก.พ.", "ผู้รับสมัครไปแล้ว", "ให้นำพอร์ตมาวันสัมภาษณ์"], "จุดประสงค์ของอีเมล: ย่อหน้าแรก (selected for an interview)", ST),
 52: ("M5", "detail", 3, "How long will each interview last?", "About 15 minutes", ["30 minutes", "Two hours", "All day"],
      "You will be interviewed ... for about 15 minutes", ["30 นาทีคือเวลาที่ควรมาก่อน", "ไม่มีในบทความ", "ไม่มีในบทความ"], "scan หา for + เวลา ระวังตัวเลข 30 และ 15 ที่ใช้คนละเรื่อง", ST),
 53: ("N1", "not_true", 4, "Which statement is NOT true about the interview?", "It will be entirely in English.", ["Two lecturers will ask questions.", "It will take place on a Saturday.", "Applicants should explain why they chose the program."],
      "Part of the interview will be in English = บางส่วนเท่านั้น", ["จริง: two lecturers", "จริง: Saturday, 20 January", "จริง: talk about why you want to study"], "ข้อ NOT true: หาคำที่ผิดคำเดียว (entirely ↔ Part of)", N),
 54: ("N3", "inference", 5, "What will most likely happen to an applicant who arrives 20 minutes late without telling the office?", "They will not be interviewed.", ["They will be interviewed by one lecturer.", "They will get a new date.", "They will pay a fine."],
      "สายเกิน 15 นาทีโดยไม่แจ้ง จะเสียสิทธิ์ (lose their place)", ["ไม่มีหลักฐาน", "ไม่มีหลักฐาน", "ไม่มีหลักฐาน"], TI + " โยง 20 นาทีในคำถามกับเงื่อนไข 15 นาที", ST),
 55: ("N5", "word_in_context", 4, "In paragraph 3, the word \"inform\" is closest in meaning to", "tell", ["ask", "visit", "pay"],
      "inform the faculty office = แจ้งสำนักงานคณะ", ["ขอ/ถาม", "ไปเยี่ยม", "จ่าย"], "ใส่ตัวเลือกแทนในประโยค: unless they tell the faculty office", M),
 56: ("M2", "main_idea_purpose", 3, "What is the passage mainly about?", "The effects of energy drinks on students", ["How to study for exams", "The history of coffee", "Why students like water"],
      "ทั้งบทความพูดถึงเครื่องดื่มชูกำลังกับนักเรียนและผลต่อการนอน", ["เป็นแค่คำแนะนำท้ายบทความ", "กาแฟเป็นแค่การเปรียบเทียบ", "ไม่เกี่ยว"], TM, ST),
 57: ("M5", "detail", 4, "According to the study, students who drank energy drinks more than three times a week ______", "slept less than other students", ["got higher scores", "drank more water", "felt less tired"],
      "slept about one hour less per night", ["ไม่ได้พูดถึงคะแนน", "ไม่ได้พูดถึง", "ไม่ได้พูดถึง และนอนน้อยลง"], TD, ST),
 58: ("N4", "reference", 5, "In paragraph 2, the word \"which\" in \"which then made it harder to sleep\" refers to", "drinking energy drinks to stay awake", ["studying in Bangkok", "the study of 1,500 students", "sleeping one hour less"],
      "สิ่งที่ทำให้นอนยากคือการดื่มเครื่องดื่มชูกำลังเพื่ออยู่ดึก", ["ไม่ได้ทำให้นอนยาก", "งานวิจัยไม่ได้ทำให้นอนยาก", "เป็นผล ไม่ใช่สาเหตุ"], TR + " (which หลังจุลภาคหมายถึงการกระทำในประโยคก่อนหน้า)", N),
 59: ("N2", "not_true", 4, "What is NOT mentioned as a possible effect of too much caffeine?", "Weight gain", ["Headaches", "A fast heartbeat", "Trouble sleeping"],
      "บทความพูดถึงปวดหัว หัวใจเต้นเร็ว และนอนไม่หลับ ไม่มีน้ำหนักขึ้น", ["มีในบทความ", "มีในบทความ", "มีในบทความ"], "ข้อ NOT: หาตัวเลือกในบทความทีละตัว เจอแล้วตัด", N),
 60: ("N3", "inference", 5, "What would the doctors most likely advise a student who wants to stay awake to study?", "Take short breaks and sleep enough before the exam", ["Drink two energy drinks", "Study all night before the exam", "Drink coffee instead of water"],
      "หมอแนะนำให้พักสั้น ๆ ดื่มน้ำ และนอนให้พอ", ["ขัดกับคำแนะนำ", "ขัดกับการนอนให้พอ", "ขัดกับคำแนะนำ"], TI, ST),
}
sets = []
for gid, sec, body, nums in (("SC1", "sconv", SC1, range(11, 14)), ("SC2", "sconv", SC2, range(14, 17)), ("SC3", "sconv", SC3, range(17, 21)),
                             ("LC1", "lconv", LC1, range(21, 26)), ("LC2", "lconv", LC2, range(26, 31))):
    its = []
    for n in nums:
        rule, lvl, c, w, why, wn, tr = CONV[n]
        assert f"[{n}]" in body
        its.append(item(f"{P}-{n:02d}", n, sec, "conversation_fill", rule, lvl, n, c, w, why, wn, tr, S, "blank", {"n": n}))
    sets.append({"group_id": f"{P}-{gid}", "section": sec, "passages": [{"passage_type": "dialogue", "title": "", "body": body}], "items": its})
for gid, body, nums in (("T1", TC1, range(31, 39)), ("T2", TC2, range(39, 46))):
    its = []
    for n in nums:
        rule, lvl, c, w, why, wn, tr = TCQ[n]
        assert f"[{n}]" in body
        its.append(item(f"{P}-{n:02d}", n, "tc", "text_completion", rule, lvl, n, c, w, why, wn, tr, N if rule.startswith("K") or rule == "V1" else S, "blank", {"n": n}))
    sets.append({"group_id": f"{P}-{gid}", "section": "tc", "passages": [{"passage_type": "article", "title": "", "body": body}], "items": its})
for gid, ptype, body, nums in (("R1", "article", RC1, range(46, 51)), ("R2", "email", RC2, range(51, 56)), ("R3", "article", RC3, range(56, 61))):
    its = []
    for n in nums:
        rule, qtype, lvl, q, c, w, why, wn, tr, tl = RCQ[n]
        its.append(item(f"{P}-{n:02d}", n, "rc", qtype, rule, lvl, q, c, w, why, wn, tr, tl, "question", {"n": n}))
    sets.append({"group_id": f"{P}-{gid}", "section": "rc", "passages": [{"passage_type": ptype, "title": "", "body": body}], "items": its})
    print("  ", gid, len(body.split()), "words")
allq = items + [q for s in sets for q in s["items"]]
assert len(allq) == 60 and [q["n"] for q in allq] == list(range(1, 61))
report("UT-002", allq)
mock = {"set_id": P, "exam": "tcas_tgat1_english_style", "version": 1, "created": "2026-11-27",
        "note": "EZPZ original full-length mock in the TGAT1 format (mytcas blueprint 91: 60 items, 60 minutes). Used in UNI-ENG U16. Not an official TCAS paper.",
        "minutes": 60, "pass_items": None,
        "sections": [["qr", "ถาม-ตอบ"], ["sconv", "บทสนทนาสั้น"], ["lconv", "บทสนทนายาว"], ["tc", "เติมข้อความ"], ["rc", "อ่านจับใจความ"]],
        "meta": {"title": "Mock TGAT1 60 ข้อ", "bar": "Mock TGAT1 60 ข้อ 60 นาที · แนะนำ: ถาม-ตอบ 7 · บทสนทนา 18 · เติมข้อความ 15 · อ่าน 20 นาที",
                 "note": "ข้อสอบชุดนี้ EZPZ แต่งขึ้นใหม่ จำนวนข้อ เวลา และรูปแบบเท่ากับ TGAT1 การสื่อสารภาษาอังกฤษ ไม่ใช่ข้อสอบจริงและไม่ได้มาจาก ทปอ.",
                 "error_note": "จำนวนข้อและเวลาเท่าข้อสอบจริง แต่ข้อสอบจริงแต่ละปียากไม่เท่ากัน ใช้ดูระดับและส่วนที่ต้องทวน ไม่ใช่การทำนายคะแนนจริง",
                 "scale": 100, "national_mean": 40.17, "mean_year": "2569",
                 "lessons": {"qr": "U02", "sconv": "U03", "lconv": "U03", "tc": "U04, U05", "rc": "U07, U08"},
                 "goal": "สอบเข้ามหาวิทยาลัย (TGAT / A-Level)", "src": "u16-mock"},
        "items": items, "sets": sets}
(ROOT / "items" / "uni" / "UT-002.json").write_text(json.dumps(mock, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("wrote UT-002")
