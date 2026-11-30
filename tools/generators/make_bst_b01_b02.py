"""TOEIC Booster B01 (hard Part 5 mix + time plan), B02 (Part 2 indirect answers). Usage: python -X utf8 <this> <repo root>"""
import sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from bt_common import p5, p2, write

ROOT = sys.argv[1]
S, N, M, T = "solve", "narrow", "meaning", "strategy"

B01_RULES = {
    "H1": "ชนิดของคำในตำแหน่งยาก: has ___ reduced → adverb · remain / become / seem + adjective · be ___ + V3 → adverb",
    "H2": "tense จากคำบอกเวลา: by + อนาคต → will have V3 · since → has / have V3 · by the time + อดีต → had V3 · If ... would have V3 → had V3",
    "H3": "สรรพนาม: its (ของมัน) vs it's (it is) · their own + คำนาม · หน้าคำนามใช้ her / their ไม่ใช่ hers / theirs",
    "H4": "คำเชื่อม vs บุพบท: Although / Because + ประโยค · Despite / Because of / Due to + คำนาม · in case = เผื่อ · unless = ถ้าไม่",
    "H5": "collocation ธุรกิจ: meet the demand · address concerns · expand operations · conveniently located",
    "T1": "แผนเวลา Reading 75 นาที: Part 5 ไม่เกิน 10 นาที · Part 6 ไม่เกิน 8 นาที · Part 7 อย่างน้อย 55 นาที",
}
B01_P = [
 ("A", 5, "H1", "The new software has ______ reduced the time needed to process orders.", ["significantly", "significant", "significance", "signify"], "ระหว่าง has กับ V3 ต้องเป็น adverb",
  {"B": "adjective ขยายคำนาม ไม่ขยายกริยา", "C": "คำนาม", "D": "กริยา V1"}, "has ___ V3 → adverb (-ly)", S),
 ("B", 5, "H2", "By the end of next month, the company ______ its new branch in Da Nang.", ["opens", "will have opened", "has opened", "opened"], "By + เวลาในอนาคต = จะเสร็จภายใน → future perfect",
  {"A": "present simple ไม่บอกว่าเสร็จก่อนเวลาในอนาคต", "C": "present perfect ไม่ใช้กับเวลาในอนาคต", "D": "อดีต ขัดกับ next month"}, "By + อนาคต → will have V3", S),
 ("C", 5, "H4", "______ the heavy rain, the outdoor event was held as scheduled.", ["Although", "Because", "Despite", "Even if"], "หลังช่องเป็นคำนาม (the heavy rain) และความหมายขัดแย้ง → Despite",
  {"A": "Although ต้องตามด้วยประโยค", "B": "ความหมายเป็นเหตุผล และต้องตามด้วยประโยค", "D": "Even if ต้องตามด้วยประโยค"}, "ดูหลังช่อง: คำนาม → บุพบท (despite) · ประโยค → คำเชื่อม", S),
 ("D", 6, "H3", "Employees are encouraged to bring ______ own laptops to the training session.", ["they", "them", "theirs", "their"], "หน้า own + คำนาม ใช้ possessive adjective their",
  {"A": "ประธาน", "B": "กรรม", "C": "theirs ใช้แทนคำนาม ไม่วางหน้าคำนาม"}, "___ own + คำนาม → my / your / their", S),
 ("A", 6, "H5", "The factory hired additional workers to ______ the growing demand for its products.", ["meet", "reach", "make", "achieve"], "meet the demand = ตอบสนองความต้องการ",
  {"B": "reach a goal ไม่ใช้กับ demand", "C": "make demand ไม่มีความหมายนี้", "D": "achieve ใช้กับ goal / target"}, "demand คู่กับ meet (meet the demand / meet a deadline)", M),
 ("B", 6, "H1", "Ms. Chen remained ______ throughout the difficult negotiations.", ["calmly", "calm", "calmness", "calming"], "remain เป็น linking verb ตามด้วย adjective",
  {"A": "adverb ไม่ใช้หลัง linking verb", "C": "คำนาม", "D": "calming = ทำให้สงบ ความหมายผิด"}, "remain / become / seem / stay + adjective (ไม่ใช่ -ly)", N),
 ("C", 6, "H2", "Mr. Ortiz ______ for the company since it was founded in 2012.", ["works", "worked", "has worked", "is working"], "since + จุดเวลาในอดีต → present perfect",
  {"A": "ไม่บอกช่วงเวลาตั้งแต่อดีตถึงปัจจุบัน", "B": "อดีตเฉย ๆ ใช้กับ since ไม่ได้", "D": "continuous ไม่ใช้กับ since แบบนี้"}, "since → has / have V3", S),
 ("D", 6, "H4", "The shipment was delayed ______ a problem at the port.", ["although", "because", "so that", "because of"], "หลังช่องเป็นคำนาม (a problem) และเป็นเหตุผล → because of",
  {"A": "ขัดแย้ง และต้องตามด้วยประโยค", "B": "because ต้องตามด้วยประโยค", "C": "so that = เพื่อที่จะ + ประโยค"}, "เหตุผล + คำนาม → because of / due to", S),
 ("A", 6, "H3", "The marketing team presented ______ proposal to the board on Monday.", ["its", "it's", "it", "itself"], "หน้าคำนาม proposal ใช้ its (ของทีม)",
  {"B": "it's = it is", "C": "it วางหน้าคำนามไม่ได้", "D": "itself เป็นสรรพนามสะท้อน"}, "its = ของมัน · it's = it is (กับดักที่พบบ่อยที่สุด)", S),
 ("B", 7, "H5", "The manager promised to ______ the customers' concerns at the next meeting.", ["solve", "address", "speak", "discuss about"], "address concerns = จัดการ / ตอบข้อกังวล",
  {"A": "solve ใช้กับ problem ไม่ใช่ concerns", "C": "speak ต้องมี about และไม่เป็นธรรมชาติ", "D": "discuss ไม่ต้องมี about"}, "address + concerns / issues / complaints", M),
 ("C", 7, "H1", "All applications must be submitted ______ by Friday.", ["electronic", "electronics", "electronically", "electrician"], "ขยายกริยา be submitted → adverb",
  {"A": "adjective", "B": "คำนาม (อุปกรณ์อิเล็กทรอนิกส์)", "D": "คำนาม (ช่างไฟ)"}, "ประโยคสมบูรณ์แล้ว ช่องว่างหลังกริยา → adverb", S),
 ("D", 7, "H2", "If the client ______ the contract earlier, we would have started the project last week.", ["signs", "signed", "will sign", "had signed"], "would have V3 = เงื่อนไขในอดีตที่ไม่จริง → If + had V3",
  {"A": "if แบบ 1", "B": "if แบบ 2 ใช้กับ would + V1", "C": "if ไม่ใช้ will"}, "would have V3 ↔ If + had V3", S),
 ("A", 7, "H4", "______ she has only worked here for six months, Ms. Ray has already been promoted twice.", ["Although", "Despite", "Because of", "Due to"], "หลังช่องเป็นประโยค + ความหมายขัดแย้ง → Although",
  {"B": "Despite ต้องตามด้วยคำนาม", "C": "ต้องตามด้วยคำนาม และความหมายเป็นเหตุผล", "D": "ต้องตามด้วยคำนาม และความหมายเป็นเหตุผล"}, "ประโยค + ขัดแย้ง → Although / Even though", S),
 ("B", 7, "H1", "The hotel is ______ located near the convention center and the airport.", ["convenience", "conveniently", "convenient", "convene"], "ขยาย located (V3) → adverb",
  {"A": "คำนาม", "C": "adjective ขยาย V3 ไม่ได้", "D": "กริยา"}, "is ___ V3 → adverb · conveniently located จำเป็นคู่", S),
]
B01_M = [
 ("C", 5, "H1", "The report was ______ prepared by the finance team.", ["careful", "care", "carefully", "caring"], "was ___ V3 → adverb", {"A": "adjective", "B": "คำนาม / กริยา", "D": "adjective"}, "be ___ V3 → adverb", S),
 ("A", 5, "H4", "______ the budget cuts, the project will continue.", ["Despite", "Although", "Unless", "Because"], "คำนาม + ขัดแย้ง → Despite", {"B": "ต้องตามด้วยประโยค", "C": "ต้องตามด้วยประโยค", "D": "ต้องตามด้วยประโยค และความหมายผิด"}, "คำนาม → despite", S),
 ("D", 6, "H2", "The new policy ______ effective since January 1.", ["is", "was", "will be", "has been"], "since → present perfect", {"A": "ไม่ใช้กับ since", "B": "ไม่ใช้กับ since", "C": "อนาคต ขัดกับ since"}, "since → has been", S),
 ("B", 6, "H3", "Please return the forms to Ms. Patel or ______ assistant.", ["she", "her", "hers", "herself"], "หน้าคำนาม assistant → her", {"A": "ประธาน", "C": "hers ไม่วางหน้าคำนาม", "D": "สรรพนามสะท้อน"}, "หน้าคำนาม → her / his / their", S),
 ("A", 6, "H5", "The company plans to ______ its operations to Southeast Asia next year.", ["expand", "enlarge", "grow up", "widen"], "expand operations = ขยายกิจการ", {"B": "enlarge ใช้กับขนาดสิ่งของ / รูปภาพ", "C": "grow up = โตเป็นผู้ใหญ่", "D": "widen ใช้กับถนน / ช่องว่าง"}, "expand + operations / business / market", M),
 ("C", 7, "H1", "The proposal was rejected because the costs were ______ high.", ["except", "exception", "exceptionally", "exceptional"], "ขยาย adjective high → adverb", {"A": "บุพบท", "B": "คำนาม", "D": "adjective ขยาย adjective ไม่ได้"}, "___ + adjective → adverb (very, extremely, exceptionally)", S),
 ("D", 7, "H2", "By the time the manager arrived, the meeting ______.", ["already ends", "has already ended", "is ending", "had already ended"], "By the time + อดีต → past perfect", {"A": "ปัจจุบัน", "B": "present perfect ไม่ใช้กับเหตุการณ์ก่อนอดีต", "C": "ปัจจุบัน"}, "By the time + V2 → had V3", S),
 ("B", 7, "H4", "Please keep your receipt ______ you need to return the item.", ["unless", "in case", "despite", "so that"], "เก็บใบเสร็จเผื่อต้องคืน → in case", {"A": "unless = ถ้าไม่ ความหมายกลับ", "C": "despite ต้องตามด้วยคำนาม", "D": "so that = เพื่อที่ ความหมายไม่เข้ากับ need to return"}, "in case = เผื่อ", M),
]
B01_SHEET = """
# B01 เอกสารสรุป: คะแนนรั่วตรงไหนในระดับ 600

**ความจริงของคนระดับ 550–700:** ส่วนใหญ่ไม่ได้ผิดเพราะไม่รู้กฎ แต่ผิดเพราะ (1) ข้อ Part 5 ที่มีตัวลวงระดับกลาง (2) ทำ Reading ไม่ทัน 10–20 ข้อ (3) ข้อฟังที่ตอบอ้อม

## 5 กับดัก Part 5 ที่พบบ่อยในระดับนี้
| กับดัก | ตัวอย่าง | วิธีจับ |
|---|---|---|
| adverb ในตำแหน่งแปลก (H1) | has **significantly** reduced · was **carefully** prepared | ช่องอยู่ระหว่างกริยาช่วยกับ V3 → -ly |
| linking verb (H1) | remained **calm** (ไม่ใช่ calmly) | remain / become / seem + adjective |
| tense จากคำบอกเวลา (H2) | By next month → **will have opened** · since → **has worked** | หาคำบอกเวลาก่อนอ่านตัวเลือก |
| its / it's / their own (H3) | the team presented **its** proposal | หน้าคำนาม → possessive |
| คำเชื่อม vs บุพบท (H4) | **Despite** the rain · **Although** she has... | ดูหลังช่อง: คำนามหรือประโยค |

## แผนเวลา Reading 75 นาที (T1)
| Part | ข้อ | เวลาเป้าหมาย | ต่อข้อ |
|---|---|---|---|
| 5 | 30 | 10 นาที | 20 วินาที |
| 6 | 16 | 8 นาที | 30 วินาที |
| 7 | 54 | 55 นาที | ประมาณ 1 นาที |

ถ้าข้อไหนเกิน 30 วินาทีใน Part 5 ให้เดาแล้วไปต่อ คะแนนที่หายใน Part 7 ตอนท้ายมากกว่าข้อเดียวใน Part 5 เสมอ
"""
B01_VIDEO = """
# B01 วิดีโอ: "600 แล้วไปต่อไม่ได้? คะแนนรั่ว 3 จุด" (ยาวประมาณ 9 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย กราฟคะแนนตัวอย่าง และหน้าจอข้อสอบ บทนี้เป็นบทเรียนฟรี
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 14 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:50 | Hook | "คนส่วนใหญ่ติดที่ 600 ไม่ใช่เพราะเก่งไม่พอ แต่เพราะเสียคะแนนซ้ำที่เดิม 3 จุด" | กราฟคะแนนแบน |
| 0:50–2:30 | จุดที่ 1: Part 5 กับดักระดับกลาง (H1–H2) | adverb ระหว่าง has กับ V3 · remain + adjective · by next month | การ์ดถูก-ผิด |
| 2:30–4:00 | จุดที่ 1 ต่อ (H3–H5) | its / it's · despite / although · meet the demand | ตาราง |
| 4:00–5:30 | จุดที่ 2: ทำไม่ทัน (T1) | แผน 10 / 8 / 55 นาที ฝึกกด "เดาแล้วไป" | นาฬิกา 75 นาที |
| 5:30–6:30 | จุดที่ 3: ข้อฟังตอบอ้อม | ปูทาง B02 | ตัวอย่างเสียง |
| 6:30–8:30 | สาธิต 3 ข้อ | ทำ P06, P10, P12 | ตัวจับเวลา 20 วินาที |
| 8:30–9:00 | สรุป | "16 บทข้างหน้าแก้ทีละจุด เริ่มจากแบบฝึก 14 ข้อ" | ปุ่ม "เริ่มแบบฝึก" |
"""

B02_RULES = {
    "I1": "ตอบอ้อม: ไม่รู้ / ยังไม่ตัดสินใจ / ให้ไปถามคนอื่น (It hasn't been announced yet. / Let me check. / Ask Lisa.) ถูกบ่อยในระดับ 600+",
    "I2": "ประโยคบอกเล่า (ไม่ใช่คำถาม): ตอบด้วยการแก้ปัญหาหรือแสดงความเห็น (The printer is out of paper. → I'll bring some.)",
    "I3": "ตอบด้วยคำถามกลับ: ขอข้อมูลเพิ่ม (Which one? / How many people are coming? / Morning or afternoon?)",
    "I4": "ตัดตัวลวง: คำซ้ำจากคำถาม และเสียงคล้าย (copy / coffee, contract / contact, invoices / in voice)",
    "I5": "คำถาม Yes / No ที่คำตอบไม่มี Yes / No: ตอบข้อมูลที่ทำให้รู้คำตอบ (Is the room free? → There's a meeting until three.)",
}
B02_P = [
 ("A", 5, "I1", "When will the new manager start?", ["It hasn't been announced yet.", "In the main office.", "She managed it well."], "ยังไม่ประกาศ = ตอบอ้อมว่ายังไม่รู้",
  {"B": "ตอบสถานที่", "C": "ซ้ำรากคำ manage"}, "คำตอบ 'ยังไม่รู้ / ยังไม่ประกาศ' ถูกเกือบทุกครั้งถ้าตัวอื่นผิดชัด", N, "indirect", True),
 ("B", 5, "I2", "The copier on the third floor is jammed again.", ["I copied the file yesterday afternoon.", "I'll call the repair company.", "It's on the third floor, by the stairs."], "ประโยคบอกปัญหา ตอบด้วยการแก้ปัญหา",
  {"A": "ซ้ำรากคำ copy", "C": "ซ้ำคำ third floor"}, "ประโยคบอกเล่าที่เป็นปัญหา → I'll... (แก้ปัญหา)", N, "statement"),
 ("C", 6, "I3", "Could you send me the sales report?", ["Sales went up last month.", "By courier service.", "Which one, the weekly or the monthly?"], "ถามกลับว่ารายงานฉบับไหน",
  {"A": "ซ้ำคำ sales", "B": "ตอบวิธีส่ง แต่รายงานส่งทางอีเมลได้ ไม่ตอบคำขอ"}, "คำตอบที่เป็นคำถามกลับ (Which one?) ถูกได้", N, "indirect", True),
 ("A", 5, "I1", "Who's in charge of the new project?", ["Let me check the team list.", "A projector is in the room.", "It's free of charge."], "จะไปดูรายชื่อทีม = ตอบอ้อม",
  {"B": "เสียงคล้าย project / projector", "C": "ซ้ำคำ charge ความหมายอื่น"}, "Let me check... = ตอบได้ทุกคำถาม ถ้าตัวอื่นเป็นตัวลวงเสียง", N, "indirect", True),
 ("B", 6, "I5", "Is the conference room available this afternoon?", ["The conference was great.", "There's a meeting there until three.", "It's available in blue."], "บอกว่ามีประชุมถึงบ่ายสาม = ว่างหลังจากนั้น ไม่ต้องตอบ Yes / No",
  {"A": "ซ้ำคำ conference", "C": "ซ้ำคำ available ความหมายสินค้า"}, "Yes / No question → คำตอบที่ให้ข้อมูลแทน Yes / No ก็ถูก", N, "yes_no", True),
 ("C", 6, "I2", "I can't find the contract for the Harper account.", ["Contact me any time.", "He accounted for it.", "It's in the shared folder."], "บอกว่าหาไม่เจอ ตอบว่าอยู่ในโฟลเดอร์กลาง",
  {"A": "เสียงคล้าย contract / contact", "B": "ซ้ำรากคำ account"}, "เสียงคล้าย contract / contact เป็นกับดักคลาสสิก", N, "statement"),
 ("A", 6, "I3", "Should we order lunch for the workshop?", ["How many people are coming?", "We worked in a shop.", "The lunch was delicious."], "ถามกลับจำนวนคนก่อนสั่ง",
  {"B": "เสียงคล้าย workshop / worked in a shop", "C": "ซ้ำคำ lunch และ tense อดีต"}, "ถามกลับเพื่อขอข้อมูลที่ต้องใช้ = คำตอบที่เป็นธรรมชาติ", N, "suggestion", True),
 ("B", 6, "I4", "Where can I get a copy of the schedule?", ["I'll have a coffee, thanks.", "It's posted on the bulletin board.", "Yes, he's on schedule."], "ตอบสถานที่ (บอร์ดประกาศ)",
  {"A": "เสียงคล้าย copy / coffee", "C": "ตอบ Yes ใช้กับคำถาม Where ไม่ได้ และซ้ำคำ schedule"}, "Where → สถานที่ ตัดเสียงคล้ายและคำซ้ำ", S, "wh_where"),
 ("C", 7, "I1", "How much will the renovation cost?", ["About three weeks.", "We renovated the lobby.", "We're still waiting for quotes."], "ยังรอใบเสนอราคา = ยังไม่รู้ราคา",
  {"A": "ตอบระยะเวลา", "B": "ซ้ำรากคำ renovate"}, "How much → ราคา หรือคำตอบอ้อมว่ายังไม่รู้", N, "indirect", True),
 ("A", 7, "I2", "The client wants to move the meeting to Friday.", ["That works for me.", "The client moved here last year.", "We met last Friday."], "ตอบรับการเลื่อน",
  {"B": "ซ้ำคำ client / move", "C": "ซ้ำคำ Friday / meet ในอดีต"}, "ประโยคบอกการเปลี่ยนแผน → ตอบรับ / ปฏิเสธ (That works for me)", N, "statement"),
 ("B", 7, "I5", "Did you finish the budget proposal?", ["The budget is tight.", "I'm going over it one last time.", "Yes, it's a proposal."], "กำลังตรวจรอบสุดท้าย = เกือบเสร็จ",
  {"A": "ซ้ำคำ budget", "C": "Yes แต่ประโยคหลังไม่ได้ตอบ"}, "ตัวที่ขึ้นต้นด้วย Yes แต่ท้ายไม่เกี่ยว = ตัวลวง", N, "yes_no", True),
 ("C", 7, "I3", "Why don't we ask Mark to lead the training?", ["Because he trained hard.", "The train leaves at noon.", "Isn't he on vacation next week?"], "ถามกลับเพื่อชี้ว่า Mark อาจไม่ว่าง",
  {"A": "ตอบ Because กับคำชวน", "B": "เสียงคล้าย training / train"}, "Why don't we = ชวน → ตอบรับ / ปฏิเสธ / ถามกลับ ไม่ใช่ Because", N, "suggestion", True),
 ("A", 7, "I4", "When is the deadline for the travel expense forms?", ["The finance office said the end of the month.", "It was a dead end.", "I traveled last week."], "ตอบเวลาโดยอ้างแผนกการเงิน",
  {"B": "เสียงคล้าย deadline / dead end", "C": "ซ้ำรากคำ travel"}, "When → เวลา (แม้ประโยคจะยาว)", S, "wh_when"),
 ("B", 7, "I2", "Our flight has been delayed by two hours.", ["It's a direct flight.", "Let's get something to eat, then.", "I'll be there in an hour."], "เครื่องบินเลื่อน ตอบด้วยข้อเสนอใช้เวลารอ",
  {"A": "ซ้ำคำ flight", "C": "ตัวเลขเวลาให้สับสน ไม่เกี่ยว"}, "ประโยคบอกเหตุการณ์ → ตอบด้วยปฏิกิริยาที่สมเหตุผล", M, "statement"),
]
B02_M = [
 ("B", 5, "I1", "When does the new store open?", ["It's an open space.", "I'm not sure. Ask Lisa.", "Yes, it's new."], "ไม่แน่ใจ ให้ถาม Lisa", {"A": "ซ้ำคำ open", "C": "ตอบ Yes กับ When"}, "ให้ไปถามคนอื่น = ตอบอ้อม", N, "indirect", True),
 ("A", 5, "I2", "The air conditioner isn't working.", ["I'll call maintenance.", "It's air mail.", "Yes, I'm working."], "แจ้งปัญหา ตอบจะเรียกช่าง", {"B": "ซ้ำคำ air", "C": "ซ้ำคำ working"}, "ปัญหา → I'll...", N, "statement"),
 ("C", 6, "I3", "Can you cover my shift on Saturday?", ["The cover is torn.", "It shifted last year.", "Morning or afternoon?"], "ถามกลับว่ากะไหน", {"A": "ซ้ำคำ cover", "B": "ซ้ำคำ shift"}, "ถามกลับขอรายละเอียด", N, "request", True),
 ("A", 6, "I5", "Have the samples arrived?", ["They're being delivered this afternoon.", "A simple example.", "Yes, I arrived."], "กำลังจัดส่งบ่ายนี้ = ยังไม่มาถึง", {"B": "เสียงคล้าย samples / simple", "C": "Yes แต่ประธานผิด"}, "ตอบข้อมูลแทน Yes / No", N, "yes_no", True),
 ("B", 6, "I4", "Who should I give these invoices to?", ["In voice mail.", "Leave them with Tom in accounting.", "Yes, I gave them."], "ตอบบุคคล Tom", {"A": "เสียงคล้าย invoices / in voice", "C": "Yes กับ Who"}, "Who → คน · ระวังเสียงคล้าย", S, "wh_who"),
 ("C", 7, "I1", "Which supplier did we choose?", ["We supply office goods.", "It was a good choice.", "The decision is due next week."], "ยังไม่ตัดสินใจ", {"A": "ซ้ำรากคำ supply", "B": "ซ้ำรากคำ choose"}, "ยังไม่ตัดสินใจ = ตอบอ้อม", N, "indirect", True),
 ("A", 7, "I2", "I think we should hire more staff for the holidays.", ["I agree. We were too busy last year.", "They're higher than last year.", "Happy holidays."], "เห็นด้วยพร้อมเหตุผล", {"B": "เสียงคล้าย hire / higher", "C": "ซ้ำคำ holidays"}, "ความเห็น → เห็นด้วย / ไม่เห็นด้วย + เหตุผล", N, "statement"),
 ("B", 7, "I3", "Would you like me to book the hotel?", ["It's a good book.", "Has the conference date been confirmed?", "The hotel was nice."], "ถามกลับว่ายืนยันวันประชุมหรือยัง", {"A": "ซ้ำคำ book ความหมายหนังสือ", "C": "ซ้ำคำ hotel อดีต"}, "ข้อเสนอ → ถามกลับได้", N, "offer", True),
]
B02_SHEET = """
# B02 เอกสารสรุป: Part 2 คำตอบอ้อมและประโยคบอกเล่า

**ในระดับ 600+ ประมาณ 1 ใน 3 ของ Part 2 ตอบอ้อม** คือคำตอบที่ถูกไม่ได้ตอบตรงคำถาม

| แบบ | คำถาม / ประโยค | คำตอบที่ถูก |
|---|---|---|
| ยังไม่รู้ (I1) | When will the new manager start? | It hasn't been announced yet. |
| ให้ถามคนอื่น (I1) | Who's in charge? | Let me check the team list. / Ask Lisa. |
| ถามกลับ (I3) | Could you send me the report? | Which one, the weekly or the monthly? |
| ประโยคบอกปัญหา (I2) | The printer is out of paper. | I'll bring some from the supply room. |
| Yes / No แบบไม่มี Yes (I5) | Is the room available this afternoon? | There's a meeting there until three. |

## ตัวลวงที่ต้องตัดก่อน (I4)
- **คำซ้ำ:** ตัวเลือกที่มีคำจากคำถาม (sales, conference, budget)
- **เสียงคล้าย:** copy / coffee · contract / contact · project / projector · hire / higher · samples / simple · deadline / dead end
- **Yes / No กับคำถาม Wh-**

## ทริค 2 ขั้น
1. ตัดตัวลวงเสียงและคำซ้ำก่อน มักเหลือตัวเดียว
2. ถ้าเหลือคำตอบอ้อม ("I'm not sure", "Let me check", คำถามกลับ) อย่ากลัวเลือก
"""
B02_VIDEO = """
# B02 วิดีโอ: "คำตอบที่ไม่ตอบ แต่ถูก" (ยาวประมาณ 8 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย เล่นเสียงตัวอย่าง ขีดฆ่าตัวลวงบนจอ บทนี้เป็นบทเรียนฟรี
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึกฟัง 14 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "When will he start? ตอบว่า It hasn't been announced. ถูก! ข้อแบบนี้ทำให้คนระดับ 600 เสียคะแนน" | ป้ายถูก |
| 0:40–2:40 | คำตอบอ้อม 3 แบบ (I1, I3, I5) | ยังไม่รู้ · ให้ถามคนอื่น · ถามกลับ · ข้อมูลแทน Yes / No | ตาราง |
| 2:40–3:40 | ประโยคบอกเล่า (I2) | ไม่มีเครื่องหมายคำถาม → ตอบด้วยการแก้ปัญหาหรือความเห็น | ฟองคำพูด |
| 3:40–5:00 | ตัวลวงเสียงคล้าย (I4) | เล่นเสียงคู่ copy / coffee, contract / contact ช้า-เร็ว | คลื่นเสียง |
| 5:00–7:30 | สาธิต 3 ข้อ | ทำ P05, P11, P12 | ขีดฆ่าตัวลวง |
| 7:30–8:00 | สรุป | "ตัดตัวลวงก่อน คำตอบอ้อมที่เหลือมักถูก" | ปุ่ม "เริ่มแบบฝึก" |
"""

if __name__ == "__main__":
    write(ROOT, "B01", 5, B01_SHEET, B01_VIDEO, B01_RULES, p5("BST-B01-P", "business_general", B01_P), p5("BST-B01-M", "business_general", B01_M))
    write(ROOT, "B02", 2, B02_SHEET, B02_VIDEO, B02_RULES, p2("BST-B02-P", "office_daily", B02_P), p2("BST-B02-M", "office_daily", B02_M))
