"""EZPZ Grammar Zero week 1: Z01 sentence parts, Z02 to be + agreement, Z03 V1-V2-V3, Z04 the 12-tense map.
Usage: python -X utf8 <this> <repo root>"""
import sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from gz_common import write, video, S, N, M

ROOT = sys.argv[1]

# ============================================================ Z01
Z01_RULES = {
    "R1": "ประโยคพื้นฐาน = ประธาน (S) + กริยา (V) + กรรม (O) · ภาษาอังกฤษต้องมีกริยาทุกประโยค (I happy ✗ → I am happy ✓)",
    "R2": "noun = คน สัตว์ สิ่งของ (teacher, phone) · verb = การกระทำ (eat, go) · adjective = ขยายคำนาม (big, happy) · adverb = ขยายกริยา มักลงท้าย -ly (quickly)",
    "R3": "adjective อยู่หน้าคำนาม (a red car) หรือหลัง be (The car is red) · ภาษาไทยกลับกัน (รถสีแดง)",
    "R4": "adverb ขยายกริยา: She drives carefully. (ไม่ใช่ careful) · good → well",
    "R5": "ประธานใช้ I he she we they · กรรมใช้ me him her us them (She loves him. ✓)",
}
Z01_P = [
    (1, "R1", "My mother ______ a nurse.", "is", [("nurse", "ประโยคยังไม่มีกริยา"), ("very", "very ไม่ใช่กริยา"), ("good", "good เป็นคำคุณศัพท์ ไม่ใช่กริยา")],
     "ประโยคต้องมีกริยา ใช้ is เชื่อมประธานกับคำนาม", "เห็นประธาน + คำนาม แต่ไม่มีกริยา → เติม is / am / are", S),
    (1, "R2", "I drink ______ every morning.", "coffee", [("happy", "happy เป็นคำคุณศัพท์ ดื่มไม่ได้"), ("quickly", "quickly เป็นคำกริยาวิเศษณ์"), ("drink", "มีกริยา drink แล้ว ต้องการกรรม")],
     "หลังกริยา drink ต้องเป็นคำนาม (สิ่งที่ดื่ม)", "หลังกริยาที่มีกรรม → คำนาม", S),
    (1, "R3", "She has a ______ bag.", "new", [("newly", "newly เป็น adverb ขยายคำนามไม่ได้"), ("news", "news เป็นคำนาม แปลว่าข่าว"), ("renew", "renew เป็นกริยา")],
     "หน้าคำนาม bag ต้องเป็นคำคุณศัพท์ new", "a ___ + คำนาม → คำคุณศัพท์", S),
    (2, "R4", "He speaks English very ______.", "well", [("good", "good ขยายคำนาม ใช้ขยายกริยา speaks ไม่ได้"), ("nice", "nice เป็นคำคุณศัพท์"), ("better", "ไม่มีการเปรียบเทียบ")],
     "ขยายกริยา speaks ใช้ adverb well", "ขยายกริยา → adverb · good เปลี่ยนเป็น well", S),
    (1, "R5", "Tom is my friend. I see ______ every day.", "him", [("he", "he ใช้เป็นประธาน"), ("his", "his แปลว่า ของเขา ต้องมีคำนามตาม"), ("she", "Tom เป็นผู้ชาย และ she เป็นประธาน")],
     "หลังกริยา see เป็นตำแหน่งกรรม ใช้ him", "หลังกริยา → me him her us them", S),
    (2, "R1", "The children ______ in the garden.", "are playing", [("playing", "ขาด are"), ("is play", "is ใช้กับ V1 ไม่ได้"), ("play in", "ซ้ำคำ in")],
     "the children เป็นพหูพจน์ + กำลังเล่น = are playing", "V-ing ต้องมี am / is / are นำหน้าเสมอ", S),
    (2, "R2", "The ______ of this book is very interesting.", "story", [("tell", "tell เป็นกริยา"), ("interesting", "ซ้ำความหมายและเป็นคำคุณศัพท์"), ("tells", "tells เป็นกริยา")],
     "หลัง The และหน้า of ต้องเป็นคำนาม story", "The ___ of → คำนาม", S),
    (2, "R3", "This soup is ______.", "delicious", [("deliciously", "หลัง is ใช้คำคุณศัพท์ ไม่ใช่ adverb"), ("delicacy", "delicacy เป็นคำนาม แปลว่าอาหารชั้นดี ไม่เข้ากับประโยค"), ("taste", "taste เป็นกริยาหรือคำนาม ไม่ใช่คำบรรยายรสชาติ")],
     "หลัง is ใช้คำคุณศัพท์บอกลักษณะ", "is / am / are + คำคุณศัพท์", S),
    (2, "R4", "Please walk ______. The baby is sleeping.", "quietly", [("quiet", "quiet เป็นคำคุณศัพท์ ขยายกริยา walk ไม่ได้"), ("quite", "quite แปลว่าค่อนข้าง ความหมายไม่เข้า"), ("quietness", "เป็นคำนาม")],
     "ขยายกริยา walk ใช้ adverb quietly", "ขยายกริยา → adj + ly", S),
    (3, "R5", "My parents gave ______ a new phone for my birthday.", "me", [("I", "I เป็นประธาน"), ("my", "my ต้องมีคำนามตาม"), ("mine", "mine แปลว่าของฉัน ใช้แทนคำนาม")],
     "gave + คนที่ได้รับ ใช้รูปกรรม me", "หลังกริยา → รูปกรรม", S),
    (3, "R3", "We stayed in a ______ hotel near the beach.", "beautiful", [("beauty", "beauty เป็นคำนาม"), ("beautifully", "adverb ขยายคำนามไม่ได้"), ("beautify", "เป็นกริยา")],
     "a ___ hotel ต้องเป็นคำคุณศัพท์", "a + adj + คำนาม", S),
    (3, "R2", "She ______ the door and went out.", "opened", [("open", "เรื่องเกิดในอดีต (went) ต้องเป็น opened"), ("opening", "ขาด was และไม่เข้ากับ went"), ("openly", "openly เป็น adverb")],
     "ประโยคต้องมีกริยา และต้องเป็นอดีตให้เข้ากับ went", "and เชื่อมกริยา 2 ตัว → ใช้ tense เดียวกัน", N),
    (3, "R4", "The bus arrived ______ because of the rain.", "late", [("lately", "lately แปลว่า เมื่อเร็วๆ นี้ ไม่ใช่ สาย"), ("later", "later แปลว่าทีหลัง ไม่ได้เปรียบเทียบ"), ("lateness", "เป็นคำนาม")],
     "late เป็น adverb ได้เลย แปลว่ามาสาย", "คำพิเศษ: late, fast, hard ใช้เป็น adverb ได้โดยไม่เติม ly", M),
    (2, "R1", "I ______ hungry. Let's eat.", "am", [("is", "is ใช้กับ he / she / it"), ("are", "are ใช้กับ you / we / they"), ("have", "ภาษาอังกฤษใช้ I am hungry ไม่ใช่ I have hungry")],
     "hungry เป็นคำคุณศัพท์ ต้องมี am", "I + am · ภาษาไทย ฉันหิว แต่ภาษาอังกฤษต้องมี am", S),
]
Z01_M = [
    (1, "R1", "They ______ students.", "are", [("is", "is ใช้กับเอกพจน์"), ("am", "am ใช้กับ I"), ("be", "be ต้องผันก่อน")], "They + are", "they → are", S),
    (1, "R3", "It is a ______ day today.", "hot", [("hotly", "adverb ขยายคำนามไม่ได้"), ("heat", "heat เป็นคำนาม"), ("heats", "heats เป็นกริยา")], "หน้าคำนาม day ใช้คำคุณศัพท์", "a + adj + คำนาม", S),
    (2, "R4", "He runs very ______.", "fast", [("fastly", "ไม่มีคำนี้ fast ใช้เป็น adverb ได้เลย"), ("speedy", "speedy เป็นคำคุณศัพท์"), ("quick", "quick เป็นคำคุณศัพท์")], "fast เป็นทั้ง adj และ adverb", "fast ไม่เติม ly", S),
    (2, "R5", "Can you help ______? I can't open this box.", "me", [("I", "I เป็นประธาน"), ("my", "my ต้องมีคำนามตาม"), ("mine", "mine ใช้แทนคำนาม")], "หลัง help เป็นกรรม ใช้ me", "หลังกริยา → me", S),
    (2, "R2", "I need some ______ about the course.", "information", [("inform", "inform เป็นกริยา"), ("informative", "informative เป็นคำคุณศัพท์"), ("informed", "informed เป็นคำคุณศัพท์หรือ V2")], "หลัง some ต้องเป็นคำนาม", "some + คำนาม", S),
    (2, "R1", "My brother ______ in Chiang Mai.", "lives", [("living", "ขาด is"), ("life", "life เป็นคำนาม"), ("live", "ประธานคนเดียวต้องเติม s")], "ประโยคต้องมีกริยา ประธานคนเดียว → lives", "ต้องมีกริยา + เขาคนเดียวเติม s", S),
    (3, "R4", "Please read the instructions ______.", "carefully", [("careful", "เป็นคำคุณศัพท์ ขยายกริยา read ไม่ได้"), ("care", "เป็นคำนามหรือกริยา"), ("careless", "ความหมายตรงข้ามและเป็นคำคุณศัพท์")], "ขยายกริยา read ใช้ adverb", "ขยายกริยา → -ly", S),
    (3, "R3", "The new phone is very ______.", "expensive", [("expense", "expense เป็นคำนาม"), ("expensively", "หลัง is ใช้คำคุณศัพท์"), ("spend", "spend เป็นกริยา")], "หลัง is very ใช้คำคุณศัพท์", "very + adj", S),
]
Z01_SHEET = """
# Z01 เอกสารสรุป: ประโยคมีอะไรบ้าง

## สูตรประโยค 3 ตัว: S + V + O
| ประธาน (S) ใครทำ | กริยา (V) ทำอะไร | กรรม (O) ทำกับอะไร |
|---|---|---|
| I | drink | coffee. |
| My sister | likes | cats. |

**กฎเหล็ก:** ทุกประโยคต้องมีกริยา ภาษาไทยพูดว่า "ฉันหิว" ได้ แต่ภาษาอังกฤษต้องเป็น *I **am** hungry.*

## ชนิดของคำ 4 ตัวหลัก (ทริค: ถามคำถามกับคำนั้น)
| ชนิด | ถามว่า | ตัวอย่าง | สังเกตท้ายคำ |
|---|---|---|---|
| noun คำนาม | อะไร / ใคร? | teacher, information, story | -tion, -ment, -ness, -er |
| verb กริยา | ทำอะไร? | eat, open, inform | -ize, -en |
| adjective คุณศัพท์ | แบบไหน? (ขยายคำนาม) | big, beautiful, careful | -ful, -ous, -ive, -al |
| adverb กริยาวิเศษณ์ | ทำอย่างไร? (ขยายกริยา) | quickly, carefully, well | -ly |

## ตำแหน่งที่ต้องจำ
- **a / the + adjective + noun** → a *red* car (ภาษาไทยกลับกัน: รถสีแดง)
- **be + adjective** → The car is *red.*
- **verb + adverb** → She drives *carefully.*
- คำพิเศษ: good → **well** · fast, hard, late ใช้เป็น adverb ได้เลย (ไม่มี fastly)

## ประธาน vs กรรม
| ประธาน | I | he | she | we | they |
|---|---|---|---|---|---|
| **กรรม** (หลังกริยา) | me | him | her | us | them |

## จุดที่คนไทยพลาดบ่อย
- *I very happy* ✗ → I **am** very happy ✓
- *He speaks English good* ✗ → speaks English **well** ✓
- *My mother love I* ✗ → My mother **loves me** ✓
"""
Z01_V = video("Z01", "ประโยคอังกฤษต้องมีกริยาเสมอ", 6, [
    ("0:00", "0:30", "Hook", "\"ฉันหิว\" แปลว่า I hungry ได้ไหม? ประโยคแรกที่คนไทยพลาด", "ป้าย ✗ I hungry / ✓ I am hungry"),
    ("0:30", "2:00", "S + V + O (R1)", "ทุกประโยคต้องมีกริยา ใครทำ ทำอะไร ทำกับอะไร", "บล็อก 3 สี S / V / O"),
    ("2:00", "3:30", "ชนิดของคำ (R2)", "ถามคำถามกับคำ: อะไร / ทำอะไร / แบบไหน / ทำอย่างไร + ท้ายคำ", "ตาราง 4 ช่อง"),
    ("3:30", "4:30", "ตำแหน่ง adj / adv / กรรม (R3–R5)", "a red car, drives carefully, loves me", "ลูกศรขยาย"),
    ("4:30", "5:30", "สาธิต 3 ข้อ", "ทำ P01, P04, P05", "ตัวจับเวลา"),
    ("5:30", "6:00", "สรุป", "\"หาเลยว่ากริยาอยู่ไหน ถ้าไม่มี ประโยคผิด\" ต่อแบบฝึก 14 ข้อ", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P01** *My mother ______ a nurse.* ดูประโยค: มีประธาน My mother มีคำนาม nurse แต่ยังไม่มีกริยา → ต้องเติม is
- **P04** *He speaks English very ______.* ช่องว่างขยายกริยา speaks ไม่ได้ขยายคำนาม → adverb → good กลายเป็น well
- **P05** *I see ______ every day.* อยู่หลังกริยา see คือกรรม → he เปลี่ยนเป็น him
""")

# ============================================================ Z02
Z02_RULES = {
    "R1": "to be: I → am · he / she / it / คนเดียว → is · you / we / they / หลายคน → are",
    "R2": "ปฏิเสธ: am not / isn't / aren't · คำถาม: สลับ be ไปหน้าประธาน (Is she ...? Are they ...?)",
    "R3": "ทริค 'เขา เธอ มัน เติม s': he / she / it / ชื่อคนเดียว + V-s (works, goes, has)",
    "R4": "ประธานยาวให้หาคำนามหลัก: The box of pens IS ... (box คือหลัก) · Everyone / Each / Every + เอกพจน์",
    "R5": "ห้ามใช้ be + V1 ในประโยคเดียวกัน: She is work ✗ → She works ✓ หรือ She is working ✓",
}
Z02_P = [
    (1, "R1", "I ______ a student.", "am", [("is", "is ใช้กับ he / she / it"), ("are", "are ใช้กับ you / we / they"), ("be", "be ต้องผันก่อนใช้")], "I + am เสมอ", "I → am (คู่เดียวที่ต้องจำ)", S),
    (1, "R1", "We ______ from Thailand.", "are", [("is", "is ใช้กับเอกพจน์"), ("am", "am ใช้กับ I"), ("be", "be ต้องผันก่อน")], "We พหูพจน์ → are", "we / you / they → are", S),
    (1, "R3", "My father ______ to work by car.", "goes", [("go", "ประธานคนเดียวต้องเติม es"), ("going", "ขาด is"), ("is go", "is ใช้คู่กับ V1 ไม่ได้")], "My father = he → goes", "เขา เธอ มัน เติม s · go ลงท้าย o เติม es", S),
    (2, "R2", "______ your sister a doctor?", "Is", [("Are", "your sister เอกพจน์"), ("Do", "ประโยคมีคำนาม doctor ไม่มีกริยาแท้ จึงใช้ be"), ("Does", "ประโยคไม่มีกริยาแท้ ใช้ be")], "คำถามของ be: สลับ is ไปหน้าประธาน", "ไม่มีกริยาแท้ในประโยค → ถามด้วย is / are", N),
    (2, "R2", "They ______ at home now. They are at work.", "aren't", [("isn't", "isn't ใช้กับเอกพจน์"), ("don't", "ไม่มีกริยาแท้ ใช้ be"), ("not", "ต้องมี are")], "ประโยคหลังบอกว่าอยู่ที่ทำงาน → ไม่ได้อยู่บ้าน", "ปฏิเสธ be: aren't / isn't", S),
    (2, "R3", "She ______ two brothers.", "has", [("have", "she ต้องใช้ has"), ("haves", "ไม่มีรูปนี้"), ("is have", "is ใช้คู่กับ V1 ไม่ได้")], "she + has", "have → has กับ เขา เธอ มัน", S),
    (2, "R5", "My cat ______ fish.", "likes", [("is like", "is ใช้คู่กับ V1 ไม่ได้"), ("like", "ประธานคนเดียวต้องเติม s"), ("liking", "ขาด is และ like ไม่ใช้รูป ing")], "my cat = it → likes", "มีกริยาแท้แล้วไม่ต้องมี is", S),
    (2, "R3", "The shop ______ at 9 a.m.", "opens", [("open", "the shop เอกพจน์ต้องเติม s"), ("is open at", "ซ้ำคำ at"), ("opening", "ขาด is")], "the shop = it → opens", "คำนามเอกพจน์ = it → เติม s", S),
    (3, "R4", "The box of pens ______ on the table.", "is", [("are", "หลักคือ box ไม่ใช่ pens"), ("am", "am ใช้กับ I"), ("be", "ต้องผัน be")], "คำนามหลักคือ the box (เอกพจน์)", "ตัดส่วน of ... ทิ้ง แล้วดูคำนามข้างหน้า", N),
    (3, "R4", "Everyone in my class ______ English.", "speaks", [("speak", "everyone นับเป็นเอกพจน์"), ("are speaking at", "everyone ใช้ is ไม่ใช่ are และ speak English ไม่ต้องมี at"), ("speaking", "ขาด is")], "everyone ใช้กริยาเอกพจน์", "every- / each / -one / -body = เอกพจน์", N),
    (3, "R5", "He ______ in a hospital.", "works", [("is work", "is + V1 ผิด"), ("work", "he ต้องเติม s"), ("working", "ขาด is")], "he + works", "ห้าม be + V1", S),
    (3, "R2", "A: Are you tired?\nB: Yes, I ______.", "am", [("are", "ตอบด้วย I ใช้ am"), ("do", "ถามด้วย Are ตอบด้วย be"), ("is", "is ใช้กับ he / she / it")], "ตอบสั้น Yes, I am.", "ถามด้วยตัวไหน ตอบด้วยตัวนั้นที่ผันตามประธาน", S),
    (3, "R4", "My friends and I ______ ready.", "are", [("am", "ประธานคือ friends and I = we"), ("is", "ประธานหลายคน"), ("be", "ต้องผัน be")], "A and B = พหูพจน์ → are", "and รวมประธาน = เรา / พวกเขา → are", N),
    (4, "R3", "My brother ______ TV in the evening.", "watches", [("watch", "ต้องเติม es"), ("watchs", "ลงท้าย ch ต้องเติม es"), ("is watch", "is + V1 ผิด")], "watch ลงท้าย ch → watches", "ลงท้าย s, sh, ch, x, o → es", S),
]
Z02_M = [
    (1, "R1", "It ______ very cold today.", "is", [("are", "are ใช้กับพหูพจน์"), ("am", "am ใช้กับ I"), ("be", "ต้องผัน be")], "it → is", "it → is", S),
    (1, "R3", "Nok ______ in a bank.", "works", [("work", "ชื่อคนเดียวเติม s"), ("is work", "is + V1 ผิด"), ("working", "ขาด is")], "Nok = she → works", "ชื่อคนเดียว = he / she", S),
    (2, "R2", "______ they your parents?", "Are", [("Is", "they ใช้ are"), ("Do", "ไม่มีกริยาแท้ ใช้ be"), ("Am", "am ใช้กับ I")], "they + are · คำถามสลับไปหน้า", "ไม่มีกริยาแท้ → ถามด้วย be", S),
    (2, "R3", "My grandmother ______ coffee every morning.", "drinks", [("drink", "ต้องเติม s"), ("is drink", "is + V1 ผิด"), ("drinking", "ขาด is")], "grandmother = she → drinks", "เขา เธอ มัน เติม s", S),
    (2, "R2", "He ______ a teacher. He is a doctor.", "isn't", [("aren't", "he ใช้ isn't"), ("doesn't", "ไม่มีกริยาแท้ ใช้ be"), ("not", "ต้องมี is")], "เป็นหมอ ไม่ใช่ครู → isn't", "ปฏิเสธ be: isn't / aren't", S),
    (3, "R4", "The students in this room ______ quiet.", "are", [("is", "หลักคือ students (พหูพจน์)"), ("am", "am ใช้กับ I"), ("be", "ต้องผัน")], "ตัด in this room ทิ้ง เหลือ The students → are", "ตัดส่วนขยายแล้วดูคำนามหลัก", N),
    (3, "R5", "She ______ English at a school.", "teaches", [("is teach", "is + V1 ผิด"), ("teach", "she ต้องเติม es"), ("teachs", "ลงท้าย ch ต้องเติม es")], "she + teaches", "ห้าม be + V1 · ch → es", S),
    (3, "R4", "Each child ______ a book.", "has", [("have", "each นับเป็นเอกพจน์"), ("are having a", "each ไม่ใช้ are, have (มี) ไม่ใช้ ing และ a ซ้ำกับ a book"), ("haves", "ไม่มีรูปนี้")], "each + เอกพจน์ → has", "each / every → เอกพจน์", N),
]
Z02_SHEET = """
# Z02 เอกสารสรุป: Verb to be + ประธานกับกริยาต้องตรงกัน

## to be (เป็น อยู่ คือ)
| ประธาน | บอกเล่า | ปฏิเสธ | คำถาม |
|---|---|---|---|
| I | am | am not | Am I ...? |
| he / she / it / ชื่อคนเดียว | is | isn't | Is she ...? |
| you / we / they / หลายคน | are | aren't | Are they ...? |

## ทริค "เขา เธอ มัน เติม s"
ถ้าประธานคือ **เขา (he) เธอ (she) มัน (it)** หรือคำนามคนเดียว / สิ่งเดียว → กริยาเติม s
| กริยา | เขา เธอ มัน |
|---|---|
| ทั่วไป | work**s**, like**s** |
| ลงท้าย s, sh, ch, x, o | watch**es**, go**es**, do**es** |
| พยัญชนะ + y | stud**ies** |
| have | **has** |

## ประธานหลอก (หาคำนามหลัก)
- The box **of pens** is ... → ตัด of pens ทิ้ง เหลือ box = เอกพจน์
- Everyone / Each / Every + เอกพจน์ → Everyone **is** / Each child **has**
- A **and** B = พหูพจน์ → My friends and I **are**

## กฎห้าม be + V1
| ✗ | ✓ |
|---|---|
| She is work. | She **works**. (เป็นประจำ) |
| | She **is working**. (กำลังทำ) |
"""
Z02_V = video("Z02", "เขา เธอ มัน เติม s", 6, [
    ("0:00", "0:30", "Hook", "\"She is work\" ผิดตรงไหน? คนไทยพลาดเยอะที่สุด", "ป้ายถูก-ผิด"),
    ("0:30", "1:50", "to be (R1–R2)", "I am / he is / they are + ปฏิเสธ + คำถามสลับตำแหน่ง", "ตาราง to be"),
    ("1:50", "3:00", "เขา เธอ มัน เติม s (R3)", "ร้องจำ เขา เธอ มัน เติม s + es / ies / has", "ตารางเติม s"),
    ("3:00", "4:00", "ประธานหลอก + ห้าม be + V1 (R4–R5)", "ตัด of ... ทิ้ง · everyone เอกพจน์ · She is work ✗", "กรรไกรตัดคำ"),
    ("4:00", "5:30", "สาธิต 3 ข้อ", "ทำ P03, P07, P09", "ตัวจับเวลา"),
    ("5:30", "6:00", "สรุป", "\"หาประธาน ถาม เขา เธอ มัน ไหม แล้วค่อยเลือก\"", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P03** *My father ______ to work by car.* My father = เขา → เติม s · go ลงท้าย o → goes
- **P07** *My cat ______ fish.* มีกริยาแท้ like แล้ว ไม่ต้องมี is · my cat = มัน → likes
- **P09** *The box of pens ______ on the table.* ตัด of pens ทิ้ง เหลือ The box → is
""")

# ============================================================ Z03
Z03_RULES = {
    "R1": "กริยาปกติ: V2 = V3 = เติม -ed (work-worked-worked) · ลงท้าย e เติม d (live-lived) · พยัญชนะ + y → ied (study-studied) · สระเสียงสั้น + พยัญชนะ เบิ้ลตัวท้าย (stop-stopped)",
    "R2": "กลุ่ม AAA เหมือนกันทั้ง 3 ช่อง: cut, put, hit, cost, let, set, shut, read (อ่าน V2/V3 ออกเสียง 'เร้ด')",
    "R3": "กลุ่ม ABB ช่อง 2 = ช่อง 3: buy-bought, think-thought, bring-brought, teach-taught, catch-caught, send-sent, keep-kept, sleep-slept, feel-felt, leave-left, make-made, say-said, pay-paid, tell-told, sell-sold, find-found, have-had",
    "R4": "กลุ่ม ABA ช่อง 1 = ช่อง 3: come-came-come, become-became-become, run-ran-run",
    "R5": "กลุ่ม ABC ต่างกันทั้ง 3 ช่อง: go-went-gone, see-saw-seen, eat-ate-eaten, take-took-taken, write-wrote-written, speak-spoke-spoken, give-gave-given, do-did-done · กลุ่มเสียง i-a-u: drink-drank-drunk, swim-swam-swum, begin-began-begun, sing-sang-sung",
}
Z03_P = [
    (1, "R1", "Yesterday I ______ my room.", "cleaned", [("clean", "yesterday ต้องใช้ V2"), ("cleaning", "ขาด was"), ("cleans", "เป็นปัจจุบัน")], "yesterday = อดีต → V2 cleaned", "yesterday → V2", S),
    (1, "R5", "We ______ to the beach last weekend.", "went", [("go", "last weekend ต้องใช้ V2"), ("gone", "gone เป็น V3 ต้องมี have"), ("goed", "ไม่มีรูปนี้ go เป็นกริยาไม่ปกติ")], "go-went-gone ใช้ V2 went", "last ... → V2 · go → went", S),
    (2, "R3", "She ______ a new dress last Saturday.", "bought", [("buyed", "buy เป็นกริยาไม่ปกติ"), ("brought", "brought เป็น V2 ของ bring แปลว่านำมา"), ("buy", "ต้องใช้ V2")], "buy-bought-bought", "buy → bought (ซื้อ) · bring → brought (นำมา) ระวังสะกดคล้าย", N),
    (2, "R1", "The bus ______ in front of the school.", "stopped", [("stoped", "สระสั้น + พยัญชนะต้องเบิ้ล p"), ("stopping", "ขาด was"), ("stops at", "*stops at in front of* ใช้ at ซ้อนกับ in front of ไม่ได้")], "stop → stopped (เบิ้ล p)", "คำพยางค์เดียว สระสั้น + พยัญชนะ 1 ตัว → เบิ้ลตัวท้าย", S),
    (2, "R2", "He ______ his finger while he was cooking.", "cut", [("cutted", "cut เป็นกลุ่ม AAA ไม่เติม ed"), ("cuts", "เป็นปัจจุบัน"), ("cutting", "ขาด was")], "cut-cut-cut", "กลุ่ม AAA: cut put hit cost ไม่เปลี่ยนรูป", S),
    (2, "R1", "My sister ______ English in London last year.", "studied", [("studyed", "พยัญชนะ + y ต้องเปลี่ยนเป็น ied"), ("studys", "ไม่มีรูป *studys* พยัญชนะ + y ต้องเปลี่ยนเป็น ies"), ("study", "มี last year บอกอดีต ต้องใช้ V2 คือ studied")], "study → studied", "พยัญชนะ + y → ied", S),
    (2, "R3", "I ______ very tired after the trip.", "felt", [("feeled", "feel เป็นกลุ่ม ABB"), ("fell", "fell เป็น V2 ของ fall แปลว่าล้ม"), ("feel at", "feel ตามด้วยคำคุณศัพท์ (tired) ได้เลย ไม่มี at")], "feel-felt-felt", "feel → felt (รู้สึก) · fall → fell (ล้ม)", N),
    (3, "R5", "I have ______ this movie three times.", "seen", [("saw", "หลัง have ใช้ V3"), ("see", "หลัง have ใช้ V3"), ("seed", "ไม่มีรูปนี้")], "have + V3 → seen", "have / has / had + V3 เสมอ", S),
    (3, "R4", "She has ______ a famous singer.", "become", [("became", "หลัง has ใช้ V3"), ("becomed", "ไม่มีรูปนี้"), ("becoming at", "หลัง has ต้องใช้ V3 *become* และไม่มี at หน้า a famous singer")], "become-became-become V3 = become", "กลุ่ม ABA: ช่อง 3 กลับมาเหมือนช่อง 1", N),
    (3, "R5", "Have you ever ______ in the sea?", "swum", [("swam", "swam เป็น V2"), ("swimmed", "ไม่มีรูปนี้"), ("swim", "หลัง have ต้องเป็น V3")], "swim-swam-swum", "กลุ่มเสียง i-a-u: swim swam swum", N),
    (3, "R3", "He ______ me a funny story yesterday.", "told", [("telled", "tell เป็นกริยาไม่ปกติ"), ("tell", "yesterday ต้องเป็น V2"), ("talked", "talk ต้องมี to และความหมายไม่เข้ากับ story")], "tell-told-told", "tell → told · sell → sold", S),
    (4, "R5", "They have already ______ lunch.", "eaten", [("ate", "ate เป็น V2"), ("eat", "หลัง have ใช้ V3"), ("eated", "ไม่มีรูปนี้")], "eat-ate-eaten", "V3 กลุ่ม ABC มัก ลงท้าย -en: eaten, taken, written, spoken", S),
    (4, "R2", "Last night I ______ a book before bed.", "read", [("readed", "read เป็นกลุ่ม AAA"), ("reads", "เป็นปัจจุบัน"), ("red", "red แปลว่าสีแดง แม้ออกเสียงเหมือน V2")], "read-read-read (V2 ออกเสียง เร้ด)", "read เขียนเหมือนเดิม แต่ V2/V3 ออกเสียง เร้ด", N),
    (4, "R5", "The movie had already ______ when we arrived.", "begun", [("began", "หลัง had ใช้ V3"), ("begin", "หลัง had ใช้ V3"), ("beginned", "ไม่มีรูปนี้")], "begin-began-begun", "i-a-u: begin began begun", N),
]
Z03_M = [
    (1, "R1", "They ______ football yesterday.", "played", [("play", "yesterday ต้องใช้ V2"), ("plaied", "สระ + y ไม่เปลี่ยนเป็น ied"), ("playing", "ขาด were")], "play → played (สระ + y เติม ed เลย)", "สระ + y → ed", S),
    (2, "R3", "I ______ my keys at home this morning.", "left", [("leaved", "leave เป็นกริยาไม่ปกติ"), ("leave", "เหตุการณ์จบแล้ว ต้องใช้ V2"), ("lived", "lived แปลว่าอาศัยอยู่")], "leave-left-left", "leave → left", S),
    (2, "R5", "She ______ a letter to her friend.", "wrote", [("written", "written เป็น V3 ต้องมี have"), ("writed", "ไม่มีรูปนี้"), ("writes at", "write ตามด้วยกรรม (a letter) ได้เลย ไม่มี at")], "write-wrote-written V2 = wrote", "ไม่มี have → V2", S),
    (2, "R2", "The ticket ______ 500 baht last year.", "cost", [("costed", "cost เป็นกลุ่ม AAA"), ("costs at", "last year เป็นอดีต และ cost ตามด้วยราคาได้เลย ไม่มี at"), ("costing", "ขาด was")], "cost-cost-cost", "AAA: cost ไม่เปลี่ยน", S),
    (3, "R5", "Have you ______ your homework?", "done", [("did", "หลัง have ใช้ V3"), ("do", "หลัง have ใช้ V3"), ("doed", "ไม่มีรูปนี้")], "do-did-done", "have + V3: done", S),
    (3, "R4", "The bus has ______ late again.", "come", [("came", "หลัง has ใช้ V3"), ("comed", "ไม่มีรูปนี้"), ("coming at", "หลัง has ต้องใช้ V3 *come* และไม่มี at หน้า late")], "come-came-come", "ABA: V3 = V1", N),
    (3, "R5", "I have never ______ Korean food.", "eaten", [("ate", "ate เป็น V2"), ("eat", "หลัง have ใช้ V3"), ("eating", "หลัง have ต้องใช้ V3 *eaten* ไม่ใช่ V-ing")], "eat-ate-eaten", "have + V3", S),
    (4, "R5", "He has ______ too much coffee today.", "drunk", [("drank", "drank เป็น V2"), ("drinked", "ไม่มีรูปนี้"), ("drink", "หลัง has ใช้ V3")], "drink-drank-drunk", "i-a-u: drink drank drunk", N),
]
Z03_SHEET = """
# Z03 เอกสารสรุป: กริยา 3 ช่อง V1 V2 V3

**ใช้ที่ไหน:** V1 = ปัจจุบัน · V2 = อดีต (yesterday, last ...) · V3 = หลัง have / has / had และใน passive (be + V3)

## กริยาปกติ: เติม -ed (V2 = V3)
| แบบ | ตัวอย่าง |
|---|---|
| ทั่วไป | work → work**ed** |
| ลงท้าย e | live → live**d** |
| พยัญชนะ + y | study → stud**ied** (แต่ play → play**ed**) |
| สระสั้น + พยัญชนะ 1 ตัว | stop → sto**pped**, plan → pla**nned** |

## ทริค: จำกริยาไม่ปกติเป็น 4 กลุ่ม (ไม่ต้องท่องทีละตัว)
| กลุ่ม | รูปแบบ | ตัวอย่าง |
|---|---|---|
| **AAA** เหมือนกันหมด | cut cut cut | put, hit, cost, let, set, shut, read (V2 ออกเสียง เร้ด) |
| **ABB** ช่อง 2 = ช่อง 3 | buy bought bought | think-thought, bring-brought, teach-taught, catch-caught (กลุ่ม **-ought / -aught**) · send-sent, keep-kept, sleep-slept, feel-felt, leave-left (กลุ่ม **-t**) · make-made, say-said, pay-paid, tell-told, sell-sold, find-found, have-had |
| **ABA** ช่อง 1 = ช่อง 3 | come came come | become, run |
| **ABC** ต่างกันหมด | go went gone | see-saw-seen, eat-ate-eaten, take-took-taken, write-wrote-written, speak-spoke-spoken, give-gave-given, do-did-done |

**กลุ่มเสียง i → a → u:** drink drank drunk · swim swam swum · begin began begun · sing sang sung · ring rang rung

**ทริคเสริม:** V3 ของกลุ่ม ABC มักลงท้าย **-en / -n** (eaten, taken, written, spoken, given, seen, done)

## คู่ที่สะกดคล้ายกัน (หลอกบ่อย)
| | | |
|---|---|---|
| buy → **bought** (ซื้อ) | bring → **brought** (นำมา) | |
| feel → **felt** (รู้สึก) | fall → **fell** (ล้ม) | |
| leave → **left** (ออกจาก) | live → **lived** (อาศัย) | |
"""
Z03_V = video("Z03", "จำกริยา 3 ช่องเป็นกลุ่ม ไม่ต้องท่องทีละตัว", 7, [
    ("0:00", "0:30", "Hook", "กริยาไม่ปกติมีเป็นร้อยตัว แต่จริงๆ แบ่งได้แค่ 4 กลุ่ม", "การ์ด 4 กลุ่มลอยขึ้นมา"),
    ("0:30", "1:40", "เติม -ed (R1)", "4 กฎ ed / d / ied / เบิ้ลตัวท้าย", "ตารางเติม ed"),
    ("1:40", "4:00", "4 กลุ่ม AAA ABB ABA ABC (R2–R5)", "จับกลุ่ม -ought, -t, i-a-u และ V3 ลงท้าย -en", "การ์ดแยกกลุ่มสีต่างกัน"),
    ("4:00", "4:40", "คู่หลอก", "bought / brought · felt / fell · left / lived", "ป้ายเปรียบเทียบ"),
    ("4:40", "6:20", "สาธิต 3 ข้อ", "ทำ P03, P08, P10", "ตัวจับเวลา"),
    ("6:20", "7:00", "สรุป", "\"เห็น have ใช้ V3 · เห็น yesterday ใช้ V2\"", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P03** *She ______ a new dress last Saturday.* last Saturday → V2 · buy อยู่กลุ่ม -ought → bought ระวัง brought คือ bring
- **P08** *I have ______ this movie three times.* เห็น have → V3 · see-saw-seen → seen
- **P10** *Have you ever ______ in the sea?* Have → V3 · swim อยู่กลุ่มเสียง i-a-u → swum
""")

# ============================================================ Z04
Z04_RULES = {
    "R1": "12 Tense = 3 เวลา (Present / Past / Future) × 4 รูปแบบ (Simple / Continuous / Perfect / Perfect Continuous)",
    "R2": "ทริคตัวช่วยตัวแรกบอกเวลา: am/is/are/have/has/do/does = ปัจจุบัน · was/were/had/did = อดีต · will = อนาคต",
    "R3": "ทริคท้ายกริยาบอกรูปแบบ: V-ing = กำลัง (Continuous) · V3 = แล้ว (Perfect) · been + V-ing = ทำมาตลอดจนถึงจุดนั้น (Perfect Continuous)",
    "R4": "สูตรต่อบล็อก: Continuous = be + V-ing · Perfect = have + V3 · Perfect Continuous = have + been + V-ing (บล็อก Perfect ต่อด้วยบล็อก Continuous)",
    "R5": "Simple ไม่มีตัวช่วยในประโยคบอกเล่า: V1 / V-s (ปัจจุบัน) · V2 (อดีต) · will + V1 (อนาคต)",
}
Z04_P = [
    (1, "R3", "Look! The baby ______.", "is sleeping", [("sleeps", "Look! บอกว่ากำลังเกิดตอนนี้"), ("slept", "เป็นอดีต"), ("has slept", "Perfect = ทำเสร็จแล้ว ไม่ใช่กำลังทำ")],
     "Look! = กำลังเกิด → am/is/are + V-ing", "กำลัง = be + ing", S),
    (1, "R5", "I ______ to work by bus every day.", "go", [("am going", "every day = ทำประจำ ไม่ใช่กำลังทำ"), ("went", "every day ไม่ใช่อดีต"), ("have gone", "ไม่ได้บอกว่าทำเสร็จ")],
     "every day = Present Simple ใช้ V1", "ไม่มีตัวช่วย + V1 = Present Simple", S),
    (2, "R2", "We ______ dinner when you called.", "were having", [("are having", "when you called เป็นอดีต"), ("will have", "เป็นอนาคต"), ("have", "ไม่ใช่ทำประจำ")],
     "ตอนที่คุณโทรมา (อดีต) เรากำลังกินข้าว → was/were + V-ing", "ตัวช่วยอดีต (were) + ing = Past Continuous", N),
    (2, "R4", "She ______ in Bangkok since 2020.", "has lived", [("lives", "since บอกว่าเริ่มในอดีตต่อเนื่องถึงตอนนี้"), ("lived", "since ใช้กับ Perfect"), ("is living since", "since ซ้ำสองครั้ง และ since ต้องใช้ has + V3 ไม่ใช่ is + ing")],
     "since + จุดเวลา → have/has + V3", "since / for → บล็อก Perfect (have + V3)", S),
    (2, "R5", "I ______ my grandparents tomorrow.", "will visit", [("visited", "tomorrow เป็นอนาคต"), ("visit", "ต้องมี will"), ("have visited", "Perfect ไม่ใช้กับ tomorrow")],
     "tomorrow → will + V1", "อนาคต → will + V1", S),
    (2, "R2", "They ______ the movie last night.", "watched", [("watch", "last night เป็นอดีต"), ("have watched", "Present Perfect ไม่ใช้กับเวลาที่จบแล้ว (last night)"), ("will watch", "เป็นอนาคต")],
     "last night → V2", "เวลาในอดีตที่จบแล้ว → V2", S),
    (3, "R4", "By next year, I ______ here for ten years.", "will have worked", [("will work", "by + เวลาในอนาคต ต้องเป็น Perfect"), ("have worked", "next year เป็นอนาคต ตัวช่วยต้องเป็น will"), ("worked", "เป็นอดีต")],
     "By + อนาคต = เสร็จแล้วก่อนจุดนั้น → will have + V3", "ตัวช่วย will (อนาคต) + have V3 (แล้ว)", N),
    (3, "R4", "When I arrived, the train ______.", "had left", [("has left", "arrived เป็นอดีต ตัวช่วยต้องเป็น had"), ("leaves", "เป็นปัจจุบัน"), ("will leave", "เป็นอนาคต")],
     "รถไฟออกไปก่อนที่ฉันมาถึง (อดีตซ้อนอดีต) → had + V3", "had + V3 = เกิดก่อนอีกเหตุการณ์ในอดีต", N),
    (3, "R3", "I ______ for you for two hours! Where were you?", "have been waiting", [("am waiting", "for two hours บอกระยะเวลาที่ทำมาจนถึงตอนนี้"), ("waited", "ยังรออยู่จนถึงตอนนี้ ไม่ใช่จบในอดีต"), ("will wait", "เป็นอนาคต")],
     "รอมาตลอด 2 ชั่วโมงจนถึงตอนนี้ → have been + V-ing", "for + ช่วงเวลา + ทำมาต่อเนื่อง → have been + ing", N),
    (3, "R2", "This time tomorrow, I ______ on a beach in Phuket.", "will be lying", [("am lying", "tomorrow เป็นอนาคต"), ("lay", "เป็นอดีต"), ("have lain", "ไม่ได้บอกว่าเสร็จแล้ว")],
     "พรุ่งนี้เวลานี้ = จะกำลังทำ → will be + V-ing", "will (อนาคต) + be ing (กำลัง)", N),
    (3, "R1", "She ______ her homework yet.", "hasn't finished", [("didn't finish yet", "yet ใช้กับ Present Perfect"), ("isn't finishing", "ความหมายไม่ใช่กำลังทำ"), ("doesn't finish", "ไม่ใช่ทำเป็นประจำ")],
     "yet → Present Perfect ปฏิเสธ hasn't + V3", "yet / already / ever → have + V3", N),
    (4, "R4", "He was tired because he ______ all day.", "had been working", [("has been working", "was เป็นอดีต ตัวช่วยต้องเป็น had"), ("is working", "เป็นปัจจุบัน"), ("will work", "เป็นอนาคต")],
     "ทำงานมาตลอดวันก่อนจุดในอดีต → had been + V-ing", "had (อดีต) + been ing (ทำมาตลอด)", N),
    (4, "R2", "______ you see the news this morning?", "Did", [("Do", "this morning ผ่านไปแล้ว เป็นอดีต"), ("Have", "หลังช่องว่างคือ see (V1) ไม่ใช่ V3"), ("Are", "Are + V1 ผิด")],
     "see เป็น V1 + เหตุการณ์ในอดีต → Did", "ตัวช่วยอดีต + V1 = Did", N),
    (4, "R3", "The children ______ TV when the lights went out.", "were watching", [("watched", "ไฟดับระหว่างที่กำลังดู ต้องใช้รูปกำลัง"), ("have watched", "Perfect ไม่ใช่เหตุการณ์ที่กำลังเกิด"), ("are watching", "went out เป็นอดีต")],
     "กำลังดูทีวีอยู่ แล้วไฟดับ → were + V-ing", "เหตุการณ์ยาวที่ถูกขัดจังหวะ → Past Continuous", N),
]
Z04_M = [
    (1, "R3", "Be quiet! I ______ on the phone.", "am talking", [("talk", "Be quiet! = ตอนนี้"), ("talked", "เป็นอดีต"), ("have talked", "ไม่ได้เสร็จแล้ว")], "ตอนนี้กำลังคุย → am + V-ing", "กำลัง = be + ing", S),
    (1, "R5", "He ______ his car last week.", "sold", [("sells", "last week เป็นอดีต"), ("has sold", "last week ไม่ใช้กับ Perfect"), ("will sell", "เป็นอนาคต")], "last week → V2 sold", "last ... → V2", S),
    (2, "R4", "I ______ this phone for three years.", "have had", [("have", "for three years ต่อเนื่องมาถึงตอนนี้"), ("had", "ยังมีอยู่ ไม่ใช่จบในอดีต"), ("am having", "have ที่แปลว่ามีไม่ใช้ ing")], "for + ช่วงเวลา → have + V3", "for / since → have + V3", N),
    (2, "R2", "It ______ when we left the house.", "was raining", [("is raining", "left เป็นอดีต"), ("rains", "เป็นปัจจุบัน"), ("will rain", "เป็นอนาคต")], "ตอนออกจากบ้าน (อดีต) ฝนกำลังตก", "was + ing = Past Continuous", N),
    (3, "R4", "By the time we got there, the shop ______.", "had closed", [("has closed", "got เป็นอดีต ใช้ had"), ("closes", "เป็นปัจจุบัน"), ("was closing at", "ร้านปิดก่อนเราไปถึงต้องใช้ had + V3 และ at ลอยท้ายประโยคไม่ได้")], "ร้านปิดก่อนเราไปถึง → had + V3", "อดีตซ้อนอดีต → had V3", N),
    (3, "R2", "Next month she ______ to Japan.", "will travel", [("travelled", "next month เป็นอนาคต"), ("travels at", "*travels at to* ใช้ at ซ้อนกับ to ไม่ได้"), ("has travelled", "ไม่ใช่เสร็จแล้ว")], "next month → will + V1", "next ... → will", S),
    (3, "R3", "They ______ English for six months now.", "have been learning", [("learn", "ระยะเวลาต่อเนื่องถึงตอนนี้"), ("learned", "ยังเรียนอยู่"), ("are learning since", "since ซ้อนกับ for ไม่ได้ และ for ... now ต้องใช้ have been + ing")], "เรียนมา 6 เดือนจนถึงตอนนี้และยังเรียนอยู่", "for ... now + ยังทำอยู่ → have been + ing", N),
    (4, "R4", "By 2030, they ______ the new airport.", "will have built", [("will build", "By + อนาคต = เสร็จก่อนจุดนั้น"), ("have built", "2030 เป็นอนาคต ต้องมี will"), ("built", "เป็นอดีต")], "เสร็จก่อนปี 2030 → will have + V3", "By + อนาคต → will have V3", N),
]
Z04_SHEET = """
# Z04 เอกสารสรุป: แผนที่ 12 Tense (ตาราง 3 × 4)

## ทริคที่ 1: 12 Tense ไม่ใช่ 12 เรื่อง แต่คือ 3 เวลา × 4 รูปแบบ
| | **Simple** (ทำ / เป็นประจำ / ข้อเท็จจริง) | **Continuous** (กำลัง) | **Perfect** (แล้ว) | **Perfect Continuous** (ทำมาตลอดจนถึง...) |
|---|---|---|---|---|
| **Present** | I **work** / She work**s** | I **am working** | I **have worked** | I **have been working** |
| **Past** | I **worked** | I **was working** | I **had worked** | I **had been working** |
| **Future** | I **will work** | I **will be working** | I **will have worked** | I **will have been working** |

## ทริคที่ 2: อ่านประโยคจากหัวกับท้าย
- **ตัวช่วยตัวแรกบอกเวลา:** am / is / are / have / has / do / does = ปัจจุบัน · was / were / had / did = อดีต · will = อนาคต
- **ท้ายกริยาบอกรูปแบบ:** **-ing** = กำลัง · **V3** = แล้ว · **been + -ing** = ทำมาตลอด

ตัวอย่าง *She **had been** work**ing*** → had = อดีต · been + ing = ทำมาตลอด → Past Perfect Continuous

## ทริคที่ 3: สูตรต่อบล็อก (ต่อเลโก้)
| บล็อก | สูตร | ความหมายไทย |
|---|---|---|
| Continuous | **be + V-ing** | กำลัง |
| Perfect | **have + V3** | แล้ว / มาตั้งแต่ |
| Perfect Continuous | **have + been + V-ing** | (บล็อก Perfect: have + V3 ของ be = been) + (บล็อก ing) |

แล้วผันตัวแรกตามเวลา: be → am/is/are, was/were, will be · have → have/has, had, will have

## ทริคที่ 4: ภาษาไทยช่วยจำ
| ภาษาไทย | ภาษาอังกฤษ |
|---|---|
| **จะ** | will |
| **กำลัง** | be + ing |
| **แล้ว** | have + V3 |
| **กำลัง...มาตลอด** | have been + ing |

## ไทม์ไลน์ 4 รูปแบบ
```
Simple              ●        ●        ●      (ทำเป็นครั้งๆ / ประจำ)
Continuous        ~~~~~|~~~~~               (กำลังทำ ณ จุดนั้น)
Perfect           ●────────►|               (เสร็จแล้ว ก่อนจุดนั้น)
Perfect Cont.     ~~~~~~~~~~|               (ทำมาตลอด จนถึงจุดนั้น)
                            ↑ จุดที่พูดถึง (ตอนนี้ / ในอดีต / ในอนาคต)
```
"""
Z04_V = video("Z04", "12 Tense ในตารางเดียว: หัวบอกเวลา ท้ายบอกรูปแบบ", 8, [
    ("0:00", "0:40", "Hook", "\"12 Tense ไม่ต้องท่อง 12 สูตร จำแค่ 3 + 4\"", "ตาราง 3×4 ว่างๆ"),
    ("0:40", "2:20", "3 เวลา × 4 รูปแบบ (R1)", "เติมตารางทีละช่องด้วยกริยา work", "ตารางเติมทีละช่อง"),
    ("2:20", "3:40", "หัวบอกเวลา ท้ายบอกรูปแบบ (R2–R3)", "ดูตัวช่วยตัวแรก + ท้ายกริยา อ่าน tense ได้ทันที", "ไฮไลต์สีหัว-ท้าย"),
    ("3:40", "5:00", "สูตรต่อบล็อก (R4–R5)", "be + ing / have + V3 / have + been + ing ต่อกันเหมือนเลโก้", "บล็อกเลโก้ 3 สี"),
    ("5:00", "5:40", "ภาษาไทยช่วยจำ + ไทม์ไลน์", "จะ = will · กำลัง = be + ing · แล้ว = have + V3", "ไทม์ไลน์ 4 แบบ"),
    ("5:40", "7:20", "สาธิต 3 ข้อ", "ทำ P03, P07, P09", "ตัวจับเวลา"),
    ("7:20", "8:00", "สรุป", "\"เห็นประโยค ถามสองคำถาม: เวลาไหน? รูปแบบไหน?\"", "ปุ่ม เริ่มแบบฝึก"),
], """
- **P03** *We ______ dinner when you called.* when you called = อดีต → ตัวช่วยอดีต was/were · ตอนนั้นกำลังกิน → ing → were having
- **P07** *By next year, I ______ here for ten years.* next year = อนาคต → will · by ... = เสร็จก่อนจุดนั้น → have + V3 → will have worked
- **P09** *I ______ for you for two hours!* ยังรออยู่จนถึงตอนนี้ → ปัจจุบัน have · ทำมาตลอด → been + ing → have been waiting
""")

for lid, rules, sheet, vid, p, m, qt in (("Z01", Z01_RULES, Z01_SHEET, Z01_V, Z01_P, Z01_M, "sentence_basics"),
                                         ("Z02", Z02_RULES, Z02_SHEET, Z02_V, Z02_P, Z02_M, "subject_verb_agreement"),
                                         ("Z03", Z03_RULES, Z03_SHEET, Z03_V, Z03_P, Z03_M, "verb_forms"),
                                         ("Z04", Z04_RULES, Z04_SHEET, Z04_V, Z04_P, Z04_M, "tense_map")):
    write(ROOT, lid, qt, sheet, vid, rules, p, m)
