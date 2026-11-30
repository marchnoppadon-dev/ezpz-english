"""KRU-ENG K05-K08: vocabulary & pragmatics, phonetics & linguistics, teaching methods, assessment & curriculum."""
from kr_common import write_lesson, sentence_set, MINI8, PRAC

V, C, LG, T = "vocabulary", "conversation", "linguistics", "teaching"

# ---------------------------------------------------------------- K05
K05_RULES = {
    "CO1": "กริยา + คำนามที่ใช้คู่กันในงานการศึกษา: conduct research/a survey · raise awareness · meet the needs · set goals · assign homework",
    "CO2": "คำ + บุพบทคงที่: responsible for · aware of · impact on · emphasis on · in charge of · interested in",
    "CO3": "phrasal verbs ในโรงเรียน: hand in (ส่งงาน) · hand out (แจก) · catch up with (ตามให้ทัน) · carry out (ดำเนินการ) · put off (เลื่อน)",
    "CO4": "ศัพท์การศึกษา: curriculum · rubric · mentor · literacy · numeracy · plagiarism · assessment",
    "PR1": "ตอบสนองให้ตรงหน้าที่: ขอบคุณ → It was my pleasure · ขอโทษ → Don't worry about it · ชวน → I'd love to, but...",
    "PR2": "ความสุภาพ: Could you possibly...? · I'm afraid... · I see your point, but... (ยอมรับก่อนปฏิเสธ)",
    "PR3": "ความหมายแฝง: ตอบอ้อม (I have a mountain of papers) = ปฏิเสธ · Let's just say... = มีเรื่องที่ไม่ราบรื่น",
}
K05_P = [
    ("CO1", "collocation", 5, "B1", "The researchers ______ a survey of 500 secondary school teachers.",
     ["conducted", "made", "raised", "took"], "conduct a survey / research = ทำการสำรวจ/วิจัย",
     ["make a survey ไม่ใช่ collocation ที่ใช้", "raise ใช้กับ awareness / money", "take a survey = ตอบแบบสำรวจ ไม่ใช่ผู้วิจัยทำ"],
     "survey / research / study → conduct / carry out", "meaning"),
    ("CO1", "collocation", 5, "B1", "The campaign aims to ______ awareness of online safety among students.",
     ["raise", "rise", "arise", "grow"], "raise awareness = สร้างความตระหนัก (raise มีกรรม)",
     ["rise ไม่มีกรรม", "arise ไม่มีกรรม แปลว่าเกิดขึ้น", "grow awareness ไม่ใช่ collocation มาตรฐาน"],
     "awareness → raise", "meaning"),
    ("CO1", "collocation", 6, "B2", "A good lesson should ______ the needs of learners with different abilities.",
     ["meet", "reach", "fill", "get"], "meet the needs = ตอบสนองความต้องการ",
     ["reach ใช้กับ goal / target", "fill ใช้กับ gap / form", "get the needs ไม่ใช้"],
     "needs → meet", "meaning"),
    ("CO2", "preposition", 5, "B1", "As head of department, Mr. Somsak is responsible ______ the English curriculum.",
     ["for", "of", "to", "with"], "responsible for = รับผิดชอบ",
     ["ไม่ใช้ responsible of", "responsible to + คน = ต้องรายงานต่อ ไม่ใช่สิ่งที่ดูแล", "ไม่ใช้ responsible with"],
     "responsible for · in charge of", "solve"),
    ("CO2", "preposition", 5, "B1", "Many teachers are not fully aware ______ the new assessment guidelines.",
     ["of", "on", "with", "at"], "aware of = ตระหนัก/รับรู้",
     ["ไม่ใช้ aware on", "ไม่ใช้ aware with", "ไม่ใช้ aware at"],
     "aware of · afraid of · capable of", "solve"),
    ("CO3", "phrasal_verb", 5, "B1", "All students must ______ their assignments by Friday afternoon.",
     ["hand in", "hand out", "give up", "take in"], "hand in = ส่งงาน",
     ["hand out = แจก (ครูทำ)", "give up = ยอมแพ้/เลิก", "take in = รับเข้า/เข้าใจ"],
     "นักเรียนส่งงาน → hand in · ครูแจก → hand out", "meaning"),
    ("CO3", "phrasal_verb", 6, "B2", "Students who miss classes often find it hard to ______ the rest of the class.",
     ["catch up with", "put up with", "come up with", "keep off"], "catch up with = ตามให้ทัน",
     ["put up with = อดทนต่อ", "come up with = คิดขึ้นมา", "keep off = อยู่ห่าง"],
     "miss classes → ตามให้ทัน = catch up with", "meaning"),
    ("CO4", "education_vocab", 5, "B1", "Copying someone else's work and presenting it as your own is called ______.",
     ["plagiarism", "paraphrasing", "citation", "revision"], "plagiarism = การลอกงานผู้อื่นแล้วอ้างเป็นของตน",
     ["paraphrasing = ถอดความด้วยคำของตนเอง", "citation = การอ้างอิงแหล่งที่มา", "revision = การแก้ไข/ทบทวน"],
     "copy + present as your own → plagiarism", "meaning"),
    ("CO4", "education_vocab", 6, "B2", "A ______ is a scoring guide that describes the criteria for each level of performance.",
     ["rubric", "syllabus", "transcript", "worksheet"], "rubric = เกณฑ์การให้คะแนนที่บอกระดับคุณภาพ",
     ["syllabus = เค้าโครงรายวิชา", "transcript = ใบแสดงผลการเรียน", "worksheet = ใบงาน"],
     "scoring guide + criteria → rubric", "meaning"),
    ("PR1", "response_thanks", 4, "A2", "A: Thank you so much for helping me with the lesson plan.\nB: ______",
     ["It was my pleasure.", "I hope so.", "Same to you.", "Yes, please."], "ตอบคำขอบคุณ: It was my pleasure. / You're welcome.",
     ["ใช้ตอบความหวัง", "ใช้ตอบคำอวยพร", "ใช้ตอบรับข้อเสนอ"],
     "Thank you → my pleasure / you're welcome", "solve"),
    ("PR2", "politeness", 5, "B1", "Which sentence is the most polite way to ask a colleague for help?",
     ["Could you possibly help me check these papers?", "Help me check all of these papers right now.", "You must check these papers for me today.", "Check these papers for me, won't you?"],
     "Could you possibly...? เป็นการขอร้องที่สุภาพที่สุด",
     ["เป็นคำสั่ง", "must เป็นการบังคับ", "คำสั่ง + tag ยังเป็นคำสั่ง"],
     "สุภาพ = Could / Would + possibly / mind", "narrow"),
    ("PR3", "implied_meaning", 6, "B2", "A: Are you coming to the staff party tonight?\nB: I have a mountain of exam papers to mark.\nWhat does B mean?",
     ["B probably cannot come to the party.", "B will bring exam papers to the party.", "B enjoys marking exam papers.", "B wants A to mark the papers."],
     "ตอบอ้อมว่างานเยอะ = ปฏิเสธคำชวนอย่างสุภาพ",
     ["ตีความตามตัวอักษรเกินไป", "ไม่มีข้อมูลว่าชอบ", "ไม่ได้ขอให้ช่วย"],
     "ตอบอ้อมด้วยเหตุผล = ปฏิเสธ", "narrow"),
]
K05_M = [
    ("CO1", "collocation", 5, "B1", "Teachers should ______ clear learning goals at the start of each lesson.",
     ["set", "put on", "make up", "take"], "set goals = ตั้งเป้าหมาย",
     ["put on = สวมใส่/จัดแสดง", "make up = แต่งเรื่อง/ชดเชย", "take goals ไม่ใช้"],
     "goals → set", "meaning"),
    ("CO2", "preposition", 5, "B1", "The new policy will have a strong impact ______ rural schools.",
     ["on", "to", "at", "for"], "impact on / effect on = ผลกระทบต่อ",
     ["ไม่ใช้ impact to", "ไม่ใช้ impact at", "ไม่ใช้ impact for"],
     "impact / effect / influence → on", "solve"),
    ("CO3", "phrasal_verb", 6, "B2", "To find out more about students' reading habits, the school decided to ______ a survey.",
     ["carry out", "put off", "run out of", "give away"], "carry out = ดำเนินการ",
     ["put off = เลื่อน ขัดกับ To find out", "run out of = หมด", "give away = แจกให้"],
     "survey / research → carry out", "meaning"),
    ("CO4", "education_vocab", 5, "B1", "Students who can read and write well have a high level of ______.",
     ["literacy", "accuracy", "mobility", "numeracy"], "literacy = ความสามารถในการอ่านเขียน",
     ["accuracy = ความแม่นยำ", "mobility = การเคลื่อนย้าย", "numeracy = ความสามารถด้านตัวเลข"],
     "read + write → literacy · numbers → numeracy", "meaning"),
    ("CO4", "education_vocab", 4, "B1", "An experienced teacher who guides and supports a new teacher is called a ______.",
     ["mentor", "mentee", "trainee", "candidate"], "mentor = ครูพี่เลี้ยง",
     ["mentee = ผู้ได้รับการดูแล (ตรงข้าม)", "trainee = ผู้รับการฝึก", "candidate = ผู้สมัคร"],
     "experienced + guides → mentor", "meaning"),
    ("PR1", "response_apology", 5, "B1", "A: I'm sorry I'm late. The traffic was terrible.\nB: ______ Take a seat; we're just getting ready.",
     ["Don't worry about it.", "You're welcome.", "Congratulations!", "I'm afraid so."], "ตอบคำขอโทษว่าไม่เป็นไร",
     ["ใช้ตอบคำขอบคุณ", "ใช้แสดงความยินดี", "ใช้ยืนยันเรื่องไม่ดี"],
     "Sorry → Don't worry / That's OK", "solve"),
    ("PR2", "decline_politely", 5, "B1", "Which reply politely declines an invitation?",
     ["I'd love to, but I already have plans.", "No. I don't want to go anywhere.", "Why would I ever go to that?", "Never invite me to anything again."],
     "I'd love to, but... ปฏิเสธอย่างสุภาพ",
     ["ปฏิเสธตรงเกินไป", "ประชด", "หยาบคาย"],
     "สุภาพ = แสดงความยินดีก่อน + but + เหตุผล", "narrow"),
    ("PR3", "implied_meaning", 6, "B2", "A: How did your demonstration lesson go?\nB: Let's just say I won't forget it any time soon.\nB suggests that the lesson ______.",
     ["had some memorable problems", "was completely ordinary", "has not happened yet", "was taught by someone else"],
     "Let's just say... + won't forget = มีเหตุการณ์ไม่คาดคิด (มักเป็นเรื่องไม่ราบรื่น)",
     ["ขัดกับ won't forget", "ขัดกับ How did it go (เกิดขึ้นแล้ว)", "B สอนเอง"],
     "Let's just say = พูดอ้อมเรื่องที่ไม่ดี", "narrow"),
]
K05_SHEET = """
# K05 เอกสารสรุป: คำศัพท์ collocation และ pragmatics

**หลักคิด:** ข้อคำศัพท์ภาค ข ไม่ได้ถามความหมายคำเดี่ยว แต่ถาม **คำที่ใช้คู่กัน** และ **ภาษาที่เหมาะกับสถานการณ์** จำเป็นกลุ่มจะเร็วกว่าแปลทีละคำ

## 1. Collocation ในงานการศึกษา (CO1, CO2)

| คำนาม | กริยาที่ใช้คู่ |
|---|---|
| research / a survey / a study | **conduct** / carry out |
| awareness | **raise** |
| needs / standards / requirements | **meet** |
| goals / objectives | **set** / achieve |
| feedback | **give** / provide |
| homework / tasks | **assign** |

| คำ + บุพบท | |
|---|---|
| responsible **for** · in charge **of** | aware **of** · capable **of** |
| impact / effect / emphasis **on** | interested **in** · involved **in** |

## 2. Phrasal verbs (CO3)

hand in (ส่ง) · hand out (แจก) · catch up with (ตามให้ทัน) · carry out (ดำเนินการ) · put off (เลื่อน) · come up with (คิดได้) · put up with (ทน)

## 3. ศัพท์การศึกษา (CO4)

curriculum (หลักสูตร) · syllabus (เค้าโครงรายวิชา) · rubric (เกณฑ์ให้คะแนน) · mentor / mentee · literacy / numeracy · plagiarism · scaffolding · autonomous learner

## 4. Pragmatics (PR1–PR3)

| สถานการณ์ | ตอบ |
|---|---|
| ขอบคุณ | It was my pleasure. / You're welcome. |
| ขอโทษ | Don't worry about it. / That's all right. |
| ชวน (ปฏิเสธ) | I'd love to, but... |
| Would you mind...? (อนุญาต) | Not at all. Go ahead. |
| ขอร้องสุภาพ | Could you possibly...? / Would you mind V-ing...? |
| ไม่เห็นด้วยสุภาพ | I see your point, but... / I'm not sure that... |

**ความหมายแฝง:** คนตอบอ้อม (ให้เหตุผลแทนคำว่า no) = ปฏิเสธ · Let's just say... = มีเรื่องไม่ราบรื่น

## 5. เช็กลิสต์

- [ ] จำ collocation 6 กลุ่มในตาราง
- [ ] แยก hand in / hand out ได้
- [ ] เลือกคำตอบตามหน้าที่ของประโยค (ขอบคุณ ขอโทษ ชวน)
"""
K05_VIDEO = """
# K05 วิดีโอ: "Collocation และ Pragmatics: จำเป็นกลุ่ม ตอบให้ตรงสถานการณ์" (ยาวประมาณ 9 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย การ์ดคำคู่ บทสนทนาสั้นในห้องพักครู
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 12 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "raise หรือ rise awareness? ข้อแบบนี้ไม่ต้องแปล จำคู่คำไว้ก็ตอบได้" | การ์ด raise / rise |
| 0:40–3:00 | Collocation (CO1, CO2) | 6 คู่คำนาม-กริยา และคำ + บุพบท | การ์ดคู่คำ |
| 3:00–4:20 | Phrasal verbs + ศัพท์การศึกษา (CO3, CO4) | hand in / out, catch up with, rubric, literacy | ภาพประกอบ |
| 4:20–6:40 | Pragmatics (PR1–PR3) | ตอบตามหน้าที่ของประโยค และความหมายแฝง | บทสนทนาในห้องพักครู |
| 6:40–8:30 | สาธิต 3 ข้อแบบคิดออกเสียง | ดูด้านล่าง | ตัวจับเวลา |
| 8:30–9:00 | สรุป + งานต่อไป | "ต่อไปแบบฝึก 12 ข้อ" | ปุ่ม "เริ่มแบบฝึก" |

## สคริปต์ช่วงสาธิต (6:40–8:30)

**ข้อ 1: collocation**
> *The researchers ______ a survey of 500 secondary school teachers.*

"survey คู่กับ **conducted** หรือ carry out ตัวลวง took a survey แปลว่าตอบแบบสำรวจ ไม่ใช่ผู้วิจัยทำ"

**ข้อ 2: phrasal verb**
> *Students who miss classes often find it hard to ______ the rest of the class.*

"ขาดเรียน แล้วต้อง 'ตามให้ทัน' → **catch up with** ตัวลวงทั้ง 3 ตัวมี up / off เหมือนกันแต่ความหมายคนละเรื่อง"

**ข้อ 3: ความหมายแฝง**
> *A: Are you coming to the staff party tonight? B: I have a mountain of exam papers to mark.*

"B ไม่ได้พูดว่า no แต่ให้เหตุผลแทน นี่คือการปฏิเสธอย่างสุภาพ ตอบ **B probably cannot come**"

## โน้ตการผลิต
- ทุกข้อเป็นข้อที่ EZPZ แต่งเอง
"""

# ---------------------------------------------------------------- K06
K06_RULES = {
    "PH1": "-ed: เสียงท้าย /t/ /d/ → /ɪd/ (needed, visited) · เสียงไม่ก้อง (p k f s ʃ tʃ) → /t/ · เสียงก้อง/สระ → /d/",
    "PH2": "-s/-es: เสียงท้าย s z ʃ tʃ dʒ → /ɪz/ (watches, buses) · ไม่ก้อง (p t k f θ) → /s/ · ก้อง/สระ → /z/",
    "PH3": "stress: คำนาม/คุณศัพท์ 2 พยางค์มักหนักหน้า กริยามักหนักหลัง (PREsent / preSENT) · -tion -ic -ity หนักพยางค์ก่อนหน้า",
    "PH4": "เสียง: minimal pair ต่างกัน 1 เสียงตำแหน่งเดียวกัน · th ไม่ก้อง /θ/ (think) กับ ก้อง /ð/ (this) · silent letters (k in knowledge)",
    "MO1": "หน่วยคำ: free (teach) / bound (-er, -s, un-) · inflectional (-s, -ed, -ing ไม่เปลี่ยนชนิดคำ) / derivational (-ness, un- สร้างคำใหม่)",
    "LI1": "สาขาภาษาศาสตร์: phonetics/phonology (เสียง) · morphology (หน่วยคำ) · syntax (ประโยค) · semantics (ความหมาย) · pragmatics (ความหมายในบริบท)",
}
K06_P = [
    ("PH1", "phonetics_ed", 5, "B1", "In which word is the -ed ending pronounced /t/?",
     ["laughed", "opened", "decided", "played"], "laugh ลงท้ายเสียง /f/ ไม่ก้อง → -ed อ่าน /t/",
     ["open ลงท้าย /n/ ก้อง → /d/", "decide ลงท้าย /d/ → /ɪd/", "play ลงท้ายสระ → /d/"],
     "ดูเสียงท้าย ไม่ใช่ตัวสะกด: gh ใน laugh = /f/", "solve"),
    ("PH1", "phonetics_ed", 5, "B1", "Which verb's -ed ending is pronounced /d/?",
     ["cleaned", "stopped", "wanted", "fixed"], "clean ลงท้าย /n/ ก้อง → /d/",
     ["stop ลงท้าย /p/ ไม่ก้อง → /t/", "want ลงท้าย /t/ → /ɪd/", "fix ลงท้าย /ks/ ไม่ก้อง → /t/"],
     "เสียงท้ายก้อง (m n l r สระ) → /d/", "solve"),
    ("PH2", "phonetics_s", 5, "B1", "In which word is the final -es pronounced /ɪz/?",
     ["watches", "books", "dogs", "cups"], "watch ลงท้าย /tʃ/ → /ɪz/",
     ["book ลงท้าย /k/ → /s/", "dog ลงท้าย /g/ ก้อง → /z/", "cup ลงท้าย /p/ → /s/"],
     "s z ʃ tʃ dʒ → /ɪz/", "solve"),
    ("PH2", "phonetics_s", 5, "B1", "Which plural ending is pronounced /z/?",
     ["pens", "cats", "maps", "desks"], "pen ลงท้าย /n/ ก้อง → /z/",
     ["cat ลงท้าย /t/ → /s/", "map ลงท้าย /p/ → /s/", "desk ลงท้าย /k/ → /s/"],
     "เสียงท้ายก้อง → /z/", "solve"),
    ("PH3", "word_stress", 5, "B1", "Which word is stressed on the first syllable?",
     ["teacher", "report", "decide", "prefer"], "TEA-cher หนักพยางค์แรก (คำนาม 2 พยางค์)",
     ["re-PORT หนักพยางค์หลัง", "de-CIDE หนักพยางค์หลัง (กริยา)", "pre-FER หนักพยางค์หลัง (กริยา)"],
     "คำนาม 2 พยางค์มักหนักหน้า กริยามักหนักหลัง", "narrow"),
    ("PH3", "word_stress", 6, "B2", "Where is the main stress in the word \"education\"?",
     ["on the third syllable (ed-u-CA-tion)", "on the first syllable (ED-u-ca-tion)", "on the second syllable (ed-U-ca-tion)", "on the last syllable (ed-u-ca-TION)"],
     "คำที่ลงท้าย -tion หนักพยางค์ก่อน -tion: ed-u-CA-tion",
     ["ไม่ใช่พยางค์แรก", "ไม่ใช่พยางค์ที่สอง", "-tion ไม่รับเสียงหนัก"],
     "-tion / -sion / -ic → หนักพยางค์ก่อนหน้า", "solve"),
    ("PH3", "stress_shift", 6, "B2", "In which sentence is \"present\" a verb, stressed on the second syllable?",
     ["They will present their project tomorrow.", "She gave me a lovely birthday present.", "All of the students were present today.", "At present, the school has 30 classes."],
     "will present (กริยา) อ่าน pre-SENT",
     ["คำนาม (ของขวัญ) อ่าน PRE-sent", "คุณศัพท์ (มาเรียน) อ่าน PRE-sent", "at present (ปัจจุบัน) คำนาม อ่าน PRE-sent"],
     "หาตัวที่ตามหลัง will / to → กริยา", "narrow"),
    ("PH4", "silent_letter", 5, "B1", "Which word contains a silent letter?",
     ["knowledge", "student", "lesson", "practice"], "k ใน knowledge ไม่ออกเสียง",
     ["ออกเสียงทุกตัว", "ss ออกเสียงเป็น /s/ ตัวเดียว ไม่ใช่ silent letter", "ออกเสียงทุกตัว (c = /s/)"],
     "kn- ขึ้นต้น → k ไม่ออกเสียง", "solve"),
    ("PH4", "minimal_pair", 5, "B1", "Which pair is a minimal pair?",
     ["live – leave", "live – lived", "leave – left", "lift – lifted"], "live /lɪv/ – leave /liːv/ ต่างกันแค่สระ",
     ["เพิ่มเสียง /d/ ไม่ใช่แทนที่", "ต่างกันหลายเสียง", "เพิ่มพยางค์"],
     "แทนที่ 1 เสียงตำแหน่งเดียวกัน = minimal pair", "solve"),
    ("MO1", "morphology", 6, "B2", "Which word consists of only ONE morpheme?",
     ["table", "teachers", "rewrite", "careful"], "table เป็นหน่วยคำอิสระหน่วยเดียว",
     ["teach + -er + -s = 3", "re- + write = 2", "care + -ful = 2"],
     "แยกส่วนที่มีความหมาย ถ้าแยกไม่ได้ = 1 หน่วยคำ", "solve"),
    ("MO1", "morphology", 6, "B2", "In the word \"walked\", the morpheme \"-ed\" is ______.",
     ["an inflectional morpheme", "a derivational morpheme", "a free morpheme", "the root of the word"],
     "-ed เปลี่ยนแค่กาล ไม่เปลี่ยนชนิดคำ จึงเป็น inflectional",
     ["derivational สร้างคำใหม่/เปลี่ยนชนิดคำ เช่น -ness", "-ed อยู่ลำพังไม่ได้ จึงเป็น bound", "root คือ walk"],
     "-s -ed -ing -er(เปรียบเทียบ) → inflectional", "solve"),
    ("LI1", "linguistics_terms", 5, "B1", "The study of how words combine to form sentences is called ______.",
     ["syntax", "phonology", "semantics", "morphology"], "syntax = วากยสัมพันธ์ การเรียงคำเป็นประโยค",
     ["phonology = ระบบเสียง", "semantics = ความหมาย", "morphology = การสร้างคำ"],
     "sentence → syntax · word parts → morphology", "solve"),
]
K06_M = [
    ("PH1", "phonetics_ed", 5, "B1", "The -ed ending is pronounced /ɪd/ in ______.",
     ["visited", "asked", "finished", "called"], "visit ลงท้าย /t/ → /ɪd/",
     ["ask ลงท้าย /k/ → /t/", "finish ลงท้าย /ʃ/ → /t/", "call ลงท้าย /l/ → /d/"],
     "t / d → /ɪd/", "solve"),
    ("PH2", "phonetics_s", 5, "B1", "The final -es is pronounced /ɪz/ in ______.",
     ["buses", "plays", "lamps", "rooms"], "bus ลงท้าย /s/ → /ɪz/",
     ["play ลงท้ายสระ → /z/", "lamp ลงท้าย /p/ → /s/", "room ลงท้าย /m/ → /z/"],
     "s z ʃ tʃ dʒ → /ɪz/", "solve"),
    ("PH3", "word_stress", 5, "B1", "Which of these words has its main stress on the second syllable?",
     ["arrive", "morning", "student", "window"], "a-RRIVE หนักพยางค์หลัง (กริยา)",
     ["MOR-ning หนักหน้า", "STU-dent หนักหน้า", "WIN-dow หนักหน้า"],
     "กริยา 2 พยางค์มักหนักหลัง", "narrow"),
    ("PH3", "word_stress", 7, "B2", "In \"photography\", the main stress falls on the ______ syllable.",
     ["first", "second", "third", "fourth"], "pho-TOG-ra-phy หนักพยางค์ที่สอง",
     ["PHO-to-graph หนักพยางค์แรก แต่ photography ย้ายไปพยางค์ที่สอง", "ไม่ใช่พยางค์ที่สาม", "ไม่ใช่พยางค์สุดท้าย"],
     "-graphy / -ology → หนักพยางค์ก่อน -graphy (3 พยางค์จากท้าย)", "solve", "keep", 1),
    ("PH4", "th_sound", 5, "B1", "Which word begins with the same sound as \"think\"?",
     ["three", "this", "then", "they"], "think และ three ขึ้นต้น /θ/ (ไม่ก้อง)",
     ["this ขึ้นต้น /ð/ (ก้อง)", "then ขึ้นต้น /ð/", "they ขึ้นต้น /ð/"],
     "คำศัพท์เนื้อหา (think three thank) /θ/ · คำไวยากรณ์ (this then they) /ð/", "narrow"),
    ("MO1", "morphology", 6, "B2", "How many morphemes are there in \"teachers\"?",
     ["three", "one", "two", "four"], "teach + -er + -s = 3",
     ["แยกได้มากกว่า 1", "ลืม -er หรือ -s", "นับเกิน"],
     "แยกราก + คำเติมทีละตัว", "solve"),
    ("MO1", "prefix_meaning", 5, "B1", "Which prefix means \"not\"?",
     ["im- (as in impossible)", "pre- (as in preview)", "re- (as in rewrite)", "sub- (as in subway)"], "im- / in- / un- / dis- = ไม่",
     ["pre- = ก่อน", "re- = อีกครั้ง", "sub- = ใต้"],
     "un- in- im- il- ir- dis- = ไม่", "solve"),
    ("LI1", "linguistics_terms", 6, "B2", "The branch of linguistics that studies meaning in context, such as implied meaning and politeness, is ______.",
     ["pragmatics", "phonetics", "syntax", "morphology"], "pragmatics = ความหมายตามบริบทและเจตนา",
     ["phonetics = เสียง", "syntax = โครงสร้างประโยค", "morphology = หน่วยคำ"],
     "context / implied / politeness → pragmatics", "solve"),
]
K06_SHEET = """
# K06 เอกสารสรุป: สัทศาสตร์ เสียงวิทยา และหน่วยคำ

**หลักคิด:** หมวดนี้เป็น "คะแนนฟรี" เพราะกฎมีน้อยและตายตัว จำ 6 กฎในหน้านี้ก็ตอบได้เกือบทุกข้อ

## 1. -ed (PH1) และ -s/-es (PH2)

| เสียงท้ายของคำ | -ed | -s / -es |
|---|---|---|
| /t/ /d/ | **/ɪd/** needed, visited | – |
| s z ʃ tʃ dʒ | – | **/ɪz/** buses, watches, judges |
| ไม่ก้องอื่น (p k f s ʃ tʃ θ) | **/t/** stopped, laughed | **/s/** cups, books |
| ก้อง / สระ | **/d/** played, cleaned | **/z/** pens, plays |

**ระวัง:** ดู **เสียง** ไม่ใช่ตัวสะกด laugh ลงท้าย /f/, fix ลงท้าย /ks/

## 2. Stress (PH3)

- 2 พยางค์: คำนาม/คุณศัพท์มักหนัก**หน้า** (TEAcher, PREsent) · กริยามักหนัก**หลัง** (deCIDE, preSENT)
- -tion, -sion, -ic, -ity: หนักพยางค์**ก่อนหน้า** (eduCAtion, scienTIfic, uniVERsity)
- -graphy, -ology: หนักพยางค์ที่ 3 จากท้าย (phoTOgraphy, biOlogy)

## 3. เสียงและ minimal pairs (PH4)

- minimal pair = ต่างกัน **1 เสียง ตำแหน่งเดียวกัน**: ship–sheep, live–leave, light–right
- ไม่ใช่ minimal pair: sing–sings (เพิ่มเสียง), lift–lifted (เพิ่มพยางค์)
- th: /θ/ think, three · /ð/ this, they, then
- silent letters: **k**nowledge, **w**rite, i**s**land, ta**l**k

## 4. หน่วยคำ (MO1)

| ประเภท | ตัวอย่าง |
|---|---|
| free (อยู่ลำพังได้) | teach, table, happy |
| bound (อยู่ลำพังไม่ได้) | un-, re-, -er, -s, -ness |
| inflectional (ไม่เปลี่ยนชนิดคำ) | -s, -ed, -ing, -er/-est (เปรียบเทียบ) |
| derivational (สร้างคำใหม่) | -ness, -ful, -er (ผู้ทำ), un-, re- |

## 5. สาขาภาษาศาสตร์ (LI1)

phonetics / phonology (เสียง) · morphology (การสร้างคำ) · syntax (ประโยค) · semantics (ความหมาย) · pragmatics (ความหมายในบริบท)

## 6. เช็กลิสต์

- [ ] ตอบ -ed / -s ได้จากเสียงท้าย
- [ ] รู้กฎ stress ของ -tion และคำนาม/กริยา 2 พยางค์
- [ ] นับหน่วยคำได้ และแยก inflectional / derivational
"""
K06_VIDEO = """
# K06 วิดีโอ: "สัทศาสตร์ภาค ข: 6 กฎที่เก็บคะแนนฟรี" (ยาวประมาณ 9 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย ออกเสียงตัวอย่างช้า ๆ วางมือที่คอเพื่อเช็กเสียงก้อง
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 12 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "ข้อสัทศาสตร์มีกฎตายตัว เรียน 9 นาทีนี้ได้คะแนนคืนทุกปี" | คำ needed / walked / played |
| 0:40–2:40 | -ed และ -s (PH1, PH2) | วางมือที่คอ เสียงสั่น = ก้อง ตาราง 4 แถว | ตาราง + มือที่คอ |
| 2:40–4:30 | Stress (PH3) | คำนาม/กริยา 2 พยางค์, -tion, -graphy | คำ present 2 แบบ |
| 4:30–5:40 | Minimal pairs และ th (PH4) | แทนที่ 1 เสียง vs เพิ่มเสียง, /θ/ vs /ð/ | การ์ดคู่คำ |
| 5:40–6:50 | หน่วยคำและสาขาภาษาศาสตร์ (MO1, LI1) | นับหน่วยคำ, inflectional vs derivational, 5 สาขา | แผนภาพแยกคำ |
| 6:50–8:30 | สาธิต 3 ข้อแบบคิดออกเสียง | ดูด้านล่าง | ตัวจับเวลา |
| 8:30–9:00 | สรุป + งานต่อไป | "ต่อไปแบบฝึก 12 ข้อ" | ปุ่ม "เริ่มแบบฝึก" |

## สคริปต์ช่วงสาธิต (6:50–8:30)

**ข้อ 1: -ed /t/**
> *In which word is the -ed ending pronounced /t/?* laughed / opened / decided / played

"laugh สะกดด้วย gh แต่**เสียง**ท้ายคือ /f/ ไม่ก้อง → **laughed** อ่าน /t/"

**ข้อ 2: stress -tion**
> *Where is the main stress in the word "education"?*

"-tion ดึงเสียงหนักไปไว้พยางค์ก่อนหน้า ed-u-**CA**-tion"

**ข้อ 3: หน่วยคำ**
> *Which word consists of only ONE morpheme?* table / teachers / rewrite / careful

"แยกไม่ได้เลยคือ **table** ตัวอื่นแยกได้ teach-er-s, re-write, care-ful"

## โน้ตการผลิต
- ทุกข้อเป็นข้อที่ EZPZ แต่งเอง สัญลักษณ์เสียงใช้ IPA แบบที่ใช้ในพจนานุกรม Cambridge/Oxford
"""

# ---------------------------------------------------------------- K07
K07_RULES = {
    "TM1": "Grammar-Translation: แปล ท่องกฎไวยากรณ์ เน้นอ่าน-เขียน ใช้ภาษาแม่อธิบาย",
    "TM2": "Direct Method: ใช้แต่ภาษาเป้าหมาย สอนคำศัพท์ด้วยภาพ/ท่าทาง ไวยากรณ์แบบอุปนัย (ให้เด็กสรุปเอง)",
    "TM3": "Audio-Lingual: drill (repetition, substitution) การสร้างนิสัย พฤติกรรมนิยม (behaviourism) ป้องกันข้อผิดพลาด",
    "TM4": "แนวมนุษยนิยม: TPR (คำสั่ง + ท่าทาง, Asher) · Silent Way (ครูพูดน้อย, แท่งสี, Gattegno) · Suggestopedia (ดนตรี บรรยากาศผ่อนคลาย, Lozanov) · CLL (ครูเป็น counsellor)",
    "TM5": "CLT: communicative competence, information gap, เน้น fluency และงานที่มีความหมาย",
    "TM6": "TBLT: งานที่มีเป้าหมาย (task) ก่อน แล้วค่อยเน้นรูปภาษา · Willis: pre-task → task cycle → language focus",
    "TM7": "CLIL: สอนเนื้อหาวิชาผ่านภาษาอังกฤษ · Lexical Approach: ภาษาประกอบด้วย chunks (collocation วลี)",
    "TM8": "ทฤษฎี: Krashen i+1 และ affective filter · Vygotsky ZPD และ scaffolding",
}
K07_P = [
    ("TM1", "method_gtm", 5, "B1", "Which method focuses on translating texts and memorising grammar rules, with little attention to speaking?",
     ["the Grammar-Translation Method", "the Direct Method", "Communicative Language Teaching", "Total Physical Response"],
     "GTM = แปล + กฎไวยากรณ์ เน้นอ่านเขียน",
     ["Direct Method ห้ามแปล เน้นพูด", "CLT เน้นการสื่อสาร", "TPR ใช้คำสั่งและท่าทาง"],
     "translate + rules → GTM", "solve"),
    ("TM2", "method_direct", 5, "B1", "In the Direct Method, ______.",
     ["teachers use only the target language in class", "students translate every sentence into Thai", "grammar rules are explained before any practice", "students mainly read and write, not speak"],
     "Direct Method ใช้ภาษาเป้าหมายอย่างเดียว",
     ["การแปลเป็นลักษณะของ GTM", "อธิบายกฎก่อนเป็นแบบนิรนัยของ GTM", "Direct Method เน้นพูดฟัง"],
     "Direct = no L1", "solve"),
    ("TM3", "method_alm", 5, "B1", "Repetition drills, substitution drills and the idea that language learning is habit formation are features of ______.",
     ["the Audio-Lingual Method", "the Silent Way", "Suggestopedia", "Task-Based Language Teaching"],
     "ALM ใช้ drill และมองว่าการเรียนภาษาคือการสร้างนิสัย",
     ["Silent Way ครูพูดน้อย ใช้แท่งสี", "Suggestopedia ใช้ดนตรีและการผ่อนคลาย", "TBLT ใช้ task ที่มีความหมาย"],
     "drill + habit → ALM", "solve"),
    ("TM3", "theory_alm", 6, "B2", "The Audio-Lingual Method is based on which learning theory?",
     ["behaviourism", "constructivism", "cognitivism", "humanism"], "ALM มาจากพฤติกรรมนิยม (stimulus–response–reinforcement)",
     ["constructivism เน้นผู้เรียนสร้างความรู้เอง", "cognitivism เน้นกระบวนการคิด", "humanism เน้นอารมณ์และความรู้สึก"],
     "ALM ↔ behaviourism (Skinner)", "solve"),
    ("TM4", "method_silent_way", 6, "B2", "In the Silent Way, teachers often use ______ to help learners produce language.",
     ["coloured rods and charts", "relaxing background music", "physical commands and actions", "authentic newspaper articles"],
     "Silent Way (Gattegno) ใช้แท่งสี (Cuisenaire rods) และแผนภูมิ ครูพูดน้อย",
     ["ดนตรีเป็นของ Suggestopedia", "คำสั่ง + ท่าทางเป็นของ TPR", "สื่อจริงเป็นลักษณะของ CLT"],
     "rods → Silent Way · music → Suggestopedia", "solve"),
    ("TM4", "method_suggestopedia", 5, "B1", "Which method uses music, comfortable chairs and a relaxed atmosphere to lower learners' anxiety?",
     ["Suggestopedia", "Grammar-Translation", "the Audio-Lingual Method", "the Direct Method"],
     "Suggestopedia (Lozanov) ใช้ดนตรีและบรรยากาศผ่อนคลาย",
     ["GTM ไม่สนใจบรรยากาศ", "ALM เน้น drill", "Direct Method เน้นใช้ภาษาเป้าหมาย"],
     "music + relaxed → Suggestopedia", "solve"),
    ("TM5", "method_clt", 5, "B1", "The main goal of CLT is to develop learners' ______.",
     ["communicative competence", "perfect native-like pronunciation", "knowledge of grammar rules", "skills in literary translation"],
     "เป้าหมายของ CLT คือ communicative competence (ใช้ภาษาได้เหมาะกับสถานการณ์)",
     ["CLT ไม่ได้มุ่งการออกเสียงเหมือนเจ้าของภาษา", "การรู้กฎอย่างเดียวไม่ใช่เป้าหมาย", "การแปลเป็นเป้าหมายของ GTM"],
     "CLT → communicative competence (Hymes)", "solve"),
    ("TM6", "method_tblt", 6, "B2", "In Task-Based Language Teaching, the focus on language forms usually comes ______.",
     ["after learners complete the task", "before learners see the task", "only in the final written test", "as a long grammar lecture first"],
     "TBLT ให้ทำ task ก่อน แล้วค่อยเน้นรูปภาษา (language focus) ตอนท้าย",
     ["สอนรูปภาษาก่อนเป็นลักษณะของ PPP", "ไม่ได้รอแค่ตอนสอบ", "การบรรยายไวยากรณ์ก่อนไม่ใช่ TBLT"],
     "TBLT: task ก่อน form ทีหลัง · PPP: form ก่อน", "solve"),
    ("TM6", "task_example", 6, "B2", "Which is an example of a \"task\" in TBLT?",
     ["Students plan a class trip within a fixed budget.", "Students repeat a dialogue after the teacher.", "Students underline all the verbs in a text.", "Students copy grammar rules from the board."],
     "task มีเป้าหมายและผลลัพธ์ที่ไม่ใช่ภาษา (วางแผนทริปให้ได้ในงบ)",
     ["การพูดตามเป็น drill", "การขีดเส้นใต้เป็นแบบฝึกรูปภาษา", "การคัดกฎไม่ใช่ task"],
     "task = มีเป้าหมาย/ผลลัพธ์จริง", "narrow"),
    ("TM7", "method_clil", 5, "B1", "Teaching science through English so that students learn both the subject and the language is called ______.",
     ["CLIL", "ALM", "GTM", "TPR"], "CLIL = Content and Language Integrated Learning",
     ["ALM เน้น drill", "GTM เน้นแปล", "TPR ใช้คำสั่งและท่าทาง"],
     "เนื้อหาวิชา + ภาษา → CLIL", "solve"),
    ("TM8", "krashen_input", 6, "B2", "According to Krashen, learners acquire language best when input is ______.",
     ["slightly above their current level (i+1)", "far above their current level", "exactly at their current level", "only given in written form"],
     "Krashen: comprehensible input ระดับ i+1 คือยากกว่าระดับปัจจุบันเล็กน้อย",
     ["ยากเกินไปจะไม่เข้าใจ", "ระดับเท่าเดิมไม่ช่วยให้พัฒนา", "ไม่ได้จำกัดเฉพาะการเขียน"],
     "Krashen → i+1", "solve"),
    ("TM8", "vygotsky_zpd", 6, "B2", "Vygotsky's \"Zone of Proximal Development\" refers to ______.",
     ["what a learner can do with help but not yet alone", "what a learner can already do without any help", "what a learner will never be able to do", "the part of the classroom used for group work"],
     "ZPD = ช่วงที่ผู้เรียนทำได้เมื่อมีคนช่วย (ที่มาของ scaffolding)",
     ["ทำได้เองแล้วอยู่นอก ZPD", "ZPD คือสิ่งที่ทำได้เมื่อมีคนช่วย", "ไม่ใช่พื้นที่ทางกายภาพ"],
     "ZPD = with help, not yet alone", "solve"),
]
K07_M = [
    ("TM1", "method_gtm", 5, "B1", "A teacher asks students to translate a passage from English into Thai and then explains the rules in Thai. This reflects ______.",
     ["the Grammar-Translation Method", "the Direct Method", "the Natural Approach", "Community Language Learning"],
     "แปล + อธิบายไวยากรณ์ด้วยภาษาแม่ = GTM",
     ["Direct Method ไม่ใช้ภาษาแม่", "Natural Approach เน้น input ไม่เน้นกฎ", "CLL เน้นความสัมพันธ์ครู-ผู้เรียนแบบ counselling"],
     "translate + explain in L1 → GTM", "solve"),
    ("TM3", "drill_type", 5, "B1", "Teacher: \"I go to school.\" (cue: She) Student: \"She goes to school.\"\nThis activity is a ______.",
     ["substitution drill", "role play", "information gap", "jigsaw reading"],
     "เปลี่ยนคำตามคำใบ้ในโครงประโยคเดิม = substitution drill (ALM)",
     ["role play ผู้เรียนแสดงบทบาทอย่างอิสระ", "information gap ต้องแลกข้อมูลที่อีกฝ่ายไม่มี", "jigsaw reading แบ่งกันอ่านคนละส่วน"],
     "เปลี่ยนคำในประโยคแม่แบบ → substitution drill", "solve"),
    ("TM4", "method_cll", 6, "B2", "In Community Language Learning, the teacher acts mainly as a ______.",
     ["counsellor", "drill leader", "lecturer", "examiner"], "CLL (Curran) ครูเป็นผู้ให้คำปรึกษา (counsellor)",
     ["drill leader เป็นบทบาทใน ALM", "lecturer เป็นบทบาทใน GTM", "ไม่ได้เน้นการสอบ"],
     "CLL → counsellor", "solve"),
    ("TM5", "fluency_accuracy", 5, "B1", "Which activity focuses on fluency rather than accuracy?",
     ["a free discussion about weekend plans", "a dictation of ten sentences", "a drill of past-tense verb forms", "a test of spelling rules"],
     "การพูดคุยอิสระเน้นความคล่อง (fluency)",
     ["dictation เน้นความถูกต้อง", "drill เน้นความถูกต้อง", "ทดสอบการสะกดเน้นความถูกต้อง"],
     "free / discussion → fluency · drill / test → accuracy", "narrow"),
    ("TM6", "willis_cycle", 7, "B2", "The three stages of Willis's TBLT framework are ______.",
     ["pre-task, task cycle, language focus", "presentation, practice, production", "warm-up, drill, final test", "input, output, error correction"],
     "Willis (1996): pre-task → task cycle (task, planning, report) → language focus",
     ["เป็นขั้นของ PPP", "ไม่ใช่กรอบของ Willis", "ไม่ใช่กรอบของ Willis"],
     "Willis → pre-task / task cycle / language focus", "solve"),
    ("TM8", "affective_filter", 6, "B2", "Krashen's \"affective filter\" hypothesis suggests that learners learn better when they ______.",
     ["feel relaxed and confident", "are corrected on every error", "memorise long word lists", "study grammar before speaking"],
     "affective filter ต่ำ (ไม่กังวล มั่นใจ) ทำให้รับ input ได้ดี",
     ["การแก้ทุกจุดเพิ่มความกังวล", "ไม่เกี่ยวกับ affective filter", "ไม่เกี่ยวกับ affective filter"],
     "affective = อารมณ์ → ผ่อนคลาย มั่นใจ", "solve"),
    ("TM2", "method_direct", 5, "B1", "A teacher explains new words with pictures and actions and never uses Thai. This is most typical of ______.",
     ["the Direct Method", "the Grammar-Translation Method", "Suggestopedia", "Community Language Learning"],
     "ภาพ + ท่าทาง + ไม่ใช้ภาษาแม่ = Direct Method",
     ["GTM ใช้ภาษาแม่และแปล", "Suggestopedia เน้นดนตรีผ่อนคลาย", "CLL ใช้ภาษาแม่ช่วยในระยะแรก"],
     "no L1 + pictures → Direct Method", "solve"),
    ("TM7", "lexical_approach", 6, "B2", "The Lexical Approach is based on the idea that language consists mainly of ______.",
     ["chunks such as collocations and fixed phrases", "individual sounds and written letters", "grammar rules and verb tables", "literary texts and famous poems"],
     "Lexical Approach (Lewis) มองภาษาเป็น chunks",
     ["เป็นมุมมองด้านสัทศาสตร์", "เป็นมุมมองแบบเน้นไวยากรณ์", "เป็นมุมมองแบบวรรณกรรม"],
     "Lexical → chunks", "solve"),
]
K07_SHEET = """
# K07 เอกสารสรุป: แนวการสอนภาษา

**หลักคิด:** ข้อวิธีสอนเกือบทุกข้อมี **คำสำคัญ 1–2 คำ** ที่ชี้ชื่อวิธี จำตาราง "คำสำคัญ → วิธี" ด้านล่างให้ได้

## 1. ตารางคำสำคัญ

| วิธี | คำสำคัญ | ผู้คิด / ทฤษฎี |
|---|---|---|
| Grammar-Translation (GTM) | translate, rules, reading/writing, L1 | – |
| Direct Method | no L1, pictures, inductive grammar | – |
| Audio-Lingual (ALM) | drills, repetition, habit formation | behaviourism (Skinner) |
| Total Physical Response (TPR) | commands + actions | Asher |
| Silent Way | teacher silent, coloured rods | Gattegno |
| Suggestopedia | music, relaxed, comfortable | Lozanov |
| Community Language Learning (CLL) | counsellor, learner security | Curran |
| CLT | communicative competence, information gap, fluency | Hymes |
| TBLT | task, outcome, pre-task → task cycle → language focus | Willis, Ellis |
| PPP | presentation → practice → production | – |
| CLIL | content + language | – |
| Lexical Approach | chunks, collocations | Lewis |

## 2. ทฤษฎีที่ออกคู่กับวิธีสอน (TM8)

- **Krashen:** comprehensible input **i+1** · affective filter (ผ่อนคลาย = เรียนได้ดี) · acquisition vs learning
- **Vygotsky:** **ZPD** = ทำได้เมื่อมีคนช่วย → ครูให้ **scaffolding** แล้วค่อย ๆ ถอน

## 3. คู่ที่ชอบออกให้เปรียบเทียบ

| เทียบ | ต่างกันที่ |
|---|---|
| PPP vs TBLT | PPP สอนรูปภาษาก่อน · TBLT ทำ task ก่อนแล้วค่อยเน้นรูปภาษา |
| fluency vs accuracy | พูดคุยอิสระ / role play vs drill / dictation |
| Direct vs GTM | ไม่ใช้ภาษาแม่ vs แปล |
| Silent Way vs Suggestopedia | แท่งสี ครูเงียบ vs ดนตรี ผ่อนคลาย |

## 4. เช็กลิสต์

- [ ] จับคู่คำสำคัญกับวิธีได้ครบ 12 วิธี
- [ ] รู้ว่า ALM มาจาก behaviourism
- [ ] อธิบาย i+1, affective filter, ZPD ได้ใน 1 ประโยค
"""
K07_VIDEO = """
# K07 วิดีโอ: "12 วิธีสอนใน 10 นาที: จำคำสำคัญแล้วตอบ" (ยาวประมาณ 10 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย คลิปห้องเรียนจำลองสั้น ๆ ของแต่ละวิธี
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 12 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "ข้อวิธีสอนไม่ต้องจำทฤษฎียาว ๆ จำคำสำคัญคำเดียวต่อวิธีพอ" | ตารางคำสำคัญ |
| 0:40–3:20 | ยุคเน้นโครงสร้าง (TM1–TM3) | GTM, Direct, ALM พร้อมคลิปห้องเรียน 10 วินาที | คลิปจำลอง |
| 3:20–5:00 | แนวมนุษยนิยม (TM4) | TPR, Silent Way, Suggestopedia, CLL | การ์ดภาพ |
| 5:00–6:40 | CLT, TBLT, PPP, CLIL, Lexical (TM5–TM7) | เปรียบเทียบ PPP กับ TBLT | แผนภาพ 2 ฝั่ง |
| 6:40–7:40 | Krashen และ Vygotsky (TM8) | i+1, affective filter, ZPD + scaffolding | บันได ZPD |
| 7:40–9:30 | สาธิต 3 ข้อแบบคิดออกเสียง | ดูด้านล่าง | ตัวจับเวลา |
| 9:30–10:00 | สรุป + งานต่อไป | "ต่อไปแบบฝึก 12 ข้อ" | ปุ่ม "เริ่มแบบฝึก" |

## สคริปต์ช่วงสาธิต (7:40–9:30)

**ข้อ 1: ALM**
> *Repetition drills, substitution drills and ... habit formation are features of ______.*

"เห็น **drills** และ **habit** = Audio-Lingual ตอบทันที"

**ข้อ 2: TBLT**
> *In TBLT, the focus on language forms usually comes ______.*

"TBLT ทำ task ก่อน แล้วค่อยดูภาษา ตอบ **after learners complete the task** ถ้าสอนรูปภาษาก่อนนั่นคือ PPP"

**ข้อ 3: ZPD**
> *Vygotsky's "Zone of Proximal Development" refers to ______.*

"ZPD = ทำได้เมื่อมีคนช่วย แต่ยังทำเองไม่ได้ ตอบ **what a learner can do with help but not yet alone**"

## โน้ตการผลิต
- ทุกข้อเป็นข้อที่ EZPZ แต่งเอง ชื่อผู้คิดอ้างตามตำราวิธีสอนมาตรฐาน (Richards & Rodgers; Larsen-Freeman)
"""

# ---------------------------------------------------------------- K08
K08_RULES = {
    "AS1": "ประเภทการประเมิน: diagnostic (หาจุดอ่อนก่อนเรียน) · placement (จัดระดับ) · formative (ระหว่างเรียน ปรับการสอน) · summative (สรุปท้ายหน่วย) · proficiency (ความสามารถทั่วไป)",
    "AS2": "คุณภาพแบบทดสอบ: validity (วัดตรงสิ่งที่ต้องการ) · reliability (คะแนนคงที่) · practicality (ทำได้จริง) · washback (ผลต่อการสอน)",
    "AS3": "norm-referenced (เทียบกับคนอื่น) / criterion-referenced (เทียบกับเกณฑ์) · rubric แบบ holistic (คะแนนรวม) / analytic (แยกด้าน) · portfolio · performance assessment",
    "AS4": "การให้ feedback ต่อข้อผิด: explicit correction · recast · elicitation · clarification request · metalinguistic feedback",
    "CU1": "หลักสูตรแกนกลาง 2551 ภาษาต่างประเทศ: 4 สาระ (สื่อสาร · วัฒนธรรม · กลุ่มสาระอื่น · ชุมชนและโลก) 8 มาตรฐาน (ต 1.1–ต 4.2)",
    "CU2": "การวางแผนการสอน: วัตถุประสงค์วัดได้ (Students will be able to + กริยาที่สังเกตได้) · backward design (เริ่มจากผลลัพธ์และการประเมิน)",
}
K08_P = [
    ("AS1", "assessment_type", 5, "B1", "A test given at the beginning of a course to find students' strengths and weaknesses is a ______ test.",
     ["diagnostic", "summative", "achievement", "proficiency"], "diagnostic = วินิจฉัยจุดแข็งจุดอ่อนก่อนเรียน",
     ["summative วัดตอนจบ", "achievement วัดสิ่งที่เรียนไปแล้ว", "proficiency วัดความสามารถทั่วไป ไม่ผูกกับรายวิชา"],
     "beginning + strengths/weaknesses → diagnostic", "solve"),
    ("AS1", "assessment_type", 5, "B1", "Quick quizzes and exit tickets used during a unit to adjust teaching are examples of ______ assessment.",
     ["formative", "summative", "placement", "proficiency"], "formative = ประเมินระหว่างเรียนเพื่อปรับการสอน",
     ["summative ประเมินตอนจบ", "placement ใช้จัดระดับ", "proficiency วัดความสามารถทั่วไป"],
     "during + adjust teaching → formative", "solve"),
    ("AS2", "validity", 5, "B1", "A test is ______ if it measures what it claims to measure.",
     ["valid", "reliable", "practical", "authentic"], "validity = วัดตรงกับสิ่งที่ต้องการวัด",
     ["reliable = คะแนนคงเส้นคงวา", "practical = ใช้งานได้จริง", "authentic = เหมือนสถานการณ์จริง"],
     "measures what it should → valid · consistent → reliable", "solve"),
    ("AS2", "reliability", 5, "B1", "If the same students take the same test twice and get very similar scores, the test is ______.",
     ["reliable", "valid", "authentic", "communicative"], "ผลคงที่เมื่อสอบซ้ำ = reliability",
     ["valid คือวัดตรงสิ่งที่ต้องการ ไม่ใช่ความคงที่", "authentic คือความเหมือนจริง", "communicative ไม่ใช่คุณภาพของแบบทดสอบ"],
     "same result again → reliable", "solve"),
    ("AS2", "washback", 6, "B2", "The effect that a test has on teaching and learning is called ______.",
     ["washback", "feedback", "validity", "scaffolding"], "washback = ผลกระทบของการสอบต่อการสอนและการเรียน",
     ["feedback คือข้อมูลย้อนกลับถึงผู้เรียน", "validity คือความตรง", "scaffolding คือการช่วยเหลือเป็นขั้น"],
     "test → effect on teaching → washback", "solve"),
    ("AS3", "norm_criterion", 6, "B2", "A test that compares each student's score with the scores of other students is ______.",
     ["norm-referenced", "criterion-referenced", "self-assessment", "portfolio-based"], "norm-referenced = เทียบกับกลุ่ม (เช่น เปอร์เซ็นไทล์)",
     ["criterion-referenced เทียบกับเกณฑ์ที่ตั้งไว้", "self-assessment ผู้เรียนประเมินตนเอง", "portfolio เก็บผลงานตามเวลา"],
     "compare with others → norm · with standard → criterion", "solve"),
    ("AS3", "rubric_type", 6, "B2", "A rubric that gives one overall score for a piece of writing is a(n) ______ rubric.",
     ["holistic", "analytic", "diagnostic", "objective"], "holistic = ให้คะแนนรวมครั้งเดียว",
     ["analytic แยกคะแนนแต่ละด้าน", "diagnostic เป็นประเภทการประเมิน ไม่ใช่ rubric", "objective ใช้กับข้อสอบปรนัย"],
     "one overall → holistic · separate areas → analytic", "solve"),
    ("AS3", "performance_assessment", 5, "B1", "Asking students to give a short presentation to show their speaking skills is an example of ______.",
     ["performance assessment", "multiple-choice testing", "a cloze test", "a true/false test"], "ให้ลงมือแสดงทักษะจริง = performance assessment",
     ["ปรนัยไม่ได้ให้พูด", "cloze test เติมคำในบทอ่าน", "ถูก/ผิดไม่ได้ให้พูด"],
     "show the skill by doing it → performance", "solve"),
    ("AS4", "feedback_elicitation", 6, "B2", "Student: \"She go to school every day.\"\nTeacher: \"She go...?\" (waits for the student to correct it)\nThis type of feedback is ______.",
     ["elicitation", "recast", "explicit correction", "translation"], "elicitation = กระตุ้นให้ผู้เรียนแก้เอง (พูดค้างไว้ให้เติม)",
     ["recast ครูพูดรูปที่ถูกให้เลย", "explicit correction ครูบอกตรง ๆ ว่าผิดและแก้", "ไม่มีการแปล"],
     "ครูพูดค้าง/ถามให้ผู้เรียนแก้เอง → elicitation", "solve"),
    ("AS4", "feedback_explicit", 5, "B1", "Teacher: \"No, not 'she go'. You need -s after 'she': she goes.\"\nThis is an example of ______.",
     ["explicit correction", "recast", "elicitation", "a clarification request"], "บอกตรง ๆ ว่าผิดและให้รูปที่ถูก = explicit correction",
     ["recast แก้แบบแฝงโดยไม่บอกว่าผิด", "elicitation ให้ผู้เรียนแก้เอง", "clarification request ขอให้พูดใหม่"],
     "No + บอกรูปที่ถูก → explicit", "solve"),
    ("CU1", "curriculum_standards", 6, "B1", "In the Basic Education Core Curriculum B.E. 2551, the foreign-language learning area has ______ standards.",
     ["eight", "four", "six", "twelve"], "4 สาระ 8 มาตรฐาน (ต 1.1–1.3, 2.1–2.2, 3.1, 4.1–4.2)",
     ["4 คือจำนวนสาระ ไม่ใช่มาตรฐาน", "ไม่ตรงกับหลักสูตร", "ไม่ตรงกับหลักสูตร"],
     "4 สาระ · 8 มาตรฐาน", "solve"),
    ("CU2", "learning_objective", 6, "B2", "Which learning objective is the most measurable?",
     ["Students will be able to describe their daily routine using five present-simple verbs.",
      "Students will understand the present simple tense very well by the end of class.",
      "Students will know a lot about daily routines in English-speaking countries.",
      "Students will really appreciate and enjoy learning English grammar in class."],
     "วัตถุประสงค์ที่ดีใช้กริยาที่สังเกตได้ (describe) และมีเกณฑ์ (five verbs)",
     ["understand วัดโดยตรงไม่ได้", "know a lot ไม่มีเกณฑ์", "appreciate / enjoy วัดไม่ได้"],
     "หากริยาที่สังเกตได้ + ตัวเลขเกณฑ์", "narrow"),
]
K08_M = [
    ("AS1", "assessment_type", 5, "B1", "A test that decides which class level a new student should join is a ______ test.",
     ["placement", "achievement", "diagnostic", "summative"], "placement = จัดระดับ/จัดชั้นเรียน",
     ["achievement วัดสิ่งที่เรียนไปแล้ว", "diagnostic หาจุดอ่อนเพื่อสอนเสริม ไม่ได้ใช้จัดชั้น", "summative วัดตอนจบหน่วย"],
     "which level/class → placement", "solve"),
    ("AS1", "summative_example", 5, "B1", "Which is an example of summative assessment?",
     ["a final exam at the end of the semester", "a quick thumbs-up check during a lesson", "a short warm-up quiz with no score", "peer comments on a first draft"],
     "การสอบปลายภาคเป็นการประเมินสรุปผล",
     ["เป็น formative", "เป็น formative", "เป็น formative"],
     "end of semester → summative", "solve"),
    ("AS2", "validity", 6, "B2", "A \"speaking test\" that only asks students to fill in grammar gaps on paper has low ______.",
     ["validity", "reliability", "practicality", "washback"], "ไม่ได้วัดการพูดจริง = ความตรง (validity) ต่ำ",
     ["ข้อสอบเติมคำมักคงที่ (reliability ไม่ต่ำ)", "ข้อสอบกระดาษทำได้ง่าย", "washback ไม่ใช่ประเด็นหลัก"],
     "วัดไม่ตรงสิ่งที่อ้าง → validity", "solve"),
    ("AS3", "portfolio", 5, "B1", "A collection of a student's work over a term, used to show progress, is a ______.",
     ["portfolio", "rubric", "syllabus", "transcript"], "portfolio = แฟ้มสะสมผลงาน",
     ["rubric คือเกณฑ์ให้คะแนน", "syllabus คือเค้าโครงรายวิชา", "transcript คือใบแสดงผลการเรียน"],
     "collection of work → portfolio", "solve"),
    ("AS3", "analytic_rubric", 6, "B2", "An analytic rubric for writing ______.",
     ["gives separate scores for areas such as content and grammar", "gives one overall score for the whole piece of writing", "compares each student with the rest of the class", "is used only for scoring multiple-choice tests"],
     "analytic rubric แยกคะแนนแต่ละด้าน",
     ["เป็น holistic", "เป็น norm-referenced", "rubric ใช้กับงานเขียน/พูด ไม่ใช่ปรนัย"],
     "analytic → แยกด้าน", "solve"),
    ("AS4", "clarification_request", 6, "B2", "After a student makes an error, the teacher says, \"Sorry? Can you say that again?\"\nThis is a(n) ______.",
     ["clarification request", "explicit correction", "recast", "metalinguistic comment"], "ขอให้พูดใหม่ = clarification request",
     ["ไม่ได้บอกว่าผิดหรือให้รูปที่ถูก", "ไม่ได้พูดรูปที่ถูกให้", "ไม่ได้อธิบายกฎ"],
     "Sorry? / Pardon? → clarification request", "solve"),
    ("CU1", "curriculum_strands", 6, "B1", "Which of the following is one of the four strands of the foreign-language area in the Thai core curriculum?",
     ["Language and Culture", "Language and Mathematics", "Language and Sports", "Language and Computer Skills"],
     "4 สาระ: ภาษาเพื่อการสื่อสาร · ภาษาและวัฒนธรรม · ภาษากับความสัมพันธ์กับกลุ่มสาระอื่น · ภาษากับความสัมพันธ์กับชุมชนและโลก",
     ["ไม่ใช่ชื่อสาระ", "ไม่ใช่ชื่อสาระ", "ไม่ใช่ชื่อสาระ"],
     "จำ 4 สาระ: สื่อสาร วัฒนธรรม กลุ่มสาระอื่น ชุมชนและโลก", "solve"),
    ("CU2", "backward_design", 6, "B2", "In backward design, teachers begin by ______.",
     ["deciding the learning outcomes and how to assess them", "choosing fun activities for the first lesson", "selecting a textbook for the whole school year", "planning the seating chart for the class"],
     "backward design (Wiggins & McTighe) เริ่มจากผลลัพธ์ที่ต้องการและหลักฐานการประเมิน แล้วค่อยวางกิจกรรม",
     ["กิจกรรมเป็นขั้นสุดท้าย", "ไม่ใช่จุดเริ่มต้นของ backward design", "ไม่เกี่ยวข้อง"],
     "backward = เริ่มจากปลายทาง (outcomes)", "solve"),
]
K08_SHEET = """
# K08 เอกสารสรุป: การวัดผล การให้ feedback และหลักสูตร

## 1. ประเภทการประเมิน (AS1)

| ประเภท | เมื่อไร / เพื่ออะไร | ตัวอย่าง |
|---|---|---|
| diagnostic | ก่อนเรียน หาจุดอ่อน | แบบวัดพื้นฐาน K01 |
| placement | จัดระดับ / จัดชั้น | สอบจัดห้อง |
| formative | ระหว่างเรียน ปรับการสอน | exit ticket, quiz สั้น |
| summative | ตอนจบหน่วย / ภาค | สอบปลายภาค |
| achievement / proficiency | สิ่งที่เรียนไป / ความสามารถทั่วไป | สอบท้ายบท / TOEIC |

## 2. คุณภาพแบบทดสอบ (AS2)

- **validity** = วัดตรงสิ่งที่ต้องการ (สอบพูดต้องให้พูด)
- **reliability** = คะแนนคงที่เมื่อสอบซ้ำ/ผู้ตรวจต่างคน
- **practicality** = ทำได้จริง (เวลา งบ คนตรวจ)
- **washback** = ผลของการสอบต่อการสอน

## 3. รูปแบบการประเมิน (AS3)

| คู่ | ต่างกัน |
|---|---|
| norm-referenced / criterion-referenced | เทียบกับคนอื่น / เทียบกับเกณฑ์ |
| holistic / analytic rubric | คะแนนรวม / แยกด้าน |
| traditional / performance / portfolio | ปรนัย / ลงมือทำจริง / แฟ้มสะสมงาน |

## 4. Feedback ต่อข้อผิด (AS4)

| ชนิด | ตัวอย่าง (นักเรียนพูด *She go*) |
|---|---|
| explicit correction | "No, you need *goes*." |
| recast | "Oh, she **goes** every day?" |
| elicitation | "She ...?" (รอให้แก้เอง) |
| clarification request | "Sorry? Can you say that again?" |
| metalinguistic | "Remember the third-person -s." |

## 5. หลักสูตรแกนกลาง 2551 และการวางแผน (CU1, CU2)

- ภาษาต่างประเทศ: **4 สาระ 8 มาตรฐาน**
  1. ภาษาเพื่อการสื่อสาร (ต 1.1–1.3)
  2. ภาษาและวัฒนธรรม (ต 2.1–2.2)
  3. ภาษากับความสัมพันธ์กับกลุ่มสาระการเรียนรู้อื่น (ต 3.1)
  4. ภาษากับความสัมพันธ์กับชุมชนและโลก (ต 4.1–4.2)
- วัตถุประสงค์ที่ดี: **Students will be able to** + กริยาที่สังเกตได้ (describe, list, write) + เกณฑ์
- **backward design:** ผลลัพธ์ → หลักฐานการประเมิน → กิจกรรม

## 6. เช็กลิสต์

- [ ] แยก diagnostic / placement / formative / summative ได้
- [ ] แยก validity กับ reliability ได้ทันที
- [ ] จำ 5 ชนิดของ feedback
- [ ] จำ 4 สาระ 8 มาตรฐาน
"""
K08_VIDEO = """
# K08 วิดีโอ: "การวัดผลและหลักสูตร: คำศัพท์ที่ออกทุกปี" (ยาวประมาณ 9 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย สถานการณ์จำลองในห้องเรียน ตารางสรุป
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 12 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "formative หรือ summative? valid หรือ reliable? ข้อแบบนี้ออกทุกปีและตอบได้ใน 5 วินาที" | การ์ดคู่คำ |
| 0:40–2:30 | ประเภทการประเมิน (AS1) | ไทม์ไลน์ก่อน-ระหว่าง-หลังเรียน | ไทม์ไลน์ |
| 2:30–4:00 | Validity, reliability, washback (AS2) | ตัวอย่างเป้ายิงธนู | ภาพเป้า |
| 4:00–5:10 | Rubric และรูปแบบการประเมิน (AS3) | holistic vs analytic, norm vs criterion | ตาราง rubric |
| 5:10–6:30 | Feedback 5 แบบ (AS4) | นักเรียนพูด She go แล้วครูตอบ 5 แบบ | คลิปจำลอง |
| 6:30–7:20 | หลักสูตร 2551 และ backward design (CU1, CU2) | 4 สาระ 8 มาตรฐาน วัตถุประสงค์ที่วัดได้ | แผนภาพ |
| 7:20–8:40 | สาธิต 3 ข้อแบบคิดออกเสียง | ดูด้านล่าง | ตัวจับเวลา |
| 8:40–9:00 | สรุป + งานต่อไป | "ต่อไปแบบฝึก 12 ข้อ" | ปุ่ม "เริ่มแบบฝึก" |

## สคริปต์ช่วงสาธิต (7:20–8:40)

**ข้อ 1: reliability**
> *If the same students take the same test twice and get very similar scores, the test is ______.*

"ได้คะแนนเหมือนเดิม = คงที่ = **reliable** ถ้าถามว่าวัดตรงสิ่งที่ต้องการไหม ถึงจะเป็น valid"

**ข้อ 2: elicitation**
> *Teacher: "She go...?" (waits for the student to correct it)*

"ครูพูดค้างไว้ให้นักเรียนแก้เอง = **elicitation** ถ้าครูพูดรูปที่ถูกให้เลยโดยไม่บอกว่าผิด นั่นคือ recast"

**ข้อ 3: วัตถุประสงค์**
> *Which learning objective is the most measurable?*

"หากริยาที่มองเห็นได้และมีตัวเลข: **describe ... using five verbs** ส่วน understand, know, appreciate วัดไม่ได้"

## โน้ตการผลิต
- ทุกข้อเป็นข้อที่ EZPZ แต่งเอง ข้อมูลหลักสูตรตามหลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน พ.ศ. 2551 (ฉบับปรับปรุง 2560) ควรตรวจกับเอกสารของ สพฐ. ก่อนเผยแพร่
"""


def main():
    write_lesson("K05", K05_RULES, K05_SHEET, K05_VIDEO,
                 sentence_set("KRU-K05-P", "K05", [V] * 9 + [C] * 3, K05_P, PRAC, 105),
                 sentence_set("KRU-K05-M", "K05", [V] * 5 + [C] * 3, K05_M, MINI8, 205))
    write_lesson("K06", K06_RULES, K06_SHEET, K06_VIDEO,
                 sentence_set("KRU-K06-P", "K06", LG, K06_P, PRAC, 106),
                 sentence_set("KRU-K06-M", "K06", LG, K06_M, MINI8, 206))
    write_lesson("K07", K07_RULES, K07_SHEET, K07_VIDEO,
                 sentence_set("KRU-K07-P", "K07", T, K07_P, PRAC, 107),
                 sentence_set("KRU-K07-M", "K07", T, K07_M, MINI8, 207))
    write_lesson("K08", K08_RULES, K08_SHEET, K08_VIDEO,
                 sentence_set("KRU-K08-P", "K08", T, K08_P, PRAC, 108),
                 sentence_set("KRU-K08-M", "K08", T, K08_M, MINI8, 208))


if __name__ == "__main__":
    main()
