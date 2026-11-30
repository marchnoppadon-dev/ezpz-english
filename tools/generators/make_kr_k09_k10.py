"""KRU-ENG K09 (academic reading) + K10 (mock KR-002, 50 items, 60 min) and their sheets/videos."""
import json
from kr_common import write_lesson, reading_set, item, key_plan, ROOT

RD = "reading"
# question tuple for reading: (rule, qtype, level, cefr, question, [key, d1, d2, d3], rationale, [n1, n2, n3], trick, level)

# ---------------------------------------------------------------- K09
P1 = ("article", "Using the First Language in English Classes",
      "For many years, teachers of English were told to avoid the students' first language (L1) completely. The idea was that "
      "every minute of L1 use took time away from English. More recent research, however, has challenged this \"English-only\" "
      "rule. Studies of EFL classrooms show that careful use of the L1 can help learners understand difficult grammar points, "
      "reduce anxiety and save time when giving complex instructions.\n\n"
      "This does not mean that the L1 should replace English. Researchers such as Cook argue that the key question is not whether "
      "to use the L1, but when and why. Using Thai to explain an abstract grammar rule may be efficient; using Thai to chat about "
      "the weekend wastes a valuable chance to practise English. Teachers are therefore encouraged to plan their L1 use, keeping "
      "it short and purposeful.\n\n"
      "Critics warn that once teachers start using the L1, it is easy to rely on it too much, especially with low-level classes. "
      "For this reason, some schools set a simple target, such as keeping at least 80 percent of classroom talk in English.",
      [("RD1", "main_idea", 6, "B2", "What is the main idea of the passage?",
        ["Planned, limited use of the L1 can support English learning.", "Teachers should never use Thai in English lessons.",
         "Grammar should always be explained in Thai.", "Low-level classes learn best when taught in Thai only."],
        "ย่อหน้า 1–2 บอกว่าใช้ภาษาแม่อย่างมีแผนช่วยได้ ย่อหน้า 3 เตือนไม่ให้ใช้มากเกินไป",
        ["ขัดกับข้อมูลวิจัยในย่อหน้าแรก", "บอกแค่ว่าอาจมีประสิทธิภาพ ไม่ใช่ always", "ขัดกับคำเตือนในย่อหน้าสุดท้าย"],
        "main idea = ประโยคที่ครอบคลุมทุกย่อหน้า ตัดตัวเลือกที่มี never / always", "strategy"),
       ("RD2", "detail", 5, "B1", "According to the passage, how can the L1 help learners?",
        ["It can reduce anxiety and clarify difficult grammar.", "It gives students more time to chat with friends.",
         "It improves their pronunciation of English.", "It removes the need for English practice."],
        "ย่อหน้าแรก: help learners understand difficult grammar points, reduce anxiety",
        ["บทความบอกว่าการคุยเล่นเป็นการเสียโอกาส", "ไม่ได้พูดถึงการออกเสียง", "ขัดกับ should not replace English"],
        "หา paraphrase: understand difficult grammar → clarify", "narrow"),
       ("RD4", "vocab_in_context", 5, "B1", "The word \"challenged\" in the first paragraph is closest in meaning to ______.",
        ["questioned", "supported", "explained", "ignored"],
        "research has challenged this rule = งานวิจัยตั้งคำถาม/โต้แย้งกฎนี้",
        ["ความหมายตรงข้าม", "ไม่เข้ากับบริบท", "ไม่เข้ากับบริบท"],
        "however + challenged → โต้แย้ง", "meaning"),
       ("RD3", "writer_purpose", 7, "B2", "Why does the writer mention chatting about the weekend?",
        ["To show a use of the L1 that wastes practice time", "To suggest a good topic for speaking lessons",
         "To prove that students prefer Thai to English", "To explain why English-only rules are popular"],
        "ยกมาเป็นตัวอย่างการใช้ภาษาแม่ที่ wastes a valuable chance to practise English",
        ["ไม่ได้เสนอหัวข้อการพูด", "ไม่ได้พูดถึงความชอบของนักเรียน", "ไม่ได้อธิบายความนิยมของกฎ"],
        "Why does the writer mention X → ดูประโยคที่ X อยู่ว่าใช้เป็นตัวอย่างของอะไร", "narrow"),
       ("RD2", "detail", 5, "B1", "What is the purpose of the \"80 percent\" target?",
        ["To stop teachers relying too much on the L1", "To limit the amount of homework given",
         "To measure students' test scores", "To increase the use of Thai in class"],
        "ย่อหน้าสุดท้าย: easy to rely on it too much ... For this reason ... 80 percent",
        ["ไม่เกี่ยวกับการบ้าน", "ไม่เกี่ยวกับคะแนนสอบ", "ตรงข้าม เป้าหมายคือใช้อังกฤษ 80%"],
        "For this reason → ย้อนดูประโยคก่อนหน้า", "narrow")])

P2 = ("article", "Peer Feedback in Writing Classes",
      "In many writing classes, the teacher is the only person who reads and comments on students' drafts. Peer feedback, in which "
      "students read and respond to each other's writing, offers an alternative. Supporters point out that it gives writers a real "
      "audience and helps reviewers notice problems in their own work.\n\n"
      "However, peer feedback does not work automatically. Students often feel unsure about commenting on a classmate's work, and "
      "many give only general praise such as \"Good job.\" Research suggests that training makes a significant difference. When "
      "students practise with a simple checklist (for example, \"Is the main idea clear?\" and \"Does each paragraph have one "
      "topic?\"), their comments become more specific and useful.\n\n"
      "Teachers should also remember that peer feedback is a complement to, not a substitute for, teacher feedback. Learners still "
      "need an expert to point out errors that their peers cannot see.",
      [("RD1", "main_idea", 6, "B2", "What is the main idea of the passage?",
        ["Peer feedback is useful when students are trained and teachers stay involved.",
         "Peer feedback should replace teacher feedback in writing classes.",
         "Students dislike reading their classmates' writing in class.",
         "Checklists make writing classes far too difficult for students."],
        "ข้อดี (ย่อหน้า 1) + ต้องฝึก (ย่อหน้า 2) + ยังต้องมีครู (ย่อหน้า 3)",
        ["ขัดกับ not a substitute for", "บอกว่าไม่มั่นใจ ไม่ใช่ไม่ชอบ", "ขัดกับที่ checklist ช่วยให้ดีขึ้น"],
        "รวมใจความทั้ง 3 ย่อหน้า", "strategy"),
       ("RD2", "detail", 5, "B1", "What problem with peer feedback is mentioned?",
        ["Students often give only general praise.", "Students' drafts are usually far too long.",
         "Teachers have no time to train students.", "Checklists are too expensive to produce."],
        "ย่อหน้า 2: many give only general praise such as \"Good job.\"",
        ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"],
        "problem → ไปที่ย่อหน้า However", "narrow"),
       ("RD4", "vocab_in_context", 6, "B2", "The word \"complement\" in the last paragraph means ______.",
        ["something that adds to another thing", "something that replaces another thing",
         "a polite comment that praises someone", "a complete piece of student writing"],
        "complement to, not a substitute for = สิ่งที่เสริม ไม่ใช่สิ่งที่แทน",
        ["ตรงข้ามกับ complement (คือ substitute)", "เป็นความหมายของ compliment (สะกดต่าง)", "ไม่ใช่ความหมายของคำนี้"],
        "complement (เสริม) ≠ compliment (คำชม)", "meaning"),
       ("RD3", "attitude", 7, "B2", "What is the writer's attitude towards peer feedback?",
        ["cautiously positive", "completely negative", "angry and critical", "uninterested"],
        "เห็นข้อดีแต่บอกเงื่อนไข (ต้องฝึก ต้องมีครู) = บวกอย่างระมัดระวัง",
        ["ผู้เขียนเห็นข้อดี", "ไม่มีน้ำเสียงโกรธ", "ผู้เขียนให้รายละเอียดและข้อแนะนำ"],
        "เห็นด้วย + However + ข้อควรระวัง → cautiously positive", "narrow"),
       ("RD2", "detail", 5, "B1", "According to the passage, a checklist helps students ______.",
        ["give more specific comments", "finish their essays faster", "avoid reading others' work", "get higher grades automatically"],
        "their comments become more specific and useful",
        ["ไม่ได้กล่าวถึงความเร็ว", "ตรงข้าม checklist ใช้ตอนอ่านงานเพื่อน", "ไม่ได้กล่าวถึงเกรด"],
        "checklist → ดูประโยคถัดจากคำนี้", "narrow")])

M1 = ("article", "The Flipped Classroom",
      "In a flipped classroom, the usual order of teaching is reversed. Students watch short video lectures or read materials at "
      "home, and class time is used for discussion, problem-solving and practice. In an English class, for instance, learners might "
      "study a grammar explanation online and then use the structure in role plays with the teacher's support.\n\n"
      "The approach has clear attractions. Students can pause and replay the videos, and teachers can spend more time helping "
      "individuals. Yet the model depends on students actually completing the home preparation. In areas where many learners lack "
      "reliable internet access, teachers may need to provide printed materials or allow time at school to watch the videos.",
      [("RD1", "purpose", 6, "B2", "What is the main purpose of the passage?",
        ["To describe the flipped classroom and a condition for its success", "To argue that video lectures should replace teachers",
         "To compare two popular online learning platforms", "To explain step by step how to make grammar videos"],
        "ย่อหน้า 1 อธิบายว่าคืออะไร ย่อหน้า 2 บอกข้อดีและเงื่อนไข (ต้องเตรียมตัวที่บ้าน)",
        ["ครูยังช่วยในห้อง ไม่ได้ถูกแทน", "ไม่ได้เปรียบเทียบแพลตฟอร์ม", "ไม่ได้สอนทำวิดีโอ"],
        "purpose → ดูหน้าที่ของแต่ละย่อหน้า", "strategy"),
       ("RD2", "detail", 5, "B1", "In a flipped classroom, class time is mainly used for ______.",
        ["discussion and practice", "watching video lectures", "reading new materials alone", "taking long written tests"],
        "class time is used for discussion, problem-solving and practice",
        ["ดูวิดีโอที่บ้าน", "อ่านที่บ้าน", "ไม่ได้กล่าวถึง"],
        "class time → ประโยคแรก", "narrow"),
       ("RD3", "inference", 6, "B2", "The writer suggests that the flipped model may be difficult when ______.",
        ["students cannot access the materials at home", "teachers have too much free time in class",
         "students ask the teacher too many questions", "the videos are shorter than ten minutes"],
        "depends on students completing home preparation ... lack reliable internet access",
        ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"],
        "Yet / depends on → เงื่อนไขหรือปัญหา", "narrow"),
       ("RD4", "reference", 5, "B1", "In the second paragraph, \"The approach\" refers to ______.",
        ["the flipped classroom", "role play", "problem-solving", "online grammar study"],
        "The approach ย้อนไปที่หัวข้อหลักของย่อหน้าก่อน คือ flipped classroom",
        ["เป็นแค่ตัวอย่างกิจกรรม", "เป็นแค่กิจกรรมในห้อง", "เป็นแค่ส่วนหนึ่งของวิธีนี้"],
        "คำอ้างอิง → ย้อนหาคำนามหลักก่อนหน้า", "solve")])

M2 = ("article", "Two Kinds of Motivation",
      "Researchers often distinguish between two types of motivation for learning a language. Integrative motivation comes from a "
      "wish to connect with speakers of the language and their culture. Instrumental motivation, on the other hand, is linked to "
      "practical goals, such as passing an exam or getting a better job.\n\n"
      "Early studies suggested that integrative motivation led to greater success. Later research in Asian contexts, however, found "
      "that instrumental goals can be just as powerful, especially when learners see a clear link between English and their future "
      "careers. Many teachers now aim to build both kinds of motivation, for example by combining exam preparation with projects "
      "that let students communicate with real people abroad.",
      [("RD1", "main_idea", 6, "B2", "Which statement best summarises the passage?",
        ["Both integrative and instrumental motivation can support learning.", "Integrative motivation is the only useful type of motivation.",
         "Learners in Asia are not motivated to learn English at all.", "Exam preparation should be removed from English lessons."],
        "งานวิจัยใหม่พบว่าแรงจูงใจทั้งสองแบบมีพลัง และครูสร้างทั้งสองแบบ",
        ["ขัดกับงานวิจัยรุ่นหลัง", "ไม่มีข้อมูลนี้", "ครูยังรวมการเตรียมสอบไว้"],
        "summary → ตัดตัวเลือกที่สุดโต่ง (only, at all, removed)", "strategy"),
       ("RD2", "example", 5, "B1", "Which is an example of instrumental motivation?",
        ["learning English to get a job at an international hotel", "learning English to make friends with people abroad",
         "learning English to enjoy British culture and history", "learning English to feel part of a global community"],
        "instrumental = เป้าหมายเชิงปฏิบัติ เช่น งาน",
        ["integrative (เชื่อมกับผู้คน)", "integrative (วัฒนธรรม)", "integrative (เป็นส่วนหนึ่งของชุมชน)"],
        "job / exam → instrumental · people / culture → integrative", "solve"),
       ("RD4", "vocab_in_context", 5, "B1", "The word \"distinguish\" in the first sentence is closest in meaning to ______.",
        ["tell the difference", "mix together", "measure exactly", "remove completely"],
        "distinguish between two types = แยกความแตกต่างระหว่างสองแบบ",
        ["ตรงข้าม", "ไม่เข้ากับบริบท", "ไม่เข้ากับบริบท"],
        "distinguish between A and B → แยกแยะ", "meaning"),
       ("RD2", "detail", 5, "B1", "According to the passage, what do many teachers now do?",
        ["combine exam work with real communication projects", "focus only on integrative goals in class",
         "stop preparing their students for exams", "avoid talking about future careers"],
        "combining exam preparation with projects that let students communicate with real people abroad",
        ["ครูสร้างทั้งสองแบบ", "ยังเตรียมสอบอยู่", "ไม่ได้กล่าวถึง"],
        "now → ประโยคสุดท้าย", "narrow")])

K09_RULES = {
    "RD1": "ใจความหลัก/จุดประสงค์: ดูหน้าที่ของทุกย่อหน้า ตัดตัวเลือกที่แคบเกินหรือสุดโต่ง (never, always, only)",
    "RD2": "รายละเอียด: หาคำสำคัญในคำถาม แล้วหา paraphrase ในบทความ ไม่ใช่คำซ้ำเป๊ะ",
    "RD3": "อนุมาน/ทัศนคติ/เหตุผลที่ยกตัวอย่าง: ดูคำเชื่อม However, Yet, For this reason และน้ำเสียงผู้เขียน",
    "RD4": "คำศัพท์ในบริบท/คำอ้างอิง: แทนตัวเลือกลงในประโยค ดูคำรอบข้าง · this / it / the approach → ย้อนหาคำนามก่อนหน้า",
}
K09_SHEET = """
# K09 เอกสารสรุป: การอ่านเชิงวิชาการ

**หลักคิด:** บทอ่านภาค ข เป็นบทความเรื่องการสอนภาษา 150–300 คำ คำถาม 4 แบบเดิมทุกปี อ่านคำถามก่อน แล้วอ่านบทความแบบมีเป้าหมาย

## 1. ลำดับการทำ (ต่อ 1 บทความ ประมาณ 5 นาที)

1. อ่าน**คำถามทั้งหมด**ก่อน (30 วินาที) ขีดคำสำคัญ
2. อ่าน**ประโยคแรกของทุกย่อหน้า** เพื่อจับโครงเรื่อง
3. ตอบข้อรายละเอียด / คำศัพท์ก่อน แล้วค่อยตอบใจความหลักตอนท้าย

## 2. 4 แบบคำถาม (RD1–RD4)

| แบบ | คำถามขึ้นต้น | วิธีหา |
|---|---|---|
| ใจความหลัก / จุดประสงค์ (RD1) | main idea, summarises, purpose | รวมทุกย่อหน้า ตัดตัวเลือกที่มี never, always, only |
| รายละเอียด (RD2) | According to the passage... | หา paraphrase ของคำสำคัญ |
| อนุมาน / ทัศนคติ (RD3) | suggests, implies, attitude, Why does the writer mention | ดู However / Yet / For this reason และคำคุณศัพท์ของผู้เขียน |
| คำศัพท์ / คำอ้างอิง (RD4) | closest in meaning, refers to | แทนคำลงในประโยค · ย้อนหาคำนามก่อนหน้า |

## 3. ทัศนคติของผู้เขียนที่ออกบ่อย

| สัญญาณในบทความ | ทัศนคติ |
|---|---|
| เห็นข้อดี + However + เงื่อนไข | cautiously positive / balanced |
| มีแต่ข้อเสีย คำแรง (fail, harmful) | critical / negative |
| ไม่แสดงความเห็น แค่อธิบาย | neutral / objective |

## 4. กับดัก

- ตัวเลือกที่ **ใช้คำเดียวกับบทความ** แต่ความหมายผิด (เช่น complement vs compliment)
- ตัวเลือกที่ **จริงแต่ไม่ได้อยู่ในบทความ**
- ตัวเลือกที่ **แคบเกินไป** สำหรับคำถามใจความหลัก

## 5. เช็กลิสต์

- [ ] อ่านคำถามก่อนบทความทุกครั้ง
- [ ] ตอบใจความหลักเป็นข้อสุดท้ายของชุด
- [ ] เช็กคำเชื่อม However / Yet ก่อนตอบข้อทัศนคติ
"""
K09_VIDEO = """
# K09 วิดีโอ: "อ่านบทความวิชาการภาค ข ให้ทันเวลา" (ยาวประมาณ 10 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย อ่านบทความบนจอ ขีดเส้นใต้สด
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 10 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "บทความ 250 คำ 5 ข้อ ใน 5 นาที ทำได้ถ้าอ่านคำถามก่อน" | ตัวจับเวลา 5:00 |
| 0:40–2:30 | ลำดับการทำ | คำถาม → ประโยคแรกของย่อหน้า → ตอบรายละเอียด → ใจความหลัก | ลูกศรลำดับ |
| 2:30–5:00 | 4 แบบคำถาม (RD1–RD4) | ตัวอย่างละ 1 ข้อจากบทความ Peer Feedback | บทความ + ไฮไลต์ |
| 5:00–6:00 | ทัศนคติผู้เขียน | ตาราง 3 แบบ | ตาราง |
| 6:00–9:20 | สาธิตทั้งชุด | ทำบทความ Using the First Language 5 ข้อ (ดูด้านล่าง) | ตัวจับเวลา |
| 9:20–10:00 | สรุป + งานต่อไป | "ต่อไปแบบฝึก 2 บทความ 10 ข้อ" | ปุ่ม "เริ่มแบบฝึก" |

## สคริปต์ช่วงสาธิต (6:00–9:20)

**ข้อใจความหลัก**
"ย่อหน้า 1 บอกว่าวิจัยใหม่เห็นด้วยกับการใช้ภาษาแม่ ย่อหน้า 2 บอกให้วางแผน ย่อหน้า 3 เตือนไม่ให้ใช้มาก รวมกันคือ **Planned, limited use of the L1 can support English learning** ตัวเลือกที่มี never / always ตัดทิ้งทันที"

**ข้อ Why does the writer mention...**
"chatting about the weekend อยู่ในประโยคเดียวกับ wastes a valuable chance ผู้เขียนยกมาเป็นตัวอย่าง**การใช้ภาษาแม่ที่เสียโอกาส**"

**ข้อคำศัพท์**
"challenged อยู่หลัง however และงานวิจัยค้านกฎเดิม แทนคำว่า **questioned** ลงไปแล้วความหมายตรง"

## โน้ตการผลิต
- บทความทุกบท EZPZ เขียนขึ้นใหม่ ชื่อนักวิจัยที่อ้าง (Cook) เป็นงานที่รู้จักกันในสาขา
"""

# ---------------------------------------------------------------- K10 + KR-002
GR = [
    ("TA1", "future_perfect_passive", 7, "B2", "By the time the new principal arrives next month, the renovation ______.",
     ["will have been completed", "will complete", "has been completed", "is completing"],
     "by the time + อนาคต และห้องถูกปรับปรุง (passive) → will have been + V3",
     ["active: การปรับปรุงทำเองไม่ได้", "นับถึงปัจจุบัน ไม่ใช่ถึงเดือนหน้า", "active และกาลไม่ตรง"],
     "by the time + อนาคต + ถูกกระทำ → will have been V3", "solve"),
    ("IV1", "inversion_rarely", 7, "B2", "Rarely ______ such creative lesson plans from a first-year teacher.",
     ["have we seen", "we have seen", "we saw", "did we saw"],
     "Rarely ขึ้นต้น → สลับกริยาช่วยกับประธาน",
     ["ไม่ได้สลับ", "ไม่ได้สลับ", "did ต้องตามด้วย V1"], "Rarely ขึ้นต้น → สลับ", "solve"),
    ("RC2", "nondefining", 5, "B1", "The workshop, ______ took place in Khon Kaen, attracted over 300 teachers.",
     ["which", "that", "what", "where"], "มี , คั่น + สิ่งของ + ช่องเป็นประธานของ took place → which",
     ["that ใช้หลัง , ไม่ได้", "what ไม่ใช้ต่อจากคำนาม", "where ต้องตามด้วยประโยคที่มีประธาน"],
     ", + สิ่งของ + กริยา → which", "solve"),
    ("IF2", "inverted_conditional", 7, "C1", "Had the instructions been clearer, fewer students ______ mistakes.",
     ["would have made", "will make", "had made", "would make"], "Had ... been = If ... had been (แบบที่ 3) → would have + V3",
     ["will ใช้กับแบบที่ 1", "had made ไม่ใช่รูปของประโยคผล", "would + V1 ใช้กับแบบที่ 2"],
     "Had + ประธาน + V3 → would have V3", "solve"),
    ("SJ1", "subjunctive", 7, "B2", "The head teacher recommended that every class ______ a reading corner.",
     ["have", "has", "had", "will have"], "recommend that + ประธาน + V1 ไม่ผัน",
     ["เติม s แต่โครงสร้างนี้ไม่ผัน", "อดีตไม่ใช้ในโครงสร้างนี้", "ไม่ใช้ will"],
     "recommend / suggest that → V1", "solve"),
    ("IV1", "not_until", 8, "C1", "Not until the end of the term ______ how much progress they had made.",
     ["did the students notice", "the students noticed", "noticed the students", "the students did notice"],
     "Not until ... ขึ้นต้น → สลับในประโยคหลัก did + ประธาน + V1",
     ["ไม่ได้สลับ", "สลับกริยาแท้โดยไม่มี did ไม่ได้", "ไม่ได้สลับ"],
     "Not until / Only after ขึ้นต้น → สลับในประโยคหลัก", "solve"),
    ("AG1", "each_of", 5, "B1", "Each of the proposals ______ been reviewed by the committee.",
     ["has", "have", "are", "were"], "Each of → เอกพจน์ + has been V3",
     ["พหูพจน์", "are + been ผิดโครงสร้าง", "were + been ผิดโครงสร้าง"],
     "each of → เอกพจน์", "solve"),
    ("PV2", "get_someone_to", 6, "B2", "The teacher got the students ______ their desks into groups.",
     ["to move", "move", "moved", "moving"], "get + คน + to V",
     ["get + คน ต้องมี to", "V3 ใช้กับ get + สิ่งของ", "V-ing ไม่ใช่ความหมายนี้ในข้อสอบ"],
     "get + คน → to V · get + สิ่งของ → V3", "solve"),
    ("VP3", "be_used_to", 6, "B2", "She is used to ______ up early for morning assembly.",
     ["getting", "get", "got", "be getting"], "be used to + V-ing",
     ["ไม่ใช้ V1 หลัง be used to", "V2 ไม่เข้าโครงสร้าง", "to be V-ing ผิด"],
     "be used to → V-ing", "solve"),
    ("RS2", "reported_whether", 6, "B2", "The parents asked the teacher ______ their child could join the advanced class.",
     ["whether", "that", "what", "which"], "Yes/No question ที่เล่าต่อใช้ whether / if",
     ["that ใช้กับประโยคบอกเล่า", "what ใช้กับคำถาม wh- ที่ขาดกรรม", "which ต้องตามด้วยตัวเลือก/คำนาม"],
     "asked + Yes/No → whether / if", "solve"),
    ("IV2", "such_that", 5, "B1", "It was ______ a successful event that the school decided to hold it every year.",
     ["such", "so", "too", "very"], "such + a + คุณศัพท์ + คำนาม + that",
     ["so ไม่วางหน้า a + คำนาม", "too ไม่ใช้คู่กับ that", "very ไม่วางหน้า a"],
     "a/an + คำนาม → such", "solve"),
    ("AG1", "neither_of", 6, "B2", "Neither of the two applicants ______ the required teaching certificate.",
     ["has", "have", "are", "were"], "Neither of + พหูพจน์ → กริยาเอกพจน์ (ในข้อสอบ)",
     ["ในข้อสอบยึดเอกพจน์", "are + certificate ไม่ได้ความหมาย", "were + certificate ไม่ได้ความหมาย"],
     "neither of / either of → เอกพจน์", "solve"),
]
VC = [
    ("CO1", "vocabulary", 6, "B2", "The school plans to ______ a new reading programme in all primary classes.",
     ["implement", "implicate", "imply", "impress"], "implement = นำไปใช้ปฏิบัติ",
     ["implicate = พาดพิง", "imply = บอกเป็นนัย", "impress = ทำให้ประทับใจ"],
     "programme / policy / plan → implement", "meaning"),
    ("CO1", "vocabulary", 6, "B2", "Teachers need to ______ their teaching to the different needs of their students.",
     ["adapt", "adopt", "adept", "admit"], "adapt to = ปรับให้เข้ากับ",
     ["adopt = รับมาใช้ (ไม่ตามด้วย to + ความต้องการ)", "adept เป็นคุณศัพท์ = ชำนาญ", "admit = ยอมรับ"],
     "adapt (ปรับ) ≠ adopt (รับมาใช้)", "meaning"),
    ("CO4", "vocabulary", 7, "C1", "The research findings were ______; some results supported the theory, while others did not.",
     ["inconclusive", "consistent", "irrelevant", "obvious"], "inconclusive = ยังสรุปไม่ได้ (ผลขัดกันเอง)",
     ["consistent = สอดคล้องกัน ขัดกับ while others did not", "irrelevant = ไม่เกี่ยวข้อง", "obvious = ชัดเจน ขัดกับผลที่ขัดกัน"],
     "บางผลสนับสนุน บางผลไม่ → inconclusive", "meaning"),
    ("CO1", "collocation", 5, "B1", "Students should take ______ for their own learning.",
     ["responsibility", "response", "respect", "reaction"], "take responsibility for = รับผิดชอบ",
     ["response = การตอบสนอง", "respect = ความเคารพ", "reaction = ปฏิกิริยา"],
     "take ... for → responsibility", "meaning"),
    ("CO4", "vocabulary", 6, "B2", "The lesson was ______ to the students' daily lives, so they were very interested.",
     ["relevant", "reluctant", "redundant", "resistant"], "relevant to = เกี่ยวข้องกับ",
     ["reluctant = ไม่เต็มใจ", "redundant = ซ้ำซ้อน/ไม่จำเป็น", "resistant = ต่อต้าน"],
     "___ to daily lives + interested → relevant", "meaning"),
    ("CO3", "phrasal_verb", 6, "B2", "The committee has ______ up a new code of conduct for students.",
     ["drawn", "gone", "given", "taken"], "draw up = ร่าง (เอกสาร แผน กฎ)",
     ["go up = ขึ้น", "give up = เลิก", "take up = เริ่มทำ (งานอดิเรก)/ใช้พื้นที่"],
     "plan / code / contract → draw up", "meaning"),
    ("CO2", "vocabulary", 5, "B1", "Many students find it hard to ______ on their work when their phones are nearby.",
     ["concentrate", "consist", "conclude", "contribute"], "concentrate on = มีสมาธิกับ",
     ["consist of = ประกอบด้วย", "conclude = สรุป", "contribute to = มีส่วนร่วม"],
     "___ on + work → concentrate", "meaning"),
    ("CO4", "vocabulary_meaning", 6, "B2", "Attendance at the training session is mandatory for all new teachers.\nThe word \"mandatory\" is closest in meaning to ______.",
     ["compulsory", "optional", "temporary", "expensive"], "mandatory = บังคับ",
     ["optional = ไม่บังคับ (ตรงข้าม)", "temporary = ชั่วคราว", "expensive = แพง"],
     "for all new teachers → บังคับ", "meaning"),
]
PH = [
    ("PH1", "phonetics_ed", 5, "B1", "The -ed ending is pronounced /t/ in ______.",
     ["helped", "loved", "painted", "rained"], "help ลงท้าย /p/ ไม่ก้อง → /t/",
     ["love ลงท้าย /v/ ก้อง → /d/", "paint ลงท้าย /t/ → /ɪd/", "rain ลงท้าย /n/ ก้อง → /d/"],
     "ไม่ก้อง → /t/", "solve"),
    ("PH4", "vowel_sound", 6, "B2", "Which word has the same vowel sound as \"food\"?",
     ["blue", "good", "foot", "blood"], "food และ blue มีสระ /uː/",
     ["good สระ /ʊ/", "foot สระ /ʊ/", "blood สระ /ʌ/"],
     "oo อ่านได้ 3 แบบ ดูเสียง ไม่ใช่ตัวสะกด", "narrow"),
    ("PH3", "word_stress", 6, "B2", "Which word is stressed on the third syllable?",
     ["information", "important", "beautiful", "vocabulary"], "in-for-MA-tion (-tion → หนักพยางค์ก่อนหน้า = พยางค์ที่ 3)",
     ["im-POR-tant หนักพยางค์ที่ 2", "BEAU-ti-ful หนักพยางค์แรก", "vo-CAB-u-la-ry หนักพยางค์ที่ 2"],
     "-tion → หนักพยางค์ก่อน -tion", "solve"),
    ("MO1", "morphology", 6, "B2", "The words \"teach\" and \"teacher\" differ by a(n) ______ morpheme.",
     ["derivational", "inflectional", "free", "root"], "-er (ผู้ทำ) เปลี่ยนกริยาเป็นคำนาม = derivational",
     ["inflectional ไม่เปลี่ยนชนิดคำ", "-er อยู่ลำพังไม่ได้ จึงไม่ใช่ free", "root คือ teach"],
     "เปลี่ยนชนิดคำ → derivational", "solve"),
    ("LI1", "semantics", 5, "B1", "\"Big\" and \"large\" are examples of ______.",
     ["synonyms", "antonyms", "homophones", "homographs"], "synonyms = คำที่ความหมายเหมือน",
     ["antonyms = ความหมายตรงข้าม", "homophones = เสียงเหมือน ความหมายต่าง", "homographs = สะกดเหมือน ความหมายต่าง"],
     "same meaning → synonyms", "solve"),
    ("PH4", "homophones", 5, "B1", "Which pair are homophones?",
     ["write – right", "live – leave", "cat – cut", "book – books"], "write กับ right ออกเสียงเหมือนกัน ความหมายต่าง",
     ["เป็น minimal pair (เสียงต่างกัน)", "เป็น minimal pair", "เป็นรูปเอกพจน์/พหูพจน์"],
     "เสียงเหมือนทุกตัว + ความหมายต่าง → homophones", "solve"),
]
TM = [
    ("TM8", "natural_approach", 7, "B2", "During a \"silent period\", learners listen and respond but are not forced to speak. This idea is part of ______.",
     ["the Natural Approach", "the Grammar-Translation Method", "the Audio-Lingual Method", "the Silent Way"],
     "Natural Approach (Krashen & Terrell) ยอมให้มีช่วงเงียบก่อนพร้อมพูด",
     ["GTM ไม่ได้เน้นการฟัง", "ALM ให้พูดตามตั้งแต่แรก", "Silent Way คือครูเงียบ ไม่ใช่ผู้เรียน"],
     "silent period ของผู้เรียน → Natural Approach", "solve"),
    ("TM5", "jigsaw", 6, "B2", "In a jigsaw reading activity, ______.",
     ["each student reads a different part and shares it with others", "all students read the same text silently",
      "the teacher reads the text aloud twice", "students translate the text in pairs"],
     "jigsaw = แบ่งกันอ่านคนละส่วน แล้วแลกข้อมูลกัน",
     ["ไม่มีการแลกข้อมูล", "ไม่ใช่ jigsaw", "ไม่ใช่ jigsaw"],
     "jigsaw = ชิ้นส่วน → คนละส่วนแล้วต่อกัน", "solve"),
    ("TM5", "pre_reading", 5, "B1", "Which is the best example of a pre-reading activity?",
     ["predicting the content from the title and pictures", "answering detailed comprehension questions",
      "writing a summary of the whole text", "discussing the writer's final conclusion"],
     "pre-reading = ก่อนอ่าน เช่น ทำนายเนื้อหาจากชื่อเรื่อง",
     ["เป็น while-reading", "เป็น post-reading", "เป็น post-reading"],
     "pre = ก่อนอ่าน → predict / activate knowledge", "solve"),
    ("TM8", "differentiation", 6, "B2", "A teacher who gives students different tasks based on their levels is using ______.",
     ["differentiated instruction", "rote learning", "the lecture method", "norm-referenced testing"],
     "differentiated instruction = ปรับงานตามระดับผู้เรียน",
     ["rote learning = ท่องจำ", "lecture = บรรยาย", "norm-referenced เป็นการประเมิน ไม่ใช่การสอน"],
     "different tasks by level → differentiated", "solve"),
    ("TM8", "blooms", 6, "B2", "Which question best encourages higher-order thinking (Bloom's taxonomy)?",
     ["Why do you think the writer chose this ending?", "What is the name of the main character?",
      "When did the story take place?", "Who wrote this short story?"],
     "Why do you think... ต้องวิเคราะห์/ประเมิน (ขั้นสูง)",
     ["ถามจำ (ขั้นต่ำ)", "ถามจำ", "ถามจำ"],
     "Why / evaluate / create → higher-order · What/When/Who → recall", "narrow"),
    ("TM5", "scanning", 5, "B1", "Reading a text quickly to find a specific piece of information, such as a date, is called ______.",
     ["scanning", "skimming", "intensive reading", "extensive reading"], "scanning = กวาดหาข้อมูลเฉพาะ",
     ["skimming = อ่านเร็วหาใจความรวม", "intensive = อ่านละเอียด", "extensive = อ่านปริมาณมากเพื่อความเพลิน"],
     "specific info → scan · general idea → skim", "solve"),
    ("TM6", "controlled_practice", 6, "B2", "Which activity is the best example of controlled practice?",
     ["completing a gap-fill with the target verb forms", "a free discussion on any topic students like",
      "writing an essay on a topic of their choice", "a debate between two teams of students"],
     "controlled practice = ฝึกแบบควบคุมคำตอบ (gap-fill)",
     ["เป็น free practice", "เป็น free practice", "เป็น free practice"],
     "controlled = มีคำตอบที่ถูกตายตัว", "solve"),
    ("TM6", "ccq", 6, "B2", "To check understanding of \"used to\", the teacher asks, \"Does she do it now?\" This is a ______.",
     ["concept-checking question", "rhetorical question", "warm-up activity", "summative test item"],
     "CCQ = คำถามสั้นเช็กความเข้าใจความหมายของรูปภาษา",
     ["rhetorical ไม่ต้องการคำตอบ", "warm-up อยู่ต้นคาบและไม่ได้เช็กความหมาย", "ไม่ใช่ข้อสอบ"],
     "คำถามสั้นเช็กความหมาย → CCQ", "solve"),
    ("AS3", "cloze", 5, "B1", "A test in which every seventh word is deleted from a passage for students to fill in is a ______ test.",
     ["cloze", "dictation", "matching", "true/false"], "cloze test = ลบคำเป็นระยะให้เติม",
     ["dictation = เขียนตามคำบอก", "matching = จับคู่", "true/false = ถูก/ผิด"],
     "every nth word deleted → cloze", "solve"),
    ("TM8", "wait_time", 6, "B2", "Giving students a few seconds to think before they must answer a question is called ______.",
     ["wait time", "drilling", "echoing", "chaining"], "wait time = เวลารอหลังถามคำถาม",
     ["drilling = ฝึกซ้ำ", "echoing = ครูพูดซ้ำคำตอบ", "chaining = ส่งต่อคำถาม/ประโยคเป็นทอด ๆ"],
     "seconds to think → wait time", "solve"),
]
PR = [
    ("PR1", "response_request", 4, "A2", "A: Could you lend me your marker for a minute?\nB: ______",
     ["Sure, here you are.", "Yes, I could.", "No, I'm not.", "You're welcome."], "ตอบรับคำขอร้องและส่งของให้",
     ["Could you เป็นคำขอร้อง ไม่ได้ถามความสามารถ", "ไม่ได้ตอบคำถาม", "ใช้ตอบคำขอบคุณ"],
     "Could you...? → Sure / Of course / Sorry, I...", "solve"),
    ("PR1", "response_good_news", 4, "A2", "A: I passed the teacher exam!\nB: ______",
     ["Congratulations! You deserve it.", "Never mind. Better luck next time.", "I'm sorry to hear that news.", "Same to you, my friend."],
     "ข่าวดี → แสดงความยินดี",
     ["ใช้ปลอบเมื่อสอบตก", "ใช้กับข่าวร้าย", "ใช้ตอบคำอวยพร"],
     "ข่าวดี → Congratulations", "solve"),
    ("PR1", "do_you_mind", 6, "B1", "A: Do you mind if I borrow your stapler for a moment?\nB: ______",
     ["No, go ahead. It's on my desk.", "Yes, I do. Take it, please.", "I'm afraid I can borrow it.", "Yes, you do. It's mine."],
     "Do you mind...? ถ้าอนุญาตตอบ No (ไม่รังเกียจ) แล้วบอกว่าของอยู่ไหน",
     ["Yes, I do = รังเกียจ ขัดกับ Take it", "ไม่ได้ความหมาย", "ไม่ได้ตอบคำถาม"],
     "Do you mind → No = อนุญาต", "solve"),
    ("PR2", "interrupt_politely", 5, "B1", "Which expression is used to interrupt politely in a meeting?",
     ["Sorry to interrupt, but may I add something?", "Stop talking and listen to me right now.",
      "You're wrong, so let me speak instead.", "Be quiet, it's my turn to talk now."],
     "Sorry to interrupt, but... ขัดจังหวะอย่างสุภาพ",
     ["คำสั่ง ไม่สุภาพ", "ตำหนิ ไม่สุภาพ", "คำสั่ง ไม่สุภาพ"],
     "สุภาพ = Sorry / Excuse me + may I", "narrow"),
    ("PR3", "suggest_wait", 5, "B1", "A: Shall we start the meeting now?\nB: ______ Two teachers are still on their way.",
     ["Let's wait a few more minutes.", "Yes, we started at nine.", "That was a great meeting.", "No, I'm on my way."],
     "ยังมีคนมาไม่ถึง → เสนอให้รออีกสักครู่",
     ["ขัดกับคำถามที่ยังไม่เริ่ม", "ประชุมยังไม่เริ่ม", "ผู้พูดอยู่ในห้องแล้ว"],
     "ดูประโยคหลังช่อง (still on their way) → รอ", "narrow"),
    ("PR3", "correcting_politely", 5, "B1", "A: This report is due tomorrow, isn't it?\nB: ______ It's due next Friday.",
     ["Actually, no.", "Yes, it is.", "Of course, tomorrow.", "I think so too."],
     "Actually, no. = แก้ข้อมูลอย่างสุภาพ ตามด้วยข้อมูลที่ถูก",
     ["ขัดกับ next Friday", "ขัดกับ next Friday", "ขัดกับ next Friday"],
     "ประโยคหลังช่องขัดกับคำถาม → Actually, no.", "narrow"),
]
R1 = ("article", "Teacher Talking Time",
      "Teacher talking time (TTT) refers to the amount of time the teacher speaks during a lesson, while student talking time (STT) "
      "is the time learners spend speaking. In many classrooms, observers find that teachers talk for more than 70 percent of the "
      "lesson. Because learners need opportunities to use the language, most methodologists recommend reducing TTT and increasing STT.\n\n"
      "Reducing TTT, however, does not mean that teacher talk is useless. Clear explanations, good questions and natural conversation "
      "with the teacher provide valuable input. The aim is quality rather than quantity: teachers should avoid long, unnecessary "
      "explanations and instead use techniques such as pair work, concept-checking questions and wait time to give students more "
      "chances to speak.",
      [("RD1", "main_idea", 6, "B2", "What is the main idea of the passage?",
        ["Teachers should talk less but more effectively so students speak more.", "Teachers should stop talking completely during lessons.",
         "Student talking time is not important for language learning.", "Pair work is the only way to reduce teacher talking time."],
        "ลด TTT เพิ่ม STT แต่ teacher talk ที่มีคุณภาพยังมีค่า (quality rather than quantity)",
        ["ขัดกับ does not mean that teacher talk is useless", "ขัดกับ learners need opportunities", "pair work เป็นแค่หนึ่งในเทคนิค"],
        "ตัดตัวเลือกสุดโต่ง (completely, only, not important)", "strategy"),
       ("RD2", "detail", 5, "B1", "What do observers often find in classrooms?",
        ["Teachers talk for most of the lesson.", "Students talk more than their teachers.",
         "Lessons include too much pair work.", "Teachers ask far too many questions."],
        "teachers talk for more than 70 percent of the lesson",
        ["ตรงข้าม", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"],
        "observers find → ประโยคที่ 2", "narrow"),
       ("RD4", "vocab_in_context", 6, "B2", "The word \"input\" in the second paragraph refers to ______.",
        ["language that learners hear or read", "the marks that students receive", "a type of classroom equipment", "the length of time a lesson takes"],
        "input ในการเรียนภาษา = ภาษาที่ผู้เรียนได้ฟัง/อ่าน (เชื่อมกับ Krashen)",
        ["ไม่ใช่ความหมายในบริบท", "ไม่ใช่ความหมายในบริบท", "ไม่ใช่ความหมายในบริบท"],
        "explanations, questions, conversation provide ___ → ภาษาที่ได้รับ", "meaning"),
       ("RD3", "inference", 6, "B2", "Which technique does the writer suggest for increasing student talk?",
        ["using wait time after asking questions", "giving longer and more detailed explanations",
         "speaking to students only in Thai", "removing all pair work from lessons"],
        "use techniques such as pair work, concept-checking questions and wait time",
        ["ตรงข้ามกับ avoid long explanations", "ไม่ได้กล่าวถึง", "ตรงข้าม pair work เป็นเทคนิคที่แนะนำ"],
        "suggest → หาคำว่า should / instead use", "narrow")])
R2 = ("article", "Games in the Language Classroom",
      "Games are often seen as a reward at the end of a lesson rather than a serious learning activity. Yet well-designed language "
      "games can provide meaningful repetition, encourage participation from shy students and create a positive atmosphere. A simple "
      "guessing game, for example, may require students to ask dozens of questions using the same structure without the boredom of "
      "a traditional drill.\n\n"
      "The effectiveness of a game, however, depends on its design. If the language goal is unclear, or if only a few confident "
      "students take part, the game becomes entertainment rather than learning. Teachers should therefore choose games with a clear "
      "target structure, make sure everyone has a role, and finish with a short reflection on the language used.",
      [("RD1", "main_idea", 6, "B2", "What is the main idea of the passage?",
        ["Games can support learning if they are carefully designed.", "Games should only be used as a reward after lessons.",
         "Shy students do not enjoy language games at all.", "Traditional drills are always better than games."],
        "เกมมีประโยชน์ (ย่อหน้า 1) แต่ขึ้นกับการออกแบบ (ย่อหน้า 2)",
        ["ผู้เขียนค้านความคิดนี้", "ขัดกับ encourage participation from shy students", "ขัดกับ without the boredom of a traditional drill"],
        "Yet + however → ข้อดีมีเงื่อนไข", "strategy"),
       ("RD2", "detail", 5, "B1", "According to the passage, a guessing game can ______.",
        ["give repetition without boredom", "replace all grammar lessons", "make shy students leave the class", "reduce the use of target structures"],
        "ask dozens of questions using the same structure without the boredom of a traditional drill",
        ["ไม่ได้กล่าวถึง", "ตรงข้าม", "ตรงข้าม เกมใช้โครงสร้างซ้ำ"],
        "guessing game → ประโยคที่ยกตัวอย่าง", "narrow"),
       ("RD3", "inference", 6, "B2", "According to the writer, a game becomes \"entertainment rather than learning\" when ______.",
        ["its language goal is unclear", "every student has a clear role", "it ends with a short reflection", "it practises one target structure"],
        "If the language goal is unclear ... the game becomes entertainment rather than learning",
        ["เป็นสิ่งที่ผู้เขียนแนะนำให้ทำ", "เป็นสิ่งที่ผู้เขียนแนะนำให้ทำ", "เป็นสิ่งที่ผู้เขียนแนะนำให้ทำ"],
        "If ... → ผล ดูเงื่อนไขในประโยคเดียวกัน", "narrow"),
       ("RD4", "vocab_in_context", 6, "B2", "The word \"meaningful\" in the first paragraph is closest in meaning to ______.",
        ["having a real purpose", "very hard to understand", "extremely funny", "lasting a long time"],
        "meaningful repetition = การทำซ้ำที่มีจุดประสงค์ ไม่ใช่ซ้ำเปล่า ๆ",
        ["ไม่เข้ากับบริบท", "ไม่เข้ากับบริบท", "ไม่เข้ากับบริบท"],
        "meaningful vs boring drill → มีจุดประสงค์", "meaning")])

SECS = [["gr", "ไวยากรณ์ขั้นสูง"], ["vc", "คำศัพท์และ collocation"], ["ph", "สัทศาสตร์และภาษาศาสตร์"],
        ["tm", "วิธีสอนและการวัดผล"], ["pr", "บทสนทนาและการใช้ภาษา"], ["rd", "การอ่านเชิงวิชาการ"]]


def build_kr002():
    blocks = [("gr", GR), ("vc", VC), ("ph", PH), ("tm", TM), ("pr", PR)]
    total = sum(len(b) for _, b in blocks) + len(R1[3]) + len(R2[3])
    assert total == 50, total
    ks = key_plan(total, 2002)
    items, n = [], 0
    for sec, tuples in blocks:
        for t in tuples:
            d = item(f"KR-002-{n + 1:02d}", sec, t, ks[n], pool="course_mock")
            d["n"] = n + 1
            items.append(d)
            n += 1
    sets = []
    for gi, (ptype, title, body, qs) in enumerate((R1, R2)):
        its = []
        for t in qs:
            d = item(f"KR-002-{n + 1:02d}", "rd", t[:4] + (None,) + t[5:], ks[n], pool="course_mock")
            d["question"], d["n"] = t[4], n + 1
            its.append(d)
            n += 1
        sets.append({"group_id": f"KR-002-RD{gi + 1}", "section": "rd",
                     "passages": [{"passage_type": ptype, "title": title, "body": body}], "items": its})
    s = {"set_id": "KR-002", "exam": "kru_assistant_english_major_style", "version": 1, "created": "2026-11-28",
         "note": "EZPZ original 50-item mock for ครูผู้ช่วย ภาค ข วิชาเอกภาษาอังกฤษ (lesson K10). Not an official paper.",
         "minutes": 60, "pass_items": 30, "sections": SECS,
         "meta": {"mode": "pass", "title": "Mock ครูผู้ช่วย วิชาเอก 50 ข้อ", "src": "kru-mock", "goal": "สอบครูผู้ช่วย",
                  "bar": "Mock ครูผู้ช่วย ภาค ข วิชาเอกอังกฤษ · 50 ข้อ 60 นาที · เป้าหมาย 30 ข้อ (60%)",
                  "note": "ข้อสอบชุดนี้ EZPZ แต่งขึ้นใหม่ ไม่ซ้ำกับแบบฝึกในบท จำนวนข้อจริงแต่ละเขตต่างกัน ใช้ดูความพร้อมโดยรวม",
                  "pass_head": "ถึงเกณฑ์ 60% แล้ว", "pass_advice": "รักษาระดับด้วยการทวนหมวดที่ได้ % ต่ำสุด และทำ Mock ซ้ำแบบจับเวลาเข้มขึ้น 10%",
                  "near_head": "ใกล้ถึงเกณฑ์แล้ว", "near_advice": "ทวนบทของ 2 หมวดที่ได้ % ต่ำสุด แล้วทำ Mock ใหม่ภายใน 3 วัน",
                  "low_head": "ยังห่างจากเกณฑ์", "low_advice": "กลับไปทำแบบฝึกบท K02–K08 ให้ถูก 10/12 ก่อน หมวดเหล่านี้เก็บคะแนนได้เร็วที่สุด",
                  "near_from": 25, "error_note": "ข้อสอบ 50 ข้อคลาดเคลื่อนได้ประมาณ ±4 ข้อ",
                  "lessons": {"gr": "K02, K03, K04", "vc": "K05", "ph": "K06", "tm": "K07, K08", "pr": "K05", "rd": "K09"}},
         "items": items, "sets": sets}
    keys = [i["key"] for i in items] + [q["key"] for g in sets for q in g["items"]]
    print("KR-002 keys", {k: keys.count(k) for k in "ABCD"})
    (ROOT / "items" / "kru" / "KR-002.json").write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


K10_SHEET = """
# K10 เอกสารสรุป: Mock 50 ข้อ + กลยุทธ์ทำข้อสอบ + แผน 7 วันก่อนสอบ

## 1. Mock KR-002 (ขั้นถัดไปในบทนี้)

- 50 ข้อ 60 นาที เป้าหมาย **30 ข้อ (60%)**
- หมวด: ไวยากรณ์ 12 · คำศัพท์ 8 · สัทศาสตร์ 6 · วิธีสอนและการวัดผล 10 · บทสนทนา 6 · การอ่าน 8
- ทำรวดเดียว จับเวลาจริง ห้ามเปิดเอกสาร

## 2. กลยุทธ์ในห้องสอบ

| ลำดับ | หมวด | เวลาแนะนำ | เหตุผล |
|---|---|---|---|
| 1 | สัทศาสตร์ + วิธีสอน + การวัดผล | 12 นาที | กฎตายตัว ตอบเร็ว |
| 2 | ไวยากรณ์ + บทสนทนา | 18 นาที | หาตัวชี้แล้วตอบ |
| 3 | คำศัพท์ | 8 นาที | จำ collocation |
| 4 | การอ่าน | 15 นาที | ใช้เวลามากที่สุด ทำเป็นอย่างสุดท้าย |
| – | ทบทวน / ข้อที่ข้าม | 7 นาที | |

- **ไม่เว้นว่าง** ข้อสอบไม่หักคะแนน
- ข้อไหนเกิน 1 นาที ทำเครื่องหมายแล้วข้ามก่อน

## 3. อ่านผล Mock

| ผล | ทำต่อ |
|---|---|
| 30+ | ทวนหมวดต่ำสุด ทำ Mock ซ้ำโดยลดเวลาลง 10% |
| 25–29 | ทวน 2 หมวดต่ำสุดจากบทที่ลิงก์ในตาราง แล้วทำใหม่ใน 3 วัน |
| ต่ำกว่า 25 | กลับไปทำแบบฝึก K02–K08 ให้ถูก 10/12 ก่อน |

## 4. แผน 7 วันก่อนสอบ

| วัน | ทำ |
|---|---|
| 7 | Mock รอบแรก + จดหมวดต่ำสุด 2 หมวด |
| 6 | ทวนหมวดต่ำสุดที่ 1 (เอกสารสรุป + แบบฝึก) |
| 5 | ทวนหมวดต่ำสุดที่ 2 |
| 4 | ตาราง K07 วิธีสอน + K08 การวัดผล อ่านออกเสียง 2 รอบ |
| 3 | K06 สัทศาสตร์ + K09 อ่าน 2 บทความจับเวลา |
| 2 | Mock รอบสอง |
| 1 | อ่านเอกสารสรุปทุกบทแบบเร็ว นอนให้พอ เตรียมบัตรและเอกสาร |

## 5. เช็กลิสต์วันสอบ

- [ ] บัตรประจำตัวสอบ + บัตรประชาชน
- [ ] ตรวจห้องสอบและเวลาตามประกาศของเขต
- [ ] ทำหมวดที่ถนัดก่อน เก็บการอ่านไว้ท้าย
"""
K10_VIDEO = """
# K10 วิดีโอ: "Mock 50 ข้อ และแผน 7 วันสุดท้าย" (ยาวประมาณ 7 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย ตารางเวลาบนจอ
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่ม Mock 50 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "60 นาที 50 ข้อ ทำหมวดไหนก่อนมีผลกับคะแนน" | นาฬิกา 60:00 |
| 0:40–2:30 | ลำดับการทำ | สัทศาสตร์/วิธีสอนก่อน การอ่านท้ายสุด | ตารางเวลา |
| 2:30–4:00 | อ่านผล Mock | 3 ระดับและสิ่งที่ต้องทำต่อ | ตารางผล |
| 4:00–6:00 | แผน 7 วัน | ไล่ทีละวัน | ปฏิทิน 7 วัน |
| 6:00–7:00 | สรุป | "เริ่ม Mock ได้เลย ทำรวดเดียว จับเวลาจริง" | ปุ่ม "เริ่ม Mock" |

## สคริปต์ช่วงสาธิต (2:30–4:00)

"ถ้าได้ 27 ข้อ ให้ดูตารางรายหมวด สมมติว่าวิธีสอนได้ 50% และการอ่านได้ 50% กลับไปทำแบบฝึก K07 และ K09 อีกรอบ แล้วทำ Mock ใหม่ใน 3 วัน ไม่ต้องทวนทุกบท"

## โน้ตการผลิต
- Mock KR-002 เป็นข้อสอบที่ EZPZ แต่งใหม่ ไม่ซ้ำกับแบบฝึกในบท
"""


def main():
    write_lesson("K09", K09_RULES, K09_SHEET, K09_VIDEO,
                 reading_set("KRU-K09-P", "K09", [P1, P2], "untimed practice: 2 passages, 10 items, explanation after each item", 109),
                 reading_set("KRU-K09-M", "K09", [M1, M2], "timed: 2 passages, 8 items, 10 min 0 s total (75 s per item); pass 6/8", 209))
    write_lesson("K10", None, K10_SHEET, K10_VIDEO)
    build_kr002()


if __name__ == "__main__":
    main()
