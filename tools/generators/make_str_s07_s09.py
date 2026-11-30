"""EZPZ Starter S07 (there is/are + place), S08 (present continuous + can), S09 (past simple). Usage: python -X utf8 <this> <repo root>"""
import sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from st_common import sentence_items, write

ROOT = sys.argv[1]
S, N, M = "solve", "narrow", "meaning"

# ============================================================ S07 there is / are + place
S07_RULES = {
    "T1": "There is + เอกพจน์ / นามนับไม่ได้ (There is some water.) · There are + พหูพจน์ ดูคำนามตัวแรกหลังช่อง",
    "T2": "ปฏิเสธและคำถาม: There isn't / aren't any... · Is there a...? / Are there any...? · ตอบ Yes, there is. / No, there aren't.",
    "T3": "in = ข้างใน (in the box, in the fridge) · on = บนผิว / ผนัง / ชั้น (on the table, on the wall, on the 5th floor) · under = ใต้",
    "T4": "next to = ข้าง · between A and B = ระหว่าง · in front of = ข้างหน้า · behind = ข้างหลัง · opposite = ตรงข้าม",
    "T5": "at = จุดหรือตำแหน่ง (at the door, at the reception desk, at the main entrance, at 25 Silom Road)",
}
S07_P = [
 ("A", 1, "T1", "There ______ a printer in the meeting room.", ["is", "are", "be", "am"], "a printer เอกพจน์ ใช้ There is",
  {"B": "are ใช้กับพหูพจน์", "C": "be ต้องผันก่อน", "D": "am ใช้กับ I"}, "a + คำนาม → There is", S),
 ("B", 1, "T1", "There ______ two banks near my office.", ["is", "are", "am", "isn't"], "two banks พหูพจน์ ใช้ There are",
  {"A": "is ใช้กับเอกพจน์", "C": "am ใช้กับ I", "D": "isn't เป็นเอกพจน์"}, "ตัวเลข 2 ขึ้นไป → There are", S),
 ("C", 1, "T3", "The keys are ______ the table.", ["at", "between", "on", "of"], "กุญแจวางบนโต๊ะ on the table",
  {"A": "at ใช้กับจุด ไม่ใช้บนผิวโต๊ะ", "B": "between ต้องมีของ 2 อย่าง", "D": "of ไม่ได้บอกตำแหน่ง"}, "บนผิวของสิ่งของ → on", S),
 ("D", 2, "T2", "______ there any chairs in the room?", ["Is", "Do", "Does", "Are"], "chairs พหูพจน์ คำถามใช้ Are there",
  {"A": "Is there ใช้กับเอกพจน์", "B": "Do ไม่ใช้กับ there", "C": "Does ไม่ใช้กับ there"}, "any + พหูพจน์ → Are there any...?", S),
 ("A", 2, "T4", "The bank is ______ the post office and the hotel.", ["between", "next", "in front", "near of"], "อยู่ระหว่าง 2 อาคาร (A and B) ใช้ between",
  {"B": "ต้องเป็น next to", "C": "ต้องเป็น in front of", "D": "near ไม่ต้องมี of"}, "เห็น A and B → between", S),
 ("B", 2, "T1", "There ______ some water in the bottle.", ["are", "is", "am", "be"], "water นับไม่ได้ ใช้ There is",
  {"A": "water นับไม่ได้ ไม่ใช้ are", "C": "am ใช้กับ I", "D": "be ต้องผันก่อน"}, "นามนับไม่ได้ (water, money) → There is", S),
 ("C", 2, "T3", "The calendar is ______ the wall.", ["in", "at", "on", "under"], "ติดผนังใช้ on the wall",
  {"A": "in the wall = ฝังอยู่ในผนัง", "B": "at ใช้กับจุด", "D": "under = ใต้"}, "ผนัง พื้น ชั้น → on", S),
 ("D", 2, "T2", "Sorry, there ______ any rooms left for tonight.", ["isn't", "is", "are", "aren't"], "Sorry + any → ปฏิเสธ rooms พหูพจน์ใช้ aren't",
  {"A": "isn't ใช้กับเอกพจน์", "B": "Sorry บอกว่าไม่มี จึงต้องปฏิเสธ", "C": "Sorry บอกว่าไม่มี จึงต้องปฏิเสธ"}, "Sorry / any → ปฏิเสธ แล้วดูคำนาม rooms → aren't", N),
 ("A", 2, "T5", "Please leave the package ______ the reception desk.", ["at", "of", "between", "into"], "วางไว้ที่จุดแผนกต้อนรับ at the reception desk",
  {"B": "of ไม่ได้บอกตำแหน่ง", "C": "between ต้องมี 2 อย่าง", "D": "into = เข้าไปข้างใน ใช้กับโต๊ะไม่ได้"}, "จุดนัดหมาย / เคาน์เตอร์ → at", S),
 ("B", 3, "T4", "The parking lot is ______ the building, so you can't see it from the street.", ["in front of", "behind", "opposite", "on"], "มองจากถนนไม่เห็น เพราะอยู่ข้างหลังอาคาร",
  {"A": "ข้างหน้าจะมองเห็นจากถนน", "C": "ตรงข้ามจะมองเห็นจากถนน", "D": "on the building = บนตัวอาคาร"}, "can't see it → ถูกบัง → behind", M),
 ("C", 3, "T3", "Our office is ______ the fifth floor.", ["in", "at", "on", "under"], "ชั้นของอาคารใช้ on",
  {"A": "ชั้นไม่ใช้ in", "B": "ชั้นไม่ใช้ at", "D": "under = ใต้"}, "on the + ชั้น (on the 5th floor)", S),
 ("D", 3, "T1", "There ______ a lot of people at the bus stop now.", ["is", "be", "am", "are"], "people เป็นพหูพจน์ ใช้ There are",
  {"A": "people พหูพจน์ ไม่ใช้ is (a lot of ไม่ได้ทำให้เป็นเอกพจน์)", "B": "be ต้องผันก่อน", "C": "am ใช้กับ I"}, "a lot of + พหูพจน์ → are · people เป็นพหูพจน์เสมอ", S),
 ("A", 3, "T2", "A: Is there a pharmacy near here?\nB: Yes, there ______. It's on Main Street.", ["is", "are", "has", "does"], "ถาม Is there ตอบ Yes, there is",
  {"B": "are ใช้กับพหูพจน์", "C": "has ไม่ใช้กับ there", "D": "does ไม่ใช้กับ there"}, "Is there → there is", S),
 ("B", 3, "T5", "I'll meet you ______ the main entrance at 9.", ["in", "at", "on", "between"], "นัดเจอที่จุดทางเข้า at the main entrance",
  {"A": "in the entrance ไม่ใช้", "C": "on ใช้กับผิวหรือชั้น", "D": "between ต้องมี 2 อย่าง"}, "นัดพบที่จุด → at", S),
]
S07_M = [
 ("C", 1, "T1", "There ______ a cat under the car.", ["are", "am", "is", "be"], "a cat เอกพจน์", {"A": "are ใช้กับพหูพจน์", "B": "am ใช้กับ I", "D": "be ต้องผันก่อน"}, "a + คำนาม → is", S),
 ("A", 1, "T3", "Put the milk ______ the fridge.", ["in", "on", "at", "between"], "ใส่ไว้ในตู้เย็น", {"B": "on = วางบนตู้เย็น", "C": "at ใช้กับจุด", "D": "between ต้องมี 2 อย่าง"}, "ข้างในกล่อง / ตู้ / ห้อง → in", S),
 ("D", 2, "T1", "There ______ three meetings today.", ["is", "am", "isn't", "are"], "three meetings พหูพจน์", {"A": "is ใช้กับเอกพจน์", "B": "am ใช้กับ I", "C": "isn't เป็นเอกพจน์"}, "ตัวเลข → are", S),
 ("B", 2, "T2", "______ there a bank near here?", ["Are", "Is", "Does", "Has"], "a bank เอกพจน์ ใช้ Is there", {"A": "Are ใช้กับพหูพจน์", "C": "Does ไม่ใช้กับ there", "D": "Has ไม่ใช้กับ there"}, "a → Is there", S),
 ("A", 2, "T4", "The café is ______ to the bookshop.", ["next", "between", "behind", "in front"], "next to = ข้างๆ", {"B": "between ไม่ใช้ to", "C": "behind ไม่ใช้ to", "D": "in front ต้องตามด้วย of"}, "มีคำว่า to ตามหลัง → next to", S),
 ("C", 2, "T5", "Someone is ______ the door. Can you open it?", ["in", "on", "at", "under"], "มีคนอยู่ที่ประตู at the door", {"A": "in the door ไม่ใช้", "B": "on the door = ติดบนประตู", "D": "under = ใต้"}, "ที่ประตู / ที่เคาน์เตอร์ → at", S),
 ("D", 3, "T2", "There ______ any milk in the fridge. Let's buy some.", ["aren't", "is", "are", "isn't"], "ต้องไปซื้อแปลว่าไม่มี milk นับไม่ได้ใช้ isn't",
  {"A": "milk นับไม่ได้ ไม่ใช้ aren't", "B": "ถ้ามีก็ไม่ต้องซื้อ", "C": "milk ไม่ใช้ are"}, "Let's buy some → ไม่มี + นามนับไม่ได้ → isn't any", N),
 ("B", 3, "T4", "The restroom is ______ the stairs. Go past the stairs and you will see it.", ["in front of", "behind", "on", "at"], "ต้องเดินผ่านบันไดก่อนจึงเห็น แปลว่าอยู่ข้างหลังบันได",
  {"A": "ข้างหน้าจะเห็นก่อนถึงบันได", "C": "on the stairs = อยู่บนขั้นบันได", "D": "at ใช้กับจุด ไม่บอกทิศ"}, "go past ... and you will see it → behind", M),
]
S07_SHEET = """
# S07 เอกสารสรุป: There is / There are + บุพบทบอกตำแหน่ง

| | เอกพจน์ / นับไม่ได้ | พหูพจน์ |
|---|---|---|
| บอกเล่า | There **is** a printer. / There **is** some water. | There **are** two banks. |
| ปฏิเสธ | There **isn't** any milk. | There **aren't** any rooms. |
| คำถาม | **Is there** a pharmacy? | **Are there** any chairs? |

**จุดพลาดบ่อย:** *people* เป็นพหูพจน์เสมอ → There **are** a lot of people.

## บุพบทบอกตำแหน่ง
| คำ | ความหมาย | ตัวอย่าง |
|---|---|---|
| in | ข้างใน | in the box, in the fridge, in the room |
| on | บนผิว / ผนัง / ชั้น | on the table, on the wall, on the 5th floor |
| at | จุด / เคาน์เตอร์ / ที่อยู่ | at the door, at the reception desk |
| under | ใต้ | under the car |
| next to | ข้างๆ | next to the bookshop |
| between A and B | ระหว่าง | between the bank and the hotel |
| in front of / behind | ข้างหน้า / ข้างหลัง | behind the building |
| opposite | ตรงข้าม | opposite the station |

## ทริค
1. ดูคำนามตัวแรกหลังช่อง: a / นับไม่ได้ → is · พหูพจน์ → are
2. เห็น *and* สองที่ → between · เห็น *to* ตามหลัง → next to · เห็น *of* → in front of
"""
S07_VIDEO = """
# S07 วิดีโอ: "มีอะไร อยู่ตรงไหน: There is / are + in on at" (ยาวประมาณ 6 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย ภาพวาดห้องประชุมและแผนที่ถนน
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 14 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:30 | Hook | "บอกทางและบอกว่ามีอะไรในห้อง ใช้แค่ There is / are กับบุพบท 8 ตัว" | ภาพห้องประชุม |
| 0:30–2:00 | There is / are (T1–T2) | ดูคำนามตัวแรก นับไม่ได้ใช้ is · people ใช้ are | ตาราง 3 แถว |
| 2:00–3:30 | in / on / at / under (T3, T5) | ของในห้องประชุม กุญแจบนโต๊ะ ปฏิทินบนผนัง คนที่ประตู | ลูกศรชี้ตำแหน่ง |
| 3:30–4:30 | บอกตำแหน่งบนถนน (T4) | next to / between / behind / opposite บนแผนที่ | แผนที่ถนน |
| 4:30–5:30 | สาธิต 3 ข้อ | ทำ P08, P10, P12 | ตัวจับเวลา |
| 5:30–6:00 | สรุป | "ดูคำนามหลังช่อง ดูคำที่ตามหลัง ต่อไปแบบฝึก 14 ข้อ" | ปุ่ม "เริ่มแบบฝึก" |
"""

# ============================================================ S08 present continuous + can
S08_RULES = {
    "C1": "am / is / are + V-ing = กำลังทำ ตอนนี้ (now, right now, at the moment, Look!, Listen!)",
    "C2": "เติม -ing: ทั่วไป + ing · ลงท้าย e ตัด e (write → writing) · สระเดียว + พยัญชนะเดียว ซ้ำตัวท้าย (run → running, swim → swimming) · study → studying",
    "C3": "ปฏิเสธและคำถาม: isn't / aren't / I'm not + V-ing · Are you waiting...? · What are you doing?",
    "C4": "ทำเป็นประจำ (every day, usually) → present simple · กำลังทำตอนนี้ (now, today) → present continuous",
    "C5": "can + V1 = ทำได้ / ขออนุญาต / ขอร้อง · can't · Can you...? (ไม่เติม s ไม่มี to)",
}
S08_P = [
 ("A", 1, "C1", "Look! The bus ______.", ["is coming", "come", "comes", "coming"], "Look! = กำลังเกิดตอนนี้ ใช้ is + V-ing",
  {"B": "ไม่ได้บอกเหตุการณ์ตอนนี้ และประธานเอกพจน์ต้องเติม s", "C": "present simple ใช้กับเรื่องประจำ", "D": "ต้องมี is อยู่หน้า"}, "Look! / Listen! / now → am / is / are + V-ing", S),
 ("B", 1, "C5", "She can ______ three languages.", ["speaks", "speak", "speaking", "to speak"], "can + V1",
  {"A": "หลัง can ไม่เติม s", "C": "หลัง can ไม่ใช้ V-ing", "D": "หลัง can ไม่มี to"}, "can + V1 เสมอ", S),
 ("C", 1, "C1", "We ______ for the manager right now.", ["waiting", "wait", "are waiting", "waits"], "right now ใช้ are + V-ing",
  {"A": "ต้องมี are อยู่หน้า", "B": "ไม่บอกว่ากำลังทำ", "D": "we ไม่เติม s"}, "right now → are + V-ing", S),
 ("D", 2, "C2", "He is ______ an email to the customer.", ["writeing", "writting", "write", "writing"], "write ลงท้าย e ตัด e แล้วเติม ing",
  {"A": "ต้องตัด e", "B": "write ไม่ซ้ำ t", "C": "หลัง is ต้องเป็น V-ing"}, "ลงท้าย e → ตัด e + ing", S),
 ("A", 2, "C3", "______ you working on the report now?", ["Are", "Do", "Does", "Is"], "you + V-ing ใช้ Are",
  {"B": "Do ใช้กับ V1 ไม่ใช่ V-ing", "C": "Does ใช้กับ he / she / it + V1", "D": "Is ใช้กับ he / she / it"}, "มี V-ing (working) → Are / Is ไม่ใช่ Do", S),
 ("B", 2, "C4", "I usually ______ to work, but today I'm taking a taxi.", ["am walking", "walk", "walking", "walks"], "usually = ประจำ ใช้ present simple I walk",
  {"A": "usually ไม่ใช้กับ V-ing", "C": "ต้องมีกริยาแท้", "D": "I ไม่เติม s"}, "usually → V1 · today → am + V-ing", N),
 ("C", 2, "C5", "Sorry, I ______ come to the party. I have to work.", ["can", "am not", "can't", "don't can"], "ต้องทำงาน จึงไปไม่ได้ can't",
  {"A": "can = ไปได้ ขัดกับ Sorry และ have to work", "B": "am not ใช้คู่กับ V1 ไม่ได้", "D": "ไม่มีรูป don't can"}, "Sorry + have to work → can't + V1", N),
 ("D", 2, "C3", "The printer ______ working. Please use the one in room 2.", ["doesn't", "not", "aren't", "isn't"], "เครื่องพิมพ์ใช้ไม่ได้ตอนนี้ is not + working",
  {"A": "doesn't ใช้คู่กับ V-ing ไม่ได้", "B": "ต้องมี is", "C": "aren't ใช้กับพหูพจน์"}, "V-ing → isn't / aren't ไม่ใช่ doesn't", S),
 ("A", 2, "C2", "The children are ______ in the park.", ["running", "runing", "runs", "run"], "run สระเดียว + พยัญชนะเดียว ซ้ำ n",
  {"B": "ต้องซ้ำ n", "C": "หลัง are ต้องเป็น V-ing", "D": "หลัง are ต้องเป็น V-ing"}, "run → running · swim → swimming · sit → sitting", S),
 ("B", 3, "C4", "My father ______ in a hospital every day. He's a doctor.", ["is working", "works", "working", "work"], "every day = ประจำ My father ใช้ works",
  {"A": "every day ใช้ present simple", "C": "ต้องมีกริยาแท้", "D": "ประธานคนเดียวต้องเติม s"}, "every day → V-s (ไม่ใช่ is + V-ing)", N),
 ("C", 3, "C5", "______ you help me carry these boxes?", ["Do", "Are", "Can", "Does"], "ขอร้องให้ช่วย ใช้ Can you + V1",
  {"A": "Do you help = ถามนิสัย ไม่ใช่ขอร้อง", "B": "Are ใช้คู่กับ V1 ไม่ได้", "D": "Does ใช้กับ he / she / it"}, "ขอร้อง → Can you / Could you + V1", M),
 ("D", 3, "C1", "Please be quiet. The baby ______ at the moment.", ["sleeps", "sleep", "sleeping", "is sleeping"], "at the moment = ตอนนี้ is + V-ing",
  {"A": "ใช้กับเรื่องประจำ", "B": "ประธานเอกพจน์ต้องเติม s และไม่บอกว่ากำลังทำ", "C": "ต้องมี is"}, "at the moment → is + V-ing", S),
 ("A", 3, "C3", "A: What ______ now?\nB: I'm checking the sales numbers.", ["are you doing", "do you do", "you doing", "does you do"], "คำตอบเป็น I'm checking (กำลังทำ) คำถามจึงใช้ are you doing",
  {"B": "What do you do? = ถามอาชีพ", "C": "ขาด are", "D": "does ไม่ใช้กับ you"}, "ดูคำตอบ: I'm + V-ing → คำถาม What are you doing?", S),
 ("B", 3, "C5", "Tom can ______ the guitar very well.", ["plays", "play", "playing", "to play"], "can + V1", {"A": "หลัง can ไม่เติม s", "C": "หลัง can ไม่ใช้ V-ing", "D": "หลัง can ไม่มี to"}, "can + V1 แม้ประธานเป็น he", S),
]
S08_M = [
 ("B", 1, "C1", "She ______ on the phone now.", ["talk", "is talking", "talking", "talks"], "now → is + V-ing", {"A": "ไม่บอกว่ากำลังทำ", "C": "ต้องมี is", "D": "ใช้กับเรื่องประจำ"}, "now → is + V-ing", S),
 ("D", 1, "C5", "I can ______ a car.", ["driving", "drives", "to drive", "drive"], "can + V1", {"A": "ไม่ใช้ V-ing", "B": "ไม่เติม s", "C": "ไม่มี to"}, "can + V1", S),
 ("A", 2, "C2", "They are ______ in the pool.", ["swimming", "swiming", "swims", "swim"], "swim ซ้ำ m", {"B": "ต้องซ้ำ m", "C": "หลัง are ต้องเป็น V-ing", "D": "หลัง are ต้องเป็น V-ing"}, "swim → swimming", S),
 ("C", 2, "C3", "______ it raining outside?", ["Does", "Do", "Is", "Are"], "it + V-ing ใช้ Is", {"A": "Does ใช้คู่กับ V1", "B": "Do ใช้คู่กับ V1", "D": "Are ไม่ใช้กับ it"}, "มี V-ing → Is / Are", S),
 ("B", 2, "C4", "We ______ a meeting every Monday.", ["are having", "have", "having", "has"], "every Monday = ประจำ", {"A": "ประจำไม่ใช้ V-ing", "C": "ต้องมีกริยาแท้", "D": "we ไม่ใช้ has"}, "every + วัน → V1", S),
 ("A", 2, "C5", "______ you open the window, please? It's hot.", ["Can", "Are", "Is", "Does"], "ขอร้อง Can you + V1", {"B": "Are ใช้คู่กับ V1 ไม่ได้", "C": "Is ใช้คู่กับ V1 ไม่ได้", "D": "Does ใช้กับ he / she / it"}, "please → ขอร้อง → Can you", S),
 ("D", 3, "C1", "Listen! Someone ______ at the door.", ["knock", "knocks", "knocking", "is knocking"], "Listen! = กำลังเกิด", {"A": "ไม่บอกว่ากำลังทำ", "B": "ใช้กับเรื่องประจำ", "C": "ต้องมี is"}, "Listen! → is + V-ing", S),
 ("C", 3, "C3", "I ______ watching TV. I'm reading a book.", ["don't", "isn't", "am not", "not"], "ไม่ได้ดูทีวี I ใช้ am not",
  {"A": "don't ใช้คู่กับ V1", "B": "isn't ไม่ใช้กับ I", "D": "ต้องมี am"}, "I + V-ing ปฏิเสธ → I'm not", S),
]
S08_SHEET = """
# S08 เอกสารสรุป: Present continuous (กำลังทำ) + can

## กำลังทำตอนนี้
| ประธาน | บอกเล่า | ปฏิเสธ | คำถาม |
|---|---|---|---|
| I | am working | I'm not working | Am I...? |
| he / she / it | is working | isn't working | Is she working? |
| you / we / they | are working | aren't working | Are you working? |

**คำสัญญาณ:** now, right now, at the moment, today, Look!, Listen!

## เติม -ing
| แบบ | ตัวอย่าง |
|---|---|
| ทั่วไป | work → working, study → studying |
| ลงท้าย e | write → writ**ing**, come → coming |
| สระเดียว + พยัญชนะเดียว | run → ru**nn**ing, swim → swi**mm**ing, sit → si**tt**ing |

## ประจำ vs ตอนนี้
- I usually **walk** to work. (ประจำ) · Today I'**m taking** a taxi. (ตอนนี้)
- *What do you do?* = ทำงานอะไร · *What are you doing?* = กำลังทำอะไร

## can
- can + **V1** (She can speak. ✓ · She can speaks ✗ · can to speak ✗)
- ขอร้อง: **Can you** help me? · ปฏิเสธ: I **can't** come.

## ทริค
มี V-ing ในประโยค → ใช้ am / is / are ไม่ใช่ do / does
"""
S08_VIDEO = """
# S08 วิดีโอ: "กำลังทำ vs ทำประจำ และ can" (ยาวประมาณ 6 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย ภาพออฟฟิศแบบเคลื่อนไหว (คนกำลังพิมพ์ กำลังโทร)
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 14 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:30 | Hook | "อธิบายภาพใน TOEIC Part 1 ใช้ประโยคแบบ She is typing. เกือบทุกข้อ" | ภาพคนกำลังพิมพ์ |
| 0:30–1:40 | am / is / are + V-ing (C1, C3) | คำสัญญาณ now / Look! · ปฏิเสธ isn't working | ตาราง 3 แถว |
| 1:40–2:30 | เติม -ing (C2) | ตัด e · ซ้ำตัวท้าย | การ์ดคำ |
| 2:30–3:30 | ประจำ vs ตอนนี้ (C4) | usually walk / today taking · What do you do vs What are you doing | เส้นเวลา |
| 3:30–4:20 | can (C5) | can + V1 ห้ามเติม s ห้าม to | ป้ายห้าม |
| 4:20–5:30 | สาธิต 3 ข้อ | ทำ P06, P08, P11 | ตัวจับเวลา |
| 5:30–6:00 | สรุป | "มี V-ing ใช้ is / are ต่อไปแบบฝึก 14 ข้อ" | ปุ่ม "เริ่มแบบฝึก" |
"""

# ============================================================ S09 past simple
S09_RULES = {
    "D1": "was (I / he / she / it) · were (you / we / they) · wasn't / weren't",
    "D2": "V2 ปกติ + ed (worked, visited) · ลงท้าย e + d (liked) · พยัญชนะ + y → ied (studied) · stop → stopped",
    "D3": "V2 พิเศษที่ใช้บ่อย: go-went, have-had, see-saw, buy-bought, take-took, make-made, get-got, come-came, write-wrote, meet-met, send-sent, leave-left, eat-ate, give-gave, tell-told, say-said, find-found, do-did, pay-paid, think-thought",
    "D4": "ปฏิเสธ didn't + V1 · คำถาม Did + ประธาน + V1? · ตอบ Yes, I did. / No, she didn't. · ถาม Were you...? ตอบ I was / wasn't",
    "D5": "คำบอกเวลาอดีต (yesterday, last week, ago, in 2015, this morning) → V2",
}
S09_P = [
 ("A", 1, "D1", "I ______ at home yesterday.", ["was", "were", "am", "be"], "yesterday = อดีต I ใช้ was",
  {"B": "were ใช้กับ you / we / they", "C": "am เป็นปัจจุบัน", "D": "be ต้องผันก่อน"}, "yesterday + I → was", S),
 ("B", 1, "D2", "We ______ in Japan last year.", ["work", "worked", "working", "works"], "last year = อดีต work → worked",
  {"A": "V1 เป็นปัจจุบัน", "C": "ต้องมี were อยู่หน้า", "D": "ปัจจุบันและ we ไม่เติม s"}, "last + เวลา → V2", S),
 ("C", 1, "D3", "She ______ to the bank this morning.", ["go", "goes", "went", "gone"], "go เป็น V2 พิเศษ = went",
  {"A": "V1 เป็นปัจจุบัน", "B": "ปัจจุบัน", "D": "gone เป็น V3 ต้องมี has"}, "go → went (ไม่ใช่ goed)", S),
 ("D", 2, "D1", "The customers ______ very happy with the food last night.", ["was", "is", "be", "were"], "customers พหูพจน์ + อดีต ใช้ were",
  {"A": "was ใช้กับเอกพจน์", "B": "is เป็นปัจจุบัน", "C": "be ต้องผันก่อน"}, "อดีต + พหูพจน์ → were", S),
 ("A", 2, "D4", "I ______ get your message yesterday. Can you send it again?", ["didn't", "don't", "wasn't", "not"], "ขอให้ส่งใหม่ แปลว่าไม่ได้รับ อดีตใช้ didn't + V1",
  {"B": "don't เป็นปัจจุบัน แต่มี yesterday", "C": "wasn't ใช้คู่กับ V1 ไม่ได้", "D": "ต้องมี didn't"}, "อดีต + ปฏิเสธกริยาแท้ → didn't + V1", S),
 ("B", 2, "D3", "He ______ a new phone last week.", ["buyed", "bought", "buy", "buys"], "buy เป็น V2 พิเศษ = bought",
  {"A": "ไม่มีรูป buyed", "C": "V1 เป็นปัจจุบัน", "D": "ปัจจุบัน"}, "buy → bought", S),
 ("C", 2, "D4", "______ you call the hotel yesterday?", ["Do", "Were", "Did", "Does"], "อดีต + กริยาแท้ call ใช้ Did",
  {"A": "Do เป็นปัจจุบัน", "B": "Were ใช้คู่กับ V1 ไม่ได้", "D": "Does เป็นปัจจุบัน"}, "yesterday + กริยาแท้ → Did + V1", S),
 ("D", 2, "D3", "We ______ Mr. Lee at the conference two days ago.", ["meet", "meeted", "meets", "met"], "meet เป็น V2 พิเศษ = met",
  {"A": "V1 เป็นปัจจุบัน", "B": "ไม่มีรูป meeted", "C": "ปัจจุบัน"}, "ago → V2 · meet → met", S),
 ("A", 2, "D2", "The meeting ______ at 3 p.m. and finished at 4.", ["started", "starts", "start", "starting"], "finished เป็นอดีต กริยาคู่กันจึงเป็นอดีต started",
  {"B": "ต้องเป็นอดีตเหมือน finished", "C": "ต้องเป็นอดีต", "D": "ต้องมี was อยู่หน้า"}, "and + กริยาอดีต → ช่องก็เป็นอดีต", N),
 ("B", 3, "D4", "She didn't ______ the bus. She took a taxi.", ["took", "take", "takes", "taking"], "หลัง didn't ใช้ V1",
  {"A": "หลัง didn't ห้ามใช้ V2", "C": "หลัง didn't ไม่เติม s", "D": "หลัง didn't ไม่ใช้ V-ing"}, "didn't + V1 เสมอ (อดีตอยู่ที่ did แล้ว)", S),
 ("C", 3, "D1", "A: Were you at the party?\nB: No, I ______.", ["didn't", "weren't", "wasn't", "don't"], "ถาม Were you ตอบ I wasn't",
  {"A": "ถาม Were ตอบ didn't ไม่ได้", "B": "weren't ไม่ใช้กับ I", "D": "don't เป็นปัจจุบัน"}, "Were you → I was / wasn't", S),
 ("D", 3, "D3", "I ______ the report to my boss an hour ago.", ["send", "sended", "sends", "sent"], "send เป็น V2 พิเศษ = sent",
  {"A": "V1 เป็นปัจจุบัน", "B": "ไม่มีรูป sended", "C": "ปัจจุบัน"}, "send → sent", S),
 ("A", 3, "D5", "They ______ dinner at a Thai restaurant last night.", ["had", "have", "has", "having"], "last night = อดีต have → had",
  {"B": "ปัจจุบัน", "C": "ปัจจุบันและใช้กับ he / she / it", "D": "ต้องมี were อยู่หน้า"}, "last night → V2 · have → had", S),
 ("B", 3, "D2", "He ______ for the exam all weekend.", ["studyed", "studied", "studies", "study"], "study พยัญชนะ + y → studied",
  {"A": "ต้องเปลี่ยน y เป็น i", "C": "ปัจจุบัน", "D": "ปัจจุบัน"}, "พยัญชนะ + y → ied", S),
]
S09_M = [
 ("C", 1, "D1", "It ______ cold yesterday.", ["were", "is", "was", "be"], "it + อดีต = was", {"A": "were ไม่ใช้กับ it", "B": "ปัจจุบัน", "D": "ต้องผันก่อน"}, "yesterday + it → was", S),
 ("A", 1, "D3", "I ______ a sandwich for lunch yesterday.", ["ate", "eat", "eated", "eaten"], "eat เป็น V2 พิเศษ = ate", {"B": "ปัจจุบัน", "C": "ไม่มีรูป eated", "D": "V3 ต้องมี have"}, "eat → ate", S),
 ("D", 2, "D4", "They ______ come to work last Friday.", ["don't", "weren't", "wasn't", "didn't"], "อดีต + กริยาแท้ come ใช้ didn't", {"A": "ปัจจุบัน", "B": "weren't ใช้คู่กับ V1 ไม่ได้", "C": "wasn't ใช้คู่กับ V1 ไม่ได้"}, "didn't + V1", S),
 ("B", 2, "D2", "She ______ her mother last weekend.", ["visit", "visited", "visits", "visiting"], "last weekend → visited", {"A": "ปัจจุบัน", "C": "ปัจจุบัน", "D": "ต้องมี was"}, "last → V2", S),
 ("A", 2, "D4", "Did you ______ the door?", ["lock", "locked", "locks", "locking"], "Did + V1", {"B": "หลัง Did ห้ามใช้ V2", "C": "หลัง Did ไม่เติม s", "D": "หลัง Did ไม่ใช้ V-ing"}, "Did + V1", S),
 ("C", 2, "D3", "We ______ a lot of photos on our trip.", ["take", "takes", "took", "taked"], "เล่าเรื่องทริปที่ผ่านมา take → took", {"A": "ปัจจุบัน", "B": "ปัจจุบัน", "D": "ไม่มีรูป taked"}, "take → took", S),
 ("D", 3, "D1", "Where ______ you last night? I called you three times.", ["was", "are", "did", "were"], "last night + you → were", {"A": "was ไม่ใช้กับ you", "B": "ปัจจุบัน", "C": "did ต้องตามด้วยกริยาแท้"}, "you + อดีต → were", S),
 ("B", 3, "D5", "Ken ______ the company in 2015.", ["leaves", "left", "leave", "leaved"], "in 2015 = อดีต leave → left", {"A": "ปัจจุบัน", "C": "ปัจจุบัน", "D": "ไม่มีรูป leaved"}, "in + ปีที่ผ่านมา → V2 · leave → left", S),
]
S09_SHEET = """
# S09 เอกสารสรุป: Past simple (เรื่องที่จบแล้ว)

**คำสัญญาณ:** yesterday, last week / year, two days ago, in 2015, this morning (ที่ผ่านไปแล้ว)

## was / were
| ประธาน | บอกเล่า | ปฏิเสธ | คำถาม |
|---|---|---|---|
| I / he / she / it | was | wasn't | Was she...? |
| you / we / they | were | weren't | Were you...? |

## กริยาแท้
| | รูป | ตัวอย่าง |
|---|---|---|
| บอกเล่า | V2 | I **worked**. She **went**. |
| ปฏิเสธ | didn't + V1 | She didn't **go**. (ไม่ใช่ didn't went) |
| คำถาม | Did + ประธาน + V1? | Did you **call**? → Yes, I did. |

## V2 ปกติ
work → worked · like → liked · study → studied · stop → stopped

## V2 พิเศษ 20 ตัวที่ต้องจำ
go-went · have-had · see-saw · buy-bought · take-took · make-made · get-got · come-came · write-wrote · meet-met · send-sent · leave-left · eat-ate · give-gave · tell-told · say-said · find-found · do-did · pay-paid · think-thought

## ทริค
1. เห็นคำบอกอดีต → V2
2. มี did / didn't แล้ว กริยาหลังเป็น V1 เสมอ
"""
S09_VIDEO = """
# S09 วิดีโอ: "เล่าเรื่องเมื่อวาน: was / were + V2" (ยาวประมาณ 7 นาที)

**รูปแบบ:** ผู้สอนพูดภาษาไทย ไทม์ไลน์เมื่อวานของพนักงานคนหนึ่ง
**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก 14 ข้อ

| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |
|---|---|---|---|
| 0:00–0:30 | Hook | "TOEIC ชอบเล่าว่าเมื่อวานเกิดอะไร ถ้าเห็น yesterday ให้คิด V2 ทันที" | ไทม์ไลน์ |
| 0:30–1:40 | was / were (D1) | ประธาน + อดีต · ตอบ Were you → I wasn't | ตาราง |
| 1:40–2:40 | V2 ปกติ (D2) | ed / d / ied / ซ้ำตัวท้าย | การ์ดคำ |
| 2:40–4:00 | V2 พิเศษ 20 ตัว (D3) | อ่านออกเสียงเป็นคู่ จัดกลุ่มเสียงคล้าย (bought / thought) | ตาราง 20 คำ |
| 4:00–5:00 | didn't / Did (D4) | อดีตอยู่ที่ did แล้ว กริยาหลังเป็น V1 | ลูกศรย้าย -ed ไปที่ did |
| 5:00–6:30 | สาธิต 3 ข้อ | ทำ P05, P09, P10 | ตัวจับเวลา |
| 6:30–7:00 | สรุป | "เห็นคำบอกอดีตใช้ V2 มี did แล้วใช้ V1 ต่อไปแบบฝึก 14 ข้อ" | ปุ่ม "เริ่มแบบฝึก" |
"""

if __name__ == "__main__":
    write(ROOT, "S07", S07_SHEET, S07_VIDEO, S07_RULES, sentence_items("STR-S07-P", "there_is_prepositions", "office_places", S07_P), sentence_items("STR-S07-M", "there_is_prepositions", "office_places", S07_M))
    write(ROOT, "S08", S08_SHEET, S08_VIDEO, S08_RULES, sentence_items("STR-S08-P", "present_continuous_can", "daily_routine", S08_P), sentence_items("STR-S08-M", "present_continuous_can", "daily_routine", S08_M))
    write(ROOT, "S09", S09_SHEET, S09_VIDEO, S09_RULES, sentence_items("STR-S09-P", "past_simple", "daily_routine", S09_P), sentence_items("STR-S09-M", "past_simple", "daily_routine", S09_M))

