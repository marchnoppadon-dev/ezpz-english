"""EZPZ Grammar Zero week 2: Z05 present simple vs continuous, Z06 past simple vs continuous, Z07 present perfect vs past
simple, Z08 perfect continuous + past perfect. Usage: python -X utf8 <this> <repo root>"""
import sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from gz_common import write, video, S, N, M

ROOT = sys.argv[1]

# ============================================================ Z05
Z05_RULES = {
    "R1": "Present Simple = ทำเป็นประจำ ความจริง ตารางเวลา · คำบอกเวลา: every day, always, usually, often, sometimes, never, on Mondays",
    "R2": "Present Continuous = กำลังทำตอนนี้ หรือช่วงนี้ชั่วคราว · am/is/are + V-ing · คำบอกเวลา: now, right now, at the moment, Look!, Listen!, these days, this week",
    "R3": "กริยาความรู้สึก ความคิด ความเป็นเจ้าของ (stative) ไม่ใช้ ing: like, love, hate, want, need, know, understand, believe, remember, own, belong, seem",
    "R4": "ปฏิเสธ / คำถาม: Simple ใช้ do/does + V1 · Continuous ใช้ am/is/are (ไม่ใช้ do)",
    "R5": "เติม ing: ลงท้าย e ตัด e (make → making) · สระสั้น + พยัญชนะ เบิ้ล (run → running, sit → sitting) · ie → ying (lie → lying)",
}
Z05_P = [
    (1, "R1", "She ______ breakfast at 7 every morning.", "eats", [("is eating", "every morning = ทำเป็นประจำ"), ("eat", "she ต้องเติม s"), ("eating", "ขาด is และไม่ใช่กำลังทำ")], "every morning → Present Simple + she → eats", "every ... → Simple", S),
    (1, "R2", "Shh! The teacher ______.", "is speaking", [("speaks", "Shh! บอกว่ากำลังเกิดตอนนี้"), ("speak", "the teacher เอกพจน์ และไม่ใช่กำลังทำ"), ("spoke", "เป็นอดีต")], "Shh! = ตอนนี้ → is + V-ing", "Look! / Listen! / Shh! → กำลัง", S),
    (2, "R1", "Water ______ at 100°C.", "boils", [("is boiling", "เป็นความจริงทางวิทยาศาสตร์ ไม่ใช่กำลังเกิด"), ("boil", "water นับเป็นเอกพจน์"), ("boiled", "ความจริงใช้ปัจจุบัน")], "ความจริงตลอดกาล → Present Simple", "ความจริง / วิทยาศาสตร์ → Simple", S),
    (2, "R3", "I ______ the answer now.", "know", [("am knowing", "know เป็นกริยาความคิด ไม่ใช้ ing แม้มี now"), ("knows", "I ไม่เติม s"), ("knew", "now เป็นปัจจุบัน")], "know ไม่ใช้รูป ing", "กริยาความรู้สึก/ความคิด ไม่ใช้ ing แม้มี now", N),
    (2, "R2", "My brother ______ at a hotel this month.", "is working", [("works", "this month = ชั่วคราวช่วงนี้"), ("work", "my brother ต้องมี is"), ("worked", "this month ยังไม่จบ")], "ช่วงนี้ชั่วคราว → is + V-ing", "this week / this month / these days → กำลัง (ชั่วคราว)", N),
    (2, "R4", "______ you usually walk to school?", "Do", [("Are", "Are + V1 ผิด"), ("Does", "you ใช้ Do"), ("Is", "Is + V1 ผิด")], "usually = Simple · you → Do", "Simple ถามด้วย Do/Does", S),
    (2, "R4", "Is she ______ a book right now?", "reading", [("read", "หลัง Is ต้องเป็น V-ing"), ("reads", "หลัง Is ต้องเป็น V-ing"), ("to read", "หลัง Is ต้องเป็น V-ing")], "Is + ประธาน + V-ing", "เห็น is/am/are ในคำถาม → V-ing", S),
    (3, "R3", "This bag ______ to my sister.", "belongs", [("is belonging", "belong ไม่ใช้ ing"), ("belong", "this bag ต้องเติม s"), ("belonging", "ขาดกริยาแท้")], "belong เป็นกริยาความเป็นเจ้าของ", "own / belong / have(มี) ไม่ใช้ ing", N),
    (3, "R5", "The children are ______ in the pool.", "swimming", [("swiming", "สระสั้น + พยัญชนะ ต้องเบิ้ล m"), ("swim", "หลัง are ต้อง V-ing"), ("swimed", "หลัง are ต้องเป็น V-ing และไม่มีรูป *swimed* (V2 คือ swam)")], "swim → swimming", "สระสั้น + พยัญชนะ 1 ตัว → เบิ้ลก่อน ing", S),
    (3, "R1", "The train ______ at 6.30 tomorrow morning.", "leaves", [("is leave", "is + V1 ผิด"), ("leave", "the train ต้องเติม s"), ("left", "tomorrow ไม่ใช่อดีต")], "ตารางเวลาเดินรถใช้ Present Simple แม้เป็นอนาคต", "ตารางรถ / ตารางเรียน → Simple", M),
    (3, "R2", "Why ______ you laughing?", "are", [("do", "laughing ต้องใช้ are"), ("is", "you ใช้ are"), ("does", "laughing ต้องใช้ be")], "V-ing → ตัวช่วยเป็น be: are you", "เห็น V-ing → ตัวช่วยคือ be", S),
    (4, "R3", "I ______ a new laptop. Mine is too slow.", "need", [("am needing", "need ไม่ใช้ ing"), ("needs", "I ไม่เติม s"), ("needing", "ขาดกริยาแท้")], "need เป็นกริยาความต้องการ", "want / need ไม่ใช้ ing", N),
    (4, "R4", "He ______ meat. He is a vegetarian.", "doesn't eat", [("isn't eat", "isn't + V1 ผิด"), ("don't eat", "he ใช้ doesn't"), ("doesn't eats", "หลัง doesn't ใช้ V1")], "เป็นมังสวิรัติ = ไม่กินเนื้อเป็นประจำ → doesn't + V1", "หลัง doesn't → V1 ไม่เติม s", S),
    (4, "R2", "Prices ______ every month these days.", "are rising", [("rises", "prices เป็นพหูพจน์"), ("rise up at", "these days ต้องใช้ are + V-ing และหน้า every month ไม่ใช้ at"), ("is rising", "prices พหูพจน์ใช้ are")], "these days = แนวโน้มช่วงนี้ → are + V-ing", "these days / กำลังเปลี่ยนแปลง → กำลัง", N),
]
Z05_M = [
    (1, "R2", "Listen! Someone ______ at the door.", "is knocking", [("knocks", "Listen! = ตอนนี้"), ("knock", "someone ใช้เอกพจน์"), ("knocked", "เป็นอดีต")], "Listen! → is + V-ing", "Listen! → กำลัง", S),
    (1, "R1", "We ______ English on Mondays and Fridays.", "study", [("are studying", "on Mondays = ทำเป็นประจำ"), ("studies", "we ไม่เติม s"), ("studied", "เป็นอดีต")], "on Mondays → Simple", "on + วัน-s → ประจำ", S),
    (2, "R3", "She ______ chocolate.", "loves", [("is loving", "love เป็นกริยาความรู้สึก"), ("love", "she ต้องเติม s"), ("loving", "ขาดกริยาแท้")], "love ไม่ใช้ ing", "ความรู้สึก → ไม่ใช้ ing", S),
    (2, "R4", "Does he ______ in Bangkok?", "live", [("lives", "หลัง Does ใช้ V1"), ("living", "หลัง Does ใช้ V1"), ("lived", "หลัง Does ใช้ V1")], "Does + V1", "Does แบกตัว s ไปแล้ว", S),
    (2, "R5", "He is ______ a cake for the party.", "making", [("makeing", "ลงท้าย e ต้องตัด e"), ("make", "หลัง is ต้อง V-ing"), ("maked", "หลัง is ต้องเป็น V-ing และไม่มีรูป *maked* (V2 คือ made)")], "make → making", "ลงท้าย e → ตัด e เติม ing", S),
    (3, "R2", "I can't talk now. I ______.", "am driving", [("drive", "now = กำลังทำ"), ("drives", "I ไม่เติม s"), ("am drive", "am + V1 ผิด")], "ตอนนี้กำลังขับรถ", "now → be + ing", S),
    (3, "R3", "Do you ______ what I mean?", "understand", [("understanding", "หลัง Do ใช้ V1"), ("understands", "หลัง Do ใช้ V1"), ("understood", "หลัง Do ใช้ V1")], "Do + V1 และ understand ไม่ใช้ ing", "understand / know → Simple", S),
    (4, "R1", "My father never ______ coffee after 3 p.m.", "drinks", [("is drinking", "never = ความถี่ ใช้ Simple"), ("drink", "my father ต้องเติม s"), ("drinking", "ขาดกริยาแท้")], "never บอกความถี่ → Simple", "คำบอกความถี่ → Simple", S),
]
Z05_SHEET = """
# Z05 เอกสารสรุป: Present Simple vs Present Continuous

| | Present Simple | Present Continuous |
|---|---|---|
| ความหมาย | ทำเป็นประจำ ความจริง ตารางเวลา | กำลังทำตอนนี้ / ช่วงนี้ชั่วคราว |
| สูตร | V1 / เขา เธอ มัน + V-s | am / is / are + V-ing |
| ปฏิเสธ | don't / doesn't + V1 | am not / isn't / aren't + V-ing |
| คำถาม | Do / Does + S + V1? | Am / Is / Are + S + V-ing? |
| คำบอกเวลา | every day, always, usually, often, sometimes, never, on Mondays | now, right now, at the moment, Look!, Listen!, these days, this week |

## ทริค "ประจำ vs กำลัง"
- ถามตัวเองว่า **"ทำเป็นนิสัย?"** → Simple · **"เกิดอยู่ตอนนี้ / ช่วงนี้?"** → Continuous
- I **work** in a bank. (งานประจำ) · I **am working** at home this week. (ชั่วคราว)

## กริยาที่ไม่ใช้ ing (stative): จำว่า "รู้สึก-คิด-มี"
| รู้สึก | คิด / รู้ | มี / เป็นของ |
|---|---|---|
| like, love, hate, want, need | know, understand, believe, remember, mean | have (มี), own, belong |

*I **am knowing** the answer* ✗ → I **know** the answer now ✓

## การเติม ing
| แบบ | ตัวอย่าง |
|---|---|
| ทั่วไป | read → reading |
| ลงท้าย e | make → mak**ing** |
| สระสั้น + พยัญชนะ | run → ru**nn**ing, sit → si**tt**ing, swim → swi**mm**ing |
| ie | lie → l**ying** |

## จุดที่คนไทยพลาดบ่อย
- *Are you work here?* ✗ → **Do** you work here? ✓
- *She don't like* ✗ → She **doesn't** like ✓
"""
Z05_V = video("Z05", "ประจำ หรือ กำลัง?", 7, [
    ("0:00", "0:30", "Hook", "I work / I am working ต่างกันยังไง? ถามคำถามเดียวก็รู้", "ป้าย 2 ประโยค"),
    ("0:30", "2:00", "Simple = ประจำ (R1)", "นิสัย ความจริง ตารางรถ + คำบอกความถี่", "ไทม์ไลน์จุดซ้ำๆ"),
    ("2:00", "3:20", "Continuous = กำลัง (R2, R5)", "now / Look! / these days + การเติม ing", "ไทม์ไลน์คลื่น"),
    ("3:20", "4:30", "รู้สึก-คิด-มี ไม่ใช้ ing (R3)", "know, want, belong ไม่ใช้ ing แม้มี now", "3 กล่อง รู้สึก คิด มี"),
    ("4:30", "5:00", "ปฏิเสธ / คำถาม (R4)", "Simple ใช้ do/does · Continuous ใช้ be", "ตาราง"),
    ("5:00", "6:30", "สาธิต 3 ข้อ", "ทำ P04, P05, P10", "ตัวจับเวลา"),
    ("6:30", "7:00", "สรุป", "\"ประจำ → Simple · กำลัง → be + ing · รู้สึก-คิด-มี ห้าม ing\"", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P04** *I ______ the answer now.* มี now ล่อให้ใช้ ing แต่ know เป็นกริยา "คิด/รู้" → ไม่ใช้ ing → know
- **P05** *My brother ______ at a hotel this month.* this month = ชั่วคราวช่วงนี้ → is working
- **P10** *The train ______ at 6.30 tomorrow morning.* ตารางเวลาเดินรถ ใช้ Simple แม้เป็นพรุ่งนี้ → leaves
""")

# ============================================================ Z06
Z06_RULES = {
    "R1": "Past Simple = เกิดและจบในอดีต · V2 · คำบอกเวลา: yesterday, last week, ago, in 2020, when I was a child",
    "R2": "ปฏิเสธ / คำถาม Past Simple: didn't + V1 · Did + S + V1? (did แบกความเป็นอดีตไปแล้ว กริยากลับเป็น V1)",
    "R3": "Past Continuous = กำลังทำอยู่ ณ จุดหนึ่งในอดีต · was / were + V-ing · at 8 p.m. yesterday, all morning",
    "R4": "when + เหตุการณ์สั้น (V2) ขัดจังหวะ · while + เหตุการณ์ยาว (was/were + V-ing): I was cooking when the phone rang. · While I was cooking, the phone rang.",
    "R5": "สองเหตุการณ์ยาวเกิดพร้อมกัน: While I was reading, my sister was watching TV. · เหตุการณ์ต่อกันเป็นลำดับ: V2, V2, V2",
}
Z06_P = [
    (1, "R1", "I ______ my grandmother last Sunday.", "visited", [("visit", "last Sunday เป็นอดีต"), ("was visit", "was + V1 ผิด"), ("have visited", "last Sunday ไม่ใช้กับ Perfect")], "last Sunday → V2", "last ... → V2", S),
    (1, "R2", "She ______ come to the party yesterday.", "didn't", [("doesn't", "yesterday เป็นอดีต"), ("wasn't", "wasn't + V1 ผิด"), ("don't", "เป็นปัจจุบัน และ she ใช้ doesn't")], "ปฏิเสธอดีต + V1 → didn't", "didn't + V1", S),
    (2, "R2", "Did you ______ the email?", "send", [("sent", "หลัง Did ใช้ V1"), ("sending", "หลัง Did ใช้ V1"), ("sends", "หลัง Did ใช้ V1")], "Did + V1", "Did แบกอดีตไปแล้ว → V1", S),
    (2, "R3", "At 9 p.m. last night, I ______ TV.", "was watching", [("watched at", "watch ตามด้วยกรรมได้เลย ไม่มี at และจุดเวลานี้ต้องใช้ was + ing"), ("am watching", "last night เป็นอดีต"), ("watch", "เป็นปัจจุบัน")], "ณ จุดเวลาในอดีต กำลังทำ → was + V-ing", "at + เวลา + อดีต → was/were + ing", N),
    (2, "R4", "I was having a shower when the phone ______.", "rang", [("was ringing", "เหตุการณ์สั้นที่ขัดจังหวะ ใช้ V2"), ("rings", "เป็นปัจจุบัน"), ("ring", "ต้องเป็น V2")], "เหตุการณ์สั้นหลัง when → V2", "when + สั้น (V2)", N),
    (2, "R1", "They ______ in Chiang Mai two years ago.", "lived", [("live", "ago = อดีต"), ("were live", "were + V1 ผิด"), ("have lived", "ago ไม่ใช้กับ Perfect")], "ago → V2", "ago → V2", S),
    (3, "R4", "While we ______ dinner, the lights went out.", "were having", [("had", "หลัง while ใช้เหตุการณ์ยาว (was/were + ing)"), ("have", "เป็นปัจจุบัน"), ("are having", "เป็นปัจจุบัน")], "while + เหตุการณ์ยาว → were + V-ing", "while + ยาว (be + ing)", N),
    (3, "R3", "What ______ you doing at 10 o'clock this morning?", "were", [("did", "doing ต้องใช้ be"), ("are", "this morning ผ่านไปแล้ว"), ("was", "you ใช้ were")], "V-ing + อดีต + you → were", "you / we / they → were", S),
    (3, "R5", "He got up, ______ a shower and left the house.", "took", [("was taking", "เหตุการณ์ต่อเนื่องเป็นลำดับใช้ V2"), ("takes", "เป็นปัจจุบัน"), ("taken", "taken เป็น V3")], "ทำทีละอย่างต่อกัน → V2 ทั้งหมด", "ลำดับเหตุการณ์ → V2, V2, V2", N),
    (3, "R2", "We ______ the answer, so we asked the teacher.", "didn't know", [("weren't know", "weren't + V1 ผิด"), ("don't know", "asked เป็นอดีต"), ("didn't knew", "หลัง didn't ใช้ V1")], "อดีต + ปฏิเสธ → didn't + V1", "didn't + V1 (ไม่ใช่ V2)", S),
    (3, "R5", "While I was studying, my brother ______ games.", "was playing", [("played", "เหตุการณ์ยาว 2 อันพร้อมกัน ใช้ was + ing ทั้งคู่"), ("is playing", "เป็นปัจจุบัน"), ("plays", "เป็นปัจจุบัน")], "2 เหตุการณ์ยาวพร้อมกัน → was + V-ing ทั้งคู่", "while + ยาว, ยาว", N),
    (4, "R4", "She ______ her leg when she was skiing.", "broke", [("was breaking", "ขาหักเป็นเหตุการณ์สั้น"), ("breaks", "เป็นปัจจุบัน"), ("broken", "broken เป็น V3")], "เหตุการณ์สั้นที่เกิดระหว่างเหตุการณ์ยาว → V2", "สั้น = V2 · ยาว = was + ing", N),
    (4, "R3", "It ______ all morning, so we stayed inside.", "was raining", [("rained at", "หน้า all morning ไม่ใช้ at และเน้นต่อเนื่องจึงใช้ was + ing"), ("is raining", "stayed เป็นอดีต"), ("rains", "เป็นปัจจุบัน")], "all morning = ต่อเนื่องในอดีต → was + V-ing", "all morning / all day + อดีต → was + ing", N),
    (4, "R1", "When I was a child, I ______ afraid of dogs.", "was", [("am", "When I was a child = อดีต"), ("were", "I ใช้ was"), ("have been", "ช่วงวัยเด็กจบไปแล้ว")], "อดีต + I → was", "I / he / she / it → was", S),
]
Z06_M = [
    (1, "R1", "He ______ a new phone last month.", "bought", [("buys", "last month เป็นอดีต"), ("buyed", "buy เป็นกริยาไม่ปกติ"), ("was buy", "was + V1 ผิด")], "last month → V2", "last → V2", S),
    (2, "R2", "Did she ______ the bus?", "miss", [("missed", "หลัง Did ใช้ V1"), ("misses", "หลัง Did ใช้ V1"), ("missing", "หลัง Did ใช้ V1")], "Did + V1", "Did → V1", S),
    (2, "R3", "I ______ to music when you called.", "was listening", [("listened", "กำลังฟังอยู่ตอนที่โทรมา"), ("am listening", "called เป็นอดีต"), ("listen", "เป็นปัจจุบัน")], "เหตุการณ์ยาวที่ถูกขัด → was + ing", "ยาว → was + ing", N),
    (2, "R4", "The phone rang while I ______ a bath.", "was taking", [("took", "หลัง while ใช้เหตุการณ์ยาว"), ("take", "เป็นปัจจุบัน"), ("am taking", "rang เป็นอดีต")], "while + was + ing", "while + be + ing", N),
    (3, "R2", "They ______ the test because they didn't study.", "failed", [("fail", "didn't study เป็นอดีต"), ("didn't failed", "ไม่สอดคล้องความหมาย และหลัง didn't ใช้ V1"), ("were fail", "were + V1 ผิด")], "ไม่ได้อ่านหนังสือ จึงสอบตก (อดีต)", "เหตุผลในอดีต → ผลก็อดีต", M),
    (3, "R5", "She opened the door, ______ in and sat down.", "walked", [("was walking", "เหตุการณ์ต่อกันเป็นลำดับ"), ("walks", "เป็นปัจจุบัน"), ("walk", "ต้องเป็น V2")], "ลำดับเหตุการณ์ → V2", "V2, V2, V2", S),
    (3, "R1", "We ______ at home yesterday evening.", "were", [("was", "we ใช้ were"), ("are", "yesterday เป็นอดีต"), ("did", "ไม่มีกริยาแท้ ใช้ be")], "we + อดีต → were", "we / you / they → were", S),
    (4, "R4", "When the teacher came in, the students ______.", "were talking", [("talked at", "at ลอยท้ายประโยคไม่ได้ และกำลังคุยอยู่ต้องใช้ were + ing"), ("are talking", "came เป็นอดีต"), ("talk", "เป็นปัจจุบัน")], "นักเรียนกำลังคุยกันอยู่ตอนครูเข้ามา", "กำลังทำอยู่ตอนที่อีกเหตุการณ์เกิด → were + ing", N),
]
Z06_SHEET = """
# Z06 เอกสารสรุป: Past Simple vs Past Continuous

| | Past Simple | Past Continuous |
|---|---|---|
| ความหมาย | เกิดและจบแล้วในอดีต | กำลังทำอยู่ ณ จุดหนึ่งในอดีต |
| สูตร | V2 | was / were + V-ing |
| ปฏิเสธ | didn't + **V1** | wasn't / weren't + V-ing |
| คำถาม | Did + S + **V1**? | Was / Were + S + V-ing? |
| คำบอกเวลา | yesterday, last ..., ... ago, in 2020 | at 9 p.m. last night, all morning, while |

## ทริค "สั้นชนยาว" (when / while)
```
ยาว  ~~~~~~~~~~~~~~~~~~~~~~   I was cooking   (was/were + ing)
สั้น           ⚡               the phone rang   (V2)
```
- I **was cooking** **when** the phone **rang**. → when + สั้น
- **While** I **was cooking**, the phone **rang**. → while + ยาว
- ยาว 2 อันพร้อมกัน: While I **was reading**, she **was watching** TV.
- ทำต่อกันเป็นลำดับ: He **got** up, **took** a shower and **left**.

## ทริค "Did แบกอดีตไปแล้ว"
มี did / didn't → กริยากลับเป็น V1 เสมอ
*Did you **went**?* ✗ → Did you **go**? ✓ · *She didn't **came*** ✗ → didn't **come** ✓

## was หรือ were
| I / he / she / it | was |
|---|---|
| you / we / they | were |
"""
Z06_V = video("Z06", "สั้นชนยาว: when กับ while", 7, [
    ("0:00", "0:30", "Hook", "\"ฉันกำลังอาบน้ำ แล้วโทรศัพท์ดัง\" ใช้ tense อะไรบ้าง?", "ภาพการ์ตูนอาบน้ำ + โทรศัพท์"),
    ("0:30", "1:50", "Past Simple (R1–R2)", "V2 + did แบกอดีต → V1", "ไทม์ไลน์จุดเดียวในอดีต"),
    ("1:50", "3:00", "Past Continuous (R3)", "was/were + ing ณ จุดหนึ่งในอดีต", "คลื่นยาวในอดีต"),
    ("3:00", "4:30", "สั้นชนยาว (R4–R5)", "when + สั้น · while + ยาว · ลำดับเหตุการณ์ V2 V2 V2", "สายฟ้าชนคลื่น"),
    ("4:30", "6:20", "สาธิต 3 ข้อ", "ทำ P05, P07, P10", "ตัวจับเวลา"),
    ("6:20", "7:00", "สรุป", "\"สั้น = V2 · ยาว = was + ing · did → V1\"", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P05** *I was having a shower when the phone ______.* โทรศัพท์ดังเป็นเหตุการณ์สั้นที่ขัดจังหวะ → V2 rang
- **P07** *While we ______ dinner, the lights went out.* หลัง while = เหตุการณ์ยาว → were having
- **P10** *We ______ the answer, so we asked the teacher.* asked เป็นอดีต + ปฏิเสธ → didn't + V1 → didn't know
""")

# ============================================================ Z07
Z07_RULES = {
    "R1": "Present Perfect = have / has + V3 · เชื่อมอดีตกับตอนนี้: เคยทำ (ประสบการณ์) · ทำมาตั้งแต่ ... จนถึงตอนนี้ · เพิ่งทำเสร็จและผลยังอยู่",
    "R2": "since + จุดเวลา (since 2020, since Monday, since I was young) · for + ช่วงเวลา (for 3 years, for two weeks)",
    "R3": "ever (เคย) ในคำถาม · never (ไม่เคย) · already (แล้ว) ในบอกเล่า · yet (ยัง) ในปฏิเสธ/คำถาม ไว้ท้ายประโยค · just (เพิ่ง) ไว้หลัง have",
    "R4": "Past Simple ใช้เมื่อบอกเวลาที่จบแล้ว (yesterday, last year, ago, in 2019, when ...) · ห้ามใช้ Present Perfect กับเวลาที่จบแล้ว",
    "R5": "has been to = เคยไปและกลับมาแล้ว · has gone to = ไปแล้วยังไม่กลับ",
}
Z07_P = [
    (1, "R1", "I ______ this book. It's great!", "have read", [("has read", "I ใช้ have"), ("have reading", "have ต้องตามด้วย V3"), ("am read", "am + V3 เป็น passive ความหมายผิด")], "อ่านจบแล้วและยังมีผลตอนนี้ → have + V3", "have / has + V3", S),
    (1, "R2", "She has lived here ______ 2018.", "since", [("for", "for ใช้กับช่วงเวลา ไม่ใช่ปี"), ("ago", "ago ใช้กับ Past Simple"), ("from", "ใช้ from ... to ...")], "2018 เป็นจุดเวลา → since", "จุดเวลา → since · ช่วงเวลา → for", S),
    (2, "R2", "We have known each other ______ ten years.", "for", [("since", "ten years เป็นช่วงเวลา"), ("ago", "ago ใช้กับ Past Simple"), ("during", "during + ช่วงเหตุการณ์ ไม่ใช้กับ Perfect แบบนี้")], "ten years เป็นช่วงเวลา → for", "for + จำนวนเวลา", S),
    (2, "R3", "Have you ______ been to Japan?", "ever", [("never", "never ใช้ในประโยคบอกเล่าแบบปฏิเสธ ไม่ใช้ในคำถาม"), ("yet", "yet อยู่ท้ายประโยค"), ("already", "already ไม่ใช้ถามประสบการณ์")], "ถามประสบการณ์ → Have you ever ...?", "เคย...ไหม → ever", S),
    (2, "R4", "I ______ him yesterday.", "saw", [("have seen", "yesterday เป็นเวลาที่จบแล้ว ห้ามใช้ Perfect"), ("see", "yesterday เป็นอดีต"), ("seen", "seen ต้องมี have")], "yesterday → Past Simple", "มีเวลาที่จบแล้ว → V2 ไม่ใช่ have V3", N),
    (2, "R3", "I haven't finished my report ______.", "yet", [("already", "already ใช้ในประโยคบอกเล่า"), ("ever", "ever ใช้ในคำถาม"), ("still", "still อยู่หน้า haven't")], "ปฏิเสธ + ท้ายประโยค → yet", "ยัง...ไม่ → haven't ... yet", S),
    (3, "R1", "My father ______ his car keys. He can't find them anywhere.", "has lost", [("have lost", "my father ใช้ has"), ("lost at", "lose ตามด้วยกรรม (his car keys) ได้เลย ไม่มี at"), ("has losing", "has + V3")], "ทำหายแล้วและผลยังอยู่ (ยังหาไม่เจอ)", "ผลยังอยู่ตอนนี้ → has + V3", N),
    (3, "R3", "The bus has ______ left. You missed it.", "just", [("yet", "yet อยู่ท้ายประโยค"), ("ever", "ever ใช้ในคำถาม"), ("since", "since ต้องตามด้วยจุดเวลา")], "เพิ่งออกไป → has just left", "เพิ่ง → have + just + V3", S),
    (3, "R4", "She ______ to London in 2019.", "went", [("has gone", "in 2019 เป็นเวลาที่จบแล้ว"), ("has been", "in 2019 ใช้ Past Simple"), ("goes", "เป็นปัจจุบัน")], "in + ปีในอดีต → V2", "ปีที่ผ่านไป → V2", N),
    (3, "R5", "Lisa isn't here. She ______ to the bank.", "has gone", [("has been", "has been = ไปแล้วกลับมาแล้ว แต่เธอยังไม่อยู่"), ("went at", "*went at to* ใช้ at ซ้อนกับ to ไม่ได้ และยังไม่กลับต้องใช้ has gone"), ("goes", "เป็นปัจจุบัน")], "ไปแล้วยังไม่กลับ → has gone", "gone = ยังไม่กลับ · been = กลับมาแล้ว", N),
    (3, "R3", "I have ______ eaten durian. I want to try it.", "never", [("ever", "ever ใช้ในคำถาม"), ("yet", "yet อยู่ท้ายประโยค"), ("already", "already = กินแล้ว ขัดกับอยากลอง")], "ไม่เคยกิน แต่อยากลอง → never", "ไม่เคย → have never + V3", M),
    (4, "R2", "How long ______ you worked here?", "have", [("did", "How long + ทำมาจนถึงตอนนี้ ใช้ Perfect"), ("are", "are + V3 ผิดความหมาย"), ("do", "do + V3 ผิด")], "How long + ทำมาถึงตอนนี้ → have + V3", "How long ...? → have you + V3", N),
    (4, "R4", "When ______ you start learning English?", "did", [("have", "When ถามจุดเวลาที่จบแล้ว ใช้ Past Simple"), ("do", "เป็นปัจจุบัน"), ("are", "are + V1 ผิด")], "When ถามจุดเวลาในอดีต → Did", "When ...? → Past Simple (ไม่ใช้ have)", N),
    (4, "R1", "The company ______ three new shops this year.", "has opened", [("opened at", "open ตามด้วยกรรม (three new shops) ได้เลย ไม่มี at"), ("have opened", "the company ใช้ has"), ("opens", "ไม่ใช่ทำเป็นประจำ")], "this year ยังไม่จบ → has + V3", "this year / today (ยังไม่จบ) → have + V3", N),
]
Z07_M = [
    (1, "R1", "They ______ already finished the work.", "have", [("has", "they ใช้ have"), ("are", "are + V3 ผิดความหมาย"), ("did", "did + V3 ผิด")], "they + have + V3", "have + already + V3", S),
    (2, "R2", "I have studied here ______ January.", "since", [("for", "January เป็นจุดเวลา"), ("ago", "ago ใช้กับ V2"), ("in", "ใช้กับ Past Simple")], "จุดเวลา → since", "since + เดือน/ปี/วัน", S),
    (2, "R4", "We ______ a great time last weekend.", "had", [("have had", "last weekend จบแล้ว"), ("have", "เป็นปัจจุบัน"), ("has had", "we ใช้ have และ last weekend ใช้ V2")], "last weekend → V2", "last → V2", S),
    (2, "R3", "Has the parcel arrived ______?", "yet", [("already at", "at ลอยท้ายคำถามไม่ได้ และถามว่ามาหรือยังต้องใช้ yet"), ("ever", "ไม่ได้ถามประสบการณ์"), ("since", "since ต้องตามด้วยจุดเวลา")], "คำถาม + ท้ายประโยค → yet", "...yet? = มาหรือยัง", S),
    (3, "R5", "I ______ to Korea twice. I loved it.", "have been", [("have gone", "gone = ยังไม่กลับ แต่ผู้พูดกลับมาแล้ว"), ("am going", "ความหมายไม่เข้ากับ twice"), ("was been", "was กับ been ใช้ซ้อนกันไม่ได้ ประสบการณ์ต้องใช้ have been")], "เคยไปแล้วกลับมา → have been", "ประสบการณ์ไปที่ไหน → been to", N),
    (3, "R2", "She has worked as a nurse ______ five years.", "for", [("since", "five years เป็นช่วงเวลา"), ("ago", "ago ใช้กับ V2"), ("from", "ใช้คู่กับ to")], "ช่วงเวลา → for", "for + จำนวน", S),
    (3, "R4", "I ______ my homework two hours ago.", "finished", [("have finished", "ago ใช้ Past Simple"), ("finish", "ago เป็นอดีต"), ("have finish", "หลัง have ต้องใช้ V3 และ ago ต้องใช้ Past Simple")], "ago → V2", "ago → V2 เสมอ", N),
    (4, "R1", "Oh no! I ______ my finger.", "have cut", [("cut at", "cut ตามด้วยกรรม (my finger) ได้เลย ไม่มี at"), ("has cut", "I ใช้ have"), ("am cutting", "ไม่ใช่กำลังทำ")], "เพิ่งเกิดและผลยังอยู่ (เลือดยังออก)", "ผลยังอยู่ตอนนี้ → have + V3", N),
]
Z07_SHEET = """
# Z07 เอกสารสรุป: Present Perfect vs Past Simple

## Present Perfect = have / has + V3 (สะพานเชื่อมอดีตกับตอนนี้)
```
อดีต ●─────────────────► ตอนนี้
     เริ่ม / เคยทำ          ผลยังอยู่ / ยังทำอยู่
```
| ใช้เมื่อ | ตัวอย่าง |
|---|---|
| เคย (ประสบการณ์ ไม่บอกเวลา) | I **have been** to Japan. |
| ทำมาตั้งแต่ ... จนถึงตอนนี้ | She **has lived** here **since** 2018. |
| เพิ่งทำ ผลยังอยู่ | I **have lost** my keys. (ยังหาไม่เจอ) |

## ทริค since / for
| since + **จุด**เวลา | for + **ช่วง**เวลา |
|---|---|
| since 2018, since Monday, since I was 10 | for 3 years, for two weeks, for a long time |

## คำคู่ใจ Present Perfect
| คำ | ความหมาย | ตำแหน่ง |
|---|---|---|
| ever | เคย | คำถาม: Have you **ever** ...? |
| never | ไม่เคย | I have **never** ... |
| already | แล้ว | I have **already** eaten. |
| yet | ยัง | ท้ายประโยค: Have you finished **yet**? / I haven't ... **yet**. |
| just | เพิ่ง | I have **just** arrived. |

## ทริคตัดสิน: "มีเวลาที่จบแล้วไหม?"
- มี **yesterday, last ..., ago, in 2019, When ...?** → Past Simple (V2)
- ไม่มี หรือเวลายังไม่จบ (**today, this year, since, for, ever, yet**) → Present Perfect
- *I have seen him yesterday* ✗ → I **saw** him yesterday ✓

## been vs gone
- She **has been** to Paris. = เคยไป กลับมาแล้ว
- She **has gone** to Paris. = ไปแล้ว ยังอยู่ที่นั่น
"""
Z07_V = video("Z07", "have + V3 คือสะพานจากอดีตถึงตอนนี้", 7, [
    ("0:00", "0:30", "Hook", "\"I have seen him yesterday\" ผิดตรงไหน?", "ป้ายผิด"),
    ("0:30", "2:00", "Present Perfect 3 ความหมาย (R1)", "เคย · ทำมาจนถึงตอนนี้ · เพิ่งทำผลยังอยู่", "สะพานอดีต → ตอนนี้"),
    ("2:00", "3:00", "since / for (R2)", "since + จุด · for + ช่วง", "จุด vs แถบ"),
    ("3:00", "4:00", "ever never already yet just (R3)", "ตำแหน่งในประโยค", "ตารางคำคู่ใจ"),
    ("4:00", "5:00", "มีเวลาที่จบแล้วไหม? (R4–R5)", "yesterday / ago / When → V2 · been vs gone", "ไฟจราจร"),
    ("5:00", "6:30", "สาธิต 3 ข้อ", "ทำ P05, P10, P13", "ตัวจับเวลา"),
    ("6:30", "7:00", "สรุป", "\"เห็นเวลาที่จบแล้ว → V2 · ไม่มี → have V3\"", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P05** *I ______ him yesterday.* มี yesterday = เวลาที่จบแล้ว → ห้าม have V3 → saw
- **P10** *Lisa isn't here. She ______ to the bank.* ยังไม่อยู่ = ไปแล้วยังไม่กลับ → has gone
- **P13** *When ______ you start learning English?* When ถามจุดเวลา → Past Simple → did
""")

# ============================================================ Z08
Z08_RULES = {
    "R1": "Present Perfect Continuous = have / has been + V-ing · ทำมาต่อเนื่องจนถึงตอนนี้ (และอาจยังทำอยู่) · เน้นระยะเวลา: for, since, all day, How long",
    "R2": "Perfect (have V3) เน้นผลลัพธ์/จำนวนที่ทำเสร็จ (I have written 3 emails) · Perfect Continuous เน้นการทำต่อเนื่อง (I have been writing emails all morning)",
    "R3": "Past Perfect = had + V3 · อดีตซ้อนอดีต: เหตุการณ์ที่เกิดก่อนใช้ had V3 เหตุการณ์ที่เกิดทีหลังใช้ V2",
    "R4": "คำเชื่อมคู่ Past Perfect: before, after, by the time, when, already · By the time I arrived, the film had started.",
    "R5": "Past Perfect Continuous = had been + V-ing · ทำมาต่อเนื่องจนถึงจุดหนึ่งในอดีต (มักบอกสาเหตุ): She was tired because she had been running.",
}
Z08_P = [
    (2, "R1", "I ______ for the bus for 30 minutes. It's still not here.", "have been waiting", [("am waiting for", "for ซ้ำกับ for the bus และรอมาถึงตอนนี้ต้องใช้ have been + ing"), ("waited", "ยังรออยู่ ไม่ใช่จบในอดีต"), ("have waiting", "ขาด been")], "รอต่อเนื่องจนถึงตอนนี้ → have been + V-ing", "for + ยังทำอยู่ → have been + ing", N),
    (2, "R3", "When we arrived, the film ______.", "had started", [("has started", "arrived เป็นอดีต ใช้ had"), ("starts", "เป็นปัจจุบัน"), ("was start", "was + V1 ไม่มีในภาษาอังกฤษ หนังเริ่มก่อนต้องใช้ had + V3")], "หนังเริ่มก่อนเรามาถึง → had + V3", "เกิดก่อน = had V3", N),
    (2, "R1", "It ______ since this morning.", "has been raining", [("is raining since", "since ซ้ำสองครั้ง และ since ต้องใช้ has been + ing ไม่ใช่ is + ing"), ("rained", "since = ต่อเนื่องถึงตอนนี้"), ("rains", "เป็นปัจจุบันทั่วไป")], "since + ต่อเนื่องถึงตอนนี้", "since + กิจกรรมต่อเนื่อง → has been + ing", N),
    (3, "R2", "She ______ three cups of coffee today.", "has drunk", [("has been drinking", "บอกจำนวน (three cups) ใช้ Perfect"), ("drinks", "ไม่ใช่ทำเป็นประจำ"), ("is drinking", "บอกจำนวนที่ดื่มแล้ว")], "บอกจำนวนที่ทำเสร็จ → has + V3", "มีจำนวน (3 ถ้วย) → have V3 · เน้นระยะเวลา → have been ing", N),
    (3, "R4", "By the time the police came, the thief ______.", "had escaped", [("has escaped", "came เป็นอดีต ใช้ had"), ("escapes", "เป็นปัจจุบัน"), ("was escape", "was + V1 ผิด หนีไปก่อนตำรวจมาต้องใช้ had + V3")], "หนีไปก่อนตำรวจมา → had + V3", "By the time + V2 → had V3", N),
    (3, "R3", "I didn't watch the movie because I ______ it before.", "had seen", [("have seen", "didn't watch เป็นอดีต"), ("saw at", "see ตามด้วยกรรม (it) ได้เลย ไม่มี at"), ("see", "เป็นปัจจุบัน")], "เคยดูมาก่อนเหตุการณ์ในอดีต → had + V3", "before + อดีต → had V3", N),
    (3, "R1", "How long ______ you been learning English?", "have", [("are", "been ต้องใช้คู่กับ have"), ("did", "did + been ผิด"), ("do", "do + been ผิด")], "have been + V-ing", "เห็น been → ตัวช่วยคือ have / has / had", S),
    (3, "R5", "His eyes were red because he ______.", "had been crying", [("has been crying", "were เป็นอดีต ใช้ had"), ("cries", "เป็นปัจจุบัน"), ("is crying", "เป็นปัจจุบัน")], "ร้องไห้มาก่อนจุดในอดีต (บอกสาเหตุ) → had been + V-ing", "สาเหตุที่ทำมาก่อนในอดีต → had been + ing", N),
    (4, "R4", "After she ______ her homework, she went to bed.", "had finished", [("has finished", "went เป็นอดีต"), ("finishes", "เป็นปัจจุบัน"), ("was finishing at", "finish ตามด้วยกรรมได้เลย ไม่มี at และทำเสร็จก่อนต้องใช้ had + V3")], "ทำการบ้านเสร็จก่อนเข้านอน → had + V3", "after + เหตุการณ์ที่เกิดก่อน → had V3", N),
    (4, "R2", "I'm tired. I ______ all day.", "have been working", [("have worked at", "หน้า all day ไม่ใช้ at และเน้นทำต่อเนื่องใช้ have been + ing"), ("am working all", "*all all day* ซ้ำคำ all และทำมาจนเหนื่อยต้องใช้ have been + ing"), ("work", "ไม่ใช่ทำเป็นประจำ")], "เหนื่อยเพราะทำต่อเนื่องทั้งวัน", "all day + ผลตอนนี้ (เหนื่อย) → have been + ing", N),
    (4, "R3", "The shop ______ when I got there, so I went home.", "had closed", [("has closed", "got เป็นอดีต"), ("closes", "เป็นปัจจุบัน"), ("closing", "ขาดกริยาแท้")], "ร้านปิดก่อนฉันไปถึง", "เกิดก่อน → had V3 · เกิดทีหลัง → V2", N),
    (4, "R5", "They ______ for two hours when the bus finally arrived.", "had been waiting", [("have been waiting", "arrived เป็นอดีต"), ("waited at", "*waited at for* ใช้ at ซ้อนกับ for ไม่ได้ ต้องใช้ had been + ing"), ("are waiting", "เป็นปัจจุบัน")], "รอมาตลอด 2 ชั่วโมงจนถึงจุดในอดีต", "for + จุดในอดีต → had been + ing", N),
    (5, "R4", "She told me that she ______ the report already.", "had sent", [("has sent", "told เป็นอดีต เล่าเรื่องที่เกิดก่อน"), ("sends", "เป็นปัจจุบัน"), ("was send", "was + V1 ผิด ส่งก่อนที่เธอจะบอกต้องใช้ had + V3")], "ส่งรายงานไปก่อนที่เธอจะบอก → had + V3", "told / said + เรื่องที่เกิดก่อน → had V3", N),
    (5, "R1", "We ______ this project since January, and it's almost finished.", "have been doing", [("are doing since", "since ซ้ำสองครั้ง และ since ต้องใช้ have been + ing ไม่ใช่ are + ing"), ("did", "since = ต่อเนื่องถึงตอนนี้"), ("had been doing", "it's almost finished เป็นปัจจุบัน")], "ทำต่อเนื่องตั้งแต่มกราคมจนถึงตอนนี้", "since + ตอนนี้ → have been + ing", N),
]
Z08_M = [
    (2, "R1", "She ______ English for two years.", "has been studying", [("is studying for", "for ซ้ำสองครั้ง และ for + ช่วงเวลาต้องใช้ has been + ing"), ("studies", "for + ช่วงเวลา ต้องเป็น Perfect"), ("have been studying", "she ใช้ has")], "เรียนต่อเนื่องมา 2 ปี", "for → has been + ing", N),
    (2, "R3", "I realised that I ______ my wallet at home.", "had left", [("have left", "realised เป็นอดีต"), ("leave", "เป็นปัจจุบัน"), ("was leave", "was + V1 ผิด ลืมไว้ก่อนรู้ตัวต้องใช้ had + V3")], "ลืมไว้ก่อนที่จะรู้ตัว → had + V3", "เกิดก่อน → had V3", N),
    (3, "R2", "I ______ two books this month.", "have read", [("have been reading", "บอกจำนวน (two books)"), ("read at", "read ตามด้วยกรรม (two books) ได้เลย ไม่มี at"), ("am reading", "บอกจำนวนที่อ่านจบแล้ว")], "บอกจำนวน → have + V3", "มีจำนวน → have V3", N),
    (3, "R4", "Before I moved to Bangkok, I ______ in Khon Kaen.", "had lived", [("have lived", "moved เป็นอดีต"), ("live", "เป็นปัจจุบัน"), ("was live", "was + V1 ผิด อยู่ก่อนย้ายต้องใช้ had + V3")], "อยู่ขอนแก่นก่อนย้าย → had + V3", "before + V2 → had V3", N),
    (3, "R5", "The ground was wet because it ______.", "had been raining", [("has been raining", "was เป็นอดีต"), ("rains", "เป็นปัจจุบัน"), ("is raining", "เป็นปัจจุบัน")], "ฝนตกต่อเนื่องก่อนหน้า เป็นสาเหตุในอดีต", "สาเหตุในอดีต → had been + ing", N),
    (4, "R1", "How long have you ______ here?", "been working", [("working", "ขาด been"), ("work", "หลัง have ต้องใช้ been + V-ing ไม่ใช่ V1"), ("worked at", "*at here* ผิด: here ไม่ต้องมีบุพบทนำหน้า")], "have + been + V-ing", "have you + been ing", S),
    (4, "R4", "By the time we got to the station, the train ______.", "had left", [("has left", "got เป็นอดีต"), ("leaves", "เป็นปัจจุบัน"), ("was leave", "was + V1 ผิด รถไฟออกไปก่อนต้องใช้ had + V3")], "By the time + V2 → had + V3", "By the time → had V3", N),
    (5, "R3", "He said he ______ to Japan three times.", "had been", [("has been", "said เป็นอดีต"), ("goes", "เป็นปัจจุบัน"), ("was go", "was + V1 ผิด เล่าประสบการณ์ก่อนหน้าต้องใช้ had been")], "เล่าประสบการณ์ที่เกิดก่อน → had been", "said + เรื่องก่อนหน้า → had V3", N),
]
Z08_SHEET = """
# Z08 เอกสารสรุป: Perfect Continuous + Past Perfect

## Present Perfect Continuous = have / has **been** + V-ing
ทำมา**ต่อเนื่อง**จนถึงตอนนี้ (อาจยังทำอยู่) · เน้นระยะเวลา
- I **have been waiting** for 30 minutes. (ยังรออยู่)
- It **has been raining** since this morning.

## ทริค: จำนวน vs ระยะเวลา
| เน้น**ผลลัพธ์ / จำนวน** → have + V3 | เน้น**ระยะเวลา / ความต่อเนื่อง** → have been + V-ing |
|---|---|
| I **have written** 3 emails. | I **have been writing** emails all morning. |
| She **has drunk** 3 cups. | She **has been drinking** coffee all day. |

## Past Perfect = had + V3 (อดีตซ้อนอดีต)
```
──●────────────●──────── ตอนนี้
  had V3        V2
 (เกิดก่อน)    (เกิดทีหลัง)
```
- When we arrived, the film **had started**. (หนังเริ่มก่อน → เรามาถึงทีหลัง)
- **ทริค:** เรียงเหตุการณ์ 1-2 ในอดีต → ตัวที่ 1 ใช้ **had V3** ตัวที่ 2 ใช้ **V2**

## คำเชื่อมที่มากับ had V3
**before, after, by the time, when, already, told / said that ...**
- **By the time** the police came, the thief **had escaped**.

## Past Perfect Continuous = had been + V-ing
ทำมาต่อเนื่องจนถึงจุดหนึ่งในอดีต มักใช้บอก**สาเหตุ**
- His eyes were red because he **had been crying**.

## ทริคเลือกตัวช่วย
| จุดที่พูดถึงคือ... | ตัวช่วย |
|---|---|
| ตอนนี้ | have / has |
| อดีต (มี V2 อีกตัวในประโยค) | had |
"""
Z08_V = video("Z08", "อดีตซ้อนอดีต: เรียงเหตุการณ์ 1-2", 8, [
    ("0:00", "0:30", "Hook", "\"ตอนเรามาถึง หนังเริ่มไปแล้ว\" ใช้ had ทำไม?", "ภาพโรงหนัง"),
    ("0:30", "2:00", "have been + ing (R1)", "ทำมาต่อเนื่องถึงตอนนี้ for / since / all day", "คลื่นยาวถึงเส้นตอนนี้"),
    ("2:00", "3:00", "จำนวน vs ระยะเวลา (R2)", "3 emails → have V3 · all morning → have been ing", "ตาราง 2 ฝั่ง"),
    ("3:00", "4:40", "had + V3 (R3–R4)", "เรียงเหตุการณ์ 1-2 · before / after / by the time", "ไทม์ไลน์ 2 จุด"),
    ("4:40", "5:30", "had been + ing (R5)", "ทำต่อเนื่องก่อนจุดในอดีต บอกสาเหตุ", "คลื่นจบก่อนจุดอดีต"),
    ("5:30", "7:20", "สาธิต 3 ข้อ", "ทำ P02, P04, P08", "ตัวจับเวลา"),
    ("7:20", "8:00", "สรุป", "\"จุดที่พูดถึงคือตอนนี้ → have · อดีต → had\"", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P02** *When we arrived, the film ______.* เหตุการณ์ 1 = หนังเริ่ม · เหตุการณ์ 2 = เรามาถึง (V2) → ตัวที่ 1 ใช้ had started
- **P04** *She ______ three cups of coffee today.* มีจำนวน three cups = เน้นผลลัพธ์ → has drunk ไม่ใช่ has been drinking
- **P08** *His eyes were red because he ______.* were = อดีต และร้องไห้มาต่อเนื่องก่อนหน้า (สาเหตุ) → had been crying
""")

for lid, rules, sheet, vid, p, m, qt in (("Z05", Z05_RULES, Z05_SHEET, Z05_V, Z05_P, Z05_M, "present_tenses"),
                                         ("Z06", Z06_RULES, Z06_SHEET, Z06_V, Z06_P, Z06_M, "past_tenses"),
                                         ("Z07", Z07_RULES, Z07_SHEET, Z07_V, Z07_P, Z07_M, "present_perfect"),
                                         ("Z08", Z08_RULES, Z08_SHEET, Z08_V, Z08_P, Z08_M, "perfect_continuous")):
    write(ROOT, lid, qt, sheet, vid, rules, p, m)
