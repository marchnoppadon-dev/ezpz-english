"""KR-001: free diagnostic for ครูผู้ช่วย ภาค ข วิชาเอกภาษาอังกฤษ (30 items, 40 min). Writes items/kru/KR-001.json."""
import json
from pathlib import Path

ROOT = Path(r"D:\ClaudeCode\ezpz-english")
POOL = "free_kru"

# (section, qtype, level, cefr, stem, {opts}, key, rationale, {notes}, trick, trick_level)
I = [
 ("gr", "relative_inserted_clause", 7, "C1",
  "The candidate ______ the committee believed was the most qualified withdrew her application.",
  {"A": "whom", "B": "who", "C": "which", "D": "whose"}, "B",
  "the committee believed เป็นอนุประโยคแทรก ตัดออกแล้วเหลือ ___ was the most qualified ช่องว่างเป็นประธานของ was จึงใช้ who",
  {"A": "whom เป็นกรรม แต่ช่องนี้เป็นประธานของ was", "C": "which ใช้กับสิ่งของ แต่ candidate เป็นคน", "D": "whose ต้องตามด้วยคำนาม"},
  "ตัดอนุประโยคแทรก (the committee believed) ออก แล้วดูว่าช่องว่างเป็นประธานหรือกรรม", "solve"),
 ("gr", "passive_causative", 7, "B2",
  "The students were made ______ the essay again because it was copied from the internet.",
  {"A": "rewrite", "B": "rewriting", "C": "to rewrite", "D": "rewritten"}, "C",
  "make + กรรม + V1 แต่เมื่อเป็น passive (be made) ต้องใช้ to + V1",
  {"A": "V1 เปล่าใช้กับ make แบบ active เท่านั้น", "B": "make ไม่ตามด้วย V-ing", "D": "V3 ไม่เข้ากับโครงสร้างนี้"},
  "เห็น be made / be heard / be seen → ตามด้วย to V", "solve"),
 ("gr", "conditional_3", 6, "B2",
  "If the school ______ more funding last year, it could have hired two more teachers.",
  {"A": "received", "B": "had received", "C": "has received", "D": "would receive"}, "B",
  "ผลเป็น could have + V3 (สมมติย้อนอดีต) จึงเป็น If แบบที่ 3: had + V3",
  {"A": "past simple ใช้กับ If แบบที่ 2", "C": "present perfect ไม่ใช้ใน If สมมติ", "D": "would ไม่อยู่ในประโยค If"},
  "เห็น could/would have + V3 ในผล → ช่อง If ใช้ had + V3", "solve"),
 ("gr", "agreement_neither_nor", 6, "B2",
  "Neither the principal nor the teachers ______ aware of the new policy until it was announced.",
  {"A": "was", "B": "is", "C": "has been", "D": "were"}, "D",
  "neither ... nor ผันกริยาตามประธานตัวที่อยู่ใกล้กริยา (the teachers พหูพจน์) และเหตุการณ์เป็นอดีต จึงใช้ were",
  {"A": "was ผันตาม principal ซึ่งอยู่ไกลกริยา", "B": "is เป็นปัจจุบันและเอกพจน์", "C": "has been เอกพจน์ และไม่เข้ากับ until it was announced"},
  "neither/either ... nor/or → ดูคำนามตัวที่ชิดกริยา", "solve"),
 ("gr", "inversion", 8, "C1",
  "Hardly ______ the classroom when the fire alarm went off.",
  {"A": "had she entered", "B": "she had entered", "C": "did she enter", "D": "she entered"}, "A",
  "Hardly ... when ขึ้นต้นประโยค ต้องสลับ had ไว้หน้าประธาน และใช้ past perfect คู่กับ when + past simple",
  {"B": "ไม่ได้สลับกริยาช่วยกับประธาน", "C": "สลับแล้วแต่ต้องเป็น past perfect เมื่อใช้คู่กับ when", "D": "ไม่สลับและผิดกาล"},
  "คำปฏิเสธ (Hardly, Never, Seldom, No sooner) ขึ้นต้น → กริยาช่วยมาก่อนประธาน", "solve"),
 ("gr", "subjunctive", 7, "B2",
  "It is essential that every student ______ the safety rules during the science lab.",
  {"A": "follow", "B": "follows", "C": "followed", "D": "will follow"}, "A",
  "It is essential/important that + ประธาน + V1 ไม่เติม s (subjunctive)",
  {"B": "เติม s ตามประธานเอกพจน์ แต่โครงสร้างนี้ใช้ V1 ไม่ผัน", "C": "อดีตไม่ใช้ในโครงสร้างนี้", "D": "ไม่ใช้ will หลัง essential that"},
  "essential / important / recommend / suggest + that → V1 ไม่ผัน", "solve"),
 ("gr", "relative_nondefining", 5, "B1",
  "The report, ______ was published last month, highlights the gap between urban and rural schools.",
  {"A": "that", "B": "what", "C": "who", "D": "which"}, "D",
  "มีจุลภาคคั่น (non-defining) ใช้ which แทนสิ่งของ ห้ามใช้ that",
  {"A": "that ใช้หลังจุลภาคไม่ได้", "B": "what ไม่ใช้ต่อจากคำนาม", "C": "who ใช้กับคน"},
  "มี , คั่นก่อนช่อง → which/who ไม่ใช่ that", "solve"),
 ("gr", "future_perfect_continuous", 7, "B2",
  "By the end of this semester, Ms. Kanya ______ at this school for ten years.",
  {"A": "will teach", "B": "teaches", "C": "will have been teaching", "D": "has taught"}, "C",
  "By + เวลาในอนาคต + for ระยะเวลา ใช้ future perfect (continuous): will have been teaching",
  {"A": "future simple ไม่บอกระยะเวลาที่สะสมถึงจุดนั้น", "B": "present simple ไม่เข้ากับ by the end of this semester", "D": "present perfect นับถึงปัจจุบัน ไม่ใช่ถึงอนาคต"},
  "By + อนาคต และ for + ระยะเวลา → will have (been) V", "solve"),
 ("vc", "collocation", 5, "B1",
  "Good teachers ______ feedback that is specific, timely and easy to act on.",
  {"A": "make", "B": "do", "C": "provide", "D": "take"}, "C",
  "provide/give feedback เป็นคำที่ใช้คู่กันตามธรรมชาติ",
  {"A": "make feedback ไม่ใช้", "B": "do feedback ไม่ใช้", "D": "take feedback แปลว่ารับฟัง ไม่ใช่ให้"},
  "feedback คู่กับ give / provide / receive", "meaning"),
 ("vc", "collocation", 6, "B2",
  "The new curriculum places greater ______ on critical thinking and problem solving.",
  {"A": "emphasis", "B": "attention", "C": "interest", "D": "importance"}, "A",
  "place emphasis on = ให้ความสำคัญกับ เป็นวลีคงที่",
  {"B": "ใช้ pay attention to ไม่ใช่ place attention on", "C": "interest ไม่ใช้กับ place ... on", "D": "ใช้ attach importance to"},
  "จำวลี place emphasis on / pay attention to / attach importance to", "meaning"),
 ("vc", "vocabulary_education", 6, "B2",
  "______ learners set their own goals, choose their materials and monitor their own progress.",
  {"A": "Passive", "B": "Autonomous", "C": "Dependent", "D": "Reluctant"}, "B",
  "autonomous learner = ผู้เรียนที่พึ่งตนเอง กำหนดเป้าหมายและติดตามความก้าวหน้าเอง",
  {"A": "ผู้เรียนเชิงรับ ตรงข้ามกับความหมายในประโยค", "C": "ต้องพึ่งผู้อื่น ขัดกับ set their own goals", "D": "ไม่เต็มใจ ไม่เกี่ยวกับการกำหนดเป้าหมายเอง"},
  "own goals / own progress → พึ่งตนเอง = autonomous", "meaning"),
 ("vc", "vocabulary_education", 7, "C1",
  "The lesson was carefully ______ so that students could build each skill step by step with support.",
  {"A": "scaffolded", "B": "scattered", "C": "scanned", "D": "scheduled"}, "A",
  "scaffold (ในการสอน) = ให้การช่วยเหลือเป็นขั้น ๆ แล้วค่อย ๆ ถอนออก",
  {"B": "กระจัดกระจาย ขัดกับ step by step", "C": "อ่านกวาดตา ไม่เกี่ยว", "D": "จัดตารางเวลา ไม่ได้บอกเรื่องการช่วยทีละขั้น"},
  "step by step with support → scaffolding", "meaning"),
 ("vc", "vocabulary_meaning", 7, "C1",
  "Smartphones have become ubiquitous in Thai classrooms.\nThe word \"ubiquitous\" is closest in meaning to ______.",
  {"A": "rare and unusual", "B": "found everywhere", "C": "very expensive", "D": "old-fashioned"}, "B",
  "ubiquitous = มีอยู่ทุกหนทุกแห่ง",
  {"A": "หายาก ความหมายตรงข้าม", "C": "ราคาแพง ไม่เกี่ยว", "D": "ล้าสมัย ไม่เกี่ยว"},
  "have become ... in classrooms (สมาร์ตโฟน) → พบได้ทั่วไป", "meaning"),
 ("ph", "phonetics_ed", 5, "B1",
  "In which word is the -ed ending pronounced /ɪd/?",
  {"A": "needed", "B": "walked", "C": "played", "D": "watched"}, "A",
  "-ed อ่าน /ɪd/ เมื่อคำกริยาลงท้ายด้วยเสียง /t/ หรือ /d/ เช่น need → needed",
  {"B": "ลงท้ายเสียง /k/ (ไม่ก้อง) อ่าน /t/", "C": "ลงท้ายเสียงสระ (ก้อง) อ่าน /d/", "D": "ลงท้ายเสียง /tʃ/ (ไม่ก้อง) อ่าน /t/"},
  "เสียงท้าย t/d → /ɪd/ · ไม่ก้อง → /t/ · ก้อง → /d/", "solve"),
 ("ph", "word_stress", 5, "B1",
  "Which word is stressed on the second syllable?",
  {"A": "record (noun)", "B": "photograph", "C": "begin", "D": "table"}, "C",
  "be-GIN ลงเสียงหนักพยางค์ที่สอง",
  {"A": "คำนาม REC-ord หนักพยางค์แรก (คำกริยา re-CORD จึงหนักพยางค์สอง)", "B": "PHO-to-graph หนักพยางค์แรก", "D": "TA-ble หนักพยางค์แรก"},
  "คำนาม/กริยาสองพยางค์: นามมักหนักหน้า กริยามักหนักหลัง", "narrow"),
 ("ph", "morphology", 6, "B2",
  "How many morphemes are there in the word \"unhappiness\"?",
  {"A": "two", "B": "three", "C": "four", "D": "five"}, "B",
  "un- + happy + -ness = 3 หน่วยคำ",
  {"A": "นับขาดไป 1 หน่วย (มีทั้งหน้าและท้าย)", "C": "นับพยางค์แทนหน่วยคำ", "D": "นับเกิน"},
  "แยกคำเติมหน้า + รากศัพท์ + คำเติมท้าย แล้วนับ", "solve"),
 ("ph", "minimal_pair", 6, "B2",
  "Which pair is NOT a minimal pair?",
  {"A": "ship – sheep", "B": "light – right", "C": "cat – cut", "D": "sing – sings"}, "D",
  "minimal pair ต่างกันเพียงเสียงเดียวในตำแหน่งเดียวกัน sing – sings มีเสียง /z/ เพิ่มเข้ามา ไม่ใช่การแทนที่เสียง",
  {"A": "ต่างแค่สระ /ɪ/ กับ /iː/", "B": "ต่างแค่ /l/ กับ /r/", "C": "ต่างแค่สระ /æ/ กับ /ʌ/"},
  "เช็กว่าแทนที่เสียงเดียว (minimal pair) หรือเพิ่มเสียง (ไม่ใช่)", "solve"),
 ("tm", "methodology_tpr", 5, "B1",
  "A teacher gives commands such as \"Stand up\" and \"Touch your nose\", and the students respond with actions. This method is ______.",
  {"A": "Grammar-Translation", "B": "Total Physical Response", "C": "the Audio-Lingual Method", "D": "the Silent Way"}, "B",
  "TPR (Asher) ให้ผู้เรียนตอบสนองคำสั่งด้วยการเคลื่อนไหวร่างกาย",
  {"A": "เน้นแปลและกฎไวยากรณ์", "C": "เน้นการพูดซ้ำและ drill รูปประโยค", "D": "ครูพูดน้อยที่สุด ใช้แท่งสี (Cuisenaire rods)"},
  "คำสั่ง + ท่าทาง → TPR", "solve"),
 ("tm", "methodology_ppp", 5, "B1",
  "In a PPP lesson, the stage in which students use the new language freely in a role play is ______.",
  {"A": "Presentation", "B": "Practice", "C": "Production", "D": "Preparation"}, "C",
  "PPP = Presentation (ครูสอน) → Practice (ฝึกแบบควบคุม) → Production (ใช้อย่างอิสระ)",
  {"A": "ขั้นที่ครูนำเสนอภาษาใหม่", "B": "ขั้นฝึกแบบควบคุม เช่น drill", "D": "ไม่ใช่ขั้นใน PPP"},
  "freely / role play → Production", "solve"),
 ("tm", "assessment_type", 5, "B1",
  "A test that measures what students have learned at the end of a unit is a ______ assessment.",
  {"A": "diagnostic", "B": "placement", "C": "formative", "D": "summative"}, "D",
  "summative = ประเมินสรุปผลหลังจบหน่วยหรือภาคเรียน",
  {"A": "ใช้หาจุดอ่อนก่อนเรียน", "B": "ใช้จัดกลุ่มหรือระดับผู้เรียน", "C": "ประเมินระหว่างเรียนเพื่อปรับการสอน"},
  "at the end of → summative · during → formative", "solve"),
 ("tm", "methodology_clt", 6, "B2",
  "Which activity best reflects Communicative Language Teaching?",
  {"A": "Students repeat sentences after the teacher many times.", "B": "Students translate a text into Thai word by word.", "C": "Students do an information-gap task in pairs.", "D": "Students memorise grammar rules before using them."}, "C",
  "CLT เน้นการสื่อสารจริงที่มีช่องว่างข้อมูล (information gap) ให้ผู้เรียนต้องคุยกันเพื่อแลกข้อมูล",
  {"A": "การพูดตามซ้ำเป็นแนว Audio-Lingual", "B": "การแปลทีละคำเป็นแนว Grammar-Translation", "D": "ท่องกฎก่อนใช้เป็นแนวเน้นโครงสร้าง ไม่ใช่การสื่อสาร"},
  "หาตัวเลือกที่ผู้เรียนต้องสื่อสารกันจริง (pairs / gap / task)", "narrow"),
 ("tm", "error_correction", 6, "B2",
  "Student: \"I go to Chiang Mai yesterday.\" Teacher: \"Oh, you went to Chiang Mai yesterday? Did you have fun?\"\nThe teacher's feedback is an example of a ______.",
  {"A": "recast", "B": "drill", "C": "lecture", "D": "dictation"}, "A",
  "recast = ครูพูดประโยคของนักเรียนซ้ำในรูปที่ถูกต้องโดยไม่หยุดบทสนทนา",
  {"B": "การฝึกซ้ำรูปประโยค ไม่ใช่การแก้ในบทสนทนา", "C": "การบรรยาย", "D": "การเขียนตามคำบอก"},
  "ครูพูดซ้ำแบบถูกต้องแล้วคุยต่อ → recast", "solve"),
 ("tm", "curriculum_th", 6, "B1",
  "Under the Basic Education Core Curriculum B.E. 2551, the foreign-language learning area is organised into ______ strands.",
  {"A": "two", "B": "three", "C": "four", "D": "five"}, "C",
  "กลุ่มสาระภาษาต่างประเทศมี 4 สาระ: ภาษาเพื่อการสื่อสาร ภาษาและวัฒนธรรม ภาษากับความสัมพันธ์กับกลุ่มสาระการเรียนรู้อื่น และภาษากับความสัมพันธ์กับชุมชนและโลก",
  {"A": "น้อยกว่าที่หลักสูตรกำหนด", "B": "น้อยกว่าที่หลักสูตรกำหนด", "D": "มากกว่าที่หลักสูตรกำหนด"},
  "จำ 4 สาระ: สื่อสาร · วัฒนธรรม · กลุ่มสาระอื่น · ชุมชนและโลก", "solve"),
 ("pr", "pragmatics_permission", 5, "B1",
  "A: Would you mind if I opened the window?\nB: ______ It's really hot in here.",
  {"A": "Yes, I would mind.", "B": "Not at all. Go ahead.", "C": "No, you can't open it.", "D": "I mind it very much."}, "B",
  "Would you mind ...? ถ้าอนุญาตต้องตอบปฏิเสธ (Not at all) แล้วตามด้วย Go ahead ซึ่งเข้ากับ It's really hot",
  {"A": "Yes แปลว่าไม่อนุญาต ขัดกับประโยคต่อไป", "C": "ไม่อนุญาต ขัดกับ It's really hot", "D": "ไม่อนุญาต และไม่เป็นธรรมชาติ"},
  "Would you mind → Not at all = อนุญาต", "solve"),
 ("pr", "pragmatics_response", 5, "B1",
  "A: I'm afraid I can't make it to the staff meeting tomorrow.\nB: ______ I'll send you the minutes afterwards.",
  {"A": "No problem.", "B": "Congratulations!", "C": "You're welcome.", "D": "Same to you."}, "A",
  "A แจ้งว่ามาประชุมไม่ได้ B ตอบรับว่าไม่เป็นไรแล้วจะส่งบันทึกการประชุมให้",
  {"B": "ใช้แสดงความยินดี", "C": "ใช้ตอบคำขอบคุณ", "D": "ใช้ตอบคำอวยพร"},
  "ดูประโยคหลังช่อง (I'll send you the minutes) → ยอมรับและช่วยเหลือ", "narrow"),
 ("pr", "pragmatics_politeness", 6, "B2",
  "Which is the most polite way to disagree with a colleague in a meeting?",
  {"A": "You're completely wrong about this, as usual.", "B": "That idea is stupid, and everyone knows it.", "C": "Whatever. Do what you want, I don't care.", "D": "I see your point, but I'm not sure it will work."}, "D",
  "ยอมรับความเห็นอีกฝ่ายก่อน (I see your point) แล้วแสดงความไม่เห็นด้วยแบบนุ่มนวล (I'm not sure ...)",
  {"A": "ตำหนิตรง ๆ และประชด", "B": "ดูถูกความคิดของอีกฝ่าย", "C": "แสดงความไม่สนใจ ไม่สุภาพ"},
  "สุภาพ = ยอมรับก่อน + hedging (I'm not sure / perhaps)", "narrow"),
]

PASSAGE = ("Extensive reading (ER) asks learners to read large amounts of easy, enjoyable material, usually chosen by the "
  "learners themselves. Unlike intensive reading, in which a short text is studied in detail for its vocabulary and "
  "grammar, ER focuses on overall meaning and reading fluency. Supporters argue that ER builds vocabulary incidentally: "
  "when learners meet a word many times in different contexts, they gradually acquire its meaning without deliberate "
  "study. Research has also linked ER to gains in reading speed and motivation.\n\n"
  "However, ER programmes are not without problems. Schools need large libraries of graded readers, and teachers may "
  "find it difficult to assess progress, since the aim is not to answer comprehension questions but to read widely. "
  "Critics also point out that incidental learning is slow; a learner may need to meet a word ten times or more before "
  "it is retained. For this reason, many researchers recommend combining ER with explicit vocabulary instruction rather "
  "than treating the two approaches as alternatives.")

R = [
 ("main_idea", 6, "B2", "What is the main idea of the passage?",
  {"A": "ER has clear benefits but works best alongside direct teaching.", "B": "ER is better than every other method of teaching reading.",
   "C": "Graded readers are too expensive for most Thai schools.", "D": "Intensive reading should replace ER in all classrooms."}, "A",
  "ย่อหน้าแรกบอกข้อดี ย่อหน้าสองบอกข้อจำกัดและสรุปว่าควรใช้ร่วมกับการสอนคำศัพท์โดยตรง",
  {"B": "เกินจริง บทความไม่ได้เทียบกับทุกวิธี", "C": "บทความพูดถึงห้องสมุด แต่ไม่ได้บอกว่าแพงเกินไป และไม่ได้พูดถึงไทย", "D": "ขัดกับข้อสรุปที่ให้ใช้ร่วมกัน"},
  "main idea มักอยู่ในประโยคสรุปท้ายบทความ (For this reason ...)", "strategy"),
 ("detail", 5, "B1", "According to the passage, how do learners pick up vocabulary through ER?",
  {"A": "By memorising word lists before they start reading", "B": "By meeting words repeatedly in different contexts",
   "C": "By answering comprehension questions after each text", "D": "By studying short texts in detail with the teacher"}, "B",
  "บทความบอกว่า when learners meet a word many times in different contexts, they gradually acquire its meaning",
  {"A": "บทความไม่ได้พูดถึงการท่องรายการคำศัพท์", "C": "บทความบอกว่า ER ไม่ได้มุ่งตอบคำถาม", "D": "เป็นลักษณะของ intensive reading"},
  "หา paraphrase ของ many times in different contexts", "narrow"),
 ("vocab_in_context", 5, "B1", "The word \"retained\" in the second paragraph is closest in meaning to ______.",
  {"A": "explained", "B": "forgotten", "C": "translated", "D": "remembered"}, "D",
  "retain = เก็บไว้ ในบริบทคำศัพท์คือ จำได้",
  {"A": "อธิบาย ไม่เข้ากับบริบท", "B": "ลืม ความหมายตรงข้าม", "C": "แปล ไม่เข้ากับบริบท"},
  "meet a word ten times before it is ___ → จำได้", "meaning"),
 ("detail", 6, "B2", "Which of the following is mentioned as a difficulty of ER programmes?",
  {"A": "Students usually dislike reading easy books.", "B": "Reading speed often goes down over time.",
   "C": "Teachers find it hard to assess progress.", "D": "Learners quickly lose their motivation."}, "C",
  "บทความบอกว่า teachers may find it difficult to assess progress",
  {"A": "บทความไม่ได้บอก", "B": "ขัดกับบทความที่บอกว่าความเร็วในการอ่านเพิ่มขึ้น", "D": "ขัดกับบทความที่บอกว่าแรงจูงใจเพิ่มขึ้น"},
  "คำถาม difficulty → ไปที่ย่อหน้า However", "narrow"),
]

SECTIONS = [["gr", "ไวยากรณ์ขั้นสูง"], ["vc", "คำศัพท์และ collocation"], ["ph", "สัทศาสตร์และภาษาศาสตร์"],
            ["tm", "วิธีสอนและการวัดผล"], ["pr", "บทสนทนาและการใช้ภาษา"], ["rd", "การอ่านเชิงวิชาการ"]]


def item(n, sec, qt, lvl, cefr, stem, opts, key, rat, notes, trick, tl):
    d = {"item_id": f"KR-001-{n:02d}", "n": n, "section": sec, "question_type": qt, "difficulty_level": lvl, "cefr": cefr,
         "domain": "education", "options": opts, "key": key, "rationale_th": rat, "distractor_notes_th": notes,
         "trick_th": trick, "trick_level": tl, "status": "draft", "pool": POOL}
    if stem is not None:
        d["stem"] = stem
    assert set(notes) == set(opts) - {key}, n
    return d


def main():
    items, n = [], 0
    for row in I:
        n += 1
        items.append(item(n, *row))
    ritems = []
    for qt, lvl, cefr, q, opts, key, rat, notes, trick, tl in R:
        n += 1
        d = item(n, "rd", qt, lvl, cefr, None, opts, key, rat, notes, trick, tl)
        d["question"] = q
        ritems.append(d)
    assert n == 30
    s = {
        "set_id": "KR-001", "exam": "kru_assistant_english_major_style", "version": 1, "created": "2026-11-28",
        "note": "EZPZ original 30-item diagnostic in the style of ครูผู้ช่วย ภาค ข วิชาเอกภาษาอังกฤษ (scope from practice sets the "
                "user shared; official scope not yet confirmed). Page route #kru. Draft, not linked from the homepage.",
        "minutes": 40, "pass_items": 18, "sections": SECTIONS,
        "meta": {
            "mode": "pass", "title": "ครูผู้ช่วย วิชาเอกภาษาอังกฤษ · แบบวัดพื้นฐาน", "src": "kru", "goal": "สอบครูผู้ช่วย",
            "bar": "ครูผู้ช่วย ภาค ข วิชาเอกอังกฤษ · 30 ข้อ 40 นาที · เป้าหมาย 18 ข้อ (60%)",
            "note": "ข้อสอบชุดนี้ EZPZ แต่งขึ้นใหม่ตามแนวข้อสอบภาค ข วิชาเอกภาษาอังกฤษที่พบบ่อย ไม่ใช่ข้อสอบจริง ขอบเขตเนื้อหาจริงของแต่ละปีขึ้นกับประกาศรับสมัคร",
            "pass_head": "ถึงเกณฑ์ 60% แล้ว",
            "pass_advice": "พื้นฐานวิชาเอกพร้อมแล้ว ฝึกข้อสอบเต็มชุดเพื่อรักษาความเร็ว และทวนหมวดที่ได้ % ต่ำสุดในตาราง",
            "near_head": "ใกล้ถึงเกณฑ์แล้ว",
            "near_advice": "ทวนหมวดที่ได้ % ต่ำสุดในตารางด้านล่าง โดยเฉพาะไวยากรณ์ขั้นสูงและวิธีสอน แล้วทำใหม่",
            "low_head": "ควรปูพื้นฐานวิชาเอกก่อน",
            "low_advice": "เริ่มจากไวยากรณ์ขั้นสูง (กลุ่มที่ตอบได้จากโครงสร้าง) และศัพท์วิธีสอน ซึ่งเก็บคะแนนได้เร็วที่สุด",
            "near_from": 14,
            "error_note": "ข้อสอบ 30 ข้อคลาดเคลื่อนได้ประมาณ ±3 ข้อ ใช้ดูความพร้อมคร่าว ๆ",
            "lessons": {"gr": "K02, K03, K04", "vc": "K05", "ph": "K06", "tm": "K07, K08", "pr": "K05", "rd": "K09"},
        },
        "items": items,
        "sets": [{"group_id": "KR-001-RD1", "section": "rd",
                  "passages": [{"passage_type": "article", "title": "Extensive Reading in the Language Classroom", "body": PASSAGE}],
                  "items": ritems}],
    }
    keys = [i["key"] for i in items + ritems]
    print({k: keys.count(k) for k in "ABCD"})
    out = ROOT / "items" / "kru" / "KR-001.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("wrote", out, len(PASSAGE.split()), "words in passage")


if __name__ == "__main__":
    main()
