"""UNI-ENG U12 (texts with tables/graphs), U13 (long articles 450-600 words), U14 (A-Level dialogues). Usage: python -I -X utf8 <this> <repo root>"""
import sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from uni2 import Builder, write

ROOT = sys.argv[1]
S, N, M, ST = "solve", "narrow", "meaning", "strategy"
MINI = "timed: {}, 8 items, {} min 0 s total; pass 6/8"

# ============================================================ U12 texts with tables
U12_RULES = {
    "G1": "อ่านชื่อตาราง หน่วย และหัวคอลัมน์ก่อนอ่านคำถาม",
    "G2": "หาแถวหรือคอลัมน์ที่คำถามถาม แล้วอ่านแค่ช่องนั้น",
    "G3": "เทียบและคำนวณ: มากสุด น้อยสุด รวม ส่วนต่าง เพิ่ม-ลด",
    "G4": "โยงข้อความกับตาราง: ข้อความบอกเงื่อนไขหรือเหตุผล ตารางบอกตัวเลข",
    "G5": "ข้อ TRUE กับตาราง: เทียบตัวเลขทุกตัวในตัวเลือกกับตาราง ตัวลวงมักกลับด้าน (more ↔ fewer)",
}
QT12 = {"G1": "graphic", "G2": "graphic_detail", "G3": "graphic_calculation", "G4": "graphic_text_link", "G5": "true_statement"}
b12 = Builder("UNI-U12", "reading", lambda r, k: QT12[r])
TC = "คำนวณจากตาราง: หาแถวที่ถาม แล้วบวก/ลบ ตัวลวงมักเป็นตัวเลขของแถวเดียวในตาราง"
TT = "ข้อ TRUE: เทียบทุกตัวเลือกกับตาราง ตัวลวงมักกลับคำ more ↔ fewer หรือ most ↔ least"
GX1 = ("Our school surveyed 400 students about how they get to school every morning. The results are shown in the table below. "
       "The student council plans to use the results to ask the city to add a public bus stop near the school gate, because many students say the walk from the nearest stop is too long.")
GX1_T = {"type": "table", "title": "How Students Travel to School (400 students)", "columns": ["Method", "Students", "Percent"],
         "rows": [["Parents' car", "140", "35%"], ["School bus", "100", "25%"], ["Motorbike", "72", "18%"], ["Bicycle", "48", "12%"], ["Walking", "40", "10%"]]}
GX2 = ("Ploy is looking for a new mobile phone plan. She uses about 15 GB of data a month, mostly for online classes and music, and she rarely makes phone calls. "
       "She does not want to pay more than 400 baht a month.")
GX2_T = {"type": "table", "title": "Mobile Plans", "columns": ["Plan", "Price per month", "Data", "Free calls"],
         "rows": [["Basic", "199 baht", "5 GB", "100 minutes"], ["Student", "349 baht", "20 GB", "50 minutes"], ["Plus", "449 baht", "30 GB", "Unlimited"], ["Max", "699 baht", "Unlimited", "Unlimited"]]}
GX3 = ("The table shows the number of visitors to the Riverside Night Market in the first half of the year. The market organisers noticed that visitor numbers changed a lot "
       "after the rainy season started in May, so they are planning to build a roof over the main walkway.")
GX3_T = {"type": "table", "title": "Riverside Night Market: Visitors per Month", "columns": ["Month", "Visitors"],
         "rows": [["January", "12,500"], ["February", "13,200"], ["March", "11,800"], ["April", "15,600"], ["May", "8,300"], ["June", "7,900"]]}
U12_P = [
 ("GX1", "survey", "", GX1, [
  ("G2", 2, "What is the most common way students travel to school?", "By parents' car", ["By school bus", "On foot", "By bicycle"],
   "Parents' car มีมากที่สุด 140 คน (35%)", ["อันดับสอง 100 คน", "น้อยที่สุด 40 คน", "48 คน"], "most common → หาตัวเลขมากสุดในตาราง", S),
  ("G3", 3, "How many students walk or cycle to school?", "88", ["48", "40", "100"], "เดิน 40 + ปั่นจักรยาน 48 = 88 คน",
   ["เฉพาะจักรยาน", "เฉพาะเดิน", "จำนวนคนนั่งรถโรงเรียน"], TC, S),
  ("G5", 3, "Which statement is TRUE according to the table?", "More students take the school bus than ride motorbikes.", ["Half of the students walk.", "Fewer students cycle than walk.", "The school bus is the most popular method."],
   "รถโรงเรียน 100 คน มากกว่ามอเตอร์ไซค์ 72 คน", ["เดินแค่ 10%", "ปั่น 48 มากกว่าเดิน 40", "รถผู้ปกครองนิยมที่สุด"], TT, N),
  ("G4", 3, "Why did the student council do the survey?", "To support a request for a new bus stop", ["To sell bicycles to students", "To find the fastest route to school", "To count teachers' cars"],
   "ข้อความบอกว่าจะใช้ผลสำรวจขอให้เมืองเพิ่มป้ายรถเมล์", ["ไม่ได้พูดถึง", "ไม่ได้พูดถึง", "สำรวจนักเรียน ไม่ใช่ครู"], "เหตุผล/จุดประสงค์อยู่ในข้อความ ไม่ใช่ในตาราง", ST),
  ("G4", 4, "If the new bus stop is built, which group of students will most likely grow?", "Students who travel by public bus", ["Students who walk all the way", "Students who ride motorbikes", "Students whose parents drive them"],
   "ป้ายรถเมล์ใหม่ทำให้นั่งรถเมล์สะดวกขึ้น", ["ไม่มีเหตุให้เดินมากขึ้น", "ไม่เกี่ยวกับป้ายรถเมล์", "ไม่เกี่ยวกับป้ายรถเมล์"], "อนุมาน: โยงสิ่งที่จะเปลี่ยน (ป้ายรถเมล์) กับกลุ่มที่ได้ประโยชน์", ST)], GX1_T),
 ("GX2", "text", "", GX2, [
  ("G4", 4, "Which plan is the best choice for Ploy?", "Student", ["Basic", "Plus", "Max"],
   "ต้องการเน็ต 15 GB และงบไม่เกิน 400 บาท Student มี 20 GB ราคา 349 บาท", ["เน็ตแค่ 5 GB ไม่พอ", "449 บาท เกินงบ", "699 บาท เกินงบ"], "เงื่อนไขอยู่ในข้อความ (15 GB, ไม่เกิน 400) → ตัดแถวที่ไม่ผ่านทีละเงื่อนไข", ST),
  ("G4", 3, "Why is the Basic plan NOT suitable for her?", "It does not have enough data.", ["It is too expensive.", "It has no free calls.", "It is only for students."],
   "Basic มี 5 GB แต่ปลอยใช้ 15 GB", ["ถูกที่สุด", "มีโทรฟรี 100 นาที", "ไม่ได้จำกัดเฉพาะนักเรียน"], "เทียบแถว Basic กับความต้องการในข้อความ", ST),
  ("G3", 3, "How much more does the Plus plan cost than the Student plan?", "100 baht", ["50 baht", "250 baht", "449 baht"], "449 − 349 = 100 บาท",
   ["ไม่ใช่ส่วนต่าง", "ส่วนต่างระหว่าง Plus กับ Basic", "ราคา Plus ทั้งหมด"], TC, S),
  ("G5", 4, "Which statement is TRUE?", "Only the Max plan has unlimited data.", ["The Student plan has unlimited calls.", "The Basic plan costs more than 300 baht.", "The Plus plan has 20 GB of data."],
   "คอลัมน์ Data มี Unlimited แค่แถว Max", ["Student โทรฟรี 50 นาที", "Basic 199 บาท", "Plus มี 30 GB"], TT, N),
  ("G4", 5, "Which plan would suit someone who makes many calls, uses little data and can pay up to 500 baht?", "Plus", ["Basic", "Student", "Max"],
   "โทรมากต้องการโทรไม่จำกัด และงบ 500 บาท Plus โทรไม่จำกัดราคา 449 บาท", ["โทรฟรีแค่ 100 นาที", "โทรฟรีแค่ 50 นาที", "699 บาท เกินงบ"], "ตั้งเงื่อนไขใหม่ (โทรมาก งบ 500) แล้วตัดแถวทีละเงื่อนไข", ST)], GX2_T),
 ("GX3", "text", "", GX3, [
  ("G2", 2, "In which month did the market have the most visitors?", "April", ["January", "February", "June"], "เมษายน 15,600 คน มากที่สุด",
   ["12,500", "13,200", "น้อยที่สุด 7,900"], "most → หาตัวเลขมากสุด", S),
  ("G3", 4, "By about how much did the number of visitors fall from April to May?", "About 7,300", ["About 4,000", "About 8,300", "About 15,600"], "15,600 − 8,300 = 7,300",
   ["ไม่ใช่ส่วนต่าง", "จำนวนเดือนพฤษภาคม", "จำนวนเดือนเมษายน"], TC, S),
  ("G4", 3, "What most likely caused the drop in May and June?", "The start of the rainy season", ["A new market opening nearby", "Higher food prices", "School holidays"],
   "ข้อความบอกว่าจำนวนเปลี่ยนมากหลังฤดูฝนเริ่มในเดือนพฤษภาคม", ["ไม่ได้พูดถึง", "ไม่ได้พูดถึง", "ไม่ได้พูดถึง"], "เหตุผลอยู่ในข้อความ (rainy season started in May)", ST),
  ("G5", 4, "Which statement is TRUE?", "There were fewer visitors in March than in February.", ["Visitor numbers rose every month.", "June had more visitors than May.", "January was the busiest month."],
   "มีนาคม 11,800 น้อยกว่ากุมภาพันธ์ 13,200", ["มีนาคม พฤษภาคม มิถุนายน ลดลง", "มิถุนายน 7,900 น้อยกว่าพฤษภาคม 8,300", "เมษายนมากที่สุด"], TT, N)], GX3_T),
]
GM1 = "Nok wants to go to the city library on Sunday afternoon to study, borrow two books and print a 20-page report for school."
GM1_T = {"type": "table", "title": "City Library Services", "columns": ["Service", "Mon–Fri", "Saturday", "Sunday"],
         "rows": [["Reading room", "8:00–20:00", "9:00–17:00", "Closed"], ["Book borrowing", "8:00–18:00", "9:00–17:00", "Closed"],
                  ["Printing (2 baht/page)", "9:00–17:00", "9:00–12:00", "Closed"], ["Computer room", "9:00–19:00", "Closed", "Closed"]]}
GM2 = ("A 2026 survey of 1,000 Thai teenagers asked how many hours a day they spend in front of screens. Experts recommend no more than two hours a day of screen time "
       "for entertainment, which includes social media, games and videos. Studying online is not counted as entertainment.")
GM2_T = {"type": "table", "title": "Average Daily Screen Time of Thai Teenagers (hours)", "columns": ["Activity", "Hours per day"],
         "rows": [["Social media", "3.2"], ["Video streaming", "2.1"], ["Online games", "1.8"], ["Studying online", "1.4"], ["Total", "8.5"]]}
U12_M = [
 ("GM1", "text", "", GM1, [
  ("G4", 3, "Can Nok do what she plans on Sunday?", "No, because the library is closed on Sundays.", ["Yes, all services are open.", "Yes, but only the reading room.", "Only printing is available."],
   "คอลัมน์ Sunday เป็น Closed ทุกแถว", ["ขัดกับตาราง", "ห้องอ่านหนังสือปิดวันอาทิตย์", "ปิดวันอาทิตย์"], "หาคอลัมน์วันที่ถาม (Sunday) แล้วอ่านลงทั้งคอลัมน์", S),
  ("G3", 3, "How much will it cost Nok to print her report?", "40 baht", ["20 baht", "2 baht", "10 baht"], "20 หน้า × 2 บาท = 40 บาท",
   ["จำนวนหน้า ไม่ใช่ราคา", "ราคาต่อหน้า", "คิดผิด"], TC, S),
  ("G2", 4, "If Nok goes on Saturday at 1 p.m., what can she NOT do?", "Print her report", ["Borrow books", "Use the reading room", "Study there until 4 p.m."],
   "วันเสาร์พิมพ์ได้ถึง 12:00 เท่านั้น", ["เปิดถึง 17:00", "เปิดถึง 17:00", "ห้องอ่านหนังสือเปิดถึง 17:00"], "แปลงเวลาในคำถาม (1 p.m. = 13:00) แล้วเทียบกับแถวทีละบริการ", N),
  ("G5", 4, "Which statement is TRUE?", "The computer room is open only on weekdays.", ["Printing is free.", "Book borrowing is open until 20:00 on weekdays.", "The reading room is open on Sundays."],
   "ห้องคอมพิวเตอร์ปิดวันเสาร์และอาทิตย์", ["หน้าละ 2 บาท", "ยืมหนังสือถึง 18:00 (20:00 คือห้องอ่านหนังสือ)", "ปิดวันอาทิตย์"], TT + " ระวังตัวเลขที่ยกมาจากแถวอื่น", N)], GM1_T),
 ("GM2", "survey", "", GM2, [
  ("G2", 3, "Which activity takes the most screen time?", "Social media", ["Online games", "Video streaming", "Studying online"], "Social media 3.2 ชั่วโมง มากที่สุด",
   ["1.8 ชั่วโมง", "2.1 ชั่วโมง", "1.4 ชั่วโมง"], "most → หาตัวเลขมากสุด แต่อย่านับแถว Total", S),
  ("G3", 4, "About how many hours a day do teenagers spend on entertainment?", "7.1 hours", ["2 hours", "8.5 hours", "1.4 hours"],
   "บันเทิง = social media 3.2 + video 2.1 + games 1.8 = 7.1 (ไม่นับเรียนออนไลน์)", ["ค่าแนะนำของผู้เชี่ยวชาญ", "รวมเรียนออนไลน์ด้วย", "เวลาเรียนออนไลน์"],
   "ข้อความบอกว่าอะไรไม่นับ (studying online) → ตัดแถวนั้นก่อนรวม", ST),
  ("G3", 5, "About how many more hours of entertainment screen time do teenagers have than experts recommend?", "About 5 hours", ["About 2 hours", "About 8 hours", "About 1 hour"],
   "7.1 − 2 = 5.1 ชั่วโมง", ["ค่าแนะนำ", "ใกล้กับเวลารวม", "คิดผิด"], "ต้องคำนวณ 2 ขั้น: รวมเวลาบันเทิง แล้วลบค่าแนะนำในข้อความ", ST),
  ("G5", 4, "Which statement is TRUE?", "Teenagers spend less time studying online than playing games.", ["Video streaming takes more time than social media.", "Teenagers study online for more than two hours.", "Online games take the most time."],
   "เรียนออนไลน์ 1.4 น้อยกว่าเกม 1.8", ["2.1 น้อยกว่า 3.2", "เรียนออนไลน์ 1.4 ชั่วโมง", "social media มากที่สุด"], TT, N)], GM2_T),
]

# ============================================================ U13 long articles
U13_RULES = {
    "L1": "อ่านคำถามทั้งหมดก่อน และขีดเลขย่อหน้าที่คำถามระบุ (In paragraph 3...)",
    "L2": "จดใจความทีละย่อหน้าสั้น ๆ (3–5 คำ) ระหว่างอ่าน จะหาคำตอบได้เร็วโดยไม่ต้องอ่านซ้ำ",
    "L3": "ข้อ Which paragraph...? ใช้โน้ตใจความรายย่อหน้าตอบ",
    "L4": "ทัศนคติผู้เขียน (tone / attitude): ดูคำคุณศัพท์และคำเชื่อม (however, surprisingly, unfortunately) และประโยคสุดท้าย",
    "L5": "อนุมานและจุดประสงค์: ต้องมีประโยครองรับ · Why does the writer mention X? ดูประโยคแรกของย่อหน้านั้น",
    "L6": "คำในบริบทและคำอ้างอิง: ใส่ตัวเลือกแทนในประโยค",
}
QT13 = {"L1": "detail", "L2": "main_idea_purpose", "L3": "paragraph_function", "L4": "attitude", "L5": "inference", "L6": "word_in_context"}
b13 = Builder("UNI-U13", "reading", lambda r, k: QT13[r])
LA1 = ("[1] Most of us know someone who jumps out of bed at 6 a.m. full of energy, and someone else who cannot think clearly before ten. For a long time, people believed "
       "the difference was simply a matter of habit or discipline. Night owls, in particular, were often described as lazy. Scientists now know that the story is more complicated.\n\n"
       "[2] Every person has an internal body clock that controls when they feel sleepy and when they feel alert. This clock follows a cycle of roughly 24 hours, but its timing "
       "varies from person to person. Researchers call a person's natural timing their chronotype. Early birds have clocks that run slightly ahead, so they feel tired early in "
       "the evening and wake up easily. Night owls have clocks that run behind, which makes it hard for them to fall asleep before midnight. In other words, an early bird and a night owl may both sleep for eight hours; they simply prefer to do it at different times.\n\n"
       "[3] Chronotype is partly decided by our genes. A large study of nearly 700,000 people found more than 300 genetic differences linked to being a morning or evening person. "
       "Age also plays a role. Young children tend to be early birds, but during the teenage years most people's clocks shift later. This change usually reaches its peak at "
       "around the age of 20, after which people slowly become earlier again.\n\n"
       "[4] This explains a problem that many parents and teachers notice: teenagers who stay awake late and struggle to get up for school. According to sleep researchers, these "
       "students are not simply being difficult. Their bodies are telling them to sleep later. When school starts early, they may lose one or two hours of sleep every night, which "
       "can affect their mood, memory and ability to concentrate. When some secondary schools in other countries tried starting the school day an hour later, the number of "
       "students who were absent because of illness fell noticeably.\n\n"
       "[5] Being a night owl in a world designed for early birds can have other costs. Some studies have found that people whose daily schedules do not match their body clocks "
       "are more likely to feel tired and stressed. Scientists sometimes call this \"social jet lag,\" because the effect is similar to flying across time zones every week. Night owls who work early shifts, such as nurses and bus drivers, often report the highest levels of tiredness.\n\n"
       "[6] So what can night owls do? Experts suggest getting plenty of daylight in the morning, which helps move the body clock earlier, and avoiding bright screens late at night. "
       "Keeping the same sleep and wake times every day, even at weekends, also helps, and so does avoiding coffee and tea late in the afternoon.These steps will not turn a night owl into an early bird, but they can make the difference "
       "between the two much smaller.\n\n"
       "[7] Perhaps the most important change, however, is in how we think about sleep. Being a night owl is not a sign of laziness; it is simply one of the many ways human bodies differ.")
LA2 = ("[1] In a small village in Nan province, 68-year-old Bua Kham sits at a wooden loom, weaving a pattern her grandmother taught her more than fifty years ago. Each piece of "
       "cloth takes her about two weeks to finish, and its deep blue colour and tiny diamond-shaped patterns are very difficult to copy by machine. Until recently, she sold only a few pieces a year to visitors who happened to pass through the village. Today, her work is "
       "bought by customers as far away as Bangkok and Tokyo.\n\n"
       "[2] The change came when her granddaughter, Ploy, a university student studying design, started posting short videos of Bua Kham at work on social media. The videos showed "
       "every step of the process, from dyeing the cotton with plants to weaving the final pattern. Within three months, the account had more than 50,000 followers, and orders "
       "began arriving faster than Bua Kham could weave. Many viewers wrote that they had never realised how much work went into a single piece of cloth.\n\n"
       "[3] Their story is not unusual. Across Thailand, young people are using online platforms to give traditional crafts a new life. Silverwork from Chiang Mai, pottery from "
       "Ratchaburi and basketry from the northeast are all finding new buyers online. For many craftspeople, who once depended on middlemen and tourist shops, selling directly "
       "to customers means they can keep a much larger share of the price. Some young sellers also run online workshops, teaching viewers to make simple baskets or bowls at home.\n\n"
       "[4] However, success online brings its own problems. Handmade products cannot be produced quickly, and some sellers have felt pressure to speed up their work or use "
       "cheaper materials. Ploy admits that her grandmother once worked late into the night for several weeks to finish orders, which left her exhausted. \"We had to learn to say "
       "no,\" Ploy says. \"Now we take only a limited number of orders each month, and customers know they have to wait.\" Several other craft groups now share their production "
       "times openly, so that buyers understand why a handmade item cannot arrive the next day.\n\n"
       "[5] Another challenge is copying. Once a pattern becomes popular online, factory-made copies can appear within weeks, often at a fraction of the price. Some groups of "
       "weavers have responded by telling the story behind each design, so that buyers understand what makes the original special. Others have tried to register their "
       "designs officially, although the process can be slow and expensive for small village groups.\n\n"
       "[6] Despite these difficulties, Ploy believes the internet has done more good than harm. Three teenagers in the village have started learning to weave from Bua Kham, "
       "something that seemed unlikely only a few years ago. Bua Kham now spends two afternoons a week teaching them, and she says it is the part of her new life that makes "
       "her happiest. \"Young people left because there was no future in weaving,\" Ploy says. \"Now they can see that there is.\"")
U13_P = [
 ("LA1", "article", "Night owls and early birds", LA1, [
  ("L2", 4, "What is the main idea of the passage?", "Differences in sleep timing are natural, not a sign of laziness.", ["Teenagers should go to bed before ten.", "Early birds are healthier than night owls.", "Social jet lag is caused by flying abroad."],
   "ย่อหน้าแรกตั้งคำถามว่าคนนอนดึกขี้เกียจจริงไหม และย่อหน้าสุดท้ายสรุปว่าไม่ใช่ เป็นความต่างตามธรรมชาติ", ["ไม่ได้เป็นข้อเสนอหลัก", "ไม่ได้สรุปแบบนั้น", "social jet lag เป็นแค่การเปรียบเทียบ"],
   "บทความยาว: ใจความหลักอยู่ย่อหน้าแรก + ย่อหน้าสุดท้าย ตัวลวงคือรายละเอียดของย่อหน้าเดียว", ST),
  ("L1", 3, "According to paragraph 2, what is a chronotype?", "A person's natural timing for sleep and alertness", ["A type of sleeping pill", "A habit people can easily change", "A 24-hour work schedule"],
   "Researchers call a person's natural timing their chronotype", ["ไม่ได้พูดถึงยา", "บทความบอกว่าไม่ใช่แค่นิสัย", "ไม่ใช่ตารางงาน"], "คำถามบอกย่อหน้า → ไปที่ย่อหน้า 2 หาคำว่า chronotype", ST),
  ("L1", 4, "According to the passage, at about what age are people's body clocks latest?", "Around 20", ["Around 10", "Around 40", "Around 68"],
   "This change usually reaches its peak at around the age of 20", ["เด็กเล็กมักตื่นเช้า", "ไม่ได้พูดถึง", "ไม่ได้พูดถึงในบทความนี้"], "scan หา age ในย่อหน้า 3", ST),
  ("L3", 4, "Which paragraph explains why teenagers find it hard to wake up for school?", "Paragraph 4", ["Paragraph 2", "Paragraph 5", "Paragraph 6"],
   "ย่อหน้า 4 พูดถึงวัยรุ่นที่ตื่นไปโรงเรียนยาก", ["อธิบายนาฬิกาชีวิตทั่วไป", "พูดถึง social jet lag", "พูดถึงวิธีแก้"], "ใช้โน้ตใจความรายย่อหน้าตอบ ไม่ต้องอ่านใหม่ทั้งหมด", ST),
  ("L6", 4, "In paragraph 5, \"social jet lag\" refers to", "tiredness caused by a schedule that does not match one's body clock", ["a problem only pilots have", "a type of social media", "the time difference between countries"],
   "ย่อหน้า 5 อธิบายว่าคนที่ตารางชีวิตไม่ตรงกับนาฬิกาชีวิตจะเหนื่อยเหมือนบินข้ามเขตเวลา", ["เป็นแค่การเปรียบเทียบ", "ไม่เกี่ยว", "เป็นสิ่งที่ถูกนำมาเปรียบ ไม่ใช่ความหมาย"], "ความหมายอยู่ในประโยคก่อนหน้า (because the effect is similar to...)", M),
  ("L5", 5, "What can be inferred about getting daylight in the morning?", "It can help night owls feel sleepy earlier at night.", ["It turns night owls into early birds.", "It is bad for teenagers.", "It makes social jet lag worse."],
   "daylight in the morning helps move the body clock earlier แต่ These steps will not turn a night owl into an early bird", ["บทความบอกว่าทำไม่ได้", "ไม่มีหลักฐาน", "ขัดกับคำแนะนำ"], "อนุมาน: ระวังตัวเลือกที่เกินจริง (turns ... into) ซึ่งบทความปฏิเสธไว้", ST),
  ("L4", 5, "What is the writer's attitude toward night owls?", "Understanding", ["Critical", "Amused", "Uninterested"],
   "ผู้เขียนอธิบายว่าคนนอนดึกไม่ได้ขี้เกียจ และจบว่าเป็นความต่างตามธรรมชาติ", ["ผู้เขียนแย้งมุมมองที่ตำหนิ", "ไม่มีน้ำเสียงขบขัน", "เขียนอธิบายละเอียด"], "ทัศนคติ: ดูประโยคสุดท้าย (not a sign of laziness) และคำที่ผู้เขียนเลือก", ST)]),
 ("LA2", "article", "Old crafts, new buyers", LA2, [
  ("L2", 4, "What is the passage mainly about?", "How social media is helping traditional crafts, along with the problems it brings", ["How to weave cotton cloth", "Why young people leave villages", "The history of silverwork in Chiang Mai"],
   "บทความเล่าเรื่องการขายงานหัตถกรรมทางออนไลน์ ทั้งข้อดี (ย่อหน้า 2–3) และปัญหา (ย่อหน้า 4–5)", ["เป็นแค่รายละเอียด", "เป็นแค่เรื่องในย่อหน้าสุดท้าย", "เป็นแค่ตัวอย่างหนึ่ง"], "ใจความหลักต้องครอบคลุมทั้งข้อดีและข้อเสียที่บทความพูด", ST),
  ("L1", 3, "How did Bua Kham's customers change?", "She now sells to buyers in other cities and countries.", ["She stopped selling her cloth.", "She sells only to tourists in the village.", "She sells only to factories."],
   "Today, her work is bought by customers as far away as Bangkok and Tokyo", ["ขัดกับบทความ", "เป็นแบบเดิมก่อนมีวิดีโอ", "ไม่ได้พูดถึง"], "เทียบ Until recently (เดิม) กับ Today (ตอนนี้) ในย่อหน้าแรก", ST),
  ("L5", 4, "Why does the writer mention silverwork, pottery and basketry in paragraph 3?", "To show that the same change is happening in other crafts", ["To compare their prices", "To explain how they are made", "To show that they are more popular than weaving"],
   "ประโยคแรกของย่อหน้า: Their story is not unusual แล้วยกตัวอย่างงานอื่น", ["ไม่ได้เทียบราคา", "ไม่ได้อธิบายวิธีทำ", "ไม่ได้เทียบความนิยม"], "Why mention X? → ดูประโยคแรกของย่อหน้า (not unusual = เกิดที่อื่นด้วย)", ST),
  ("L6", 4, "In paragraph 3, the word \"middlemen\" refers to", "people who buy from craftspeople and sell to customers", ["customers who buy online", "craftspeople who teach weaving", "factory workers"],
   "selling directly ... keep a much larger share แปลว่าเดิมมีคนกลางรับซื้อไปขายต่อ", ["ลูกค้าเป็นปลายทาง", "ไม่เกี่ยว", "ไม่เกี่ยว"], "เดาจากคำตรงข้ามในประโยค: depended on middlemen ↔ selling directly", M),
  ("L3", 5, "Which paragraph describes the problem of fake copies?", "Paragraph 5", ["Paragraph 3", "Paragraph 4", "Paragraph 6"],
   "ย่อหน้า 5 ขึ้นต้น Another challenge is copying", ["พูดถึงการขายออนไลน์", "พูดถึงแรงกดดันให้ผลิตเร็ว", "พูดถึงคนรุ่นใหม่"], "ใช้โน้ตรายย่อหน้า: คำแรกของย่อหน้า (Another challenge) บอกเรื่อง", ST),
  ("L5", 5, "What did Ploy and her grandmother learn from working too hard?", "To limit the number of orders they accept", ["To use cheaper materials", "To hire factory workers", "To stop posting videos"],
   "We had to learn to say no ... we take only a limited number of orders each month", ["บทความบอกว่าบางคนทำแบบนี้ แต่ไม่ใช่พวกเธอ", "ไม่ได้พูดถึง", "ไม่ได้พูดถึง"], "scan หาคำพูดของพลอยในย่อหน้า 4", ST),
  ("L4", 5, "What is Ploy's overall attitude toward selling crafts online?", "Positive, although she sees some problems", ["Completely negative", "Worried and regretful", "Uninterested"],
   "Despite these difficulties, Ploy believes the internet has done more good than harm", ["ขัดกับ more good than harm", "ไม่ได้เสียใจ", "เธอทำเองและพูดถึงอย่างกระตือรือร้น"], "Despite + ปัญหา + ประโยคหลักบวก → ทัศนคติบวกแบบมีข้อสังเกต", ST)]),
]
LM1 = ("[1] On a hot afternoon in April, the temperature on a busy road in central Bangkok can be several degrees higher than in a park only a few kilometres away. "
       "This difference is known as the urban heat island effect, and it is becoming one of the most serious environmental problems facing large cities around the world. "
       "Some studies have found that parts of large cities can be up to seven degrees warmer than nearby farmland at night.\n\n"
       "[2] The main cause is the materials that cities are built from. Concrete, asphalt and glass absorb heat from the sun during the day and release it slowly at night. "
       "In the countryside, trees and soil cool the air by releasing water, but in cities there is far less green space. Heat from cars, air conditioners and factories adds "
       "to the problem, so city centres may stay warm even after the sun has gone down. Tall buildings also block the wind, which would otherwise carry some of the heat away.\n\n"
       "[3] Higher temperatures are not just uncomfortable. They increase the use of air conditioning, which raises electricity bills and produces more greenhouse gases. "
       "They can also be dangerous to health, especially for elderly people, young children and outdoor workers. During heat waves, hospitals in many cities report a rise "
       "in patients suffering from heatstroke and dehydration. Heat can even affect learning: research in several countries has found that students tend to do worse on "
       "tests taken on very hot days.\n\n"
       "[4] Several cities have found ways to fight back. Singapore requires new buildings to include gardens on their roofs or walls, and Paris has turned some school "
       "playgrounds into shady green spaces that are open to the public at weekends. Some cities have also started painting roofs and roads in light colours, which reflect "
       "sunlight instead of absorbing it. Studies suggest that such measures can lower local temperatures by one or two degrees. In Medellín, Colombia, lines of trees "
       "planted along busy roads have created shady \"green corridors\" that are noticeably cooler than the streets around them.\n\n"
       "[5] Bangkok has begun to take similar steps. The city has opened new parks, including one built on an old railway line, and has set a target of increasing green space "
       "for each resident over the next ten years. Critics, however, say progress is too slow. Land in the city centre is extremely expensive, and many of the newest green "
       "spaces are far from the crowded neighbourhoods that need them most. Some residents have started small community gardens on unused land, showing that change does not "
       "always have to come from the government.\n\n"
       "[6] Experts agree that there is no single solution. Planting trees, designing cooler buildings and improving public transport all have a part to play. As cities "
       "continue to grow, finding ways to keep them cool will matter not only for comfort, but for the health and safety of millions of people. During the hottest weeks of "
       "the year, every degree of cooling counts.")
U13_M = [
 ("LM1", "article", "Cooling the city", LM1, [
  ("L2", 4, "What is the passage mainly about?", "Why cities are hotter than the countryside and how they can be cooled", ["How to treat heatstroke", "The history of Bangkok's railways", "Why electricity is expensive"],
   "บทความอธิบายสาเหตุ (ย่อหน้า 2) ผลเสีย (3) และวิธีแก้ (4–6)", ["เป็นแค่รายละเอียด", "เป็นแค่รายละเอียดในย่อหน้า 5", "เป็นแค่ผลกระทบหนึ่ง"], "ใจความหลักต้องครอบคลุมสาเหตุ ผล และทางแก้", ST),
  ("L1", 3, "According to paragraph 2, why do city centres stay warm at night?", "Building materials release heat slowly after absorbing it during the day.", ["There are too many trees.", "The soil releases water.", "Cars are not allowed at night."],
   "Concrete, asphalt and glass absorb heat ... and release it slowly at night", ["ต้นไม้ช่วยให้เย็น", "ดินช่วยให้เย็น", "ไม่ได้พูดถึง"], "คำถามระบุย่อหน้า → อ่านเฉพาะย่อหน้า 2", ST),
  ("L3", 4, "Which paragraph gives examples from cities outside Thailand?", "Paragraph 4", ["Paragraph 3", "Paragraph 5", "Paragraph 6"],
   "ย่อหน้า 4 ยกตัวอย่างสิงคโปร์และปารีส", ["พูดถึงผลกระทบ", "พูดถึงกรุงเทพฯ", "สรุป"], "ใช้โน้ตรายย่อหน้า: ย่อหน้าไหนมีชื่อเมืองต่างประเทศ", ST),
  ("L6", 4, "In paragraph 4, the word \"reflect\" is closest in meaning to", "send back", ["think about", "take in", "hide"],
   "reflect sunlight instead of absorbing it = สะท้อนแสงกลับ ตรงข้ามกับดูดซับ", ["ความหมายหนึ่งของ reflect แต่ไม่เข้าบริบท", "ความหมายตรงข้าม (absorb)", "ไม่เข้าบริบท"], "ใช้คำตรงข้ามในประโยค (instead of absorbing) ช่วยเดาความหมาย", M),
  ("L5", 5, "Why does the writer mention that land in the city centre is expensive?", "To explain why Bangkok's progress has been slow", ["To suggest people should move to the countryside", "To show that parks make money", "To compare Bangkok with Paris"],
   "ประโยคนี้อยู่หลัง Critics, however, say progress is too slow เป็นเหตุผลของความล่าช้า", ["ไม่ได้แนะนำ", "ไม่ได้พูดถึง", "ไม่ได้เปรียบเทียบตรงนี้"], "Why mention X? → ดูประโยคก่อนหน้า X (ข้อกล่าวหา) X คือเหตุผลสนับสนุน", ST),
  ("L5", 5, "What can be inferred about the newest parks in Bangkok?", "They may not help the people who need them most.", ["They are larger than Singapore's.", "They have solved the heat problem.", "They are built on old roads."],
   "many of the newest green spaces are far from the crowded neighbourhoods that need them most", ["ไม่ได้เปรียบเทียบ", "ขัดกับ progress is too slow", "สวนหนึ่งสร้างบนทางรถไฟเก่า ไม่ใช่ถนน"], "อนุมาน: ต้องชี้ประโยคได้ ระวังตัวที่เปลี่ยนคำ (railway → roads)", ST),
  ("L1", 4, "According to the passage, how much can light-coloured roofs and roads lower local temperatures?", "By one or two degrees", ["By several degrees", "By ten degrees", "They cannot lower temperatures."],
   "Studies suggest that such measures can lower local temperatures by one or two degrees", ["several degrees คือความต่างระหว่างถนนกับสวนในย่อหน้า 1", "ไม่มีในบทความ", "ขัดกับบทความ"], "scan หาตัวเลขในย่อหน้าที่พูดถึงวิธีนั้น ระวังตัวเลขจากย่อหน้าอื่น", ST),
  ("L4", 5, "What is the writer's attitude in the last paragraph?", "Realistic: the problem needs several solutions.", ["Hopeless: nothing can be done.", "Angry at the city government.", "Certain that one solution is enough."],
   "Experts agree that there is no single solution ... all have a part to play", ["บทความเสนอทางแก้หลายทาง", "ไม่ได้แสดงความโกรธ", "ขัดกับ no single solution"], "ทัศนคติ: อ่านประโยคแรกและสุดท้ายของย่อหน้าสุดท้าย", ST)]),
]

# ============================================================ U14 A-Level dialogues
U14_RULES = {
    "D1": "ประโยคหลังช่องตัดสินคำตอบ (เหมือน U03)",
    "D2": "ช่องอยู่ก่อนคำตอบของอีกฝ่าย → หาคำถามจากคำตอบ",
    "I1": "สำนวน B1–B2 ที่ A-Level ชอบใช้: I'm all ears (ฟังอยู่) · It's not my cup of tea (ไม่ชอบ) · Let's call it a day (พอแค่นี้) · No wonder (ไม่แปลกใจเลย) · It's up to you (แล้วแต่คุณ)",
    "I2": "ความรู้สึกและท่าที: ปลอบ ให้กำลังใจ เห็นใจ ประหลาดใจ ต้องตรงกับสิ่งที่อีกฝ่ายเพิ่งพูด",
    "I3": "เสนอ ต่อรอง ประนีประนอม: How about...? / What if we...? / That's a fair point, but... / Why not meet halfway?",
}
QT14 = {"D1": "conversation_fill", "D2": "conversation_fill", "I1": "idiom", "I2": "conversation_fill", "I3": "conversation_fill"}
b14 = Builder("UNI-U14", "conversation", lambda r, k: QT14[r])
TA = "ประโยคหลังช่องตัดสินคำตอบ อ่านต่ออีก 1 บรรทัดเสมอ"
TQ = "ช่องอยู่ก่อนคำตอบ → ดูคำตอบแล้วหาคำถามที่ได้คำตอบนั้น"
DL1 = ("Nina: You look stressed. Is everything OK?\nJoe: Not really. I have three assignments due on Friday, and I haven't started any of them.\nNina: [1] Which one is the biggest?\n"
       "Joe: The history essay. It's 2,000 words.\nNina: [2] You could ask Ajarn Somchai for a few more days.\nJoe: I don't know. He's quite strict about deadlines.\n"
       "Nina: [3] The worst he can say is no.\nJoe: You're right. I'll email him tonight. Thanks, Nina. [4]\nNina: Any time. And don't forget to take a break, too.\n"
       "Joe: I will. Actually, I think I'll [5] and get some sleep. I'll start fresh tomorrow.")
DL2 = ("Mai: So, where should we go for our class trip? We need to decide today.\nTon: [1] What are the options?\nMai: Kanchanaburi or the beach at Hua Hin.\n"
       "Ton: Honestly, the beach is [2] I get sunburnt really easily.\nMai: [3] But most of the class voted for Hua Hin.\nTon: What if we go to Hua Hin but spend one day "
       "at the waterfall park nearby?\nMai: [4] That way, everyone gets something they like.\nTon: Great. Should we book the bus, or will the teacher do it?\nMai: [5] She said "
       "the class committee has to organise everything this year.")
DL3 = ("Customer: Excuse me, I ordered this jacket online, but it's much smaller than I expected.\nStaff: [1] Could I see your order number?\nCustomer: Sure, it's 4821.\n"
       "Staff: Thank you. It says here you ordered a size S. [2]\nCustomer: Oh, no wonder! I meant to order an M.\nStaff: [3] I can exchange it for an M right now, if we have one in stock.\n"
       "Customer: That would be great. [4]\nStaff: You're lucky – this is the last one.")
U14_P = [
 ("DL1", "dialogue", "", DL1, [
  ("I2", 3, 1, "Oh no, that sounds like a lot.", ["Congratulations!", "Me neither.", "That's not my business."], "โจบอกว่ามีงานสามชิ้นยังไม่เริ่ม นีน่าแสดงความเห็นใจ",
   ["ใช้กับข่าวดี", "ใช้เห็นด้วยกับประโยคปฏิเสธ ไม่ใช่แสดงความเห็นใจ", "ไม่สุภาพ และขัดกับที่ถามต่อ"], "ท่าที: อีกฝ่ายบอกปัญหา → แสดงความเห็นใจ แล้วถามต่อ", S),
  ("I3", 4, 2, "Why don't you ask for an extension?", ["Why did you start late?", "You should give up.", "I wrote mine last week."], "ประโยคหลังขยายความว่าให้ขอเวลาเพิ่ม",
   ["ตำหนิ ไม่เข้ากับประโยคถัดไปที่เป็นคำแนะนำ", "ขัดกับคำแนะนำที่ตามมา", "ไม่ได้ช่วย และไม่ต่อกับประโยคถัดไป"], TA, S),
  ("I3", 4, 3, "It's still worth asking.", ["Then don't ask him.", "He's always right.", "I'm not sure either."], "ประโยคหลัง The worst he can say is no = ถามดูไม่เสียหาย",
   ["ขัดกับประโยคหลัง", "ไม่เกี่ยว", "ขัดกับที่นีน่ากำลังให้กำลังใจ"], TA, S),
  ("I2", 3, 4, "That really helps.", ["That's a pity.", "I'm all ears.", "It's up to you."], "โจขอบคุณ นีน่าตอบ Any time แปลว่าโจบอกว่าคำแนะนำช่วยได้",
   ["ใช้เมื่อเสียดาย", "ใช้เมื่อพร้อมฟัง ไม่ใช่หลังได้คำแนะนำแล้ว", "ใช้ให้อีกฝ่ายเลือก"], "Thanks + ___ + ตอบ Any time → คำขอบคุณ/ชม", M),
  ("I1", 5, 5, "call it a day", ["call it a night out", "make a day", "take a day"], "call it a day = พอแค่นี้สำหรับวันนี้ แล้วไปนอน",
   ["ไม่ใช่สำนวน (night out = ออกไปเที่ยวกลางคืน)", "ไม่ใช่สำนวน", "take a day (off) = ลางาน ไม่เข้ากับ get some sleep"], "สำนวน I1: call it a day = เลิกทำงานวันนี้", M)]),
 ("DL2", "dialogue", "", DL2, [
  ("D2", 3, 1, "Good idea.", ["I'm not going.", "We went last week.", "Who are you?"], "ต้นตอบรับว่าต้องตัดสินใจวันนี้ แล้วถามตัวเลือก",
   ["ขัดกับที่ถามตัวเลือกต่อ", "ไม่เกี่ยว", "ไม่เกี่ยว"], "ประโยคหลังช่อง (What are the options?) แสดงว่าร่วมมือ → ตอบรับ", S),
  ("I1", 4, 2, "not really my cup of tea.", ["my favourite place.", "too cheap.", "a cup of tea."], "ประโยคหลังบอกว่าผิวไหม้ง่าย แปลว่าไม่ชอบทะเล",
   ["ขัดกับประโยคหลัง", "ไม่เกี่ยวกับผิวไหม้", "แปลสำนวนตรงตัว"], "สำนวน I1: not my cup of tea = ไม่ใช่สิ่งที่ชอบ", M),
  ("I2", 4, 3, "I understand.", ["That's wonderful.", "I'm all ears.", "Same to you."], "ไหมเห็นใจเรื่องผิวไหม้ แล้วบอกว่าแต่คนส่วนใหญ่เลือกหัวหิน",
   ["ไม่ได้เป็นเรื่องดี", "ใช้เมื่อพร้อมฟัง ไม่ได้แสดงความเห็นใจ", "ใช้ตอบคำอวยพร"], "ท่าที: เห็นใจก่อน แล้ว But ... (เสนออีกมุม)", S),
  ("I3", 5, 4, "That's a great compromise.", ["That's out of the question.", "I'd rather not.", "Let's call it a day."], "ไหมเห็นด้วย และบอกว่าแบบนี้ทุกคนได้สิ่งที่ชอบ",
   ["ขัดกับ everyone gets something", "ปฏิเสธ ขัดกับประโยคหลัง", "จบการคุย ขัดกับที่คุยต่อ"], "ข้อเสนอแบบกลาง ๆ (What if...) + ประโยคหลังบอกข้อดี → ตอบรับ (compromise = ประนีประนอม)", M),
  ("D1", 4, 5, "I'm afraid we have to.", ["The teacher will do it.", "It's up to you.", "No wonder."], "ประโยคหลังบอกว่าครูให้คณะกรรมการห้องจัดทั้งหมด",
   ["ขัดกับประโยคหลัง", "ประโยคหลังบอกชัดว่าต้องทำ ไม่ใช่แล้วแต่", "ใช้เมื่อเข้าใจเหตุผลของสิ่งที่เกิดขึ้นแล้ว"], TA, S)]),
 ("DL3", "dialogue", "", DL3, [
  ("I2", 3, 1, "I'm sorry to hear that.", ["You're welcome.", "Congratulations.", "It's up to you."], "ลูกค้าบอกปัญหา พนักงานขอโทษ/เห็นใจ แล้วขอเลขคำสั่งซื้อ",
   ["ตอบคำขอบคุณ", "ใช้กับข่าวดี", "ไม่ตรงกับสถานการณ์"], "ลูกค้าบอกปัญหา → พนักงานแสดงความเห็นใจก่อน", S),
  ("D1", 4, 2, "Is that the size you wanted?", ["The jacket is red.", "We don't sell jackets.", "Size S is our biggest size."], "ลูกค้าตอบว่า no wonder! ตั้งใจสั่ง M พนักงานจึงถามเรื่องไซซ์",
   ["ไม่เกี่ยวกับไซซ์", "ขัดกับที่ลูกค้าซื้อเสื้อแจ็กเก็ตจากร้าน", "ขัดกับที่มีไซซ์ M"], "ดูคำตอบถัดไป (meant to order an M) → ช่องคือคำถามเรื่องไซซ์", S),
  ("I3", 4, 3, "No problem.", ["That's your fault.", "We can't help you.", "Never mind the jacket."], "พนักงานบอกว่าเปลี่ยนให้ได้ทันที",
   ["ไม่สุภาพ และขัดกับการช่วยเปลี่ยน", "ขัดกับประโยคหลัง", "ไม่เกี่ยว"], TA, S),
  ("D2", 4, 4, "Do you have one?", ["Can I pay by card?", "Is it on sale?", "Where is the toilet?"], "พนักงานตอบว่านี่เป็นตัวสุดท้าย แปลว่าลูกค้าถามว่ามีของไหม",
   ["คำตอบไม่ได้พูดถึงการจ่ายเงิน", "คำตอบไม่ได้พูดถึงราคา", "ไม่เกี่ยว"], TQ, S)]),
]
DM1 = ("Ken: Have you heard? Our school is going to start classes at 9 a.m. next year.\nAom: [1] I've always found it hard to wake up early.\n"
       "Ken: [2] But we'll also finish an hour later, at 4:30.\nAom: Hmm, [3] I have swimming practice at 4.\nKen: Maybe you could ask the coach to move it to 5?\n"
       "Aom: [4] Most of the team would probably prefer that anyway.\nKen: See? It might work out for everyone.")
DM2 = ("Interviewer: Thanks for coming. So, tell me why you want to study architecture.\nStudent: [1] I've always loved drawing buildings, and I'm interested in how design affects people.\n"
       "Interviewer: Interesting. What's a building you admire?\nStudent: [2] It uses natural light so well that it hardly needs lamps during the day.\n"
       "Interviewer: [3] Our program focuses a lot on sustainable design.\nStudent: That's exactly why I applied here. [4]\nInterviewer: Yes, students start working on real projects in the third year.")
U14_M = [
 ("DM1", "dialogue", "", DM1, [
  ("I2", 3, 1, "Really? That's great news!", ["That's a shame.", "I'm sorry to hear that.", "Let's call it a day."], "ประโยคหลังบอกว่าตื่นเช้ายาก ข่าวนี้จึงเป็นข่าวดี",
   ["ขัดกับที่ตื่นเช้ายาก", "ใช้กับข่าวร้าย", "ใช้เมื่อจะเลิกทำงาน"], "ท่าทีต้องตรงกับผลต่อผู้พูด (ตื่นเช้ายาก + เริ่มสาย = ดี)", S),
  ("I2", 3, 2, "Me too.", ["Me neither.", "So do you.", "Neither do I."], "อ้อมพูดประโยคบอกเล่า (I've always found it hard...) เคนเห็นด้วย ใช้ Me too",
   ["ใช้กับประโยคปฏิเสธ", "ผิดประธาน", "ใช้กับประโยคปฏิเสธ"], "ประโยคบอกเล่า + เห็นด้วย → Me too / So have I", S),
  ("D1", 4, 3, "that could be a problem.", ["that's perfect.", "no wonder.", "it's not my cup of tea."], "เลิก 4.30 แต่ซ้อมว่ายน้ำ 4 โมง เวลาชนกัน",
   ["ขัดกับเวลาที่ชนกัน", "ใช้เมื่อเข้าใจเหตุผลของสิ่งที่เกิดแล้ว", "ไม่เกี่ยวกับเวลาชน"], TA, S),
  ("I3", 4, 4, "That's a fair point.", ["That's out of the question.", "I couldn't care less.", "It's not my business."], "ประโยคหลังบอกว่าทีมส่วนใหญ่น่าจะชอบเวลาใหม่ แปลว่าเห็นด้วย",
   ["ปฏิเสธเด็ดขาด ขัดกับประโยคหลัง", "ไม่สนใจ ขัดกับที่คิดตาม", "ไม่สุภาพและขัดกับประโยคหลัง"], "ประโยคหลังสนับสนุนข้อเสนอ → ตอบรับ (a fair point = มีเหตุผล)", M)]),
 ("DM2", "dialogue", "", DM2, [
  ("D1", 4, 1, "That's a big question.", ["I don't know architecture.", "Because my parents told me to.", "I'd rather not say."], "ผู้สมัครตอบต่อด้วยเหตุผลยาว จึงเริ่มด้วยการรับคำถามอย่างสุภาพ",
   ["ขัดกับที่ตอบเรื่องสถาปัตย์ได้ยาว", "ขัดกับเหตุผลที่ตามมา และไม่เหมาะในการสัมภาษณ์", "ขัดกับที่ตอบต่อ"], TA, S),
  ("D2", 5, 2, "I really admire the new central library in my city.", ["I don't like buildings.", "Architecture is difficult.", "I admire my teacher."], "ประโยคหลัง It uses natural light อธิบายอาคาร ช่องจึงต้องเป็นชื่ออาคาร",
   ["ขัดกับที่ชอบวาดอาคาร", "ไม่ได้ตอบคำถาม", "ครูไม่ใช่อาคาร"], "คำถาม What's a building... + ประโยคหลังอธิบาย it → ช่องคืออาคาร", S),
  ("I2", 4, 3, "That's a great example.", ["That's not true.", "No wonder you failed.", "It's not my cup of tea."], "ผู้สัมภาษณ์ชมตัวอย่าง แล้วโยงไปเรื่องการออกแบบยั่งยืน",
   ["ไม่สุภาพและไม่ต่อกับประโยคถัดไป", "ไม่สุภาพ และไม่มีใครสอบตก", "ขัดกับที่โยงไปหลักสูตรอย่างสนใจ"], "ท่าทีผู้สัมภาษณ์: ชม แล้วต่อเรื่องหลักสูตร", S),
  ("D2", 5, 4, "Will we have a chance to work on real projects?", ["How much is the fee?", "When is lunch?", "Can I leave now?"], "ผู้สัมภาษณ์ตอบว่านักศึกษาทำโปรเจกต์จริงในปีสาม",
   ["คำตอบไม่ใช่ราคา", "คำตอบไม่ใช่เวลา", "ไม่เกี่ยว"], TQ, S)]),
]

write(ROOT, "U12", U12_RULES, b12.sets(U12_P, "P", False), b12.sets(U12_M, "M", False), MINI.format("2 texts with tables", 8), True)
write(ROOT, "U13", U13_RULES, b13.sets(U13_P, "P", False, 650), b13.sets(U13_M, "M", False, 650), MINI.format("1 long article", 12), True)
write(ROOT, "U14", U14_RULES, b14.sets(U14_P, "P", True), b14.sets(U14_M, "M", True), MINI.format("2 dialogues", 8), True)
