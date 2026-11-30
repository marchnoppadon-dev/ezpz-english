"""UNI-ENG U09 (A-Level text completion), U10 (paragraph organisation), U11 (ads, reviews, news). Usage: python -I -X utf8 <this> <repo root>"""
import sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from uni2 import Builder, write

ROOT = sys.argv[1]
S, N, M, ST = "solve", "narrow", "meaning", "strategy"
MINI = "timed: {}, 8 items, 8 min 0 s total (1 min per item); pass 6/8"

# ============================================================ U09
U09_RULES = {
    "R1": "relative: who (คน) · which/that (สิ่งของ) · whose + คำนาม · where + ประโยคครบ · หลังจุลภาคใช้ which/who ไม่ใช้ that",
    "R2": "passive ทุกเวลา: was/were + V3 · has/have been + V3 · will be + V3 · are no longer + V3",
    "R3": "participle และ V-ing: คำนาม + V-ing (กำลังทำ / ทำอยู่) · คำนาม + V3 (ถูกทำ) · V-ing เป็นประธาน · คน + -ed (รู้สึก)",
    "R4": "เปรียบเทียบ: more + adj + than / -er than · much + ขั้นกว่า · the most / -est",
    "R5": "สรรพนาม: them / themselves / their ดูว่าหมายถึงใคร และประธานกับกรรมเป็นคนเดียวกันไหม",
    "R6": "ชนิดของคำ: ขยายกริยา → คำวิเศษณ์ (-ly)",
}
b9 = Builder("UNI-U09", "writing", lambda r, k: "text_completion")
PW1 = ("The Mekong River, [1] flows through six countries, is one of the longest rivers in Asia. Millions of people [2] along its banks depend on it for food and transport. "
       "In recent years, the river [3] by dams and climate change. Water levels have become [4] to predict than before, and some fish species [5] in large numbers. "
       "Fishermen [6] families have fished the river for generations say their catches are smaller than ever. Scientists believe that [7] the river will require cooperation between all six countries.")
PW2 = ("Last month, a new science museum [8] by the governor in Chiang Rai. The building, [9] was designed by a local architect, uses solar panels to produce most of its electricity. "
       "Visitors are [10] by its interactive exhibits, which let them build simple robots and test their own experiments. The most popular room is the Space Zone, [11] children can see "
       "a model of a space station. The museum is [12] than the old one, so it can welcome up to 2,000 visitors a day. Schools in the province [13] free entry on weekdays. "
       "The director hopes the museum will help young people see [14] as future scientists.")
U09_P = [
 ("PW1", "article", "", PW1, [
  ("R1", 3, 1, "which", ["who", "where", "whose"], "The Mekong River เป็นสิ่งของ อยู่หลังจุลภาค และหลังช่องเป็นกริยา flows จึงใช้ which", ["ใช้กับคน", "ต้องตามด้วยประโยคครบ", "ต้องตามด้วยคำนาม"], "สิ่งของ + , ___ + กริยา → which", S),
  ("R3", 4, 2, "living", ["lived", "live", "are living"], "people living along its banks = ผู้คนที่อาศัยอยู่ (ย่อมาจาก who live) กริยาแท้คือ depend", ["V3 แปลว่าถูกกระทำ ความหมายผิด", "จะมีกริยาแท้ 2 ตัวในประโยค", "จะมีกริยาแท้ 2 ตัวในประโยค"], "ประโยคมีกริยาแท้แล้ว (depend) → ช่องขยายคำนามด้วย V-ing (ทำเอง) หรือ V3 (ถูกทำ)", S),
  ("R2", 4, 3, "has been affected", ["has affected", "affects", "affecting"], "in recent years + แม่น้ำถูกกระทบ (by dams) → has been + V3", ["active ความหมายผิด", "active และไม่เข้ากับ in recent years", "V-ing เป็นกริยาแท้ไม่ได้"], "in recent years + by → has been + V3", S),
  ("R4", 4, 4, "more difficult", ["difficult", "most difficult", "difficulty"], "มี than จึงใช้ขั้นกว่า more difficult", ["ไม่ใช่ขั้นกว่า ใช้กับ than ไม่ได้", "ขั้นสุด ใช้กับ than ไม่ได้", "คำนาม"], "เห็น than → ขั้นกว่า", S),
  ("R2", 5, 5, "are no longer seen", ["no longer see", "are no longer seeing", "has no longer seen"], "ปลาไม่ถูกพบเห็นแล้ว (ปลาเป็นผู้ถูกเห็น) → are no longer seen", ["active ปลาเป็นผู้เห็น ความหมายผิด", "active ความหมายผิด", "ผิดรูป (species พหูพจน์ใช้ has ไม่ได้)"], "หลังช่องไม่มีกรรม + ประธานถูกกระทำ → be + V3", S),
  ("R1", 5, 6, "whose", ["who", "which", "whom"], "หลังช่องเป็นคำนาม families (ครอบครัวของชาวประมง)", ["ต้องตามด้วยกริยา", "ใช้กับสิ่งของ", "ต้องตามด้วยประธาน + กริยา"], "หลังช่องเป็นคำนามทันที → whose", S),
  ("R3", 5, 7, "protecting", ["protect", "protected", "to protecting"], "ช่องเป็นประธานของ will require ใช้ V-ing เป็นคำนาม", ["V1 เป็นประธานไม่ได้", "V3 ไม่ใช่ประธาน", "ผิดไวยากรณ์"], "ช่องเป็นประธานของประโยค (that ___ the river will require) → V-ing", S)]),
 ("PW2", "article", "", PW2, [
  ("R2", 3, 8, "was opened", ["opens", "has opened", "opening"], "พิพิธภัณฑ์ถูกเปิด (by the governor) และ Last month เป็นอดีต", ["active และปัจจุบัน", "active และใช้กับ last month ไม่ได้", "V-ing เป็นกริยาแท้ไม่ได้"], "by + ผู้ทำ + Last month → was + V3", S),
  ("R1", 3, 9, "which", ["who", "where", "what"], "The building เป็นสิ่งของ อยู่หลังจุลภาค ตามด้วยกริยา was", ["ใช้กับคน", "ต้องตามด้วยประโยคครบ", "ไม่ใช้ขยายคำนามข้างหน้า"], "สิ่งของ + , ___ + กริยา → which", S),
  ("R3", 4, 10, "impressed", ["impressing", "impress", "impression"], "คนรู้สึกประทับใจ ใช้ -ed (Visitors are impressed by...)", ["-ing ใช้กับสิ่งที่ทำให้รู้สึก", "หลัง are ต้องเป็น V3 หรือคำคุณศัพท์", "คำนาม"], "คนรู้สึก → -ed · สิ่งที่ทำให้รู้สึก → -ing", S),
  ("R1", 4, 11, "where", ["which", "whose", "when"], "the Space Zone เป็นสถานที่ และหลังช่องเป็นประโยคครบ (children can see a model)", ["ประโยคหลังครบแล้ว ใช้ which ไม่ได้", "ต้องตามด้วยคำนามที่เป็นของคำหน้า", "ใช้กับเวลา"], "สถานที่ + ประโยคครบ → where", S),
  ("R4", 4, 12, "much larger", ["largest", "much large", "the largest"], "มี than จึงใช้ขั้นกว่า และ much ขยายขั้นกว่าได้", ["ขั้นสุด", "much ต้องตามด้วยขั้นกว่า", "ขั้นสุด ใช้กับ than ไม่ได้"], "than → ขั้นกว่า (much + -er)", S),
  ("R2", 5, 13, "are offered", ["offer", "are offering", "offers"], "โรงเรียนได้รับ (ถูกเสนอ) การเข้าชมฟรี ใช้ passive", ["active โรงเรียนเป็นผู้เสนอ ความหมายผิด", "active ความหมายผิด", "active และเอกพจน์"], "ประธานเป็นผู้ได้รับ → be + V3 (are offered free entry)", S),
  ("R5", 5, 14, "themselves", ["them", "their", "theirs"], "young people see ___ = มองตัวเอง ประธานกับกรรมเป็นคนเดียวกัน", ["หมายถึงคนอื่น", "ต้องตามด้วยคำนาม", "ของพวกเขา ไม่ใช่กรรม"], "ประธานกับกรรมเป็นคนเดียวกัน → -self / -selves", S)]),
]
PW3 = ("Plastic bottles [1] every day in Thailand could fill hundreds of swimming pools. A group of students from Songkhla, [2] were worried about this problem, decided to act. "
       "They designed a machine [3] can turn used bottles into thread for clothing. The idea [4] at a national innovation fair last year, where it won first prize. "
       "The students say the hardest part was finding a way to clean the bottles [5]. After many failed tests, they found that hot water was [6] than chemicals. "
       "Several clothing companies have since contacted [7] to discuss the idea. The students hope their machine [8] in factories within three years.")
U09_M = [
 ("PW3", "article", "", PW3, [
  ("R3", 4, 1, "thrown away", ["throwing away", "throw away", "throws away"], "ขวดถูกทิ้ง ใช้ V3 ขยายคำนาม (bottles thrown away = ขวดที่ถูกทิ้ง)", ["ขวดทิ้งเองไม่ได้", "จะมีกริยาแท้ 2 ตัว", "จะมีกริยาแท้ 2 ตัวและเอกพจน์"], "คำนาม + ___ + กริยาแท้ (could fill) → V3 ถ้าถูกทำ", S),
  ("R1", 3, 2, "who", ["which", "whose", "where"], "students เป็นคน ตามด้วยกริยา were", ["ใช้กับสิ่งของ", "ต้องตามด้วยคำนาม", "ใช้กับสถานที่"], "คน + , ___ + กริยา → who", S),
  ("R1", 3, 3, "that", ["who", "where", "what"], "a machine เป็นสิ่งของ ไม่มีจุลภาค ใช้ that หรือ which", ["ใช้กับคน", "ต้องตามด้วยประโยคครบ", "ไม่ใช้ขยายคำนามข้างหน้า"], "สิ่งของ + ___ + กริยา (ไม่มีจุลภาค) → that / which", S),
  ("R2", 4, 4, "was presented", ["presented", "presents", "has presented"], "ไอเดียถูกนำเสนอ และ last year เป็นอดีต", ["active ไอเดียนำเสนอเองไม่ได้", "active ปัจจุบัน", "active และใช้กับ last year ไม่ได้"], "ประธานถูกกระทำ + last year → was + V3", S),
  ("R6", 4, 5, "properly", ["proper", "property", "more proper"], "ขยายกริยา clean ใช้คำวิเศษณ์ properly", ["คำคุณศัพท์", "คำนาม (ทรัพย์สิน)", "คำคุณศัพท์ขั้นกว่า"], "กริยา + กรรม + ___ → -ly", S),
  ("R4", 4, 6, "more effective", ["most effective", "effective", "effectively"], "มี than จึงใช้ขั้นกว่า", ["ขั้นสุด", "ไม่ใช่ขั้นกว่า", "คำวิเศษณ์"], "was ___ than → more + คำคุณศัพท์", S),
  ("R5", 5, 7, "them", ["they", "their", "themselves"], "บริษัทติดต่อนักเรียน (กรรม) จึงใช้ them", ["ใช้เป็นประธาน", "ต้องตามด้วยคำนาม", "ใช้เมื่อประธานกับกรรมเป็นคนเดียวกัน"], "หลังกริยา (contacted) → กรรม them", S),
  ("R2", 5, 8, "will be used", ["will use", "is using", "uses"], "เครื่องจะถูกใช้ในโรงงาน และ within three years เป็นอนาคต", ["active เครื่องใช้เองไม่ได้", "active และปัจจุบัน", "active และปัจจุบัน"], "อนาคต + ถูกใช้ → will be + V3", S)]),
]

# ============================================================ U10 paragraph organisation
U10_RULES = {
    "O1": "ประโยคแรก: บอกหัวข้อกว้าง ไม่มีคำโยงไปข้างหน้า (this, they, these, however, then, also)",
    "O2": "คำโยงอ้างถึงสิ่งก่อนหน้า: this / these / such / it / they / the + คำที่เคยพูดถึง → ต้องมาหลังประโยคที่มีสิ่งนั้น",
    "O3": "คำบอกลำดับ: First → Then / After that → Finally · Before / During / By the end of",
    "O4": "คำเชื่อม: However / Unfortunately ตามหลังเรื่องที่ขัดกัน · As a result ตามหลังสาเหตุ · For example ตามหลังประโยคหลัก",
    "O5": "ประโยคท้าย: ทางแก้ ข้อสรุป หรือผลสุดท้าย (To avoid this, By the end of the day, Despite this)",
}
b10 = Builder("UNI-U10", "writing", lambda r, k: "paragraph_organisation")


def para(gid, sents, disp, first_notes, orders, key_first, key_order, lvl, tricks):
    """sents: correct order a,b,c,d · disp: letters in display order, e.g. "cadb" = (1) is c ...
    orders: [(letters, note_with_{x}_placeholders)] three wrong orders"""
    num = {ch: i + 1 for i, ch in enumerate(disp)}
    body = "\n".join(f"({i + 1}) {sents['abcd'.index(ch)]}" for i, ch in enumerate(disp))
    fmt = lambda t: t.format(**{k: v for k, v in num.items()})
    seq = lambda letters: "-".join(str(num[c]) for c in letters)
    first = f"({num['a']})"
    others = [ch for ch in "bcd"]
    # first-sentence question: options are (1)-(4) in order, so the key is fixed by the display
    wrong_first = [f"({num[c]})" for c in others]
    wn_first = [fmt(first_notes[c]) for c in others]
    # keep (1)..(4) order: Builder places wrongs in order around the key, so sort wrongs by number
    pairs = sorted(zip(wrong_first, wn_first))
    assert "ABCD"[num["a"] - 1] == key_first, (gid, key_first, num["a"])
    q1 = ("O1", lvl, "Which sentence should come first?", first, [p[0] for p in pairs],
          f"({num['a']}) บอกหัวข้อกว้างและไม่มีคำที่อ้างถึงสิ่งก่อนหน้า จึงขึ้นต้นได้", [p[1] for p in pairs], tricks[0], N, key_first)
    q2 = ("O2", lvl + 1, "Which is the best order of the sentences?", seq("abcd"), [seq(o[0]) for o in orders],
          "ลำดับที่ถูกคือ " + " → ".join(f"({num[c]})" for c in "abcd") + " ทุกประโยคต่อจากประโยคก่อนหน้าด้วยคำโยงหรือลำดับเวลา",
          [fmt(o[1]) for o in orders], tricks[1], N, key_order)
    return (gid, "paragraph", "", body, [q1, q2])


T_FIRST = "ประโยคแรกไม่มีคำโยงไปข้างหน้า ตัดทุกประโยคที่ขึ้นต้นด้วย However / This / Then / They / the + คำที่ยังไม่เคยพูดถึง"
T_ORDER = "หาประโยคแรกก่อน แล้วต่อด้วยคู่ที่ชัดที่สุด (this → สิ่งที่ถูกอ้างถึง, First → Then → Finally) ตัดตัวเลือกที่ขัดกับคู่นั้น"
U10_P = [
 para("PA1", ["Many teenagers use their phones in bed every night.", "However, the blue light from screens can make it harder to fall asleep.",
              "As a result, they often feel tired at school the next day.", "To avoid this, doctors suggest turning off phones an hour before bed."], "cadb",
      {"b": "However ต้องตามหลังประโยคที่ขัดกัน", "c": "As a result ต้องตามหลังสาเหตุ", "d": "To avoid this อ้างถึงปัญหาที่ต้องบอกก่อน"},
      [("acbd", "As a result ({c}) มาก่อนบอกสาเหตุ ({b}) ผลจึงไม่มีเหตุ"), ("bacd", "However ({b}) ขึ้นต้นย่อหน้าไม่ได้"), ("abdc", "To avoid this ({d}) ต้องมาหลังผลเสียทั้งหมด ({c})")],
      "B", "A", 3, (T_FIRST, T_ORDER)),
 para("PA2", ["First, boil water and add two spoons of Thai tea leaves.", "After five minutes, strain the tea to remove the leaves.",
              "Then add sugar and condensed milk while the tea is still hot.", "Finally, pour the tea over ice and top it with fresh milk."], "dbac",
      {"b": "After five minutes ต้องมีขั้นตอนก่อนหน้า", "c": "Then ต้องตามหลังขั้นตอนอื่น", "d": "Finally เป็นขั้นตอนสุดท้าย"},
      [("acbd", "Then ... while the tea is still hot ({c}) ต้องหลังการกรองใบชา ({b}) ที่บอกว่าผ่านไปห้านาที"), ("abdc", "Finally ({d}) ต้องอยู่ท้ายสุด"), ("bacd", "After five minutes ({b}) ขึ้นต้นไม่ได้")],
      "C", "A", 2, ("ย่อหน้าบอกขั้นตอน → ประโยคแรกคือ First", "ย่อหน้าขั้นตอน: เรียงตาม First → After / Then → Finally")),
 para("PA3", ["Last summer, twenty students from our school joined a volunteer trip to a village in Nan.", "Before leaving, they collected books and school supplies to donate.",
              "During the trip, they painted classrooms and taught English games.", "The children enjoyed the games so much that they asked the volunteers to come back."], "cdba",
      {"b": "they อ้างถึงคนที่ยังไม่ได้แนะนำ", "c": "During the trip อ้างถึงทริปที่ต้องบอกก่อน", "d": "the games อ้างถึงเกมที่ต้องพูดถึงก่อน"},
      [("acbd", "During ({c}) มาก่อน Before leaving ({b}) ผิดลำดับเวลา"), ("abdc", "the games ใน ({d}) ต้องมาหลัง ({c}) ที่พูดถึงเกม"), ("cabd", "During the trip ({c}) ขึ้นต้นไม่ได้")],
      "D", "A", 3, (T_FIRST, "ลำดับเวลา: Last summer → Before leaving → During the trip → ผลลัพธ์")),
 para("PA4", ["Our school library has more than 10,000 books.", "However, students often could not find the books they needed.",
              "To solve this problem, two students created an app that shows where each book is.", "Since the app was launched, the number of books borrowed has doubled."], "bdac",
      {"b": "However ต้องตามหลังประโยคที่ขัดกัน", "c": "this problem อ้างถึงปัญหาก่อนหน้า", "d": "the app อ้างถึงแอปที่ต้องแนะนำก่อน"},
      [("acbd", "this problem ใน ({c}) ต้องมาหลังปัญหาใน ({b})"), ("abdc", "the app ใน ({d}) ต้องมาหลังการสร้างแอปใน ({c})"), ("bacd", "However ({b}) ขึ้นต้นไม่ได้")],
      "C", "A", 3, (T_FIRST, "รูปแบบ ปัญหา → ทางแก้ → ผล: ข้อมูล → However (ปัญหา) → To solve this → Since ... (ผล)")),
 para("PA5", ["Coral reefs are home to about a quarter of all sea life.", "Unfortunately, rising sea temperatures are causing many reefs to turn white and die.",
              "This process, called coral bleaching, has damaged reefs in the Andaman Sea.", "Scientists are now growing young corals in tanks to replace the ones that have died."], "dcab",
      {"b": "Unfortunately ต้องตามหลังเรื่องดีที่เปลี่ยนเป็นปัญหา", "c": "This process อ้างถึงกระบวนการก่อนหน้า", "d": "the ones that have died ต้องมีการตายก่อน"},
      [("acbd", "This process ({c}) ต้องมาหลัง ({b}) ที่อธิบายกระบวนการ"), ("abdc", "ทางแก้ ({d}) ควรอยู่ท้าย หลังความเสียหายใน ({c})"), ("dabc", "ประโยคทางแก้ ({d}) ขึ้นต้นไม่ได้")],
      "C", "B", 4, (T_FIRST, "This process / This problem → ต้องตามหลังประโยคที่อธิบายสิ่งนั้นทันที")),
 para("PA6", ["Many university students in Thailand have part-time jobs.", "Some work in cafés, while others teach younger students.",
              "These jobs help them earn money and learn skills such as time management.", "However, students should make sure that work does not affect their studies."], "cbda",
      {"b": "Some ... others อ้างถึงกลุ่มที่ต้องแนะนำก่อน", "c": "These jobs อ้างถึงงานก่อนหน้า", "d": "However ต้องตามหลังประโยคที่ขัดกัน"},
      [("acbd", "These jobs ({c}) ต้องมาหลังตัวอย่างงานใน ({b})"), ("adbc", "However ({d}) เป็นข้อควรระวังท้ายย่อหน้า ต้องมาหลังข้อดีใน ({c})"), ("bacd", "Some ({b}) ขึ้นต้นไม่ได้")],
      "D", "B", 4, (T_FIRST, "These + คำนาม → ต้องตามหลังประโยคที่ยกตัวอย่างสิ่งนั้น")),
 para("PA7", ["In many Asian cities, traffic jams waste millions of hours every year.", "One simple solution is to encourage people to ride bicycles.",
              "For this to work, however, cities need safe bike lanes and parking areas.", "In Chiang Mai, for example, a new bike lane has already increased the number of cyclists."], "bdca",
      {"b": "One simple solution ต้องมีปัญหาก่อน", "c": "For this to work อ้างถึงทางแก้ก่อนหน้า", "d": "for example ต้องตามหลังประโยคหลัก"},
      [("abdc", "for example ({d}) เป็นตัวอย่างของเลนจักรยานใน ({c}) จึงต้องมาหลัง"), ("acbd", "this ใน ({c}) ต้องมาหลังทางแก้ใน ({b})"), ("bacd", "ประโยคทางแก้ ({b}) ขึ้นต้นไม่ได้")],
      "D", "B", 4, (T_FIRST, "for example → ต้องตามหลังประโยคที่มันยกตัวอย่าง")),
]
U10_M = [
 para("MA1", ["Every year, our school holds a robot competition.", "Teams have three months to design and build their robots.",
              "On the day of the competition, the robots must complete a set of tasks.", "The team whose robot finishes fastest wins a trip to a science camp."], "dcab",
      {"b": "Teams อ้างถึงการแข่งขันที่ต้องแนะนำก่อน", "c": "the competition อ้างถึงการแข่งขันที่ต้องแนะนำก่อน", "d": "ผู้ชนะต้องมาหลังการแข่ง"},
      [("acbd", "วันแข่ง ({c}) ต้องหลังช่วงเตรียมสามเดือน ({b})"), ("abdc", "ผู้ชนะ ({d}) ต้องอยู่หลังการแข่ง ({c})"), ("bacd", "Teams ({b}) ขึ้นต้นไม่ได้")],
      "C", "A", 3, (T_FIRST, "ลำดับเวลา: แนะนำ → เตรียม → วันแข่ง → ผลลัพธ์")),
 para("MA2", ["Durian is often called the king of fruits in Thailand.", "Its strong smell, however, is not popular with everyone.",
              "In fact, many hotels and airlines do not allow it inside.", "Despite this, millions of tourists try durian every year."], "cadb",
      {"b": "Its และ however อ้างถึงสิ่งก่อนหน้า", "c": "In fact ขยายประโยคก่อนหน้า", "d": "Despite this อ้างถึงข้อเสียก่อนหน้า"},
      [("acbd", "In fact ({c}) ขยายเรื่องกลิ่น จึงต้องหลัง ({b})"), ("abdc", "Despite this ({d}) ต้องหลังข้อห้ามใน ({c})"), ("bacd", "({b}) ขึ้นต้นไม่ได้")],
      "B", "B", 4, (T_FIRST, "In fact = ขยายความประโยคก่อน · Despite this = ขัดกับประโยคก่อน")),
 para("MA3", ["Online shopping has become very popular among Thai teenagers.", "However, the clothes they receive sometimes do not fit.",
              "In that case, most shops allow customers to return items within seven days.", "To do this, customers must keep the original package and receipt."], "bdca",
      {"b": "However ต้องตามหลังประโยคที่ขัดกัน", "c": "In that case อ้างถึงสถานการณ์ก่อนหน้า", "d": "To do this อ้างถึงการคืนสินค้าก่อนหน้า"},
      [("acbd", "In that case ({c}) ต้องหลังปัญหาใน ({b})"), ("abdc", "To do this ({d}) อ้างถึงการคืนใน ({c}) จึงต้องมาหลัง"), ("bacd", "However ({b}) ขึ้นต้นไม่ได้")],
      "D", "C", 4, (T_FIRST, "In that case / To do this → อ้างถึงประโยคก่อนหน้าทันที")),
 para("MA4", ["My first day at university was both exciting and confusing.", "In the morning, I got lost twice trying to find my classroom.",
              "Luckily, a senior student saw me and showed me the way.", "By the end of the day, I had made three new friends."], "acdb",
      {"b": "In the morning ขยายวันที่ต้องแนะนำก่อน", "c": "Luckily ต้องตามหลังปัญหา", "d": "By the end of the day อยู่ท้าย"},
      [("acbd", "Luckily ({c}) ต้องหลังปัญหาหลงทางใน ({b})"), ("abdc", "By the end of the day ({d}) ต้องอยู่ท้ายสุด"), ("bacd", "({b}) ขึ้นต้นไม่ได้")],
      "A", "D", 3, (T_FIRST, "เล่าเรื่อง: ภาพรวม → เช้า (ปัญหา) → Luckily (ทางออก) → By the end of the day")),
]

# ============================================================ U11 ads, reviews, news
U11_RULES = {
    "A1": "โฆษณา: หาสิ่งที่ขาย ราคา เงื่อนไข และข้อยกเว้น (not included, cannot be combined, conditions apply)",
    "A2": "รีวิว: ทัศนคติผู้เขียน ชอบ-ไม่ชอบ หรือผสม (but, unfortunately) ดูดาวและประโยคสรุป",
    "A3": "ข่าว: พาดหัว + ย่อหน้าแรกตอบ ใคร ทำอะไร ที่ไหน เมื่อไร ย่อหน้าท้ายมักเป็นสิ่งที่จะเกิดต่อ",
    "A4": "ตัวเลข: อ่านหน่วยให้ครบ บางข้อต้องคำนวณ (ส่วนลด % ราคาเดิม ส่วนต่าง)",
    "A5": "อนุมานและคำในบริบท: ต้องมีประโยครองรับ ใส่ตัวเลือกแทนคำในประโยค",
}
QT11 = {"A1": "detail", "A2": "attitude", "A3": "main_idea_purpose", "A4": "detail_number", "A5": "inference"}
b11 = Builder("UNI-U11", "reading", lambda r, k: QT11[r])
AD1 = ("FITLIFE GYM – STUDENT SPECIAL\n\nGet fit for the new semester! Students aged 15–22 can join FitLife Gym for only 499 baht a month – that's 40% off our regular price.\n"
       "• Open 6 a.m.–10 p.m. every day\n• Free group classes: yoga, boxing and dance\n• Personal trainer sessions: 300 baht per hour (not included)\n\n"
       "Sign up before 31 May and get your first month free! A valid student ID card is required. The offer cannot be combined with other promotions. "
       "Members who cancel within the first three months must pay a 500-baht fee.\n\nVisit us at Central Plaza, 3rd floor, or sign up online.")
RV1 = ("Review: Noodle House on Nimman Road ★★★☆☆\n\nI visited Noodle House last Friday after reading many good comments online. The restaurant is small but beautifully decorated, "
       "and the staff were friendly. I ordered the famous boat noodles, which were rich and full of flavour – definitely the best I have had in Chiang Mai.\n\n"
       "Unfortunately, the rest of the experience was disappointing. We waited almost 40 minutes for our food, and the drinks arrived after we had finished eating. "
       "The prices are also quite high: 120 baht for a small bowl is twice what you pay at most noodle shops.\n\n"
       "Would I go back? Maybe, but only on a weekday when it is less busy. If you love boat noodles and do not mind waiting, it is worth a try.\n– Kanya P.")
NW1 = ("Students' App Cuts Food Waste in School Canteen\n\nNAKHON PATHOM – A mobile app created by three Grade 12 students has helped reduce food waste in their school canteen "
       "by about 30 percent, the school announced on Monday.\n\nThe app, called PlateWise, lets students order their lunch the day before, so canteen staff know how much food "
       "to prepare. Before the app, the canteen threw away around 50 kilograms of food every day.\n\nThe students developed the app as part of a computer science project. "
       "Their teacher said he was surprised by how quickly other students started using it. \"More than 800 students now use it every day,\" he said.\n\n"
       "The provincial education office plans to test the app in ten more schools next semester.")
U11_P = [
 ("AD1", "advertisement", "", AD1, [
  ("A1", 3, "What is being advertised?", "A discounted gym membership for students", ["A new shopping mall", "Free personal training for everyone", "A job as a yoga teacher"],
   "โฆษณาสมาชิกยิมราคาพิเศษสำหรับนักเรียน", ["ห้างเป็นแค่ที่ตั้ง", "เทรนเนอร์ส่วนตัวต้องจ่ายเพิ่ม", "ไม่ได้รับสมัครงาน"], "หัวโฆษณา + ประโยคแรกบอกสิ่งที่ขาย", ST),
  ("A4", 5, "What is the regular monthly price, approximately?", "About 830 baht", ["499 baht", "300 baht", "500 baht"],
   "499 บาทคือราคาที่ลด 40% แล้ว = 60% ของราคาเดิม ราคาเดิมจึงประมาณ 499 ÷ 0.6 ≈ 830 บาท", ["ราคาหลังลดแล้ว", "ค่าเทรนเนอร์ต่อชั่วโมง", "ค่ายกเลิกสมาชิก"],
   "40% off = จ่าย 60% ของราคาเดิม ตัวเลขในโฆษณาที่ไม่ได้ตอบคำถามคือตัวลวง (300, 500)", ST),
  ("A1", 4, "What is NOT included in the membership?", "Personal trainer sessions", ["Group yoga classes", "Using the gym at 7 a.m.", "Dance classes"],
   "Personal trainer sessions: 300 baht per hour (not included)", ["รวมในคลาสกลุ่มฟรี", "ยิมเปิด 6 โมงเช้า", "รวมในคลาสกลุ่มฟรี"], "ข้อ NOT included: หาคำ not included / extra ในโฆษณา", N),
  ("A1", 3, "What must a student do to get the first month free?", "Sign up before 31 May", ["Join a dance class", "Pay a 500-baht fee", "Bring a friend"],
   "Sign up before 31 May and get your first month free!", ["ไม่ใช่เงื่อนไข", "เป็นค่ายกเลิก", "ไม่ได้พูดถึง"], "scan หา free แล้วอ่านทั้งประโยค เงื่อนไขอยู่ประโยคเดียวกัน", ST),
  ("A5", 4, "What will happen if a member cancels after two months?", "They will have to pay a fee.", ["They will get their money back.", "They will get a free month.", "Nothing will happen."],
   "ยกเลิกภายใน 3 เดือนแรกต้องเสีย 500 บาท สองเดือนอยู่ในช่วงนั้น", ["ไม่มีหลักฐาน", "เดือนฟรีเป็นโปรโมชันตอนสมัคร", "ขัดกับเงื่อนไข"], "โยงตัวเลขในคำถาม (2 เดือน) กับเงื่อนไข (ภายใน 3 เดือน)", ST)]),
 ("RV1", "review", "", RV1, [
  ("A2", 4, "What is the writer's overall opinion of the restaurant?", "Mixed: the food was great, but the service was slow.", ["Completely positive", "Completely negative", "She has not decided because she did not eat there."],
   "ชมก๋วยเตี๋ยวว่าดีที่สุด แต่บ่นว่ารอนานและแพง และให้ 3 ดาว", ["ย่อหน้า 2 บ่นหลายเรื่อง", "ชมอาหารและพนักงาน", "เธอไปกินแล้ว"], "รีวิว: ดูดาว (3/5) และคำ Unfortunately / but → ความเห็นผสม", ST),
  ("A2", 3, "What did the writer like most?", "The boat noodles", ["The prices", "The speed of service", "The drinks"],
   "definitely the best I have had in Chiang Mai", ["บ่นว่าแพง", "บ่นว่ารอนาน", "เครื่องดื่มมาช้า"], "หาคำชมที่แรงที่สุด (the best)", ST),
  ("A5", 4, "In paragraph 2, the word \"disappointing\" is closest in meaning to", "not as good as expected", ["very exciting", "too expensive", "surprisingly good"],
   "หลังคำนี้ผู้เขียนบ่นเรื่องรอนานและแพง แปลว่าไม่ดีอย่างที่หวัง", ["ความหมายตรงข้าม", "เป็นเรื่องหนึ่งที่บ่น ไม่ใช่ความหมายของคำ", "ความหมายตรงข้าม"], "Unfortunately + ___ → คำลบ ประโยคถัดไปอธิบายว่าแย่อย่างไร", M),
  ("A5", 5, "Why would the writer go back only on a weekday?", "She thinks it will be less crowded then.", ["The prices are lower on weekdays.", "It is closed on weekends.", "Her friends work on weekends."],
   "only on a weekday when it is less busy", ["ไม่ได้พูดถึงราคาวันธรรมดา", "เธอไปวันศุกร์ และไม่ได้บอกว่าปิดวันหยุด", "ไม่ได้พูดถึงเพื่อน"], "scan หา weekday อ่านทั้งประโยค เหตุผลอยู่หลัง when", ST),
  ("A4", 4, "According to the writer, how much does a small bowl cost at most noodle shops?", "About 60 baht", ["120 baht", "240 baht", "40 baht"],
   "120 baht ... is twice what you pay at most noodle shops = ที่อื่นประมาณ 60 บาท", ["ราคาที่ร้านนี้", "คิดกลับด้าน", "40 คือนาทีที่รอ"], "twice = สองเท่า ราคาที่อื่นจึงเป็นครึ่งหนึ่ง ระวังตัวเลข 40 ที่เป็นเวลา", ST)]),
 ("NW1", "news", "", NW1, [
  ("A3", 3, "What is the news mainly about?", "A student-made app that reduces food waste", ["A new canteen in Nakhon Pathom", "A computer science competition", "Problems with school lunches"],
   "พาดหัวและย่อหน้าแรก: แอปของนักเรียนลดขยะอาหาร 30%", ["ไม่ใช่โรงอาหารใหม่", "เป็นโครงงาน ไม่ใช่การแข่งขัน", "ไม่ได้พูดถึงปัญหาอาหาร"], "ข่าว: พาดหัว + ย่อหน้าแรก = ใจความหลัก", ST),
  ("A1", 3, "How does the app reduce food waste?", "By letting students order lunch in advance", ["By selling leftover food", "By giving away free lunches", "By making the meals smaller"],
   "lets students order their lunch the day before, so canteen staff know how much food to prepare", ["ไม่ได้พูดถึง", "ไม่ได้พูดถึง", "ไม่ได้พูดถึง"], "คำถาม How → หา so (เพื่อให้) ในย่อหน้าที่อธิบายแอป", ST),
  ("A4", 3, "About how much food did the canteen throw away each day before the app?", "50 kilograms", ["30 kilograms", "800 kilograms", "10 kilograms"],
   "Before the app, the canteen threw away around 50 kilograms of food every day", ["30 คือเปอร์เซ็นต์ที่ลดได้", "800 คือจำนวนผู้ใช้", "10 คือจำนวนโรงเรียนที่จะทดลอง"], "ข่าวมีตัวเลขหลายตัว อ่านหน่วยให้ตรงคำถาม (kilograms)", ST),
  ("A5", 4, "What can be inferred about the app's future?", "It may soon be used in other schools.", ["It will be sold to restaurants.", "It will stop being used.", "It will replace the canteen staff."],
   "สำนักงานการศึกษาจะทดลองในอีก 10 โรงเรียนเทอมหน้า", ["ไม่มีหลักฐาน", "ขัดกับที่จะขยาย", "ไม่มีหลักฐาน"], "ย่อหน้าท้ายของข่าวมักบอกสิ่งที่จะเกิดต่อ", ST)]),
]
AD2 = ("SUMMER ENGLISH CAMP – HUA HIN\n\nSpend 5 days by the sea improving your English! Our camp for students aged 12–17 includes daily lessons with native-speaker teachers, "
       "beach games and a talent show on the last night.\n\nPrice: 9,900 baht (includes accommodation, meals and transport from Bangkok)\n"
       "Early bird: Book before 15 March and pay only 8,500 baht.\nBring a friend: Both of you get 500 baht off.\n\nNote: Travel insurance is not included. Places are limited to 40 students.")
NW2 = ("Rain Brings Relief to Drought-Hit Farmers\n\nKHON KAEN – Heavy rain over the weekend has brought relief to thousands of rice farmers in the northeast, who have been "
       "facing the worst drought in ten years.\n\nThe Meteorological Department said more than 120 millimetres of rain fell in some areas between Saturday and Sunday. "
       "Water levels in local reservoirs, which had dropped below 20 percent, rose to about 35 percent.\n\nHowever, officials warned that the rain is not enough to end the drought. "
       "\"Farmers should still be careful with water until the rainy season fully begins,\" said a provincial irrigation officer. Farmers have been asked to delay planting rice "
       "for at least two more weeks.")
U11_M = [
 ("AD2", "advertisement", "", AD2, [
  ("A1", 3, "What is the main purpose of the advertisement?", "To attract students to an English camp", ["To sell hotel rooms in Hua Hin", "To find English teachers", "To advertise travel insurance"],
   "หัวโฆษณาและประโยคแรกชวนนักเรียนมาค่ายภาษาอังกฤษ", ["ที่พักเป็นส่วนหนึ่งของค่าย", "ไม่ได้รับสมัครครู", "ประกันไม่รวมในราคา"], "หัวโฆษณา + ประโยคชวน (Spend 5 days...) = สิ่งที่ขาย", ST),
  ("A1", 3, "What is included in the price?", "Accommodation, meals and transport", ["Travel insurance", "Spending money", "Flights to Hua Hin"],
   "includes accommodation, meals and transport from Bangkok", ["Travel insurance is not included", "ไม่ได้พูดถึง", "เดินทางจากกรุงเทพฯ ไม่ได้บอกว่าบิน"], "scan หา includes แล้วระวัง not included ที่อยู่ท้ายโฆษณา", ST),
  ("A4", 4, "How much does a student save by booking before 15 March?", "1,400 baht", ["500 baht", "8,500 baht", "9,900 baht"],
   "9,900 − 8,500 = 1,400 บาท", ["ส่วนลดชวนเพื่อน", "ราคาหลังลด ไม่ใช่เงินที่ประหยัด", "ราคาเต็ม"], "ข้อ save = ส่วนต่างระหว่างสองราคา ต้องลบ ไม่ใช่ตัวเลขที่เห็นในโฆษณาตรง ๆ", ST),
  ("A1", 4, "What is NOT mentioned about the camp?", "The name of the hotel", ["The age of the students", "The number of places", "The activity on the last night"],
   "โฆษณาบอกอายุ (12–17) จำนวนที่นั่ง (40) และกิจกรรมคืนสุดท้าย (talent show) แต่ไม่ได้บอกชื่อโรงแรม", ["มีในโฆษณา", "มีในโฆษณา", "มีในโฆษณา"], "ข้อ NOT: หาทีละตัว เจอแล้วตัด", N)]),
 ("NW2", "news", "", NW2, [
  ("A5", 4, "In the headline, the word \"relief\" most likely means", "a feeling that a problem has become less serious", ["a type of heavy rain", "a government payment", "a new farming tool"],
   "ฝนตกหลังจากแล้งหนัก ทำให้ปัญหาเบาลง relief = ความโล่งใจ บรรเทา", ["ฝนคือสิ่งที่นำ relief มา ไม่ใช่ตัว relief", "ไม่ได้พูดถึงเงิน", "ไม่ได้พูดถึงเครื่องมือ"], "ใส่ตัวเลือกแทนในพาดหัว: Rain brings ___ to drought-hit farmers → ความรู้สึกดีขึ้น", M),
  ("A4", 3, "What happened to reservoir levels after the rain?", "They rose from below 20% to about 35%.", ["They fell below 20%.", "They reached 120%.", "They stayed the same."],
   "which had dropped below 20 percent, rose to about 35 percent", ["ระดับก่อนฝนตก", "120 คือปริมาณฝน (มิลลิเมตร)", "ขัดกับ rose"], "ข่าวมีตัวเลขหลายหน่วย (mm, %) จับหน่วยให้ตรงคำถาม", ST),
  ("A5", 5, "Why have farmers been asked to delay planting rice?", "There may still not be enough water.", ["The rain damaged their fields.", "Rice prices are too low.", "The government needs their land."],
   "the rain is not enough to end the drought + ควรระวังการใช้น้ำ", ["ไม่ได้พูดถึงความเสียหาย", "ไม่ได้พูดถึงราคา", "ไม่ได้พูดถึง"], "อนุมาน: ประโยค However ... not enough อธิบายเหตุผลของคำแนะนำ", ST),
  ("A3", 4, "What is the main purpose of the last paragraph?", "To warn that the problem is not fully solved", ["To celebrate the end of the drought", "To describe how rice is planted", "To explain where the rain came from"],
   "ย่อหน้าสุดท้ายขึ้นต้นด้วย However และเตือนว่าฝนยังไม่พอ", ["ขัดกับ not enough to end the drought", "ไม่ได้อธิบาย", "ไม่ได้อธิบาย"], "จุดประสงค์ย่อหน้า: ดูคำแรก (However = มุมกลับ / คำเตือน)", ST)]),
]

write(ROOT, "U09", U09_RULES, b9.sets(U09_P, "P", True), b9.sets(U09_M, "M", True), MINI.format("1 text"), True)
write(ROOT, "U10", U10_RULES, b10.sets(U10_P, "P", False), b10.sets(U10_M, "M", False), MINI.format("4 paragraphs"), True)
write(ROOT, "U11", U11_RULES, b11.sets(U11_P, "P", False), b11.sets(U11_M, "M", False), MINI.format("2 texts"), True)
