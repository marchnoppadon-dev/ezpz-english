"""UNI-ENG U05 (connectors), U06 (vocabulary), U07 (reading 1), U08 (reading 2). Usage: python -I -X utf8 <this> <repo root>"""
import sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from uni_common import sentence_items, group_sets, write

ROOT = sys.argv[1]
S, N, M, ST = "solve", "narrow", "meaning", "strategy"
MINI_SENT = "timed: 8 items, 8 min 0 s total (1 min per item, the TGAT1 pace); pass 6/8"
MINI_GRP = "timed: {} , 8 items, 8 min 0 s total (1 min per item, the TGAT1 pace); pass 6/8"

# ============================================================ U05 connectors + vocab in context
U05_RULES = {
    "K1": "ขัดแย้ง: Although / While + ประโยค · Despite + คำนาม/V-ing · However, (ต้นประโยคใหม่)",
    "K2": "เหตุผล: Because / Since + ประโยค · Because of / Due to + คำนาม",
    "K3": "ผลลัพธ์: So / Therefore / As a result (ต้นประโยคใหม่)",
    "K4": "เพิ่มเติมและตัวอย่าง: In addition / Moreover · For example / For instance · especially",
    "K5": "ลำดับและเวลา: First / Then / Before / After · To + V = เพื่อ (To solve this problem) · This way = ด้วยวิธีนี้",
    "V1": "คำในบริบท: อ่านประโยครอบ ๆ ให้รู้ความหมายที่ต้องการ แล้วดูคำที่คู่กัน (agree with, an example for)",
}
TK = "ดูความสัมพันธ์ระหว่างประโยคก่อนและหลังช่อง: "
PC1 = ("Online learning has become very popular in Thailand. [1] it is convenient, it also has some problems. [2], students can study at any time and in any place. "
       "[3], they do not need to travel to school, which saves time and money. [4], many students find it difficult to stay motivated at home. "
       "They are easily [5] by social media and games. [6] this problem, some schools now ask students to turn on their cameras during lessons. "
       "[7], teachers can see whether students are paying attention.")
PC2 = ("Ban Rak Park was once a dirty, empty piece of land in the city. [1] the local council decided to clean it up in 2019, residents rarely went there. "
       "The council planted hundreds of trees and built a running track. [2], it added a small library and a playground for children. "
       "The park quickly became popular, [3] on weekends. [4] the park is so popular, the council has had to hire more staff to keep it clean. "
       "Some residents have complained about noise at night. [5], the council has decided to close the park at 10 p.m. "
       "Most people [6] with this decision because it keeps the area safe. Ban Rak Park is now seen as a good [7] for other parks in the city.")
U05_P = [
 ("PC1", "article", "", PC1, [
  ("A", 3, "K1", 1, ["Although", "Because", "So", "Unless"], "สะดวก กับ มีปัญหา ขัดกัน จึงใช้ Although",
   {"B": "บอกเหตุผล แต่สองส่วนขัดกัน", "C": "บอกผล และไม่ขึ้นต้นประโยคย่อยแบบนี้", "D": "= ถ้าไม่ ความหมายไม่เข้า"}, TK + "convenient ↔ problems (ขัดกัน) → Although", N),
  ("B", 3, "K4", 2, ["However", "For example", "As a result", "Instead"], "ประโยคหลังยกตัวอย่างข้อดีของเรียนออนไลน์ จึงใช้ For example",
   {"A": "ขัดแย้ง แต่ประโยคนี้ไม่ได้ขัดกับประโยคก่อน", "C": "บอกผล", "D": "บอกการเลือกแทน"}, TK + "ประโยคหลังเป็นตัวอย่างข้อดี → For example", N),
  ("C", 3, "K4", 3, ["Despite", "Although", "In addition", "Otherwise"], "เพิ่มข้อดีอีกข้อ จึงใช้ In addition",
   {"A": "ตามด้วยคำนาม ไม่ใช่ประโยคที่มีจุลภาค", "B": "ขัดแย้ง และใช้แบบนี้ไม่ได้", "D": "= ไม่อย่างนั้น ความหมายผิด"}, TK + "ข้อดีข้อที่ 2 ต่อจากข้อที่ 1 → In addition / Moreover", N),
  ("D", 3, "K1", 4, ["Therefore", "For instance", "Moreover", "However"], "เปลี่ยนจากข้อดีเป็นข้อเสีย จึงใช้ However",
   {"A": "บอกผล", "B": "ยกตัวอย่าง", "C": "เพิ่มข้อดี แต่ประโยคนี้เป็นข้อเสีย"}, TK + "ข้อดี → ข้อเสีย (ขัดกัน) + ต้นประโยค → However", N),
  ("A", 4, "V1", 5, ["distracted", "attracted", "interested", "focused"], "easily ___ by social media and games = เสียสมาธิง่าย",
   {"B": "attracted = ถูกดึงดูด ใกล้เคียงแต่ไม่ได้บอกว่าเสียสมาธิ และประโยคก่อนพูดถึงปัญหา", "C": "interested ใช้กับ in ไม่ใช่ by", "D": "focused = มีสมาธิ ความหมายตรงข้าม"},
   "ประโยคก่อนบอกว่าไม่มีแรงจูงใจ (ปัญหา) → คำที่ไปทางลบ: distracted (เสียสมาธิ)", M),
  ("B", 4, "K5", 6, ["Because", "To solve", "Despite", "Although"], "To solve this problem = เพื่อแก้ปัญหานี้",
   {"A": "Because ต้องตามด้วยประโยค", "C": "Despite this problem ความหมายผิด (แม้จะมีปัญหา)", "D": "Although ต้องตามด้วยประโยค"},
   "___ this problem, some schools... → เพื่อแก้ปัญหา = To solve", N),
  ("C", 4, "K5", 7, ["Although", "Instead of", "This way", "Unless"], "This way = ด้วยวิธีนี้ (การให้เปิดกล้อง) ครูจึงเห็นว่านักเรียนตั้งใจไหม",
   {"A": "ต้องตามด้วยประโยคและขัดแย้ง", "B": "ต้องตามด้วยคำนาม", "D": "= ถ้าไม่ ความหมายผิด"}, TK + "ผลของวิธีที่เพิ่งบอก → This way / As a result", N)]),
 ("PC2", "article", "", PC2, [
  ("D", 4, "K5", 1, ["After", "Because", "So", "Before"], "ก่อนที่สภาจะทำความสะอาด คนแทบไม่ไปที่นั่น จึงใช้ Before",
   {"A": "หลังทำความสะอาดคนควรไปมากขึ้น ขัดกับ rarely went", "B": "เหตุผลไม่สมเหตุผล", "C": "ใช้ขึ้นต้นประโยคย่อยแบบนี้ไม่ได้"},
   "ดูลำดับเวลา: rarely went (อดีตที่แย่) + clean it up → เหตุการณ์ก่อนทำความสะอาด = Before", N),
  ("A", 3, "K4", 2, ["In addition", "However", "Instead", "Otherwise"], "เพิ่มสิ่งที่สภาทำ (ห้องสมุดและสนามเด็กเล่น)",
   {"B": "ไม่ได้ขัดกับประโยคก่อน", "C": "ไม่ได้ทำแทน แต่ทำเพิ่ม", "D": "= ไม่อย่างนั้น"}, TK + "ทำเพิ่มจากที่บอก → In addition", N),
  ("B", 4, "K4", 3, ["because", "especially", "although", "unless"], "popular, especially on weekends = นิยมมาก โดยเฉพาะวันหยุด",
   {"A": "ต้องตามด้วยประโยค", "C": "ต้องตามด้วยประโยค", "D": "ต้องตามด้วยประโยค"}, "หลังช่องเป็นแค่วลี (on weekends) → ตัดคำเชื่อมที่ต้องตามด้วยประโยค เหลือ especially", N),
  ("C", 4, "K2", 4, ["Although", "Despite", "Because", "However"], "เพราะสวนเป็นที่นิยม จึงต้องจ้างพนักงานเพิ่ม",
   {"A": "ขัดแย้ง แต่สองส่วนเป็นเหตุ-ผล", "B": "ต้องตามด้วยคำนาม และความหมายผิด", "D": "ใช้ต้นประโยคใหม่ ไม่ใช่ประโยคย่อย"}, TK + "นิยม → ต้องจ้างคนเพิ่ม (เหตุ → ผล) → Because", N),
  ("D", 4, "K3", 5, ["For example", "Moreover", "Although", "As a result"], "มีคนบ่นเรื่องเสียง ผลคือสภาตัดสินใจปิด 4 ทุ่ม",
   {"A": "ไม่ใช่ตัวอย่าง", "B": "ไม่ใช่การเพิ่มข้อมูลแบบเดียวกัน", "C": "ใช้กับประโยคที่มีจุลภาคแบบนี้ไม่ได้"}, TK + "ปัญหา → การแก้ (ผลลัพธ์) → As a result", N),
  ("A", 4, "V1", 6, ["agree", "accept", "allow", "argue"], "agree with this decision = เห็นด้วยกับการตัดสินใจนี้",
   {"B": "accept ไม่ใช้กับ with", "C": "allow ไม่ใช้กับ with ในความหมายนี้", "D": "argue with = เถียง ขัดกับ because it keeps the area safe"},
   "ดูคำที่ตามหลังช่อง: ___ with + decision → agree with (คู่คำ)", S),
  ("B", 5, "V1", 7, ["sample", "example", "exam", "experiment"], "a good example for other parks = แบบอย่างที่ดีให้สวนอื่น",
   {"A": "sample = ตัวอย่างสินค้า/ตัวอย่างทดลอง", "C": "exam = ข้อสอบ", "D": "experiment = การทดลอง"}, "a good ___ for others = แบบอย่าง → example (ระวัง sample ที่หน้าตาคล้าย)", M)]),
]
MC1 = ("Many young Thais dream of working abroad. [1] high salaries are attractive, living in another country can be difficult. [2], workers have to adapt to a new culture and language. "
       "Some feel lonely [3] they are far from their families. [4], it is a good idea to prepare carefully before leaving. "
       "[5], people can take language courses, learn about the local culture, and talk to others who have worked there. "
       "[6] preparing well, some people still decide to come home after a few months. [7], most people who go abroad say the experience helped them grow. "
       "They became more [8] and learned to solve problems on their own.")
U05_M = [
 ("MC1", "article", "", MC1, [
  ("C", 3, "K1", 1, ["Because", "So", "While", "Unless"], "เงินเดือนสูงน่าสนใจ แต่ใช้ชีวิตต่างประเทศยาก จึงใช้ While (= แม้ว่า)",
   {"A": "เหตุผลไม่สมเหตุผล", "B": "ใช้แบบนี้ไม่ได้", "D": "= ถ้าไม่"}, TK + "attractive ↔ difficult (ขัดกัน) → While / Although", N),
  ("A", 4, "K5", 2, ["First", "However", "Instead", "Otherwise"], "First = ประการแรก เริ่มบอกความยากข้อแรก",
   {"B": "ไม่ได้ขัดกับประโยคก่อน", "C": "ไม่ใช่การเลือกแทน", "D": "= ไม่อย่างนั้น"}, TK + "เริ่มลงรายละเอียดความยากข้อแรก → First", N),
  ("D", 3, "K2", 3, ["although", "so", "despite", "because"], "เหงาเพราะอยู่ไกลครอบครัว",
   {"A": "ขัดแย้ง ความหมายผิด", "B": "กลับเหตุกับผล", "C": "ต้องตามด้วยคำนาม"}, TK + "เหงา ← อยู่ไกลครอบครัว (ผล ← เหตุ) → because", N),
  ("B", 4, "K3", 4, ["However", "Therefore", "Although", "Instead"], "เพราะมีความยาก ผลคือควรเตรียมตัว จึงใช้ Therefore",
   {"A": "ไม่ได้ขัดกัน", "C": "ใช้กับประโยคที่มีจุลภาคแบบนี้ไม่ได้", "D": "ไม่ใช่การเลือกแทน"}, TK + "ปัญหา → ควรทำอะไร (ผล) → Therefore", N),
  ("A", 4, "K4", 5, ["For example", "As a result", "However", "Despite"], "ยกตัวอย่างวิธีเตรียมตัว",
   {"B": "ไม่ใช่ผลลัพธ์", "C": "ไม่ได้ขัดกัน", "D": "ต้องตามด้วยคำนาม"}, TK + "ประโยคหลังเป็นรายการวิธี → For example", N),
  ("C", 5, "K1", 6, ["Although", "Because", "Despite", "Unless"], "หลังช่องเป็น V-ing (preparing well) และความหมายขัดแย้ง จึงใช้ Despite",
   {"A": "Although ต้องตามด้วยประโยค", "B": "ต้องตามด้วยประโยค และความหมายผิด", "D": "ต้องตามด้วยประโยค"}, "หลังช่องเป็นคำนาม/V-ing → Despite ถ้าเป็นประโยค → Although", S),
  ("D", 5, "K1", 7, ["Therefore", "Because", "For example", "However"], "บางคนกลับบ้าน แต่ส่วนใหญ่บอกว่าประสบการณ์ดี ขัดกัน จึงใช้ However",
   {"A": "ไม่ใช่ผลลัพธ์", "B": "ใช้ขึ้นต้นประโยคแบบนี้ไม่ได้", "C": "ไม่ใช่ตัวอย่าง"}, TK + "บางคนกลับ ↔ ส่วนใหญ่ได้ประโยชน์ → However", N),
  ("B", 4, "V1", 8, ["depend", "independent", "dependence", "independence"], "became more + คำคุณศัพท์ และ solve problems on their own = พึ่งตัวเองได้",
   {"A": "กริยา", "C": "คำนาม และความหมายตรงข้าม", "D": "คำนาม"}, "became more ___ → คำคุณศัพท์ + on their own → independent", S)]),
]

# ============================================================ U06 vocabulary
U06_RULES = {
    "E1": "การศึกษา: assignment, scholarship, findings, cover, submit",
    "E2": "สุขภาพ: reduce the risk, suffer from, condition, improve / worsen",
    "E3": "สิ่งแวดล้อม: threat, renewable, waste, save energy",
    "E4": "เทคโนโลยี: instantly, save a file, privacy, concerned",
    "E5": "สังคมและงาน: skilled, responsible for, elderly, rapidly",
    "E6": "prefix และคำตรงข้าม: un- / in- / dis- = ไม่ · ข้อ OPPOSITE ตัดคำความหมายเหมือนก่อน",
    "E7": "คำคู่ (collocation): make an effort · take effect · pay attention · save energy",
}
SYN = "\nThe word \"{w}\" is closest in meaning to ______."
PHR = "\nThe phrase \"{w}\" is closest in meaning to ______."
OPP = "\nWhich word is OPPOSITE in meaning to \"{w}\"? ______"
MEAN = "\nIn this sentence, \"{w}\" means ______."
U06_P = [
 ("A", 2, "E1", "Students must submit their assignments before Friday." + SYN.format(w="assignments"), ["homework tasks", "grades", "classrooms", "exams"],
  "assignment = งานที่ได้รับมอบหมาย การบ้าน", {"B": "เกรด ส่งไม่ได้", "C": "ห้องเรียน ส่งไม่ได้", "D": "ข้อสอบ ไม่ได้ส่งก่อนวันศุกร์"}, "ใส่ตัวเลือกแทน: submit their homework tasks ความหมายเข้า", M),
 ("B", 2, "E7", "I need to ______ an effort to improve my English.", ["do", "make", "take", "have"],
  "make an effort = พยายาม", {"A": "do ไม่ใช้กับ effort", "C": "take ไม่ใช้กับ effort", "D": "have ไม่ใช้กับ effort ในความหมายนี้"}, "effort คู่กับ make (make an effort)", S),
 ("C", 3, "E3", "Plastic waste is a serious threat to sea animals." + SYN.format(w="threat"), ["help", "food", "danger", "home"],
  "threat = ภัยคุกคาม อันตราย", {"A": "ความหมายตรงข้าม", "B": "พลาสติกไม่ใช่อาหาร", "D": "ไม่เข้ากับ serious"}, "serious ___ to animals + พลาสติก (ของไม่ดี) → danger", N),
 ("D", 3, "E2", "Regular exercise can ______ the risk of heart disease.", ["rise", "grow", "add", "reduce"],
  "reduce the risk = ลดความเสี่ยง", {"A": "rise ไม่มีกรรม และความหมายผิด", "B": "การออกกำลังกายไม่ได้เพิ่มความเสี่ยง", "C": "add ไม่ใช้กับ the risk แบบนี้"}, "exercise (ดี) + the risk (ไม่ดี) → ลด = reduce", M),
 ("A", 3, "E4", "The app allows users to share photos instantly." + SYN.format(w="instantly"), ["immediately", "slowly", "carefully", "secretly"],
  "instantly = ทันที", {"B": "ตรงข้าม", "C": "อย่างระวัง", "D": "อย่างลับ ๆ"}, "instant (ทันที) + -ly → immediately ตัดคำตรงข้าม (slowly)", M),
 ("B", 3, "E6", "The instructions were clear." + OPP.format(w="clear"), ["simple", "confusing", "short", "correct"],
  "clear = ชัดเจน ตรงข้ามคือ confusing = สับสน", {"A": "ความหมายใกล้กับ clear", "C": "สั้น ไม่ใช่ตรงข้าม", "D": "ถูกต้อง ไม่ใช่ตรงข้าม"}, "ข้อ OPPOSITE: ตัดคำความหมายเหมือน (simple) ก่อน", N),
 ("C", 4, "E5", "The company is looking for ______ workers who can speak English and Chinese.", ["skill", "skillfully", "skilled", "skills"],
  "หน้าคำนาม workers ต้องเป็นคำคุณศัพท์ skilled = มีทักษะ", {"A": "คำนาม", "B": "คำวิเศษณ์", "D": "คำนามพหูพจน์"}, "___ + คำนาม (workers) → คำคุณศัพท์ (-ed)", S),
 ("D", 4, "E1", "She was awarded a scholarship to study in Australia." + SYN.format(w="scholarship"), ["a ticket", "a job", "a visa", "money to pay for study"],
  "scholarship = ทุนการศึกษา", {"A": "ตั๋ว", "B": "งาน", "C": "วีซ่า เกี่ยวกับต่างประเทศแต่ไม่ใช่ทุน"}, "awarded + to study → เงินช่วยเรียน", M),
 ("A", 4, "E3", "The government wants to increase the use of renewable energy." + OPP.format(w="increase"), ["reduce", "raise", "improve", "expand"],
  "increase = เพิ่ม ตรงข้ามคือ reduce = ลด", {"B": "ความหมายเหมือน", "C": "ปรับปรุง ไปทางเดียวกัน", "D": "ขยาย ความหมายเหมือน"}, "ข้อ OPPOSITE: ตัด raise / expand ที่ความหมายเหมือน", N),
 ("B", 4, "E4", "Please ______ the file before you close the program, or you will lose your work.", ["safe", "save", "keep", "store"],
  "save the file = บันทึกไฟล์", {"A": "safe เป็นคำคุณศัพท์ สะกดคล้าย", "C": "keep ไม่ใช้กับการบันทึกไฟล์", "D": "store ไม่ใช่คำที่ใช้กับการบันทึกไฟล์ในโปรแกรม"},
  "file / work ในคอมพิวเตอร์ คู่กับ save ระวัง safe ที่สะกดคล้าย", S),
 ("C", 5, "E2", "Some students suffer from stress before exams." + PHR.format(w="suffer from"), ["enjoy", "avoid", "experience something bad", "study"],
  "suffer from = ทุกข์ทรมานจาก ประสบกับสิ่งไม่ดี", {"A": "ตรงข้าม", "B": "หลีกเลี่ยง", "D": "เรียน"}, "suffer from + stress / illness → ประสบสิ่งไม่ดี", M),
 ("D", 5, "E6", "His explanation was unconvincing." + MEAN.format(w="unconvincing"), ["very clear", "too long", "easy to believe", "not able to make people believe it"],
  "un- = ไม่ + convincing (ทำให้เชื่อ) = ไม่น่าเชื่อ", {"A": "ไม่ได้พูดถึงความชัดเจน", "B": "ไม่ได้พูดถึงความยาว", "C": "ความหมายตรงข้าม (ตัด un- ทิ้ง)"},
  "un- = ไม่ → หาตัวเลือกที่มี not ระวังตัวที่เป็นความหมายของคำโดยไม่มี un- (easy to believe)", N),
 ("A", 5, "E5", "The number of elderly people in Thailand is rising rapidly." + SYN.format(w="rapidly"), ["quickly", "slowly", "steadily", "rarely"],
  "rapidly = อย่างรวดเร็ว", {"B": "ตรงข้าม", "C": "อย่างสม่ำเสมอ ไม่ได้บอกว่าเร็ว", "D": "แทบไม่"}, "rapid = เร็ว → quickly ระวัง steadily ที่ความหมายใกล้", M),
 ("B", 6, "E7", "The new law will ______ effect on 1 January.", ["make", "take", "have", "do"],
  "take effect = มีผลบังคับใช้", {"A": "make effect ไม่ใช่สำนวน", "C": "have an effect on = มีผลต่อ (ใช้กับ on + สิ่งที่ถูกกระทบ) ไม่ใช่วันที่", "D": "do ไม่ใช้กับ effect"},
  "law + ___ effect + on + วันที่ → take effect (มีผลบังคับใช้)", S),
]
U06_M = [
 ("C", 3, "E7", "We should ______ energy by turning off the lights.", ["spend", "waste", "save", "use"], "save energy = ประหยัดพลังงาน",
  {"A": "ใช้จ่าย ขัดกับการปิดไฟ", "B": "สิ้นเปลือง ตรงข้าม", "D": "ใช้ ขัดกับการปิดไฟ"}, "energy + turning off the lights → save", S),
 ("A", 3, "E1", "The course covers basic grammar and vocabulary." + SYN.format(w="covers"), ["includes", "hides", "protects", "pays for"],
  "cover ในที่นี้ = ครอบคลุม รวมถึง", {"B": "ปิดซ่อน ความหมายตรงตัวของ cover", "C": "ปกป้อง", "D": "จ่ายค่า"}, "ข้อสอบใช้ความหมายรอง: course covers + หัวข้อ = includes", N),
 ("D", 4, "E2", "The patient's condition has improved." + OPP.format(w="improved"), ["changed", "recovered", "developed", "worsened"],
  "improve = ดีขึ้น ตรงข้ามคือ worsen = แย่ลง", {"A": "เปลี่ยน ไม่บอกทิศ", "B": "หายป่วย ความหมายเหมือน", "C": "พัฒนา ไปทางเดียวกัน"}, "ข้อ OPPOSITE: ตัดคำที่ไปทางดีขึ้น (recovered, developed)", N),
 ("B", 4, "E4", "Many people are concerned about online privacy." + SYN.format(w="concerned"), ["happy", "worried", "bored", "sure"],
  "be concerned about = กังวลเกี่ยวกับ", {"A": "ดีใจ", "C": "เบื่อ", "D": "แน่ใจ"}, "concerned about = worried about", M),
 ("A", 4, "E5", "She is ______ for organising the school festival.", ["responsible", "response", "responsibly", "responsibility"],
  "be responsible for = รับผิดชอบ หลัง is ต้องเป็นคำคุณศัพท์", {"B": "คำนาม (การตอบสนอง)", "C": "คำวิเศษณ์", "D": "คำนาม"}, "is + ___ + for → คำคุณศัพท์ responsible", S),
 ("C", 5, "E6", "The rule seemed unfair to many students." + OPP.format(w="unfair"), ["unkind", "difficult", "fair", "strict"],
  "ตัด un- ออกได้ fair คำตรงข้าม", {"A": "ไปทางลบเหมือนกัน", "B": "ยาก ไม่ใช่ตรงข้าม", "D": "เข้มงวด ไม่ใช่ตรงข้าม"}, "คำที่มี un- → ตัด un- ได้คำตรงข้ามทันที", S),
 ("D", 5, "E7", "Students should ______ attention to the teacher's instructions.", ["make", "take", "do", "pay"],
  "pay attention = ตั้งใจฟัง ใส่ใจ", {"A": "make ไม่ใช้กับ attention", "B": "take ไม่ใช้กับ attention", "C": "do ไม่ใช้กับ attention"}, "attention คู่กับ pay เสมอ", S),
 ("B", 6, "E1", "Her research findings were published in an international journal." + SYN.format(w="findings"), ["things she lost", "results of a study", "questions", "places she visited"],
  "findings = ผลการวิจัย สิ่งที่ค้นพบ", {"A": "แปลตาม find ตรงตัว", "C": "คำถาม ไม่ได้ตีพิมพ์ในฐานะ findings", "D": "สถานที่ ไม่เกี่ยว"},
  "research + findings + published → ผลการศึกษา ตัดตัวที่แปลตาม find ตรงตัว", M),
]

# ============================================================ U07 reading 1
U07_RULES = {
    "M1": "อ่านคำถามก่อน: รู้ว่าแต่ละข้อถามใจความ ชื่อเรื่อง จุดประสงค์ หรือรายละเอียด",
    "M2": "ใจความหลัก: ย่อหน้าแรก + ประโยคสรุป ตัดตัวเลือกที่เป็นแค่รายละเอียดของย่อหน้าเดียว",
    "M3": "ชื่อเรื่อง: ต้องครอบคลุมทั้งบทความ ไม่แคบไป (ย่อหน้าเดียว) ไม่กว้างไป (เรื่องอื่น)",
    "M4": "จุดประสงค์: ทั้งเรื่อง (inform / persuade / advertise / invite) หรือของย่อหน้า (ยกตัวอย่าง ให้ข้อเสีย)",
    "M5": "รายละเอียด: scan หาคำสำคัญจากคำถาม คำตอบมักใช้คำต่างจากบทความ",
}
QT = {"M1": "audience", "M2": "main_idea_purpose", "M3": "title", "M4": "writer_purpose", "M5": "detail"}
TM = "ใจความหลัก: อ่านย่อหน้าแรกและประโยคสรุป ตัดตัวเลือกที่เป็นแค่รายละเอียดหรือเรื่องอื่น"
TT = "ชื่อเรื่อง: ต้องครอบคลุมทั้งบทความ ตัดตัวที่แคบเกิน (ย่อหน้าเดียว) และตัวที่ไม่เกี่ยว"
TD = "รายละเอียด: scan หาคำสำคัญจากคำถามในบทความ อ่านแค่ประโยคนั้น แล้วเทียบคำที่ถูกเปลี่ยน"
TP = "จุดประสงค์: ถามว่าผู้เขียนเขียนเพื่อทำอะไร (ขาย ชวน แจ้ง เตือน) ดูหัวเรื่องและประโยคสุดท้ายที่บอกให้ผู้อ่านทำอะไร"
PR1 = ("In many countries, high school classes begin before 8 a.m. However, research shows that teenagers' body clocks naturally make them sleepy later at night "
       "and keep them sleepy later in the morning. Because of this, early classes may not be the best time for learning.\n\n"
       "Some schools in the United States moved their start time from 7:30 to 8:30 a.m. After one year, students slept about 45 minutes longer each night. "
       "Their test scores improved, and fewer students were late or absent.\n\n"
       "Not everyone supports the change. Some parents say a later start makes it harder for them to drive their children to school before work. "
       "Bus companies also need to change their schedules. Still, many experts believe the benefits for students' health and learning are worth these problems.")
PR2 = ("SUMMER CODING CAMP FOR HIGH SCHOOL STUDENTS\n\nHave you ever wanted to build your own app? Join our two-week Summer Coding Camp at Northern Tech University, 1–12 April.\n\n"
       "No experience? No problem! Our camp is designed for beginners. You will learn the basics of programming in small groups of ten, guided by university students and teachers. "
       "In the second week, each group will design a simple app to solve a problem in their school or community.\n\n"
       "The camp fee is 3,500 baht, including lunch and all materials. Students from schools outside Chiang Mai can stay in the university dormitory for an extra 1,000 baht.\n\n"
       "Places are limited to 60 students. Register online by 15 March. The best app will win a prize of 10,000 baht.")
PR3 = ("Dear Mr. and Mrs. Tanaka,\n\nThank you again for agreeing to host me during my exchange year. I am writing to let you know my travel plans. "
       "My flight will arrive at Narita Airport at 6:40 a.m. on Monday, 3 September. The exchange office said that someone from the school will meet me at the airport, "
       "so you do not need to pick me up.\n\nI am very excited to meet you and your daughter, Yuki. I have been studying Japanese for a year, but I am still a little nervous "
       "about speaking. I hope you will be patient with me!\n\nI am bringing some Thai snacks and a small gift from my parents. Please let me know if there is anything you cannot eat.\n\n"
       "Best wishes,\nNicha")
U07_P = [
 ("PR1", "article", "Should school start later?", PR1, [
  ("A", 3, "M2", "What is the main idea of the passage?", ["Starting school later may help teenagers learn better.", "Teenagers should go to bed earlier.", "Bus companies are changing their schedules.", "American schools are better than Thai schools."],
   "ย่อหน้าแรกบอกว่าเรียนเช้าอาจไม่ดีต่อการเรียน และย่อหน้าที่ 2–3 บอกผลดีของการเริ่มสาย", {"B": "บทความไม่ได้แนะนำแบบนี้", "C": "เป็นแค่รายละเอียดในย่อหน้าที่ 3", "D": "ไม่ได้เปรียบเทียบกับไทย"}, TM, ST),
  ("B", 3, "M3", "Which is the best title for the passage?", ["How to Drive Your Children to School", "A Later Start for Better Students", "The History of School Buses", "Why Teenagers Don't Like Tests"],
   "ชื่อเรื่องที่ครอบคลุมทั้งบทความคือการเริ่มเรียนสายเพื่อผลการเรียนที่ดีขึ้น", {"A": "แคบเกินไป เป็นแค่ข้อเสียในย่อหน้า 3", "C": "ไม่ได้พูดถึงประวัติ", "D": "ไม่ได้พูดถึงความชอบข้อสอบ"}, TT, ST),
  ("C", 3, "M5", "What happened after the schools changed their start time?", ["Parents drove their children more often.", "Students went to bed earlier.", "Students' test scores improved.", "Classes became shorter."],
   "ย่อหน้าที่ 2: Their test scores improved", {"A": "ไม่ได้บอก ผู้ปกครองบ่นว่าส่งยากขึ้น", "B": "ไม่ได้บอกว่านอนเร็วขึ้น แต่บอกว่าได้นอนนานขึ้น", "D": "ไม่ได้พูดถึงความยาวของคาบ"}, TD, ST),
  ("D", 4, "M4", "Why does the writer mention parents and bus companies?", ["To show that the change was a failure", "To advertise bus services", "To explain how teenagers' body clocks work", "To show that the change also has some disadvantages"],
   "ย่อหน้าที่ 3 ขึ้นต้นด้วย Not everyone supports the change เพื่อให้เห็นข้อเสีย", {"A": "ประโยคสุดท้ายบอกว่าประโยชน์คุ้มกว่า จึงไม่ใช่ความล้มเหลว", "B": "ไม่ได้โฆษณา", "C": "อธิบายนาฬิกาชีวิตอยู่ในย่อหน้าแรก"},
   "จุดประสงค์ของย่อหน้า: ดูประโยคแรกของย่อหน้านั้น (Not everyone supports = ข้อเสีย / มุมค้าน)", ST),
  ("A", 5, "M4", "What does the writer most likely think about later start times?", ["The advantages are greater than the problems.", "They are a bad idea.", "Only American schools should use them.", "Parents should decide the start time."],
   "ประโยคสุดท้าย Still, ... the benefits ... are worth these problems", {"B": "ขัดกับประโยคสุดท้าย", "C": "ไม่ได้จำกัดเฉพาะอเมริกา", "D": "ไม่ได้พูดถึงการให้ผู้ปกครองตัดสิน"},
   "ความเห็นผู้เขียนอยู่ประโยคสุดท้าย คำว่า Still / However หลังข้อเสียบอกว่าผู้เขียนยังเห็นด้วย", ST)]),
 ("PR2", "advertisement", "", PR2, [
  ("B", 3, "M4", "What is the main purpose of the text?", ["To report news about a university", "To encourage students to join a camp", "To explain how to program an app", "To ask teachers to apply for jobs"],
   "เป็นโฆษณาชวนสมัครค่าย (Join our... Register online)", {"A": "ไม่ใช่ข่าว", "C": "ไม่ได้สอนเขียนโปรแกรม", "D": "ไม่ได้รับสมัครครู"}, TP, ST),
  ("C", 3, "M1", "Who is the camp mainly for?", ["University teachers", "Experienced programmers", "High school students who are new to coding", "Parents in Chiang Mai"],
   "หัวเรื่อง FOR HIGH SCHOOL STUDENTS และ designed for beginners", {"A": "อาจารย์เป็นผู้ช่วยสอน", "B": "ขัดกับ No experience? No problem!", "D": "ไม่ได้จัดให้ผู้ปกครอง"},
   "ข้อ 'สำหรับใคร' ดูหัวเรื่องและประโยคที่บอกกลุ่มเป้าหมาย (for beginners)", ST),
  ("D", 3, "M5", "What is included in the 3,500-baht fee?", ["A room in the dormitory", "A laptop", "The prize money", "Lunch and all materials"],
   "The camp fee is 3,500 baht, including lunch and all materials", {"A": "หอพักต้องจ่ายเพิ่ม 1,000 บาท", "B": "ไม่ได้พูดถึงแล็ปท็อป", "C": "เงินรางวัลให้แอปที่ดีที่สุด"}, TD, ST),
  ("A", 3, "M5", "What will students do in the second week?", ["Design an app in groups", "Visit technology companies", "Take a final exam", "Teach younger students"],
   "In the second week, each group will design a simple app", {"B": "ไม่ได้พูดถึง", "C": "ไม่ได้พูดถึง", "D": "ไม่ได้พูดถึง"}, TD, ST),
  ("B", 4, "M5", "What can be inferred about students from Chiang Mai?", ["They cannot join the camp.", "They probably do not need to stay in the dormitory.", "They pay 1,000 baht less than others.", "They will win the prize."],
   "หอพักมีไว้ให้นักเรียนจากนอกเชียงใหม่ นักเรียนในเชียงใหม่จึงน่าจะไม่ต้องพัก",
   {"A": "ไม่มีข้อจำกัดเรื่องจังหวัด", "C": "ค่าค่ายเท่ากัน 1,000 บาทคือค่าหอเพิ่ม", "D": "ไม่มีหลักฐาน"},
   "อนุมาน: ดูประโยคที่พูดถึงกลุ่มตรงข้าม (outside Chiang Mai) แล้วคิดกลับ ตัดตัวที่ไม่มีหลักฐาน", ST)]),
 ("PR3", "letter", "Subject: Arriving next week", PR3, [
  ("C", 3, "M4", "Why did Nicha write the letter?", ["To ask for a place to stay", "To complain about the exchange office", "To give information about her arrival", "To invite the family to Thailand"],
   "I am writing to let you know my travel plans", {"A": "ครอบครัวตกลงรับแล้ว", "B": "ไม่ได้บ่น", "D": "ไม่ได้ชวน"}, "จุดประสงค์จดหมาย: หาประโยค I am writing to... ในย่อหน้าแรก", ST),
  ("D", 3, "M5", "Who will meet Nicha at the airport?", ["Mr. and Mrs. Tanaka", "Yuki", "Her parents", "Someone from the school"],
   "someone from the school will meet me at the airport", {"A": "จดหมายบอกว่าไม่ต้องมารับ", "B": "ยูกิเป็นลูกสาวของครอบครัว ไม่ได้มารับ", "C": "พ่อแม่อยู่ไทย ส่งของขวัญมา"}, TD, ST),
  ("A", 4, "M5", "How does Nicha probably feel about the trip?", ["Excited but a little worried", "Bored", "Angry", "Not interested"],
   "I am very excited ... but I am still a little nervous", {"B": "ขัดกับ very excited", "C": "ไม่มีหลักฐาน", "D": "ขัดกับ very excited"},
   "ข้อความรู้สึก: หาคำแสดงอารมณ์ (excited, nervous) แล้วเลือกตัวที่ครอบคลุมทั้งสองคำ", ST),
  ("B", 3, "M5", "What does Nicha ask the family to tell her?", ["Their address", "Any food they cannot eat", "The time of her flight", "How to speak Japanese"],
   "Please let me know if there is anything you cannot eat", {"A": "ไม่ได้ขอที่อยู่", "C": "เธอเป็นคนบอกเวลาเที่ยวบินเอง", "D": "ไม่ได้ขอ"}, "scan หา Please let me know (คำขอ) อ่านประโยคนั้น", ST)]),
]
MR1 = ("On the roof of a shopping mall in central Bangkok, rows of lettuce, basil and tomatoes grow in the sun. The farm, which opened two years ago, now produces about "
       "300 kilograms of vegetables every month. Most of them are sold to restaurants inside the mall.\n\n"
       "Rooftop farms like this one have several benefits. They reduce the distance food travels from farm to plate, which cuts pollution from trucks. "
       "Plants also help keep buildings cooler, so less electricity is needed for air conditioning.\n\n"
       "However, building a rooftop farm is not cheap. The roof must be strong enough to hold soil and water, and some older buildings would need expensive repairs. "
       "Even so, the city plans to offer lower taxes to building owners who start rooftop gardens.")
MR2 = ("NOTICE: NEW LIBRARY RULES\n\nFrom 1 June, students may borrow up to five books at a time, instead of three. Books can be kept for two weeks and renewed once online, "
       "as long as no one else has reserved them.\n\nStudents who return books late will not be fined. Instead, they will not be able to borrow new books until all late books "
       "are returned. Lost or damaged books must be replaced or paid for.\n\nThe library will also stay open until 6 p.m. on weekdays during the exam period, 1–20 August. "
       "Quiet study rooms can be booked at the front desk for groups of up to four students.")
U07_M = [
 ("MR1", "article", "Farms in the sky", MR1, [
  ("C", 3, "M2", "What is the passage mainly about?", ["How to grow tomatoes at home", "Restaurants in Bangkok shopping malls", "Farms on top of city buildings and their benefits", "Why old buildings need repairs"],
   "ทั้งบทความพูดถึงฟาร์มบนดาดฟ้า ข้อดี และความยาก", {"A": "ไม่ได้สอนปลูกที่บ้าน", "B": "ร้านอาหารเป็นแค่ผู้ซื้อผัก", "D": "เป็นแค่รายละเอียดในย่อหน้าสุดท้าย"}, TM, ST),
  ("A", 3, "M5", "Where are most of the vegetables sold?", ["To restaurants in the mall", "At local markets", "To other cities", "Online"],
   "Most of them are sold to restaurants inside the mall", {"B": "ไม่ได้พูดถึง", "C": "ไม่ได้พูดถึง", "D": "ไม่ได้พูดถึง"}, TD, ST),
  ("D", 4, "M4", "Why does the writer mention older buildings?", ["To show that rooftop farms are dangerous", "To advertise repair services", "To explain why the farm opened", "To show one difficulty of building rooftop farms"],
   "ย่อหน้าสุดท้ายขึ้นต้นด้วย However, ... is not cheap อาคารเก่าเป็นตัวอย่างของความยาก", {"A": "ไม่ได้บอกว่าอันตราย", "B": "ไม่ได้โฆษณา", "C": "ไม่เกี่ยวกับเหตุผลที่ฟาร์มเปิด"},
   "จุดประสงค์ของรายละเอียด: ดูประโยคแรกของย่อหน้าที่มีรายละเอียดนั้น (However ... not cheap = ข้อเสีย)", ST),
  ("B", 4, "M3", "Which is the best title for the passage?", ["Shopping in Bangkok", "Growing Food Above the City", "The Price of Vegetables", "Air Conditioning Problems"],
   "ชื่อเรื่องที่ครอบคลุมคือการปลูกผักบนอาคารในเมือง", {"A": "ไม่ใช่เรื่องช้อปปิ้ง", "C": "ไม่ได้พูดถึงราคาผัก", "D": "แอร์เป็นแค่รายละเอียดหนึ่ง"}, TT, ST)]),
 ("MR2", "notice", "", MR2, [
  ("A", 3, "M4", "What is the main purpose of the notice?", ["To inform students about changes to library rules", "To ask students to donate books", "To announce that the library will close", "To advertise a new bookshop"],
   "หัวเรื่อง NEW LIBRARY RULES และทั้งประกาศบอกกฎใหม่", {"B": "ไม่ได้ขอรับบริจาค", "C": "ห้องสมุดเปิดนานขึ้นด้วยซ้ำ", "D": "ไม่ใช่ร้านหนังสือ"}, TP, ST),
  ("C", 3, "M5", "How many books can students borrow at a time from 1 June?", ["Two", "Three", "Five", "Four"],
   "students may borrow up to five books at a time, instead of three", {"A": "ไม่มีในบทความ", "B": "3 เล่มคือกฎเดิม", "D": "4 คือจำนวนคนต่อห้องอ่านหนังสือ"}, "scan หาตัวเลขที่ตอบคำถาม ระวังตัวเลขเดิม (instead of three) และตัวเลขของเรื่องอื่น", ST),
  ("D", 4, "M5", "What happens if a student returns a book late?", ["They pay a fine.", "They lose their library card.", "They must buy a new book.", "They cannot borrow more books until they return it."],
   "Instead, they will not be able to borrow new books until all late books are returned", {"A": "ประกาศบอกว่าไม่มีค่าปรับ", "B": "ไม่ได้พูดถึง", "C": "ต้องซื้อใหม่เมื่อทำหายหรือเสียหาย ไม่ใช่ส่งช้า"}, TD, ST),
  ("B", 3, "M5", "What can groups of students do at the front desk?", ["Pay fines", "Book a quiet study room", "Renew books", "Buy snacks"],
   "Quiet study rooms can be booked at the front desk for groups", {"A": "ไม่มีค่าปรับ", "C": "ต่ออายุทำออนไลน์", "D": "ไม่ได้พูดถึง"}, TD, ST)]),
]

# ============================================================ U08 reading 2
U08_RULES = {
    "N1": "ข้อ TRUE: หาหลักฐานในบทความทีละตัวเลือก ตัวที่ถูกมักใช้คำต่างจากบทความ ตัวลวงมักผิดแค่คำเดียว (every / all / only)",
    "N2": "ข้อ NOT: หาตัวเลือกในบทความ เจอแล้วตัด ตัวที่หาไม่เจอคือคำตอบ",
    "N3": "อนุมาน: คำตอบไม่เขียนตรง ๆ แต่ต้องมีประโยครองรับ ตัดตัวที่ฟังดูดีแต่ไม่มีหลักฐาน",
    "N4": "คำอ้างอิง (it, they, this, which, these results): ใส่ตัวเลือกแทนในประโยค ส่วนใหญ่หมายถึงคำนามก่อนหน้าที่ใกล้ที่สุดที่ความหมายเข้า",
    "N5": "คำในบริบท: ใส่ตัวเลือกแทนคำนั้น ข้อสอบมักใช้ความหมายรอง",
}
QT8 = {"N1": "true_statement", "N2": "not_true", "N3": "inference", "N4": "reference", "N5": "word_in_context"}
T1 = "ข้อ TRUE: เทียบตัวเลือกกับบทความทีละตัว ตัวลวงมักเปลี่ยนคำเดียว (every / all / only) ให้ผิด"
T2 = "ข้อ NOT: หาตัวเลือกในบทความทีละตัว เจอแล้วตัด ตัวที่หาไม่เจอคือคำตอบ"
T3 = "อนุมาน: ต้องชี้ประโยคในบทความที่รองรับได้ ตัดตัวที่ไม่มีหลักฐาน"
T4 = "คำอ้างอิง: ใส่ตัวเลือกแทนคำนั้นในประโยค ตัวที่ความหมายเข้าคือคำตอบ"
T5 = "คำในบริบท: ใส่ตัวเลือกแทนในประโยค ระวังความหมายตรงตัวที่คุ้นที่สุด"
PN1 = ("Every Saturday evening, a group of university students sets up a small table at the Wua Lai Walking Street market in Chiang Mai. They are not selling anything. "
       "Instead, they offer free help to foreign tourists who need directions, translations or advice about local food.\n\n"
       "The group was started by Kittipong, a third-year tourism student, after he saw a tourist couple arguing with a vendor because neither side could understand the other. "
       "\"It was just a misunderstanding about the price,\" he says. \"Five minutes of translation solved it.\"\n\n"
       "Today the group has 25 members who take turns working in pairs. Members practise their English, Chinese and Japanese, and they say the experience is more useful than "
       "any classroom. Some vendors have even started sending them free snacks to say thank you.")
PN2 = ("Last term, Sawang Wittaya School tried a new idea called Plastic-free Thursday. On Thursdays, the canteen stopped giving out plastic bags, straws and cups. "
       "Students had to bring their own bottles and containers.\n\nThe student council surveyed 600 students at the end of the term. About 70 percent said they supported the idea, "
       "and more than half said they now bring their own bottles on other days too. However, 20 percent complained that it was inconvenient, especially when they forgot their containers.\n\n"
       "The canteen reported that it used 4,000 fewer plastic bags during the term. Encouraged by these results, the school director has agreed to make the rule apply on Tuesdays "
       "as well from next term. The council will also sell low-cost reusable containers at the school shop.")
PN3 = ("Dear parents,\n\nOur Grade 11 class will visit the National Science Museum on Friday, 15 November. The bus will leave the school at 7:30 a.m. and return at about 4:00 p.m. "
       "Students should wear their school uniform and bring a packed lunch, as there are no restaurants inside the museum. They may also bring a small amount of money for the gift shop.\n\n"
       "The trip is free because it is paid for by the school's science fund. However, students must return the signed permission form by 8 November. "
       "Students without a signed form will stay at school and do a science project in the library.\n\nIf you have any questions, please contact me at the school office.\n\n"
       "Ms. Ratana Boonmee\nScience Department")
U08_P = [
 ("PN1", "article", "Helping hands at the night market", PN1, [
  ("A", 3, "N1", "Which statement is TRUE about the volunteers?", ["They help tourists for free.", "They sell food at the market.", "They work every evening.", "They are all tourism students."],
   "they offer free help to foreign tourists", {"B": "They are not selling anything", "C": "ทำแค่เย็นวันเสาร์ (every Saturday evening)", "D": "มีแค่ผู้ก่อตั้งที่บอกว่าเรียนท่องเที่ยว"}, T1, N),
  ("B", 4, "N4", "In paragraph 2, the word \"it\" in \"Five minutes of translation solved it\" refers to", ["the market", "the misunderstanding", "the price list", "the group"],
   "สิ่งที่การแปลแก้ได้คือความเข้าใจผิด (a misunderstanding about the price)", {"A": "แก้ตลาดไม่ได้", "C": "ไม่มีรายการราคาในบทความ", "D": "กลุ่มยังไม่เกิดตอนนั้น"}, T4, N),
  ("C", 4, "N3", "What can be inferred about the tourist couple?", ["They lived in Chiang Mai.", "They spoke Thai well.", "They did not speak the vendor's language.", "They started the volunteer group."],
   "neither side could understand the other = ต่างฝ่ายไม่เข้าใจภาษากัน", {"A": "เป็นนักท่องเที่ยว", "B": "ขัดกับที่คุยกันไม่เข้าใจ", "D": "กิตติพงษ์เป็นผู้ก่อตั้ง"}, T3, ST),
  ("D", 4, "N2", "Which is NOT mentioned as something the volunteers offer?", ["Directions", "Translations", "Advice about local food", "Hotel bookings"],
   "บทความบอกว่าช่วยบอกทาง แปล และแนะนำอาหาร ไม่มีการจองโรงแรม", {"A": "มีในบทความ", "B": "มีในบทความ", "C": "มีในบทความ"}, T2, N),
  ("A", 5, "N5", "In paragraph 3, the phrase \"take turns\" is closest in meaning to", ["work one after another", "walk around the market", "change their minds", "work together at the same time"],
   "take turns working in pairs = ผลัดกันทำงานทีละคู่", {"B": "เดินรอบตลาด แปลตาม turn ตรงตัว", "C": "เปลี่ยนใจ", "D": "ทำพร้อมกันทุกคน ตรงข้าม"}, T5, M)]),
 ("PN2", "article", "", PN2, [
  ("B", 4, "N1", "Which statement is TRUE according to the passage?", ["Plastic was banned every day.", "Most students who were surveyed supported the idea.", "The canteen closed on Thursdays.", "All students now bring their own bottles every day."],
   "About 70 percent said they supported the idea = ส่วนใหญ่สนับสนุน", {"A": "ห้ามเฉพาะวันพฤหัส", "C": "โรงอาหารเปิด แค่ไม่แจกพลาสติก", "D": "แค่มากกว่าครึ่ง ไม่ใช่ทุกคน"}, T1, N),
  ("C", 3, "N3", "Why did some students find the idea inconvenient?", ["The canteen food became worse.", "They had to pay more.", "They sometimes forgot to bring containers.", "The school shop was closed."],
   "especially when they forgot their containers", {"A": "ไม่ได้พูดถึงรสชาติ", "B": "ไม่ได้พูดถึงราคา", "D": "ไม่ได้พูดถึง"}, "scan หาคำในคำถาม (inconvenient) แล้วอ่านทั้งประโยค เหตุผลอยู่หลัง especially when", ST),
  ("D", 4, "N2", "What is NOT stated in the passage?", ["The survey included 600 students.", "The canteen used fewer plastic bags.", "The rule will also apply on Tuesdays.", "The canteen will stop selling drinks."],
   "บทความไม่ได้บอกว่าโรงอาหารจะเลิกขายเครื่องดื่ม", {"A": "มีในบทความ", "B": "มีในบทความ: 4,000 fewer plastic bags", "C": "มีในบทความ: apply on Tuesdays as well"}, T2, N),
  ("A", 5, "N4", "In paragraph 3, \"these results\" refers to", ["the survey answers and the smaller number of plastic bags", "the students' exam results", "the new rule on Tuesdays", "the reusable containers"],
   "these results = ผลที่เพิ่งบอกไป คือผลสำรวจและจำนวนถุงพลาสติกที่ลดลง", {"B": "ไม่ได้พูดถึงผลสอบ", "C": "กฎใหม่เป็นผลของ these results ไม่ใช่ตัวมันเอง", "D": "กล่องพูดถึงหลังจากนั้น"}, T4 + " (these results มักหมายถึงข้อมูลที่เพิ่งบอกก่อนหน้า)", N),
  ("B", 4, "N5", "In paragraph 3, the word \"Encouraged\" is closest in meaning to", ["Worried", "Made more confident", "Surprised", "Disappointed"],
   "ผลดีทำให้ผู้อำนวยการมั่นใจขึ้น จึงขยายกฎไปวันอังคาร", {"A": "กังวล ขัดกับการขยายกฎ", "C": "ประหลาดใจ ไม่ได้บอกเหตุผลที่ขยายกฎ", "D": "ผิดหวัง ขัดกับผลดี"}, T5 + " ผลดี → ขยายกฎ → ความรู้สึกบวก", M)]),
 ("PN3", "letter", "Science museum trip", PN3, [
  ("C", 3, "N1", "Which statement is TRUE about the trip?", ["The trip costs 300 baht.", "Students can buy lunch at the museum.", "The bus will leave in the morning.", "Students can wear casual clothes."],
   "The bus will leave the school at 7:30 a.m.", {"A": "The trip is free", "B": "there are no restaurants inside the museum", "D": "ต้องใส่ชุดนักเรียน"}, T1, N),
  ("D", 4, "N3", "Why should students bring a packed lunch?", ["Lunch is not allowed at school.", "The museum food is expensive.", "The bus will stop at a restaurant.", "They cannot buy food at the museum."],
   "as there are no restaurants inside the museum", {"A": "ไม่ได้พูดถึง", "B": "ไม่มีร้านอาหารเลย ไม่ใช่แพง", "C": "ไม่ได้พูดถึง"}, "คำถาม Why → scan หา as / because ในประโยคเดียวกับ packed lunch", ST),
  ("A", 4, "N2", "Which of the following is NOT required for the trip?", ["Money for the gift shop", "A signed permission form", "School uniform", "A packed lunch"],
   "เงินสำหรับร้านของที่ระลึกใช้คำว่า may (นำมาได้) ไม่ได้บังคับ", {"B": "บังคับ: must return the signed permission form", "C": "should wear their school uniform", "D": "should bring a packed lunch"},
   "ข้อ NOT required: แยก must / should (ต้องทำ) กับ may (ทำได้ ไม่บังคับ)", N),
  ("B", 5, "N3", "What will most likely happen to a student who returns the form on 10 November?", ["They will pay a fine.", "They will stay at school and do a project.", "They will go on a different day.", "They will go to the museum by themselves."],
   "ต้องส่งแบบฟอร์มภายใน 8 พ.ย. คนที่ไม่มีแบบฟอร์มที่เซ็นแล้วจะอยู่ทำโครงงานที่โรงเรียน", {"A": "ไม่มีค่าปรับ", "C": "ไม่ได้บอกว่ามีวันอื่น", "D": "ไม่มีหลักฐาน"},
   T3 + " โยงวันที่ในคำถาม (10 พ.ย.) กับเงื่อนไขในบทความ (by 8 November)", ST)]),
]
MN1 = ("In northern Thailand, a small hospital treats patients that weigh up to five tons. The elephant hospital opened in 1993 after its founder saw an injured elephant "
       "that could not get medical care. Since then, it has treated more than 5,000 elephants, many of them hurt while working in forests.\n\n"
       "The hospital's most famous patient was an elephant that lost part of her leg after stepping on a landmine. The hospital's team gave her an artificial leg, "
       "which allowed her to walk again. Her story was reported around the world and helped the hospital raise money.\n\n"
       "The hospital does not charge elephant owners for treatment. It depends on donations from visitors and supporters. Visitors can watch the elephants from a safe distance, "
       "but they are not allowed to feed or ride them.")
MN2 = ("JOBS AVAILABLE: CAMPUS CAFÉ\n\nThe Green Cup Café on the main campus is looking for part-time staff for the new semester. Duties include taking orders, making drinks "
       "and cleaning tables. No experience is necessary because full training will be given.\n\nApplicants must be current students and able to work at least 10 hours a week, "
       "including one weekend shift. The pay is 60 baht per hour, and staff can have one free drink per shift. Students who work for the whole semester will receive a "
       "certificate that can be used in their job applications.\n\nTo apply, send your class timetable and a short introduction about yourself by 30 June. "
       "Interviews will be held in the first week of July.")
U08_M = [
 ("MN1", "article", "A hospital for giants", MN1, [
  ("C", 3, "N1", "Which statement is TRUE about the hospital?", ["It charges owners for treatment.", "Visitors can ride the elephants.", "It has treated thousands of elephants.", "It opened last year."],
   "it has treated more than 5,000 elephants", {"A": "does not charge", "B": "not allowed to feed or ride", "D": "เปิดปี 1993"}, T1, N),
  ("A", 4, "N4", "In paragraph 2, the word \"which\" in \"which allowed her to walk again\" refers to", ["the artificial leg", "the landmine", "the hospital team", "her story"],
   "ขาเทียมทำให้ช้างเดินได้อีก", {"B": "กับระเบิดทำให้เสียขา ไม่ใช่เดินได้", "C": "ทีมเป็นคนให้ขาเทียม ใส่แทนแล้วไม่เข้ารูปประโยค", "D": "เรื่องราวช่วยหาเงิน ไม่ได้ทำให้เดิน"}, T4 + " (which หลังจุลภาคมักหมายถึงคำนามที่อยู่ติดก่อนหน้า)", N),
  ("D", 4, "N3", "What can be inferred about the famous elephant's story?", ["It made the elephant angry.", "It was kept secret.", "It caused the hospital to close.", "It helped more people learn about the hospital."],
   "Her story was reported around the world and helped the hospital raise money", {"A": "ไม่มีหลักฐาน", "B": "ขัดกับ reported around the world", "C": "ขัดกับการหาเงินได้"}, T3, ST),
  ("B", 4, "N2", "What are visitors NOT allowed to do?", ["Watch the elephants", "Feed the elephants", "Make donations", "Visit the hospital"],
   "they are not allowed to feed or ride them", {"A": "ทำได้: watch from a safe distance", "C": "โรงพยาบาลพึ่งเงินบริจาค", "D": "นักท่องเที่ยวมาเยี่ยมได้"}, "scan หา not allowed แล้วอ่านประโยคนั้น ระวังกิจกรรมที่ทำได้ในประโยคเดียวกัน (watch)", ST)]),
 ("MN2", "advertisement", "", MN2, [
  ("A", 3, "N1", "Which statement is TRUE about the job?", ["Training will be provided.", "Applicants need café experience.", "The job is for full-time staff.", "Staff work only on weekdays."],
   "full training will be given", {"B": "No experience is necessary", "C": "part-time", "D": "ต้องทำวันหยุด 1 กะ"}, T1, N),
  ("C", 4, "N5", "In paragraph 1, the word \"Duties\" is closest in meaning to", ["Taxes", "Rules", "Tasks", "Prizes"],
   "Duties include taking orders, making drinks... = หน้าที่ งานที่ต้องทำ", {"A": "ภาษี เป็นความหมายหนึ่งของ duty แต่ไม่เข้าบริบท", "B": "กฎ", "D": "รางวัล"}, T5, M),
  ("D", 5, "N3", "Why do applicants most likely need to send their class timetable?", ["To prove they are good students", "To get a free drink", "To receive a certificate", "So the café can plan their working hours"],
   "ต้องทำงานอย่างน้อย 10 ชั่วโมงต่อสัปดาห์ ร้านจึงต้องรู้ตารางเรียนเพื่อจัดกะ", {"A": "ไม่มีหลักฐาน", "B": "ได้เครื่องดื่มทุกกะอยู่แล้ว", "C": "ใบประกาศได้เมื่อทำครบเทอม"}, T3, ST),
  ("B", 4, "N2", "What is NOT mentioned as a benefit of the job?", ["A free drink per shift", "A discount on meals", "A certificate", "Pay of 60 baht per hour"],
   "ไม่มีส่วนลดค่าอาหาร", {"A": "มีในบทความ", "C": "มีในบทความ", "D": "มีในบทความ"}, T2, N)]),
]

write(ROOT, "U05", U05_RULES, group_sets("UNI-U05", "P", "reading", U05_P, True), group_sets("UNI-U05", "M", "reading", U05_M, True), MINI_GRP.format("1 text"), groups=True)
write(ROOT, "U06", U06_RULES, sentence_items("UNI-U06", "P", "vocabulary", "vocabulary", U06_P), sentence_items("UNI-U06", "M", "vocabulary", "vocabulary", U06_M), MINI_SENT)
write(ROOT, "U07", U07_RULES, group_sets("UNI-U07", "P", "reading", U07_P, False, QT.get), group_sets("UNI-U07", "M", "reading", U07_M, False, QT.get), MINI_GRP.format("2 texts"), groups=True)
write(ROOT, "U08", U08_RULES, group_sets("UNI-U08", "P", "reading", U08_P, False, QT8.get), group_sets("UNI-U08", "M", "reading", U08_M, False, QT8.get), MINI_GRP.format("2 texts"), groups=True)
