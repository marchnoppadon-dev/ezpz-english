"""AB-003 v3: real IELTS task types (form / note / summary completion, matching, headings, 3-option listening MC).

Reads the v2 file (scripts + passages stay; one Section 1 line adds a spelling), rewrites the items and adds a
"tasks" list per group that the player uses to lay questions out like the real paper.
Run from the project root: python -X utf8 <this file>
"""
import json
import shutil
from pathlib import Path

ROOT = Path.cwd()
F = ROOT / "items" / "abroad" / "AB-003.json"
BAK = Path(__file__).parent / "AB-003.v2.json"
if not BAK.exists():
    shutil.copy(F, BAK)
d = json.loads(BAK.read_text(encoding="utf-8"))
G = {g.get("conv_id") or g.get("talk_id") or g.get("group_id"): g for g in d["conversations"] + d["talks"] + d["sets"]}
OLD = {it["n"]: it for g in G.values() for it in g["items"]}

W1N = "ONE WORD AND/OR A NUMBER"


def base(n, qtype, **kw):
    o = OLD[n]
    it = {"item_id": o["item_id"], "section": o["section"], "question_type": qtype, "rule": None,
          "difficulty_level": o["difficulty_level"], "cefr": o["cefr"], "domain": o["domain"]}
    it.update(kw)
    it.update(status="draft", pool="course_mock", n=n)
    return it


def gap(n, qtype, question, answers, why, trick, trap=None, head=None, level=None):
    it = base(n, qtype, format="gap", question=question, answers=answers, rationale_th=why, trick_th=trick, trick_level="meaning")
    if trap:
        it["trap_th"] = trap
    if head:
        it["note_head"] = head
    if level:
        it["difficulty_level"] = level
    return it


def match(n, qtype, question, box, key, why, trick, notes=None):
    return base(n, qtype, format="match", question=question, options=box, key=key, rationale_th=why,
                distractor_notes_th=notes or {}, trick_th=trick, trick_level="narrow")


def three(n):
    """Listening MC as in the real test: 3 options. Drop the last distractor, re-letter, remap notes."""
    o = OLD[n]
    letters = list(o["options"])
    drop = [L for L in letters if L != o["key"]][-1]
    keep = [L for L in letters if L != drop]
    new = dict(zip(keep, "ABC"))
    it = {k: v for k, v in o.items()}
    it["options"] = {new[L]: o["options"][L] for L in keep}
    it["key"] = new[o["key"]]
    it["distractor_notes_th"] = {new[L]: t for L, t in o.get("distractor_notes_th", {}).items() if L in new}
    it["format"] = "mc"
    return it


def keep(n, fmt):
    it = dict(OLD[n])
    it["format"] = fmt
    return it


# ---------------- Listening ----------------
# Section 1: a form, as in most real Section 1s. The area name is spelt out so it can be a gap.
s1b = G["AB-003-S1B"]["script"]
assert s1b[0]["text"].startswith("Right, I have two families")
s1b[0]["text"] = ("Right, I have two families near Westbridge that might suit you. The first is the Harper family. "
                  "They live in Elmwood. That's E, L, M, W, O, O, D. It's about twenty-five minutes from the campus by bus.")

S1A = [
    gap(1, "form_completion", "Surname: Daniel ______", ["forsythe"],
        "เขาสะกดว่า F-O-R-S-Y-T-H-E ต้องสะกดถูกทุกตัว (สะกดผิดตัวเดียวก็ไม่ได้คะแนน)", "ชื่อที่มีการสะกดให้ฟัง จดทีละตัวอักษรทันที แล้วเช็กจำนวนตัวอักษร",
        "FORSYTH (ขาด E) เป็นการสะกดที่พบบ่อยกว่า ระวังเขียนตามความเคยชิน"),
    gap(2, "form_completion", "Date of arrival: ______ September", ["14", "14th", "fourteenth"],
        "ตอนแรกพูดว่า twelfth แล้วแก้เป็น It's the fourteenth now", "IELTS ชอบให้แก้ข้อมูล: actually, sorry → คำตอบคือข้อมูลหลังคำนี้",
        "12 เป็นวันเดิมที่เปลี่ยนไปแล้ว"),
    gap(3, "form_completion", "Length of first stay: ______ weeks", ["10", "ten"],
        "start with one term, that's about ten weeks", "ดูคำหลังช่องว่าง (weeks) แล้วฟังตัวเลขที่มากับคำนั้น",
        "a whole year คือความยาวคอร์ส ไม่ใช่ระยะเวลาอยู่กับครอบครัวช่วงแรก"),
    gap(4, "form_completion", "Maximum rent: £______ per week", ["200"],
        "I was hoping to pay no more than two hundred", "no more than = สูงสุด คำตอบคือตัวเลขหลังวลีนี้",
        "160–240 คือช่วงราคาของบริษัท และ 180 คือที่พี่สาวจ่าย"),
    gap(5, "form_completion", "Diet: does not eat ______", ["meat"],
        "I don't eat meat, but I'm happy to eat fish.", "ฟังคำปฏิเสธ (don't) ให้ดี คำที่ตามหลัง but คือสิ่งที่กินได้",
        "fish กินได้ จึงไม่ใช่คำตอบ"),
]
S1B = [
    gap(6, "form_completion", "Host family: the Harpers, who live in ______", ["elmwood"],
        "They live in Elmwood. That's E, L, M, W, O, O, D", "ชื่อสถานที่ที่สะกดให้ฟังมักเป็นคำตอบ",
        "Southgate คือย่านของครอบครัว Okafor ที่ไม่ได้เลือก"),
    gap(7, "form_completion", "Journey to campus: ______ minutes by bus", ["25", "twenty five"],
        "about twenty-five minutes from the campus by bus", "ฟังให้ตรงกับบ้านที่ถูกเลือก ไม่ใช่บ้านแรกที่ได้ยินเสมอไป",
        "40 นาทีคือบ้านครอบครัว Okafor"),
    gap(8, "form_completion", "Weekly bus pass: £______", ["18"],
        "A weekly bus pass costs eighteen pounds", "ระวังเสียง eighteen กับ eighty: เสียงเน้นท้าย (eigh-TEEN) คือ 18",
        "number nine คือสายรถเมล์ ไม่ใช่ราคา"),
    gap(9, "form_completion", "Airport pickup: one-off fee of £______", ["45"],
        "It's a one-off fee of forty-five pounds", "one-off = จ่ายครั้งเดียว ฟังตัวเลขที่ตามมา",
        "ไม่ได้รวมอยู่ในค่าเช่ารายสัปดาห์"),
    gap(10, "form_completion", "Student must bring his own ______", ["towels"],
        "You will need your own towels, though.", "คำว่า though หลังประโยคปฏิเสธ มักพาไปสู่คำตอบ",
        "bed linen / sheets มีให้แล้ว ไม่ต้องเอาไป และต้องเขียน towels เป็นพหูพจน์ตามที่ได้ยิน"),
]
G["AB-003-S1A"]["items"], G["AB-003-S1B"]["items"] = S1A, S1B
FORM1 = {"type": "gap", "from": 1, "to": 10, "title": "Greenfield Homestay Services: booking form",
         "instruction": f"Complete the form below. Write {W1N} for each answer.", "example": "Course: master's in civil engineering"}
G["AB-003-S1A"]["tasks"] = [{**FORM1, "to": 5}]
G["AB-003-S1B"]["tasks"] = [{**FORM1, "from": 6, "title": "", "example": None}]

# Section 2: 3-option MC, then matching
G["AB-003-S2A"]["items"] = [three(n) for n in range(11, 16)]
G["AB-003-S2A"]["tasks"] = [{"type": "mc", "from": 11, "to": 15, "instruction": "Choose the correct letter, A, B or C."}]
BOX2 = {"A": "has a different date from the one in the welcome pack", "B": "cannot be used at the moment",
        "C": "costs less for students who join early", "D": "stays open later during the exam period",
        "E": "runs sessions to help with job applications", "F": "does not need to be paid back",
        "G": "can be booked online"}
S2B = [
    match(16, "matching", "the sports centre membership", BOX2, "C", "a full-year membership costs ninety pounds, but if you join before the end of October, it's only sixty",
          "จดคีย์เวิร์ดของแต่ละตัวเลือกก่อนฟัง: join before ... only sixty = ถูกลงถ้าสมัครเร็ว", {"G": "ไม่ได้พูดถึงการจองออนไลน์"}),
    match(17, "matching", "the swimming pool", BOX2, "B", "the swimming pool is closed for repairs until the middle of November",
          "closed for repairs = cannot be used at the moment (คำในตัวเลือกจะถูกพูดด้วยคำอื่นเสมอ)"),
    match(18, "matching", "the Societies Fair", BOX2, "A", "next Thursday ... not on Tuesday, as it says in your welcome pack",
          "ประโยค not ..., as it says in ... บอกว่าข้อมูลที่พิมพ์ไว้ผิด"),
    match(19, "matching", "the Careers Office", BOX2, "E", "The Careers Office runs a jobs board ... CV workshops",
          "CV workshop = sessions to help with job applications", {"D": "ห้องสมุดคือที่เปิดดึกช่วงสอบ ไม่ใช่ Careers Office"}),
    match(20, "matching", "the hardship fund", BOX2, "F", "You don't have to pay this money back",
          "don't have to pay back = does not need to be paid back", {"G": "ไม่ได้บอกว่าสมัครออนไลน์ แค่บอกว่าผ่านทีม Student Money Advice"}),
]
G["AB-003-S2B"]["items"] = S2B
G["AB-003-S2B"]["tasks"] = [{"type": "match", "from": 16, "to": 20, "title": "Information",
                             "instruction": "What information does the speaker give about each of the following? Choose FIVE answers from the box and write the correct letter, A–G, next to Questions 16–20.",
                             "box": BOX2}]

# Section 3: 3-option MC, then matching
G["AB-003-S3A"]["items"] = [three(n) for n in range(21, 26)]
G["AB-003-S3A"]["tasks"] = [{"type": "mc", "from": 21, "to": 25, "instruction": "Choose the correct letter, A, B or C."}]
BOX3 = {"A": "should not include any people", "B": "should be shown in a particular type of chart",
        "C": "should be kept to a limited number", "D": "should be practised more than once",
        "E": "should be presented as a topic for future research", "F": "is not necessary",
        "G": "should be aimed at the city council"}
S3B = [
    match(26, "matching", "the photographs", BOX3, "A", "use photos of the plants and the spaces, without people",
          "without people = should not include any people"),
    match(27, "matching", "the interview results", BOX3, "B", "You'll also need a chart for your interview results. A bar chart would be clearer",
          "ผลสัมภาษณ์ → bar chart = a particular type of chart"),
    match(28, "matching", "the slides", BOX3, "C", "keep the slides simple. I'd say no more than twelve in total",
          "no more than twelve = a limited number"),
    match(29, "matching", "the timing", BOX3, "D", "Most groups go over time, so practise with a timer at least twice",
          "at least twice = more than once"),
    match(30, "matching", "a printed summary", BOX3, "F", "There's no need for paper handouts",
          "no need = not necessary", {"E": "future research คือเรื่องข้อเสนอว่าหมอควรแนะนำให้ทำสวน ไม่ใช่เอกสารสรุป"}),
]
G["AB-003-S3B"]["items"] = S3B
G["AB-003-S3B"]["tasks"] = [{"type": "match", "from": 26, "to": 30, "title": "Tutor's comments",
                             "instruction": "What does the tutor say about each of the following parts of the presentation? Choose FIVE answers from the box and write the correct letter, A–G, next to Questions 26–30.",
                             "box": BOX3}]

# Section 4: lecture notes, ONE WORD ONLY (the usual real Section 4)
S4A = [
    gap(31, "note_completion", "Below 1,000 metres there is no ______ at all.", ["sunlight"],
        "very little sunlight reaches the water, and below a thousand metres, there's none at all", "โน้ตเรียงตามลำดับที่ได้ยินเสมอ ฟังตัวเลขในโน้ต (1,000) เป็นจุดสังเกต",
        "light อย่างเดียวไม่ตรงความหมาย เพราะสัตว์ที่ลึกกว่านั้นยังทำแสงเองได้", head="Where it is found"),
    gap(32, "note_completion", "Luciferin reacts with ______, controlled by an enzyme.", ["oxygen"],
        "A substance called luciferin reacts with oxygen", "คำที่อยู่ในโน้ต (luciferin, enzyme) ได้ยินตรงตัว คำตอบอยู่ระหว่างสองคำนี้",
        head="How it works"),
    gap(33, "note_completion", "Called 'cold light' because very little ______ is produced.", ["heat"],
        "very little heat is produced, which is why it's sometimes called cold light", "ฟังคำว่า which is why ซึ่งเชื่อมเหตุกับผล"),
    gap(34, "note_completion", "______ light is absorbed within the first few metres.", ["red"],
        "red light is absorbed within the first few metres", "ช่องว่างต้นประโยคหน้าคำว่า light ต้องเป็นสีหรือคำคุณศัพท์",
        "blue-green คือสีที่เดินทางได้ไกลที่สุด และเกินจำนวนคำด้วย"),
    gap(35, "note_completion", "Certain squid keep ______ in special organs.", ["bacteria"],
        "certain squid, keep bacteria in special organs, and it's the bacteria that glow", "ช่องว่างหลัง keep ต้องเป็นคำนาม"),
]
S4B = [
    gap(36, "note_completion", "Food: the anglerfish has a glowing lure in front of its ______.", ["mouth"],
        "a glowing lure that hangs in front of its mouth", "in front of its ... ฟังส่วนของร่างกาย",
        "prey / smaller fish คือสิ่งที่ถูกล่อ ไม่ใช่ตำแหน่งของ lure", head="Uses of light"),
    gap(37, "note_completion", "Defence: some shrimp release glowing liquid, like an octopus releasing ______.", ["ink"],
        "rather like an octopus releasing ink", "คำว่า like ในโน้ต = rather like ในเสียง"),
    gap(38, "note_completion", "Camouflage: many fish have lights on their ______ (counter-illumination).", ["bellies", "belly"],
        "Many fish have lights on their bellies", "ช่องว่างหลัง their ต้องเป็นคำนาม ฟังส่วนของร่างกาย"),
    gap(39, "note_completion", "Medicine: a protein first taken from a ______ led to a Nobel Prize.", ["jellyfish"],
        "One of them, taken originally from a jellyfish, led to a Nobel Prize in 2008", "taken originally from = first taken from",
        "2008 เป็นปี ไม่ใช่สิ่งที่โปรตีนมาจาก", head="Why it matters"),
    gap(40, "note_completion", "Glowing trees as street lighting: still a long way from being ______.", ["practical"],
        "still a very long way from being practical", "ประโยคสุดท้ายของเลกเชอร์มักเป็นความเห็นของผู้บรรยาย ฟังจนจบ"),
]
G["AB-003-S4A"]["items"], G["AB-003-S4B"]["items"] = S4A, S4B
NOTE4 = {"type": "gap", "from": 31, "to": 40, "title": "Bioluminescence in the ocean",
         "instruction": "Complete the notes below. Write ONE WORD ONLY for each answer."}
G["AB-003-S4A"]["tasks"] = [{**NOTE4, "to": 35}]
G["AB-003-S4B"]["tasks"] = [{**NOTE4, "from": 36, "title": ""}]

# ---------------- Reading ----------------
TFNG = ("Do the following statements agree with the information given in Reading Passage {p}? Write TRUE if the statement agrees with the information, "
        "FALSE if the statement contradicts the information, NOT GIVEN if there is no information on this.")
YNNG = ("Do the following statements agree with the claims of the writer in Reading Passage {p}? Write YES if the statement agrees with the claims of the writer, "
        "NO if the statement contradicts the claims of the writer, NOT GIVEN if it is impossible to say what the writer thinks about this.")
W2 = "NO MORE THAN TWO WORDS AND/OR A NUMBER"

RD1 = [keep(n, "tfng") for n in range(41, 47)] + [
    gap(47, "note_completion", "Routes were closed as ______ offered cheap, fast alternatives.", ["budget airlines"],
        "dozens of overnight routes were closed as budget airlines offered cheap, fast alternatives", "ข้อความในโน้ตแทบตรงกับบทความ หาคำว่า cheap, fast แล้วดูคำก่อนหน้า",
        "national rail companies ไม่ได้เป็นผู้เสนอทางเลือกราคาถูก", head="Decline"),
    gap(48, "note_completion", "By 2019, Nightjet carried around ______ passengers a year.", ["1.5 million", "1,500,000", "1500000"],
        "by 2019, Nightjet was carrying around 1.5 million passengers a year", "ช่องว่างหน้า passengers ต้องเป็นจำนวน scan หาตัวเลขใกล้ปี 2019",
        head="Revival"),
    gap(49, "note_completion", "ÖBB kept early costs low by buying ______ carriages.", ["second-hand", "second hand", "secondhand"],
        "they kept their early costs low by buying second-hand carriages", "kept ... costs low ตรงกับบทความ คำตอบคือคำคุณศัพท์หน้า carriages"),
    gap(50, "note_completion", "Travellers save the cost of a ______.", ["hotel night", "hotel"],
        "saves the cost of a hotel night", "ข้อนี้อยู่ในย่อหน้าเหตุผลด้านการใช้งาน (practical reasons)"),
    gap(51, "note_completion", "A sleeping car might hold only ______ people.", ["30", "thirty"],
        "a sleeping car with beds might hold thirty people, compared with eighty in a normal seated carriage", "ระวังตัวเลขสองตัวในประโยคเดียว",
        "80 คือรถนั่งธรรมดา", head="Problems"),
    gap(52, "note_completion", "Trains that cross borders need special, more costly ______.", ["locomotives"],
        "trains that cross several borders need special, more costly locomotives", "คำว่า special, more costly ตรงกับบทความ คำตอบคือคำนามที่ตามมา"),
    gap(53, "note_completion", "Nightjet's 'mini cabins' are small private ______ for one person.", ["pods"],
        "'mini cabins', small private pods for one person", "คำในเครื่องหมายคำพูดหาง่าย ดูคำนิยามที่ตามหลัง",
        "compartment คือห้องเต็มที่ราคาแพงกว่า"),
]
G["AB-003-RD1"]["items"] = RD1
G["AB-003-RD1"]["tasks"] = [{"type": "tfng", "from": 41, "to": 46, "instruction": TFNG.format(p=1)},
                            {"type": "gap", "from": 47, "to": 53, "title": "Night trains in Europe",
                             "instruction": f"Complete the notes below. Choose {W2} from the passage for each answer."}]

HEAD = {"i": "Complaints from city residents", "ii": "Why cities trap heat", "iii": "The origin of a scientific observation",
        "iv": "Combining approaches through planning", "v": "The rising cost of air conditioning",
        "vi": "The human and environmental costs of heat", "vii": "Changing surfaces to reflect sunlight",
        "viii": "Why rural areas are getting warmer", "ix": "The benefits and drawbacks of greenery"}
HK = {54: ("B", "ii"), 55: ("C", "vi"), 56: ("D", "vii"), 57: ("E", "ix"), 58: ("F", "iv")}
heads = []
for n, (para, k) in HK.items():
    o = OLD[n]
    heads.append(match(n, "heading", f"Paragraph {para}", HEAD, k, o["rationale_th"], o.get("trick_th") or "อ่านประโยคแรกและประโยคสุดท้ายของย่อหน้า แล้วหาหัวข้อที่ครอบคลุมทั้งย่อหน้า",
                       {"i": "คำร้องเรียนเรื่องแสงจ้าเป็นแค่รายละเอียดเล็กในย่อหน้า D", "v": "แอร์ถูกพูดถึงในย่อหน้า B และ C แต่ไม่ใช่ใจความหลัก"}))
MI = [
    match(59, "matching_info", "a reference to the time of day when the temperature difference is greatest", {L: f"Paragraph {L}" for L in "ABCDEF"}, "A",
          "the difference can reach 10°C at night (ย่อหน้า A)", "หาคำบอกเวลา (night, afternoon) ทั้งบทความ"),
    match(60, "matching_info", "an example of residents objecting to a cooling measure", {L: f"Paragraph {L}" for L in "ABCDEF"}, "D",
          "some residents complained about glare from the brighter roads (ย่อหน้า D)", "objecting = complained"),
    match(61, "matching_info", "an explanation of how the shape of streets affects temperature", {L: f"Paragraph {L}" for L in "ABCDEF"}, "B",
          "Even the shape of streets matters: in narrow streets ... urban canyons (ย่อหน้า B)", "shape of streets ตรงตัว แต่บางข้อจะถูก paraphrase"),
    match(62, "matching_info", "a mention of people who cannot afford one way of keeping cool", {L: f"Paragraph {L}" for L in "ABCDEF"}, "C",
          "residents are less likely to be able to afford air conditioning (ย่อหน้า C)", "cannot afford ↔ less likely to be able to afford"),
]
SUM = [
    gap(63, "summary_completion", "Green roofs absorb rainwater, which reduces ______.", ["flooding"],
        "they absorb rainwater, which reduces flooding", "สรุปเรียงตามลำดับในบทความ (ย่อหน้า E → F)"),
    gap(64, "summary_completion", "Many older buildings would need ______ work before a green roof could be added.", ["structural"],
        "many older buildings cannot support them without structural work", "ช่องว่างหน้า work ต้องเป็นคำคุณศัพท์"),
    gap(65, "summary_completion", "Melbourne wants tree cover in public spaces to reach ______ per cent by 2040.", ["40", "forty"],
        "increase tree cover in its public spaces from 22 per cent to 40 per cent by 2040", "ระวังตัวเลขสองตัว: from 22 to 40 → เป้าหมายคือตัวหลัง",
        "22 คือตัวเลขปัจจุบัน"),
    gap(66, "summary_completion", "In Singapore, computer models show how ______ moves between buildings.", ["wind"],
        "detailed computer models that show how wind moves between buildings", "หาคำว่า computer models แล้วอ่านส่วนที่ตามมา",
        "breeze ก็มีในบทความ แต่ประโยคที่ตรงกับ moves between buildings ใช้ wind"),
]
G["AB-003-RD2"]["items"] = heads + MI + SUM
G["AB-003-RD2"]["tasks"] = [
    {"type": "match", "from": 54, "to": 58, "title": "List of Headings", "box": HEAD, "example": "Paragraph A: iii",
     "instruction": "Reading Passage 2 has six paragraphs, A–F. Choose the correct heading for paragraphs B–F from the list of headings below."},
    {"type": "match", "from": 59, "to": 62, "letters_only": True,
     "instruction": "Reading Passage 2 has six paragraphs, A–F. Which paragraph contains the following information? Write the correct letter, A–F. NB You may use any letter more than once."},
    {"type": "gap", "from": 63, "to": 66, "title": "Green roofs and city planning",
     "instruction": f"Complete the summary below. Choose {W1N} from the passage for each answer."}]

ENDS = {"A": "may hide real differences between speakers.", "B": "was confirmed by brain-imaging studies.",
        "C": "were criticised for using tasks that were too easy.", "D": "has now disappeared.",
        "E": "proved that bilingualism prevents dementia.", "F": "showed that positive findings were more likely to reach journals.",
        "G": "were mainly carried out in Montreal."}
SE = [
    match(77, "sentence_endings", "Studies that found no executive-function advantage", ENDS, "C",
          "Supporters ... responded that many of the negative studies used tasks that were too easy", "negative studies = studies that found no advantage",
          {"G": "Montreal คืองานของ Peal และ Lambert ปี 1962"}),
    match(78, "sentence_endings", "The analysis of conference presentations", ENDS, "F",
          "studies supporting a bilingual advantage were far more likely to appear later in journals", "appear later in journals = reach journals"),
    match(79, "sentence_endings", "Treating all bilinguals as a single group", ENDS, "A",
          "Studies that treat bilinguals as a single group may therefore hide real differences", "ประโยคนี้ใช้คำเกือบตรงตัว ให้ดูไวยากรณ์ให้ต่อกันด้วย"),
    match(80, "sentence_endings", "The evidence that bilingualism harms children's development", ENDS, "D",
          "has long since disappeared", "ประโยคสุดท้ายของบทความ", {"E": "บทความบอกชัดว่า did not suggest that bilingualism prevents the disease"}),
]
G["AB-003-RD3"]["items"] = [keep(n, "ynng") for n in range(67, 72)] + [keep(n, "mc") for n in range(72, 77)] + SE
G["AB-003-RD3"]["tasks"] = [{"type": "ynng", "from": 67, "to": 71, "instruction": YNNG.format(p=3)},
                            {"type": "mc", "from": 72, "to": 76, "instruction": "Choose the correct letter, A, B, C or D."},
                            {"type": "match", "from": 77, "to": 80, "title": "Endings", "box": ENDS,
                             "instruction": "Complete each sentence with the correct ending, A–G, below."}]

# ---------------- checks ----------------
allit = [it for g in G.values() for it in g["items"]]
assert sorted(it["n"] for it in allit) == list(range(1, 81))
for g in G.values():
    ns = [it["n"] for it in g["items"]]
    cov = [n for t in g["tasks"] for n in range(t["from"], t["to"] + 1)]
    assert ns == cov, (ns, cov)
    for it in g["items"]:
        if it["format"] == "gap":
            assert "______" in it["question"] and it["answers"]
        else:
            assert it["key"] in it["options"], it["n"]
# every listening gap answer must be heard; every reading gap answer must be in the passage
def text_of(g):
    if "passages" in g:
        return " ".join(p["body"] for p in g["passages"]).lower()
    return " ".join(t["text"] if isinstance(t, dict) else t for t in g["script"]).lower().replace("-", " ")
for g in G.values():
    src = text_of(g)
    for it in g["items"]:
        if it["format"] == "gap" and it["n"] not in (2, 4, 7, 8, 9):  # numbers spoken as words
            assert any(a.replace("-", " ") in src.replace("-", " ") for a in it["answers"]), (it["n"], it["answers"])

kinds = {}
for it in allit:
    kinds[it["format"]] = kinds.get(it["format"], 0) + 1
d["version"] = 3
d["note"] = ("EZPZ Full Mock for A12 (ไปเรียนต่อ): IELTS Academic style Listening + Reading with the real task types "
             "(form, note and summary completion, matching, headings, TRUE/FALSE/NOT GIVEN, YES/NO/NOT GIVEN, sentence endings, multiple choice). "
             "Written by EZPZ; not real IELTS material and not an official band score. Version 3 (2026-11-30): gap-fill and matching tasks added.")
F.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("written", kinds)
