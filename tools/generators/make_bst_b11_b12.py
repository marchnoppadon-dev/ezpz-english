"""TOEIC Booster B11 (Part 7 words in context), B12 (Part 5 traps). Usage: python -X utf8 <this> <repo root>"""
import sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from bt_common import p5, p7, write

ROOT = sys.argv[1]
S, N, M, T = "solve", "narrow", "meaning", "strategy"

B11_RULES = {
    "W1": "คำที่ถามมักเป็นคำง่ายที่มีความหมายที่สอง: address = จัดการ · cover = รวม / จ่าย · run = บริหาร · carry = มีขาย · figures = ตัวเลข · hold = จุ · post = ติดประกาศ",
    "W2": "แทนแต่ละตัวเลือกลงในประโยคแล้วอ่านใหม่ ตัวที่ความหมายประโยคไม่เปลี่ยนคือคำตอบ",
    "W3": "ตัวลวงคือความหมายแรกที่เรารู้จัก (address = ที่อยู่ · run = วิ่ง · carry = แบก)",
    "W4": "ชุดเดียวกันมีข้อ purpose / detail ด้วย: purpose อยู่ 1–2 ประโยคแรก",
}
B11_P = [
 ("G1", [("email", "To: Daniel Tan | From: Olivia Grant | Subject: Conference hall rental",
   "Dear Mr. Tan,\nThank you for your interest in renting our conference hall for your company's annual meeting. The rental fee of $1,500 covers the use of the hall, chairs and tables, and a basic sound system. Catering is not included, but we can recommend several local companies that regularly work at events here. Please note that the hall can hold up to 250 guests. If you have any further questions, I will be happy to address them during your site visit on Monday.\nBest regards,\nOlivia Grant, Event Coordinator")], [
  ("A", 5, "W4", "Why did Ms. Grant write to Mr. Tan?", ["To provide information about a rental", "To cancel a reservation", "To invite him to an annual meeting", "To recommend a catering company"], "ตอบความสนใจเช่าห้องประชุม + ให้รายละเอียด",
   {"B": "ไม่ได้ยกเลิก", "C": "งานประชุมเป็นของบริษัท Mr. Tan", "D": "แนะนำได้ แต่ไม่ใช่จุดประสงค์หลัก"}, "purpose → ประโยค Thank you for your interest in...", S, "purpose"),
  ("B", 6, "W1", "The word \"covers\" in paragraph 1, line 2, is closest in meaning to", ["protects", "includes", "hides", "reports on"], "ค่าเช่ารวมการใช้ห้อง เก้าอี้ เครื่องเสียง",
   {"A": "ความหมายแรก (ปกป้อง)", "C": "คลุม / ซ่อน", "D": "ทำข่าว"}, "fee covers + รายการ = includes", M, "vocabulary"),
  ("C", 6, "W1", "The word \"hold\" in paragraph 1, line 4, is closest in meaning to", ["grab", "delay", "accommodate", "own"], "ห้องจุได้ 250 คน", {"A": "จับ", "B": "ชะลอ (hold up)", "D": "เป็นเจ้าของ"}, "hall can hold + จำนวนคน = accommodate", M, "vocabulary"),
  ("D", 6, "W3", "The word \"address\" in paragraph 1, line 5, is closest in meaning to", ["write a location on", "give a speech to", "send to", "deal with"], "ตอบคำถาม = จัดการกับคำถาม",
   {"A": "ความหมายที่อยู่", "B": "กล่าวปราศรัย", "C": "ส่งไปที่"}, "address + questions / concerns = deal with", M, "vocabulary")]),
 ("G2", [("article", "Hartwell Foods to Expand",
   "Hartwell Foods, which runs twelve supermarkets in the northern region, announced yesterday that it will open three new stores next year. The company's sales figures for the past year rose by 18 percent, largely because of the success of its own brand of ready-made meals. The new stores will carry a wider range of organic products, according to CEO Nadia Bell. \"Customers are asking for healthier options,\" Bell said. \"We intend to meet that demand.\"")], [
  ("A", 6, "W1", "The word \"runs\" in paragraph 1, line 1, is closest in meaning to", ["manages", "races", "flows", "costs"], "บริหารซูเปอร์มาร์เก็ต 12 แห่ง", {"B": "ความหมายแรก (วิ่ง / แข่ง)", "C": "ไหล", "D": "มีราคา"}, "company runs stores = manages / operates", M, "vocabulary"),
  ("B", 6, "W1", "The word \"figures\" in paragraph 1, line 2, is closest in meaning to", ["shapes", "numbers", "people", "drawings"], "sales figures = ตัวเลขยอดขาย", {"A": "รูปร่าง", "C": "บุคคลสำคัญ", "D": "ภาพวาด"}, "sales figures = sales numbers", M, "vocabulary"),
  ("C", 7, "W3", "The word \"carry\" in paragraph 1, line 4, is closest in meaning to", ["lift", "transport", "stock", "support"], "ร้านจะมีสินค้าออร์แกนิกขาย", {"A": "ยก", "B": "ขนส่ง", "D": "รองรับน้ำหนัก"}, "store carries products = stocks / sells", M, "vocabulary"),
  ("D", 6, "W4", "What is mentioned as a reason for Hartwell's growth?", ["Lower prices", "New store locations", "Online ordering", "Its own brand of ready-made meals"], "largely because of the success of its own brand of ready-made meals",
   {"A": "ไม่ได้กล่าวถึง", "B": "ร้านใหม่เป็นแผนอนาคต", "C": "ไม่ได้กล่าวถึง"}, "reason → because of", S, "detail")]),
 ("G3", [("notice", "Notice to Tenants",
   "The building management will conduct its annual fire safety inspection on April 9. Inspectors will need access to every unit between 9 a.m. and 4 p.m. If you will not be home, please leave a key with the front desk. The inspection should take no more than fifteen minutes per unit. We appreciate your cooperation and will post the results in the lobby once they are available.")], [
  ("A", 6, "W1", "The word \"conduct\" in paragraph 1, line 1, is closest in meaning to", ["carry out", "lead an orchestra", "behave", "transmit electricity"], "conduct an inspection = ดำเนินการตรวจ", {"B": "ควบคุมวงดนตรี", "C": "ประพฤติ", "D": "นำไฟฟ้า"}, "conduct + inspection / survey = carry out", M, "vocabulary"),
  ("B", 5, "W4", "What are tenants asked to do if they will be away?", ["Call the inspectors", "Leave a key", "Reschedule the inspection", "Post a notice"], "please leave a key with the front desk",
   {"A": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "ฝ่ายอาคารจะติดผล"}, "asked to do → please...", S, "detail"),
  ("C", 6, "W2", "The word \"appreciate\" in paragraph 1, line 4, is closest in meaning to", ["increase in value", "fully understand", "are thankful for", "evaluate"], "appreciate your cooperation = ขอบคุณที่ให้ความร่วมมือ",
   {"A": "มูลค่าเพิ่ม", "B": "เข้าใจอย่างลึกซึ้ง", "D": "ประเมิน"}, "We appreciate your... = We are thankful for your...", M, "vocabulary"),
  ("D", 6, "W1", "The word \"post\" in paragraph 1, line 5, is closest in meaning to", ["mail", "assign", "delay", "display"], "ติดผลไว้ที่ล็อบบี้", {"A": "ส่งไปรษณีย์", "B": "มอบหมายตำแหน่ง", "C": "เลื่อน (postpone)"}, "post + in the lobby = display", M, "vocabulary")]),
]
B11_M = [
 ("G1", [("email", "To: Sales team | From: Marcus | Subject: Sanwa Electronics",
   "Hi team,\nOur client, Sanwa Electronics, has asked us to cover the cost of shipping the replacement parts, since the original parts were damaged in our warehouse. I think this is a fair request. Please process the order today and charge the shipping to our account. Also, could someone check our stock? The warehouse may be running low on the model X2 cables.\nThanks,\nMarcus")], [
  ("A", 6, "W1", "The word \"cover\" in paragraph 1, line 1, is closest in meaning to", ["pay for", "hide", "report on", "protect"], "cover the cost = จ่ายค่าใช้จ่าย", {"B": "ซ่อน", "C": "ทำข่าว", "D": "ปกป้อง"}, "cover the cost = pay for", M, "vocabulary"),
  ("B", 5, "W4", "Why does Sanwa Electronics want the shipping paid?", ["It ordered extra parts", "The original parts were damaged", "It is a new client", "The parts arrived late"], "since the original parts were damaged in our warehouse",
   {"A": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "since = because", S, "detail"),
  ("C", 6, "W1", "The word \"process\" in paragraph 1, line 3, is closest in meaning to", ["change", "think about", "handle", "display"], "process the order = ดำเนินการคำสั่งซื้อ", {"A": "เปลี่ยน", "B": "คิด", "D": "แสดง"}, "process an order = handle", M, "vocabulary"),
  ("D", 7, "W2", "The phrase \"running low on\" in paragraph 1, line 4, is closest in meaning to", ["hurrying to", "operating", "selling quickly", "almost out of"], "ใกล้หมด", {"A": "รีบ", "B": "ดำเนินการ", "C": "ขายเร็ว"}, "running low on = almost out of", M, "vocabulary")]),
 ("G2", [("job_posting", "Assistant Store Manager – Lakeside Branch",
   "We are looking for an energetic person to help run our busy downtown store. Duties include training new staff, managing the weekly schedule, and handling customer issues. Candidates should have at least two years of retail experience. This is a full-time position with a competitive salary and generous benefits.")], [
  ("B", 5, "W3", "The word \"run\" in paragraph 1, line 1, is closest in meaning to", ["jog", "manage", "extend", "campaign"], "help run the store = ช่วยบริหาร", {"A": "วิ่ง", "C": "ขยาย", "D": "ลงสมัคร (run for)"}, "run + store = manage", M, "vocabulary"),
  ("D", 6, "W4", "What is NOT mentioned as a duty?", ["Training staff", "Managing a schedule", "Handling customer issues", "Ordering stock"], "หน้าที่ 3 อย่าง ไม่มีการสั่งสินค้า",
   {"A": "training new staff", "B": "managing the weekly schedule", "C": "handling customer issues"}, "NOT → ตัดทีละตัว", S, "not_true"),
  ("A", 7, "W1", "The word \"competitive\" in paragraph 1, line 4, is closest in meaning to", ["attractive", "aggressive", "athletic", "racing"], "competitive salary = เงินเดือนที่ดี สู้ตลาดได้", {"B": "ก้าวร้าว", "C": "นักกีฬา", "D": "แข่ง"}, "competitive salary / price = attractive", M, "vocabulary"),
  ("C", 6, "W1", "The word \"generous\" in paragraph 1, line 4, is closest in meaning to", ["kind-hearted", "honest", "large", "expensive"], "generous benefits = สวัสดิการมาก", {"A": "ใจดี (ใช้กับคน)", "B": "ซื่อสัตย์", "D": "แพง"}, "generous + benefits / discount = large", M, "vocabulary")]),
]
B11_SHEET = """
# B11 เอกสารสรุป: Part 7 คำศัพท์ในบริบท (closest in meaning)

**ข้อแบบนี้มี 2–4 ข้อต่อชุด Part 7** และคำที่ถามมักเป็นคำง่ายที่มีความหมายที่สอง

| คำ | ความหมายแรก (ตัวลวง) | ความหมายในธุรกิจ |
|---|---|---|
| address | ที่อยู่ | deal with (address concerns) |
| cover | คลุม / ปกป้อง | include / pay for |
| run | วิ่ง | manage / operate |
| carry | แบก | stock / sell |
| figures | รูปร่าง | numbers |
| hold | ถือ | accommodate (จุ) |
| post | ส่งไปรษณีย์ | display (ติดประกาศ) |
| conduct | ควบคุมวง | carry out |
| process | กระบวนการ | handle (process an order) |
| competitive | แข่งขัน | attractive (competitive salary) |
| generous | ใจดี | large (generous benefits) |
| appreciate | ชื่นชม / มูลค่าเพิ่ม | be thankful for |

## วิธีทำ (W2)
1. กลับไปอ่านประโยคที่มีคำนั้นทั้งประโยค
2. แทนตัวเลือกทีละตัวลงไปแทนคำนั้น
3. ตัวที่ประโยคยังมีความหมายเดิมและเป็นธรรมชาติ = คำตอบ

## ทริค
ถ้าตัวเลือกหนึ่งคือ "ความหมายแรก" ที่ทุกคนรู้ (run = วิ่ง) มักเป็นตัวลวง
"""
B11_VIDEO = """
# B11 วิดีโอ: "run ไม่ได้แปลว่าวิ่ง: ข้อ closest in meaning" (ยาวประมาณ 8 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย การ์ด 2 ด้าน (ความหมายแรก / ความหมายธุรกิจ)
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 3 เอกสาร

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "Hartwell runs twelve supermarkets ซูเปอร์มาร์เก็ตไม่ได้วิ่ง" | การ์ด run |
| 0:40–3:00 | 12 คำที่ออกบ่อย (W1, W3) | พลิกการ์ดทีละใบ | ตาราง |
| 3:00–4:00 | วิธีแทนคำ (W2) | แทนทีละตัวแล้วอ่านใหม่ | ประโยคเปลี่ยนคำ |
| 4:00–7:20 | สาธิต 2 เอกสาร | ทำ G1 และ G2 | เอกสารเต็ม |
| 7:20–8:00 | สรุป | "ความหมายแรกมักเป็นตัวลวง แทนคำแล้วอ่านใหม่" | ปุ่ม "เริ่มแบบฝึก" |
"""

# ============================================================ B12 Part 5 traps
B12_RULES = {
    "P1": "สรรพนาม: themselves / herself (ทำเอง, กรรมเป็นคนเดียวกับประธาน) · their own + คำนาม · theirs / hers (แทนคำนาม ไม่มีคำนามตาม)",
    "P2": "ประธานยาว: กริยาตามคำนามหลัก (The list of suppliers is) · Each of + พหูพจน์ → is · The number of → has · A number of → have · results → were",
    "P3": "เปรียบเทียบ: ขั้นกว่า + than · as ... as · the most / by far the most · The + ขั้นกว่า ..., the + ขั้นกว่า ...",
    "P4": "another + เอกพจน์ (อีกอันหนึ่ง) · other + พหูพจน์ · others (คนอื่น ๆ ไม่มีคำนามตาม) · the other (อีกอันที่เหลือ)",
    "P5": "รูปกริยาตามกริยาหลัก: suggest / avoid + V-ing · allow someone to V · make someone V1",
}
B12_P = [
 ("A", 5, "P2", "The list of approved suppliers ______ updated every month.", ["is", "are", "were", "be"], "คำนามหลักคือ The list (เอกพจน์)", {"B": "ดูผิดที่ suppliers", "C": "พหูพจน์และอดีต", "D": "ไม่ผัน"}, "The ___ of + พหูพจน์ → กริยาตามคำแรก", S),
 ("B", 5, "P1", "The new employees introduced ______ at the start of the meeting.", ["them", "themselves", "their", "theirs"], "แนะนำตัวเอง (ประธานกับกรรมเป็นคนเดียวกัน) → themselves",
  {"A": "them = คนอื่น", "C": "ต้องตามด้วยคำนาม", "D": "ของพวกเขา"}, "ประธาน = กรรม → -self / -selves", S),
 ("C", 6, "P3", "This year's conference was ______ than last year's.", ["much well attended", "more better attended", "better attended", "best attended"], "เปรียบเทียบ 2 ปี + than → better attended",
  {"A": "ไม่ใช่ขั้นกว่า", "B": "ขั้นกว่าซ้อน 2 ชั้น", "D": "ขั้นสุดใช้กับ than ไม่ได้"}, "than → ขั้นกว่า (well → better)", S),
 ("D", 6, "P5", "The manager suggested ______ the launch until the spring.", ["postpone", "to postpone", "postponed", "postponing"], "suggest + V-ing", {"A": "ผิดรูป", "B": "suggest ไม่ตามด้วย to V", "C": "ผิดรูป"}, "suggest / recommend / avoid / consider + V-ing", S),
 ("A", 6, "P2", "Each of the applicants ______ required to submit two references.", ["is", "are", "were", "have"], "Each of + พหูพจน์ → กริยาเอกพจน์", {"B": "ดูผิดที่ applicants", "C": "พหูพจน์", "D": "พหูพจน์และผิดโครงสร้าง"}, "each / every / one of → is", S),
 ("B", 6, "P4", "One printer is in the lobby, and ______ is in the copy room.", ["other", "another", "others", "the others"], "อีกเครื่องหนึ่ง (เอกพจน์ ไม่ระบุ) → another",
  {"A": "other ต้องตามด้วยคำนาม", "C": "พหูพจน์", "D": "พหูพจน์"}, "เอกพจน์ไม่มีคำนามตาม + is → another", N),
 ("C", 6, "P1", "Ms. Kwan prefers to book her flights ______ rather than through the travel office.", ["her", "hers", "herself", "she"], "จองเองโดยไม่ผ่านแผนก → herself", {"A": "กรรม", "B": "ของเธอ", "D": "ประธาน"}, "ทำเองโดยไม่มีคนช่วย → -self", N),
 ("D", 6, "P3", "The ______ we respond to complaints, the happier our customers will be.", ["fast", "fastest", "faster than", "faster"], "The + ขั้นกว่า ..., the + ขั้นกว่า", {"A": "ไม่ใช่ขั้นกว่า", "B": "ขั้นสุด", "C": "ไม่มี than ในโครงสร้างนี้"}, "The more..., the more... → ขั้นกว่าทั้ง 2 ฝั่ง", S),
 ("A", 7, "P2", "The number of online orders ______ doubled since the website was redesigned.", ["has", "have", "are", "were"], "The number of → เอกพจน์ + since → has", {"B": "ใช้กับ A number of", "C": "ผิดโครงสร้าง", "D": "ผิดโครงสร้าง"}, "The number of → has · A number of → have", S),
 ("B", 7, "P5", "The new policy allows employees ______ from home two days a week.", ["work", "to work", "working", "worked"], "allow someone to V", {"A": "ขาด to", "C": "ผิดรูป", "D": "ผิดรูป"}, "allow / enable / encourage + คน + to V", S),
 ("C", 7, "P4", "Some guests prefer the pool, while ______ enjoy the spa.", ["another", "other", "others", "the other one"], "แขกคนอื่น ๆ (พหูพจน์ ไม่มีคำนามตาม) → others",
  {"A": "เอกพจน์", "B": "ต้องตามด้วยคำนาม", "D": "เอกพจน์"}, "some ..., others ... (ไม่มีคำนามตาม)", N),
 ("D", 7, "P1", "The two companies agreed to keep the terms of the deal between ______.", ["their", "theirs", "they", "themselves"], "ระหว่างกันเอง → between themselves", {"A": "ต้องตามด้วยคำนาม", "B": "ของพวกเขา", "C": "ประธาน"}, "between / among + themselves", N),
 ("A", 7, "P3", "Of all the proposals, Mr. Lim's was by far the ______ practical.", ["most", "more", "much", "very"], "Of all + by far the → ขั้นสุด", {"B": "ขั้นกว่า", "C": "ใช้ขยายขั้นกว่า", "D": "the very practical ผิดโครงสร้าง"}, "of all / by far the → most", S),
 ("B", 7, "P5", "The training session made the staff ______ more confident with the new software.", ["to feel", "feel", "feeling", "felt"], "make someone V1", {"A": "make ไม่มี to", "C": "ผิดรูป", "D": "ผิดรูป"}, "make / let / have + คน + V1", S),
]
B12_M = [
 ("C", 5, "P2", "The results of the survey ______ surprising.", ["was", "is", "were", "has been"], "The results (พหูพจน์)", {"A": "เอกพจน์", "B": "เอกพจน์", "D": "เอกพจน์"}, "กริยาตามคำนามแรก results", S),
 ("A", 6, "P1", "Please complete the form ______; do not ask a colleague to do it.", ["yourself", "your", "yours", "you"], "ทำเอง → yourself", {"B": "ต้องตามด้วยคำนาม", "C": "ของคุณ", "D": "ไม่เน้นทำเอง"}, "do not ask someone else → -self", N),
 ("D", 6, "P3", "The new laptop is twice as light ______ the old model.", ["than", "that", "so", "as"], "as ... as", {"A": "ใช้กับขั้นกว่า", "B": "ผิด", "C": "ผิด"}, "twice as + adj + as", S),
 ("B", 6, "P5", "We should avoid ______ meetings on Monday mornings.", ["schedule", "scheduling", "to schedule", "scheduled"], "avoid + V-ing", {"A": "ผิดรูป", "C": "avoid ไม่ตามด้วย to V", "D": "ผิดรูป"}, "avoid + V-ing", S),
 ("A", 7, "P4", "This brochure is out of date. Could you bring me ______ one?", ["another", "other", "others", "the others"], "อีกเล่ม (เอกพจน์) → another", {"B": "other + พหูพจน์", "C": "พหูพจน์", "D": "พหูพจน์"}, "one → another one", S),
 ("C", 7, "P2", "A number of customers ______ asked about the new product.", ["has", "is", "have", "was"], "A number of → พหูพจน์", {"A": "The number of", "B": "ผิด", "D": "เอกพจน์"}, "A number of → have", S),
 ("D", 7, "P3", "The earlier you register, the ______ the fee.", ["low", "lowest", "lower than", "lower"], "The + ขั้นกว่า, the + ขั้นกว่า", {"A": "ไม่ใช่ขั้นกว่า", "B": "ขั้นสุด", "C": "ไม่มี than"}, "The ___er, the ___er", S),
 ("B", 7, "P1", "Our prices are lower than ______.", ["their", "theirs", "them", "themselves"], "ราคาของพวกเขา → theirs (ไม่มีคำนามตาม)", {"A": "ต้องตามด้วยคำนาม", "C": "เทียบราคากับคนไม่ได้", "D": "ผิดความหมาย"}, "ไม่มีคำนามตาม → theirs / hers / ours", N),
]
B12_SHEET = """
# B12 เอกสารสรุป: กับดัก Part 5 ระดับ 700

## สรรพนาม (P1)
| รูป | ใช้เมื่อ | ตัวอย่าง |
|---|---|---|
| themselves / herself | ประธาน = กรรม หรือทำเอง | introduced **themselves** · book flights **herself** |
| their own + คำนาม | ของตัวเอง | their **own** laptops |
| theirs / hers | แทนคำนาม | lower than **theirs** |

## ประธานยาว (P2)
- The list **of suppliers** → **is** (ตัดส่วน of ทิ้ง)
- Each of the applicants → **is**
- **The** number of → **has** · **A** number of → **have**

## เปรียบเทียบ (P3)
than → ขั้นกว่า · as ... as · by far the **most** · **The** faster..., **the** happier...

## another / other / others (P4)
| คำ | ตามด้วย |
|---|---|
| another | เอกพจน์ / ไม่มีคำนาม (another one) |
| other | พหูพจน์ (other guests) |
| others | ไม่มีคำนามตาม |
| the other | อันที่เหลือ |

## กริยาตามกริยา (P5)
suggest / avoid / consider + **V-ing** · allow / encourage + คน + **to V** · make / let + คน + **V1**
"""
B12_VIDEO = """
# B12 วิดีโอ: "กับดัก 5 จุดที่คนระดับ 700 ยังพลาด" (ยาวประมาณ 8 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย ขีดฆ่าส่วนขยายในประโยค
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 14 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:40 | Hook | "The list of suppliers is หรือ are? ตัด of ทิ้งแล้วจะเห็นเอง" | ประโยคถูกขีด |
| 0:40–2:00 | สรรพนาม (P1) | -self / own / theirs | ตาราง |
| 2:00–3:20 | ประธานยาว (P2) | ตัด of · each · the number vs a number | ขีดฆ่าส่วนขยาย |
| 3:20–4:20 | เปรียบเทียบ (P3) | than / as as / the more the more | การ์ด |
| 4:20–5:20 | another / others และกริยาตามกริยา (P4–P5) | ตาราง + suggest V-ing / allow to V / make V1 | ตาราง |
| 5:20–7:30 | สาธิต 3 ข้อ | ทำ P06, P09, P14 | ตัวจับเวลา 20 วินาที |
| 7:30–8:00 | สรุป | "ตัด of ดูคำนามหลัก ดูคำหลังช่อง" | ปุ่ม "เริ่มแบบฝึก" |
"""

if __name__ == "__main__":
    write(ROOT, "B11", 7, B11_SHEET, B11_VIDEO, B11_RULES, p7("BST-B11-P", "business_general", B11_P), p7("BST-B11-M", "business_general", B11_M),
          mini_mode="timed: 8 items, 8 min 0 s total (1 min per item, real Part 7 pace); pass 6/8")
    write(ROOT, "B12", 5, B12_SHEET, B12_VIDEO, B12_RULES, p5("BST-B12-P", "business_general", B12_P), p5("BST-B12-M", "business_general", B12_M))
