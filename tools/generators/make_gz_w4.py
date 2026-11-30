"""EZPZ Grammar Zero week 4: Z13 modals, Z14 questions and negatives, Z15 if-clauses, Z16 review + exit test GZ-001.
Usage: python -X utf8 <this> <repo root>"""
import json
import sys
from pathlib import Path
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from gz_common import write, video, items, S, N, M

ROOT = sys.argv[1]

# ============================================================ Z13
Z13_RULES = {
    "R1": "modal + V1 เสมอ: ไม่เติม s ไม่มี to ไม่มี ing (She can swim ✓ · She cans swim ✗ · She can to swim ✗)",
    "R2": "can = ทำได้ / ขออนุญาต · could = ทำได้ในอดีต / ขอร้องสุภาพ (Could you ...?)",
    "R3": "should = ควร (แนะนำ) · must = ต้อง (กฎหรือผู้พูดเห็นว่าจำเป็น) · mustn't = ห้าม",
    "R4": "have to = ต้อง (เพราะสถานการณ์/กฎภายนอก ผันตามประธานและ tense: has to, had to) · don't have to = ไม่จำเป็นต้อง (ต่างจาก mustn't = ห้าม)",
    "R5": "may / might = อาจจะ (ไม่แน่ใจ) · must be = ต้องเป็นแน่ๆ (เดาอย่างมั่นใจ) · can't be = เป็นไปไม่ได้",
}
Z13_P = [
    (1, "R1", "My son can ______ very fast.", "run", [("runs", "หลัง can ใช้ V1 ไม่เติม s"), ("to run", "หลัง can ไม่มี to"), ("running", "หลัง can ใช้ V1")], "can + V1", "modal + V1 (ไม่ s ไม่ to ไม่ ing)", S),
    (1, "R3", "You look tired. You ______ go to bed early.", "should", [("mustn't", "mustn't = ห้าม ขัดกับความหมาย"), ("can't", "can't = ทำไม่ได้ ไม่เข้ากับคำแนะนำ"), ("don't", "don't go = อย่าไป ขัดความหมาย")], "แนะนำ → should", "ให้คำแนะนำ → should", M),
    (2, "R2", "______ you help me with this box, please?", "Could", [("Should", "should ใช้ถามขอคำแนะนำ"), ("Must", "must ไม่ใช้ขอร้อง"), ("Have", "Have you help ผิด")], "ขอร้องสุภาพ → Could you ...?", "ขอร้องสุภาพ → Could you", S),
    (2, "R3", "You ______ smoke in the hospital. It's not allowed.", "mustn't", [("don't have to", "= ไม่จำเป็นต้อง ไม่ใช่ห้าม"), ("should", "ความหมายตรงข้าม"), ("might", "might = อาจจะ")], "not allowed = ห้าม → mustn't", "ห้าม → mustn't", N),
    (2, "R4", "Tomorrow is Sunday, so I ______ get up early.", "don't have to", [("mustn't", "= ห้ามตื่นเช้า ความหมายแปลก"), ("have to", "วันอาทิตย์ไม่ต้องตื่นเช้า"), ("can't", "= ตื่นไม่ได้ ความหมายผิด")], "วันหยุด = ไม่จำเป็นต้องตื่นเช้า", "don't have to = ไม่จำเป็น · mustn't = ห้าม", N),
    (2, "R4", "She ______ wear a uniform at work.", "has to", [("have to", "she ใช้ has to"), ("must to", "must ไม่มี to"), ("has", "ขาด to")], "she + has to + V1", "have to ผันตามประธาน → has to", S),
    (3, "R5", "Take an umbrella. It ______ rain later.", "might", [("must", "ไม่แน่ใจ ไม่ใช่ต้อง"), ("should to", "modal ไม่มี to ตามหลัง: *should to* ไม่มีในภาษาอังกฤษ"), ("can't", "ขัดกับการให้เอาร่มไป")], "ไม่แน่ใจว่าฝนจะตก → might", "อาจจะ → may / might", N),
    (3, "R2", "When I was five, I ______ swim.", "could", [("can", "When I was five เป็นอดีต"), ("must", "ความหมายไม่เข้า"), ("should", "ความหมายไม่เข้า")], "ทำได้ในอดีต → could", "can ในอดีต → could", S),
    (3, "R4", "Yesterday I ______ work late because of a meeting.", "had to", [("must", "must ไม่มีรูปอดีต ใช้ had to"), ("have to", "yesterday เป็นอดีต"), ("has to", "I ใช้ had to ในอดีต")], "ต้องในอดีต → had to", "must ในอดีต → had to", N),
    (3, "R5", "He has worked for 12 hours. He ______ be very tired.", "must", [("can't", "ทำงานมา 12 ชม. เหนื่อยแน่"), ("mustn't", "mustn't = ห้าม"), ("shouldn't", "ไม่ใช่คำแนะนำ")], "เดาอย่างมั่นใจ → must be", "มีหลักฐานชัด → must be (ต้องเป็นแน่ๆ)", N),
    (3, "R1", "She ______ speak three languages.", "can", [("cans", "modal ไม่เติม s"), ("can to", "can ไม่มี to"), ("is can", "ห้ามมี is หน้า modal")], "she + can + V1", "modal ไม่เติม s", S),
    (4, "R5", "That ______ be Tom. He's in Japan this week.", "can't", [("must", "เขาอยู่ญี่ปุ่น เป็นไปไม่ได้ที่จะเป็น Tom"), ("might", "มีหลักฐานชัดว่าไม่ใช่"), ("should", "ความหมายไม่เข้า")], "เป็นไปไม่ได้ → can't be", "เป็นไปไม่ได้ → can't be", N),
    (4, "R3", "All passengers ______ show their passports.", "must", [("might", "เป็นกฎ ไม่ใช่อาจจะ"), ("could", "ไม่ใช่การขอร้อง"), ("don't have to", "ขัดกับกฎการเดินทาง")], "กฎ → must", "กฎ / ประกาศ → must", N),
    (4, "R1", "We might ______ late tonight.", "be", [("are", "หลัง modal ใช้ be (V1)"), ("being", "หลัง modal ใช้ V1"), ("to be", "might ไม่มี to")], "might + be", "modal + be", S),
]
Z13_M = [
    (1, "R1", "I can ______ the guitar.", "play", [("plays", "หลัง can ใช้ V1"), ("to play", "can ไม่มี to"), ("playing", "หลัง can ใช้ V1")], "can + V1", "modal + V1", S),
    (2, "R3", "You ______ see a doctor about that cough.", "should", [("mustn't", "ห้ามไปหาหมอ ความหมายผิด"), ("can't", "ความหมายไม่เข้า"), ("don't", "ความหมายผิด")], "แนะนำ → should", "แนะนำ → should", M),
    (2, "R4", "It's free. You ______ pay.", "don't have to", [("mustn't", "= ห้ามจ่าย ความหมายแปลก"), ("have to", "ของฟรีไม่ต้องจ่าย"), ("must", "ขัดกับ free")], "ฟรี = ไม่จำเป็นต้องจ่าย", "ไม่จำเป็น → don't have to", N),
    (2, "R2", "______ I use your phone?", "Can", [("Must", "must ไม่ใช้ขออนุญาต"), ("Do", "Do I use ความหมายผิด"), ("Have", "*Have I use* ผิด: have ต้องตามด้วย V3 และไม่ใช้ขออนุญาต")], "ขออนุญาต → Can I ...?", "ขออนุญาต → Can / May I", S),
    (3, "R5", "I'm not sure. She ______ be at home.", "might", [("must", "ไม่แน่ใจ ไม่ใช่มั่นใจ"), ("can't", "ไม่แน่ใจ ไม่ใช่เป็นไปไม่ได้"), ("has to", "ความหมายไม่เข้า")], "ไม่แน่ใจ → might", "not sure → might", N),
    (3, "R4", "He ______ take the bus because his car broke down.", "had to", [("must to", "must ไม่มี to ตามหลัง และ must ไม่มีรูปอดีต ใช้ had to"), ("has to", "broke เป็นอดีต"), ("have", "ขาด to")], "ต้องในอดีต → had to", "อดีต → had to", N),
    (3, "R3", "You ______ touch that. It's very hot!", "mustn't", [("don't have to", "ไม่ใช่ไม่จำเป็น แต่เป็นการห้าม"), ("should", "ความหมายตรงข้าม"), ("could", "ความหมายตรงข้าม")], "อันตราย → ห้าม → mustn't", "ห้าม → mustn't", N),
    (4, "R5", "The lights are on. They ______ be at home.", "must", [("can't", "ไฟเปิดอยู่ น่าจะอยู่บ้าน"), ("mustn't", "mustn't = ห้าม"), ("don't have to", "ความหมายไม่เข้า")], "หลักฐานชัด → must be", "หลักฐาน → must be", N),
]
Z13_SHEET = """
# Z13 เอกสารสรุป: Modal verbs

## กฎเหล็ก: modal + V1 (ไม่ s · ไม่ to · ไม่ ing)
She **can swim**. ✓ · *She cans swim* ✗ · *She can to swim* ✗ · *She can swimming* ✗

| modal | ความหมาย | ตัวอย่าง |
|---|---|---|
| can | ทำได้ / ขออนุญาต | I **can** swim. · **Can** I sit here? |
| could | ทำได้ในอดีต / ขอร้องสุภาพ | I **could** swim at 5. · **Could** you help me? |
| should | ควร (แนะนำ) | You **should** rest. |
| must | ต้อง (กฎ / ผู้พูดเห็นว่าจำเป็น) | You **must** wear a seat belt. |
| mustn't | **ห้าม** | You **mustn't** smoke here. |
| have to / has to / had to | ต้อง (สถานการณ์บังคับ) | She **has to** wear a uniform. |
| don't have to | **ไม่จำเป็นต้อง** | You **don't have to** pay. It's free. |
| may / might | อาจจะ | It **might** rain. |

## ทริค 1: mustn't vs don't have to (คู่หลอกอันดับ 1)
| mustn't = ป้ายห้าม 🚫 | don't have to = ทางเลือก 🤷 |
|---|---|
| You mustn't park here. (จอดไม่ได้) | You don't have to come. (มาก็ได้ ไม่มาก็ได้) |

## ทริค 2: ระดับความมั่นใจ (เดา)
```
must be (แน่ๆ 95%) → should be → may / might be (อาจจะ 50%) → can't be (เป็นไปไม่ได้ 0%)
```

## ทริค 3: modal ไม่มีรูปอดีต → ยืมคำอื่น
- must → **had to** · can → **could** / was able to
"""
Z13_V = video("Z13", "modal + V1: ห้าม s ห้าม to ห้าม ing", 7, [
    ("0:00", "0:30", "Hook", "\"You mustn't come\" กับ \"You don't have to come\" ความหมายต่างกันมาก", "ป้ายห้าม vs เครื่องหมายคำถาม"),
    ("0:30", "1:30", "กฎเหล็ก (R1)", "modal + V1 ไม่ s ไม่ to ไม่ ing", "ป้ายห้าม 3 อัน"),
    ("1:30", "3:00", "can could should must (R2–R3)", "ทำได้ ขอร้อง ควร ต้อง ห้าม", "ตาราง"),
    ("3:00", "4:00", "have to / don't have to (R4)", "ผันตามประธานและ tense · ไม่จำเป็น ≠ ห้าม", "ป้ายเทียบ"),
    ("4:00", "5:00", "ระดับความมั่นใจ (R5)", "must be → might be → can't be", "เกจ 0–100%"),
    ("5:00", "6:30", "สาธิต 3 ข้อ", "ทำ P05, P09, P12", "ตัวจับเวลา"),
    ("6:30", "7:00", "สรุป", "\"modal + V1 · ห้าม = mustn't · ไม่จำเป็น = don't have to\"", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P05** *Tomorrow is Sunday, so I ______ get up early.* วันหยุด = ไม่จำเป็นต้องตื่น ไม่ใช่ห้ามตื่น → don't have to
- **P09** *Yesterday I ______ work late.* must ไม่มีรูปอดีต → had to
- **P12** *That ______ be Tom. He's in Japan this week.* เขาอยู่ญี่ปุ่น = เป็นไปไม่ได้ → can't
""")

# ============================================================ Z14
Z14_RULES = {
    "R1": "ทริคย้ายตัวช่วยตัวแรก: ประโยคมีตัวช่วย (am/is/are/was/were/have/has/had/will/can ...) → ย้ายตัวแรกไปหน้าประธาน: She is working. → Is she working?",
    "R2": "ไม่มีตัวช่วย (Present / Past Simple) → ยืม do / does / did แล้วกริยากลับเป็น V1: She works. → Does she work? · They went. → Did they go?",
    "R3": "ปฏิเสธ: ใส่ not หลังตัวช่วยตัวแรก (isn't, hasn't been, won't, can't) · ไม่มีตัวช่วย → don't / doesn't / didn't + V1",
    "R4": "Wh- question: Wh- + ตัวช่วย + ประธาน + กริยา (Where do you live? What are you doing? How long have you worked here?)",
    "R5": "ถามหาประธาน (Who / What เป็นผู้ทำ) ไม่ต้องยืม do: Who called you? (ไม่ใช่ Who did call you?) · Who broke the window?",
}
Z14_P = [
    (1, "R1", "______ she a teacher?", "Is", [("Does", "ไม่มีกริยาแท้ ใช้ be"), ("Do", "ไม่มีกริยาแท้ ใช้ be"), ("Are", "she ใช้ is")], "ย้าย is ไปหน้าประธาน", "มี be → ย้าย be", S),
    (1, "R2", "______ you like spicy food?", "Do", [("Are", "มีกริยาแท้ like ต้องยืม do"), ("Does", "you ใช้ do"), ("Is", "มีกริยาแท้ like")], "ไม่มีตัวช่วย → ยืม Do", "ไม่มีตัวช่วย → ยืม do / does / did", S),
    (2, "R2", "Did they ______ the match last night?", "win", [("won", "หลัง Did ใช้ V1"), ("wins", "หลัง Did ใช้ V1"), ("winning", "หลัง Did ใช้ V1")], "Did + V1", "ยืม did แล้ว → V1", S),
    (2, "R1", "______ you finished your homework?", "Have", [("Did", "finished ในที่นี้คือ V3 ใช้คู่กับ have"), ("Are", "are + V3 เป็น passive ความหมายผิด"), ("Do", "do + V3 ผิด")], "have + V3 → ย้าย Have", "เห็น V3 + ไม่มี be → Have / Has", N),
    (2, "R3", "He ______ coming to the party. He's sick.", "isn't", [("doesn't", "coming ต้องใช้ be"), ("don't", "coming ต้องใช้ be"), ("not", "ขาด is")], "is coming → isn't coming", "ปฏิเสธ → not หลังตัวช่วยตัวแรก", S),
    (2, "R4", "Where ______ your brother work?", "does", [("do", "your brother เอกพจน์"), ("is", "is + V1 ผิด"), ("did he", "ซ้ำประธาน")], "Wh- + does + ประธานเอกพจน์ + V1", "Wh- + ตัวช่วย + ประธาน + กริยา", S),
    (3, "R1", "______ the meeting finish by 5?", "Will", [("Does", "ความหมายเป็นอนาคต (by 5)"), ("Is", "Is + V1 ผิด"), ("Has", "Has + V1 ผิด")], "อนาคต → Will + S + V1", "อนาคต → Will", N),
    (3, "R3", "I ______ seen that film yet.", "haven't", [("didn't", "seen เป็น V3 ใช้คู่กับ have"), ("don't", "do + V3 ผิด"), ("hasn't", "I ใช้ haven't")], "have + V3 → haven't", "V3 + yet → haven't", S),
    (3, "R5", "Who ______ the window?", "broke", [("did break", "ถามหาผู้ทำ (ประธาน) ไม่ต้องยืม did"), ("did broke", "หลัง did ต้องใช้ V1 ไม่ใช่ V2 *broke* และถามหาผู้ทำไม่ต้องยืม did"), ("breaked", "ไม่มีรูปนี้")], "Who เป็นประธาน → Who + V2", "ถามหาผู้ทำ → ไม่ยืม do", N),
    (3, "R4", "What ______ you doing when I called?", "were", [("did", "doing ต้องใช้ be"), ("are", "called เป็นอดีต"), ("was", "you ใช้ were")], "were + you + V-ing", "เห็น V-ing → ตัวช่วย be", N),
    (3, "R2", "She ______ eat breakfast this morning.", "didn't", [("doesn't", "this morning ผ่านไปแล้ว"), ("wasn't", "wasn't + V1 ผิด"), ("hasn't", "hasn't + V1 ผิด")], "อดีต + ปฏิเสธ + V1 → didn't", "ไม่มีตัวช่วย อดีต → didn't + V1", S),
    (4, "R4", "How long ______ she been living here?", "has", [("does", "been ต้องใช้กับ have/has"), ("is", "is + been ผิด"), ("did", "did + been ผิด")], "has + she + been + V-ing", "เห็น been → have / has / had", N),
    (4, "R5", "Who ______ you about the news?", "told", [("did tell", "ถามหาผู้ทำ ไม่ต้องยืม did"), ("did told", "หลัง did ต้องใช้ V1 ไม่ใช่ V2 *told* และถามหาผู้ทำไม่ต้องยืม did"), ("tell", "ต้องเป็นอดีต")], "Who = ผู้บอก (ประธาน) → Who told you?", "ถามหาประธาน → Wh- + กริยาเลย", N),
    (4, "R3", "The package ______ been delivered yet.", "hasn't", [("didn't", "been ใช้กับ has"), ("isn't", "isn't been ผิด"), ("haven't", "the package เอกพจน์")], "has been → hasn't been", "ปฏิเสธ → not หลังตัวแรก", S),
]
Z14_M = [
    (1, "R2", "______ he play football?", "Does", [("Is", "มีกริยาแท้ play"), ("Do", "he ใช้ does"), ("Are", "มีกริยาแท้")], "ยืม Does", "he + กริยาแท้ → Does", S),
    (2, "R1", "______ they waiting for us?", "Are", [("Do", "waiting ต้องใช้ be"), ("Have", "have + V-ing ขาด been"), ("Is", "they ใช้ are")], "are waiting → Are they waiting?", "ย้ายตัวช่วยตัวแรก", S),
    (2, "R3", "We ______ go to school yesterday.", "didn't", [("don't", "yesterday เป็นอดีต"), ("weren't", "weren't + V1 ผิด"), ("haven't", "haven't + V1 ผิด")], "อดีต + V1 → didn't", "didn't + V1", S),
    (2, "R4", "What time ______ the train leave?", "does", [("do", "the train เอกพจน์"), ("is", "is + V1 ผิด"), ("has", "has + V1 ผิด")], "Wh- + does + เอกพจน์ + V1", "Wh- + does + S + V1", S),
    (3, "R5", "Who ______ this cake? It's delicious!", "made", [("did make", "ถามหาผู้ทำ ไม่ยืม did"), ("did made", "หลัง did ต้องใช้ V1 ไม่ใช่ V2 *made* และถามหาผู้ทำไม่ต้องยืม did"), ("make", "ต้องเป็นอดีต")], "Who + V2", "ถามหาผู้ทำ → ไม่ยืม do", N),
    (3, "R1", "______ you ever been to Chiang Rai?", "Have", [("Did", "been ใช้กับ have"), ("Are", "are + been ผิด"), ("Do", "do + been ผิด")], "ever + been → Have you", "ever / been → Have", S),
    (3, "R3", "She ______ come tomorrow. She's busy.", "won't", [("doesn't", "tomorrow เป็นอนาคต"), ("didn't", "เป็นอดีต"), ("isn't", "isn't + V1 ผิด")], "อนาคต + ปฏิเสธ → won't + V1", "won't = will not", S),
    (4, "R4", "Why ______ you call me last night?", "didn't", [("don't", "last night เป็นอดีต"), ("weren't", "weren't + V1 ผิด"), ("haven't", "last night ไม่ใช้ have")], "Why + didn't + you + V1", "Wh- + did(n't) + S + V1", N),
]
Z14_SHEET = """
# Z14 เอกสารสรุป: คำถามและปฏิเสธทุก Tense

## ทริค "ย้ายตัวช่วยตัวแรก"
| บอกเล่า | คำถาม | ปฏิเสธ |
|---|---|---|
| She **is** working. | **Is** she working? | She **isn't** working. |
| They **have** finished. | **Have** they finished? | They **haven't** finished. |
| It **will** rain. | **Will** it rain? | It **won't** rain. |
| He **has been** waiting. | **Has** he been waiting? | He **hasn't** been waiting. |
| You **can** swim. | **Can** you swim? | You **can't** swim. |

ตัวช่วย**ตัวแรก**เท่านั้นที่ย้าย / รับ not ตัวที่เหลืออยู่ที่เดิม

## ไม่มีตัวช่วย → ยืม do / does / did
| บอกเล่า | คำถาม | ปฏิเสธ |
|---|---|---|
| You **like** it. | **Do** you like it? | You **don't** like it. |
| She **works**. | **Does** she **work**? | She **doesn't work**. |
| They **went**. | **Did** they **go**? | They **didn't go**. |

ยืม do / does / did แล้ว → กริยา**กลับเป็น V1** (s และ V2 ถูกตัวช่วยแบกไปแล้ว)

## Wh- question
**Wh- + ตัวช่วย + ประธาน + กริยา**
- Where **do** you live? · What **are** you doing? · How long **have** you worked here?

## ข้อยกเว้น: ถามหาผู้ทำ (Who / What เป็นประธาน)
ไม่ต้องยืม do
- **Who called** you? ✓ (*Who did call you?* ✗)
- **What happened**? ✓
- เทียบ: **Who did** you call? = คุณโทรหาใคร (Who เป็นกรรม → ยืม did)
"""
Z14_V = video("Z14", "ทำคำถามทุก Tense ด้วยกฎข้อเดียว", 7, [
    ("0:00", "0:30", "Hook", "12 Tense ทำคำถามได้ด้วยกฎเดียว: ย้ายตัวช่วยตัวแรก", "ลูกศรกระโดด"),
    ("0:30", "2:00", "ย้ายตัวช่วยตัวแรก (R1, R3)", "is / have / will / can ย้ายไปหน้า · not อยู่หลังตัวแรก", "บล็อกเลื่อน"),
    ("2:00", "3:20", "ยืม do / does / did (R2)", "ไม่มีตัวช่วย → ยืม · กริยากลับ V1", "กระเป๋าแบก s / V2"),
    ("3:20", "4:20", "Wh- question (R4)", "Wh- + ตัวช่วย + ประธาน + กริยา", "สูตร 4 บล็อก"),
    ("4:20", "5:00", "ถามหาผู้ทำ (R5)", "Who called you? ไม่ยืม did", "ป้ายข้อยกเว้น"),
    ("5:00", "6:30", "สาธิต 3 ข้อ", "ทำ P04, P09, P12", "ตัวจับเวลา"),
    ("6:30", "7:00", "สรุป", "\"มีตัวช่วย → ย้าย · ไม่มี → ยืม do\"", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P04** *______ you finished your homework?* finished ที่นี่เป็น V3 → ตัวช่วยคือ have → Have
- **P09** *Who ______ the window?* ถามหาผู้ทำ (Who = ประธาน) → ไม่ยืม did → broke
- **P12** *How long ______ she been living here?* เห็น been → ตัวช่วย has → has
""")

# ============================================================ Z15
Z15_RULES = {
    "R1": "If แบบ 0 (ความจริง): If + V1, V1 · If you heat ice, it melts.",
    "R2": "If แบบ 1 (เป็นไปได้จริงในอนาคต): If + V1/V-s, will + V1 · If it rains, I will stay home. (หลัง If ห้าม will)",
    "R3": "If แบบ 2 (สมมติ ฝัน ไม่จริงตอนนี้): If + V2, would + V1 · If I had money, I would buy a car. · be ใช้ were กับทุกประธาน (If I were you ...)",
    "R4": "If แบบ 3 (เสียดายอดีต): If + had V3, would have + V3 · If I had studied, I would have passed.",
    "R5": "ทริคถอยหลัง 1 ขั้น: ยิ่งไม่จริง ยิ่งถอย tense · unless = if ... not · สลับประโยคได้ ถ้า If ขึ้นก่อนใส่ comma",
}
Z15_P = [
    (1, "R2", "If it ______ tomorrow, we will cancel the trip.", "rains", [("will rain", "หลัง If ห้าม will"), ("rained", "แบบ 1 ใช้ V1/V-s"), ("would rain", "หลัง If ห้าม would")], "If แบบ 1: If + V-s, will + V1", "หลัง If ห้าม will", S),
    (1, "R1", "If you heat water to 100°C, it ______.", "boils", [("will boiled", "หลัง will ต้องใช้ V1 ไม่ใช่ V2 และความจริงใช้ V1 เฉยๆ"), ("would boil", "เป็นความจริง ไม่ใช่สมมติ"), ("boiled", "ความจริงใช้ปัจจุบัน")], "ความจริงทางวิทยาศาสตร์ → แบบ 0: V1, V1", "ความจริง → If + V1, V1", S),
    (2, "R2", "If you study hard, you ______ the exam.", "will pass", [("would pass", "เป็นไปได้จริง ใช้ will"), ("passed", "ผิด tense"), ("will passed", "หลัง will ใช้ V1")], "เป็นไปได้จริง → will + V1", "If + V1, will + V1", S),
    (2, "R3", "If I ______ a millionaire, I would buy a house by the sea.", "were", [("am", "สมมติ (ไม่จริงตอนนี้) ต้องถอยเป็น were"), ("will be", "หลัง If ห้าม will"), ("would be", "หลัง If ห้าม would")], "สมมติ → If + were", "ฝัน / ไม่จริง → If + V2 (be → were)", N),
    (2, "R3", "If I had a car, I ______ drive you home.", "would", [("will", "If + V2 (had) คู่กับ would"), ("am", "am + V1 ผิด"), ("did", "If + V2 (had) เป็นการสมมติ ต้องคู่กับ would ไม่ใช่ did")], "If + V2 → would + V1", "had (V2) → คู่กับ would", S),
    (3, "R3", "If I ______ you, I would apologise.", "were", [("was being", "If I were you เป็นรูปตายตัว ไม่ใช้ *was being*"), ("am", "ให้คำแนะนำแบบสมมติ ใช้ were"), ("will be", "หลัง If ห้าม will")], "If I were you = ถ้าฉันเป็นคุณ (ให้คำแนะนำ)", "If I were you → would", S),
    (3, "R4", "If I had left earlier, I ______ the bus.", "would have caught", [("would catch", "เหตุการณ์ในอดีต ต้องเป็น would have V3"), ("will catch", "ผิดแบบ"), ("caught", "ผิดแบบ")], "If + had V3 → would have + V3", "had V3 → would have V3", N),
    (3, "R2", "I will call you if I ______ any news.", "hear", [("will hear", "หลัง if ห้าม will"), ("heard", "แบบ 1 ใช้ V1"), ("would hear", "หลัง if ห้าม would")], "if อยู่ท้ายก็ใช้กฎเดิม: if + V1", "if อยู่ตรงไหน หลัง if ก็ห้าม will", N),
    (3, "R5", "You will be late ______ you hurry.", "unless", [("if", "if ทำให้ความหมายกลับ (ถ้ารีบจะสาย)"), ("when", "ความหมายไม่เข้า"), ("because", "ความหมายไม่เข้า")], "unless = if ... not (ถ้าไม่รีบจะสาย)", "unless = if not", M),
    (4, "R4", "If she ______ harder, she would have passed.", "had studied", [("studied", "ผลเป็น would have V3 ต้องใช้ had V3"), ("has studied", "ผิดแบบ"), ("would study", "หลัง If ห้าม would")], "แบบ 3 → If + had + V3", "would have V3 ↔ had V3", N),
    (4, "R3", "What would you do if you ______ the lottery?", "won", [("win", "would → If + V2"), ("will win", "หลัง if ห้าม will"), ("would win", "หลัง if ห้าม would")], "สมมติ → If + V2 won", "would ↔ If + V2", N),
    (4, "R1", "If you mix red and blue, you ______ purple.", "get", [("will got", "หลัง will ต้องใช้ V1 ไม่ใช่ V2 *got* และความจริงใช้ V1 เฉยๆ"), ("would get", "เป็นความจริง"), ("got", "ความจริงใช้ปัจจุบัน")], "ความจริง → V1, V1", "ความจริง → แบบ 0", S),
    (5, "R4", "We would have won if our best player ______ injured.", "hadn't been", [("wasn't", "ผลเป็น would have V3 ต้องใช้ had V3"), ("isn't", "เป็นเหตุการณ์ในอดีต"), ("won't be", "หลัง if ห้าม will")], "แบบ 3 ปฏิเสธ → hadn't + been", "would have V3 ↔ had(n't) V3", N),
    (5, "R5", "If I ______ more time, I would learn Japanese.", "had", [("have", "ผล would → ต้องถอยเป็น V2"), ("will have", "หลัง If ห้าม will"), ("had had", "had had เป็นแบบ 3 แต่ผลเป็น would + V1")], "ไม่จริงตอนนี้ → ถอย have → had", "ถอยหลัง 1 ขั้น", N),
]
Z15_M = [
    (1, "R2", "If you ______ now, you will catch the train.", "leave", [("will leave", "หลัง If ห้าม will"), ("left", "แบบ 1 ใช้ V1"), ("would leave", "หลัง If ห้าม would")], "If + V1, will + V1", "หลัง If ห้าม will", S),
    (2, "R1", "Ice ______ if you heat it.", "melts", [("would melt", "ความจริง"), ("melted", "ความจริงใช้ปัจจุบัน"), ("will melted", "หลัง will ต้องใช้ V1 ไม่ใช่ V2 *melted* และความจริงใช้ V1")], "ความจริง → V1", "แบบ 0", S),
    (2, "R3", "If I ______ his number, I would call him.", "knew", [("know", "ผล would → If + V2"), ("will know", "หลัง If ห้าม will"), ("would know", "หลัง If ห้าม would")], "ไม่รู้เบอร์จริงๆ (สมมติ) → V2", "would ↔ V2", N),
    (2, "R2", "If she calls, I ______ tell her you're out.", "will", [("would", "If + V-s → will"), ("am", "am + V1 ผิด"), ("did", "If + V-s (calls) เป็นแบบ 1 ต้องคู่กับ will ไม่ใช่ did")], "If + V-s → will", "calls ↔ will", S),
    (3, "R4", "If they had booked early, they ______ cheaper tickets.", "would have got", [("would get", "อดีตต้องเป็น would have V3"), ("will get", "ผิดแบบ"), ("got", "ผิดแบบ")], "had V3 → would have V3", "แบบ 3", N),
    (3, "R3", "If I were you, I ______ take that job.", "would", [("will", "If I were → would"), ("am", "*am take* ผิด: am ไม่ตามด้วย V1 และ If I were you คู่กับ would"), ("was", "*was take* ผิด: was ไม่ตามด้วย V1 และ If I were you คู่กับ would")], "If I were you, I would ...", "If I were you → would", S),
    (3, "R5", "______ you water the plants, they will die.", "Unless", [("If", "ความหมายกลับ: ถ้ารดน้ำจะตาย"), ("When", "ความหมายไม่เข้า"), ("Because", "ความหมายไม่เข้า")], "Unless = ถ้าไม่", "unless = if not", M),
    (4, "R4", "If I had known about the party, I ______.", "would have come", [("would come", "อดีตต้องเป็น would have V3"), ("will come", "ผิดแบบ"), ("came", "ผิดแบบ")], "แบบ 3 → would have + V3", "เสียดายอดีต → would have V3", N),
]
Z15_SHEET = """
# Z15 เอกสารสรุป: If 4 แบบ

| แบบ | ใช้เมื่อ | If ... | ผล | ตัวอย่าง |
|---|---|---|---|---|
| 0 | **จริงเสมอ** | V1 | V1 | If you heat ice, it **melts**. |
| 1 | **เป็นไปได้** (อนาคต) | V1 / V-s | will + V1 | If it **rains**, I **will stay** home. |
| 2 | **ฝัน / สมมติ** (ไม่จริงตอนนี้) | V2 (be → were) | would + V1 | If I **had** money, I **would buy** a car. |
| 3 | **เสียดาย** (อดีตที่เปลี่ยนไม่ได้) | had + V3 | would have + V3 | If I **had studied**, I **would have passed**. |

## ทริค 1: จำ 4 คำ "จริง → เป็นไปได้ → ฝัน → เสียดาย"
## ทริค 2: ถอยหลัง 1 ขั้น
ยิ่งไม่จริง ยิ่งถอย tense: have → **had** (แบบ 2) · had → **had had** / had V3 (แบบ 3) · will → **would** → **would have**

## ทริค 3: จับคู่ให้ถูก
| ถ้าเห็น | อีกฝั่งต้องเป็น |
|---|---|
| will | If + V1 |
| would + V1 | If + V2 |
| would have + V3 | If + had V3 |

## กฎที่ต้องจำ
- หลัง **If** ห้าม will / would เสมอ
- **If I were you, I would ...** (ใช้ were กับทุกประธาน)
- **unless** = if ... not: You'll be late **unless** you hurry.
- If ขึ้นต้น → ใส่ comma · If อยู่กลาง → ไม่ต้อง: I'll call you if I hear anything.
"""
Z15_V = video("Z15", "If 4 แบบ: จริง เป็นไปได้ ฝัน เสียดาย", 8, [
    ("0:00", "0:30", "Hook", "\"ถ้าฉันรวย\" กับ \"ถ้าฝนตก\" ใช้ If คนละแบบ", "2 ภาพ"),
    ("0:30", "1:30", "แบบ 0 และ 1 (R1–R2)", "จริงเสมอ · เป็นไปได้ + ห้าม will หลัง If", "ไทม์ไลน์ปัจจุบัน/อนาคต"),
    ("1:30", "3:00", "แบบ 2 ฝัน (R3)", "If + V2, would + V1 · If I were you", "ฟองความฝัน"),
    ("3:00", "4:20", "แบบ 3 เสียดาย (R4)", "If + had V3, would have V3", "ย้อนเวลา"),
    ("4:20", "5:20", "ถอยหลัง 1 ขั้น + จับคู่ (R5)", "will ↔ V1 · would ↔ V2 · would have ↔ had V3 · unless", "ตารางจับคู่"),
    ("5:20", "7:20", "สาธิต 3 ข้อ", "ทำ P04, P07, P09", "ตัวจับเวลา"),
    ("7:20", "8:00", "สรุป", "\"ดูอีกฝั่งของ If แล้วจับคู่\"", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P04** *If I ______ a millionaire, I would buy a house by the sea.* อีกฝั่งเป็น would → ฝัน → If + V2 · be ใช้ were
- **P07** *If I had left earlier, I ______ the bus.* If + had V3 → อีกฝั่ง would have V3 → would have caught
- **P09** *You will be late ______ you hurry.* ถ้าไม่รีบจะสาย → if not = unless
""")

# ============================================================ Z16 (review + exit test)
Z20_SHEET = """
# Z20 เอกสารสรุป: ทบทวนทั้งคอร์ส + แบบทดสอบจบคอร์ส

**บทสุดท้ายของ Grammar Zero:** ทวนทริคหลัก แล้วทำแบบทดสอบ 35 ข้อ 35 นาที ผ่าน 25 ข้อ

## 6 ทริคที่ต้องจำให้ขึ้นใจ
| ทริค | สรุป | บท |
|---|---|---|
| ต้องมีกริยา | I **am** hungry. (ไม่ใช่ I hungry) | Z01 |
| เขา เธอ มัน เติม s | She work**s** · doesn't + V1 | Z02 |
| 3 เวลา × 4 รูปแบบ | ตัวช่วยตัวแรกบอกเวลา ท้ายกริยาบอกรูปแบบ | Z04 |
| ต่อบล็อก | กำลัง = be + ing · แล้ว = have + V3 · ทำมาตลอด = have been + ing | Z04, Z08 |
| Passive | be ผันตาม tense เดิม + V3 · by zombies | Z11, Z12 |
| คำถาม | ย้ายตัวช่วยตัวแรก · ไม่มี → ยืม do / does / did | Z14 |

## 10 จุดที่พลาดบ่อยที่สุด
| ถูก | ผิด | บท |
|---|---|---|
| She **works** here. | She is work here. | Z02 |
| I **saw** him yesterday. | I have seen him yesterday. | Z07 |
| I **know** the answer now. | I am knowing ... | Z05 |
| Did you **go**? | Did you went? | Z06 |
| When I **get** home, I'll call. | When I will get home ... | Z09 |
| The accident **happened**. | The accident was happened. | Z11 |
| The song **was written** by ... | The song was wrote ... | Z11 |
| She **can swim**. | She cans swim / can to swim | Z13 |
| You **don't have to** pay. (ไม่จำเป็น) | สับสนกับ mustn't (ห้าม) | Z13 |
| If I **were** you, I **would** ... | If I am you, I will ... | Z15 |

## แบบทดสอบจบคอร์ส GZ-001
| หมวด | ข้อ | ทวนบท |
|---|---|---|
| พื้นฐานประโยค | 5 | Z01, Z02, Z03 |
| Tense | 13 | Z04–Z10 |
| Active / Passive | 5 | Z11, Z12 |
| Modal / คำถาม / If | 7 | Z13, Z14, Z15 |
| Gerund / เปรียบเทียบ / Relative / Reported | 5 | Z16, Z17, Z18, Z19 |

## อ่านผล
- **ผ่าน 25 ข้อขึ้นไป:** พื้นฐานไวยากรณ์แน่นแล้ว ไปต่อคอร์สตามเป้าหมาย (TOEIC, ก.พ., มหาวิทยาลัย, ไปเรียนต่อ)
- **19–24 ข้อ:** ทวนบทของหมวดที่ได้ % ต่ำสุด 2–3 วัน แล้วทำใหม่
- **ต่ำกว่า 19 ข้อ:** ทำแบบฝึกของบทในหมวดที่อ่อนอีกรอบ ก่อนทำแบบทดสอบใหม่
"""
Z20_V = video("Z20", "ทวน 6 ทริค ก่อนสอบจบคอร์ส", 6, [
    ("0:00", "0:30", "Hook", "20 บท สรุปเหลือ 6 ทริค", "การ์ด 6 ใบ"),
    ("0:30", "3:00", "6 ทริค", "ต้องมีกริยา · เติม s · ตาราง 3×4 · ต่อบล็อก · passive · ย้ายตัวช่วย", "การ์ดพลิกทีละใบ"),
    ("3:00", "4:30", "10 จุดที่พลาดบ่อย", "ไล่ตารางถูก-ผิด", "ป้ายถูก-ผิด"),
    ("4:30", "5:30", "วิธีทำแบบทดสอบ", "35 ข้อ 35 นาที ข้อละ 1 นาที · ข้อไหนไม่แน่ใจข้ามก่อน", "ตัวจับเวลา"),
    ("5:30", "6:00", "สรุป", "\"ผ่าน 25 ข้อ = พร้อมไปคอร์สตามเป้าหมาย\"", "ปุ่ม เริ่มแบบทดสอบ"),
], """
- ไม่มีช่วงสาธิตในบทนี้ ใช้เวลาทวน 6 ทริคและ 10 จุดที่พลาดบ่อย แล้วทำแบบทดสอบจบคอร์ส
""")

for lid, rules, sheet, vid, p, m, qt in (("Z13", Z13_RULES, Z13_SHEET, Z13_V, Z13_P, Z13_M, "modals"),
                                         ("Z14", Z14_RULES, Z14_SHEET, Z14_V, Z14_P, Z14_M, "questions_negatives"),
                                         ("Z15", Z15_RULES, Z15_SHEET, Z15_V, Z15_P, Z15_M, "conditionals")):
    write(ROOT, lid, qt, sheet, vid, rules, p, m)
d16 = Path(ROOT) / "course" / "grammar-zero" / "lessons" / "Z20"
d16.mkdir(parents=True, exist_ok=True)
(d16 / "sheet.md").write_text(Z20_SHEET.strip() + "\n", encoding="utf-8")
(d16 / "video-script.md").write_text(Z20_V.strip() + "\n", encoding="utf-8")

# ------------------------------------------------------------ exit test GZ-001 (new items, not in any lesson)
EX = {
 "extras": [
    (2, "R", "I'm thinking about ______ a new job.", "finding", [("to find", "หลังบุพบท about ใช้ V-ing"), ("find", "หลังบุพบท about ใช้ V-ing"), ("found", "หลังบุพบท about ใช้ V-ing")], "หลังบุพบท → V-ing", "หลังบุพบท → V-ing", S),
    (3, "R", "They agreed ______ the meeting to Monday.", "to move", [("moving", "agree + to V1"), ("move", "ขาด to"), ("moved", "ต้องเป็น to V1")], "agree + to V1", "agree → to V1", S),
    (3, "R", "This sofa is ______ than the old one.", "more comfortable", [("comfortabler", "คำยาวใช้ more"), ("most comfortable", "มี than ใช้ขั้นกว่า"), ("more comfortabler", "ห้ามซ้อน")], "คำยาว + than → more", "นับพยางค์", S),
    (3, "R", "The woman ______ bag was stolen called the police.", "whose", [("who", "ตามด้วยคำนาม bag = กระเป๋าของเธอ"), ("which", "ผู้หญิงเป็นคน"), ("where", "ไม่ใช่สถานที่")], "ของ + คำนาม → whose", "whose + คำนาม", N),
    (4, "R", "\"I will be there.\" → He said he ______ be there.", "would", [("will", "said → ถอย will → would"), ("can", "ผิดความหมาย"), ("is", "*is be* ผิด: มี be อยู่แล้ว ต้องถอย will → would")], "will → would", "ถอย tense 1 ขั้น", N),
 ],
 "basics": [
    (1, "R", "My grandparents ______ in a small village.", "live", [("lives", "my grandparents พหูพจน์"), ("living", "ขาด are"), ("is live", "is + V1 ผิด")], "พหูพจน์ → V1", "หลายคน → ไม่เติม s", S),
    (2, "R", "The news ______ very surprising.", "was", [("were", "news นับไม่ได้ ใช้เอกพจน์"), ("are", "news เอกพจน์"), ("have", "ต้องมี be")], "news เป็นเอกพจน์", "news / information = เอกพจน์", N),
    (2, "R", "She speaks Japanese ______.", "fluently", [("fluent", "ขยายกริยา speaks ต้องเป็น adverb"), ("fluency", "เป็นคำนาม"), ("more fluent", "ไม่มีการเปรียบเทียบ")], "ขยายกริยา → adverb", "ขยายกริยา → -ly", S),
    (3, "R", "I have ______ my phone. Have you seen it?", "lost", [("lose", "หลัง have ใช้ V3"), ("losed", "ไม่มีรูปนี้"), ("loosed", "ไม่มีรูปนี้")], "lose-lost-lost", "ABB: lose lost lost", S),
    (3, "R", "Every student ______ a laptop.", "needs", [("need", "every + เอกพจน์ ต้องเติม s"), ("are needing", "need ไม่ใช้ ing"), ("needing", "ขาดกริยาแท้")], "every → เอกพจน์", "every → เติม s", N),
 ],
 "tense": [
    (2, "R", "My mother ______ dinner right now.", "is cooking", [("cooks", "right now = กำลัง"), ("cooked", "เป็นอดีต"), ("has cooked at", "*cooked at dinner* ใช้ at ผิดที่ และ right now ต้องใช้ is cooking")], "right now → is + V-ing", "now → be + ing", S),
    (2, "R", "We ______ to Hua Hin three years ago.", "moved", [("have moved", "ago ใช้ V2"), ("move", "ago เป็นอดีต"), ("were move", "were ไม่ตามด้วย V1 และ ago ต้องใช้ V2 *moved*")], "ago → V2", "ago → V2", S),
    (2, "R", "He ______ never eaten sushi.", "has", [("have", "he ใช้ has"), ("is", "is + V3 เป็น passive"), ("did", "did + V3 ผิด")], "has + never + V3", "never + V3 → has", S),
    (3, "R", "I ______ in this company since 2021.", "have worked", [("work", "since → Perfect"), ("worked", "ยังทำอยู่ถึงตอนนี้"), ("am working since", "since ซ้ำกับ since 2021 และ since ต้องใช้ have + V3")], "since → have + V3", "since → have V3", S),
    (3, "R", "While she ______, someone stole her bag.", "was shopping", [("shopped", "while + เหตุการณ์ยาว"), ("is shopping", "stole เป็นอดีต"), ("has shopped", "ผิดแบบ")], "while + was + V-ing", "while → was + ing", N),
    (3, "R", "Look at the sky! It ______ snow.", "is going to", [("will to", "will ไม่มี to ตามหลัง: *will to snow* ไม่มีในภาษาอังกฤษ"), ("goes to", "be going to ต้องมี be: *goes to snow* ไม่ใช่รูปอนาคต"), ("is snowing to", "*is snowing to snow* กริยาซ้ำ ต้องเป็น is going to")], "เห็นหลักฐาน → going to", "หลักฐาน → going to", N),
    (3, "R", "I'll text you as soon as I ______.", "land", [("will land", "หลัง as soon as ห้าม will"), ("landed", "เป็นอดีต"), ("am land", "am ไม่ตามด้วย V1 หลัง as soon as ใช้ V1 เลย (land)")], "as soon as + อนาคต → V1", "as soon as / when → V1", N),
    (3, "R", "This soup ______ delicious.", "tastes", [("is tasting", "taste (รสชาติ) ไม่ใช้ ing"), ("taste", "this soup เอกพจน์"), ("tasted at", "*tasted at delicious* at เกินมา และรสตอนนี้ใช้ tastes")], "taste = มีรสชาติ ไม่ใช้ ing", "stative → ไม่ใช้ ing", N),
    (4, "R", "When I got home, my sister ______ all the cake.", "had eaten", [("has eaten", "got เป็นอดีต"), ("eats", "เป็นปัจจุบัน"), ("will eat", "เป็นอนาคต")], "กินหมดก่อนฉันกลับถึงบ้าน → had + V3", "เกิดก่อน → had V3", N),
    (4, "R", "She ______ for an hour. She's out of breath.", "has been running", [("runs", "ไม่ใช่ประจำ"), ("ran at", "*ran at for an hour* at เกินมา และผลยังเห็นอยู่ต้องใช้ has been running"), ("had been running", "she's เป็นปัจจุบัน")], "ทำต่อเนื่องมาถึงตอนนี้ → has been + V-ing", "for + ผลตอนนี้ → have been + ing", N),
    (4, "R", "By the end of this year, I ______ 500 English words.", "will have learned", [("will learn at", "*learn at 500 words* at เกินมา และ By + อนาคต ต้องใช้ will have V3"), ("have learned", "อนาคต ต้องมี will"), ("learned", "เป็นอดีต")], "By + อนาคต → will have + V3", "By + อนาคต → will have V3", N),
    (4, "R", "At 7 p.m. tomorrow, we ______ dinner with our clients.", "will be having", [("will have at", "*have at dinner* at เกินมา และกำลังทำในอนาคตใช้ will be having"), ("have", "เป็นปัจจุบัน"), ("had", "เป็นอดีต")], "จุดเวลาในอนาคต + กำลัง → will be + V-ing", "will be + ing", N),
    (5, "R", "They ______ for two hours when the rain finally stopped.", "had been walking", [("have been walking", "stopped เป็นอดีต"), ("walk", "เป็นปัจจุบัน"), ("are walking", "เป็นปัจจุบัน")], "ทำต่อเนื่องจนถึงจุดในอดีต → had been + V-ing", "had been + ing", N),
 ],
 "voice": [
    (2, "R", "Thai food ______ all over the world.", "is loved", [("loves", "อาหารรักเองไม่ได้"), ("is loving", "ความหมายผิด"), ("loved at", "at เกินมาและขาด is: ถูกรักต้องเป็น is loved")], "ถูกรัก → is + V3", "ทำเองไม่ได้ → be + V3", S),
    (3, "R", "The thief ______ by the police yesterday.", "was caught", [("caught", "หัวขโมยไม่ได้เป็นผู้จับ"), ("is caught", "yesterday เป็นอดีต"), ("was catched", "catch-caught-caught")], "อดีต + ถูกจับ → was + V3", "by + คน → passive", S),
    (3, "R", "Your order ______ at the moment.", "is being prepared", [("is preparing", "ออร์เดอร์ทำตัวเองไม่ได้"), ("prepares", "ผิดความหมาย"), ("has prepared", "ผิดความหมาย")], "กำลังถูกเตรียม → is being + V3", "กำลังถูกทำ → being V3", N),
    (4, "R", "All the documents must ______ by Friday.", "be signed", [("sign", "เอกสารเซ็นตัวเองไม่ได้"), ("signed", "หลัง must ต้องมี be"), ("been signed", "หลัง must ใช้ be")], "must + be + V3", "modal + be + V3", S),
    (4, "R", "Something strange ______ last night.", "happened", [("was happened", "happen ทำ passive ไม่ได้"), ("is happened", "happen ไม่มีกรรม"), ("has happen", "has ต้องตามด้วย V3 ไม่ใช่ V1 และ last night ต้องใช้ V2 happened")], "happen → active", "happen ห้าม passive", N),
 ],
 "structures": [
    (2, "R", "You ______ wear a helmet when you ride a motorbike. It's the law.", "must", [("might", "เป็นกฎหมาย ไม่ใช่อาจจะ"), ("don't have to", "ขัดกับกฎหมาย"), ("could", "ไม่ใช่การขอร้อง")], "กฎหมาย → must", "กฎ → must", N),
    (2, "R", "______ your father work on weekends?", "Does", [("Is", "มีกริยาแท้ work"), ("Do", "your father เอกพจน์"), ("Has", "has + V1 ผิด")], "ยืม Does + V1", "เอกพจน์ + กริยาแท้ → Does", S),
    (3, "R", "Who ______ you to the airport?", "drove", [("did drive", "ถามหาผู้ทำ ไม่ยืม did"), ("did drove", "หลัง did ต้องใช้ V1 ไม่ใช่ V2 *drove* และถามหาผู้ทำไม่ยืม did"), ("driving", "ขาดกริยาแท้")], "Who เป็นประธาน → Who + V2", "ถามหาผู้ทำ → ไม่ยืม did", N),
    (3, "R", "If you ______ hungry, there's some food in the fridge.", "are", [("will be", "หลัง If ห้าม will"), ("were", "เป็นเรื่องจริงตอนนี้ ไม่ใช่สมมติ"), ("would be", "หลัง If ห้าม would")], "เป็นไปได้จริง → If + V1", "หลัง If ห้าม will", N),
    (3, "R", "You ______ bring anything. We have everything.", "don't have to", [("mustn't", "= ห้าม ความหมายแรงเกิน"), ("have to", "ขัดกับ We have everything"), ("must", "ขัดความหมาย")], "ไม่จำเป็นต้องเอาอะไรมา", "ไม่จำเป็น → don't have to", N),
    (4, "R", "If I ______ the answer, I would tell you.", "knew", [("know", "would → If + V2"), ("will know", "หลัง If ห้าม will"), ("would know", "หลัง If ห้าม would")], "would ↔ If + V2", "would ↔ V2", N),
    (5, "R", "If you had asked me, I ______ you.", "would have helped", [("would help", "อดีต → would have V3"), ("will help", "ผิดแบบ"), ("helped", "ผิดแบบ")], "had V3 ↔ would have V3", "แบบ 3", N),
 ],
}
SEC = [("basics", "พื้นฐานประโยค"), ("tense", "Tense"), ("voice", "Active / Passive"), ("structures", "Modal / คำถาม / If"), ("extras", "Gerund / เปรียบเทียบ / Relative / Reported")]
allits, n = [], 1
for sec, _ in SEC:
    its = items("GZ-001-", f"exit_{sec}", EX[sec], seed=f"GZ001{sec}", pool="grammar_exit", start=n)
    for it in its:
        it["section"] = sec
        it["n"] = int(it["item_id"].rsplit("-", 1)[1])
        it["rule"] = None
        del it["part"], it["skill"]
    allits += its
    n += len(its)
assert len(allits) == 35
test = {"set_id": "GZ-001", "exam": "grammar_exit", "version": 1, "created": "2026-11-30", "minutes": 35, "pass_items": 25,
        "note": "EZPZ Grammar Zero exit test (Z20). New items, not used in any lesson.", "sections": [list(x) for x in SEC],
        "meta": {"mode": "pass", "title": "แบบทดสอบจบคอร์ส Grammar Zero", "src": "gz-exit", "goal": "ปูพื้นไวยากรณ์",
                 "bar": "EZPZ Grammar Zero · แบบทดสอบจบคอร์ส 35 ข้อ 35 นาที · ผ่าน 25 ข้อ",
                 "note": "ข้อสอบชุดนี้ EZPZ แต่งขึ้นใหม่ ไม่ซ้ำกับแบบฝึกในบท ผลใช้ดูว่าพื้นฐานไวยากรณ์แน่นพอจะไปคอร์สตามเป้าหมายหรือยัง",
                 "pass_head": "พื้นฐานไวยากรณ์แน่นแล้ว", "pass_advice": "ไปต่อคอร์สตามเป้าหมายได้เลย: TOEIC, ก.พ., มหาวิทยาลัย หรือไปเรียนต่อ ทำแบบทดสอบวัดระดับในหน้าแรกเพื่อดูว่าควรเริ่มที่คอร์สไหน",
                 "near_head": "เกือบแน่นแล้ว", "near_advice": "ทวนบทของหมวดที่ได้ % ต่ำสุดในตารางด้านล่าง 2–3 วัน แล้วทำแบบทดสอบนี้ใหม่",
                 "low_head": "ควรทวนพื้นฐานอีกรอบ", "low_advice": "ทำแบบฝึกของบทในหมวดที่อ่อนอีกรอบ (ตารางด้านล่างลิงก์ไปที่บท) แล้วค่อยทำแบบทดสอบใหม่",
                 "near_from": 19, "error_note": "ข้อสอบ 35 ข้อคลาดเคลื่อนได้ประมาณ ±3 ข้อ ใช้ดูความพร้อมคร่าว ๆ",
                 "lessons": {"basics": "Z01, Z02, Z03", "tense": "Z04, Z05, Z06, Z07, Z08, Z09, Z10", "voice": "Z11, Z12", "structures": "Z13, Z14, Z15", "extras": "Z16, Z17, Z18, Z19"}},
        "items": allits, "sets": []}
out = Path(ROOT) / "items" / "grammar"
out.mkdir(parents=True, exist_ok=True)
(out / "GZ-001.json").write_text(json.dumps(test, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("GZ-001", len(allits))
