"""KRU-ENG K01-K04: course intro (runs KR-001) + advanced grammar 1-3."""
from kr_common import write_lesson, sentence_set, MINI8, PRAC

# ---------------------------------------------------------------- K01
K01_SHEET = """
# K01 เอกสารสรุป: รู้จักข้อสอบครูผู้ช่วย ภาค ข วิชาเอกภาษาอังกฤษ

**เป้าหมายของคอร์สนี้:** ทำคะแนนวิชาเอกให้ถึง 60% ขึ้นไป โดยเก็บคะแนนจากหมวดที่ "ตอบได้จากโครงสร้าง" ก่อน (ไวยากรณ์ สัทศาสตร์ ศัพท์วิธีสอน) แล้วค่อยฝึกการอ่านเชิงวิชาการ

## 1. โครงสร้างการสอบครูผู้ช่วย

| ภาค | วิชา | คะแนน | เกณฑ์ผ่าน |
|---|---|---|---|
| ภาค ก | ความรู้ทั่วไป + ภาษาอังกฤษ (50 คะแนน ประมาณ 25 ข้อ) + วิชาอื่น | 200 | รวม 60% (120 คะแนน) ไม่มีเกณฑ์รายวิชา |
| ภาค ข | **วิชาเอก 100** · การจัดการเรียนการสอน 75 · กฎหมาย 25 | 200 | รวม 60% |
| ภาค ค | ประเมินความเหมาะสม (สัมภาษณ์ สาธิตการสอน แฟ้ม) | – | ต้องผ่านภาค ก และ ข ก่อน |

- จำนวนข้อวิชาเอกแต่ละปีแตกต่างตามประกาศของแต่ละเขต / กศจ. **ตรวจประกาศรับสมัครของเขตที่คุณสมัครเสมอ**
- คะแนนวิชาเอกคือ **ครึ่งหนึ่งของภาค ข** ถ้าวิชาเอกได้ 70+ จะช่วยดึงวิชาอื่นได้มาก

## 2. วิชาเอกภาษาอังกฤษออกอะไรบ้าง (จากแนวข้อสอบที่พบบ่อย)

| หมวด | ตัวอย่างเรื่อง | บทในคอร์ส |
|---|---|---|
| ไวยากรณ์ขั้นสูง | tense ซับซ้อน, if ทุกแบบ, inversion, relative clause, passive, reported speech | K02 K03 K04 |
| คำศัพท์ / collocation / pragmatics | คำศัพท์การศึกษา, คำที่ใช้คู่กัน, การตอบสนองในบทสนทนา, ความสุภาพ | K05 |
| สัทศาสตร์ / ภาษาศาสตร์ | การออกเสียง -ed / -s, stress, minimal pairs, หน่วยคำ | K06 |
| วิธีสอน | GTM, ALM, TPR, CLT, TBLT, PPP, scaffolding | K07 |
| การวัดผล / หลักสูตร | formative / summative, validity, 4 สาระของหลักสูตรแกนกลาง 2551 | K08 |
| การอ่านเชิงวิชาการ | บทความงานวิจัยการสอนภาษา, main idea, inference, คำศัพท์ในบริบท | K09 |

## 3. วิธีใช้คอร์สนี้

1. **ทำแบบวัดพื้นฐาน 30 ข้อ (ขั้นถัดไปในบทนี้)** ดูว่าหมวดไหนได้ % ต่ำสุด
2. เรียนตามลำดับ K02–K09 บทละประมาณ 45 นาที: วิดีโอ → เอกสารสรุป → แบบฝึก 12 ข้อ → Mini Test 8 ข้อ (ผ่าน 6/8)
3. หมวดที่อ่อนที่สุด ทำแบบฝึกซ้ำจนถูก 10/12 ขึ้นไป
4. ปิดท้ายด้วย **Mock 50 ข้อ 60 นาทีใน K10**

## 4. แผน 5 สัปดาห์

| สัปดาห์ | บท |
|---|---|
| 1 | K01 ภาพรวม + แบบวัด · K02 tense / if / subjunctive |
| 2 | K03 relative / inversion / agreement · K04 passive / verb patterns / reported speech |
| 3 | K05 คำศัพท์และ pragmatics · K06 สัทศาสตร์ |
| 4 | K07 แนวการสอน · K08 การวัดผลและหลักสูตร |
| 5 | K09 การอ่านเชิงวิชาการ · K10 Mock + แผน 7 วันก่อนสอบ |

## 5. เช็กลิสต์

- [ ] รู้ว่าวิชาเอกเป็น 100 จาก 200 คะแนนของภาค ข
- [ ] เปิดประกาศรับสมัครของเขตที่จะสมัคร ดูจำนวนข้อและขอบเขต
- [ ] ทำแบบวัดพื้นฐาน 30 ข้อ และจดหมวดที่ได้ % ต่ำสุด
"""

K01_VIDEO = """
# K01 วิดีโอ: "ครูผู้ช่วยเอกอังกฤษ ภาค ข ต้องเตรียมอะไร" (ยาวประมาณ 7 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย สไลด์ตารางคะแนน ตัวอย่างข้อสอบจากแบบวัดพื้นฐาน
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบวัดพื้นฐาน 30 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "ภาค ข วิชาเอกคือ **100 คะแนน ครึ่งหนึ่งของภาค ข** และยากกว่าภาษาอังกฤษภาค ก มาก ข่าวดีคือเกือบครึ่งของข้อสอบตอบได้จากโครงสร้าง ไม่ต้องแปลทั้งประโยค" | ตัวเลข 100/200 |
| 0:40–2:00 | ภาค ก ข ค | เกณฑ์ 60% รวม ไม่มีเกณฑ์รายวิชา ภาค ข ต้องผ่านก่อนไปภาค ค | ตารางภาค ก ข ค |
| 2:00–3:40 | 6 หมวดของวิชาเอก | ไล่ทีละหมวดพร้อมตัวอย่าง 1 ข้อ: ไวยากรณ์ คำศัพท์ สัทศาสตร์ วิธีสอน การวัดผล การอ่าน | การ์ด 6 ใบ |
| 3:40–5:30 | สาธิต 3 ข้อจากแบบวัด | คิดออกเสียง (ดูด้านล่าง) | ตัวจับเวลา |
| 5:30–6:20 | แผน 5 สัปดาห์ | บทละ 45 นาที ทำแบบฝึกให้ถูก 10/12 ก่อนไปบทถัดไป | ปฏิทิน 5 สัปดาห์ |
| 6:20–7:00 | สรุป + งานต่อไป | "ทำแบบวัดพื้นฐาน 30 ข้อ 40 นาที แล้วดูว่าหมวดไหนต่ำสุด" | ปุ่ม "เริ่มแบบวัด" |

## สคริปต์ช่วงสาธิต (3:40–5:30)

**ข้อ 1: ไวยากรณ์ (inversion)**
> *Hardly ______ the classroom when the fire alarm went off.*

"เห็น **Hardly** ขึ้นต้นประโยค ให้คิดว่ากริยาช่วยต้องมาก่อนประธาน และคู่กับ when + อดีต ใช้ past perfect ตอบ **had she entered** ไม่ต้องแปลเลย"

**ข้อ 2: สัทศาสตร์ (-ed)**
> *In which word is the -ed ending pronounced /ɪd/?*

"กฎเดียว: คำที่ลงท้ายด้วยเสียง t หรือ d เท่านั้นที่อ่าน /ɪd/ ตอบ **needed** ส่วน walked, watched อ่าน /t/ และ played อ่าน /d/"

**ข้อ 3: วิธีสอน (TPR)**
> *A teacher gives commands such as "Stand up"... students respond with actions.*

"คำสั่ง + ท่าทาง = **Total Physical Response** ข้อวิธีสอนส่วนใหญ่มีคำสำคัญ 1–2 คำที่ชี้ชื่อวิธี จำคำสำคัญของแต่ละวิธีให้ได้ใน K07"

## โน้ตการผลิต
- ข้อสอบทุกข้อ EZPZ แต่งขึ้นเอง ไม่ใช่ข้อสอบจริง
- โครงสร้างคะแนนตามข้อมูลที่ได้รับ ณ 27 พ.ย. 2569 ต้องเช็กกับประกาศปีล่าสุดก่อนเผยแพร่
"""

# ---------------------------------------------------------------- K02
K02_RULES = {
    "TA1": "อนาคตซับซ้อน: by + เวลาในอนาคต → will have + V3 · this time next week → will be + V-ing",
    "TA2": "past perfect (had + V3): เหตุการณ์ที่เกิดก่อนอีกเหตุการณ์ในอดีต (by the time / before / when + V2)",
    "TA3": "present perfect continuous (have been + V-ing): ทำต่อเนื่องจนถึงตอนนี้ เน้นระยะเวลา (all morning, how long, since/for)",
    "IF1": "if 3 แบบ + mixed: if + had V3 → would have V3 (อดีต) · if + had V3 → would + V1 + now (ผลปัจจุบัน) · unless = if ... not",
    "IF2": "if แบบกลับประโยค: Had I known = If I had known · Should you need = If you need · Were it = If it were",
    "SJ1": "subjunctive: insist / demand / suggest / recommend / it is vital / essential that + ประธาน + V1 ไม่ผัน",
    "SJ2": "wish / if only / it's (high) time: ปัจจุบัน → V2 · อดีต → had + V3 · it's time + ประธาน + V2",
}
K02_P = [
    ("TA2", "past_perfect", 6, "B2", "By the time the supervisor arrived, the teachers ______ the classroom.",
     ["had already cleaned", "have already cleaned", "will already clean", "already clean"],
     "by the time + V2 (arrived) → อีกเหตุการณ์เสร็จก่อนหน้านั้น ใช้ had + V3",
     ["present perfect ไม่ใช้คู่กับเหตุการณ์ในอดีตที่ระบุ", "อนาคต ขัดกับ arrived", "present simple ขัดกับเวลาอดีต"],
     "by the time + V2 → had + V3", "solve"),
    ("TA1", "future_perfect", 6, "B2", "By next March, the school ______ its new language lab.",
     ["will have opened", "has opened", "opened", "is opening"],
     "by + เวลาในอนาคต (next March) → เสร็จก่อนจุดนั้น ใช้ will have + V3",
     ["present perfect นับถึงตอนนี้ ไม่ใช่ถึงอนาคต", "อดีต ขัดกับ next March", "กำลังเกิด ไม่ได้บอกว่าเสร็จก่อนจุดเวลา"],
     "by + อนาคต → will have + V3", "solve"),
    ("TA3", "present_perfect_continuous", 6, "B2", "Ms. Nida looks tired because she ______ exam papers all morning.",
     ["has been marking", "marks", "had marked", "will mark"],
     "ทำต่อเนื่องมาทั้งเช้าจนถึงตอนนี้ (all morning) และเห็นผลตอนนี้ (looks tired) ใช้ has been + V-ing",
     ["present simple บอกกิจวัตร ไม่ใช่สิ่งที่ทำมาทั้งเช้า", "past perfect ต้องมีอีกเหตุการณ์ในอดีต", "อนาคต ขัดกับ looks tired"],
     "all morning + ผลตอนนี้ → have been V-ing", "solve"),
    ("TA2", "past_perfect", 5, "B1", "The students ______ the novel before they watched the film version.",
     ["had read", "have read", "are reading", "will have read"],
     "อ่านก่อนดู (before + V2) เหตุการณ์ที่เกิดก่อนในอดีตใช้ had + V3",
     ["present perfect ไม่ใช้กับลำดับเหตุการณ์ในอดีต", "present continuous ขัดกับ watched", "อนาคต ขัดกับ watched"],
     "before + V2 → อีกฝั่ง had + V3", "solve"),
    ("IF1", "mixed_conditional", 7, "C1", "If she had studied linguistics at university, she ______ a phonetics expert now.",
     ["would be", "would have been", "will be", "had been"],
     "เงื่อนไขในอดีต (had studied) แต่ผลอยู่ปัจจุบัน (now) เป็น mixed conditional ใช้ would + V1",
     ["would have been เป็นผลในอดีต ขัดกับ now", "will ใช้กับ if แบบที่ 1", "had been ใช้ในประโยค if ไม่ใช่ประโยคผล"],
     "เห็น now ในประโยคผล → would + V1 แม้ if จะเป็น had V3", "solve"),
    ("IF2", "inverted_conditional", 7, "C1", "______ the principal approve the plan, we will start the reading club next term.",
     ["Should", "Would", "Had", "Were"],
     "Should + ประธาน + V1 = If ... (แบบที่ 1) ผลเป็น will start",
     ["would ไม่ขึ้นต้นประโยคเงื่อนไข", "Had ต้องตามด้วย V3 และผลเป็น would have", "Were ต้องตามด้วย to V หรือคำนาม/คุณศัพท์"],
     "ผลเป็น will + กริยาตามด้วย V1 → Should", "solve"),
    ("IF2", "inverted_conditional", 7, "C1", "______ I known about the workshop, I would have registered.",
     ["Had", "Have", "Did", "Should"],
     "Had + ประธาน + V3 = If I had known ผลเป็น would have + V3",
     ["Have ไม่ใช้กลับประโยคเงื่อนไข", "Did ใช้กับคำถาม ไม่ใช่เงื่อนไข", "Should ใช้กับ if แบบที่ 1 ตามด้วย V1"],
     "เห็น V3 (known) + would have → Had", "solve"),
    ("SJ1", "subjunctive", 7, "B2", "The committee insisted that the new teacher ______ a lesson plan every week.",
     ["submit", "submits", "will submit", "is submitting"],
     "insist that + ประธาน + V1 ไม่เติม s (subjunctive)",
     ["เติม s ตามประธานเอกพจน์ แต่โครงสร้างนี้ไม่ผัน", "ไม่ใช้ will หลัง insist that", "ไม่ใช้รูป continuous ในโครงสร้างนี้"],
     "insist / demand / suggest that → V1 เปล่า", "solve"),
    ("SJ2", "wish", 6, "B2", "I wish I ______ more time to prepare for the demonstration lesson yesterday.",
     ["had had", "have", "had", "would have"],
     "wish เรื่องในอดีต (yesterday) ใช้ had + V3 → had had",
     ["wish ไม่ใช้ V1", "had (V2) ใช้กับ wish เรื่องปัจจุบัน", "would have ไม่ใช้หลัง wish ในความหมายนี้"],
     "wish + อดีต → had V3", "solve"),
    ("SJ2", "its_time", 6, "B2", "It's high time the school ______ its outdated textbooks.",
     ["replaced", "replace", "replaces", "will replace"],
     "It's (high) time + ประธาน + V2 แปลว่าถึงเวลาที่ควรทำแล้ว",
     ["V1 ไม่ใช้หลัง it's time + ประธาน", "present simple ไม่ใช้ในโครงสร้างนี้", "ไม่ใช้ will"],
     "it's time + ประธาน → V2", "solve"),
    ("TA1", "future_continuous", 5, "B1", "This time next week, we ______ the national exam.",
     ["will be taking", "take", "have taken", "took"],
     "this time next week = กำลังทำอยู่ ณ จุดเวลาในอนาคต ใช้ will be + V-ing",
     ["present simple ไม่บอกว่ากำลังทำ ณ จุดนั้น", "present perfect ขัดกับ next week", "อดีต ขัดกับ next week"],
     "this time + อนาคต → will be V-ing", "solve"),
    ("IF1", "unless", 5, "B1", "Unless the students ______ the instructions carefully, they will make mistakes.",
     ["read", "don't read", "will read", "would read"],
     "unless = if ... not ซึ่งปฏิเสธอยู่แล้ว ประโยคเงื่อนไขแบบที่ 1 ใช้ present simple",
     ["ปฏิเสธซ้อน (unless + don't)", "ไม่ใช้ will ในประโยคเงื่อนไข", "would ไม่ใช้ในประโยคเงื่อนไข"],
     "unless ปฏิเสธในตัว → ห้ามมี not ซ้ำ", "solve"),
]
K02_M = [
    ("TA2", "past_perfect", 6, "B2", "When I got to the meeting room, the presentation ______.",
     ["had already started", "has already started", "already starts", "will have started"],
     "มาถึงตอนที่การนำเสนอเริ่มไปแล้ว เหตุการณ์ที่เกิดก่อนในอดีตใช้ had + V3",
     ["present perfect ไม่ใช้กับ when + V2", "present simple ขัดกับ got", "อนาคต ขัดกับ got"],
     "when + V2 แล้วอีกเรื่องเกิดก่อน → had V3", "solve"),
    ("TA1", "future_perfect", 6, "B2", "By 2030, the ministry ______ English teachers to every primary school.",
     ["will have sent", "has sent", "sends", "sent"],
     "by + ปีในอนาคต ใช้ will have + V3",
     ["นับถึงปัจจุบัน ไม่ใช่ถึง 2030", "present simple ไม่บอกการเสร็จก่อนจุดเวลา", "อดีต ขัดกับ 2030"],
     "by + อนาคต → will have V3", "solve"),
    ("TA3", "present_perfect_continuous", 6, "B2", "How long ______ English at this school?",
     ["have you been teaching", "are you teaching", "do you teach", "had you taught"],
     "How long ถามระยะเวลาที่ทำมาจนถึงตอนนี้ ใช้ have been + V-ing",
     ["continuous ปัจจุบันไม่ใช้กับ how long", "present simple ไม่ใช้ถามระยะเวลาสะสม", "past perfect ต้องมีจุดอ้างอิงในอดีต"],
     "How long + ยังทำอยู่ → have been V-ing", "solve"),
    ("IF1", "conditional_3", 6, "B2", "If the projector hadn't broken, the lesson ______ much more smoothly.",
     ["would have gone", "would go", "will go", "had gone"],
     "if + had V3 (อดีต) → ผล would have + V3",
     ["would + V1 ใช้กับ if แบบที่ 2", "will ใช้กับ if แบบที่ 1", "had gone ไม่ใช่รูปของประโยคผล"],
     "if had V3 → would have V3", "solve"),
    ("IF2", "inverted_conditional", 7, "C1", "______ you need any help with the software, please contact the IT office.",
     ["Should", "Had", "Were", "Would"],
     "Should you need = If you need (เงื่อนไขที่อาจเกิด) ตามด้วยคำสั่ง please contact",
     ["Had ต้องตามด้วย V3", "Were ต้องตามด้วย to V / คำนาม", "Would ไม่ขึ้นต้นประโยคเงื่อนไข"],
     "Should + ประธาน + V1 = If", "solve"),
    ("SJ1", "subjunctive", 7, "B2", "It is vital that each candidate ______ on time for the interview.",
     ["arrive", "arrives", "arrived", "will arrive"],
     "It is vital that + ประธาน + V1 ไม่ผัน",
     ["เติม s แต่โครงสร้างนี้ไม่ผัน", "อดีตไม่ใช้ในโครงสร้างนี้", "ไม่ใช้ will"],
     "vital / essential / important that → V1", "solve"),
    ("SJ2", "if_only", 6, "B2", "If only the students ______ more attention in class now!",
     ["paid", "pay", "had paid", "will pay"],
     "if only เรื่องปัจจุบัน (now) ใช้ V2",
     ["V1 ไม่ใช้หลัง if only", "had paid เป็นเรื่องอดีต ขัดกับ now", "ไม่ใช้ will"],
     "wish / if only + now → V2", "solve"),
    ("IF2", "inverted_conditional", 7, "C1", "Were the budget larger, the school ______ more native-speaker teachers.",
     ["would hire", "will hire", "hires", "had hired"],
     "Were the budget larger = If the budget were larger (แบบที่ 2) ผลเป็น would + V1",
     ["will ใช้กับ if แบบที่ 1", "present simple ไม่ใช่รูปของประโยคผล", "had hired ไม่ใช่รูปของประโยคผล"],
     "Were + ประธาน = if แบบ 2 → would V1", "solve"),
]
K02_SHEET = """
# K02 เอกสารสรุป: ไวยากรณ์ขั้นสูง 1 tense ซับซ้อน · if ทุกแบบ · subjunctive

**หลักคิด:** ข้อไวยากรณ์ภาค ข ยาวและดูยาก แต่เกือบทุกข้อมี **ตัวชี้** 1 คำ (by + อนาคต, by the time, now, Had, Should, insist that) เจอตัวชี้แล้วตอบได้ทันที

## 1. Tense ซับซ้อน (TA1–TA3)

| ตัวชี้ | ใช้ | ตัวอย่าง |
|---|---|---|
| by + อนาคต (by 2030, by next March) | **will have + V3** | By 2030, we **will have trained** 500 teachers. |
| this time next week / at 9 tomorrow | **will be + V-ing** | This time next week, I **will be taking** the exam. |
| by the time / before / when + V2 (เรื่องที่เกิดก่อน) | **had + V3** | When I arrived, the class **had started**. |
| all morning, how long, since/for + ยังทำอยู่ | **have been + V-ing** | She **has been marking** papers all morning. |

## 2. If ทุกแบบ (IF1, IF2)

| แบบ | ประโยค if | ประโยคผล |
|---|---|---|
| 1 เป็นไปได้ | if + V1 / unless + V1 | will + V1 |
| 2 สมมติปัจจุบัน | if + V2 (were) | would + V1 |
| 3 สมมติอดีต | if + had V3 | would have + V3 |
| mixed | if + had V3 | would + V1 **+ now** |

**กลับประโยค (ตัด if):** Should you need = If you need · Were it = If it were · Had I known = If I had known

## 3. Subjunctive และ wish (SJ1, SJ2)

- insist / demand / suggest / recommend / it is essential / vital / important **that + ประธาน + V1** (ไม่เติม s ไม่ใส่ will)
- wish / if only: ปัจจุบัน → **V2** · อดีต → **had + V3**
- It's (high) time + ประธาน + **V2**

## 4. กับดักที่เจอบ่อย

| กับดัก | วิธีจับ |
|---|---|
| unless + don't | unless ปฏิเสธในตัว ห้ามมี not ซ้ำ |
| เห็น had V3 แล้วตอบ would have ทันที | ดูว่าประโยคผลมี now หรือไม่ ถ้ามี → would + V1 (mixed) |
| insist that she **submits** | subjunctive ไม่เติม s |
| wish + yesterday แต่ตอบ V2 | อดีตต้อง had + V3 |

## 5. เช็กลิสต์

- [ ] แยก will have V3 กับ will be V-ing ได้
- [ ] รู้ 4 แบบของ if และ mixed
- [ ] กลับประโยค Should / Were / Had ได้
- [ ] จำโครงสร้าง that + V1 และ wish / it's time
"""
K02_VIDEO = """
# K02 วิดีโอ: "Tense และ If ภาค ข: หาตัวชี้คำเดียวแล้วตอบ" (ยาวประมาณ 10 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย กระดานไทม์ไลน์ ประโยคตัวอย่างในบริบทโรงเรียน
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 12 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "ข้อ tense ภาค ข ยาวแต่มีตัวชี้คำเดียวเสมอ วันนี้ฝึกหาตัวชี้ 7 แบบ" | ประโยคยาวที่ตัวชี้สว่างขึ้น |
| 0:40–3:00 | Tense ซับซ้อน (TA1–TA3) | ไทม์ไลน์ 4 แบบ: will have V3, will be V-ing, had V3, have been V-ing | ไทม์ไลน์ |
| 3:00–5:30 | If ทุกแบบ (IF1, IF2) | ตาราง 3 แบบ + mixed และการกลับประโยค Should / Were / Had | ตาราง if |
| 5:30–7:00 | Subjunctive และ wish (SJ1, SJ2) | that + V1 ไม่ผัน, wish ปัจจุบัน / อดีต, it's time + V2 | การ์ดคำกริยา insist, demand, suggest |
| 7:00–9:20 | สาธิต 3 ข้อแบบคิดออกเสียง | ดูด้านล่าง | ตัวจับเวลา |
| 9:20–10:00 | สรุป + งานต่อไป | "หาตัวชี้ก่อนอ่านทั้งประโยค ต่อไปแบบฝึก 12 ข้อ แล้ว Mini Test 8 ข้อ" | ปุ่ม "เริ่มแบบฝึก" |

## สคริปต์ช่วงสาธิต (7:00–9:20)

**ข้อ 1: mixed conditional**
> *If she had studied linguistics at university, she ______ a phonetics expert now.*

"เห็น had studied หลายคนตอบ would have been ทันที แต่ท้ายประโยคมี **now** ผลอยู่ปัจจุบัน จึงเป็น mixed ตอบ **would be**"

**ข้อ 2: กลับประโยค**
> *______ the principal approve the plan, we will start the reading club next term.*

"ไม่มี if แต่มีกริยา approve เป็น V1 และผลเป็น will ตัวเดียวที่ขึ้นต้นแล้วตามด้วย V1 ได้คือ **Should**"

**ข้อ 3: wish อดีต**
> *I wish I ______ more time to prepare for the demonstration lesson yesterday.*

"wish + **yesterday** = อดีต ใช้ had + V3 กริยาคือ have จึงได้ **had had** ดูแปลกแต่ถูก"

## โน้ตการผลิต
- ทุกข้อเป็นข้อที่ EZPZ แต่งเอง ไม่ได้มาจากข้อสอบจริง
- กฎ TA และ IF ต่อยอดจาก TOEIC Foundation L05 และ ก.พ. G08
"""

# ---------------------------------------------------------------- K03
K03_RULES = {
    "RC1": "who (ประธาน) / whom (กรรม) / whose + คำนาม / which (สิ่งของ) · ตัดอนุประโยคแทรกออกก่อนตัดสิน",
    "RC2": "non-defining (มี , คั่น) ห้ามใช้ that · บุพบท + whom / which (to whom, in which)",
    "RC3": "ลดรูป relative clause: ผู้กระทำ → V-ing (students taking part) · ถูกกระทำ → V3 (the book published by...)",
    "IV1": "คำปฏิเสธ/จำกัดขึ้นต้น (Never, Seldom, Hardly, Not only, Only after, No sooner) → กริยาช่วย + ประธาน · No sooner ... than",
    "IV2": "so + คุณศัพท์/กริยาวิเศษณ์ + that · such (a/an) + คุณศัพท์ + คำนาม + that",
    "AG1": "each / every / either / neither (of) → กริยาเอกพจน์ · either/neither ... or/nor → ผันตามคำนามที่ชิดกริยา",
    "AG2": "the number of + พหูพจน์ → กริยาเอกพจน์ · a number of + พหูพจน์ → กริยาพหูพจน์",
    "AG3": "A as well as / along with / together with B → ผันตาม A (ตัวหน้า)",
}
K03_P = [
    ("RC1", "relative_whose", 5, "B1", "The teacher ______ classroom we visited uses many group activities.",
     ["whose", "who", "whom", "which"],
     "ช่องว่างตามด้วยคำนาม classroom แสดงความเป็นเจ้าของ ใช้ whose",
     ["who ตามด้วยกริยา ไม่ใช่คำนาม", "whom เป็นกรรม ไม่ตามด้วยคำนาม", "which ใช้กับสิ่งของ"],
     "___ + คำนาม → whose", "solve"),
    ("RC2", "preposition_relative", 7, "B2", "The professor to ______ I sent my thesis has not replied yet.",
     ["whom", "who", "that", "which"],
     "หลังบุพบท (to) ใช้ whom สำหรับคน",
     ["who ใช้หลังบุพบทไม่ได้", "that ใช้หลังบุพบทไม่ได้", "which ใช้กับสิ่งของ"],
     "บุพบท + คน → whom", "solve"),
    ("RC3", "reduced_relative", 6, "B2", "Students ______ in the speech contest must register by Friday.",
     ["taking part", "took part", "are taking part", "take part"],
     "ลดรูปจาก Students who are taking part ... ผู้กระทำ → V-ing",
     ["V2 ทำให้ประโยคมีกริยาแท้ 2 ตัว", "ซ้อนกริยาแท้กับ must register", "ซ้อนกริยาแท้กับ must register"],
     "ประโยคมีกริยาแท้แล้ว (must register) → ช่องเป็น V-ing / V3", "solve"),
    ("RC3", "reduced_relative", 6, "B2", "The textbook ______ by the ministry is used in all schools.",
     ["published", "publishing", "which publishing", "publishes"],
     "หนังสือถูกตีพิมพ์ (by the ministry) ลดรูปถูกกระทำ → V3",
     ["V-ing เป็นผู้กระทำ แต่หนังสือไม่ได้ตีพิมพ์เอง", "which + V-ing ผิดโครงสร้าง", "ซ้อนกริยาแท้กับ is used"],
     "เห็น by + ผู้ทำ → V3", "solve"),
    ("IV1", "inversion_never", 6, "B2", "Never ______ such a motivated class.",
     ["have I taught", "I have taught", "I taught", "did I taught"],
     "Never ขึ้นต้น → กริยาช่วยมาก่อนประธาน have I taught",
     ["ไม่ได้สลับกริยาช่วย", "ไม่ได้สลับ", "did ต้องตามด้วย V1 ไม่ใช่ V2"],
     "Never / Seldom / Rarely ขึ้นต้น → สลับ", "solve"),
    ("IV1", "inversion_not_only", 7, "B2", "Not only ______ English, but she also teaches French.",
     ["does she teach", "she teaches", "teaches she", "she does teach"],
     "Not only ขึ้นต้น → สลับ ใช้ does + ประธาน + V1",
     ["ไม่ได้สลับ", "สลับกริยาแท้โดยไม่มีกริยาช่วยไม่ได้", "ไม่ได้สลับ (does อยู่หลังประธาน)"],
     "Not only ขึ้นต้น → do/does/did + ประธาน", "solve"),
    ("IV1", "no_sooner_than", 7, "C1", "No sooner had the bell rung ______ the students rushed out.",
     ["than", "when", "then", "that"],
     "No sooner ... than เป็นคู่คงที่",
     ["when ใช้คู่กับ Hardly / Scarcely", "then ไม่ใช่คำเชื่อมในโครงสร้างนี้", "that ไม่ใช้คู่กับ No sooner"],
     "No sooner → than · Hardly → when", "solve"),
    ("IV2", "so_that", 5, "B1", "The test was ______ difficult that half of the class failed.",
     ["so", "such", "too", "very"],
     "so + คุณศัพท์ (difficult) + that",
     ["such ต้องตามด้วยคำนาม", "too ไม่ใช้คู่กับ that", "very ไม่ใช้คู่กับ that แสดงผล"],
     "คุณศัพท์เดี่ยว + that → so", "solve"),
    ("IV2", "such_that", 5, "B1", "It was ______ an interesting lecture that nobody left early.",
     ["such", "so", "too", "very"],
     "such + a/an + คุณศัพท์ + คำนาม + that",
     ["so ไม่วางหน้า a/an + คำนาม", "too ไม่ใช้คู่กับ that", "very ไม่วางหน้า a/an"],
     "มี a/an + คำนาม → such", "solve"),
    ("AG2", "the_number_of", 6, "B2", "The number of students in each class ______ increased this year.",
     ["has", "have", "are", "were"],
     "The number of ... ประธานคือ number (เอกพจน์) ใช้ has",
     ["have ผันตาม students ซึ่งไม่ใช่ประธาน", "are ไม่เข้ากับ increased (ต้องเป็น has/have)", "were ผิดทั้งพจน์และรูป"],
     "The number of → เอกพจน์ · A number of → พหูพจน์", "solve"),
    ("AG3", "as_well_as", 6, "B2", "The principal, as well as the teachers, ______ attending the seminar.",
     ["is", "are", "were", "have"],
     "as well as ไม่นับรวม ผันตามประธานตัวหน้า (the principal เอกพจน์)",
     ["ผันตาม teachers ซึ่งเป็นส่วนเสริม", "ผันตาม teachers และผิดกาล", "have + attending ผิดโครงสร้าง"],
     "as well as / along with → ดูตัวหน้า", "solve"),
    ("AG1", "each_of", 5, "B1", "Each of the new teachers ______ a mentor during the first year.",
     ["receives", "receive", "are receiving", "have received"],
     "Each of + พหูพจน์ → กริยาเอกพจน์",
     ["ไม่เติม s ทั้งที่ประธานคือ each", "are เป็นพหูพจน์", "have เป็นพหูพจน์"],
     "each / every / one of → เอกพจน์", "solve"),
]
K03_M = [
    ("RC1", "relative_whom", 6, "B2", "The student ______ I recommended for the scholarship has been accepted.",
     ["whom", "which", "whose", "what"],
     "ช่องเป็นกรรมของ recommended (I recommended him) ใช้ whom",
     ["which ใช้กับสิ่งของ", "whose ต้องตามด้วยคำนาม", "what ไม่ใช้ต่อจากคำนาม"],
     "มีประธานใหม่ตามหลัง (I) → ช่องเป็นกรรม whom", "solve"),
    ("RC2", "nondefining", 5, "B1", "My mentor, ______ has taught for 20 years, gave me useful advice.",
     ["who", "that", "whom", "which"],
     "มีจุลภาคคั่น ใช้ who (คน เป็นประธานของ has taught)",
     ["that ใช้หลังจุลภาคไม่ได้", "whom เป็นกรรม แต่ช่องนี้เป็นประธาน", "which ใช้กับสิ่งของ"],
     ", + คน + กริยา → who", "solve"),
    ("RC3", "reduced_relative", 6, "B2", "Anyone ______ to join the trip should sign the form.",
     ["wishing", "wished", "wishes", "to wishing"],
     "ลดรูปจาก Anyone who wishes → wishing (ผู้กระทำ)",
     ["V3 แปลว่าถูกกระทำ", "ซ้อนกริยาแท้กับ should sign", "to + V-ing ผิดโครงสร้าง"],
     "ประโยคมีกริยาแท้แล้ว → V-ing", "solve"),
    ("IV1", "only_after", 7, "C1", "Only after the results were announced ______ how well they had done.",
     ["did the students realise", "the students realised", "the students did realise", "realised the students"],
     "Only after ... ขึ้นต้น → สลับในประโยคหลัก did + ประธาน + V1",
     ["ไม่ได้สลับ", "ไม่ได้สลับ", "สลับกริยาแท้โดยไม่มี did ไม่ได้"],
     "Only after / Only when ขึ้นต้น → สลับในประโยคหลัก", "solve"),
    ("IV1", "seldom", 6, "B2", "Seldom ______ late for class.",
     ["is Mr. Tom", "Mr. Tom is", "Mr. Tom was", "has Mr. Tom"],
     "Seldom ขึ้นต้น → is + ประธาน",
     ["ไม่ได้สลับ", "ไม่ได้สลับ", "has + late ผิดโครงสร้าง ต้องเป็น has been"],
     "Seldom ขึ้นต้น → สลับ", "solve"),
    ("AG1", "either_or", 6, "B2", "Either the students or the teacher ______ to clean the board.",
     ["has", "have", "are", "were"],
     "either ... or → ผันตามคำนามที่ชิดกริยา (the teacher เอกพจน์)",
     ["ผันตาม students ซึ่งอยู่ไกล", "are พหูพจน์ และ are to clean ไม่ใช่ความหมายนี้", "were พหูพจน์ และผิดกาล"],
     "either/neither ... or/nor → ดูตัวที่ชิดกริยา", "solve"),
    ("AG2", "a_number_of", 6, "B2", "A number of parents ______ concerns about the new homework policy.",
     ["have raised", "has raised", "is raising", "raises"],
     "A number of + พหูพจน์ = หลาย ... → กริยาพหูพจน์",
     ["has เอกพจน์ (ใช้กับ The number of)", "is เอกพจน์", "เติม s เอกพจน์"],
     "A number of → พหูพจน์", "solve"),
    ("IV2", "so_that", 5, "B1", "The instructions were ______ clear that every student finished on time.",
     ["so", "such", "too", "enough"],
     "so + คุณศัพท์ (clear) + that",
     ["such ต้องตามด้วยคำนาม", "too ไม่ใช้คู่กับ that", "enough วางหลังคุณศัพท์ และไม่ใช้คู่กับ that"],
     "คุณศัพท์เดี่ยว + that → so", "solve"),
]
K03_SHEET = """
# K03 เอกสารสรุป: ไวยากรณ์ขั้นสูง 2 relative clause · inversion · subject-verb agreement

**หลักคิด:** สามเรื่องนี้ออกบ่อยที่สุดในภาค ข และตอบได้จาก **ตำแหน่ง** ของช่องว่าง ไม่ต้องแปลทั้งประโยค

## 1. Relative clause (RC1–RC3)

| ช่องว่างตามด้วย | ใช้ |
|---|---|
| กริยา (คนเป็นประธาน) | **who** |
| ประธาน + กริยา (คนเป็นกรรม) | **whom** |
| คำนาม | **whose** |
| สิ่งของ | **which** (หรือ that ถ้าไม่มี , คั่น) |
| หลังบุพบท | to **whom** / in **which** (ห้าม who / that) |

- **มีอนุประโยคแทรก** (the committee believed, I think) ตัดออกก่อนแล้วค่อยดูตำแหน่ง
- **ลดรูป:** ทำเอง → V-ing (students *taking part*) · ถูกทำ → V3 (the book *published* by...)

## 2. Inversion (IV1, IV2)

| ขึ้นต้นด้วย | โครงสร้าง |
|---|---|
| Never / Seldom / Rarely / Hardly / Not only | กริยาช่วย + ประธาน (have I, does she, is he) |
| Only after / Only when + อนุประโยค | สลับใน**ประโยคหลัก** |
| No sooner had ... | **than** ... |
| Hardly / Scarcely had ... | **when** ... |
| so + คุณศัพท์ + that · such (a/an) + คุณศัพท์ + คำนาม + that | |

## 3. Subject-verb agreement (AG1–AG3)

| ประธาน | กริยา |
|---|---|
| each / every / one of + พหูพจน์ | เอกพจน์ |
| the number of + พหูพจน์ | เอกพจน์ |
| a number of + พหูพจน์ | พหูพจน์ |
| either A or B / neither A nor B | ตาม **B** (ตัวที่ชิดกริยา) |
| A as well as / along with B | ตาม **A** |

## 4. เช็กลิสต์

- [ ] ตัดอนุประโยคแทรกออกก่อนเลือก who / whom
- [ ] หลังบุพบทใช้ whom / which เท่านั้น
- [ ] จำคู่ No sooner ... than และ Hardly ... when
- [ ] แยก the number of กับ a number of ได้
"""
K03_VIDEO = """
# K03 วิดีโอ: "Relative, Inversion, Agreement: ดูตำแหน่งแล้วตอบ" (ยาวประมาณ 10 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย กระดาน doodle แยกส่วนประโยคด้วยสี
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 12 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "who หรือ whom? ไม่ต้องจำกฎยาว ดูแค่ว่าหลังช่องว่างเป็นอะไร" | ช่องว่าง + ลูกศรชี้คำถัดไป |
| 0:40–3:20 | Relative clause (RC1–RC3) | ตาราง 5 แถว + การลดรูป V-ing / V3 | ตารางสี |
| 3:20–5:40 | Inversion (IV1, IV2) | คำขึ้นต้นที่ต้องสลับ, No sooner/than, Hardly/when, so/such | การ์ดคำขึ้นต้น |
| 5:40–7:00 | Agreement (AG1–AG3) | 5 แบบที่ชอบหลอก | ตาชั่งประธาน-กริยา |
| 7:00–9:20 | สาธิต 3 ข้อแบบคิดออกเสียง | ดูด้านล่าง | ตัวจับเวลา |
| 9:20–10:00 | สรุป + งานต่อไป | "ดูตำแหน่ง ตัดส่วนแทรก ต่อไปแบบฝึก 12 ข้อ" | ปุ่ม "เริ่มแบบฝึก" |

## สคริปต์ช่วงสาธิต (7:00–9:20)

**ข้อ 1: บุพบท + whom**
> *The professor to ______ I sent my thesis has not replied yet.*

"หน้าช่องว่างมี **to** หลังบุพบทใช้ได้แค่ whom กับ which คนจึงตอบ **whom**"

**ข้อ 2: No sooner**
> *No sooner had the bell rung ______ the students rushed out.*

"No sooner คู่กับ **than** เสมอ คนชอบตอบ when เพราะแปลว่า 'เมื่อ' แต่ when คู่กับ Hardly"

**ข้อ 3: the number of**
> *The number of students in each class ______ increased this year.*

"ประธานจริงคือ **the number** ตัวเดียว ใช้ **has** ไม่ใช่ have ถ้าเป็น A number of ค่อยใช้ have"

## โน้ตการผลิต
- ทุกข้อเป็นข้อที่ EZPZ แต่งเอง
- กฎ AG ต่อยอดจาก TOEIC Foundation L08 และ ก.พ. G04
"""

# ---------------------------------------------------------------- K04
K04_RULES = {
    "PV1": "passive: be + V3 ทุกกาล (will be V3, must be V3, has been V3, is being V3) · ผู้รับการกระทำเป็นประธาน",
    "PV2": "causative: have/get + สิ่งของ + V3 (have it repaired) · make/let + คน + V1 · get + คน + to V",
    "PV3": "passive รายงาน: It is said/believed that + ประโยค · ประธาน + is said to + V1 / to have + V3",
    "VP1": "กริยา + to V (decide, plan, refuse, hope, agree) · กริยา + V-ing (avoid, enjoy, suggest, consider, finish)",
    "VP2": "remember/forget/stop/try: + to V = สิ่งที่ต้องทำ/จุดประสงค์ · + V-ing = เรื่องที่ทำไปแล้ว",
    "VP3": "used to + V1 (เคยทำในอดีต) · be/get used to + V-ing / คำนาม (คุ้นเคย)",
    "RS1": "reported speech: กริยาเล่าเป็นอดีต → ถอยกาล (V1→V2, V2→had V3, will→would) · yesterday → the day before",
    "RS2": "reported question: ใช้ลำดับประโยคบอกเล่า (where I had studied) · Yes/No question → if / whether",
}
K04_P = [
    ("PV1", "passive_future", 5, "B1", "The new curriculum ______ next year.",
     ["will be introduced", "will introduce", "is introducing", "has introduced"],
     "หลักสูตรถูกนำมาใช้ (ถูกกระทำ) ในอนาคต will be + V3",
     ["active: หลักสูตรนำตัวเองมาใช้ไม่ได้", "active และกาลไม่ตรง", "active และขัดกับ next year"],
     "ประธานทำเองไม่ได้ → be + V3", "solve"),
    ("PV1", "passive_modal", 5, "B1", "The exam papers must ______ before Friday.",
     ["be marked", "mark", "marked", "be marking"],
     "กระดาษคำตอบถูกตรวจ modal + be + V3",
     ["active: กระดาษตรวจเองไม่ได้", "must ตามด้วย V1 เท่านั้น", "be + V-ing เป็นผู้ทำ"],
     "modal + be + V3", "solve"),
    ("PV2", "causative_have", 6, "B2", "I had my laptop ______ by the IT technician yesterday.",
     ["repaired", "repair", "to repair", "repairing"],
     "have + สิ่งของ + V3 = ให้คนอื่นทำให้",
     ["V1 ใช้เมื่อหลัง have เป็นคน", "have ไม่ตามด้วย to V", "V-ing ไม่ใช้ในความหมายนี้"],
     "have + สิ่งของ → V3", "solve"),
    ("PV2", "let_make", 5, "B1", "The teacher let the students ______ their own topics.",
     ["choose", "to choose", "choosing", "chose"],
     "let + คน + V1",
     ["let ไม่ตามด้วย to V", "let ไม่ตามด้วย V-ing", "ใช้ V2 หลัง let ไม่ได้"],
     "make / let + คน → V1", "solve"),
    ("PV3", "passive_reporting", 7, "C1", "The school is said ______ the best English programme in the province.",
     ["to have", "having", "has", "to having"],
     "ประธาน + is said to + V1",
     ["is said ไม่ตามด้วย V-ing", "ซ้อนกริยาแท้", "to + V-ing ผิดโครงสร้าง"],
     "is said / believed / thought → to V", "solve"),
    ("VP1", "verb_to_v", 5, "B1", "The principal has decided ______ the sports day until December.",
     ["to postpone", "postponing", "postpone", "postponed"],
     "decide + to V",
     ["decide ไม่ตามด้วย V-ing", "ขาด to", "V3 ไม่เข้าโครงสร้าง"],
     "decide / plan / agree / refuse → to V", "solve"),
    ("VP1", "verb_ing", 5, "B1", "Many students avoid ______ questions in front of the class.",
     ["asking", "to ask", "ask", "asked"],
     "avoid + V-ing",
     ["avoid ไม่ตามด้วย to V", "ขาดรูปที่ถูกต้อง", "V3 ไม่เข้าโครงสร้าง"],
     "avoid / enjoy / finish / suggest → V-ing", "solve"),
    ("VP2", "remember_to", 6, "B2", "Please remember ______ the attendance sheet before you leave.",
     ["to sign", "signing", "sign", "signed"],
     "remember + to V = อย่าลืมทำ (สิ่งที่ต้องทำในอนาคต)",
     ["remember + V-ing = จำได้ว่าเคยทำ ขัดกับ before you leave", "ขาด to", "V3 ไม่เข้าโครงสร้าง"],
     "สิ่งที่ต้องทำต่อไป → to V", "solve"),
    ("VP2", "remember_ing", 6, "B2", "I remember ______ this poem in primary school; it was my first English poem.",
     ["learning", "to learn", "learn", "learned"],
     "remember + V-ing = จำได้ว่าเคยทำในอดีต (in primary school)",
     ["remember to V = อย่าลืมทำ ขัดกับเรื่องในอดีต", "ขาดรูปที่ถูกต้อง", "V2 ไม่ตามหลัง remember โดยตรง"],
     "เรื่องในอดีตที่ทำไปแล้ว → V-ing", "solve"),
    ("VP3", "be_used_to", 6, "B2", "Thai students are not used to ______ English in class all the time.",
     ["speaking", "speak", "spoke", "be speaking"],
     "be used to + V-ing = คุ้นเคยกับ (to เป็นบุพบท)",
     ["be used to ไม่ตามด้วย V1", "V2 ไม่เข้าโครงสร้าง", "to be V-ing ผิดโครงสร้าง"],
     "be / get used to → V-ing", "solve"),
    ("RS1", "reported_backshift", 6, "B2", "She said that she ______ the report the day before.",
     ["had finished", "has finished", "finishes", "will finish"],
     "said (อดีต) + the day before → ถอยกาลเป็น had + V3",
     ["ไม่ได้ถอยกาล", "ไม่ได้ถอยกาล", "อนาคต ขัดกับ the day before"],
     "the day before / the previous day → had V3", "solve"),
    ("RS2", "reported_question", 6, "B2", "The examiner asked me where ______.",
     ["I had studied English", "had I studied English", "did I study English", "do I study English"],
     "reported question ใช้ลำดับประโยคบอกเล่า (ประธาน + กริยา) และถอยกาล",
     ["ลำดับคำถาม ใช้ใน reported question ไม่ได้", "ลำดับคำถาม", "ลำดับคำถามและไม่ถอยกาล"],
     "asked + wh- → ประธานก่อนกริยา", "solve"),
]
K04_M = [
    ("PV1", "passive_future", 5, "B1", "The results ______ on the school website tomorrow morning.",
     ["will be posted", "will post", "are posting", "post"],
     "ผลสอบถูกประกาศ will be + V3",
     ["active: ผลสอบประกาศเองไม่ได้", "active", "active และกาลไม่ตรง"],
     "ประธานทำเองไม่ได้ → be V3", "solve"),
    ("PV2", "causative_get", 6, "B2", "We need to get the projector ______ before the training session.",
     ["fixed", "fix", "fixing", "to fixing"],
     "get + สิ่งของ + V3 = ทำให้ถูกซ่อม",
     ["get + สิ่งของ ไม่ตามด้วย V1", "V-ing ไม่ใช้ในความหมายนี้", "to + V-ing ผิด"],
     "get / have + สิ่งของ → V3", "solve"),
    ("PV3", "it_is_believed", 6, "B2", "It ______ that the exam will be easier this year.",
     ["is believed", "believes", "is believing", "has believed"],
     "It is believed that = มีคนเชื่อว่า (passive รายงาน)",
     ["It เชื่อเองไม่ได้", "believe ไม่ใช้ continuous และ active", "active ผิดความหมาย"],
     "It + be + V3 + that", "solve"),
    ("VP1", "suggest_ing", 6, "B2", "The teacher suggested ______ the vocabulary list every day.",
     ["reviewing", "to review", "review", "reviewed"],
     "suggest + V-ing (หรือ suggest that + ประธาน + V1)",
     ["suggest ไม่ตามด้วย to V", "ขาดรูปที่ถูกต้อง", "V3 ไม่เข้าโครงสร้าง"],
     "suggest → V-ing", "solve"),
    ("VP2", "stop_to", 6, "B2", "He stopped ______ a coffee on his way to school, so he was late.",
     ["to buy", "buying", "buy", "bought"],
     "stop + to V = หยุด (สิ่งที่ทำอยู่) เพื่อไปทำ ... จึงมาสาย",
     ["stop + V-ing = เลิกทำ ไม่ทำให้มาสาย", "ขาด to", "V2 ไม่เข้าโครงสร้าง"],
     "stop to V = หยุดเพื่อไปทำ · stop V-ing = เลิกทำ", "meaning"),
    ("VP3", "used_to", 5, "B1", "When I was a student, I ______ walk to school every day.",
     ["used to", "was used to", "am used to", "got used to"],
     "used to + V1 = เคยทำเป็นประจำในอดีต",
     ["was used to ต้องตามด้วย V-ing", "am used to ต้องตามด้วย V-ing และขัดกับอดีต", "got used to ต้องตามด้วย V-ing"],
     "used to + V1 · be/get used to + V-ing", "solve"),
    ("RS1", "reported_backshift", 6, "B2", "The teacher told us that the test ______ the following Monday.",
     ["would be", "will be", "is", "has been"],
     "told (อดีต) + the following Monday → ถอย will เป็น would",
     ["ไม่ได้ถอยกาล (ข้อสอบยึดการถอยกาล)", "ไม่ได้ถอยกาล", "present perfect ขัดกับ the following Monday"],
     "the following ... → would", "solve"),
    ("RS2", "reported_yes_no", 6, "B2", "My mentor wanted to know ______ the lesson plan.",
     ["whether I had finished", "had I finished", "did I finish", "if had I finished"],
     "Yes/No question ที่เล่าต่อใช้ whether / if + ลำดับบอกเล่า",
     ["ลำดับคำถาม", "ลำดับคำถาม", "มี if แล้วแต่ยังเรียงแบบคำถาม"],
     "wanted to know / asked + Yes/No → if / whether + ประธาน + กริยา", "solve"),
]
K04_SHEET = """
# K04 เอกสารสรุป: ไวยากรณ์ขั้นสูง 3 passive · causative · verb patterns · reported speech

## 1. Passive (PV1, PV3)

| กาล | รูป | ตัวอย่าง |
|---|---|---|
| ปัจจุบัน / อดีต | is / was + V3 | The test **was cancelled**. |
| อนาคต / modal | will / must / can **be** + V3 | Papers **must be marked** by Friday. |
| perfect | has / had **been** + V3 | The plan **has been approved**. |
| กำลัง | is **being** + V3 | The room **is being cleaned**. |
| รายงาน | It is said that ... · He is said **to** V / **to have** V3 | The school **is said to have** the best programme. |

**ทริค:** ประธานทำกริยานั้นเองได้ไหม? ถ้าไม่ได้ (หลักสูตร ข้อสอบ ห้อง) → passive

## 2. Causative (PV2)

| โครงสร้าง | ความหมาย |
|---|---|
| have / get + **สิ่งของ** + V3 | ให้คนอื่นทำให้ (have my laptop **repaired**) |
| make / let + **คน** + V1 | บังคับ / อนุญาต (let them **choose**) |
| get + **คน** + to V · help + คน + (to) V | |
| be made **to** V (passive ของ make) | ดู KR-001 ข้อ 2 |

## 3. Verb patterns (VP1–VP3)

| + to V | + V-ing | ความหมายเปลี่ยน |
|---|---|---|
| decide, plan, agree, refuse, hope, manage | avoid, enjoy, finish, suggest, consider, mind | remember / forget / stop / try |

- remember **to** V = อย่าลืมทำ · remember V**-ing** = จำได้ว่าเคยทำ
- stop **to** V = หยุดเพื่อไปทำ · stop V**-ing** = เลิกทำ
- **used to** V1 = เคยทำ · **be / get used to** V-ing = คุ้นเคย

## 4. Reported speech (RS1, RS2)

| คำพูดตรง | เล่าต่อ |
|---|---|
| V1 / V2 / will | V2 / had V3 / would |
| yesterday / tomorrow | the day before / the following day |
| "Where did you study?" | asked **where I had studied** (ลำดับบอกเล่า) |
| "Have you finished?" | asked **if / whether** I had finished |

## 5. เช็กลิสต์

- [ ] ถามตัวเองว่าประธานทำเองได้ไหม ก่อนเลือก active / passive
- [ ] แยก have + สิ่งของ + V3 กับ make / let + คน + V1
- [ ] จำกริยา + to V / V-ing กลุ่มละ 5 คำ
- [ ] reported question ไม่ใช้ลำดับคำถาม
"""
K04_VIDEO = """
# K04 วิดีโอ: "Passive, Verb Patterns, Reported Speech ใน 10 นาที" (ยาวประมาณ 10 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย ตารางสรุปบนกระดาน ประโยคตัวอย่างในบริบทโรงเรียน
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 12 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "ประธานทำเองได้ไหม? คำถามเดียวตัดสินข้อ passive ได้เกือบทุกข้อ" | ประโยค The papers must ___ |
| 0:40–3:00 | Passive + รายงาน (PV1, PV3) | ตาราง be + V3 ทุกกาล และ is said to / to have | ตารางกาล |
| 3:00–4:30 | Causative (PV2) | have/get + สิ่งของ + V3 เทียบ make/let + คน + V1 | การ์ดคู่ |
| 4:30–6:30 | Verb patterns (VP1–VP3) | 2 กล่อง to V / V-ing และกริยาที่ความหมายเปลี่ยน | กล่องคำกริยา |
| 6:30–7:40 | Reported speech (RS1, RS2) | ถอยกาล และลำดับคำในคำถามที่เล่าต่อ | ลูกศรถอยกาล |
| 7:40–9:30 | สาธิต 3 ข้อแบบคิดออกเสียง | ดูด้านล่าง | ตัวจับเวลา |
| 9:30–10:00 | สรุป + งานต่อไป | "ต่อไปแบบฝึก 12 ข้อ แล้ว Mini Test 8 ข้อ" | ปุ่ม "เริ่มแบบฝึก" |

## สคริปต์ช่วงสาธิต (7:40–9:30)

**ข้อ 1: causative**
> *I had my laptop ______ by the IT technician yesterday.*

"หลัง had เป็น **สิ่งของ** (my laptop) ไม่ใช่คน แล้วมี by the IT technician ตอบ V3 **repaired**"

**ข้อ 2: remember + V-ing**
> *I remember ______ this poem in primary school; it was my first English poem.*

"เรื่องตอนประถม เกิดไปแล้ว → **learning** ถ้าเป็นสิ่งที่ต้องทำต่อไปถึงจะใช้ to learn"

**ข้อ 3: reported question**
> *The examiner asked me where ______.*

"คำถามที่เล่าต่อเรียงแบบบอกเล่า ประธานมาก่อน **I had studied English** ตัวเลือกที่มี had I หรือ did I เป็นลำดับคำถาม ตัดทิ้ง"

## โน้ตการผลิต
- ทุกข้อเป็นข้อที่ EZPZ แต่งเอง
"""


def main():
    write_lesson("K01", None, K01_SHEET, K01_VIDEO)
    write_lesson("K02", K02_RULES, K02_SHEET, K02_VIDEO,
                 sentence_set("KRU-K02-P", "K02", "grammar", K02_P, PRAC, 102),
                 sentence_set("KRU-K02-M", "K02", "grammar", K02_M, MINI8, 202))
    write_lesson("K03", K03_RULES, K03_SHEET, K03_VIDEO,
                 sentence_set("KRU-K03-P", "K03", "grammar", K03_P, PRAC, 103),
                 sentence_set("KRU-K03-M", "K03", "grammar", K03_M, MINI8, 203))
    write_lesson("K04", K04_RULES, K04_SHEET, K04_VIDEO,
                 sentence_set("KRU-K04-P", "K04", "grammar", K04_P, PRAC, 104),
                 sentence_set("KRU-K04-M", "K04", "grammar", K04_M, MINI8, 204))


if __name__ == "__main__":
    main()
