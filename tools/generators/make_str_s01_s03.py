"""EZPZ Starter S01 (to be), S02 (numbers listening), S03 (nouns). Usage: python -X utf8 <this> <repo root>"""
import sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from st_common import sentence_items, response_items, write

ROOT = sys.argv[1]
S, N, M = "solve", "narrow", "meaning"

# ============================================================ S01 verb to be
S01_RULES = {
    "B1": "I + am · he / she / it / ชื่อคนเดียว + is · you / we / they + are",
    "B2": "ปฏิเสธ: am not / isn't (is not) / aren't (are not)",
    "B3": "คำถาม: ย้าย am / is / are ไปหน้าประโยค (Are you...? Is she...?) · ตอบสั้น Yes, I am. / No, she isn't.",
    "B4": "ประธาน 2 คนขึ้นไป (Tom and Jane, my colleagues) → are · ประธานคนเดียว / สิ่งเดียว (my boss, the office, everyone) → is",
    "B5": "แนะนำ: This is + ชื่อ · I'm from + ที่มา · I'm a / an + อาชีพ",
}
S01_P = [
 ("A", 1, "B1", "I ______ a new sales assistant.", ["am", "is", "are", "be"], "ประธาน I ใช้ am",
  {"B": "is ใช้กับ he / she / it", "C": "are ใช้กับ you / we / they", "D": "be ต้องผันเป็น am / is / are ก่อนใช้"}, "เห็น I → am ทันที ไม่ต้องอ่านทั้งประโยค", S),
 ("B", 1, "B1", "She ______ the manager of this hotel.", ["are", "is", "am", "be"], "ประธาน she ใช้ is",
  {"A": "are ใช้กับประธานพหูพจน์", "C": "am ใช้กับ I เท่านั้น", "D": "be ไม่ผัน ใช้ไม่ได้"}, "he / she / it → is", S),
 ("C", 1, "B4", "My colleagues ______ very friendly.", ["is", "am", "are", "isn't"], "colleagues เติม s เป็นพหูพจน์ ใช้ are",
  {"A": "is ใช้กับเอกพจน์", "B": "am ใช้กับ I", "D": "isn't เป็นเอกพจน์ และความหมายปฏิเสธ"}, "คำนามลงท้าย -s (พหูพจน์) → are", S),
 ("D", 2, "B2", "Mr. Lee ______ in the office today. He is at home.", ["are", "aren't", "am not", "isn't"], "ประโยคหลังบอกว่าอยู่บ้าน จึงไม่อยู่ที่ออฟฟิศ Mr. Lee คนเดียวใช้ isn't",
  {"A": "are ใช้กับพหูพจน์ และความหมายผิด", "B": "aren't ใช้กับพหูพจน์", "C": "am not ใช้กับ I"}, "อ่านประโยคถัดไปเพื่อดูว่าบอกเล่าหรือปฏิเสธ แล้วดูประธาน", N),
 ("A", 2, "B3", "______ you the new receptionist?", ["Are", "Is", "Am", "Be"], "คำถามที่ประธานเป็น you ขึ้นต้นด้วย Are",
  {"B": "Is ใช้กับ he / she / it", "C": "Am ใช้กับ I", "D": "Be ไม่ผัน"}, "ช่องอยู่หน้าประธาน → เป็นคำถาม ดูประธาน you → Are", S),
 ("B", 2, "B3", "A: Is Nina from Japan?\nB: No, she ______. She's from Korea.", ["is", "isn't", "aren't", "doesn't"], "ตอบ No กับคำถาม Is... ใช้ No, she isn't",
  {"A": "No คู่กับรูปปฏิเสธ", "C": "aren't ใช้กับพหูพจน์", "D": "doesn't ใช้ตอบคำถาม Does"}, "คำถามขึ้นด้วย Is → ตอบด้วย is / isn't", S),
 ("C", 2, "B5", "This ______ Mark. He works in the IT department.", ["are", "am", "is", "be"], "แนะนำคนหนึ่งคนใช้ This is",
  {"A": "are ใช้กับหลายคน", "B": "am ใช้กับ I", "D": "be ไม่ผัน"}, "This is + ชื่อ = แนะนำคน จำเป็นวลีเดียว", S),
 ("D", 2, "B5", "I'm ______ engineer at a car company.", ["a", "the", "in", "an"], "engineer ขึ้นต้นด้วยเสียงสระ ใช้ an",
  {"A": "a ใช้กับเสียงพยัญชนะ", "B": "บอกอาชีพใช้ a / an ไม่ใช้ the", "C": "in ไม่ได้ใช้หน้าอาชีพ"}, "I'm + a / an + อาชีพ · คำแรกขึ้นด้วยเสียงสระ (a e i o u) → an", S),
 ("A", 2, "B4", "The meeting room ______ on the third floor.", ["is", "are", "am", "be"], "The meeting room เป็นห้องเดียว ใช้ is",
  {"B": "are ใช้กับพหูพจน์", "C": "am ใช้กับ I", "D": "be ไม่ผัน"}, "สิ่งของชิ้นเดียว → is", S),
 ("B", 3, "B4", "Tom and Jane ______ in the same team.", ["is", "are", "am", "isn't"], "Tom and Jane = 2 คน ใช้ are",
  {"A": "is ใช้กับคนเดียว", "C": "am ใช้กับ I", "D": "isn't เป็นเอกพจน์"}, "ชื่อ + and + ชื่อ = หลายคน → are", S),
 ("C", 3, "B2", "We ______ busy right now, so we can help you.", ["isn't", "am not", "aren't", "not"], "ช่วยได้เพราะไม่ยุ่ง ประธาน we ใช้ aren't",
  {"A": "isn't ใช้กับเอกพจน์", "B": "am not ใช้กับ I", "D": "not ต้องมี are อยู่หน้า"}, "so we can help → ต้องไม่ยุ่ง (ปฏิเสธ) แล้วดูประธาน we → aren't", N),
 ("D", 3, "B3", "A: Are your customers happy with the new menu?\nB: Yes, ______.", ["it is", "he is", "we are", "they are"], "your customers เป็นพหูพจน์ แทนด้วย they",
  {"A": "it ใช้แทนสิ่งของชิ้นเดียว", "B": "he ใช้แทนผู้ชายคนเดียว", "C": "we รวมผู้พูดด้วย แต่ถามถึงลูกค้า"}, "ตอบสั้นใช้สรรพนามแทนประธานในคำถาม: customers → they", S),
 ("A", 3, "B5", "I'm ______ Chiang Mai, but I work in Bangkok.", ["from", "in", "at", "of"], "บอกบ้านเกิดใช้ I'm from",
  {"B": "I'm in Chiang Mai = ตอนนี้อยู่เชียงใหม่ ขัดกับ work in Bangkok", "C": "at ใช้กับจุดหรือที่อยู่ ไม่ใช้กับเมือง", "D": "I'm of ไม่ใช้บอกที่มา"}, "I'm from + ที่มา จำคู่กัน", S),
 ("B", 3, "B4", "Everyone in my office ______ very kind.", ["are", "is", "am", "be"], "everyone เป็นเอกพจน์ แม้ความหมายเป็นทุกคน",
  {"A": "everyone ใช้กริยาเอกพจน์", "C": "am ใช้กับ I", "D": "be ไม่ผัน"}, "everyone / everybody / someone → is (คนไทยพลาดบ่อย)", S),
]
S01_M = [
 ("C", 1, "B1", "It ______ 9 o'clock now.", ["are", "am", "is", "be"], "it ใช้ is", {"A": "are ใช้กับพหูพจน์", "B": "am ใช้กับ I", "D": "be ไม่ผัน"}, "it → is", S),
 ("A", 1, "B1", "They ______ my new co-workers.", ["are", "is", "am", "be"], "they ใช้ are", {"B": "is ใช้กับเอกพจน์", "C": "am ใช้กับ I", "D": "be ไม่ผัน"}, "they → are", S),
 ("D", 2, "B2", "I ______ late today. I'm on time.", ["am", "isn't", "aren't", "am not"], "ประโยคหลังบอกว่ามาตรงเวลา จึงเป็นปฏิเสธ ประธาน I ใช้ am not",
  {"A": "am = มาสาย ขัดกับ on time", "B": "isn't ใช้กับ he / she / it", "C": "aren't ใช้กับพหูพจน์"}, "ดูประโยคถัดไปก่อนว่าบอกเล่าหรือปฏิเสธ I → am not", N),
 ("B", 2, "B3", "______ the bank open on Saturday?", ["Are", "Is", "Am", "Do"], "the bank เป็นเอกพจน์ คำถามใช้ Is",
  {"A": "Are ใช้กับพหูพจน์", "C": "Am ใช้กับ I", "D": "Do ใช้กับกริยาแท้ แต่ open ในที่นี้เป็นคำคุณศัพท์"}, "หลังประธานเป็นคำคุณศัพท์ (open) → ใช้ to be ไม่ใช่ Do", S),
 ("A", 2, "B4", "My boss and I ______ at the airport now.", ["are", "is", "am", "be"], "My boss and I = 2 คน ใช้ are",
  {"B": "is ใช้กับคนเดียว", "C": "am ใช้กับ I คนเดียว", "D": "be ไม่ผัน"}, "... and I = หลายคน → are อย่าดูแค่คำว่า I", S),
 ("C", 2, "B5", "Hello, I ______ Ken. Nice to meet you.", ["is", "are", "am", "be"], "I ใช้ am", {"A": "is ใช้กับ he / she / it", "B": "are ใช้กับ you / we / they", "D": "be ไม่ผัน"}, "I → am", S),
 ("B", 3, "B3", "A: Are you a student?\nB: No, ______. I'm a nurse.", ["I amn't", "I'm not", "I isn't", "I don't"], "ตอบปฏิเสธกับ Are you ใช้ No, I'm not",
  {"A": "ไม่มีรูป amn't", "C": "isn't ใช้กับ he / she / it", "D": "don't ใช้ตอบคำถาม Do you"}, "I + am not → I'm not (ไม่มี amn't)", S),
 ("D", 3, "B4", "The new printers ______ very fast.", ["is", "am", "isn't", "are"], "printers เป็นพหูพจน์ ใช้ are",
  {"A": "is ใช้กับเอกพจน์", "B": "am ใช้กับ I", "C": "isn't เป็นเอกพจน์"}, "คำนามลงท้าย -s → are", S),
]
S01_SHEET = """
# S01 เอกสารสรุป: Verb to be (am / is / are)

**ใช้ทำอะไร:** บอกว่าใครเป็นอะไร อยู่ที่ไหน รู้สึกอย่างไร (I am a nurse. / The office is on the 3rd floor. / We are busy.)

| ประธาน | บอกเล่า | ปฏิเสธ | คำถาม |
|---|---|---|---|
| I | I am (I'm) | I'm not | Am I...? |
| he / she / it / Tom / the office | is (he's) | isn't | Is he...? |
| you / we / they / Tom and Jane | are (we're) | aren't | Are you...? |

**ตอบสั้น:** Are you a student? → Yes, I am. / No, I'm not. · Is she from Japan? → No, she isn't.

## จุดที่คนไทยพลาดบ่อย
- **everyone / everybody** ใช้ is (Everyone is here.)
- **My boss and I** = 2 คน ใช้ are
- ไม่มี **amn't** ต้องเป็น I'm not
- **Is the bank open?** ไม่ใช่ Does the bank open? เมื่อหลังประธานเป็นคำคุณศัพท์

## แนะนำตัวในที่ทำงาน
- Hello, I'm Ploy. I'm **from** Chiang Mai.
- I'm **a** sales assistant. / I'm **an** engineer. (เสียงสระ → an)
- **This is** Mark. He's in the IT department.

## ทริค
ดูประธานก่อนเสมอ แล้วดูประโยคถัดไปว่าบอกเล่าหรือปฏิเสธ ส่วนใหญ่ตอบได้ใน 5 วินาที
"""
S01_VIDEO = """
# S01 วิดีโอ: "am / is / are ใน 6 นาที ใช้ได้ทั้งชีวิต" (ยาวประมาณ 6 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย กระดาน doodle ฉากออฟฟิศ บทนี้เป็นบทเรียนฟรี
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 14 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:30 | Hook | "ประโยคภาษาอังกฤษครึ่งหนึ่งที่เราใช้ทุกวันมี am / is / are ถ้าแม่นตัวนี้ ทุกบทต่อไปง่ายขึ้น" | ป้ายชื่อพนักงาน Hello, I'm... |
| 0:30–2:00 | ตารางประธาน (B1) | I = am · he/she/it = is · you/we/they = are ไล่ด้วยคนในออฟฟิศ | ตาราง 3 แถว |
| 2:00–3:00 | ปฏิเสธและคำถาม (B2–B3) | isn't / aren't · ย้าย is ไปหน้าประโยค · ตอบสั้น Yes, I am | ลูกศรย้ายคำ |
| 3:00–4:00 | ประธานหลอก (B4) | Tom and Jane = are · everyone = is · my boss and I = are | การ์ด "นับคน" |
| 4:00–5:30 | สาธิต 3 ข้อ + แนะนำตัว (B5) | ทำ P04, P11, P14 แล้วแนะนำตัวด้วย This is / I'm from / I'm an | ตัวจับเวลา 10 วินาที |
| 5:30–6:00 | สรุป | "ดูประธาน ดูประโยคถัดไป ต่อไปแบบฝึก 14 ข้อ" | ปุ่ม "เริ่มแบบฝึก" |

## โน้ตการผลิต
- ใช้ภาษาไทยง่าย พูดช้า ซับไทยทุกประโยค
"""

# ============================================================ S02 numbers listening
S02_RULES = {
    "N1": "-teen เน้นเสียงท้าย (thir-TEEN = 13) · -ty เน้นเสียงหน้า (THIR-ty = 30) ถ้าไม่แน่ใจ ถามกลับได้: One-three or three-zero?",
    "N2": "เวลา: half past two = 2:30 · quarter past = :15 · quarter to three = 2:45 · What time / When → ตอบเวลา",
    "N3": "ราคา: How much → It's ... baht / dollars · ตัวลวงมักทวนคำในคำถาม (ticket, bus) แต่ไม่ได้บอกราคา",
    "N4": "วันที่: on + วัน / วันที่ (on Friday, on June 12th) · in + เดือน / ปี (in May) · When / What's the date → ตอบวัน",
    "N5": "How many → จำนวน · How old → อายุ · phone number → อ่านทีละตัว (zero-eight-one...)",
}
S02_P = [
 ("A", 1, "N3", "How much is this coffee?", ["It's forty-five baht.", "It's very hot.", "Two cups, please."], "How much ถามราคา ตอบ 45 บาท",
  {"B": "ตอบลักษณะกาแฟ ไม่ใช่ราคา", "C": "ตอบจำนวนที่สั่ง"}, "How much → ฟังหาคำว่า baht / dollars", S, "how_much"),
 ("B", 1, "N2", "What time does the bank open?", ["It's open today.", "At half past eight.", "For two hours."], "What time ถามเวลา half past eight = 8:30",
  {"A": "ทวนคำ open แต่ไม่บอกเวลา", "C": "ตอบระยะเวลา (How long)"}, "What time → At + เวลา", S, "what_time"),
 ("C", 1, "N4", "When is your birthday?", ["I'm twenty-five.", "It's a big party.", "On June twelfth."], "When is your birthday ถามวันที่ ตอบ On June twelfth",
  {"A": "ตอบอายุ (How old)", "B": "ทวนเรื่องงานเลี้ยง ไม่ได้บอกวัน"}, "When → On + วันที่", S, "when"),
 ("A", 1, "N5", "How many people work in your office?", ["About fifteen.", "At five o'clock.", "It's on the fifth floor."], "How many ถามจำนวน ตอบประมาณ 15 คน",
  {"B": "ตอบเวลา", "C": "ตอบชั้น (Where)"}, "How many → ตัวเลขจำนวน ไม่มี o'clock หรือ floor", S, "how_many"),
 ("B", 2, "N5", "What's your phone number?", ["Very well, thanks.", "It's 081-234-5678.", "I have two phones."], "ถามเบอร์โทร ตอบเป็นตัวเลขทีละตัว",
  {"A": "ตอบ How are you", "C": "ทวนคำ phone แต่บอกจำนวนเครื่อง"}, "phone number → ตัวเลขยาว อ่านทีละตัว", S, "what_info"),
 ("C", 2, "N2", "What time is it now?", ["It's Monday.", "Yes, I have time.", "It's quarter past ten."], "ถามเวลาตอนนี้ quarter past ten = 10:15",
  {"A": "ตอบวัน", "B": "ทวนคำ time และตอบ Yes ซึ่งใช้กับคำถาม What ไม่ได้"}, "What time → เวลา · คำถาม What ห้ามตอบ Yes", S, "what_time"),
 ("A", 2, "N3", "How much are the tickets?", ["Ten dollars each.", "Two tickets, please.", "At the ticket office."], "ถามราคาตั๋ว ตอบใบละ 10 ดอลลาร์",
  {"B": "ทวนคำ tickets แต่บอกจำนวน", "C": "ทวนคำ ticket แต่บอกสถานที่"}, "ตัวที่ทวนคำในคำถามมักเป็นตัวลวง How much → ราคา", N, "how_much"),
 ("B", 2, "N4", "What's the date today?", ["It's sunny.", "It's May the third.", "It's three o'clock."], "ถามวันที่ ตอบ May the third",
  {"A": "ตอบอากาศ", "C": "ตอบเวลา ใช้คำว่า three ให้สับสน"}, "date = วันที่ · time = เวลา อย่าสับสน", S, "what_info"),
 ("C", 2, "N5", "How old is your son?", ["He's at school.", "He's very tall.", "He's seven."], "How old ถามอายุ ตอบ 7 ขวบ",
  {"A": "ตอบสถานที่", "B": "ตอบรูปร่าง"}, "How old → ตัวเลขอายุ", S, "how_old"),
 ("A", 3, "N2", "When does the train leave?", ["At quarter to six.", "From platform two.", "It takes an hour."], "When ถามเวลา quarter to six = 5:45",
  {"B": "ตอบสถานที่ขึ้นรถ", "C": "ตอบระยะเวลาเดินทาง"}, "When → เวลา · quarter to six = อีก 15 นาทีหกโมง = 5:45", S, "when"),
 ("B", 3, "N4", "When is the meeting?", ["In the meeting room.", "On Friday morning.", "With the manager."], "When ถามเวลา ตอบวันศุกร์ตอนเช้า",
  {"A": "ทวนคำ meeting บอกสถานที่", "C": "ตอบว่ากับใคร"}, "When → On + วัน", S, "when"),
 ("C", 3, "N5", "How many copies do you need?", ["Yes, I need them.", "At the copy machine.", "Twenty, please."], "How many ถามจำนวน ตอบ 20 ชุด",
  {"A": "ตอบ Yes ใช้กับคำถาม How ไม่ได้", "B": "ทวนรากคำ copy บอกสถานที่"}, "How many → ตัวเลข ตัด Yes และตัวที่ทวนคำ", S, "how_many"),
 ("A", 3, "N3", "How much does the bus cost?", ["It's twelve baht.", "It leaves every ten minutes.", "Bus number eight."], "ถามค่ารถ ตอบ 12 บาท",
  {"B": "ตอบความถี่ ใช้ตัวเลขให้สับสน", "C": "ทวนคำ bus บอกสายรถ"}, "How much / cost → ราคา มีตัวเลขหลายตัวในตัวเลือก ต้องดูว่าเป็นตัวเลขของอะไร", N, "how_much"),
 ("B", 3, "N1", "Did you say fifteen or fifty?", ["Yes, I did.", "Fifteen. One-five.", "On the fifteenth."], "ถามให้เลือกระหว่าง 15 กับ 50 ตอบ 15 แล้วยืนยันทีละตัว",
  {"A": "คำถามให้เลือก (or) ตอบ Yes ไม่ได้", "C": "ตอบวันที่"}, "คำถาม A or B → ตอบตัวใดตัวหนึ่ง ห้ามตอบ Yes · 15 vs 50 ยืนยันด้วย one-five / five-zero", S, "choice"),
]
S02_M = [
 ("B", 1, "N2", "What time does the shop close?", ["It's closed.", "At nine p.m.", "Every day."], "ถามเวลาปิด ตอบ 3 ทุ่ม",
  {"A": "ทวนรากคำ close", "C": "ตอบความถี่"}, "What time → At + เวลา", S, "what_time"),
 ("A", 1, "N3", "How much is the shirt?", ["Three hundred baht.", "It's blue.", "A large one."], "ถามราคา", {"B": "ตอบสี", "C": "ตอบขนาด"}, "How much → ราคา", S, "how_much"),
 ("C", 2, "N4", "When does the course start?", ["In room five.", "For four weeks.", "On the first of July."], "When ถามวันเริ่ม",
  {"A": "ตอบสถานที่", "B": "ตอบระยะเวลา"}, "When → On + วันที่", S, "when"),
 ("A", 2, "N5", "How many students are in the class?", ["Twenty-two.", "At eight o'clock.", "In class two."], "How many ถามจำนวน",
  {"B": "ตอบเวลา", "C": "ทวนคำ class บอกห้อง"}, "How many → จำนวน", S, "how_many"),
 ("B", 2, "N2", "When does your lunch break start?", ["For one hour.", "At twelve thirty.", "In the canteen."], "When ถามเวลาเริ่มพัก",
  {"A": "ตอบระยะเวลา", "C": "ตอบสถานที่"}, "When → เวลา ตัดระยะเวลาและสถานที่", S, "when"),
 ("C", 3, "N1", "Is it nineteen or ninety?", ["Yes, it is.", "At nine o'clock.", "Ninety. Nine-zero."], "คำถามให้เลือก ตอบ 90 แล้วยืนยันทีละตัว",
  {"A": "คำถาม or ตอบ Yes ไม่ได้", "B": "ตอบเวลา"}, "A or B → เลือกหนึ่งตัว · -ty ยืนยันด้วย ...-zero", S, "choice"),
 ("A", 3, "N4", "What day is the party?", ["It's on Saturday.", "It's a birthday party.", "At my house."], "What day ถามวัน",
  {"B": "ทวนคำ party บอกประเภทงาน", "C": "ตอบสถานที่"}, "What day → วันในสัปดาห์", S, "what_info"),
 ("B", 3, "N3", "How much do I owe you?", ["Yes, you do.", "Two hundred baht, please.", "I don't have one."], "How much do I owe you = ต้องจ่ายเท่าไร ตอบจำนวนเงิน",
  {"A": "คำถาม How ตอบ Yes ไม่ได้", "C": "ไม่เกี่ยวกับจำนวนเงิน"}, "How much → ราคา / จำนวนเงิน", S, "how_much"),
]
S02_SHEET = """
# S02 เอกสารสรุป: ตัวเลข เวลา ราคา วันที่

**ทำไมสำคัญ:** ข้อฟังที่ง่ายที่สุดของ TOEIC คือคำถามที่คำตอบเป็นตัวเลข แค่จับคำแรกของคำถามได้ก็ตอบถูก

| คำถาม | ตอบเป็น | ตัวอย่าง |
|---|---|---|
| How much...? | ราคา | It's forty-five baht. |
| How many...? | จำนวน | About fifteen. |
| How old...? | อายุ | He's seven. |
| What time / When...? | เวลา / วัน | At half past eight. / On Friday. |
| What's the date? | วันที่ | It's May the third. |

## เวลา
- **half past** two = 2:30 · **quarter past** ten = 10:15 · **quarter to** six = 5:45 (อีก 15 นาทีหกโมง)
- ตอบเวลาใช้ **at** (at 9:30) · วันใช้ **on** (on Monday, on June 12th) · เดือนใช้ **in** (in May)

## -teen กับ -ty
- thir**TEEN** (13) เน้นท้าย · **THIR**ty (30) เน้นหน้า
- ถ้าไม่แน่ใจ ถามกลับ: *Fifteen or fifty?* แล้วยืนยัน *One-five.* / *Five-zero.*

## ทริค
1. ฟังคำแรกของคำถาม (How much / How many / When) แล้วรอฟังตัวเลขแบบนั้น
2. ตัวเลือกที่ทวนคำในคำถาม (ticket, bus, meeting) มักเป็นตัวลวง
3. คำถาม What / How / When ห้ามตอบ Yes / No
"""
S02_VIDEO = """
# S02 วิดีโอ: "ฟังตัวเลขให้ทัน: ราคา เวลา วันที่" (ยาวประมาณ 6 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย เล่นเสียงตัวอย่าง หน้าจอนาฬิกาและป้ายราคา บทนี้เป็นบทเรียนฟรี
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึกฟัง 14 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:30 | Hook | "ข้อฟังที่ตอบเป็นตัวเลขเป็นคะแนนที่ง่ายที่สุด ถ้าจับคำแรกได้" | ป้ายราคา 45 บาท |
| 0:30–1:50 | คำถาม 5 แบบ (N3–N5) | How much / How many / How old / When / What's the date ตอบคนละแบบ | ตารางจับคู่ |
| 1:50–3:00 | บอกเวลา (N2) | half past / quarter past / quarter to พร้อมนาฬิกา | นาฬิกาหมุนเข็ม |
| 3:00–4:00 | -teen กับ -ty (N1) | ฟังเทียบ 13–30, 15–50, 19–90 ช้า-เร็ว | คลื่นเสียงเน้นพยางค์ |
| 4:00–5:30 | สาธิต 3 ข้อ | ทำ P07, P13, P14 ตัดตัวที่ทวนคำ | ขีดฆ่าตัวลวง |
| 5:30–6:00 | สรุป | "ฟังคำแรก รอตัวเลขแบบนั้น ต่อไปแบบฝึกฟัง 14 ข้อ" | ปุ่ม "เริ่มแบบฝึก" |

## โน้ตการผลิต
- เสียงตัวอย่างใช้ไฟล์เดียวกับแบบฝึก (edge-tts)
"""

# ============================================================ S03 nouns
S03_RULES = {
    "A1": "a + เสียงพยัญชนะ (a book, a uniform) · an + เสียงสระ (an apple, an engineer, an hour) ดูที่เสียง ไม่ใช่ตัวอักษร",
    "A2": "the = สิ่งที่ผู้ฟังรู้แล้วว่าอันไหน (the door ของห้องนี้, the report ที่ส่งมา) หรือมีอันเดียว (the sun)",
    "A3": "พหูพจน์: + s (books) · s / x / sh / ch + es (boxes, buses) · พยัญชนะ + y → ies (cities) · พิเศษ man → men, woman → women, person → people, child → children",
    "A4": "นามนับไม่ได้ (water, money, information, furniture, advice) ไม่มี a / an และไม่เติม s ใช้ some / much ได้",
    "A5": "this / that + เอกพจน์ · these / those + พหูพจน์ · this, these = ใกล้ · that, those = ไกล (over there)",
}
S03_P = [
 ("A", 1, "A1", "I have ______ meeting at 10 a.m.", ["a", "an", "two", "some"], "meeting ขึ้นต้นด้วยเสียงพยัญชนะ เอกพจน์ ใช้ a",
  {"B": "an ใช้กับเสียงสระ", "C": "two ต้องตามด้วย meetings", "D": "some ใช้กับพหูพจน์หรือนามนับไม่ได้"}, "คำนามเอกพจน์ไม่มี s → a / an", S),
 ("B", 1, "A1", "She is ______ office manager.", ["a", "an", "many", "these"], "office ขึ้นต้นด้วยเสียงสระ ใช้ an",
  {"A": "a ใช้กับเสียงพยัญชนะ", "C": "many ใช้กับพหูพจน์", "D": "these ใช้กับพหูพจน์"}, "ดูเสียงแรกของคำถัดไป (office = เสียง ออ) → an", S),
 ("C", 1, "A3", "There are three ______ on the table.", ["box", "boxs", "boxes", "boxies"], "box ลงท้าย x เติม es",
  {"A": "three ต้องตามด้วยพหูพจน์", "B": "ลงท้าย x ต้องเติม es", "D": "ไม่มีรูปนี้"}, "ลงท้าย s, x, sh, ch → es", S),
 ("D", 2, "A5", "______ chairs are new.", ["This", "That", "A", "These"], "chairs เป็นพหูพจน์ ใช้ These",
  {"A": "This ใช้กับเอกพจน์", "B": "That ใช้กับเอกพจน์", "C": "a ใช้กับเอกพจน์"}, "คำนาม -s → these / those", S),
 ("A", 2, "A4", "Can you give me some ______ about the hotel?", ["information", "informations", "an information", "a information"], "information นับไม่ได้ ไม่เติม s ไม่มี a / an",
  {"B": "information ไม่เติม s", "C": "นามนับไม่ได้ไม่ใช้ an", "D": "นามนับไม่ได้ไม่ใช้ a"}, "information / money / furniture / advice → ไม่มี a และไม่เติม s", S),
 ("B", 2, "A3", "Two ______ are waiting in the lobby.", ["man", "men", "mans", "mens"], "man พหูพจน์คือ men",
  {"A": "two ต้องตามด้วยพหูพจน์", "C": "man เปลี่ยนรูปเป็น men ไม่เติม s", "D": "ไม่มีรูปนี้"}, "พหูพจน์พิเศษ man → men, woman → women", S),
 ("C", 2, "A2", "Please close ______ door. It's cold.", ["a", "an", "the", "these"], "ประตูของห้องนี้ ผู้ฟังรู้ว่าบานไหน ใช้ the",
  {"A": "a = ประตูบานไหนก็ได้ ไม่เข้ากับคำขอ", "B": "an ใช้กับเสียงสระ", "D": "these ใช้กับพหูพจน์"}, "ผู้ฟังรู้ว่าอันไหน → the", M),
 ("D", 2, "A1", "It takes ______ hour to get to the airport.", ["a", "many", "these", "an"], "hour ออกเสียงขึ้นต้นด้วยสระ (h ไม่ออกเสียง) ใช้ an",
  {"A": "hour ขึ้นต้นด้วยเสียงสระ", "B": "many ต้องตามด้วยพหูพจน์", "C": "these ต้องตามด้วยพหูพจน์"}, "an hour / a uniform ดูที่เสียง ไม่ใช่ตัวอักษร", S),
 ("A", 2, "A5", "Is ______ your bag over there?", ["that", "these", "those", "this"], "bag เอกพจน์ และอยู่ไกล (over there) ใช้ that",
  {"B": "these ใช้กับพหูพจน์", "C": "those ใช้กับพหูพจน์", "D": "this ใช้กับของใกล้ ขัดกับ over there"}, "over there = ไกล → that / those · เอกพจน์ → that", N),
 ("B", 3, "A3", "Many ______ live in this city.", ["person", "people", "peoples", "a person"], "person พหูพจน์คือ people",
  {"A": "many ต้องตามด้วยพหูพจน์", "C": "people เป็นพหูพจน์อยู่แล้ว", "D": "many ใช้กับ a ไม่ได้"}, "person → people (ไม่เติม s)", S),
 ("C", 3, "A4", "We need some new ______ for the office.", ["furnitures", "a furniture", "furniture", "furnitured"], "furniture นับไม่ได้",
  {"A": "furniture ไม่เติม s", "B": "นามนับไม่ได้ไม่ใช้ a", "D": "ไม่มีรูปนี้"}, "furniture = เฟอร์นิเจอร์ทั้งหมด นับไม่ได้", S),
 ("D", 3, "A3", "My sister has two ______.", ["child", "childs", "childrens", "children"], "child พหูพจน์คือ children",
  {"A": "two ต้องตามด้วยพหูพจน์", "B": "child เปลี่ยนรูป ไม่เติม s", "C": "children เป็นพหูพจน์แล้ว ไม่เติม s อีก"}, "child → children", S),
 ("A", 3, "A2", "I read ______ report you sent me yesterday.", ["the", "a", "an", "these"], "รายงานที่คุณส่งมา ระบุแล้วว่าฉบับไหน ใช้ the",
  {"B": "a = ฉบับไหนก็ได้ แต่ระบุแล้ว", "C": "an ใช้กับเสียงสระ", "D": "these ใช้กับพหูพจน์"}, "มีคำขยายบอกว่าอันไหน (you sent me) → the", M),
 ("B", 3, "A3", "Bangkok and Chiang Mai are big ______.", ["city", "cities", "citys", "cityes"], "city พยัญชนะ + y เปลี่ยนเป็น ies",
  {"A": "2 เมืองต้องเป็นพหูพจน์", "C": "พยัญชนะ + y ต้องเปลี่ยน y เป็น ies", "D": "ไม่มีรูปนี้"}, "พยัญชนะ + y → ies (city → cities)", S),
]
S03_M = [
 ("B", 1, "A1", "He is ______ driver.", ["an", "a", "these", "many"], "driver เสียงพยัญชนะ ใช้ a", {"A": "an ใช้กับเสียงสระ", "C": "these ใช้กับพหูพจน์", "D": "many ใช้กับพหูพจน์"}, "เสียงพยัญชนะ → a", S),
 ("D", 1, "A3", "I have two ______ for you.", ["letter", "a letter", "letteres", "letters"], "two + พหูพจน์ letters", {"A": "two ต้องตามด้วยพหูพจน์", "B": "two ใช้กับ a ไม่ได้", "C": "letter เติมแค่ s"}, "ตัวเลข 2 ขึ้นไป → คำนามเติม s", S),
 ("A", 2, "A1", "Wait ______ minute, please.", ["a", "an", "two", "these"], "minute เสียงพยัญชนะ เอกพจน์ ใช้ a", {"B": "an ใช้กับเสียงสระ", "C": "two ต้องตามด้วย minutes", "D": "these ใช้กับพหูพจน์"}, "Wait a minute เป็นวลีที่ใช้บ่อย", S),
 ("C", 2, "A5", "______ shoes are very comfortable.", ["This", "That", "These", "A"], "shoes พหูพจน์ ใช้ These", {"A": "This ใช้กับเอกพจน์", "B": "That ใช้กับเอกพจน์", "D": "a ใช้กับเอกพจน์"}, "คำนาม -s → these / those", S),
 ("B", 2, "A4", "Do you have any ______ in your wallet?", ["moneys", "money", "a money", "an money"], "money นับไม่ได้", {"A": "money ไม่เติม s", "C": "นามนับไม่ได้ไม่ใช้ a", "D": "นามนับไม่ได้ไม่ใช้ an"}, "money นับไม่ได้ (นับเป็นบาทได้ แต่คำว่า money ไม่เติม s)", S),
 ("A", 2, "A2", "Can you turn off ______ lights? We are leaving.", ["the", "a", "an", "this"], "ไฟในห้องนี้ ผู้ฟังรู้ว่าดวงไหน และ lights เป็นพหูพจน์ ใช้ the",
  {"B": "a ใช้กับเอกพจน์", "C": "an ใช้กับเอกพจน์เสียงสระ", "D": "this ใช้กับเอกพจน์"}, "พหูพจน์ที่ผู้ฟังรู้ว่าอันไหน → the", M),
 ("D", 3, "A3", "There are many ______ on this street.", ["bus", "a bus", "buss", "buses"], "bus ลงท้าย s เติม es", {"A": "many ต้องตามด้วยพหูพจน์", "B": "many ใช้กับ a ไม่ได้", "C": "ลงท้าย s ต้องเติม es"}, "ลงท้าย s → es (bus → buses)", S),
 ("C", 3, "A3", "The two ______ in the photo are my parents' friends.", ["woman", "womans", "women", "womens"], "woman พหูพจน์คือ women", {"A": "two ต้องตามด้วยพหูพจน์", "B": "woman เปลี่ยนรูป ไม่เติม s", "D": "women เป็นพหูพจน์แล้ว"}, "woman → women", S),
]
S03_SHEET = """
# S03 เอกสารสรุป: คำนาม a / an / the และพหูพจน์

## a / an / the
| ใช้ | เมื่อไร | ตัวอย่าง |
|---|---|---|
| **a** | เอกพจน์ เสียงพยัญชนะ | a meeting, a driver, a **u**niform (เสียง ยู) |
| **an** | เอกพจน์ เสียงสระ | an office, an engineer, an **h**our (h ไม่ออกเสียง) |
| **the** | ผู้ฟังรู้ว่าอันไหน / มีอันเดียว | the door (ของห้องนี้), the report you sent |

## พหูพจน์
| แบบ | ตัวอย่าง |
|---|---|
| + s | book → books, chair → chairs |
| s, x, sh, ch + es | box → boxes, bus → buses, watch → watches |
| พยัญชนะ + y → ies | city → cities, company → companies |
| พิเศษ | man → men, woman → women, person → people, child → children |

## นามนับไม่ได้ (ไม่มี a และไม่เติม s)
water, money, information, furniture, advice, equipment → *some information* ✓ · *an information* ✗

## this / that / these / those
| | ใกล้ | ไกล (over there) |
|---|---|---|
| เอกพจน์ | this | that |
| พหูพจน์ | these | those |

## ทริค
ดูคำหลังช่อง: ไม่มี s → a / an / this / that · มี s → these / those / ตัวเลข · ถ้าเป็นคำนับไม่ได้ → ไม่มี a
"""
S03_VIDEO = """
# S03 วิดีโอ: "a, an, the และ -s ไม่ต้องเดา" (ยาวประมาณ 6 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย กระดาน doodle ฉากโต๊ะทำงาน
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 14 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:30 | Hook | "an hour แต่ a uniform ทำไม? เพราะดูที่เสียง ไม่ใช่ตัวอักษร" | การ์ด an hour / a uniform |
| 0:30–1:40 | a / an / the (A1–A2) | เสียงสระใช้ an · the ใช้เมื่อผู้ฟังรู้ว่าอันไหน | ประตูบานเดียวในห้อง |
| 1:40–3:00 | พหูพจน์ (A3) | -s / -es / -ies / พิเศษ 4 คำ | ตารางกลุ่มคำ |
| 3:00–3:50 | นับไม่ได้ (A4) | information, money, furniture ไม่มี a ไม่เติม s | กองเฟอร์นิเจอร์ |
| 3:50–4:30 | this / that / these / those (A5) | ใกล้-ไกล เอกพจน์-พหูพจน์ | ตาราง 2x2 |
| 4:30–5:40 | สาธิต 3 ข้อ | ทำ P05, P08, P09 | ตัวจับเวลา |
| 5:40–6:00 | สรุป | "ดูคำหลังช่อง ต่อไปแบบฝึก 14 ข้อ" | ปุ่ม "เริ่มแบบฝึก" |
"""

if __name__ == "__main__":
    write(ROOT, "S01", S01_SHEET, S01_VIDEO, S01_RULES, sentence_items("STR-S01-P", "verb_to_be", "office_people", S01_P), sentence_items("STR-S01-M", "verb_to_be", "office_people", S01_M))
    write(ROOT, "S02", S02_SHEET, S02_VIDEO, S02_RULES, response_items("STR-S02-P", "daily_numbers", S02_P), response_items("STR-S02-M", "daily_numbers", S02_M), kind="listening")
    write(ROOT, "S03", S03_SHEET, S03_VIDEO, S03_RULES, sentence_items("STR-S03-P", "nouns_articles", "office_objects", S03_P), sentence_items("STR-S03-M", "nouns_articles", "office_objects", S03_M))
