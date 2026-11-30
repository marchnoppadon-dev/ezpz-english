"""EZPZ Grammar Zero extra lessons (week 6, บทเสริม): Z21 a / an / the, Z22 countable vs uncountable, Z23 in / on / at.
Usage: python -X utf8 <this> <repo root>"""
import sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from gz_common import write, video, S, N, M

ROOT = sys.argv[1]
NA = "(no article)"
NP = "(no preposition)"

# ============================================================ Z21 a / an / the
Z21_RULES = {
    "R1": "a + เสียงพยัญชนะ · an + เสียงสระ ดูที่เสียงแรก ไม่ใช่ตัวอักษร: an hour (h ไม่ออกเสียง), a university (เสียง ยู)",
    "R2": "a / an = พูดถึงครั้งแรก หรือสิ่งไหนก็ได้ 1 อัน · the = คนพูดและคนฟังรู้ว่าอันไหน หรือพูดถึงเป็นครั้งที่สอง",
    "R3": "the กับสิ่งที่มีหนึ่งเดียว (the sun, the moon), ขั้นสูงสุด (the best), ลำดับที่ (the first) และ play + เครื่องดนตรี (play the piano)",
    "R4": "ไม่ใส่ article: นามพหูพจน์หรือนับไม่ได้ที่พูดแบบทั่วไป (I like music.), กีฬา (play football), มื้ออาหาร (have lunch), by + ยานพาหนะ (by bus), go to bed / school / work",
    "R5": "บอกอาชีพของคนคนเดียวต้องมี a / an เสมอ: She is a nurse. · He is an engineer.",
}
Z21_P = [
    (1, "R1", "I have ______ apple in my bag.", "an", [("a", "apple ขึ้นต้นด้วยเสียงสระ แอ- ต้องใช้ an"), ("the", "พูดถึงครั้งแรก คนฟังยังไม่รู้ว่าลูกไหน"), (NA, "apple นับได้และเป็นเอกพจน์ ต้องมี a / an / the นำหน้า")], "apple นับได้ เอกพจน์ ขึ้นต้นเสียงสระ → an", "ฟังเสียงแรก: สระ → an", S),
    (1, "R5", "My mother is ______ teacher.", "a", [("an", "teacher ขึ้นต้นด้วยเสียง ท ซึ่งเป็นพยัญชนะ"), ("the", "แค่บอกอาชีพ ไม่ได้ชี้ครูคนที่รู้กันอยู่แล้ว"), (NA, "อาชีพของคนคนเดียวต้องมี a / an นำหน้า")], "บอกอาชีพ + เสียงพยัญชนะ → a", "บอกอาชีพ → a / an เสมอ", S),
    (1, "R3", "______ sun rises in the east.", "The", [("A", "ดวงอาทิตย์มีดวงเดียว ต้องใช้ the"), ("An", "sun ขึ้นต้นเสียงพยัญชนะ และมีดวงเดียวจึงใช้ the"), (NA, "sun เป็นนามเอกพจน์ ต้องมี article นำหน้า")], "สิ่งที่มีหนึ่งเดียวในโลก → the", "มีหนึ่งเดียว → the", S),
    (2, "R1", "We waited for ______ hour.", "an", [("a", "hour ไม่ออกเสียง h เสียงแรกคือสระ อาว"), ("the", "แค่ 1 ชั่วโมง ไม่ได้ชี้ชั่วโมงที่รู้กัน"), (NA, "hour นับได้และเป็นเอกพจน์ ต้องมี article")], "hour ออกเสียง อาว (สระ) → an", "ดูเสียง ไม่ใช่ตัวอักษร: h ไม่ออกเสียง → an", N),
    (2, "R4", "I usually go to work by ______ bus.", NA, [("a", "by + ยานพาหนะ เป็นสำนวน ไม่ใส่ article"), ("the", "by + ยานพาหนะ ไม่ใส่ the"), ("an", "bus ขึ้นต้นเสียงพยัญชนะ และ by + ยานพาหนะไม่ใส่ article")], "by bus / by car / by train ไม่มี article", "by + ยานพาหนะ → ไม่ใส่อะไรเลย", S),
    (2, "R2", "I saw a dog in the park. ______ dog was very big.", "The", [("A", "dog ถูกพูดถึงไปแล้วในประโยคแรก ครั้งที่สองใช้ the"), ("An", "dog ขึ้นต้นเสียงพยัญชนะ และเป็นตัวที่พูดถึงแล้ว"), (NA, "dog เป็นนามเอกพจน์ ต้องมี article")], "พูดถึงครั้งที่สอง → the", "ครั้งแรก a · ครั้งที่สอง the", N),
    (2, "R4", "My brother plays ______ football every evening.", NA, [("a", "ชื่อกีฬาไม่ใส่ article"), ("the", "play + กีฬาไม่ใส่ the (the ใช้กับเครื่องดนตรี)"), ("an", "football ขึ้นต้นเสียงพยัญชนะ และชื่อกีฬาไม่ใส่ article")], "play + กีฬา → ไม่ใส่ article", "play + กีฬา → ไม่ใส่ · play + ดนตรี → the", S),
    (3, "R3", "She can play ______ piano very well.", "the", [("a", "play + เครื่องดนตรี ต้องใช้ the"), ("an", "piano ขึ้นต้นเสียงพยัญชนะ และต้องใช้ the"), (NA, "เครื่องดนตรีหลัง play ต้องมี the")], "play + เครื่องดนตรี → the", "play the piano / the guitar", S),
    (3, "R1", "He is studying at ______ university in Chiang Mai.", "a", [("an", "university ออกเสียง ยู ซึ่งเป็นพยัญชนะ จึงใช้ a"), ("the", "เชียงใหม่มีหลายมหาวิทยาลัย ยังไม่ได้บอกว่าแห่งไหน"), (NA, "university นับได้และเป็นเอกพจน์ ต้องมี article")], "university ขึ้นต้นเสียง ยู (พยัญชนะ) → a", "u ที่อ่านว่า ยู → a", N),
    (3, "R4", "My sister is afraid of ______ snakes.", NA, [("a", "snakes เป็นพหูพจน์ ใช้ a ไม่ได้"), ("the", "กลัวงูทุกตัวแบบทั่วไป ไม่ได้ชี้กลุ่มที่รู้กัน"), ("an", "snakes เป็นพหูพจน์ และขึ้นต้นเสียงพยัญชนะ")], "พหูพจน์ที่พูดแบบทั่วไป → ไม่ใส่ article", "พูดทั่วไป + พหูพจน์ → ไม่ใส่", N),
    (3, "R3", "This is ______ best restaurant in town.", "the", [("a", "best เป็นขั้นสูงสุด ต้องใช้ the"), ("an", "best ขึ้นต้นเสียงพยัญชนะ และขั้นสูงสุดใช้ the"), (NA, "ขั้นสูงสุดต้องมี the นำหน้าเสมอ")], "ขั้นสูงสุด → the", "the + best / -est", S),
    (4, "R4", "We have ______ lunch at noon.", NA, [("a", "มื้ออาหารทั่วไปไม่ใส่ a (ใส่ได้เมื่อมีคำขยาย เช่น a big lunch)"), ("the", "ไม่ได้ชี้มื้อพิเศษที่รู้กัน แค่กินมื้อกลางวันตามปกติ"), ("an", "lunch ขึ้นต้นเสียงพยัญชนะ และมื้ออาหารไม่ใส่ article")], "have + มื้ออาหาร → ไม่ใส่ article", "have breakfast / lunch / dinner", S),
    (4, "R2", "Could you turn off ______ light? I want to sleep.", "the", [("a", "ทั้งสองคนรู้ว่าไฟดวงไหน (ไฟในห้องนี้) ต้องใช้ the"), ("an", "light ขึ้นต้นเสียงพยัญชนะ และเป็นไฟดวงที่รู้กัน"), (NA, "light ในที่นี้คือหลอดไฟ นับได้เอกพจน์ ต้องมี article")], "รู้กันว่าไฟดวงไหน → the", "เห็นตรงหน้า รู้กันทั้งคู่ → the", M),
    (4, "R5", "He wants to be ______ engineer.", "an", [("a", "engineer ขึ้นต้นด้วยเสียงสระ เอ็น ต้องใช้ an"), ("the", "บอกอาชีพ ไม่ได้ชี้วิศวกรคนที่รู้กัน"), (NA, "อาชีพของคนคนเดียวต้องมี a / an")], "บอกอาชีพ + เสียงสระ → an", "อาชีพ → a / an ดูเสียงแรก", S),
]
Z21_M = [
    (1, "R1", "She bought ______ umbrella yesterday.", "an", [("a", "umbrella ขึ้นต้นด้วยเสียงสระ อัม"), ("the", "เพิ่งซื้อ พูดถึงครั้งแรก"), (NA, "umbrella นับได้และเป็นเอกพจน์ ต้องมี article")], "เสียงสระ → an", "สระ → an", S),
    (1, "R5", "Is your father ______ doctor?", "a", [("an", "doctor ขึ้นต้นด้วยเสียงพยัญชนะ ด"), ("the", "ถามอาชีพ ไม่ได้ชี้หมอคนที่รู้กัน"), (NA, "อาชีพของคนคนเดียวต้องมี a / an")], "บอกอาชีพ → a", "อาชีพ → a / an", S),
    (2, "R3", "Neil Armstrong walked on ______ moon.", "the", [("a", "ดวงจันทร์ของโลกมีดวงเดียว ใช้ the"), ("an", "moon ขึ้นต้นเสียงพยัญชนะ และมีดวงเดียว"), (NA, "moon เป็นนามเอกพจน์ ต้องมี article")], "มีหนึ่งเดียว → the", "มีหนึ่งเดียว → the", S),
    (2, "R4", "I go to ______ bed at ten o'clock.", NA, [("a", "go to bed (เข้านอน) เป็นสำนวน ไม่ใส่ article"), ("the", "go to the bed = เดินไปที่เตียง ไม่ได้แปลว่าเข้านอน"), ("an", "bed ขึ้นต้นเสียงพยัญชนะ และสำนวนนี้ไม่ใส่ article")], "go to bed = เข้านอน", "go to bed / school / work → ไม่ใส่", M),
    (3, "R2", "There is a cat and a dog in the garden. ______ cat is black.", "The", [("A", "cat ถูกพูดถึงแล้ว ครั้งที่สองใช้ the"), ("An", "cat ขึ้นต้นเสียงพยัญชนะ และเป็นตัวที่พูดถึงแล้ว"), (NA, "cat เป็นนามเอกพจน์ ต้องมี article")], "พูดถึงครั้งที่สอง → the", "ครั้งที่สอง → the", N),
    (3, "R1", "It's ______ honest answer.", "an", [("a", "honest ไม่ออกเสียง h เสียงแรกคือสระ ออ"), ("the", "ไม่ได้ชี้คำตอบที่รู้กันมาก่อน"), (NA, "answer นับได้และเป็นเอกพจน์ ต้องมี article")], "honest อ่านว่า ออ-เนสท์ → an", "h ไม่ออกเสียง → an", N),
    (3, "R4", "My grandmother doesn't like ______ coffee.", NA, [("a", "coffee แบบทั่วไปนับไม่ได้ ใช้ a ไม่ได้"), ("the", "พูดถึงกาแฟทั่วไป ไม่ได้ชี้แก้วที่รู้กัน"), ("an", "coffee ขึ้นต้นเสียงพยัญชนะ และนับไม่ได้")], "นับไม่ได้ + พูดทั่วไป → ไม่ใส่ article", "like + สิ่งทั่วไป → ไม่ใส่", N),
    (4, "R3", "January is ______ first month of the year.", "the", [("a", "ลำดับที่ (first) ต้องใช้ the"), ("an", "first ขึ้นต้นเสียงพยัญชนะ และลำดับที่ใช้ the"), (NA, "ลำดับที่ต้องมี the นำหน้า")], "ลำดับที่ → the", "the first / the second", S),
]
Z21_SHEET = """
# Z21 เอกสารสรุป: a / an / the และตอนไหนไม่ต้องใส่

## 1. a หรือ an: ฟังเสียงแรก ไม่ใช่ดูตัวอักษร
| ใช้ **a** (เสียงพยัญชนะ) | ใช้ **an** (เสียงสระ) |
|---|---|
| a book, a teacher | an apple, an egg |
| a **u**niversity (ยู) · a **u**niform | an **h**our (อาว) · an **h**onest man (ออ) |

## 2. a / an หรือ the
| a / an | the |
|---|---|
| พูดถึง**ครั้งแรก** หรืออันไหนก็ได้ | คนพูดและคนฟัง**รู้ว่าอันไหน** หรือพูดถึง**ครั้งที่สอง** |
| I saw **a** dog. | **The** dog was big. |

**the เสมอ:** สิ่งที่มีหนึ่งเดียว (the sun, the moon) · ขั้นสูงสุด (the best) · ลำดับที่ (the first) · play **the** piano

## 3. ไม่ต้องใส่อะไรเลย
- พูด**แบบทั่วไป** กับนามพหูพจน์หรือนับไม่ได้: I like music. · Cats sleep a lot.
- กีฬา: play football · มื้ออาหาร: have lunch
- by + ยานพาหนะ: by bus, by car · สำนวน: go to bed / school / work

## 4. อาชีพต้องมี a / an
She is **a** nurse. · He is **an** engineer. (คนไทยชอบลืม: ~~She is nurse.~~)

## ทริคจำ
"**ครั้งแรก a · ครั้งสอง the · ทั่วไปไม่ใส่**"
"""
Z21_V = video("Z21", "a, an, the หรือไม่ใส่เลย?", 7, [
    ("0:00", "0:30", "Hook", "\"She is nurse.\" ผิดตรงไหน?", "ป้ายผิด"),
    ("0:30", "1:40", "a vs an (R1)", "ฟังเสียงแรก ไม่ใช่ดูตัวอักษร an hour · a university", "การ์ดเสียง"),
    ("1:40", "2:50", "a vs the (R2)", "ครั้งแรก a · ครั้งที่สอง / รู้กัน the", "ฉากหมาในสวน"),
    ("2:50", "3:40", "the เสมอ (R3)", "มีหนึ่งเดียว ขั้นสูงสุด ลำดับ เครื่องดนตรี", "ป้าย 4 ช่อง"),
    ("3:40", "4:40", "ไม่ใส่ + อาชีพ (R4–R5)", "กีฬา มื้ออาหาร by bus · อาชีพต้องมี a / an", "ตาราง"),
    ("4:40", "6:20", "สาธิต 3 ข้อ", "ทำ P04, P06, P07", "ตัวจับเวลา"),
    ("6:20", "7:00", "สรุป", "\"ครั้งแรก a · ครั้งสอง the · ทั่วไปไม่ใส่\"", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P04** *We waited for ______ hour.* h ไม่ออกเสียง เสียงแรกเป็นสระ → an
- **P06** *I saw a dog in the park. ______ dog was very big.* พูดถึงหมาตัวนี้แล้ว → The
- **P07** *My brother plays ______ football every evening.* play + กีฬา → ไม่ใส่ article
""")

# ============================================================ Z22 countable vs uncountable
Z22_RULES = {
    "R1": "นามนับได้มีพหูพจน์ (a book → books) · นามนับไม่ได้ไม่เติม s และไม่ใช้ a / an: water, rice, money, information, advice, furniture, homework, equipment, news (ใช้กริยาเอกพจน์)",
    "R2": "many + นามนับได้พหูพจน์ · much + นามนับไม่ได้ (มักใช้ในประโยคปฏิเสธและคำถาม) · a lot of ใช้ได้ทั้งสองแบบ (ต้องมี of)",
    "R3": "a few + นับได้ · a little + นับไม่ได้ (= มีบ้าง) · few / little ไม่มี a (= น้อยจนแทบไม่มี)",
    "R4": "How many + นามนับได้พหูพจน์ · How much + นามนับไม่ได้ หรือถามราคา",
    "R5": "some ใช้ในประโยคบอกเล่า ขอ และเสนอ · any ใช้ในประโยคปฏิเสธและคำถาม · นับนามนับไม่ได้ด้วยหน่วย: a piece of advice, a cup of coffee, two loaves of bread",
}
Z22_P = [
    (1, "R4", "How ______ brothers do you have?", "many", [("much", "brothers นับได้ (มี s) ต้องใช้ many"), ("lot", "ไม่มีรูป How lot ในภาษาอังกฤษ"), ("more", "ถามจำนวนใช้ How many ไม่ใช่ How more")], "brothers นับได้ → How many", "มี s นับได้ → many", S),
    (1, "R1", "I need some ______ about my visa.", "information", [("informations", "information นับไม่ได้ ไม่เติม s"), ("inform", "inform เป็นกริยา (แจ้ง) หลัง some ต้องเป็นคำนาม"), ("informed", "informed เป็นคุณศัพท์ ไม่ใช่คำนาม")], "information นับไม่ได้ ไม่เติม s", "information / advice / news ไม่มี s", S),
    (2, "R2", "There isn't ______ milk in the fridge.", "much", [("many", "milk นับไม่ได้ ใช้ many ไม่ได้"), ("a few", "a few ใช้กับนามนับได้เท่านั้น"), ("few", "few ใช้กับนามนับได้เท่านั้น")], "milk นับไม่ได้ + ปฏิเสธ → much", "นับไม่ได้ → much", S),
    (2, "R3", "I have ______ friends in Japan.", "a few", [("a little", "friends นับได้ ใช้ a little ไม่ได้"), ("much", "friends นับได้ ใช้ much ไม่ได้"), ("a lot", "ขาด of ต้องเป็น a lot of friends")], "friends นับได้ → a few", "นับได้ → a few · นับไม่ได้ → a little", S),
    (2, "R5", "Would you like ______ tea?", "some", [("any", "ประโยคเสนอ (Would you like) ใช้ some ไม่ใช่ any"), ("many", "tea นับไม่ได้ ใช้ many ไม่ได้"), ("few", "few ใช้กับนามนับได้ แต่ tea นับไม่ได้")], "ประโยคเสนอ → some", "เสนอ / ขอ → some แม้เป็นคำถาม", N),
    (2, "R1", "We bought new ______ for the living room.", "furniture", [("furnitures", "furniture นับไม่ได้ ไม่เติม s"), ("furnish", "furnish เป็นกริยา หลัง new ต้องเป็นคำนาม"), ("furnished", "furnished เป็นคุณศัพท์ ต้องมีคำนามตามหลัง")], "furniture นับไม่ได้ ไม่เติม s", "furniture ไม่มี s", S),
    (3, "R4", "How ______ does this shirt cost?", "much", [("many", "ถามราคาใช้ How much"), ("long", "How long ถามระยะเวลาหรือความยาว ไม่ใช่ราคา"), ("often", "How often ถามความถี่ ไม่ใช่ราคา")], "ถามราคา → How much", "cost / ราคา → How much", N),
    (3, "R5", "There aren't ______ students in the classroom.", "any", [("some", "ประโยคปฏิเสธใช้ any ไม่ใช่ some"), ("much", "students นับได้ ใช้ much ไม่ได้"), ("little", "students นับได้ ใช้ little ไม่ได้")], "ปฏิเสธ + นับได้พหูพจน์ → any", "not → any", S),
    (3, "R3", "Add ______ salt to the soup.", "a little", [("a few", "salt นับไม่ได้ ใช้ a few ไม่ได้"), ("many", "salt นับไม่ได้ ใช้ many ไม่ได้"), ("a lot", "ขาด of ต้องเป็น a lot of salt")], "salt นับไม่ได้ → a little", "เกลือ น้ำตาล น้ำ → a little", S),
    (3, "R5", "Can I give you ______ advice?", "a piece of", [("an", "advice นับไม่ได้ ใช้ an ไม่ได้"), ("many", "advice นับไม่ได้ ใช้ many ไม่ได้"), ("a few", "advice นับไม่ได้ ใช้ a few ไม่ได้")], "นับ advice ด้วยหน่วย → a piece of advice", "นับไม่ได้ อยากนับ → a piece of", N),
    (3, "R1", "My teacher gave us a lot of ______ today.", "homework", [("homeworks", "homework นับไม่ได้ ไม่เติม s"), ("homeworking", "ไม่มีคำนาม homeworking ในความหมายการบ้าน"), ("a homework", "homework นับไม่ได้ ใช้ a ไม่ได้ และ a lot of ตามด้วย a ไม่ได้")], "homework นับไม่ได้", "homework ไม่มี s", S),
    (4, "R3", "Very ______ people came to the party, so it was quiet.", "few", [("little", "people นับได้ ใช้ little ไม่ได้"), ("a few", "very ใช้กับ few ไม่ใช่ a few และงานเงียบ = แทบไม่มีคน"), ("much", "people นับได้ ใช้ much ไม่ได้")], "นับได้ + น้อยจนแทบไม่มี → few", "few (ไม่มี a) = แทบไม่มี", M),
    (4, "R2", "She doesn't have ______ money left after shopping.", "much", [("many", "money นับไม่ได้ ใช้ many ไม่ได้"), ("a few", "money นับไม่ได้ ใช้ a few ไม่ได้"), ("lots", "ขาด of ต้องเป็น lots of money")], "money นับไม่ได้ + ปฏิเสธ → much", "money นับไม่ได้ (นับแบงก์ได้ แต่คำว่า money นับไม่ได้)", N),
    (4, "R1", "The news ______ very good today.", "is", [("are", "news นับไม่ได้ ใช้กริยาเอกพจน์ แม้ลงท้ายด้วย s"), ("were", "were เป็นพหูพจน์และเป็นอดีต แต่ today เป็นปัจจุบัน"), ("be", "หลังประธานต้องผันกริยา ใช้ be เดี่ยวๆ ไม่ได้")], "news นับไม่ได้ → is", "news ลงท้าย s แต่เป็นเอกพจน์", M),
]
Z22_M = [
    (1, "R4", "How ______ apples do you want?", "many", [("much", "apples นับได้ (มี s) ต้องใช้ many"), ("lot", "ไม่มีรูป How lot ในภาษาอังกฤษ"), ("more", "ถามจำนวนใช้ How many ไม่ใช่ How more")], "apples นับได้ → How many", "มี s → many", S),
    (2, "R1", "Can I have some ______, please? I'm thirsty.", "water", [("waters", "water นับไม่ได้ ไม่เติม s"), ("watered", "watered เป็นกริยาช่อง 2 / 3 ไม่ใช่คำนาม"), ("watering", "watering แปลว่าการรดน้ำ ไม่ใช่น้ำดื่ม")], "water นับไม่ได้ ไม่เติม s", "น้ำ ข้าว เงิน → ไม่มี s", S),
    (2, "R2", "There are ______ cars on the road today.", "many", [("much", "cars นับได้ ใช้ much ไม่ได้"), ("a little", "cars นับได้ ใช้ a little ไม่ได้"), ("little", "cars นับได้ ใช้ little ไม่ได้")], "cars นับได้ → many", "มี s → many", S),
    (2, "R5", "I don't have ______ questions.", "any", [("some", "ประโยคปฏิเสธใช้ any ไม่ใช่ some"), ("much", "questions นับได้ ใช้ much ไม่ได้"), ("a little", "questions นับได้ ใช้ a little ไม่ได้")], "ปฏิเสธ → any", "not → any", S),
    (3, "R3", "We still have ______ time before the train leaves.", "a little", [("a few", "time (เวลา) นับไม่ได้ ใช้ a few ไม่ได้"), ("many", "time (เวลา) นับไม่ได้ ใช้ many ไม่ได้"), ("few", "few ใช้กับนามนับได้ และ still have บอกว่ายังมีอยู่บ้าง")], "time นับไม่ได้ + ยังมีบ้าง → a little", "นับไม่ได้ + มีบ้าง → a little", N),
    (3, "R4", "How ______ sugar do you take in your coffee?", "much", [("many", "sugar นับไม่ได้ ใช้ many ไม่ได้"), ("long", "How long ถามระยะเวลา ไม่ใช่ปริมาณน้ำตาล"), ("often", "How often ถามความถี่ ไม่ใช่ปริมาณ")], "sugar นับไม่ได้ → How much", "นับไม่ได้ → How much", S),
    (3, "R1", "The gym has a lot of new ______.", "equipment", [("equipments", "equipment นับไม่ได้ ไม่เติม s"), ("equip", "equip เป็นกริยา หลัง new ต้องเป็นคำนาม"), ("equipped", "equipped เป็นคุณศัพท์ ไม่ใช่คำนาม")], "equipment นับไม่ได้ ไม่เติม s", "equipment / furniture ไม่มี s", S),
    (4, "R5", "She bought two ______ bread.", "loaves of", [("loaf of", "มี two ต้องใช้พหูพจน์ loaves"), ("breads", "bread นับไม่ได้ ไม่เติม s และขาดหน่วยนับ"), ("loaves", "ขาด of ต้องเป็น two loaves of bread")], "นับ bread ด้วยหน่วย → two loaves of", "ตัวเลข + หน่วย + of + นามนับไม่ได้", N),
]
Z22_SHEET = """
# Z22 เอกสารสรุป: นามนับได้ vs นับไม่ได้

## 1. แยกให้ออก
| นับได้ (มี a / an และเติม s ได้) | นับไม่ได้ (ไม่มี a / an ไม่เติม s) |
|---|---|
| a book → books · a friend → friends | water, rice, sugar, salt, milk, money, time |
| an apple → apples | **information, advice, furniture, homework, equipment, news** |

⚠️ คนไทยพลาดบ่อย: ~~informations~~ ~~advices~~ ~~furnitures~~ ~~homeworks~~ · **The news is** good. (news ใช้กริยาเอกพจน์)

## 2. คำบอกปริมาณ
| | นับได้ (พหูพจน์) | นับไม่ได้ |
|---|---|---|
| มาก | **many** cars | **much** money (มักใช้ในปฏิเสธ / คำถาม) |
| มาก (ใช้ได้ทั้งคู่) | **a lot of** cars | **a lot of** money |
| มีบ้าง | **a few** friends | **a little** salt |
| แทบไม่มี | **few** people | **little** time |
| ถาม | **How many** brothers? | **How much** sugar? · How much **is it?** (ราคา) |

## 3. some / any
- **some**: บอกเล่า + ขอ / เสนอ → I have **some** money. · Would you like **some** tea?
- **any**: ปฏิเสธ + คำถาม → I don't have **any** questions. · Do you have **any** pets?

## 4. อยากนับนามนับไม่ได้ ใช้หน่วย
a **piece of** advice · a **cup of** coffee · a **bottle of** water · two **loaves of** bread

## ทริคจำ
"**มี s → many / a few · ไม่มี s → much / a little**"
"""
Z22_V = video("Z22", "นับได้ไหม? many หรือ much", 7, [
    ("0:00", "0:30", "Hook", "\"I need some informations.\" ผิดตรงไหน?", "ป้ายผิด"),
    ("0:30", "1:50", "นับได้ vs นับไม่ได้ (R1)", "ไล่คำที่คนไทยชอบเติม s ผิด", "ตาราง 2 ฝั่ง"),
    ("1:50", "3:10", "many / much / a few / a little (R2–R3)", "มี s → many / a few · ไม่มี s → much / a little", "ตาชั่ง"),
    ("3:10", "4:00", "How many / How much (R4)", "นับได้ vs นับไม่ได้ และถามราคา", "ป้ายราคา"),
    ("4:00", "4:50", "some / any + หน่วยนับ (R5)", "บอกเล่า some · ปฏิเสธ any · a piece of advice", "แก้ว ขวด ก้อน"),
    ("4:50", "6:20", "สาธิต 3 ข้อ", "ทำ P05, P10, P12", "ตัวจับเวลา"),
    ("6:20", "7:00", "สรุป", "\"มี s → many · ไม่มี s → much\"", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P05** *Would you like ______ tea?* แม้เป็นคำถาม แต่เป็นการเสนอ → some
- **P10** *Can I give you ______ advice?* advice นับไม่ได้ อยากนับ → a piece of
- **P12** *Very ______ people came to the party, so it was quiet.* งานเงียบ = แทบไม่มีคน + people นับได้ → few
""")

# ============================================================ Z23 in / on / at
Z23_RULES = {
    "R1": "เวลา: at + เวลาเป๊ะ (at 7 o'clock, at noon, at night) · on + วัน / วันที่ (on Monday, on 5 May, on Friday afternoon) · in + เดือน ปี ฤดู ช่วงของวัน (in June, in 2026, in summer, in the morning)",
    "R2": "สถานที่: at + จุด (at the bus stop, at home, at work) · in + พื้นที่ข้างใน เมือง ประเทศ (in the room, in Chiang Mai) · on + พื้นผิว และชั้นของตึก (on the table, on the wall, on the 5th floor)",
    "R3": "ยานพาหนะ: on + ที่ยืนเดินได้ (on the bus, on the train, on the plane) · in + รถเล็ก (in a car, in a taxi) · by + ยานพาหนะไม่มี the (by bus) = เดินทางด้วย",
    "R4": "ไม่ใส่บุพบทหน้า this / next / last / every / today / tomorrow / yesterday: next week, last year, every day",
    "R5": "คู่คำที่ต้องจำ: interested in, good at, afraid of, depend on, listen to, wait for",
}
Z23_P = [
    (1, "R1", "The class starts ______ 9 o'clock.", "at", [("in", "เวลาบนนาฬิกา (เวลาเป๊ะ) ใช้ at"), ("on", "on ใช้กับวันหรือวันที่ ไม่ใช่เวลาบนนาฬิกา"), ("for", "for บอกระยะเวลา เช่น for 2 hours ไม่ใช่เวลาเริ่ม")], "เวลาเป๊ะ → at", "ตัวเลขนาฬิกา → at", S),
    (1, "R1", "My birthday is ______ June.", "in", [("on", "on ใช้กับวันที่ (on 5 June) แต่เดือนเฉยๆ ใช้ in"), ("at", "at ใช้กับเวลาเป๊ะ ไม่ใช่เดือน"), ("to", "to บอกทิศทาง ไม่ใช้บอกเวลา")], "เดือน → in", "เดือน ปี ฤดู → in", S),
    (1, "R2", "Your keys are ______ the table.", "on", [("in", "กุญแจวางบนพื้นผิวโต๊ะ ไม่ได้อยู่ข้างใน"), ("at", "at ใช้กับจุด ไม่ใช่การวางบนพื้นผิว"), ("of", "of ไม่ใช้บอกตำแหน่ง")], "วางบนพื้นผิว → on", "บนพื้นผิว → on", S),
    (2, "R1", "We don't go to school ______ Sunday.", "on", [("in", "ชื่อวันใช้ on ไม่ใช่ in"), ("at", "at ใช้กับเวลาเป๊ะ ชื่อวันใช้ on"), ("by", "by แปลว่าภายใน (by Sunday) ผิดความหมาย")], "ชื่อวัน → on", "วัน / วันที่ → on", S),
    (2, "R2", "She lives ______ Chiang Mai.", "in", [("at", "เมืองเป็นพื้นที่กว้าง ใช้ in"), ("on", "on ใช้กับพื้นผิวหรือชื่อถนน ไม่ใช่เมือง"), ("to", "live ไม่ตามด้วย to (to ใช้กับการเดินทางไป)")], "เมือง → in", "เมือง ประเทศ → in", S),
    (2, "R2", "I'll wait for you ______ the bus stop.", "at", [("in", "ป้ายรถเมล์เป็นจุดนัดพบ ไม่ได้อยู่ข้างใน"), ("on", "on ใช้กับพื้นผิว ไม่ใช่จุดนัดพบ"), ("to", "to บอกทิศทาง ไม่ได้บอกว่ารออยู่ที่ไหน")], "จุดนัดพบ → at", "จุด / ป้าย / ประตู → at", S),
    (2, "R4", "I will visit my grandparents ______ next week.", NP, [("in", "หน้า next ไม่ใส่บุพบท"), ("on", "หน้า next ไม่ใส่บุพบท"), ("at", "หน้า next ไม่ใส่บุพบท")], "next week ไม่มีบุพบท", "next / last / this / every → ไม่ใส่", S),
    (3, "R1", "It's very quiet here ______ night.", "at", [("in", "at night เป็นสำนวน (ต่างจาก in the morning)"), ("on", "on ใช้กับวัน ไม่ใช่ช่วงกลางคืนทั่วไป"), ("during", "ถ้าใช้ during ต้องมี the: during the night")], "at night เป็นสำนวน", "in the morning แต่ at night", N),
    (3, "R3", "Hurry! Get ______ the bus.", "on", [("in", "รถเมล์ยืนเดินได้ ใช้ get on"), ("at", "at ไม่ใช้กับการขึ้นรถ"), ("by", "by bus ไม่มี the และแปลว่าเดินทางด้วย ไม่ใช่ขึ้นรถ")], "ขึ้นรถเมล์ → get on", "ยืนเดินได้ → on", N),
    (3, "R5", "Are you interested ______ art?", "in", [("on", "interested คู่กับ in เท่านั้น"), ("at", "at คู่กับ good (good at) ไม่ใช่ interested"), ("about", "ไม่ใช้ interested about ต้องเป็น interested in")], "interested in", "interested → in", S),
    (3, "R2", "Our office is ______ the fifth floor.", "on", [("in", "ชั้นของตึกใช้ on"), ("at", "ชั้นของตึกใช้ on ไม่ใช่ at"), ("to", "to บอกทิศทาง ไม่ได้บอกว่าอยู่ชั้นไหน")], "ชั้นของตึก → on", "floor → on", S),
    (4, "R1", "The shop opens early ______ the morning.", "in", [("at", "ช่วงของวัน (morning) ใช้ in the"), ("on", "on ใช้เมื่อมีชื่อวัน เช่น on Monday morning"), ("by", "by the morning แปลว่าภายในเช้า ผิดความหมาย")], "ช่วงของวัน → in the", "in the morning / afternoon / evening", N),
    (4, "R5", "It depends ______ the weather.", "on", [("of", "depend คู่กับ on ไม่ใช่ of"), ("in", "depend คู่กับ on ไม่ใช่ in"), ("to", "depend คู่กับ on ไม่ใช่ to")], "depend on", "depend → on", S),
    (4, "R3", "Get ______ the car. We're late!", "in", [("on", "รถยนต์ยืนในรถไม่ได้ ใช้ get in"), ("at", "at ไม่ใช้กับการขึ้นรถ"), ("to", "get to แปลว่าไปถึง ผิดความหมาย")], "ขึ้นรถยนต์ → get in", "รถเล็ก → in · รถใหญ่ → on", N),
]
Z23_M = [
    (1, "R1", "Let's meet ______ 6 p.m.", "at", [("in", "เวลาเป๊ะใช้ at"), ("on", "on ใช้กับวัน ไม่ใช่เวลาบนนาฬิกา"), ("for", "for บอกระยะเวลา ไม่ใช่เวลานัด")], "เวลาเป๊ะ → at", "นาฬิกา → at", S),
    (2, "R1", "Thai people celebrate Songkran ______ April.", "in", [("on", "เดือนเฉยๆ ใช้ in (on ใช้กับวันที่)"), ("at", "at ใช้กับเวลาเป๊ะ ไม่ใช่เดือน"), ("to", "to บอกทิศทาง ไม่ใช้บอกเวลา")], "เดือน → in", "เดือน → in", S),
    (2, "R2", "There is a picture ______ the wall.", "on", [("in", "ภาพติดบนพื้นผิวของผนัง ไม่ได้อยู่ข้างในผนัง"), ("at", "at ใช้กับจุด ไม่ใช่สิ่งที่ติดบนพื้นผิว"), ("of", "of ไม่ใช้บอกตำแหน่ง")], "ติดบนผนัง → on", "ผนัง โต๊ะ พื้น → on", S),
    (3, "R1", "The meeting is ______ Friday afternoon.", "on", [("in", "มีชื่อวันนำหน้า ต้องใช้ on แม้มีคำว่า afternoon"), ("at", "at ใช้กับเวลาเป๊ะ ไม่ใช่วัน"), ("by", "by แปลว่าภายใน ผิดความหมาย")], "มีชื่อวัน → on", "มีชื่อวันเมื่อไร → on", N),
    (3, "R4", "We moved to Bangkok ______ last year.", NP, [("in", "หน้า last ไม่ใส่บุพบท"), ("on", "หน้า last ไม่ใส่บุพบท"), ("at", "หน้า last ไม่ใส่บุพบท")], "last year ไม่มีบุพบท", "last / next / this → ไม่ใส่", S),
    (3, "R2", "My mother is ______ home today.", "at", [("in", "at home เป็นสำนวน"), ("on", "on ใช้กับพื้นผิว ไม่ใช่บ้าน"), ("to", "to ใช้กับการเดินทาง ไม่ใช้กับ be")], "อยู่บ้าน → at home", "at home / at work / at school", S),
    (3, "R5", "Please listen ______ the teacher.", "to", [("at", "listen คู่กับ to ไม่ใช่ at"), ("for", "listen คู่กับ to (wait คู่กับ for)"), ("on", "listen คู่กับ to ไม่ใช่ on")], "listen to", "listen → to", S),
    (4, "R3", "I left my bag ______ the taxi.", "in", [("on", "แท็กซี่เป็นรถเล็ก ยืนในรถไม่ได้ ใช้ in"), ("at", "at ไม่ใช้บอกว่าของอยู่ในรถ"), ("by", "by taxi ไม่มี the และแปลว่าเดินทางด้วยแท็กซี่")], "ในรถเล็ก → in", "รถเล็ก → in · รถใหญ่ → on", N),
]
Z23_SHEET = """
# Z23 เอกสารสรุป: in / on / at (เวลาและสถานที่)

## ทริคปิรามิด: ใหญ่ → เล็ก
```
        at   ← เล็กสุด / เป๊ะ (เวลานาฬิกา · จุด)
      on     ← กลาง (วัน วันที่ · พื้นผิว)
    in       ← ใหญ่สุด (เดือน ปี ฤดู · เมือง ประเทศ ข้างใน)
```

## 1. เวลา
| at | on | in |
|---|---|---|
| at 9 o'clock, at noon, **at night** | on Monday, on 5 May, on my birthday | in June, in 2026, in summer |
| | on **Friday afternoon** (มีชื่อวัน → on) | **in the** morning / afternoon / evening |

## 2. สถานที่
| at (จุด) | on (พื้นผิว) | in (ข้างใน / พื้นที่) |
|---|---|---|
| at the bus stop, at the door | on the table, on the wall | in the room, in the box |
| **at home, at work, at school** | **on the 5th floor** | in Chiang Mai, in Thailand |

## 3. ยานพาหนะ
- ยืนเดินได้ → **on** the bus / train / plane · รถเล็ก → **in** a car / taxi
- เดินทางด้วย → **by** bus (ไม่มี the)

## 4. ไม่ใส่บุพบท
next week · last year · this morning · every day · tomorrow (~~on next Monday~~)

## 5. คู่คำที่ต้องจำ
interested **in** · good **at** · afraid **of** · depend **on** · listen **to** · wait **for**
"""
Z23_V = video("Z23", "in, on, at จำด้วยปิรามิด", 7, [
    ("0:00", "0:30", "Hook", "\"on next Monday\" ผิดตรงไหน?", "ป้ายผิด"),
    ("0:30", "2:00", "เวลา (R1)", "ปิรามิด in → on → at · in the morning แต่ at night", "ปิรามิด 3 ชั้น"),
    ("2:00", "3:20", "สถานที่ (R2)", "จุด at · พื้นผิว on · ข้างใน in · at home", "แผนผังห้อง"),
    ("3:20", "4:10", "ยานพาหนะ + ไม่ใส่ (R3–R4)", "on the bus · in a car · next week ไม่ใส่", "รถเมล์ vs แท็กซี่"),
    ("4:10", "4:50", "คู่คำ (R5)", "interested in · depend on · listen to", "การ์ดคู่"),
    ("4:50", "6:20", "สาธิต 3 ข้อ", "ทำ P07, P08, P14", "ตัวจับเวลา"),
    ("6:20", "7:00", "สรุป", "\"ใหญ่ in · กลาง on · เป๊ะ at\"", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P07** *I will visit my grandparents ______ next week.* หน้า next ไม่ใส่บุพบท → (no preposition)
- **P08** *It's very quiet here ______ night.* at night เป็นสำนวน → at
- **P14** *Get ______ the car. We're late!* รถยนต์ ยืนไม่ได้ → in
""")

for lid, rules, sheet, vid, p, m, qt in (("Z21", Z21_RULES, Z21_SHEET, Z21_V, Z21_P, Z21_M, "articles"),
                                         ("Z22", Z22_RULES, Z22_SHEET, Z22_V, Z22_P, Z22_M, "countable_uncountable"),
                                         ("Z23", Z23_RULES, Z23_SHEET, Z23_V, Z23_P, Z23_M, "prepositions_time_place")):
    write(ROOT, lid, qt, sheet, vid, rules, p, m)
