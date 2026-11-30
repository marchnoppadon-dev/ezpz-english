"""EZPZ Grammar Zero week 3: Z09 future, Z10 choosing among 12 tenses, Z11 active vs passive, Z12 passive in every tense.
Usage: python -X utf8 <this> <repo root>"""
import sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from gz_common import write, video, S, N, M

ROOT = sys.argv[1]

# ============================================================ Z09
Z09_RULES = {
    "R1": "will + V1 = ตัดสินใจตอนพูด สัญญา เสนอช่วย คาดเดาทั่วไป (I think it will rain.) · ปฏิเสธ won't",
    "R2": "be going to + V1 = วางแผนไว้แล้ว หรือเห็นหลักฐานตรงหน้า (Look at the clouds! It's going to rain.)",
    "R3": "Present Continuous สำหรับนัดหมายที่จัดไว้แล้ว (I'm meeting Tom at 6 tonight.) · Present Simple สำหรับตารางเวลา (The flight leaves at 9.)",
    "R4": "Future Continuous = will be + V-ing: จะกำลังทำ ณ จุดหนึ่งในอนาคต (This time tomorrow I'll be flying.)",
    "R5": "Future Perfect = will have + V3: จะเสร็จแล้วก่อนจุดหนึ่งในอนาคต (by + เวลา) · ประโยค when / if / before / after ที่พูดถึงอนาคต ใช้ Present Simple: When I get home, I'll call you.",
}
Z09_P = [
    (1, "R1", "A: I'm thirsty.\nB: I ______ get you some water.", "will", [("am going to", "ตัดสินใจทันทีตอนพูด ไม่ได้วางแผนไว้"), ("am", "am + V1 ผิด"), ("was", "เป็นอดีต")], "เพิ่งตัดสินใจตอนได้ยิน → will", "ตัดสินใจตอนพูด / เสนอช่วย → will", S),
    (1, "R2", "Look at those dark clouds! It ______ rain.", "is going to", [("will be", "will be + V1 ผิด"), ("goes to", "ต้องเป็น is going to"), ("is rain to", "ไม่มีรูป *is rain to* และมี rain หลังช่องแล้ว ต้องใช้ is going to")], "เห็นหลักฐาน (เมฆดำ) → be going to", "เห็นหลักฐานตรงหน้า → going to", N),
    (2, "R2", "We ______ visit Japan next summer. We've already booked the hotel.", "are going to", [("will to", "will ไม่ตามด้วย to"), ("going to", "ขาด are"), ("are go to", "หลัง are ต้องใช้ going ไม่ใช่ go: are going to")], "วางแผนแล้ว (จองโรงแรมแล้ว) → are going to", "วางแผนไว้แล้ว → be going to", N),
    (2, "R1", "Don't worry. I ______ tell anyone your secret.", "won't", [("don't", "สัญญาเรื่องอนาคต ใช้ won't"), ("am not", "am not + V1 ผิด"), ("wasn't", "เป็นอดีต")], "สัญญา → will / won't", "สัญญา → will", S),
    (2, "R3", "I ______ my dentist at 4 p.m. tomorrow. It's in my calendar.", "am seeing", [("see at", "see ตามด้วยกรรมเลย ไม่มี at และนัดที่จัดไว้แล้วใช้ am seeing"), ("saw", "tomorrow เป็นอนาคต"), ("am see", "am + V1 ผิด")], "นัดหมายที่จัดไว้แล้ว → Present Continuous", "นัดแล้ว (ในปฏิทิน) → be + ing", N),
    (2, "R3", "Hurry up! The film ______ at 7.30.", "starts", [("is start", "is + V1 ผิด"), ("started", "ยังไม่เริ่ม"), ("start", "the film ต้องเติม s")], "ตารางฉายหนัง → Present Simple", "ตารางเวลา → Simple", N),
    (3, "R5", "When I ______ home, I'll call you.", "get", [("will get", "หลัง when ที่พูดถึงอนาคต ใช้ Present Simple"), ("got", "เป็นอดีต"), ("am get", "am + V1 ผิด")], "when + อนาคต → Present Simple", "When / If / Before + อนาคต → V1 (ไม่ใส่ will)", N),
    (3, "R4", "This time next week, I ______ on a beach.", "will be lying", [("will lie at", "มี on อยู่แล้ว ใส่ at ซ้ำไม่ได้ และกำลังทำในอนาคตใช้ will be lying"), ("am lying", "next week ต้องมี will"), ("lay", "เป็นอดีต")], "ณ จุดหนึ่งในอนาคต กำลังทำ → will be + V-ing", "this time + อนาคต → will be + ing", N),
    (3, "R5", "By 6 p.m., I ______ all my work.", "will have finished", [("will finish at", "finish ตามด้วยกรรมเลย ไม่มี at และ By + เวลาอนาคต ใช้ will have V3"), ("have finished", "6 p.m. ในอนาคต ต้องมี will"), ("finished", "เป็นอดีต")], "เสร็จก่อนจุดในอนาคต → will have + V3", "By + เวลาอนาคต → will have V3", N),
    (3, "R1", "I think the price of oil ______ go up next year.", "will", [("is", "is + V1 ผิด"), ("does", "ไม่ใช่ปัจจุบัน"), ("was", "เป็นอดีต")], "คาดเดาด้วยความคิด (I think) → will", "I think / probably → will", S),
    (4, "R5", "If it ______ tomorrow, we will stay at home.", "rains", [("will rain", "หลัง if ที่พูดถึงอนาคต ใช้ Present Simple"), ("rained", "เป็นอดีต"), ("is rain", "is + V1 ไม่ได้ และหลัง if ที่พูดถึงอนาคตใช้ rains")], "If + อนาคต → Present Simple", "If + V1/V-s, will + V1", N),
    (4, "R4", "Don't call me at 8. I ______ dinner then.", "will be having", [("will have at", "have dinner ไม่มี at และกำลังทำตอน 8 โมงใช้ will be having"), ("have", "เป็นปัจจุบัน"), ("had", "เป็นอดีต")], "เวลา 8 โมงในอนาคตจะกำลังกินข้าว", "at + เวลาอนาคต + กำลัง → will be + ing", N),
    (4, "R2", "She ______ have a baby in May.", "is going to", [("will be", "will be + V1 ผิด"), ("goes to", "*goes to* แปลว่าเดินทางไป บอกอนาคตต้องใช้ is going to"), ("is going", "ขาด to")], "มีหลักฐาน/แผนแน่นอนแล้ว (ตั้งครรภ์) → is going to", "มีหลักฐานชัด → going to", N),
    (5, "R5", "By the time you arrive, we ______ dinner.", "will have eaten", [("will eat at", "eat dinner ไม่มี at และ By the time ใช้ will have eaten"), ("have eaten", "arrive ในอนาคต ต้องมี will"), ("ate", "เป็นอดีต")], "กินเสร็จก่อนคุณมาถึง (อนาคต) → will have + V3", "By the time + V1 → will have V3", N),
]
Z09_M = [
    (1, "R1", "The phone is ringing. I ______ answer it.", "will", [("am going", "ขาด to และเป็นการตัดสินใจทันที"), ("am", "am + V1 ผิด"), ("did", "เป็นอดีต")], "ตัดสินใจตอนนั้น → will", "ตัดสินใจทันที → will", S),
    (2, "R2", "He ______ sell his car. He has put an advert online.", "is going to", [("will to", "will ไม่ตามด้วย to"), ("going to", "ขาด is"), ("is go to", "หลัง is ต้องใช้ going ไม่ใช่ go: is going to")], "วางแผนแล้ว (ลงประกาศขายแล้ว)", "มีแผน → going to", N),
    (2, "R3", "We ______ Tom for lunch tomorrow. We booked a table.", "are meeting", [("meet at", "meet ตามด้วยคนเลย ไม่มี at และนัดแล้วใช้ are meeting"), ("met", "tomorrow เป็นอนาคต"), ("are meet", "are + V1 ผิด")], "นัดแล้ว (จองโต๊ะแล้ว) → are + V-ing", "นัดแล้ว → be + ing", N),
    (3, "R5", "Before you ______, please turn off the lights.", "leave", [("will leave", "หลัง before ใช้ Present Simple"), ("left", "เป็นอดีต"), ("leaving", "ขาดกริยาแท้")], "before + อนาคต → V1", "before / when / if → V1", N),
    (3, "R4", "At 10 a.m. tomorrow, she ______ an exam.", "will be taking", [("will take at", "take an exam ไม่มี at และกำลังทำตอน 10 โมงใช้ will be taking"), ("takes", "เป็นปัจจุบัน"), ("took", "เป็นอดีต")], "จุดเวลาในอนาคต + กำลังทำ", "will be + ing", N),
    (3, "R1", "A: This bag is heavy.\nB: I ______ help you.", "will", [("am", "am + V1 ผิด"), ("do", "ไม่ใช่ปัจจุบันทั่วไป"), ("was", "เป็นอดีต")], "เสนอช่วยทันที → will", "เสนอช่วย → will", S),
    (4, "R5", "By next June, they ______ married for 20 years.", "will have been", [("will be at", "ใส่ at หน้า married ไม่ได้ และ By + อนาคต ใช้ will have been"), ("have been", "next June ต้องมี will"), ("were", "เป็นอดีต")], "ครบ 20 ปีก่อนจุดในอนาคต → will have + V3 (been)", "By + อนาคต → will have V3", N),
    (4, "R2", "Be careful! You ______ fall.", "are going to", [("will to", "will ไม่ตามด้วย to"), ("go to", "*go to* แปลว่าเดินทางไป และ you ต้องมี are: are going to"), ("are fall", "are + V1 ไม่ได้ ต้องเป็น are going to fall")], "เห็นหลักฐานตรงหน้า (กำลังจะล้ม)", "เห็นเหตุการณ์ใกล้เกิด → going to", N),
]
Z09_SHEET = """
# Z09 เอกสารสรุป: อนาคตมีหลายแบบ

| รูป | ใช้เมื่อ | ตัวอย่าง |
|---|---|---|
| **will + V1** | ตัดสินใจตอนพูด · สัญญา · เสนอช่วย · คาดเดา (I think) | I'm thirsty. → I **will** get some water. |
| **be going to + V1** | วางแผนไว้แล้ว · เห็นหลักฐานตรงหน้า | Look at the clouds! It **'s going to** rain. |
| **am/is/are + V-ing** | นัดหมายที่จัดไว้แล้ว (มีวัน เวลา) | I **'m meeting** Tom at 6 tonight. |
| **Present Simple** | ตารางเวลา รถ เครื่องบิน หนัง | The film **starts** at 7.30. |
| **will be + V-ing** | จะกำลังทำ ณ จุดหนึ่งในอนาคต | This time tomorrow I**'ll be flying**. |
| **will have + V3** | จะเสร็จแล้วก่อนจุดในอนาคต (by ...) | By 6 p.m. I**'ll have finished**. |

## ทริค will vs going to: "ตัดสินใจตอนไหน?"
- ตัดสินใจ **ตอนพูด** → will
- ตัดสินใจ **ไว้ก่อนแล้ว** หรือ **เห็นหลักฐาน** → be going to

## กฎห้ามใส่ will หลัง when / if / before / after / as soon as
- *When I **will get** home, I'll call you* ✗ → When I **get** home, I'll call you ✓
- *If it **will rain*** ✗ → If it **rains** ✓

## ทริคต่อบล็อก (จาก Z04) ใช้กับอนาคตได้เลย
will + **be ing** = กำลัง · will + **have V3** = แล้ว · will + **have been ing** = ทำมาตลอด
"""
Z09_V = video("Z09", "will หรือ going to? ดูว่าตัดสินใจตอนไหน", 7, [
    ("0:00", "0:30", "Hook", "\"I will go to Japan next week\" กับ \"I'm going to go\" ต่างกันไหม?", "2 ประโยค"),
    ("0:30", "2:00", "will vs going to (R1–R2)", "ตัดสินใจตอนพูด vs วางแผน/เห็นหลักฐาน", "นาฬิกาตอนตัดสินใจ"),
    ("2:00", "3:00", "นัดแล้ว / ตารางเวลา (R3)", "be + ing สำหรับนัด · Simple สำหรับตารางรถ", "ปฏิทิน + ตารางรถไฟ"),
    ("3:00", "4:20", "will be ing / will have V3 (R4–R5)", "ต่อบล็อกเหมือน Z04 + by + เวลา", "บล็อกเลโก้"),
    ("4:20", "5:00", "ห้าม will หลัง when / if", "When I get home ✓", "ป้ายห้าม"),
    ("5:00", "6:30", "สาธิต 3 ข้อ", "ทำ P02, P07, P09", "ตัวจับเวลา"),
    ("6:30", "7:00", "สรุป", "\"ตัดสินใจตอนพูด → will · มีแผน/หลักฐาน → going to\"", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P02** *Look at those dark clouds! It ______ rain.* มีหลักฐานตรงหน้า (เมฆดำ) → is going to
- **P07** *When I ______ home, I'll call you.* หลัง when ที่พูดถึงอนาคต ห้ามใส่ will → get
- **P09** *By 6 p.m., I ______ all my work.* by + เวลาอนาคต = เสร็จก่อนจุดนั้น → will have finished
""")

# ============================================================ Z10
Z10_RULES = {
    "R1": "ขั้นที่ 1 หาคำบอกเวลา → รู้แถว (Present / Past / Future)",
    "R2": "ขั้นที่ 2 ถามว่า 'ประจำ / กำลัง / แล้ว / ทำมาตลอด' → รู้คอลัมน์ (Simple / Continuous / Perfect / Perfect Continuous)",
    "R3": "คำบอกเวลา Simple: every, always, usually, yesterday, ago, last, tomorrow, next · Continuous: now, at the moment, while, at 8 p.m. yesterday, this time tomorrow",
    "R4": "คำบอกเวลา Perfect: since, for, already, yet, ever, never, just, by the time, by + เวลา, before (อดีตซ้อนอดีต) · Perfect Continuous: for / since + เน้นทำต่อเนื่อง, all day, How long",
    "R5": "ไม่มีคำบอกเวลา: ดูกริยาอีกตัวในประโยคเพื่อเทียบเวลา (and / when / because) และดูว่าประธานเอกพจน์หรือพหูพจน์",
}
Z10_P = [
    (1, "R3", "My parents ______ TV every evening.", "watch", [("watches", "my parents พหูพจน์ ไม่เติม es"), ("are watching", "every evening = ประจำ"), ("watched", "every evening ไม่ใช่อดีต")], "every → Present Simple + พหูพจน์", "every → Simple", S),
    (2, "R3", "I ______ a strange noise a few minutes ago.", "heard", [("have heard", "ago ใช้ Past Simple"), ("hear", "ago เป็นอดีต"), ("was hear", "was + V1 ไม่ได้ ago บอกอดีต ใช้ V2 คือ heard")], "ago → V2", "ago → V2", S),
    (2, "R4", "She has ______ finished her lunch.", "already", [("yet", "yet อยู่ท้ายประโยค"), ("ago", "ago ใช้กับ V2"), ("since", "since ต้องตามด้วยจุดเวลา")], "has + already + V3", "already → have + V3", S),
    (2, "R3", "At the moment, Ken ______ a shower.", "is taking", [("takes", "at the moment = กำลัง"), ("took", "เป็นอดีต"), ("has taken", "ไม่ใช่เสร็จแล้ว")], "at the moment → is + V-ing", "at the moment → กำลัง", S),
    (3, "R3", "This time tomorrow, we ______ to Phuket.", "will be flying", [("are flying at", "มี to อยู่แล้ว ใส่ at ไม่ได้ และ this time tomorrow ใช้ will be flying"), ("flew", "เป็นอดีต"), ("have flown", "tomorrow เป็นอนาคต")], "this time + อนาคต → will be + V-ing", "this time tomorrow → will be + ing", N),
    (3, "R4", "We ______ in this house since I was born.", "have lived", [("lived at", "มี in อยู่แล้ว ใส่ at ซ้ำไม่ได้ และ since ใช้ have lived"), ("live", "since ต้องเป็น Perfect"), ("are living since", "มี since ท้ายประโยคแล้ว และ since ต้องใช้ have + V3 ไม่ใช่ are + ing")], "since → have + V3", "since → have V3", S),
    (3, "R5", "He opened the window because the room ______ hot.", "was", [("is", "opened เป็นอดีต"), ("has been", "เทียบกับ opened ต้องเป็นอดีต"), ("will be", "เป็นอนาคต")], "ไม่มีคำบอกเวลา แต่ opened เป็นอดีต → was", "เทียบเวลากับกริยาอีกตัว", N),
    (3, "R4", "By the time I woke up, my mother ______ to work.", "had gone", [("has gone", "woke เป็นอดีต"), ("goes", "เป็นปัจจุบัน"), ("will go", "เป็นอนาคต")], "By the time + V2 → had + V3", "By the time + อดีต → had V3", N),
    (3, "R2", "Shh! The baby ______.", "is sleeping", [("sleeps", "Shh! = ตอนนี้"), ("slept", "เป็นอดีต"), ("has slept", "ไม่ใช่เสร็จแล้ว")], "Shh! → กำลัง", "Shh! / Look! → be + ing", S),
    (4, "R4", "How long ______ you been playing the guitar?", "have", [("did", "been ต้องใช้กับ have"), ("are", "are + been ผิด"), ("do", "do + been ผิด")], "How long + been → have", "How long ... been → have", S),
    (4, "R3", "I ______ my homework when my friend called me.", "was doing", [("did at", "do homework ไม่มี at และกำลังทำตอนเพื่อนโทรมาใช้ was doing"), ("am doing", "called เป็นอดีต"), ("have done", "ไม่ใช่เสร็จแล้ว")], "กำลังทำอยู่ตอนที่เพื่อนโทรมา", "เหตุการณ์ยาว + when + V2 → was + ing", N),
    (4, "R1", "Next Friday, the company ______ its new product.", "will launch", [("launched", "next Friday เป็นอนาคต"), ("launches at", "launch ตามด้วยกรรมเลย ไม่มี at และ next Friday ใช้ will launch"), ("has launched", "ยังไม่เกิด")], "next → will + V1", "next → will", S),
    (4, "R4", "They ______ for three hours. They look tired.", "have been driving", [("are driving for", "มี for อยู่แล้ว และทำต่อเนื่องมาถึงตอนนี้ใช้ have been driving"), ("drove", "for three hours + ผลตอนนี้ ไม่ใช่จบในอดีต"), ("had been driving", "look เป็นปัจจุบัน")], "ขับต่อเนื่องมา 3 ชั่วโมง ผลตอนนี้คือเหนื่อย", "for + ผลตอนนี้ → have been + ing", N),
    (5, "R5", "She said she ______ the film before, so she didn't come.", "had seen", [("has seen", "said เป็นอดีต"), ("sees", "เป็นปัจจุบัน"), ("will see", "เป็นอนาคต")], "เคยดูมาก่อนเหตุการณ์ในอดีต → had + V3", "said + before → had V3", N),
]
Z10_M = [
    (1, "R3", "We ______ to the cinema last Saturday.", "went", [("go", "last Saturday เป็นอดีต"), ("have gone", "last ใช้ V2"), ("goes", "เป็นปัจจุบัน")], "last → V2", "last → V2", S),
    (2, "R3", "Look! The bus ______.", "is coming", [("comes", "Look! = ตอนนี้"), ("came", "เป็นอดีต"), ("has come at", "*has come at* ไม่จบความ และ Look! บอกว่ากำลังเกิด ใช้ is coming")], "Look! → กำลัง", "Look! → be + ing", S),
    (2, "R4", "I have ______ been to Europe.", "never", [("ever", "ever ใช้ในคำถาม"), ("yet", "yet อยู่ท้ายประโยค"), ("ago", "ago ใช้กับ V2")], "have + never + V3", "ไม่เคย → never", S),
    (3, "R3", "I will call you when I ______ at the hotel.", "arrive", [("will arrive", "หลัง when ไม่ใส่ will"), ("arrived", "เป็นอดีต"), ("am arrive", "am + V1 ไม่ได้ หลัง when ใช้ V1 เฉยๆ คือ arrive")], "when + อนาคต → V1", "when + V1", N),
    (3, "R4", "The train ______ before we got to the station.", "had left", [("has left", "got เป็นอดีต"), ("leaves", "เป็นปัจจุบัน"), ("will leave", "เป็นอนาคต")], "ออกไปก่อนเราไปถึง → had + V3", "before + V2 → had V3", N),
    (3, "R2", "It ______ a lot in Bangkok in September.", "rains", [("is raining", "พูดถึงเป็นประจำทุกปี"), ("rained at", "ใส่ at หน้า a lot ไม่ได้ และเรื่องประจำทุกปีใช้ rains"), ("rain", "it ต้องเติม s")], "ฝนตกบ่อยในเดือนกันยายนทุกปี = ข้อเท็จจริงประจำ", "ความจริงประจำ → Simple", N),
    (4, "R4", "By 2030, scientists ______ a cure for this disease.", "will have found", [("will find at", "find ตามด้วยกรรมเลย ไม่มี at และ By 2030 ใช้ will have found"), ("have found", "2030 เป็นอนาคต"), ("found", "เป็นอดีต")], "By + อนาคต → will have + V3", "By + อนาคต → will have V3", N),
    (4, "R5", "While I was cooking, my husband ______ the table.", "was setting", [("set at", "set the table ไม่มี at และกำลังทำพร้อมกันในอดีตใช้ was setting"), ("is setting", "was cooking เป็นอดีต"), ("sets", "เป็นปัจจุบัน")], "2 เหตุการณ์ยาวพร้อมกันในอดีต", "while + ยาว, ยาว → was + ing", N),
]
Z10_SHEET = """
# Z10 เอกสารสรุป: เลือก Tense ใน 2 ขั้น

## ขั้นที่ 1: หาคำบอกเวลา → เลือกแถว
## ขั้นที่ 2: ถาม "ประจำ / กำลัง / แล้ว / ทำมาตลอด" → เลือกคอลัมน์

## ตารางคำบอกเวลา (signal words)
| | Simple | Continuous | Perfect | Perfect Continuous |
|---|---|---|---|---|
| **Present** | every, always, usually, often, never | now, at the moment, Look!, Listen!, these days | since, for, already, yet, ever, just, so far | for / since + ทำต่อเนื่อง, all day, How long |
| **Past** | yesterday, last ..., ... ago, in 2019 | at 8 p.m. yesterday, while, when + V2 | before, after, by the time + V2, already (ในอดีต) | for ... when + V2, because (สาเหตุในอดีต) |
| **Future** | tomorrow, next ..., I think, soon | this time tomorrow, at 10 a.m. tomorrow | by + เวลาในอนาคต, by the time + V1 | for ... by + อนาคต |

## ถ้าไม่มีคำบอกเวลา
1. ดูกริยาอีกตัวในประโยค (and / because / when) แล้วใช้เวลาเดียวกัน
2. ดูว่าประธานเป็นเอกพจน์ไหม (เขา เธอ มัน เติม s)
3. ดูความหมาย: ความจริงทั่วไป → Present Simple

## กับดักที่เจอบ่อย
- ago / yesterday / last → **ห้าม** have V3
- when / if + อนาคต → **ห้าม** will
- know / want / like → **ห้าม** ing
"""
Z10_V = video("Z10", "เลือก Tense ใน 2 ขั้น: แถวไหน คอลัมน์ไหน", 8, [
    ("0:00", "0:30", "Hook", "เจอข้อ tense 12 แบบปนกัน ทำยังไงให้เร็ว?", "ตาราง 3×4"),
    ("0:30", "2:00", "ขั้นที่ 1 หาแถว (R1, R3)", "yesterday / now / tomorrow บอกเวลา", "ไฮไลต์แถว"),
    ("2:00", "3:30", "ขั้นที่ 2 หาคอลัมน์ (R2, R4)", "ประจำ / กำลัง / แล้ว / ทำมาตลอด + คำบอกเวลาแต่ละช่อง", "ไฮไลต์คอลัมน์"),
    ("3:30", "4:30", "ไม่มีคำบอกเวลา (R5)", "ดูกริยาอีกตัว + ประธาน + ความหมาย", "ลูกศรเชื่อมกริยา"),
    ("4:30", "5:20", "กับดัก 3 ข้อ", "ago + have ✗ · when + will ✗ · know + ing ✗", "ป้ายห้าม"),
    ("5:20", "7:20", "สาธิต 3 ข้อ", "ทำ P07, P08, P13", "ตัวจับเวลา"),
    ("7:20", "8:00", "สรุป", "\"แถว → คอลัมน์ → ประธาน\"", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P07** *He opened the window because the room ______ hot.* ไม่มีคำบอกเวลา ดูกริยา opened = อดีต → was
- **P08** *By the time I woke up, my mother ______ to work.* แถว = อดีต (woke) · by the time = เกิดก่อน → had gone
- **P13** *They ______ for three hours. They look tired.* แถว = ปัจจุบัน (look) · for + ทำต่อเนื่อง → have been driving
""")

# ============================================================ Z11
Z11_RULES = {
    "R1": "Active = ประธานเป็นผู้ทำ (The cat ate the fish.) · Passive = ประธานเป็นผู้ถูกกระทำ (The fish was eaten by the cat.)",
    "R2": "สูตร Passive = be + V3 · กริยาที่ไม่มีกรรม (happen, arrive, die, go, sleep) ทำเป็น Passive ไม่ได้",
    "R3": "แปลง Active → Passive 3 ขั้น: (1) ย้ายกรรมมาเป็นประธาน (2) ใส่ be ให้ตรง tense เดิมและตรงกับประธานใหม่ (3) กริยาเปลี่ยนเป็น V3 แล้วต่อ by + ผู้ทำ (ใส่เมื่อสำคัญ)",
    "R4": "ทริค by zombies: เติม 'by zombies' หลังกริยา ถ้าประโยคยังเข้าใจได้ = Passive (The house was built ... by zombies ✓)",
    "R5": "ใช้ Passive เมื่อ ไม่รู้ / ไม่สำคัญว่าใครทำ หรือสนใจสิ่งที่ถูกกระทำ: My bike was stolen. · English is spoken in many countries.",
}
Z11_P = [
    (1, "R2", "English ______ in many countries.", "is spoken", [("speaks", "ภาษาพูดเองไม่ได้ ต้องถูกพูด"), ("is speaking", "ความหมายคือภาษากำลังพูด ผิด"), ("spoken", "ขาด is")], "ภาษาถูกพูด → is + V3", "ประธานทำเองไม่ได้ → be + V3", S),
    (1, "R1", "My bike ______ last night.", "was stolen", [("stole", "จักรยานขโมยเองไม่ได้"), ("was stealing", "ความหมายคือจักรยานกำลังขโมย"), ("stolen", "ขาด was")], "จักรยานถูกขโมย (อดีต) → was + V3", "สิ่งของ + ถูกทำ → be + V3", S),
    (2, "R3", "This bridge ______ in 1990.", "was built", [("built", "สะพานสร้างตัวเองไม่ได้"), ("is built", "in 1990 เป็นอดีต"), ("was build", "หลัง was ต้องใช้ V3")], "สะพานถูกสร้างในอดีต → was + V3", "be ตาม tense (in 1990 → was) + V3", S),
    (2, "R2", "The windows ______ every week.", "are cleaned", [("clean", "หน้าต่างทำความสะอาดตัวเองไม่ได้"), ("is cleaned", "the windows พหูพจน์"), ("are cleaning", "ความหมายคือหน้าต่างกำลังทำความสะอาด")], "หน้าต่างถูกทำความสะอาดเป็นประจำ → are + V3", "ประธานพหูพจน์ → are + V3", S),
    (2, "R3", "Active: Tom wrote this song.\nPassive: This song ______ by Tom.", "was written", [("wrote", "ต้องเปลี่ยนเป็น be + V3"), ("is written", "wrote เป็นอดีต be ต้องเป็น was"), ("was wrote", "หลัง was ต้องใช้ V3")], "wrote (อดีต) → was + written", "Active V2 → Passive was / were + V3", S),
    (2, "R4", "Which sentence is passive?\n______", "The cake was eaten.", [("The children ate the cake.", "ประธานเป็นผู้ทำ = active"), ("The cake looks good.", "ไม่มี be + V3"), ("The children are eating.", "be + V-ing เป็น active")], "The cake was eaten (by zombies) เข้าใจได้ → passive", "เติม by zombies แล้วเข้าใจได้ = passive", S),
    (3, "R2", "The accident ______ at 8 a.m.", "happened", [("was happened", "happen ไม่มีกรรม ทำเป็น passive ไม่ได้"), ("is happened", "happen ไม่มีกรรม"), ("was happen", "was + V1 ไม่ได้ และ happen ทำเป็น passive ไม่ได้เลย")], "happen เป็นกริยาไม่มีกรรม → active เท่านั้น", "happen / arrive / die → ห้าม passive", N),
    (3, "R3", "Active: People grow rice in Thailand.\nPassive: Rice ______ in Thailand.", "is grown", [("grows", "ข้าวปลูกตัวเองไม่ได้"), ("was grown", "grow เป็นปัจจุบัน"), ("is grew", "หลัง is ต้องใช้ V3")], "grow (ปัจจุบัน) → is + grown", "Active V1 → Passive is / are + V3", S),
    (3, "R5", "My wallet ______! I can't find it anywhere.", "has been stolen", [("has stolen", "กระเป๋าขโมยเองไม่ได้"), ("is stealing", "ความหมายผิด"), ("stole", "กระเป๋าขโมยเองไม่ได้")], "ถูกขโมยไปแล้ว ผลยังอยู่ → has been + V3", "ไม่รู้ว่าใครทำ → passive", N),
    (3, "R1", "The letter ______ by my grandmother.", "was sent", [("sent", "the letter ส่งตัวเองไม่ได้"), ("was sending", "ความหมายคือจดหมายกำลังส่ง"), ("is send", "passive ต้องใช้ V3 ไม่ใช่ V1 และเป็นอดีต: was sent")], "มี by + ผู้ทำ → passive", "เห็น by + คน → be + V3", S),
    (3, "R2", "These cars ______ in Japan.", "are made", [("make", "รถสร้างตัวเองไม่ได้"), ("is made", "these cars พหูพจน์"), ("are making", "ความหมายคือรถกำลังผลิต")], "รถถูกผลิต → are + V3", "made in ... → be made", S),
    (4, "R3", "Active: The teacher checks our homework.\nPassive: Our homework ______ by the teacher.", "is checked", [("checks", "ต้องเป็น be + V3"), ("are checked", "our homework นับไม่ได้ ใช้ is"), ("was checked", "checks เป็นปัจจุบัน")], "checks (ปัจจุบัน) → is + checked", "homework นับไม่ได้ → is", N),
    (4, "R5", "The meeting ______ until next week.", "has been postponed", [("has postponed", "การประชุมเลื่อนตัวเองไม่ได้"), ("postponed at", "ใส่ at หน้า until ไม่ได้ และขาด has been: การประชุมถูกเลื่อน"), ("is postponing", "ความหมายผิด")], "การประชุมถูกเลื่อนแล้ว", "ประธานเป็นสิ่งของ + ถูกทำ → passive", N),
    (4, "R2", "Dinner ______ at 7 p.m. in this hotel.", "is served", [("serves", "อาหารเสิร์ฟตัวเองไม่ได้"), ("is serving", "ความหมายคืออาหารกำลังเสิร์ฟ"), ("served at", "มี at อยู่แล้ว และขาด is: อาหารถูกเสิร์ฟต้องเป็น is served")], "อาหารถูกเสิร์ฟเป็นประจำ → is + V3", "is + V3 = ถูกทำเป็นประจำ", S),
]
Z11_M = [
    (1, "R2", "The room ______ every day.", "is cleaned", [("cleans", "ห้องทำความสะอาดตัวเองไม่ได้"), ("is cleaning", "ความหมายผิด"), ("cleaned at", "ใส่ at หน้า every day ไม่ได้ และขาด is: ต้องเป็น is cleaned")], "is + V3", "สิ่งของ → be + V3", S),
    (2, "R3", "Active: Someone broke the window.\nPassive: The window ______.", "was broken", [("broke", "หน้าต่างแตกเองไม่ใช่ความหมายนี้ ต้องเป็นถูกทำแตก"), ("is broken by", "by ต้องมีผู้ทำตามหลัง และ broke เป็นอดีต ต้องใช้ was"), ("was broke", "หลัง was ใช้ V3")], "broke (อดีต) → was + broken", "อดีต → was + V3", S),
    (2, "R1", "This picture ______ by a famous artist.", "was painted", [("painted", "ภาพวาดตัวเองไม่ได้"), ("was painting", "ความหมายผิด"), ("is paint", "passive ต้องใช้ V3 ไม่ใช่ V1 และเป็นอดีต: was painted")], "by + คน → passive", "by + คน → be + V3", S),
    (2, "R4", "Which sentence is passive?\n______", "The road was closed.", [("They closed the road.", "ประธานเป็นผู้ทำ"), ("The road is long.", "ไม่มี V3"), ("They are closing the road.", "be + ing เป็น active")], "The road was closed (by zombies) ✓", "by zombies test", S),
    (3, "R2", "The plane ______ on time.", "arrived", [("was arrived", "arrive ไม่มีกรรม"), ("is arrived", "arrive ไม่มีกรรม"), ("was arrive", "was + V1 ไม่ได้ และ arrive ทำเป็น passive ไม่ได้เลย")], "arrive ทำ passive ไม่ได้", "arrive → active เท่านั้น", N),
    (3, "R3", "Active: They sell tickets online.\nPassive: Tickets ______ online.", "are sold", [("sell", "ตั๋วขายตัวเองไม่ได้"), ("is sold", "tickets พหูพจน์"), ("are sell", "หลัง are ใช้ V3")], "sell → are + sold", "พหูพจน์ → are + V3", S),
    (3, "R5", "Coffee ______ in the north of Thailand.", "is grown", [("grows up", "ผิดความหมาย"), ("is growing at", "มี in อยู่แล้ว ใส่ at ไม่ได้ และกาแฟถูกปลูก ต้องใช้ is grown"), ("grew", "เป็นอดีต")], "กาแฟถูกปลูก (ไม่สำคัญว่าใครปลูก)", "ไม่สนใจผู้ทำ → passive", S),
    (4, "R3", "Active: The company has hired ten new staff.\nPassive: Ten new staff ______.", "have been hired", [("have hired", "พนักงานไม่ได้เป็นผู้จ้าง"), ("has been hired", "ten new staff พหูพจน์"), ("were hire", "passive ต้องใช้ V3 hired และ has hired ต้องเป็น have been hired")], "has hired → have been + V3 (ประธานใหม่พหูพจน์)", "have + V3 → have been + V3", N),
]
Z11_SHEET = """
# Z11 เอกสารสรุป: Active vs Passive

| | Active (ทำ) | Passive (ถูกทำ) |
|---|---|---|
| ประธาน | ผู้ทำ | ผู้ถูกกระทำ |
| ตัวอย่าง | The cat **ate** the fish. | The fish **was eaten** (by the cat). |
| สูตร | ตาม tense ปกติ | **be + V3** |

## แปลง Active → Passive ใน 3 ขั้น
```
Active:   Tom      wrote        this song.
           ↘                   ↙
Passive:  This song   was written   by Tom.
```
1. ย้าย**กรรม**มาเป็นประธาน (this song)
2. ใส่ **be** ให้ตรง tense เดิม (wrote = อดีต → was) และตรงกับประธานใหม่ (เอกพจน์ → was)
3. กริยาเป็น **V3** (written) + **by ผู้ทำ** (ใส่เมื่อสำคัญ)

## ทริค by zombies 🧟
เติม "**by zombies**" หลังกริยา ถ้าประโยคยังเข้าใจได้ → Passive
- The house was built ... *by zombies* ✓ → passive
- The children ate the cake ... *by zombies* ✗ → active

## ใช้ Passive เมื่อไหร่
- ไม่รู้ว่าใครทำ: My bike **was stolen**.
- ไม่สำคัญว่าใครทำ: English **is spoken** in many countries.
- อยากเน้นสิ่งที่ถูกทำ: This bridge **was built** in 1990.

## ห้ามทำ Passive
กริยาที่ไม่มีกรรม: **happen, arrive, die, go, come, sleep, sit**
- *The accident was happened* ✗ → The accident **happened** ✓

## จุดที่คนไทยพลาดบ่อย
- *The song was wrote* ✗ → หลัง be ต้องเป็น **V3** (written)
- *The cars is made* ✗ → be ต้องตรงกับประธาน (cars → **are**)
"""
Z11_V = video("Z11", "ทำ หรือ ถูกทำ? ทริค by zombies", 7, [
    ("0:00", "0:30", "Hook", "ถ้าเติม by zombies แล้วประโยคยังรอด แปลว่ามันคือ passive!", "ซอมบี้การ์ตูน"),
    ("0:30", "1:50", "Active vs Passive (R1–R2)", "ประธานทำเอง vs ถูกทำ + be + V3", "ตาราง 2 ฝั่ง"),
    ("1:50", "3:30", "แปลง 3 ขั้น (R3)", "ย้ายกรรม → be ตาม tense → V3 + by", "ลูกศรสลับตำแหน่ง"),
    ("3:30", "4:20", "by zombies (R4)", "ทดสอบ 4 ประโยค", "ซอมบี้โผล่"),
    ("4:20", "5:00", "ใช้เมื่อไหร่ + ห้ามทำ (R5)", "ไม่รู้ผู้ทำ · happen / arrive ห้าม passive", "ป้ายห้าม"),
    ("5:00", "6:30", "สาธิต 3 ข้อ", "ทำ P03, P05, P07", "ตัวจับเวลา"),
    ("6:30", "7:00", "สรุป", "\"ประธานทำเองได้ไหม? ไม่ได้ → be + V3\"", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P03** *This bridge ______ in 1990.* สะพานสร้างตัวเองไม่ได้ → passive · in 1990 = อดีต → was built
- **P05** *Tom wrote this song → This song ______ by Tom.* wrote เป็นอดีต + ประธานใหม่เอกพจน์ → was + V3 → was written
- **P07** *The accident ______ at 8 a.m.* happen ไม่มีกรรม ทำ passive ไม่ได้ → happened
""")

# ============================================================ Z12
Z12_RULES = {
    "R1": "ทริค 'be ผันตาม tense เดิม แล้วต่อ V3': Passive ทุก tense = (tense เดิมของ be) + V3",
    "R2": "Continuous passive: am/is/are being + V3 (ปัจจุบัน) · was/were being + V3 (อดีต)",
    "R3": "Perfect passive: have/has been + V3 · had been + V3 · will have been + V3",
    "R4": "Modal passive: can / must / should / will / may + be + V3 (It must be done. / It can be used.)",
    "R5": "get + V3 ใช้แทน be ได้ในภาษาพูด (He got fired.) · คำถาม passive: ย้ายตัวช่วยตัวแรก (Was it made ...? Has it been sent?)",
}
Z12_P = [
    (2, "R2", "The road ______ at the moment, so we can't use it.", "is being repaired", [("is repairing", "ถนนซ่อมตัวเองไม่ได้"), ("is repaired at", "มี at อยู่แล้ว และ at the moment ต้องใช้ is being repaired"), ("repairs", "ถนนซ่อมตัวเองไม่ได้")], "กำลังถูกซ่อม → is being + V3", "กำลังถูกทำ → be being V3", N),
    (2, "R3", "The report ______ already. You can read it now.", "has been finished", [("has finished", "รายงานทำตัวเองไม่ได้"), ("is finishing", "ความหมายผิด"), ("was finish", "was + V1 ไม่ได้ และ already + ผลตอนนี้ ใช้ has been finished")], "ถูกทำเสร็จแล้ว → has been + V3", "have + V3 → have been + V3", N),
    (2, "R1", "The new hospital ______ next year.", "will be opened", [("will open at", "ไม่ใช้ at หน้า next year และโรงพยาบาลถูกเปิด ต้องใช้ will be opened"), ("is opened", "next year เป็นอนาคต"), ("will opened", "will ต้องตามด้วย V1 หรือ be + V3 ไม่มีรูป *will opened*")], "อนาคต + ถูกทำ → will be + V3", "will → will be + V3", S),
    (3, "R4", "This form must ______ in black ink.", "be completed", [("complete", "แบบฟอร์มกรอกตัวเองไม่ได้"), ("completed", "หลัง must ต้องมี be"), ("being completed", "หลัง must ใช้ be + V3")], "modal + be + V3", "must / can / should + be + V3", S),
    (3, "R2", "When I arrived, the guests ______ to their rooms.", "were being shown", [("were showing", "แขกไม่ได้เป็นผู้พาเอง"), ("are being shown", "arrived เป็นอดีต"), ("was being shown", "guests พหูพจน์")], "อดีต + กำลังถูกพา + พหูพจน์ → were being + V3", "was/were being + V3", N),
    (3, "R3", "By the time we got there, all the tickets ______.", "had been sold", [("had sold", "ตั๋วขายตัวเองไม่ได้"), ("have been sold", "got เป็นอดีต"), ("were selling", "ความหมายผิด")], "ถูกขายหมดก่อนเราไปถึง → had been + V3", "had + V3 → had been + V3", N),
    (3, "R4", "Mobile phones can't ______ during the exam.", "be used", [("use", "โทรศัพท์ใช้ตัวเองไม่ได้"), ("used", "หลัง can't ต้องมี be"), ("using", "หลัง can't ใช้ V-ing ไม่ได้ และต้องเป็น passive: be used")], "can't + be + V3", "modal + be + V3", S),
    (3, "R5", "______ this photo taken in Japan?", "Was", [("Did", "taken เป็น V3 ต้องใช้ be"), ("Has", "ต้องมี been ถ้าใช้ has"), ("Is", "this photo ถ่ายไปแล้ว เป็นอดีต")], "คำถาม passive อดีต → Was + S + V3", "คำถาม passive → ย้าย be ไปหน้า", N),
    (3, "R1", "Active: They are building a new school.\nPassive: A new school ______.", "is being built", [("is building", "โรงเรียนสร้างตัวเองไม่ได้"), ("is built at", "*is built at* ไม่จบความ และ are building ต้องเป็น is being built"), ("was being built", "are building เป็นปัจจุบัน")], "are building → is being + V3", "be + ing → be being + V3", N),
    (4, "R3", "Active: Someone has stolen my car.\nPassive: My car ______.", "has been stolen", [("has stolen", "รถขโมยตัวเองไม่ได้"), ("was stealing", "ความหมายผิด"), ("have been stolen", "my car เอกพจน์")], "has stolen → has been + V3", "have V3 → have been V3", N),
    (4, "R5", "He ______ fired because he was always late.", "got", [("get", "เป็นอดีต"), ("was get", "was + V1 ไม่ได้ ต้องใช้ got + V3 = ถูก...(อดีต)"), ("has", "has fired ความหมายคือเขาไล่คนอื่นออก")], "get + V3 = ถูก (ภาษาพูด) อดีต → got", "got + V3 = ถูก...", N),
    (4, "R4", "The rooms should ______ before the guests arrive.", "be cleaned", [("clean", "ห้องทำความสะอาดตัวเองไม่ได้"), ("cleaned", "หลัง should ต้องมี be"), ("been cleaned", "หลัง should ใช้ be ไม่ใช่ been")], "should + be + V3", "modal + be + V3", S),
    (5, "R3", "By next month, the project ______.", "will have been completed", [("will have completed", "โปรเจกต์ทำตัวเองไม่ได้"), ("will be completing", "ความหมายผิด"), ("has been completed", "next month เป็นอนาคต")], "จะถูกทำเสร็จก่อนจุดอนาคต → will have been + V3", "will have V3 → will have been V3", N),
    (5, "R5", "Has the package ______ yet?", "been delivered", [("delivered by", "has ต้องตามด้วย been + V3 และ by ไม่มีผู้ทำตามหลัง"), ("be delivered", "หลัง has ใช้ been"), ("being delivered", "หลัง has ใช้ been")], "Has + S + been + V3", "has → been + V3", N),
]
Z12_M = [
    (2, "R2", "My car ______ right now.", "is being washed", [("is washing", "รถล้างตัวเองไม่ได้"), ("washes", "รถล้างตัวเองไม่ได้"), ("was washed by", "by ไม่มีผู้ทำตามหลัง และ right now ต้องใช้ is being washed")], "กำลังถูกล้าง → is being + V3", "now + ถูกทำ → is being V3", N),
    (2, "R1", "The results ______ tomorrow.", "will be announced", [("will announce", "ผลประกาศตัวเองไม่ได้"), ("are announced at", "ไม่ใช้ at หน้า tomorrow และอนาคตต้องใช้ will be announced"), ("announced", "tomorrow เป็นอนาคต")], "will be + V3", "will be V3", S),
    (3, "R4", "Seat belts must ______ at all times.", "be worn", [("wear", "เข็มขัดใส่ตัวเองไม่ได้"), ("worn", "หลัง must ต้องมี be"), ("be wore", "wore เป็น V2")], "must + be + V3 (wear-wore-worn)", "modal + be + V3", S),
    (3, "R3", "All the cakes ______ before I arrived.", "had been eaten", [("had eaten", "เค้กกินตัวเองไม่ได้"), ("have been eaten", "arrived เป็นอดีต"), ("were eating", "ความหมายผิด")], "ถูกกินหมดก่อนฉันมาถึง → had been + V3", "had been V3", N),
    (3, "R5", "______ English spoken in Singapore?", "Is", [("Does", "spoken เป็น V3 ใช้ be"), ("Has", "ความหมายเป็นปัจจุบันทั่วไป"), ("Are", "English เอกพจน์")], "คำถาม passive ปัจจุบัน → Is + S + V3", "ย้าย be ไปหน้า", S),
    (3, "R3", "Ten people ______ for the job so far.", "have been interviewed", [("have interviewed", "ผู้สมัครไม่ได้เป็นผู้สัมภาษณ์"), ("has been interviewed", "ten people พหูพจน์"), ("are interviewing", "ความหมายผิด")], "so far + ถูกสัมภาษณ์ → have been + V3", "have been V3", N),
    (4, "R2", "The suspect ______ by the police when I saw him.", "was being questioned", [("was questioning", "ผู้ต้องสงสัยถูกสอบสวน ไม่ได้เป็นผู้สอบ"), ("is being questioned", "saw เป็นอดีต"), ("questioned at", "ใส่ at หน้า by ไม่ได้ และขาด was being: กำลังถูกสอบสวน")], "อดีต + กำลังถูกสอบสวน → was being + V3", "was being V3", N),
    (4, "R5", "My phone ______ broken when I dropped it.", "got", [("get", "เป็นอดีต"), ("has", "has broken ผิดความหมายและผิด tense"), ("was get", "was + V1 ไม่ได้ ต้องใช้ got + V3 (got broken) = ถูก...(อดีต)")], "get + V3 อดีต → got broken", "got + V3", N),
]
Z12_SHEET = """
# Z12 เอกสารสรุป: Passive ทุก Tense

## ทริค "be ผันตาม tense เดิม แล้วต่อ V3"
เอา **be** ไปใส่ใน tense เดิม (เหมือนเป็นกริยาตัวใหม่) แล้วต่อท้ายด้วย **V3**

| Tense | Active | Passive (be + V3) |
|---|---|---|
| Present Simple | They **clean** the room. | The room **is cleaned**. |
| Present Continuous | They **are cleaning** the room. | The room **is being cleaned**. |
| Present Perfect | They **have cleaned** the room. | The room **has been cleaned**. |
| Past Simple | They **cleaned** the room. | The room **was cleaned**. |
| Past Continuous | They **were cleaning** the room. | The room **was being cleaned**. |
| Past Perfect | They **had cleaned** the room. | The room **had been cleaned**. |
| Future Simple | They **will clean** the room. | The room **will be cleaned**. |
| Future Perfect | They **will have cleaned** the room. | The room **will have been cleaned**. |
| Modal | They **must clean** the room. | The room **must be cleaned**. |

**สังเกต:** กำลัง → **being** · แล้ว → **been** · modal → **be**

## ทริคจำ 3 คำ: be / being / been
| เห็น | ใช้ |
|---|---|
| will, can, must, should, may | **be** + V3 |
| am / is / are / was / were (กำลัง) | **being** + V3 |
| have / has / had | **been** + V3 |

## get + V3 (ภาษาพูด)
He **got** fired. · My phone **got** broken.

## คำถาม passive: ย้ายตัวช่วยตัวแรก
- The photo **was** taken in Japan. → **Was** the photo taken in Japan?
- The package **has been** delivered. → **Has** the package **been** delivered?
"""
Z12_V = video("Z12", "Passive ทุก Tense: be ผันตาม tense แล้วต่อ V3", 7, [
    ("0:00", "0:30", "Hook", "\"is being cleaned\" กับ \"has been cleaned\" จำยังไงไม่ให้สับสน?", "2 ประโยค"),
    ("0:30", "2:20", "be ผันตาม tense (R1)", "ใส่ be ใน tense เดิมแล้วต่อ V3 ไล่ตาราง 9 แถว", "ตาราง active → passive"),
    ("2:20", "3:30", "be / being / been (R2–R3)", "กำลัง → being · แล้ว → been", "3 กล่องสี"),
    ("3:30", "4:20", "modal + be + V3 (R4)", "must be done · can be used", "ป้ายกฎ"),
    ("4:20", "5:00", "get + V3 + คำถาม (R5)", "got fired · Was it made ...?", "ลูกศรย้าย"),
    ("5:00", "6:30", "สาธิต 3 ข้อ", "ทำ P01, P06, P09", "ตัวจับเวลา"),
    ("6:30", "7:00", "สรุป", "\"modal → be · กำลัง → being · have → been\"", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P01** *The road ______ at the moment.* ถนนถูกซ่อม + at the moment = กำลัง → is being repaired
- **P06** *By the time we got there, all the tickets ______.* ตั๋วถูกขาย + เกิดก่อนในอดีต → had been sold
- **P09** *They are building a new school → A new school ______.* are building = ปัจจุบันกำลัง → is being + V3 → is being built
""")

for lid, rules, sheet, vid, p, m, qt in (("Z09", Z09_RULES, Z09_SHEET, Z09_V, Z09_P, Z09_M, "future_forms"),
                                         ("Z10", Z10_RULES, Z10_SHEET, Z10_V, Z10_P, Z10_M, "tense_choice"),
                                         ("Z11", Z11_RULES, Z11_SHEET, Z11_V, Z11_P, Z11_M, "active_passive"),
                                         ("Z12", Z12_RULES, Z12_SHEET, Z12_V, Z12_P, Z12_M, "passive_tenses")):
    write(ROOT, lid, qt, sheet, vid, rules, p, m)
