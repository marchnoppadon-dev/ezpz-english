"""UNI-ENG U02 (question-response), U03 (conversation fill), U04 (text completion 1). Usage: python -I -X utf8 <this> <repo root>"""
import sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from uni_common import sentence_items, group_sets, write

ROOT = sys.argv[1]
S = "solve"

# ============================================================ U02 question-response
U02_RULES = {
    "Q1": "คำถาม Wh-: ตอบให้ตรงชนิดข้อมูล When = เวลา · Where = ที่ · How long = ระยะเวลา · How often = ความถี่ · Whose = ของใคร",
    "Q2": "คำถาม Yes/No และคำถามปฏิเสธ (Don't you...?): ตอบตามความจริง ไม่มี = No · ตอบอ้อมได้ (Almost / Not yet)",
    "Q3": "ขอร้อง ขออนุญาต Would you mind: Sure / Here you are · Would you mind → ยอม = No / Not at all",
    "Q4": "ชวนและเสนอ: Would you like / Shall I / Why don't we / How about → I'd love to / Good idea / That's kind of you",
    "Q5": "ขอบคุณ ขอโทษ ข่าวดี ข่าวร้าย: You're welcome / That's OK / Well done / I'm sorry to hear that",
    "Q6": "ความเห็น เห็นด้วย-ไม่เห็นด้วย: So do I / Me neither (ปฏิเสธ) / I couldn't agree more / I'm not so sure",
}
U02_P = [
 ("A", 2, "Q1", "A: When does the school bus leave?\nB: ______", ["At 7:15 every morning.", "At the school gate.", "For thirty minutes.", "By bus."],
  "When ถามเวลา ตอบ At 7:15", {"B": "ตอบสถานที่ (Where)", "C": "ตอบระยะเวลา (How long)", "D": "ตอบวิธีเดินทาง และทวนคำ bus"},
  "ฟังคำแรก When → เวลา ตัดสถานที่ ระยะเวลา และตัวที่ทวนคำ bus", S),
 ("B", 2, "Q5", "A: I passed my driving test yesterday!\nB: ______", ["I'm sorry to hear that.", "Well done! That's great news.", "Never mind.", "Same to you."],
  "A บอกข่าวดี ตอบแสดงความยินดี", {"A": "ใช้กับข่าวร้าย", "C": "ใช้ตอบคำขอโทษ", "D": "ใช้ตอบคำอวยพร A ไม่ได้อวยพร"},
  "ข่าวดี → Well done / Congratulations · ข่าวร้าย → I'm sorry to hear that", S),
 ("C", 3, "Q3", "A: Could you lend me your calculator for a moment?\nB: ______", ["Yes, I could lend.", "No, thanks.", "Sure. Here you are.", "I'm calculating."],
  "ขอยืมของ ตอบรับและยื่นให้ Here you are", {"A": "ตอบ could ตรงตัวและขาดกรรม", "B": "No, thanks ใช้ปฏิเสธคำเสนอ", "D": "ทวนรากคำ calculate ไม่ได้ตอบ"},
  "Could you...? = ขอร้อง → Sure / Here you are ตัด Yes, I could และตัวที่ทวนคำ", S),
 ("D", 3, "Q1", "A: How long does it take to get to the university by train?\nB: ______", ["Twice a day.", "It's 200 baht.", "At the central station.", "About two hours."],
  "How long = ใช้เวลานานแค่ไหน ตอบระยะเวลา", {"A": "ตอบความถี่ (How often)", "B": "ตอบราคา (How much)", "C": "ตอบสถานที่ (Where)"},
  "How long → ระยะเวลา (about two hours) แยกให้ออกจาก How often / How much / How far", S),
 ("A", 3, "Q6", "A: I don't really like spicy food.\nB: ______ I prefer something mild.", ["Me neither.", "So do I.", "Yes, I do.", "Neither do you."],
  "A พูดประโยคปฏิเสธ (don't like) B เห็นด้วยและไม่ชอบเหมือนกัน จึงใช้ Me neither",
  {"B": "So do I ใช้เห็นด้วยกับประโยคบอกเล่า", "C": "Yes, I do = ชอบ ขัดกับ prefer something mild", "D": "ผิดประธาน ต้องเป็น Neither do I"},
  "ประโยคของ A เป็นปฏิเสธ (don't) + เห็นด้วย → Me neither / Neither do I ถ้าบอกเล่า → So do I / Me too", S),
 ("B", 3, "Q4", "A: Shall I carry that heavy bag for you?\nB: ______", ["Yes, you shall.", "That's very kind of you. Thanks.", "No, I can't carry.", "Help yourself."],
  "Shall I...? เป็นการเสนอช่วย ตอบรับด้วยการขอบคุณ", {"A": "ตอบ shall ตรงตัว ไม่เป็นธรรมชาติ", "C": "A เสนอจะถือให้ B ไม่ใช่ถามว่า B ถือได้ไหม", "D": "ใช้เชิญหยิบอาหาร"},
  "Shall I...? = เสนอช่วย → That's kind of you / Yes, please ตัดตัวที่ตอบ shall ตรงตัว", S),
 ("C", 4, "Q2", "A: Have you finished your history report yet?\nB: ______ I'll send it to the teacher tonight.", ["Yes, I have finished tomorrow.", "No, I didn't.", "Almost. I just need to check it.", "Yes, it's history."],
  "ประโยคหลังบอกว่าจะส่งคืนนี้ แปลว่าเกือบเสร็จ ตอบอ้อม Almost",
  {"A": "have finished ใช้กับ tomorrow ไม่ได้", "B": "Have you...? ตอบด้วย didn't ไม่ได้ ต้องเป็น haven't", "D": "ทวนคำ history ไม่ได้ตอบ"},
  "คำถาม Yes/No ตอบอ้อมได้ (Almost / Not yet) ดูประโยคหลังช่องว่าเสร็จหรือยัง และตอบให้ตรงกริยาช่วย (Have → have/haven't)", S),
 ("D", 4, "Q5", "A: I'm sorry I broke your ruler.\nB: ______", ["You're welcome.", "Congratulations.", "Yes, you broke it.", "That's OK. It was an old one."],
  "A ขอโทษ ตอบรับคำขอโทษ That's OK", {"A": "ตอบคำขอบคุณ", "B": "ใช้กับข่าวดี", "C": "ทวนคำ broke และไม่สุภาพ"},
  "I'm sorry → That's OK / Never mind / Don't worry ตัดตัวที่ทวนคำ", S),
 ("A", 4, "Q4", "A: Why don't we study together at the library after school?\nB: ______", ["Good idea. See you there at four.", "Because I like the library.", "I don't know why.", "We studied yesterday."],
  "Why don't we...? เป็นการชวน ไม่ได้ถามเหตุผล ตอบรับ Good idea", {"B": "แปล Why ตรงตัว", "C": "แปล Why ตรงตัว", "D": "ทวนคำ study ไม่ได้ตอบคำชวน"},
  "Why don't we...? = ชวน ห้ามตอบ Because", S),
 ("B", 4, "Q6", "A: What do you think of the new canteen?\nB: ______", ["I think about it.", "The food is better, but it's a bit expensive.", "It's on the second floor.", "Yes, I think so."],
  "What do you think of...? ถามความเห็น ตอบด้วยความเห็น", {"A": "ทวนคำ think ไม่ได้บอกความเห็น", "C": "ตอบสถานที่", "D": "ตอบ Yes ใช้กับคำถาม What ไม่ได้"},
  "What do you think of...? → ความเห็น (good / bad / but...) ตัด Yes และตัวที่ทวนคำ think", S),
 ("C", 5, "Q2", "A: Don't you have a class this afternoon?\nB: ______ It was cancelled because the teacher is sick.", ["Yes, I have a lot.", "Yes, at two o'clock.", "No, not today.", "I don't have a teacher."],
  "คำถามปฏิเสธ ตอบตามความจริง วิชาถูกยกเลิก = ไม่มีเรียน จึงตอบ No",
  {"A": "Yes = มีเรียน ขัดกับที่บอกว่ายกเลิก", "B": "Yes = มีเรียน ขัดกับประโยคหลัง", "D": "ทวนคำ teacher ความหมายผิด"},
  "Don't you...? ตอบเหมือน Do you...? (ไม่มี = No) อย่าตอบกลับตามภาษาไทย ดูประโยคหลังช่องยืนยัน", S),
 ("D", 5, "Q1", "A: Whose laptop is this on the table?\nB: ______", ["It's on the table.", "It's very fast.", "Yes, it is.", "I think it's Ploy's."],
  "Whose = ของใคร ตอบด้วยชื่อเจ้าของ", {"A": "ทวนคำ on the table ตอบสถานที่", "B": "ตอบลักษณะ", "C": "ตอบ Yes ใช้กับคำถาม Whose ไม่ได้"},
  "Whose → เจ้าของ (Ploy's / mine) ตัดตัวที่ทวนคำและ Yes", S),
 ("A", 5, "Q3", "A: Would you mind keeping your voice down? I'm trying to read.\nB: ______", ["Oh, sorry. Of course not.", "Yes, I would. Sorry.", "I'm reading too.", "No, I wouldn't like to."],
  "Would you mind + V-ing ยอมทำต้องตอบ Of course not", {"B": "Yes, I would = รังเกียจ แต่ขอโทษ ขัดกัน", "C": "ทวนคำ read ไม่ได้ตอบคำขอ", "D": "wouldn't like to ใช้ตอบคำชวน"},
  "Would you mind → ยอม = Not at all / Of course not ตัด Yes", S),
 ("B", 6, "Q6", "A: I think we should ban plastic bags at school.\nB: ______ They're really bad for the environment.", ["I don't think so.", "I couldn't agree more.", "Neither do I.", "That's not true."],
  "ประโยคหลังสนับสนุนความเห็นของ A จึงเห็นด้วยอย่างมาก I couldn't agree more",
  {"A": "ไม่เห็นด้วย ขัดกับประโยคหลัง", "C": "ใช้เห็นด้วยกับประโยคปฏิเสธ แต่ A พูดบอกเล่า", "D": "ไม่เห็นด้วย ขัดกับประโยคหลัง"},
  "I couldn't agree more = เห็นด้วยที่สุด (รูปปฏิเสธแต่ความหมายบวก) ดูประโยคหลังช่องว่าสนับสนุนหรือค้าน", S),
]
U02_M = [
 ("C", 3, "Q1", "A: Where did you buy that backpack?\nB: ______", ["Last weekend.", "It was 500 baht.", "At the night market.", "Because it's cheap."],
  "Where ถามสถานที่", {"A": "ตอบเวลา", "B": "ตอบราคา", "D": "ตอบเหตุผล"}, "Where → สถานที่", S),
 ("A", 3, "Q5", "A: Thank you for helping me with my homework.\nB: ______", ["No problem. Any time.", "Never mind.", "I'm sorry to hear that.", "Help yourself."],
  "ตอบคำขอบคุณ No problem", {"B": "ตอบคำขอโทษ", "C": "ใช้กับข่าวร้าย", "D": "เชิญหยิบอาหาร"}, "Thank you → No problem / You're welcome", S),
 ("D", 4, "Q4", "A: Would you like to come to my birthday party on Saturday?\nB: ______ What time does it start?", ["I'm afraid I can't.", "Yes, I like parties.", "Happy birthday!", "I'd love to."],
  "ประโยคหลังถามเวลาเริ่ม แปลว่าจะไป จึงตอบรับ I'd love to", {"A": "ปฏิเสธ ขัดกับการถามเวลา", "B": "ตอบ Do you like", "C": "อวยพรวันเกิด ไม่ได้ตอบคำชวน"},
  "Would you like to...? = ชวน + ประโยคหลังช่องถามรายละเอียด → ตอบรับ", S),
 ("B", 4, "Q2", "A: Is the library open on Sundays?\nB: ______ It closes at 4 p.m., though.", ["No, it isn't.", "Yes, it is.", "It's a big library.", "I read on Sundays."],
  "ประโยคหลังบอกเวลาปิด (4 p.m.) แปลว่าเปิด จึงตอบ Yes, it is", {"A": "ถ้าไม่เปิดก็ไม่ต้องบอกเวลาปิด", "C": "ทวนคำ library ไม่ได้ตอบ", "D": "ทวนคำ Sundays ไม่ได้ตอบ"},
  "Is...? → Yes, it is / No, it isn't ดูประโยคหลังช่อง (closes at 4 = เปิด) ตัดตัวที่ทวนคำ", S),
 ("A", 4, "Q6", "A: I really enjoyed the movie.\nB: ______ The ending was amazing.", ["So did I.", "Neither did I.", "I don't think so.", "Me neither."],
  "A พูดบอกเล่าในอดีต B เห็นด้วย So did I", {"B": "ใช้กับประโยคปฏิเสธ", "C": "ไม่เห็นด้วย ขัดกับ The ending was amazing", "D": "ใช้กับประโยคปฏิเสธ"},
  "ประโยคบอกเล่า (enjoyed) + เห็นด้วย → So did I (ช่วยกริยาตามเวลา: did)", S),
 ("C", 5, "Q3", "A: Can I use your phone charger?\nB: ______ I need to charge my phone too.", ["Of course. Go ahead.", "Sure, here it is.", "Sorry, I'm using it right now.", "Yes, you can."],
  "ประโยคหลังบอกว่าต้องชาร์จโทรศัพท์เหมือนกัน จึงปฏิเสธ", {"A": "อนุญาต ขัดกับประโยคหลัง", "B": "อนุญาต ขัดกับประโยคหลัง", "D": "อนุญาต ขัดกับประโยคหลัง"},
  "ประโยคหลังช่องตัดสิน: need ... too = ต้องใช้เอง → ปฏิเสธสุภาพ (Sorry, ...)", S),
 ("D", 5, "Q1", "A: How often do you check your email?\nB: ______", ["For an hour.", "On my laptop.", "Since last year.", "Several times a day."],
  "How often ถามความถี่", {"A": "ตอบระยะเวลา", "B": "ตอบอุปกรณ์", "C": "ตอบจุดเริ่มต้น"}, "How often → ความถี่ (several times a day)", S),
 ("B", 6, "Q6", "A: Online classes are just as good as classes at school.\nB: ______ It's harder to concentrate at home.", ["I couldn't agree more.", "I'm not so sure about that.", "So do I.", "Yes, they are."],
  "ประโยคหลังบอกข้อเสียของเรียนออนไลน์ แปลว่าไม่เห็นด้วยกับ A", {"A": "เห็นด้วย ขัดกับประโยคหลัง", "C": "ใช้ตอบประโยคที่มีกริยา do ของผู้พูด", "D": "เห็นด้วย ขัดกับประโยคหลัง"},
  "ประโยคหลังช่องค้าน A → ไม่เห็นด้วยแบบสุภาพ I'm not so sure / I don't think so", S),
]

# ============================================================ U03 conversation fill
U03_RULES = {
    "D1": "ประโยคหลังช่องตัดสินคำตอบ: อ่านต่อ 1 ประโยคทุกครั้ง",
    "D2": "ช่องอยู่ก่อนคำตอบของอีกฝ่าย → หาคำถามที่ได้คำตอบนั้น (คำตอบเป็นเวลา → When / ราคา → How much)",
    "D3": "คำแสดงท่าทีต่อจากช่อง (but, so, Really?, Great) บอกว่าช่องยอมรับหรือปฏิเสธ",
    "D4": "บทบาท: แยกให้ออกว่าใครเป็นเจ้าหน้าที่ ใครเป็นลูกค้า ตัวลวงมักเป็นประโยคของอีกฝ่าย",
    "D5": "ตัดตัวที่ทวนคำจากบทสนทนาแต่ไม่ต่อเนื่อง และตัวที่ขัดกับข้อมูลที่บอกไปแล้ว",
}
PD1 = ("Officer: Good morning, Faculty of Science. [1]\nPloy: Hi. I'd like to ask about the open house next month.\n"
       "Officer: Sure. It's on Saturday, 14 March, from 9 a.m. to 3 p.m.\nPloy: [2]\nOfficer: No, you don't need to register. Just come to the main hall.\n"
       "Ploy: Great. [3]\nOfficer: Yes, there will be a short talk about the admission rounds at 10.\nPloy: [4] I'll bring my parents, too.\n"
       "Officer: [5] We look forward to seeing you.")
PD2 = ("Mew: Hey, Arm. Have you started the slides for our group project?\nArm: [1] I was busy with my part-time job.\n"
       "Mew: That's OK. We still have three days. [2]\nArm: Sure. I'll do the first half, and you can do the second half.\n"
       "Mew: Sounds fair. [3]\nArm: Let's meet at the library on Thursday to put everything together.\nMew: [4] I have a dance class until five.\n"
       "Arm: Then how about 5:30?\nMew: [5] See you then.")
PD3 = ("Staff: Hello. Can I help you?\nCustomer: Yes. I bought these earphones here last week, but the left side doesn't work.\n"
       "Staff: [1] Do you have the receipt?\nCustomer: [2]\nStaff: Thank you. Would you like a refund or a new pair?\n"
       "Customer: [3] I still like this model.\nStaff: No problem. [4]\nCustomer: Thanks. That was quick.")
U03_P = [
 ("PD1", "dialogue", "", PD1, [
  ("A", 2, "D4", 1, ["How can I help you?", "Goodbye.", "I'd like to ask a question.", "Who are you?"],
   "เจ้าหน้าที่รับสายแล้วถามว่าให้ช่วยอะไร พลอยจึงตอบว่าอยากถามเรื่องงานเปิดบ้าน", {"B": "ใช้ตอนวางสาย", "C": "เป็นประโยคของผู้โทร ไม่ใช่เจ้าหน้าที่", "D": "ไม่สุภาพ และพลอยไม่ได้ตอบชื่อ"},
   "บทบาท: เจ้าหน้าที่รับสาย → How can I help you? ตัดประโยคของผู้โทร", S),
  ("B", 3, "D2", 2, ["Is it free?", "Do I need to register first?", "What time is it now?", "I registered yesterday."],
   "เจ้าหน้าที่ตอบ No, you don't need to register แปลว่าพลอยถามเรื่องการลงทะเบียน", {"A": "คำตอบพูดถึงการลงทะเบียน ไม่ใช่ค่าใช้จ่าย", "C": "คำตอบไม่ใช่เวลา", "D": "ถ้าลงทะเบียนแล้ว เจ้าหน้าที่จะไม่ตอบว่าไม่ต้องลงทะเบียน"},
   "ช่องอยู่ก่อนคำตอบ → ดูคำตอบ (you don't need to register) แล้วหาคำถามที่ตรง: Do I need to register?", S),
  ("C", 3, "D2", 3, ["Is it on Sunday?", "I don't like talks.", "Will there be information about TCAS?", "Where do I park?"],
   "เจ้าหน้าที่ตอบว่ามีการบรรยายเรื่องรอบการรับสมัคร คำถามจึงถามเรื่องข้อมูล TCAS",
   {"A": "บอกไปแล้วว่าวันเสาร์ และคำตอบไม่ได้พูดถึงวัน", "B": "คำตอบขึ้นต้นด้วย Yes จึงต้องเป็นคำถาม", "D": "คำตอบไม่ได้พูดถึงที่จอดรถ"},
   "คำตอบ Yes, there will be a talk about admission → คำถาม Will there be...? เรื่องการรับสมัคร", S),
  ("D", 3, "D3", 4, ["That's too early.", "I'm not interested.", "Me neither.", "Perfect."],
   "พลอยพอใจ และบอกว่าจะพาผู้ปกครองมาด้วย", {"A": "ถ้าเช้าเกินไปจะไม่พาผู้ปกครองมา", "B": "ขัดกับที่จะพาผู้ปกครองมา", "C": "ใช้เห็นด้วยกับประโยคปฏิเสธ"},
   "ประโยคหลังช่องบอกว่าจะมา (I'll bring my parents) → ช่องต้องเป็นท่าทีบวก", S),
  ("A", 4, "D1", 5, ["That's a good idea.", "Sorry, parents can't come.", "You're welcome.", "Never mind."],
   "เจ้าหน้าที่เห็นด้วยที่จะพาผู้ปกครองมา และบอกว่ายินดีต้อนรับ", {"B": "ขัดกับ We look forward to seeing you", "C": "ใช้ตอบคำขอบคุณ พลอยยังไม่ได้ขอบคุณ", "D": "ใช้ตอบคำขอโทษ"},
   "ตอบคนที่เสนอจะทำอะไร (I'll bring...) → That's a good idea ประโยคหลังช่องยืนยันว่ายินดี", S)]),
 ("PD2", "dialogue", "", PD2, [
  ("B", 3, "D1", 1, ["Yes, I finished them.", "Not yet, sorry.", "I don't have a job.", "Yes, I'm busy."],
   "ประโยคหลังบอกว่ายุ่งกับงานพิเศษ และมิวตอบว่า That's OK แปลว่ายังไม่ได้เริ่ม", {"A": "ขัดกับ I was busy", "C": "ขัดกับ part-time job", "D": "Have you started? ตอบด้วย I'm busy ไม่ตรง"},
   "ประโยคหลังช่องให้เหตุผลว่ายุ่ง → ยังไม่ได้ทำ (Not yet)", S),
  ("C", 4, "D2", 2, ["Why are you busy?", "Did you like the job?", "Shall we divide the work?", "I'll do everything."],
   "อาร์มตอบว่าจะทำครึ่งแรก ให้มิวทำครึ่งหลัง แปลว่ามิวเสนอให้แบ่งงาน",
   {"A": "คำตอบไม่ได้บอกเหตุผล", "B": "คำตอบไม่ได้พูดถึงงานพิเศษ", "D": "ถ้ามิวทำทั้งหมด อาร์มจะไม่แบ่งครึ่ง"},
   "คำตอบ Sure + แบ่งงาน → ช่องคือข้อเสนอ Shall we divide...?", S),
  ("D", 4, "D2", 3, ["Who's in our group?", "I hate slides.", "Is it on Monday?", "When should we meet?"],
   "อาร์มตอบว่านัดเจอที่ห้องสมุดวันพฤหัส คำถามจึงถามว่าเจอกันเมื่อไร",
   {"A": "คำตอบไม่ใช่ชื่อคน", "B": "ขัดกับ Sounds fair", "C": "คำตอบไม่ได้ตอบ Yes/No"},
   "คำตอบเป็นวันและสถานที่นัด → When should we meet?", S),
  ("A", 5, "D1", 4, ["Could we make it a bit later?", "Thursday is perfect for me.", "I'm at the library now.", "Let's not meet."],
   "มิวมีเรียนเต้นถึง 5 โมง และอาร์มเสนอ 5.30 จึงเป็นการขอเลื่อนเวลา",
   {"B": "ถ้าเวลาเหมาะแล้ว อาร์มจะไม่เสนอเวลาใหม่", "C": "ไม่เกี่ยวกับเวลานัด", "D": "ขัดกับที่นัดกันต่อ"},
   "ดูทั้งประโยคหลังช่อง (เรียนถึงห้าโมง) และคำตอบ (how about 5:30) → ขอเลื่อนเวลา", S),
  ("B", 4, "D3", 5, ["That's too late.", "That works for me.", "I can't.", "Where?"],
   "มิวตอบรับเวลาใหม่ แล้วบอก See you then", {"A": "ขัดกับ See you then", "C": "ขัดกับ See you then", "D": "บอกสถานที่ไปแล้ว (ห้องสมุด)"},
   "ประโยคหลังช่อง See you then → ตอบรับ (That works for me / OK)", S)]),
 ("PD3", "dialogue", "", PD3, [
  ("C", 3, "D4", 1, ["Congratulations.", "That's great.", "I'm sorry about that.", "You're welcome."],
   "ลูกค้าบอกปัญหา พนักงานขอโทษก่อนถามใบเสร็จ", {"A": "ใช้กับข่าวดี", "B": "ปัญหาไม่ใช่เรื่องดี", "D": "ใช้ตอบคำขอบคุณ"},
   "ลูกค้าแจ้งปัญหา → พนักงานขอโทษ (I'm sorry about that)", S),
  ("D", 3, "D1", 2, ["No, I don't need it.", "I bought them last week.", "The receipt is broken.", "Yes, here it is."],
   "พนักงานตอบ Thank you แปลว่าลูกค้ายื่นใบเสร็จให้", {"A": "ถ้าไม่มีใบเสร็จ พนักงานจะไม่ขอบคุณ", "B": "บอกไปแล้ว และไม่ได้ตอบเรื่องใบเสร็จ", "C": "ใบเสร็จเสียไม่ได้ ทวนคำ receipt"},
   "ประโยคหลังช่อง Thank you → ยื่นของให้ (Yes, here it is)", S),
  ("A", 4, "D1", 3, ["A new pair, please.", "A refund, please.", "Neither, thanks.", "I'd like to buy two."],
   "ลูกค้าบอกว่ายังชอบรุ่นนี้ จึงขอเปลี่ยนเป็นคู่ใหม่", {"B": "ขอคืนเงิน ขัดกับ I still like this model", "C": "ขัดกับที่มาขอเปลี่ยน", "D": "ไม่ได้ตอบคำถามว่าคืนเงินหรือเปลี่ยน"},
   "คำถาม A or B → เลือกหนึ่งอย่าง ประโยคหลังช่อง (ยังชอบรุ่นนี้) ตัดสินว่าเลือกของใหม่", S),
  ("B", 4, "D1", 4, ["Please come back next month.", "Here's a new pair. I've tested them for you.", "I'm afraid we're closed.", "That will be 300 baht."],
   "ลูกค้าบอก That was quick แปลว่าได้ของใหม่ทันที", {"A": "ขัดกับ That was quick", "C": "ขัดกับ No problem และ That was quick", "D": "เปลี่ยนสินค้าที่เสียไม่ต้องจ่ายเพิ่ม"},
   "ประโยคหลังช่อง That was quick → ได้ของทันที", S)]),
]
MD1 = ("Student: Excuse me, Ajarn. [1]\nTeacher: Of course. What is it?\n"
       "Student: I'm thinking of applying for the exchange program in Japan, but I'm worried about my grades.\nTeacher: [2] Your grades are good enough.\n"
       "Student: Really? [3]\nTeacher: You need a recommendation letter and an essay of about 500 words.\nStudent: [4]\n"
       "Teacher: Sure. Send me your essay by Friday, and I'll give you some comments.")
MD2 = ("Receptionist: Good afternoon, Green Leaf Hostel.\nGuest: Hi. [1]\nReceptionist: For which dates?\n"
       "Guest: The 20th and 21st of this month, for two people.\nReceptionist: [2] We have a room with two beds for 900 baht a night.\n"
       "Guest: [3]\nReceptionist: Yes, breakfast is included.\nGuest: Great. I'll take it. [4]\nReceptionist: No, you can pay when you arrive.")
U03_M = [
 ("MD1", "dialogue", "", MD1, [
  ("C", 3, "D2", 1, ["I'm busy now.", "See you later.", "Could I ask you something?", "Thank you for your help."],
   "อาจารย์ตอบ Of course. What is it? แปลว่านักเรียนขอถามอะไรบางอย่าง", {"A": "เป็นประโยคที่อาจารย์ควรพูด", "B": "ใช้ตอนลา", "D": "ยังไม่ได้รับความช่วยเหลือ"},
   "คำตอบ Of course. What is it? → ช่องคือคำขอ (Could I ask...?)", S),
  ("A", 4, "D1", 2, ["Don't worry too much.", "I'm sorry to hear that.", "Congratulations.", "You should give up."],
   "อาจารย์บอกต่อว่าเกรดดีพอ จึงปลอบไม่ให้กังวล", {"B": "แสดงความเสียใจ ขัดกับที่บอกว่าเกรดดีพอ", "C": "ยังไม่มีข่าวดี", "D": "ขัดกับ Your grades are good enough"},
   "ประโยคหลังช่องบอกว่าเกรดดีพอ → ปลอบ (Don't worry)", S),
  ("D", 4, "D2", 3, ["Where is Japan?", "My grades are bad.", "I don't want to go.", "What else do I need to apply?"],
   "อาจารย์ตอบว่าต้องมีจดหมายแนะนำและเรียงความ คำถามจึงถามว่าต้องใช้อะไรอีก",
   {"A": "คำตอบไม่ได้บอกสถานที่", "B": "ขัดกับ Really? ที่แสดงความดีใจ", "C": "ขัดกับที่กำลังถามเรื่องสมัคร"},
   "คำตอบเป็นรายการเอกสาร → What else do I need?", S),
  ("B", 5, "D2", 4, ["I don't like writing.", "Could you check my essay before I send it?", "500 words is too short.", "Thank you. Goodbye."],
   "อาจารย์ตอบ Sure และให้ส่งเรียงความมาให้ดู แปลว่านักเรียนขอให้ช่วยตรวจ",
   {"A": "อาจารย์จะไม่ตอบ Sure", "C": "อาจารย์จะไม่ตอบ Sure และให้ส่งมา", "D": "ถ้าลาแล้ว อาจารย์จะไม่ให้ส่งงาน"},
   "คำตอบ Sure + Send me your essay → ช่องคือคำขอ (Could you check...?)", S)]),
 ("MD2", "dialogue", "", MD2, [
  ("A", 3, "D4", 1, ["I'd like to book a room.", "I'd like to check out.", "How are you?", "I'm a receptionist."],
   "พนักงานถาม For which dates? แปลว่าแขกต้องการจองห้อง", {"B": "check out ทำตอนพักอยู่แล้ว และไม่ถามวันที่", "C": "พนักงานไม่ได้ตอบ Fine", "D": "ผู้พูดเป็นแขก ไม่ใช่พนักงาน"},
   "คำถามถัดไป For which dates? → จองห้อง (book a room)", S),
  ("C", 4, "D1", 2, ["Sorry, we're full.", "Two people is too many.", "Let me check.", "Goodbye."],
   "พนักงานตรวจห้องว่างก่อนบอกว่ามีห้องสองเตียง", {"A": "ขัดกับที่บอกว่ามีห้องให้", "B": "ขัดกับที่มีห้องสองเตียง", "D": "บทสนทนายังไม่จบ"},
   "ประโยคหลังช่องบอกว่ามีห้อง → ช่องคือขั้นตอนก่อนหน้า (Let me check)", S),
  ("D", 4, "D2", 3, ["That's too cheap.", "I don't eat breakfast.", "Two beds, please.", "Does that include breakfast?"],
   "พนักงานตอบ Yes, breakfast is included คำถามจึงถามเรื่องอาหารเช้า", {"A": "พนักงานจะไม่ตอบเรื่องอาหารเช้า", "B": "ไม่ใช่คำถาม", "C": "พนักงานบอกไปแล้วว่ามีห้องสองเตียง"},
   "คำตอบ Yes, breakfast is included → คำถาม Does it include breakfast?", S),
  ("B", 5, "D2", 4, ["Can I cancel it?", "Do I need to pay now?", "Where is the hostel?", "Is it free?"],
   "พนักงานตอบว่าจ่ายตอนมาถึงได้ คำถามจึงถามว่าต้องจ่ายตอนนี้ไหม", {"A": "คำตอบไม่ได้พูดถึงการยกเลิก", "C": "คำตอบไม่ใช่สถานที่", "D": "บอกราคาไปแล้ว"},
   "คำตอบ No, you can pay when you arrive → Do I need to pay now?", S)]),
]

# ============================================================ U04 text completion 1
U04_RULES = {
    "T1": "เวลาของทั้งย่อหน้า: ย่อหน้าเล่าอดีต (last year, at first) → กริยาอดีต · since → has/have + V3 · will → V1",
    "W1": "ตำแหน่งคำ: the/a/possessive + ___ → คำนาม · so/very/more + ___ → คำคุณศัพท์ · กริยา + กรรม + ___ → คำวิเศษณ์",
    "S1": "ประธาน-กริยา: Every / Each / The amount of → เอกพจน์ · ประธานพหูพจน์ (people, students) → ไม่เติม s",
    "P1": "passive: ประธานถูกกระทำ หรือมี by → be + V3 (was given, is designed, will be held)",
    "G1": "กริยาตามด้วย V-ing หรือ to V: suggest / avoid / finish + V-ing · decide / plan / want + to V · and เชื่อมกริยารูปเดียวกัน",
}
PT1 = ("Last year, our school [1] a recycling project. Every class [2] a box for paper and plastic bottles. At first, many students did not take it [3]. "
       "Some of them threw everything into the same box. So the student council [4] posters to explain the rules. They also gave a small prize to the class that [5] the most. "
       "After three months, the amount of waste from the school [6] by almost half. The project was so [7] that the city has asked other schools to copy it.")
PT2 = ("Many teenagers find it hard to get enough sleep. Doctors say that people aged 13 to 18 [1] eight to ten hours of sleep every night. "
       "However, a survey of 2,000 Thai students [2] that most of them sleep only six hours. One reason is that students often [3] their phones in bed. "
       "The light from the screen makes it [4] for the brain to fall asleep. Lack of sleep can affect students' [5] in class. "
       "Students who are tired find it hard to concentrate and [6] information. Experts suggest [7] phones outside the bedroom.")
U04_P = [
 ("PT1", "article", "", PT1, [
  ("A", 2, "T1", 1, ["started", "starts", "has started", "will start"], "Last year บอกอดีต ใช้ started",
   {"B": "ปัจจุบัน ขัดกับ Last year", "C": "has + V3 ใช้กับ last year ไม่ได้", "D": "อนาคต ขัดกับ Last year"}, "คำบอกเวลาต้นย่อหน้า Last year → V2 ทั้งย่อหน้า", S),
  ("B", 3, "P1", 2, ["were given", "was given", "give", "giving"], "Every class เป็นเอกพจน์และถูกแจกกล่อง ใช้ was given",
   {"A": "were ใช้กับพหูพจน์ แต่ Every class เป็นเอกพจน์", "C": "active ห้องเรียนเป็นผู้ให้ไม่ได้ และเวลาไม่ตรง", "D": "V-ing เป็นกริยาแท้ไม่ได้"},
   "Every + เอกพจน์ → was ไม่ใช่ were และห้องเรียนถูกแจก → passive", S),
  ("C", 3, "W1", 3, ["serious", "seriousness", "seriously", "more serious"], "take it ___ ขยายกริยา take ต้องใช้คำวิเศษณ์ seriously",
   {"A": "คำคุณศัพท์ ขยายกริยาไม่ได้", "B": "คำนาม", "D": "คำคุณศัพท์ขั้นกว่า"}, "กริยา + กรรม + ___ → คำวิเศษณ์ (-ly)", S),
  ("D", 3, "T1", 4, ["make", "makes", "making", "made"], "ย่อหน้าเล่าเรื่องในอดีต (threw) จึงใช้ made",
   {"A": "ปัจจุบัน ไม่เข้ากับย่อหน้าอดีต", "B": "ปัจจุบัน ไม่เข้ากับย่อหน้าอดีต", "C": "V-ing เป็นกริยาแท้ไม่ได้"}, "ประโยครอบ ๆ เป็นอดีต (threw, gave) → V2", S),
  ("A", 4, "T1", 5, ["collected", "collecting", "collection", "collects"], "the class that ___ the most ต้องเป็นกริยา และเป็นอดีตเหมือนทั้งย่อหน้า",
   {"B": "V-ing ใช้หลัง that เป็นกริยาแท้ไม่ได้", "C": "คำนาม", "D": "ปัจจุบัน ไม่เข้ากับ gave"}, "that + ___ + the most → ต้องเป็นกริยาแท้ + ย่อหน้าอดีต → V2", S),
  ("B", 5, "P1", 6, ["reduce", "was reduced", "has reducing", "reduces"], "ปริมาณขยะถูกลด (by almost half) ใช้ passive อดีต was reduced",
   {"A": "active และเป็นปัจจุบัน", "C": "ผิดไวยากรณ์ (has ต้องตามด้วย V3)", "D": "active ปริมาณขยะลดเองไม่ได้ในประโยคนี้ และเป็นปัจจุบัน"},
   "ประธาน The amount ... ถูกลด + by + ตัวเลข → was + V3", S),
  ("C", 4, "W1", 7, ["success", "succeed", "successful", "successfully"], "so + ___ + that ต้องใช้คำคุณศัพท์ successful",
   {"A": "คำนาม", "B": "กริยา", "D": "คำวิเศษณ์ ใช้หลัง was ไม่ได้"}, "was so ___ that → คำคุณศัพท์", S)]),
 ("PT2", "article", "", PT2, [
  ("D", 3, "S1", 1, ["needs", "needing", "is needed", "need"], "people เป็นพหูพจน์ และเป็นความจริงทั่วไป ใช้ need",
   {"A": "เติม s ใช้กับเอกพจน์", "B": "V-ing เป็นกริยาแท้ไม่ได้", "C": "passive ความหมายผิด"}, "ประธาน people (พหูพจน์) → ไม่เติม s", S),
  ("A", 3, "T1", 2, ["showed", "show", "showing", "were shown"], "ประธานคือ a survey (เอกพจน์) และการสำรวจทำไปแล้ว ใช้ showed",
   {"B": "ไม่เติม s ใช้กับพหูพจน์ ผันตาม students ซึ่งอยู่ในวลีคั่น", "C": "V-ing เป็นกริยาแท้ไม่ได้", "D": "passive และพหูพจน์"},
   "ตัดวลี of 2,000 Thai students ออก → a survey (เอกพจน์) ตัดรูปพหูพจน์", S),
  ("B", 3, "S1", 3, ["uses", "use", "used to using", "using"], "students เป็นพหูพจน์ และ often บอกนิสัย ใช้ use",
   {"A": "เติม s ใช้กับเอกพจน์", "C": "ผิดไวยากรณ์", "D": "V-ing เป็นกริยาแท้ไม่ได้"}, "often + ประธานพหูพจน์ → V1 ไม่เติม s", S),
  ("C", 4, "W1", 4, ["difficulty", "difficultly", "more difficult", "difficulties"], "makes it + คำคุณศัพท์ + for... ใช้ more difficult",
   {"A": "คำนาม", "B": "ไม่มีคำนี้ใช้", "D": "คำนามพหูพจน์"}, "make it + ___ + for/to → คำคุณศัพท์", S),
  ("D", 4, "W1", 5, ["perform", "performing", "performed", "performance"], "หลัง students' (ของนักเรียน) ต้องเป็นคำนาม performance",
   {"A": "กริยา", "B": "V-ing ไม่ใช้หลังคำแสดงความเป็นเจ้าของในความหมายนี้", "C": "กริยาช่อง 2/3"}, "possessive (students') + ___ → คำนาม (-ance / -ment / -tion)", S),
  ("A", 5, "G1", 6, ["remember", "remembering", "remembered", "remembers"], "find it hard to concentrate and ___ → and เชื่อมกริยารูปเดียวกับ concentrate (to + V1)",
   {"B": "ไม่ขนานกับ concentrate", "C": "ไม่ขนานกับ concentrate", "D": "ไม่ขนานกับ concentrate"}, "and เชื่อมสองสิ่งรูปเดียวกัน: to concentrate and (to) remember", S),
  ("B", 5, "G1", 7, ["to leave", "leaving", "leave", "left"], "suggest ตามด้วย V-ing: suggest leaving",
   {"A": "suggest ไม่ตามด้วย to V", "C": "suggest ไม่ตามด้วย V1 โดยตรงในประโยคนี้", "D": "ไม่ใช่รูปที่ใช้หลัง suggest"}, "suggest / avoid / finish / enjoy + V-ing", S)]),
]
MT1 = ("The Chiang Mai Flower Festival [1] every February since 1977. Thousands of tourists [2] the city to see the parade of flower-covered floats. "
       "Each float [3] by a local community or company, and it can take weeks to build. The decorations are made almost [4] from fresh flowers. "
       "This year, the festival committee decided [5] a new rule: no plastic decorations on the floats. The decision was [6] by most visitors, "
       "although some float makers said it made their work more [7]. The festival will [8] on the first weekend of February next year.")
U04_M = [
 ("MT1", "article", "", MT1, [
  ("C", 4, "P1", 1, ["is held", "held", "has been held", "holds"], "since 1977 + งานถูกจัด → present perfect passive has been held",
   {"A": "ปัจจุบันใช้กับ since ไม่ได้", "B": "ขาด be และใช้กับ since ไม่ได้", "D": "active งานจัดตัวเองไม่ได้"}, "since → has been + V3 เมื่อประธานถูกกระทำ", S),
  ("A", 3, "S1", 2, ["visit", "visits", "visiting", "visitor"], "tourists พหูพจน์ ความจริงทั่วไป ใช้ visit",
   {"B": "เติม s ใช้กับเอกพจน์", "C": "V-ing เป็นกริยาแท้ไม่ได้", "D": "คำนาม"}, "ประธานพหูพจน์ → V1 ไม่เติม s", S),
  ("D", 4, "P1", 3, ["design", "designs", "designing", "is designed"], "รถบุปผชาติถูกออกแบบ (by a local community) ใช้ is designed",
   {"A": "active", "B": "active รถออกแบบเองไม่ได้", "C": "V-ing เป็นกริยาแท้ไม่ได้"}, "มี by + ผู้ทำ → be + V3", S),
  ("B", 4, "W1", 4, ["entire", "entirely", "entirety", "more entire"], "almost ___ from... ขยายกริยา made ใช้คำวิเศษณ์ entirely",
   {"A": "คำคุณศัพท์", "C": "คำนาม", "D": "ผิดรูป"}, "ขยายกริยา (made) → -ly", S),
  ("A", 4, "G1", 5, ["to introduce", "introducing", "introduce", "introduced"], "decide ตามด้วย to V",
   {"B": "decide ไม่ตามด้วย V-ing", "C": "ขาด to", "D": "ไม่ใช่รูปหลัง decide"}, "decide / plan / want / agree + to V", S),
  ("C", 5, "P1", 6, ["welcome", "welcoming", "welcomed", "welcomes"], "การตัดสินใจถูกต้อนรับ (by most visitors) was + V3",
   {"A": "หลัง was ต้องเป็น V3 ใน passive", "B": "was welcoming ความหมายผิด", "D": "หลัง was ใช้ไม่ได้"}, "was + ___ + by → V3", S),
  ("D", 5, "W1", 7, ["expense", "expensively", "expenses", "expensive"], "made their work more + คำคุณศัพท์ expensive",
   {"A": "คำนาม", "B": "คำวิเศษณ์", "C": "คำนามพหูพจน์"}, "make + กรรม + more ___ → คำคุณศัพท์", S),
  ("B", 5, "P1", 8, ["held", "be held", "holding", "holds"], "will + be + V3 เพราะงานถูกจัด",
   {"A": "หลัง will ต้องเป็น V1 หรือ be + V3", "C": "หลัง will ใช้ V-ing ไม่ได้ในประโยคนี้", "D": "หลัง will ไม่เติม s"}, "will + ___ + ไม่มีกรรม → be + V3", S)]),
]

write(ROOT, "U02", U02_RULES, sentence_items("UNI-U02", "P", "conversation", "question_response", U02_P),
      sentence_items("UNI-U02", "M", "conversation", "question_response", U02_M),
      "timed: 8 items, 8 min 0 s total (1 min per item, the TGAT1 pace); pass 6/8")
write(ROOT, "U03", U03_RULES, group_sets("UNI-U03", "P", "conversation", U03_P, True), group_sets("UNI-U03", "M", "conversation", U03_M, True),
      "timed: 2 dialogues, 8 items, 8 min 0 s total (1 min per item, the TGAT1 pace); pass 6/8", groups=True)
write(ROOT, "U04", U04_RULES, group_sets("UNI-U04", "P", "reading", U04_P, True), group_sets("UNI-U04", "M", "reading", U04_M, True),
      "timed: 1 text, 8 items, 8 min 0 s total (1 min per item, the TGAT1 pace); pass 6/8", groups=True)
