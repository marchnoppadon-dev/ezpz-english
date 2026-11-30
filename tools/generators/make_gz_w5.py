"""EZPZ Grammar Zero extra lessons: Z16 gerund vs infinitive, Z17 comparison, Z18 relative clauses, Z19 reported speech.
Usage: python -X utf8 <this> <repo root>"""
import sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from gz_common import write, video, S, N, M

ROOT = sys.argv[1]

# ============================================================ Z16 gerund vs infinitive
Z16_RULES = {
    "R1": "กริยาที่ตามด้วย V-ing: enjoy, finish, mind, avoid, keep, practise, suggest, consider, stop (เลิกทำ), miss, imagine · ทริคจำ 'เอนจอยฟินิช ไมนด์อะวอยด์ คีปแพร็กทิส'",
    "R2": "กริยาที่ตามด้วย to + V1: want, need, decide, plan, hope, agree, promise, refuse, learn, expect, would like · ทริค: มักเป็นความตั้งใจ / แผน / อนาคต",
    "R3": "หลังบุพบท (in, on, at, of, about, for, without, before, after) ใช้ V-ing เสมอ: interested in learning, good at cooking, look forward to seeing",
    "R4": "V-ing เป็นประธานได้: Swimming is good exercise. · to + V1 บอกจุดประสงค์ (เพื่อ): I went to the bank to get money.",
    "R5": "stop / remember / forget ความหมายเปลี่ยน: stop smoking = เลิกสูบ · stop to smoke = หยุด (ทำอย่างอื่น) เพื่อไปสูบ · remember to lock = อย่าลืมล็อก (ยังไม่ทำ) · remember locking = จำได้ว่าล็อกแล้ว",
}
Z16_P = [
    (1, "R1", "I enjoy ______ to music.", "listening", [("to listen", "enjoy ตามด้วย V-ing"), ("listen", "enjoy ตามด้วย V-ing"), ("listened", "enjoy ตามด้วย V-ing")], "enjoy + V-ing", "enjoy → V-ing", S),
    (1, "R2", "She wants ______ a doctor.", "to become", [("becoming", "want ตามด้วย to + V1"), ("become", "ขาด to"), ("became", "ต้องเป็น to + V1")], "want + to V1", "want → to V1", S),
    (2, "R3", "He is good at ______ Thai food.", "cooking", [("cook", "หลังบุพบท at ใช้ V-ing"), ("to cook", "หลังบุพบท at ใช้ V-ing"), ("cooks", "หลังบุพบท at ใช้ V-ing")], "หลัง at → V-ing", "หลังบุพบท → V-ing เสมอ", S),
    (2, "R2", "We decided ______ a new car.", "to buy", [("buying", "decide ตามด้วย to V1"), ("buy", "ขาด to"), ("bought", "ต้องเป็น to + V1")], "decide + to V1", "ตัดสินใจ / วางแผน → to V1", S),
    (2, "R1", "Have you finished ______ the report?", "writing", [("to write", "finish ตามด้วย V-ing"), ("write", "finish ตามด้วย V-ing"), ("written", "finish ตามด้วย V-ing")], "finish + V-ing", "finish → V-ing", S),
    (2, "R4", "______ is my favourite hobby.", "Reading", [("Read", "ประธานที่เป็นกิจกรรมใช้ V-ing"), ("Reads", "*Reads* เป็นกริยาผัน ใช้เป็นประธานไม่ได้ ต้องใช้ V-ing"), ("To reading", "ไม่มีรูป *To reading* ในภาษาอังกฤษ: to ต้องตามด้วย V1")], "กิจกรรมเป็นประธาน → V-ing", "V-ing เป็นประธานได้", S),
    (3, "R4", "I went to the market ______ some fruit.", "to buy", [("for buying", "บอกจุดประสงค์ของคนใช้ to V1"), ("buying", "บอกจุดประสงค์ใช้ to V1"), ("for buy", "หลัง for ต้องใช้ V-ing และบอกจุดประสงค์ใช้ to V1")], "ไปเพื่อซื้อ → to + V1", "เพื่อ... → to V1", N),
    (3, "R1", "Would you mind ______ the window?", "opening", [("to open", "mind ตามด้วย V-ing"), ("open", "mind ตามด้วย V-ing"), ("opened", "mind ตามด้วย V-ing")], "mind + V-ing", "Would you mind + V-ing?", S),
    (3, "R3", "I'm interested in ______ Japanese.", "learning", [("learn", "หลัง in ใช้ V-ing"), ("to learn", "หลัง in ใช้ V-ing"), ("learned", "หลัง in ใช้ V-ing")], "หลังบุพบท in → V-ing", "หลังบุพบท → V-ing", S),
    (3, "R2", "They promised ______ us next week.", "to visit", [("visiting", "promise ตามด้วย to V1"), ("visit", "ขาด to"), ("visited", "ต้องเป็น to + V1")], "promise + to V1", "สัญญา → to V1", S),
    (3, "R1", "You should avoid ______ too much sugar.", "eating", [("to eat", "avoid ตามด้วย V-ing"), ("eat", "avoid ตามด้วย V-ing"), ("ate", "avoid ตามด้วย V-ing")], "avoid + V-ing", "avoid → V-ing", S),
    (4, "R5", "My father stopped ______ ten years ago. He is healthier now.", "smoking", [("to smoke", "= หยุดเพื่อไปสูบ ขัดกับ healthier"), ("smoke", "หลัง stop ไม่ใช้ V1 เปล่าๆ เลิกสูบต้องเป็น V-ing"), ("smoked", "*stopped smoked* กริยาซ้อน 2 ตัว เลิกสูบต้องเป็น V-ing")], "เลิกสูบ → stop + V-ing", "stop V-ing = เลิก · stop to V1 = หยุดเพื่อไปทำ", M),
    (4, "R3", "I'm looking forward to ______ you.", "seeing", [("see", "to ในวลีนี้เป็นบุพบท ต้องตามด้วย V-ing"), ("saw", "to ในวลีนี้เป็นบุพบท ต้องตามด้วย V-ing ไม่ใช่ V2 *saw*"), ("be seen", "ผิดความหมาย")], "look forward to + V-ing", "look forward to → V-ing (to เป็นบุพบท)", N),
    (4, "R5", "Remember ______ the door when you go out.", "to lock", [("locking", "remember V-ing = จำได้ว่าทำแล้ว ที่นี่ยังไม่ได้ทำ"), ("lock", "ขาด to"), ("locked", "remember ตามด้วย to V1 หรือ V-ing ไม่ใช่ V2 *locked*")], "อย่าลืมทำ (ยังไม่ทำ) → remember + to V1", "remember to = อย่าลืมทำ · remember V-ing = จำได้ว่าทำแล้ว", N),
]
Z16_M = [
    (1, "R1", "They enjoy ______ football on Sundays.", "playing", [("to play", "enjoy + V-ing"), ("play", "enjoy + V-ing"), ("played", "enjoy + V-ing")], "enjoy + V-ing", "enjoy → V-ing", S),
    (2, "R2", "I need ______ some money.", "to borrow", [("borrowing", "need + to V1"), ("borrow", "ขาด to"), ("borrowed", "ต้องเป็น to V1")], "need + to V1", "need → to V1", S),
    (2, "R3", "Thank you for ______ me.", "helping", [("help", "หลัง for ใช้ V-ing"), ("to help", "หลัง for ใช้ V-ing"), ("helped", "หลัง for ใช้ V-ing")], "หลังบุพบท for → V-ing", "หลังบุพบท → V-ing", S),
    (2, "R2", "She hopes ______ abroad next year.", "to study", [("studying", "hope + to V1"), ("study", "ขาด to"), ("studied", "ต้องเป็น to V1")], "hope + to V1", "hope → to V1", S),
    (3, "R1", "He kept ______ during the movie.", "talking", [("to talk", "keep + V-ing"), ("talk", "keep + V-ing"), ("talked", "keep + V-ing")], "keep + V-ing", "keep → V-ing", S),
    (3, "R4", "She saves money ______ a house.", "to buy", [("for buying a", "*for buying a a house* มี a ซ้ำ และบอกจุดประสงค์ใช้ to V1"), ("buying", "บอกจุดประสงค์ใช้ to V1"), ("buy", "ขาด to")], "เพื่อซื้อบ้าน → to V1", "เพื่อ → to V1", N),
    (3, "R3", "Wash your hands before ______.", "eating", [("eat", "หลัง before ใช้ V-ing"), ("to eat", "หลัง before ใช้ V-ing"), ("ate", "หลัง before ใช้ V-ing")], "before + V-ing", "before / after → V-ing", S),
    (4, "R5", "I remember ______ him at the party last year.", "meeting", [("to meet", "จำได้ว่าเคยเจอแล้ว ใช้ V-ing"), ("meet", "remember ไม่ตามด้วย V1 เปล่าๆ เรื่องที่เคยทำใช้ V-ing"), ("met", "*remember met* กริยาซ้อน 2 ตัว เรื่องที่เคยทำใช้ V-ing")], "จำได้ว่าเคยเจอ → remember + V-ing", "เรื่องที่ทำไปแล้ว → V-ing", N),
]
Z16_SHEET = """
# Z16 เอกสารสรุป: Gerund (V-ing) vs Infinitive (to + V1)

## ทริคหลัก: "ทำอยู่ / ทำแล้ว → ing · ตั้งใจจะทำ → to"
| ตามด้วย **V-ing** | ตามด้วย **to + V1** |
|---|---|
| enjoy, finish, mind, avoid, keep, practise, suggest, consider, miss, imagine | want, need, decide, plan, hope, agree, promise, refuse, learn, expect, would like |
| I enjoy **reading**. | I want **to read**. |

**ท่องเป็นจังหวะ:** "เอนจอย-ฟินิช-ไมนด์-อะวอยด์-คีป-แพร็กทิส" → ing

## กฎที่ไม่มีข้อยกเว้น: หลังบุพบท → V-ing
in, on, at, of, about, for, without, before, after
- interested **in learning** · good **at cooking** · thank you **for helping**
- ⚠️ look forward **to seeing** (to ตรงนี้เป็นบุพบท)

## V-ing เป็นประธาน · to V1 = เพื่อ
- **Swimming** is good exercise.
- I went to the bank **to get** money. (ไม่ใช่ *for get*)

## คำที่ความหมายเปลี่ยน
| | + V-ing | + to V1 |
|---|---|---|
| stop | stop smoking = **เลิก** | stop to smoke = หยุด**เพื่อไป**สูบ |
| remember | remember locking = **จำได้ว่าทำแล้ว** | remember to lock = **อย่าลืม**ทำ |
| forget | forget meeting = ลืมว่าเคยทำ | forget to call = ลืมทำ |
"""
Z16_V = video("Z16", "ing หรือ to? ทำแล้ว vs ตั้งใจจะทำ", 7, [
    ("0:00", "0:30", "Hook", "\"I enjoy to swim\" ผิดตรงไหน?", "ป้ายผิด"),
    ("0:30", "2:00", "กลุ่ม V-ing (R1)", "ท่อง เอนจอย-ฟินิช-ไมนด์-อะวอยด์-คีป-แพร็กทิส", "การ์ดคำ"),
    ("2:00", "3:00", "กลุ่ม to V1 (R2)", "ความตั้งใจ แผน อนาคต", "ลูกศรไปข้างหน้า"),
    ("3:00", "4:00", "หลังบุพบท + ประธาน + เพื่อ (R3–R4)", "good at cooking · Swimming is ... · to get money", "ป้ายกฎ"),
    ("4:00", "5:00", "stop / remember (R5)", "เลิก vs หยุดเพื่อ · จำได้ว่าทำ vs อย่าลืม", "ตาราง 2 ฝั่ง"),
    ("5:00", "6:30", "สาธิต 3 ข้อ", "ทำ P03, P12, P13", "ตัวจับเวลา"),
    ("6:30", "7:00", "สรุป", "\"ทำแล้ว / ทำอยู่ → ing · ตั้งใจ → to · หลังบุพบท → ing\"", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P03** *He is good at ______ Thai food.* หลังบุพบท at → V-ing → cooking
- **P12** *My father stopped ______ ten years ago. He is healthier now.* สุขภาพดีขึ้น = เลิกสูบ → stop + V-ing → smoking
- **P13** *I'm looking forward to ______ you.* to ในวลีนี้เป็นบุพบท → V-ing → seeing
""")

# ============================================================ Z17 comparison
Z17_RULES = {
    "R1": "คำสั้น (1 พยางค์ / 2 พยางค์ลงท้าย y): -er than / the -est (tall → taller → the tallest · happy → happier → the happiest)",
    "R2": "คำยาว (2 พยางค์ขึ้นไป): more ... than / the most ... (expensive → more expensive → the most expensive) · ห้ามใช้ more กับ -er ซ้อนกัน (more cheaper ✗)",
    "R3": "คำพิเศษ: good-better-best · bad-worse-worst · far-farther/further-farthest · many/much-more-most · little-less-least",
    "R4": "เท่ากัน: as + adj + as (as tall as) · ไม่เท่า: not as/so + adj + as",
    "R5": "ขั้นสูงสุดใช้ the เสมอ + ขอบเขต in / of (the best in the class, the tallest of all) · เติมตัวสะกด: big → bigger (สระสั้น + พยัญชนะ เบิ้ล), large → larger",
}
Z17_P = [
    (1, "R1", "My brother is ______ than me.", "taller", [("more tall", "คำสั้นใช้ -er"), ("tallest", "มี than ใช้ขั้นกว่า"), ("the tallest", "มี than ใช้ขั้นกว่า")], "คำสั้น + than → -er", "than → ขั้นกว่า -er / more", S),
    (1, "R2", "This bag is ______ than that one.", "more expensive", [("expensiver", "คำยาวใช้ more"), ("most expensive", "มี than ใช้ขั้นกว่า"), ("the expensive", "*the expensive* ไม่ใช่ขั้นกว่า มี than ต้องใช้ more expensive")], "คำยาว + than → more", "คำยาว → more", S),
    (2, "R3", "Today's weather is ______ than yesterday's.", "better", [("gooder", "good เป็นคำพิเศษ"), ("more good", "good เป็นคำพิเศษ"), ("best", "มี than ใช้ขั้นกว่า")], "good → better", "good-better-best", S),
    (2, "R5", "Mount Everest is ______ mountain in the world.", "the highest", [("higher", "in the world → ขั้นสูงสุด"), ("the most high", "คำสั้นใช้ -est"), ("highest than", "ขั้นสูงสุดต้องมี the และไม่ใช้คู่กับ than")], "in the world → the + -est", "in the world / of all → the -est", S),
    (2, "R4", "My phone is as ______ as yours.", "good", [("better", "as ... as ใช้คำปกติ"), ("best", "as ... as ใช้คำปกติ"), ("well than", "as ... as ไม่ใช้ than และหลัง is ใช้ adjective (good)")], "as + adj ปกติ + as", "as ... as → คำปกติ ไม่เติมอะไร", S),
    (2, "R1", "Chiang Rai is ______ than Bangkok in December.", "colder", [("more cold", "คำสั้นใช้ -er"), ("coldest", "มี than ใช้ขั้นกว่า"), ("cold", "ต้องเป็นขั้นกว่า")], "cold → colder", "คำสั้น → -er", S),
    (3, "R2", "This is ______ book I have ever read.", "the most interesting", [("the interestingest", "คำยาวใช้ the most"), ("more interesting", "ever read → ขั้นสูงสุด"), ("most interesting than", "ขั้นสูงสุดต้องมี the และไม่ใช้คู่กับ than")], "the + most + คำยาว", "I have ever ... → ขั้นสูงสุด", N),
    (3, "R3", "His English is ______ than mine. He makes many mistakes.", "worse", [("badder", "bad เป็นคำพิเศษ"), ("more bad", "bad เป็นคำพิเศษ"), ("better", "ผิดเยอะ = แย่กว่า")], "bad → worse", "bad-worse-worst", M),
    (3, "R5", "Your room is ______ than mine.", "bigger", [("biger", "สระสั้น + พยัญชนะ ต้องเบิ้ล g"), ("more big", "คำสั้นใช้ -er"), ("biggest", "มี than ใช้ขั้นกว่า")], "big → bigger", "สระสั้น + พยัญชนะ → เบิ้ล", S),
    (3, "R1", "She is ______ person in our office.", "the happiest", [("the happyest", "y → iest"), ("happier", "in our office → ขั้นสูงสุด"), ("the most happy", "happy ใช้ -iest")], "happy → the happiest", "y → ier / iest", N),
    (3, "R4", "This test is not as difficult ______ the last one.", "as", [("than", "not as ... as คู่กับ as"), ("so", "ผิดตำแหน่ง"), ("like", "not as ... as ต้องปิดด้วย as ไม่ใช่ like")], "not as ... as", "as ... as คู่กันเสมอ", S),
    (4, "R2", "Trains are ______ than buses.", "more comfortable", [("comfortabler", "คำยาวใช้ more"), ("more comfortabler", "ห้ามซ้อน more กับ -er"), ("most comfortable", "มี than ใช้ขั้นกว่า")], "คำยาว → more", "ห้าม more + -er ซ้อน", S),
    (4, "R3", "I have ______ free time this year than last year.", "less", [("littler", "little เป็นคำพิเศษ"), ("fewer", "time นับไม่ได้ ใช้ less"), ("least", "มี than ใช้ขั้นกว่า")], "little → less (นับไม่ได้)", "นับไม่ได้ → less · นับได้ → fewer", N),
    (4, "R5", "This is the cheapest restaurant ______ the city.", "in", [("of", "สถานที่ใช้ in"), ("than", "ขั้นสูงสุดไม่ใช้ than"), ("at", "ขอบเขตเมืองใช้ in")], "the -est + in + สถานที่", "สถานที่ → in · กลุ่ม → of", N),
]
Z17_M = [
    (1, "R1", "An elephant is ______ than a horse.", "bigger", [("more big", "คำสั้นใช้ -er"), ("biggest", "มี than"), ("big", "ต้องเป็นขั้นกว่า")], "big → bigger", "-er than", S),
    (2, "R2", "Gold is ______ than silver.", "more valuable", [("valuabler", "คำยาวใช้ more"), ("most valuable", "มี than"), ("the valuable", "*the valuable* ไม่ใช่ขั้นกว่า มี than ต้องใช้ more valuable")], "คำยาว → more", "more ... than", S),
    (2, "R3", "This is the ______ day of my life!", "best", [("goodest", "good เป็นคำพิเศษ"), ("better", "the ... of my life → ขั้นสูงสุด"), ("most good", "good เป็นคำพิเศษ")], "good → best", "good-better-best", S),
    (2, "R4", "Ken is as old ______ Tom.", "as", [("than", "as ... as"), ("like", "as ... as ต้องปิดด้วย as ไม่ใช่ like"), ("so", "as ต้องคู่กับ as: *as old so* ไม่มีในภาษาอังกฤษ")], "as ... as", "as คู่ as", S),
    (3, "R5", "She is the youngest ______ the four sisters.", "of", [("in", "กลุ่มคนใช้ of"), ("than", "ขั้นสูงสุดไม่ใช้ than"), ("at", "ขั้นสูงสุด + กลุ่มคน (the four sisters) ใช้ of ไม่ใช่ at")], "the -est + of + กลุ่ม", "กลุ่ม → of", N),
    (3, "R1", "Today is ______ than yesterday.", "hotter", [("hoter", "ต้องเบิ้ล t"), ("more hot", "คำสั้นใช้ -er"), ("hottest", "มี than")], "hot → hotter", "เบิ้ลตัวท้าย", S),
    (3, "R3", "The traffic is getting ______ every year.", "worse", [("badder", "bad เป็นคำพิเศษ"), ("more bad", "bad เป็นคำพิเศษ"), ("worst", "ขั้นกว่า (getting) ใช้ worse")], "bad → worse", "bad-worse-worst", N),
    (4, "R2", "This is ______ hotel in town.", "the most popular", [("the popularest", "คำยาวใช้ most"), ("more popular", "in town → ขั้นสูงสุด"), ("most popular than", "ขั้นสูงสุดต้องมี the และไม่ใช้คู่กับ than")], "the most + คำยาว", "the most", N),
]
Z17_SHEET = """
# Z17 เอกสารสรุป: การเปรียบเทียบ

| | ขั้นกว่า (กว่า) | ขั้นสูงสุด (ที่สุด) |
|---|---|---|
| คำสั้น (1 พยางค์ / ลงท้าย y) | tall**er** than | **the** tall**est** |
| คำยาว (2 พยางค์ขึ้นไป) | **more** expensive than | **the most** expensive |

## ทริค: นับพยางค์
- 1 พยางค์ → **-er / -est** (cold, tall, cheap)
- ลงท้าย y → **-ier / -iest** (happy → happier, easy → easiest)
- 2 พยางค์ขึ้นไป → **more / most** (modern, famous, comfortable)
- ❌ ห้ามซ้อน: *more cheaper*

## การเติมตัวสะกด
| แบบ | ตัวอย่าง |
|---|---|
| ลงท้าย e | large → larg**er** |
| สระสั้น + พยัญชนะ | big → bi**gg**er, hot → ho**tt**est |
| พยัญชนะ + y | happy → happ**ier** |

## คำพิเศษ (ต้องจำ)
| ปกติ | กว่า | ที่สุด |
|---|---|---|
| good | better | best |
| bad | worse | worst |
| far | farther / further | farthest / furthest |
| many / much | more | most |
| little | less | least |

## เท่ากัน / ไม่เท่า
- as + คำปกติ + as: Ken is **as tall as** Tom.
- not as ... as: This test is **not as difficult as** the last one.

## ขั้นสูงสุด: the + ... + in (สถานที่) / of (กลุ่ม)
the best **in** the class · the youngest **of** the four sisters
"""
Z17_V = video("Z17", "-er หรือ more? นับพยางค์ก็รู้", 6, [
    ("0:00", "0:30", "Hook", "\"more cheaper\" ผิดตรงไหน?", "ป้ายผิด"),
    ("0:30", "2:00", "นับพยางค์ (R1–R2)", "สั้น → -er/-est · ยาว → more/most · ห้ามซ้อน", "ปรบมือนับพยางค์"),
    ("2:00", "3:00", "คำพิเศษ (R3)", "good better best · bad worse worst · little less least", "ตาราง"),
    ("3:00", "3:50", "as ... as + the ... in/of (R4–R5)", "เท่ากัน ไม่เท่า และขอบเขตของที่สุด", "ตาชั่ง"),
    ("3:50", "5:20", "สาธิต 3 ข้อ", "ทำ P04, P07, P13", "ตัวจับเวลา"),
    ("5:20", "6:00", "สรุป", "\"than → กว่า · the ... in/of → ที่สุด · as ... as → เท่า\"", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P04** *Mount Everest is ______ mountain in the world.* in the world → ขั้นสูงสุด + คำสั้น → the highest
- **P07** *This is ______ book I have ever read.* I have ever read → ที่สุด + interesting คำยาว → the most interesting
- **P13** *I have ______ free time this year than last year.* time นับไม่ได้ + little → less
""")

# ============================================================ Z18 relative clauses
Z18_RULES = {
    "R1": "who = คน · which = สิ่งของ / สัตว์ · that = ใช้ได้ทั้งคนและสิ่งของ (ในประโยคที่ไม่มี comma)",
    "R2": "whose = ของ (คน/สิ่งของ) + คำนาม: the man whose car was stolen · where = สถานที่: the hotel where we stayed · when = เวลา: the day when we met",
    "R3": "ละ who / which / that ได้เมื่อตามด้วยประธานใหม่ (เป็นกรรม): The book (that) I bought is good. · ละไม่ได้เมื่อตามด้วยกริยา: The man who lives here ...",
    "R4": "มี comma (ข้อมูลเสริม) ห้ามใช้ that: My mother, who is a nurse, ... · Bangkok, which is the capital, ...",
    "R5": "กริยาใน relative clause ผันตามคำนามที่มันขยาย: the students who are ... · the girl who lives ... · ห้ามใส่ประธานซ้ำ: the man who he lives ✗",
}
Z18_P = [
    (1, "R1", "The woman ______ works in the bank is my aunt.", "who", [("which", "which ใช้กับสิ่งของ"), ("where", "where ใช้กับสถานที่"), ("whose", "whose ต้องตามด้วยคำนาม")], "คน → who", "คน → who", S),
    (1, "R1", "I lost the watch ______ my father gave me.", "which", [("who", "who ใช้กับคน"), ("where", "watch ไม่ใช่สถานที่"), ("whose", "whose ต้องตามด้วยคำนาม")], "สิ่งของ → which", "ของ → which", S),
    (2, "R2", "This is the restaurant ______ we had our first date.", "where", [("which", "หลังช่องว่างมีประโยคครบ (we had our first date) ต้องใช้ where"), ("who", "ร้านอาหารไม่ใช่คน"), ("whose", "ต้องตามด้วยคำนาม")], "สถานที่ + ประโยคครบ → where", "สถานที่ + ประโยคครบ → where", N),
    (2, "R2", "I know a girl ______ father is a pilot.", "whose", [("who", "ตามด้วยคำนาม father = ของเธอ ใช้ whose"), ("which", "ใช้กับสิ่งของ"), ("where", "ไม่ใช่สถานที่")], "ของใคร + คำนาม → whose", "ช่องว่าง + คำนาม (father) → whose", S),
    (2, "R1", "The dog ______ lives next door barks all night.", "that", [("who", "who ใช้กับคน"), ("where", "dog ไม่ใช่สถานที่"), ("whose", "ต้องตามด้วยคำนาม")], "สัตว์ → which / that", "สัตว์ / ของ → which / that", S),
    (2, "R5", "The people who ______ next to us are very friendly.", "live", [("lives", "the people พหูพจน์"), ("living are", "*who living are* เรียงผิด ต้องเป็น who + กริยาผัน (live)"), ("they live", "ห้ามใส่ประธานซ้ำ")], "กริยาผันตาม the people (พหูพจน์)", "กริยาผันตามคำนามหน้า who", N),
    (3, "R3", "The film ______ we watched last night was boring.", "that", [("where", "film ไม่ใช่สถานที่"), ("who", "film ไม่ใช่คน"), ("whose", "ไม่ได้ตามด้วยคำนามที่เป็นของ")], "ของ → that (ละได้เพราะตามด้วย we)", "ตามด้วยประธานใหม่ → ละได้", S),
    (3, "R4", "My sister, ______ lives in Japan, is visiting us.", "who", [("that", "มี comma ห้ามใช้ that"), ("which", "sister เป็นคน"), ("where", "sister ไม่ใช่สถานที่")], "มี comma + คน → who", "มี comma → ห้าม that", N),
    (3, "R5", "The man ______ lives upstairs is a chef.", "who", [("who he", "ห้ามใส่ประธานซ้ำ"), ("which", "ใช้กับสิ่งของ"), ("whose", "ต้องตามด้วยคำนาม")], "who + กริยา (ไม่ใส่ he ซ้ำ)", "who แทนประธานแล้ว ห้ามใส่ he ซ้ำ", N),
    (3, "R2", "Do you remember the day ______ we first met?", "when", [("where", "day เป็นเวลา ไม่ใช่สถานที่"), ("which", "หลังช่องว่างมีประโยคครบ"), ("who", "day ไม่ใช่คน")], "เวลา + ประโยคครบ → when", "เวลา → when · สถานที่ → where", N),
    (4, "R4", "Chiang Mai, ______ is in the north, is famous for its temples.", "which", [("that", "มี comma ห้ามใช้ that"), ("where", "หลังช่องว่างไม่มีประธาน (is ...) ต้องใช้ which"), ("who", "เมืองไม่ใช่คน")], "มี comma + สิ่ง/สถานที่ + กริยาตาม → which", "สถานที่ + กริยาตาม → which (ไม่ใช่ where)", N),
    (4, "R3", "The man you met yesterday ______ my boss.", "is", [("who is", "ประโยคหลักต้องมีกริยา ไม่ใช่ who"), ("which is", "man เป็นคน ใช้ which ไม่ได้ และประโยคหลักยังขาดกริยา"), ("he is", "ใส่ประธานซ้ำ")], "The man (who) you met yesterday + is → ละ who ไปแล้ว", "หาประโยคหลัก: The man ... is my boss", N),
    (4, "R2", "That's the company ______ products are sold all over Asia.", "whose", [("which", "ตามด้วยคำนาม products = ของบริษัท"), ("where", "ไม่ได้บอกสถานที่"), ("that", "ต้องการความหมาย 'ของ'")], "ของบริษัท + คำนาม → whose", "whose ใช้กับสิ่งของได้ด้วย", N),
    (4, "R5", "The book which ______ on the table belongs to Anna.", "is", [("are", "the book เอกพจน์"), ("it is", "ห้ามใส่ประธานซ้ำ"), ("be", "ต้องผัน")], "กริยาผันตาม the book", "ผันตามคำนามหน้า which", S),
]
Z18_M = [
    (1, "R1", "The boy ______ is singing is my son.", "who", [("which", "boy เป็นคน"), ("where", "ไม่ใช่สถานที่"), ("whose", "ต้องตามด้วยคำนาม")], "คน → who", "คน → who", S),
    (2, "R1", "I like the dress ______ you are wearing.", "which", [("who", "ชุดไม่ใช่คน"), ("where", "ไม่ใช่สถานที่"), ("whose", "ไม่ได้ตามด้วยคำนาม")], "ของ → which", "ของ → which", S),
    (2, "R2", "This is the school ______ I studied as a child.", "where", [("which", "ตามด้วยประโยคครบ"), ("who", "ไม่ใช่คน"), ("whose", "ต้องตามด้วยคำนาม")], "สถานที่ + ประโยคครบ → where", "where", N),
    (2, "R2", "He is the student ______ essay won the prize.", "whose", [("who", "ตามด้วยคำนาม essay"), ("which", "ใช้กับสิ่งของ"), ("where", "ไม่ใช่สถานที่")], "ของ + คำนาม → whose", "whose + คำนาม", S),
    (3, "R4", "My car, ______ is ten years old, still runs well.", "which", [("that", "มี comma ห้าม that"), ("who", "รถไม่ใช่คน"), ("where", "ตามด้วยกริยา")], "comma + ของ → which", "comma → ห้าม that", N),
    (3, "R5", "The children who ______ in the park are my nephews.", "are playing", [("is playing", "children พหูพจน์"), ("they are playing", "ใส่ประธานซ้ำ"), ("plays", "children เป็นพหูพจน์ ใช้ *plays* (เติม s) ไม่ได้")], "ผันตาม the children", "ผันตามคำนามหน้า who", N),
    (3, "R3", "The cake ______ she made was delicious.", "that", [("who", "เค้กไม่ใช่คน"), ("where", "ไม่ใช่สถานที่"), ("whose", "ไม่ได้ตามด้วยคำนาม")], "ของ → that / which (ละได้)", "ตามด้วยประธานใหม่ → ละได้", S),
    (4, "R2", "Bangkok is the city ______ I was born.", "where", [("which", "ตามด้วยประโยคครบ"), ("that", "ต้องการ where เพราะประโยคหลังครบ"), ("who", "ไม่ใช่คน")], "สถานที่ + ประโยคครบ → where", "where", N),
]
Z18_SHEET = """
# Z18 เอกสารสรุป: Relative clause (ประโยคขยายคำนาม)

**คือ:** ประโยคเล็กที่อธิบายคำนามข้างหน้า แปลว่า "ที่ / ซึ่ง"
*The woman **who works in the bank** is my aunt.* = ผู้หญิง**ที่ทำงานในธนาคาร**คือป้าของฉัน

## เลือกคำเชื่อม
| คำนามข้างหน้า | ใช้ | ตัวอย่าง |
|---|---|---|
| คน | **who** / that | the man **who** lives here |
| สิ่งของ / สัตว์ | **which** / that | the watch **which** he gave me |
| ของใคร + คำนาม | **whose** | the girl **whose** father is a pilot |
| สถานที่ + ประโยคครบ | **where** | the hotel **where** we stayed |
| เวลา + ประโยคครบ | **when** | the day **when** we met |

## ทริค 1: ดูคำที่ตามหลังช่องว่าง
- ตาม**กริยา** → who / which / that (The man **who lives** ...)
- ตาม**คำนาม** ที่เป็น "ของ" → whose (... **whose father** ...)
- ตาม**ประโยคครบ** + สถานที่ / เวลา → where / when (... **where we stayed**)

## ทริค 2: ละได้ไหม
- ตามด้วย**ประธานใหม่** → ละได้: The film (that) **we** watched was boring.
- ตามด้วย**กริยา** → ละไม่ได้: The man **who** lives here ...

## ทริค 3: มี comma ห้ามใช้ that
My sister, **who** lives in Japan, ... ✓ · *My sister, that lives ...* ✗

## จุดที่คนไทยพลาดบ่อย
- *The man who **he** lives here* ✗ → who แทนประธานแล้ว ห้ามใส่ he ซ้ำ
- กริยาผันตามคำนามหน้า who: the people who **live** · the girl who **lives**
"""
Z18_V = video("Z18", "who which whose where: ดูคำที่ตามหลัง", 7, [
    ("0:00", "0:30", "Hook", "\"ผู้หญิงที่ทำงานในธนาคาร\" ภาษาอังกฤษใช้คำว่า \"ที่\" ตัวไหน?", "ลูกศรขยายคำนาม"),
    ("0:30", "2:00", "who which that (R1)", "คน / สิ่งของ / ทั้งคู่", "ไอคอนคน ของ"),
    ("2:00", "3:00", "whose where when (R2)", "ของใคร + คำนาม · สถานที่/เวลา + ประโยคครบ", "ตาราง"),
    ("3:00", "4:20", "ละได้ไหม + comma (R3–R4)", "ตามด้วยประธานใหม่ละได้ · มี comma ห้าม that", "กรรไกร"),
    ("4:20", "5:00", "ห้ามประธานซ้ำ (R5)", "who he lives ✗", "ป้ายห้าม"),
    ("5:00", "6:30", "สาธิต 3 ข้อ", "ทำ P03, P04, P11", "ตัวจับเวลา"),
    ("6:30", "7:00", "สรุป", "\"ดูคำหลังช่องว่าง: กริยา / คำนาม / ประโยคครบ\"", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P03** *This is the restaurant ______ we had our first date.* หลังช่องว่างเป็นประโยคครบ (we had ...) + สถานที่ → where
- **P04** *I know a girl ______ father is a pilot.* หลังช่องว่างเป็นคำนาม father = พ่อของเธอ → whose
- **P11** *Chiang Mai, ______ is in the north, ...* หลังช่องว่างเป็นกริยา is (ไม่มีประธาน) + มี comma → which (ไม่ใช่ where, ไม่ใช่ that)
""")

# ============================================================ Z19 reported speech
Z19_RULES = {
    "R1": "ทริคถอย tense 1 ขั้น เมื่อกริยาเล่าเป็นอดีต (said / told): am/is → was · are → were · V1 → V2 · V2 → had V3 · have V3 → had V3 · will → would · can → could · may → might · must → had to",
    "R2": "say vs tell: say (that) + ประโยค · tell + คน + (that) ประโยค (He told me that ... ✓ · He said me ✗ · He told that ✗)",
    "R3": "เปลี่ยนคำบอกเวลา/สถานที่: now → then · today → that day · tomorrow → the next day · yesterday → the day before · here → there · this → that",
    "R4": "คำถามรายงาน: asked + if / whether (คำถาม Yes/No) หรือ Wh- + ประโยคบอกเล่า (ไม่สลับ ไม่มี do): She asked where I lived. (ไม่ใช่ where did I live)",
    "R5": "คำสั่ง / ขอร้อง: told / asked + คน + to V1 · ปฏิเสธ: not to V1 (She told me not to be late.) · เปลี่ยนสรรพนามตามผู้เล่า: I → he/she, my → his/her",
}
Z19_P = [
    (2, "R1", "\"I am tired.\" → She said that she ______ tired.", "was", [("is", "said เป็นอดีต ต้องถอย is → was"), ("were", "she ใช้ was"), ("has been", "ถอย am → was")], "am → was", "said → ถอย tense 1 ขั้น", S),
    (2, "R2", "He ______ me that he was busy.", "told", [("said", "say ไม่ตามด้วยคน (me)"), ("spoke", "ผิดความหมาย"), ("talked", "talk ต้องใช้ to และไม่ใช้กับ that")], "tell + คน + that", "มีคนตาม (me) → told", S),
    (2, "R1", "\"I will call you.\" → He said he ______ call me.", "would", [("will", "said → ถอย will → would"), ("can", "ผิดความหมาย"), ("did", "ถอย will → would")], "will → would", "will → would", S),
    (2, "R2", "She ______ that she liked the gift.", "said", [("told", "tell ต้องตามด้วยคน"), ("asked", "ไม่ใช่คำถาม"), ("spoke", "ผิดความหมาย")], "say + that (ไม่มีคน)", "ไม่มีคนตาม → said", S),
    (3, "R1", "\"I live in Chiang Mai.\" → Nok said she ______ in Chiang Mai.", "lived", [("lives", "ถอย V1 → V2"), ("had lived", "ถอยแค่ 1 ขั้น V1 → V2"), ("is living", "ถอย tense: live (V1) ต้องเป็น V2 lived ไม่ใช่ *is living*")], "live → lived", "V1 → V2", S),
    (3, "R1", "\"I saw the movie.\" → He said he ______ the movie.", "had seen", [("saw", "ถอย V2 → had V3"), ("has seen", "ถอย V2 → had V3"), ("sees", "ผิดทิศ")], "saw → had seen", "V2 → had V3", N),
    (3, "R4", "She asked me where I ______.", "worked", [("did work", "คำถามรายงานไม่มี did"), ("do work", "ไม่มี do และต้องถอย tense"), ("worked I", "ไม่สลับตำแหน่ง")], "asked + where + ประโยคบอกเล่า + ถอย tense", "คำถามรายงาน → ประโยคบอกเล่า (ไม่มี do)", N),
    (3, "R4", "\"Are you hungry?\" → He asked me ______ I was hungry.", "if", [("that", "คำถาม Yes/No ใช้ if"), ("what", "ไม่ใช่คำถาม Wh-"), ("do", "*asked me do I was* ผิด: คำถาม Yes/No ใช้ if เชื่อม")], "คำถาม Yes/No → asked if", "Yes/No → if / whether", S),
    (3, "R5", "The teacher told us ______ quiet.", "to be", [("be", "told + คน + to V1"), ("being", "told + คน + to V1"), ("that be", "told + คน + to V1 ไม่ใช่ *that be*")], "คำสั่ง → told + คน + to V1", "คำสั่ง → to V1", S),
    (3, "R3", "\"I'll do it tomorrow.\" → She said she would do it ______.", "the next day", [("tomorrow", "ต้องเปลี่ยนเป็น the next day"), ("yesterday", "ผิดความหมาย"), ("the day before", "ผิดทิศ")], "tomorrow → the next day", "tomorrow → the next day", N),
    (4, "R1", "\"I can swim.\" → He said he ______ swim.", "could", [("can", "ถอย can → could"), ("would", "ผิดความหมาย"), ("was", "*was swim* ผิด: was ไม่ตามด้วย V1 ต้องถอย can → could")], "can → could", "can → could", S),
    (4, "R5", "My mother told me ______ late.", "not to be", [("don't be", "คำสั่งที่เล่าต่อไม่ใช้ don't: ต้องเป็น told + คน + not to V1"), ("to not being", "หลัง to ใช้ V1 ไม่ใช่ V-ing และ not วางหน้า to: not to be"), ("not be", "ขาด to")], "ปฏิเสธคำสั่ง → not to V1", "ห้าม → not to V1", N),
    (4, "R1", "\"I have finished.\" → She said she ______ finished.", "had", [("has", "ถอย have → had"), ("have", "ถอย have → had"), ("did", "*did finished* ผิด: หลัง did ต้องใช้ V1 และ have finished ต้องถอยเป็น had finished")], "have V3 → had V3", "have → had", S),
    (5, "R4", "\"What time does the shop open?\" → He asked what time the shop ______.", "opened", [("did open", "คำถามรายงานไม่มี did"), ("does open", "ไม่มี does และต้องถอย"), ("opens did", "*opens did* เรียงผิด: ถอย opens → opened และไม่มี did")], "ประโยคบอกเล่า + ถอย opens → opened", "ไม่สลับ ไม่ใช้ do + ถอย tense", N),
]
Z19_M = [
    (2, "R1", "\"We are ready.\" → They said they ______ ready.", "were", [("are", "ถอย are → were"), ("was", "they ใช้ were"), ("have been", "ถอย are → were")], "are → were", "ถอย 1 ขั้น", S),
    (2, "R2", "Ken ______ us a funny story.", "told", [("said", "say ไม่ตามด้วยคน"), ("spoke", "ผิดความหมาย"), ("talked", "talk ไม่ตามด้วยคน (us) ตรงๆ เล่าเรื่องให้ใครฟังใช้ tell")], "tell + คน", "มีคน → tell", S),
    (2, "R1", "\"I want a coffee.\" → She said she ______ a coffee.", "wanted", [("wants", "ถอย V1 → V2"), ("had wanted", "ถอยแค่ 1 ขั้น"), ("want", "ต้องถอย")], "want → wanted", "V1 → V2", S),
    (3, "R4", "He asked me ______ I spoke English.", "if", [("that", "คำถาม Yes/No ใช้ if"), ("what", "ไม่ใช่ Wh-"), ("do", "*asked me do I spoke* ผิด: คำถาม Yes/No ใช้ if เชื่อม")], "Yes/No → if", "asked if", S),
    (3, "R5", "The doctor told him ______ more water.", "to drink", [("drink", "ขาด to"), ("drinking", "told + คน + to V1 ไม่ใช่ V-ing"), ("drinks", "told + คน + to V1 ไม่ใช่ *drinks*")], "told + คน + to V1", "คำแนะนำ/คำสั่ง → to V1", S),
    (3, "R1", "\"I bought a car.\" → He said he ______ a car.", "had bought", [("bought", "ถอย V2 → had V3"), ("has bought", "ถอยเป็น had"), ("buys", "ผิดทิศ")], "V2 → had V3", "V2 → had V3", N),
    (3, "R3", "\"I'm busy now.\" → She said she was busy ______.", "then", [("now", "เปลี่ยน now → then"), ("today", "ผิดความหมาย"), ("tomorrow", "ผิดความหมาย")], "now → then", "now → then", N),
    (4, "R4", "She asked me where I ______ the night before.", "had been", [("was I", "ไม่สลับตำแหน่ง"), ("did go", "ไม่มี did"), ("have been", "ต้องถอยเป็น had")], "ประโยคบอกเล่า + ถอย tense", "คำถามรายงาน = บอกเล่า + ถอย", N),
]
Z19_SHEET = """
# Z19 เอกสารสรุป: Reported speech (เล่าว่าใครพูดอะไร)

**หลัก:** ถ้ากริยาเล่าเป็นอดีต (said, told, asked) → ถอย tense ของสิ่งที่เขาพูด **1 ขั้น**

## ทริค: ถอยหลัง 1 ขั้น (ใช้ตาราง 12 Tense จาก Z04)
| เขาพูดว่า | เล่าต่อว่า |
|---|---|
| am / is | was |
| are | were |
| V1 (live) | V2 (lived) |
| V2 (saw) | had V3 (had seen) |
| have / has V3 | had V3 |
| am/is/are + V-ing | was/were + V-ing |
| will | would |
| can | could |
| may | might |
| must | had to |

## say vs tell
| say | tell |
|---|---|
| said **(that)** ... | told **+ คน** + (that) ... |
| She said she was tired. | She told **me** she was tired. |
| ❌ *She said me* | ❌ *She told that* |

## คำบอกเวลา/สถานที่ที่ต้องเปลี่ยน
now → then · today → that day · tomorrow → the next day · yesterday → the day before · here → there · this → that

## คำถามรายงาน: กลายเป็นประโยคบอกเล่า
- Yes/No: "Are you hungry?" → He asked **if** I **was** hungry.
- Wh-: "Where do you work?" → She asked **where I worked**. (ไม่สลับ ไม่มี do)

## คำสั่ง / ขอร้อง: to V1
- "Be quiet." → The teacher told us **to be** quiet.
- "Don't be late." → She told me **not to be** late.

## อย่าลืมเปลี่ยนสรรพนาม
"I like **my** job." → He said **he** liked **his** job.
"""
Z19_V = video("Z19", "เล่าต่อ = ถอย tense 1 ขั้น", 7, [
    ("0:00", "0:30", "Hook", "เพื่อนพูดว่า \"I am tired\" เล่าต่อว่า She said she ... ?", "ฟองคำพูด"),
    ("0:30", "2:00", "ถอย 1 ขั้น (R1)", "ไล่ตาราง is → was, will → would, V2 → had V3", "ลูกศรถอยบนตาราง 3×4"),
    ("2:00", "2:50", "say vs tell (R2)", "tell + คน", "ป้าย 2 ฝั่ง"),
    ("2:50", "3:30", "คำบอกเวลา (R3)", "now → then, tomorrow → the next day", "ตาราง"),
    ("3:30", "4:40", "คำถาม + คำสั่ง (R4–R5)", "asked if / where + บอกเล่า · told + to V1", "ลูกศรไม่สลับ"),
    ("4:40", "6:20", "สาธิต 3 ข้อ", "ทำ P02, P06, P07", "ตัวจับเวลา"),
    ("6:20", "7:00", "สรุป", "\"said → ถอย 1 ขั้น · มีคน → told · คำถาม → บอกเล่า\"", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P02** *He ______ me that he was busy.* มีคน (me) ตามหลัง → told
- **P06** *"I saw the movie." → He said he ______ the movie.* ถอย V2 → had V3 → had seen
- **P07** *She asked me where I ______.* คำถามรายงานเป็นประโยคบอกเล่า ไม่มี did + ถอย tense → worked
""")

for lid, rules, sheet, vid, p, m, qt in (("Z16", Z16_RULES, Z16_SHEET, Z16_V, Z16_P, Z16_M, "gerund_infinitive"),
                                         ("Z17", Z17_RULES, Z17_SHEET, Z17_V, Z17_P, Z17_M, "comparison"),
                                         ("Z18", Z18_RULES, Z18_SHEET, Z18_V, Z18_P, Z18_M, "relative_clauses"),
                                         ("Z19", Z19_RULES, Z19_SHEET, Z19_V, Z19_P, Z19_M, "reported_speech")):
    write(ROOT, lid, qt, sheet, vid, rules, p, m)
