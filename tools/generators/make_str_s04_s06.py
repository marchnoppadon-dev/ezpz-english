"""EZPZ Starter S04 (present simple), S05 (Wh- listening), S06 (office vocabulary). Usage: python -X utf8 <this> <repo root>"""
import sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from st_common import sentence_items, response_items, write

ROOT = sys.argv[1]
S, N, M = "solve", "narrow", "meaning"

# ============================================================ S04 present simple
S04_RULES = {
    "P1": "I / you / we / they + V1 · he / she / it / ชื่อคนเดียว + V-s (works) · ลงท้าย s, sh, ch, x, o + es (watches, goes) · พยัญชนะ + y → ies (studies) · have → has",
    "P2": "ปฏิเสธ: don't / doesn't + V1 (She doesn't drink. ✓ · She doesn't drinks. ✗)",
    "P3": "คำถาม: Do / Does + ประธาน + V1? · ตอบสั้น Yes, she does. / No, they don't.",
    "P4": "คำบอกความถี่ always / usually / often / sometimes / never อยู่หน้ากริยาแท้ แต่อยู่หลัง am / is / are",
    "P5": "ใช้กับกิจวัตร ความจริง และตารางเวลา (every day, on Mondays, The bus leaves at 8.)",
}
S04_P = [
 ("A", 1, "P1", "My manager ______ to work by train.", ["goes", "go", "going", "gone"], "My manager เป็นเอกพจน์ go → goes",
  {"B": "go ใช้กับ I / you / we / they", "C": "going ต้องมี is อยู่หน้า", "D": "gone เป็น V3"}, "ประธานคนเดียว → กริยาเติม s / es", S),
 ("B", 1, "P1", "We ______ lunch at 12 every day.", ["has", "have", "having", "haves"], "We ใช้ V1 have",
  {"A": "has ใช้กับ he / she / it", "C": "having ต้องมี are อยู่หน้า", "D": "ไม่มีรูปนี้"}, "we / they → V1 ไม่เติม s", S),
 ("C", 1, "P2", "She ______ coffee. She only drinks tea.", ["don't drink", "drinks", "doesn't drink", "not drink"], "ดื่มแต่ชา จึงไม่ดื่มกาแฟ She ใช้ doesn't + V1",
  {"A": "don't ใช้กับ I / you / we / they", "B": "drinks = ดื่ม ขัดกับประโยคหลัง", "D": "ต้องมี doesn't"}, "ประโยคหลังบอกว่าปฏิเสธ + ประธาน she → doesn't + V1", N),
 ("D", 2, "P3", "______ you work on Saturdays?", ["Does", "Is", "Are", "Do"], "คำถามที่มีกริยาแท้ work และประธาน you ใช้ Do",
  {"A": "Does ใช้กับ he / she / it", "B": "Is ใช้กับคำคุณศัพท์ ไม่ใช้กับกริยา work", "C": "Are you work ผิด ต้องเป็น Do you work"}, "มีกริยาแท้ (work) → Do / Does ไม่ใช่ Are / Is", S),
 ("A", 2, "P1", "Ken ______ English at a language school.", ["teaches", "teach", "teachs", "is teach"], "teach ลงท้าย ch เติม es",
  {"B": "Ken คนเดียวต้องเติม es", "C": "ลงท้าย ch ต้องเติม es", "D": "is ใช้คู่กับ V1 ไม่ได้"}, "ลงท้าย ch, sh, s, x, o → es", S),
 ("B", 2, "P2", "My brother ______ in an office. He works at home.", ["work", "doesn't work", "don't work", "isn't work"], "ทำงานที่บ้าน จึงไม่ทำงานในออฟฟิศ My brother ใช้ doesn't",
  {"A": "ประธานคนเดียวต้องเติม s และความหมายขัดกัน", "C": "don't ใช้กับพหูพจน์", "D": "isn't ใช้คู่กับ V1 ไม่ได้"}, "ปฏิเสธกริยาแท้ → doesn't / don't ไม่ใช่ isn't", N),
 ("C", 2, "P4", "I ______ check my email in the morning.", ["am always", "always am", "always", "always does"], "always อยู่หน้ากริยาแท้ check",
  {"A": "am ใช้คู่กับ V1 ไม่ได้", "B": "am ใช้คู่กับ V1 ไม่ได้", "D": "does ไม่ใช้กับ I และไม่วางแบบนี้"}, "always + กริยาแท้ (always check) · ถ้ามี is / am / are → อยู่หลัง (is always)", S),
 ("D", 2, "P3", "A: Does Lisa speak Japanese?\nB: Yes, she ______.", ["is", "speak", "do", "does"], "ถาม Does ตอบสั้น Yes, she does",
  {"A": "ถาม Does ตอบด้วย is ไม่ได้", "B": "ตอบสั้นใช้กริยาช่วย", "C": "do ใช้กับ I / you / we / they"}, "ถามด้วยคำไหน ตอบด้วยคำนั้น: Does → does", S),
 ("A", 2, "P5", "The bus to the airport ______ every 30 minutes.", ["leaves", "leave", "leaving", "is leave"], "ตารางเวลา ใช้ present simple The bus เอกพจน์ → leaves",
  {"B": "The bus เอกพจน์ต้องเติม s", "C": "ต้องมี is อยู่หน้า", "D": "is ใช้คู่กับ V1 ไม่ได้"}, "every + เวลา / ตารางรถ → present simple", S),
 ("B", 3, "P1", "My colleague ______ two cars.", ["have", "has", "haves", "having"], "ประธานคนเดียว have → has",
  {"A": "have ใช้กับ I / you / we / they", "C": "ไม่มีรูปนี้", "D": "having ไม่ใช้บอกการเป็นเจ้าของ"}, "he / she / it + has (ไม่ใช่ haves)", S),
 ("C", 3, "P3", "What time ______ the meeting usually start?", ["do", "is", "does", "are"], "the meeting เอกพจน์ + กริยาแท้ start ใช้ does",
  {"A": "do ใช้กับพหูพจน์", "B": "is ใช้คู่กับ V1 ไม่ได้", "D": "are ใช้คู่กับ V1 ไม่ได้"}, "คำถาม Wh- + does + ประธานเอกพจน์ + V1", S),
 ("D", 3, "P4", "She is ______ late for work. She is a very good employee.", ["always", "often", "sometimes", "never"], "พนักงานดีมาก จึงไม่เคยมาสาย",
  {"A": "always = มาสายเสมอ ขัดกับ very good", "B": "often = มาสายบ่อย ขัดกัน", "C": "sometimes = มาสายบางครั้ง ไม่เข้ากับคำชม"}, "ตัวเลือกเป็นคำความถี่ทั้งหมด → ดูความหมายจากประโยคถัดไป", M),
 ("A", 3, "P2", "Our customers ______ like the new price.", ["don't", "doesn't", "isn't", "not"], "customers พหูพจน์ ใช้ don't",
  {"B": "doesn't ใช้กับเอกพจน์", "C": "isn't ใช้คู่กับ V1 ไม่ได้", "D": "ต้องมี don't"}, "คำนาม -s → don't", S),
 ("B", 3, "P1", "Mr. Park ______ English and Chinese at the university.", ["study", "studies", "studys", "studying"], "study พยัญชนะ + y เปลี่ยนเป็น ies",
  {"A": "ประธานคนเดียวต้องเปลี่ยนรูป", "C": "พยัญชนะ + y ต้องเป็น ies", "D": "ต้องมี is อยู่หน้า"}, "พยัญชนะ + y → ies (study → studies)", S),
]
S04_M = [
 ("C", 1, "P1", "He ______ in a bank.", ["work", "working", "works", "are work"], "He + works", {"A": "he ต้องเติม s", "B": "ต้องมี is อยู่หน้า", "D": "are ใช้คู่กับ V1 ไม่ได้"}, "he → V-s", S),
 ("A", 1, "P2", "I ______ eat meat.", ["don't", "doesn't", "am not", "not"], "I ใช้ don't", {"B": "doesn't ใช้กับ he / she / it", "C": "am not ใช้คู่กับ V1 ไม่ได้", "D": "ต้องมี don't"}, "I + don't + V1", S),
 ("D", 2, "P3", "______ she live near the office?", ["Do", "Is", "Are", "Does"], "she + กริยาแท้ live ใช้ Does", {"A": "Do ใช้กับ I / you / we / they", "B": "Is ใช้คู่กับ V1 ไม่ได้", "C": "Are ใช้คู่กับ V1 ไม่ได้"}, "มีกริยาแท้ → Does / Do", S),
 ("B", 2, "P1", "The store ______ at 10 a.m. every day.", ["open", "opens", "opening", "to open"], "the store เอกพจน์ → opens", {"A": "ต้องเติม s", "C": "ต้องมี is อยู่หน้า", "D": "to open ไม่ใช่กริยาแท้"}, "every day + ประธานเอกพจน์ → V-s", S),
 ("A", 2, "P4", "We ______ have a meeting on Mondays.", ["usually", "are usually", "usually are", "does usually"], "usually อยู่หน้ากริยาแท้ have",
  {"B": "are ใช้คู่กับ V1 ไม่ได้", "C": "are ใช้คู่กับ V1 ไม่ได้", "D": "does ไม่ใช้กับ we"}, "คำความถี่ + กริยาแท้", S),
 ("C", 2, "P2", "The printer ______ work. Can you fix it?", ["don't", "isn't", "doesn't", "not"], "ต้องซ่อม แปลว่าใช้ไม่ได้ the printer ใช้ doesn't",
  {"A": "don't ใช้กับพหูพจน์", "B": "isn't ใช้คู่กับ V1 ไม่ได้", "D": "ต้องมี doesn't"}, "ปฏิเสธกริยาแท้ + เอกพจน์ → doesn't", S),
 ("D", 3, "P3", "A: Do your parents live in Bangkok?\nB: No, they ______.", ["doesn't", "aren't", "isn't", "don't"], "ถาม Do ตอบ No, they don't",
  {"A": "doesn't ใช้กับเอกพจน์", "B": "ถาม Do ตอบด้วย aren't ไม่ได้", "C": "ถาม Do ตอบด้วย isn't ไม่ได้"}, "Do → don't", S),
 ("B", 3, "P1", "My son ______ his homework after dinner.", ["do", "does", "dos", "doing"], "do + es → does", {"A": "ประธานคนเดียวต้องเปลี่ยนรูป", "C": "ลงท้าย o ต้องเติม es", "D": "ต้องมี is อยู่หน้า"}, "do → does · go → goes", S),
]
S04_SHEET = """
# S04 เอกสารสรุป: Present simple (กิจวัตรและความจริง)

**ใช้เมื่อ:** ทำเป็นประจำ (every day, on Mondays) ความจริง และตารางเวลา (The bus leaves at 8.)

| ประธาน | บอกเล่า | ปฏิเสธ | คำถาม |
|---|---|---|---|
| I / you / we / they | work | don't work | Do you work...? |
| he / she / it | work**s** | doesn't work | Does she work...? |

## เติม s ยังไง
| กริยา | he / she / it |
|---|---|
| ทั่วไป | works, drinks |
| ลงท้าย s, sh, ch, x, o | watch**es**, teach**es**, go**es**, do**es** |
| พยัญชนะ + y | stud**ies** |
| have | **has** |

## จุดที่คนไทยพลาดบ่อย
- *She doesn't drinks* ✗ → หลัง doesn't ใช้ V1 เสมอ
- *Are you work...?* ✗ → มีกริยาแท้ใช้ **Do / Does**
- คำความถี่: *I always check* ✓ · *She is always late* ✓ (หลัง is)

## คำความถี่
always (100%) > usually > often > sometimes > never (0%)

## ทริค
1. ดูประธาน: คนเดียว → s / does / doesn't
2. ถ้ามี doesn't / does แล้ว กริยาหลังไม่เติม s
"""
S04_VIDEO = """
# S04 วิดีโอ: "เติม s หรือไม่เติม ตอบได้ใน 5 วินาที" (ยาวประมาณ 6 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย กระดาน doodle ตารางเวลาของพนักงาน
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 14 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:30 | Hook | "He work หรือ He works? ข้อแบบนี้ออกทุกปี" | ป้ายถูก-ผิด |
| 0:30–1:50 | เติม s (P1) | ประธานคนเดียวเติม s ไล่กฎ es / ies / has | ตารางคำกริยา |
| 1:50–3:00 | ปฏิเสธและคำถาม (P2–P3) | don't / doesn't + V1 · Do / Does + V1 · ห้าม Are you work | ลูกศร s ย้ายไปที่ does |
| 3:00–3:50 | คำความถี่ (P4–P5) | always ... never ตำแหน่งในประโยค และตารางรถ | แถบ 0–100% |
| 3:50–5:20 | สาธิต 3 ข้อ | ทำ P04, P06, P12 | ตัวจับเวลา |
| 5:20–6:00 | สรุป | "ดูประธาน ถ้ามี does แล้วกริยาไม่เติม s ต่อไปแบบฝึก 14 ข้อ" | ปุ่ม "เริ่มแบบฝึก" |
"""

# ============================================================ S05 Wh- listening
S05_RULES = {
    "W1": "What → สิ่งของ / ข้อมูล / อาชีพ (What do you do? = ทำงานอะไร) · Which → เลือกจากหลายอัน (The black one.)",
    "W2": "Where → สถานที่ (next to, near, on the left, at the counter)",
    "W3": "When / What time → เวลา / วัน (At 7, In ten minutes, On Monday)",
    "W4": "Who → คน ชื่อ ตำแหน่ง · Whose → เจ้าของ (It's Mai's.)",
    "W5": "Why → เหตุผล (Because / Because of) · How → วิธี (By bus) · How do you spell → สะกดทีละตัว",
}
S05_P = [
 ("A", 1, "W2", "Where is the restroom?", ["Down the hall on the left.", "Yes, it is.", "At ten o'clock."], "Where ถามสถานที่",
  {"B": "คำถาม Where ตอบ Yes ไม่ได้", "C": "ตอบเวลา"}, "Where → สถานที่", S, "wh_where"),
 ("B", 1, "W4", "Who is your manager?", ["In the sales department.", "Ms. Tanaka.", "Every Monday."], "Who ถามคน ตอบชื่อ",
  {"A": "ตอบแผนก (Where)", "C": "ตอบความถี่"}, "Who → ชื่อคน / ตำแหน่ง", S, "wh_who"),
 ("C", 1, "W3", "When is the next bus?", ["By bus.", "At the bus stop.", "In ten minutes."], "When ถามเวลา ตอบอีก 10 นาที",
  {"A": "ทวนคำ bus ตอบวิธีเดินทาง", "B": "ทวนคำ bus ตอบสถานที่"}, "When → เวลา ตัวที่ทวนคำ bus เป็นตัวลวง", N, "wh_when"),
 ("A", 1, "W1", "What do you do?", ["I'm an accountant.", "I'm fine, thanks.", "I do it every day."], "What do you do? = ทำงานอะไร ตอบอาชีพ",
  {"B": "ตอบ How are you?", "C": "ทวนคำ do ไม่ได้บอกอาชีพ"}, "What do you do? = ถามอาชีพ จำเป็นวลี", S, "wh_what"),
 ("B", 2, "W5", "Why are you late?", ["Yes, I am.", "Because the traffic was bad.", "At nine thirty."], "Why ถามเหตุผล ตอบ Because",
  {"A": "คำถาม Why ตอบ Yes ไม่ได้", "C": "ตอบเวลา"}, "Why → Because / Because of", S, "wh_why"),
 ("C", 2, "W5", "How do you get to work?", ["About an hour.", "Every morning.", "By motorbike."], "How ถามวิธี ตอบโดยมอเตอร์ไซค์",
  {"A": "ตอบระยะเวลา (How long)", "B": "ตอบความถี่ (How often)"}, "How do you get to...? → By + พาหนะ", S, "wh_how"),
 ("A", 2, "W4", "Who wrote this report?", ["Sam did.", "It's very long.", "Yesterday afternoon."], "Who ถามคน ตอบ Sam did",
  {"B": "ตอบลักษณะรายงาน", "C": "ตอบเวลา"}, "Who → ชื่อคน (+ did / does)", S, "wh_who"),
 ("B", 2, "W2", "Where do you live?", ["For five years.", "Near the station.", "I love it."], "Where ถามที่อยู่ ตอบใกล้สถานี",
  {"A": "ตอบระยะเวลา", "C": "ตอบความรู้สึก"}, "Where → near / next to / in + สถานที่", S, "wh_where"),
 ("C", 2, "W1", "Which room is the meeting in?", ["At two o'clock.", "The manager.", "Room 305."], "Which room ถามว่าห้องไหน ตอบห้อง 305",
  {"A": "ตอบเวลา", "B": "ตอบคน"}, "Which + คำนาม → เลือกอันใดอันหนึ่ง", S, "wh_which"),
 ("A", 3, "W3", "What time do you finish work?", ["Usually at six.", "In the office.", "Since 2020."], "What time ถามเวลา ตอบปกติหกโมง",
  {"B": "ตอบสถานที่", "C": "ตอบตั้งแต่ปีไหน"}, "What time → at + เวลา", S, "wh_when"),
 ("B", 3, "W4", "Whose phone is this?", ["It's new.", "I think it's Mai's.", "Call me later."], "Whose ถามเจ้าของ ตอบของ Mai",
  {"A": "ตอบลักษณะ", "C": "ทวนเรื่องโทรศัพท์ ไม่ได้ตอบ"}, "Whose → ชื่อ + 's / mine / his", S, "wh_whose"),
 ("C", 3, "W1", "What's the Wi-Fi password?", ["Yes, we have Wi-Fi.", "It's very fast.", "It's on the card by the door."], "ถามรหัส Wi-Fi ตอบอ้อมว่าดูที่การ์ดข้างประตู",
  {"A": "คำถาม What ตอบ Yes ไม่ได้", "B": "ตอบความเร็ว ไม่ใช่รหัส"}, "บางครั้งคำตอบที่ถูกบอกว่าหาข้อมูลได้ที่ไหน (ตอบอ้อม) ให้ตัดตัวที่ผิดแบบชัดเจนก่อน", N, "wh_what"),
 ("A", 3, "W5", "Why is the office closed today?", ["It's a public holiday.", "At eight a.m.", "Yes, it is."], "Why ถามเหตุผล ตอบว่าเป็นวันหยุดราชการ (ไม่มี Because ก็ได้)",
  {"B": "ตอบเวลา", "C": "คำถาม Why ตอบ Yes ไม่ได้"}, "Why → เหตุผล บางครั้งไม่มีคำว่า Because", N, "wh_why"),
 ("B", 3, "W2", "Where can I buy a ticket?", ["Two tickets, please.", "At the machine over there.", "It costs 50 baht."], "Where ถามสถานที่ซื้อตั๋ว",
  {"A": "ทวนคำ ticket บอกจำนวน", "C": "ตอบราคา (How much)"}, "Where → สถานที่ ตัวที่ทวนคำ ticket เป็นตัวลวง", N, "wh_where"),
]
S05_M = [
 ("A", 1, "W2", "Where is the post office?", ["Next to the bank.", "At five o'clock.", "A letter, please."], "Where → สถานที่", {"B": "ตอบเวลา", "C": "ไม่ได้บอกสถานที่"}, "Where → next to / near", S, "wh_where"),
 ("C", 1, "W4", "Who is the new receptionist?", ["At the front desk.", "Since Monday.", "Her name is Fon."], "Who → ชื่อคน", {"A": "ตอบสถานที่", "B": "ตอบเวลา"}, "Who → ชื่อ", S, "wh_who"),
 ("B", 2, "W3", "When does the class start?", ["In room ten.", "At seven p.m.", "The English class."], "When → เวลา", {"A": "ตอบห้อง", "C": "ทวนคำ class"}, "When → at + เวลา", S, "wh_when"),
 ("A", 2, "W5", "How do you spell your name?", ["S-O-M-C-H-A-I.", "My name is long.", "Very well, thanks."], "How do you spell → สะกดทีละตัว", {"B": "ทวนคำ name", "C": "ตอบ How are you"}, "spell → ตัวอักษรทีละตัว", S, "wh_how"),
 ("C", 2, "W1", "What's your job?", ["At a hotel.", "Yes, I like it.", "I'm a chef."], "What's your job → อาชีพ", {"A": "ตอบสถานที่ทำงาน", "B": "คำถาม What ตอบ Yes ไม่ได้"}, "job → อาชีพ (I'm a / an ...)", S, "wh_what"),
 ("B", 3, "W5", "Why is the road closed?", ["Yes, it's closed.", "Because of an accident.", "Turn left."], "Why → เหตุผล", {"A": "ตอบ Yes และทวนคำ closed", "C": "บอกทาง"}, "Why → Because (of)", S, "wh_why"),
 ("A", 3, "W1", "Which bag is yours?", ["The black one.", "It's heavy.", "In the car."], "Which → เลือก ตอบใบสีดำ", {"B": "ตอบลักษณะ ไม่ได้บอกว่าใบไหน", "C": "ตอบสถานที่"}, "Which → the + ลักษณะ + one", S, "wh_which"),
 ("C", 3, "W4", "Whose car is that?", ["It's red.", "It's very fast.", "It's my boss's."], "Whose → เจ้าของ", {"A": "ตอบสี", "B": "ตอบลักษณะ"}, "Whose → ของใคร ('s)", S, "wh_whose"),
]
S05_SHEET = """
# S05 เอกสารสรุป: คำถาม Wh- สั้นๆ

**กุญแจ:** ฟังคำแรกของคำถามให้ได้ แล้วหาคำตอบชนิดที่ตรงกัน ไม่ต้องเข้าใจทุกคำ

| คำถาม | ถามอะไร | คำตอบที่ถูก | ตัวลวงที่พบบ่อย |
|---|---|---|---|
| Where | สถานที่ | Next to the bank. / On the left. | ตอบเวลา |
| When / What time | เวลา | At 7. / In ten minutes. | ตอบสถานที่ |
| Who | คน | Ms. Tanaka. / Sam did. | ตอบแผนก |
| Whose | เจ้าของ | It's Mai's. | ตอบลักษณะ |
| What | ข้อมูล / อาชีพ | I'm an accountant. | Yes / No |
| Which | อันไหน | The black one. | ตอบลักษณะทั่วไป |
| Why | เหตุผล | Because... / It's a holiday. | ตอบเวลา |
| How | วิธี | By motorbike. | ตอบระยะเวลา |

## 3 ข้อห้าม
1. คำถาม Wh- **ห้ามตอบ Yes / No**
2. ตัวเลือกที่**ทวนคำ**ในคำถาม (bus, ticket, class) มักผิด
3. **What do you do?** = ทำงานอะไร (ไม่ใช่ทำอะไรอยู่)

## ทริค
ได้ยินคำแรกแล้วคิดในใจทันที: Where = "ที่" · When = "เวลา" · Who = "คน" แล้วรอฟังตัวเลือกที่ตรงชนิด
"""
S05_VIDEO = """
# S05 วิดีโอ: "ฟังคำแรก ตอบถูกครึ่งข้อแล้ว" (ยาวประมาณ 6 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย เล่นเสียงตัวอย่าง การ์ดคำถาม-คำตอบ
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึกฟัง 14 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:30 | Hook | "ไม่ต้องเข้าใจทุกคำ แค่ได้ยิน Where ก็ตัดตัวเลือกได้แล้ว" | คำว่า Where ตัวใหญ่ |
| 0:30–2:20 | คำถาม 8 แบบ (W1–W5) | ไล่ตารางทีละคำถามพร้อมตัวอย่างเสียง | การ์ดจับคู่ |
| 2:20–3:20 | 3 ข้อห้าม | ห้าม Yes/No · ระวังตัวที่ทวนคำ · What do you do | ป้ายห้าม 3 ป้าย |
| 3:20–5:20 | สาธิต 3 ข้อ | ทำ P03, P12, P14 เล่นเสียงทีละข้อ | ขีดฆ่าตัวลวง |
| 5:20–6:00 | สรุป | "ฟังคำแรก คิดชนิดคำตอบ ต่อไปแบบฝึกฟัง 14 ข้อ" | ปุ่ม "เริ่มแบบฝึก" |
"""

# ============================================================ S06 office vocabulary
S06_RULES = {
    "V1": "ของใช้ในออฟฟิศ: stapler ที่เย็บกระดาษ · envelope ซอง · folder แฟ้ม · drawer ลิ้นชัก · calendar ปฏิทิน · receipt ใบเสร็จ · printer เครื่องพิมพ์",
    "V2": "สถานที่: reception / front desk แผนกต้อนรับ · lobby ล็อบบี้ · canteen โรงอาหาร · warehouse โกดัง · parking lot ที่จอดรถ · elevator ลิฟต์ · restroom ห้องน้ำ",
    "V3": "อาชีพและแผนก: receptionist · accountant นักบัญชี · engineer วิศวกร · salesperson พนักงานขาย · customer ลูกค้า · HR บุคคล · finance การเงิน · IT ไอที",
    "V4": "กริยาในงาน: print พิมพ์ · sign เซ็น · book จอง · order สั่ง · deliver ส่งของ · repair / fix ซ่อม · meet พบ / ไปรับ",
    "V5": "เดาจากบริบท: อ่านคำรอบช่อง (copy, broken, take the stairs) เพื่อรู้ว่าต้องการคำแบบไหน",
}
S06_P = [
 ("A", 1, "V1", "Please put the letter in an ______ and send it today.", ["envelope", "stapler", "calendar", "elevator"], "จดหมายใส่ซอง envelope",
  {"B": "stapler = ที่เย็บกระดาษ", "C": "calendar = ปฏิทิน", "D": "elevator = ลิฟต์"}, "letter + send → envelope (ซอง)", M),
 ("B", 1, "V2", "We eat lunch in the ______ on the second floor.", ["warehouse", "canteen", "parking lot", "elevator"], "กินข้าวที่โรงอาหาร canteen",
  {"A": "warehouse = โกดังเก็บของ", "C": "parking lot = ที่จอดรถ", "D": "elevator = ลิฟต์"}, "eat lunch → canteen", M),
 ("C", 1, "V3", "An ______ checks the company's money and taxes.", ["engineer", "receptionist", "accountant", "driver"], "ดูแลเงินและภาษี = นักบัญชี accountant",
  {"A": "engineer = วิศวกร", "B": "receptionist = พนักงานต้อนรับ", "D": "driver ใช้กับ a และหน้าที่ไม่ตรง"}, "money and taxes → accountant", M),
 ("D", 2, "V4", "Could you ______ this document? I need a copy for the meeting.", ["sign", "deliver", "repair", "print"], "ต้องการสำเนา จึงขอให้พิมพ์ print",
  {"A": "sign = เซ็น ไม่ได้ทำให้มีสำเนา", "B": "deliver = ส่งของ", "C": "repair = ซ่อม"}, "a copy → print", M),
 ("A", 2, "V2", "The boxes are kept in the ______ behind the factory.", ["warehouse", "reception", "restroom", "canteen"], "เก็บกล่องในโกดัง warehouse",
  {"B": "reception = แผนกต้อนรับ", "C": "restroom = ห้องน้ำ", "D": "canteen = โรงอาหาร"}, "boxes are kept → warehouse", M),
 ("B", 2, "V1", "I can't find a pen in my ______. Can I borrow yours?", ["lobby", "drawer", "envelope", "receipt"], "หาปากกาในลิ้นชัก drawer",
  {"A": "lobby = ล็อบบี้ ไม่ใช่ที่ของส่วนตัว", "C": "envelope = ซอง", "D": "receipt = ใบเสร็จ"}, "in my ___ + ของเล็กๆ → drawer", M),
 ("C", 2, "V3", "Please ask the ______ at the front desk for a visitor card.", ["chef", "cleaner", "receptionist", "accountant"], "คนที่ front desk คือพนักงานต้อนรับ",
  {"A": "chef = พ่อครัว", "B": "cleaner = พนักงานทำความสะอาด", "D": "accountant = นักบัญชี"}, "front desk → receptionist", M),
 ("D", 2, "V4", "I'd like to ______ a table for four at 7 p.m.", ["print", "sign", "repair", "book"], "จองโต๊ะ book a table",
  {"A": "print = พิมพ์", "B": "sign = เซ็น", "C": "repair = ซ่อม"}, "book a table / a room / a ticket = จอง", M),
 ("A", 2, "V5", "The ______ is broken, so please take the stairs.", ["elevator", "stapler", "envelope", "calendar"], "ใช้บันไดแทนเพราะลิฟต์เสีย",
  {"B": "ที่เย็บกระดาษเสียไม่ต้องใช้บันได", "C": "ซองเสียไม่เกี่ยวกับบันได", "D": "ปฏิทินเสียไม่เกี่ยวกับบันได"}, "take the stairs → ลิฟต์ (elevator) ใช้ไม่ได้", M),
 ("B", 3, "V3", "She works in the ______ department. She hires new staff.", ["IT", "HR", "finance", "marketing"], "จ้างพนักงานใหม่คือฝ่ายบุคคล HR",
  {"A": "IT ดูแลคอมพิวเตอร์", "C": "finance ดูแลเงิน", "D": "marketing ดูแลการตลาด"}, "hire staff → HR (Human Resources)", M),
 ("C", 3, "V4", "Can you ______ the contract here, at the bottom of the page?", ["deliver", "book", "sign", "order"], "เซ็นสัญญาที่ท้ายหน้า",
  {"A": "deliver = ส่ง", "B": "book = จอง", "D": "order = สั่ง"}, "contract + bottom of the page → sign", M),
 ("D", 3, "V1", "Keep the ______. You need it if you want to return the shoes.", ["envelope", "folder", "calendar", "receipt"], "คืนสินค้าต้องใช้ใบเสร็จ",
  {"A": "envelope = ซอง", "B": "folder = แฟ้ม", "C": "calendar = ปฏิทิน"}, "return + shop → receipt", M),
 ("A", 3, "V4", "We need to ______ more paper. We only have one box left.", ["order", "sign", "meet", "repair"], "กระดาษใกล้หมดจึงต้องสั่งเพิ่ม",
  {"B": "sign = เซ็น", "C": "meet = พบ", "D": "repair = ซ่อม"}, "only ... left → order more", M),
 ("B", 3, "V2", "You can leave your car in the ______ under the building.", ["canteen", "parking lot", "lobby", "reception"], "จอดรถที่ที่จอดรถ",
  {"A": "canteen = โรงอาหาร", "C": "lobby = ล็อบบี้", "D": "reception = แผนกต้อนรับ"}, "car → parking lot", M),
]
S06_M = [
 ("B", 1, "V1", "Use the ______ to put these papers together.", ["calendar", "stapler", "envelope", "receipt"], "เย็บกระดาษรวมกันใช้ stapler",
  {"A": "ปฏิทิน", "C": "ซอง", "D": "ใบเสร็จ"}, "put papers together → stapler", M),
 ("D", 2, "V2", "Please wait for Mr. Kim in the ______ near the main door.", ["warehouse", "canteen", "parking lot", "lobby"], "รอแขกที่ล็อบบี้ใกล้ประตูหลัก",
  {"A": "โกดัง", "B": "โรงอาหาร", "C": "ที่จอดรถ"}, "wait + main door → lobby", M),
 ("A", 2, "V3", "The ______ will fix the machine tomorrow.", ["engineer", "receptionist", "customer", "accountant"], "วิศวกรซ่อมเครื่อง",
  {"B": "พนักงานต้อนรับ", "C": "ลูกค้า", "D": "นักบัญชี"}, "fix the machine → engineer", M),
 ("C", 2, "V4", "The company will ______ the new computers on Friday.", ["sign", "book", "deliver", "meet"], "ส่งคอมพิวเตอร์ deliver",
  {"A": "เซ็น", "B": "จอง", "D": "พบ"}, "computers + on Friday → deliver", M),
 ("A", 2, "V1", "Check the ______ on the wall. The meeting is on the 15th.", ["calendar", "folder", "drawer", "stapler"], "ดูวันที่จากปฏิทิน",
  {"B": "แฟ้ม", "C": "ลิ้นชัก", "D": "ที่เย็บกระดาษ"}, "date (the 15th) → calendar", M),
 ("B", 3, "V3", "He sells cars. He is a ______.", ["chef", "salesperson", "cleaner", "accountant"], "ขายรถ = พนักงานขาย",
  {"A": "พ่อครัว", "C": "พนักงานทำความสะอาด", "D": "นักบัญชี"}, "sells → salesperson", M),
 ("D", 3, "V4", "Our team will ______ the clients at the airport.", ["print", "order", "deliver", "meet"], "ไปรับลูกค้าที่สนามบิน meet",
  {"A": "พิมพ์", "B": "สั่ง", "C": "ส่งของ ใช้กับคนไม่ได้"}, "clients + airport → meet", M),
 ("C", 3, "V5", "The ______ is very angry because his order is late.", ["engineer", "accountant", "customer", "cleaner"], "คำสั่งซื้อของเขามาช้า จึงเป็นลูกค้า",
  {"A": "วิศวกร", "B": "นักบัญชี", "D": "พนักงานทำความสะอาด"}, "his order → customer", M),
]
S06_SHEET = """
# S06 เอกสารสรุป: ศัพท์ที่ทำงาน 50 คำแรก

## ของใช้ในออฟฟิศ
stapler ที่เย็บกระดาษ · envelope ซอง · folder แฟ้ม · file ไฟล์ / แฟ้ม · drawer ลิ้นชัก · desk โต๊ะทำงาน · calendar ปฏิทิน · receipt ใบเสร็จ · printer เครื่องพิมพ์ · photocopier เครื่องถ่ายเอกสาร

## สถานที่
reception / front desk แผนกต้อนรับ · lobby ล็อบบี้ · canteen โรงอาหาร · meeting room ห้องประชุม · warehouse โกดัง · factory โรงงาน · parking lot ที่จอดรถ · elevator ลิฟต์ · stairs บันได · restroom ห้องน้ำ

## คนและแผนก
receptionist พนักงานต้อนรับ · accountant นักบัญชี · engineer วิศวกร · manager ผู้จัดการ · assistant ผู้ช่วย · salesperson พนักงานขาย · customer / client ลูกค้า · chef พ่อครัว · driver คนขับ · cleaner พนักงานทำความสะอาด
แผนก: **HR** บุคคล (hire จ้าง) · **finance** การเงิน · **IT** ไอที · **sales** ขาย · **marketing** การตลาด

## กริยา
print พิมพ์ · copy ถ่ายเอกสาร · send ส่ง · sign เซ็น · book จอง · order สั่ง · deliver ส่งของ · repair / fix ซ่อม · meet พบ / ไปรับ · hire จ้าง

## ทริค
ตัวเลือกในข้อศัพท์มักเป็นคำชนิดเดียวกัน 4 คำ ให้หา**คำสำคัญในประโยค** เช่น *a copy* → print · *take the stairs* → elevator เสีย · *return the shoes* → receipt
"""
S06_VIDEO = """
# S06 วิดีโอ: "เดินทัวร์ออฟฟิศ 50 คำใน 7 นาที" (ยาวประมาณ 7 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย ภาพวาดแปลนออฟฟิศ ชี้ทีละจุด
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 14 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:30 | Hook | "คำศัพท์ TOEIC ส่วนใหญ่อยู่ในออฟฟิศ เดินดูกันทีละห้อง" | แปลนออฟฟิศ |
| 0:30–2:00 | ของใช้ (V1) | ชี้ของบนโต๊ะ 10 ชิ้น อ่านออกเสียงช้า | ภาพของใช้ + คำ |
| 2:00–3:20 | สถานที่ (V2) | เดินจาก lobby → reception → canteen → warehouse | เส้นทางบนแปลน |
| 3:20–4:40 | คนและแผนก (V3) | ใครทำอะไร HR จ้างคน finance ดูเงิน | ป้ายชื่อแผนก |
| 4:40–5:30 | กริยา (V4) | print / sign / book / order / deliver | ไอคอนการกระทำ |
| 5:30–6:30 | สาธิต 3 ข้อ (V5) | ทำ P04, P09, P12 หาคำสำคัญในประโยค | ไฮไลต์คำสำคัญ |
| 6:30–7:00 | สรุป | "หาคำสำคัญในประโยค ต่อไปแบบฝึก 14 ข้อ" | ปุ่ม "เริ่มแบบฝึก" |
"""

if __name__ == "__main__":
    write(ROOT, "S04", S04_SHEET, S04_VIDEO, S04_RULES, sentence_items("STR-S04-P", "present_simple", "daily_routine", S04_P), sentence_items("STR-S04-M", "present_simple", "daily_routine", S04_M))
    write(ROOT, "S05", S05_SHEET, S05_VIDEO, S05_RULES, response_items("STR-S05-P", "office_daily", S05_P), response_items("STR-S05-M", "office_daily", S05_M), kind="listening")
    write(ROOT, "S06", S06_SHEET, S06_VIDEO, S06_RULES, sentence_items("STR-S06-P", "vocabulary", "office_general", S06_P), sentence_items("STR-S06-M", "vocabulary", "office_general", S06_M))
