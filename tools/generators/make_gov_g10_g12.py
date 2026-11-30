"""Write GOV-ENG G10 (reading 2), G11 (strategy review + speed round) and the G12 mocks KP-002 / KP-003.
Usage: python -I -X utf8 make_gov_g10_g12.py <repo root>"""
import json, sys
from collections import Counter
from pathlib import Path

ROOT = Path(sys.argv[1])
LES = ROOT / "course" / "gov-english" / "lessons"
CEFR = {2: "A2", 3: "A2", 4: "B1", 5: "B1", 6: "B1"}
L = "ABCD"
SYN = "\nThe word \"{w}\" is closest in meaning to ______."
OPP = "\nWhich word is OPPOSITE in meaning to \"{w}\"? ______"


def keys(tag, its):
    print(tag, len(its), dict(sorted(Counter(i["key"] for i in its).items())))


def sent(prefix, iid, section, qtype, rule, lvl, stem, opts, key, why, notes, trick, tlevel, extra=None):
    assert set(notes) == set(L) - {key}, (prefix, iid)
    assert stem.count("______") == 1, (prefix, iid)
    d = {"item_id": f"{prefix}-{iid}", "section": section, "question_type": qtype, "rule": rule, "difficulty_level": lvl,
         "cefr": CEFR[lvl], "domain": "civil_service", "stem": stem, "options": dict(zip(L, opts)), "key": key,
         "rationale_th": why, "distractor_notes_th": notes, "trick_th": trick, "trick_level": tlevel,
         "status": "draft", "pool": "course"}
    d.update(extra or {})
    return d


def rq(prefix, iid, rule, qtype, lvl, question, opts, key, why, notes, trick, tlevel, extra=None):
    assert set(notes) == set(L) - {key}, (prefix, iid)
    d = {"item_id": f"{prefix}-{iid}", "section": "reading", "question_type": qtype, "rule": rule, "difficulty_level": lvl,
         "cefr": CEFR[lvl], "domain": "civil_service", "question": question, "options": dict(zip(L, opts)), "key": key,
         "rationale_th": why, "distractor_notes_th": notes, "trick_th": trick, "trick_level": tlevel,
         "status": "draft", "pool": "course"}
    d.update(extra or {})
    return d


def passage(ptype, title, body):
    n = len(body.split())
    assert 110 <= n <= 230, (title, n)
    return {"passage_type": ptype, "title": title, "body": body}


def dump(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


T_PURP = "ข้อใจความหลัก/จุดประสงค์: อ่านหัวเรื่องและย่อหน้าแรก ตัดตัวเลือกที่เป็นแค่รายละเอียดย่อย"
T_NOT = "ข้อ NOT: หาตัวเลือกในบทความทีละตัว เจอแล้วตัด ตัวที่หาไม่เจอคือคำตอบ"
T_WORD = "คำในบริบท: ใส่ตัวเลือกแทนคำนั้นในประโยค ข้อสอบมักใช้ความหมายรอง ตัดความหมายที่คุ้นที่สุดถ้าไม่เข้าประโยค"
T_INF = "อนุมาน: คำตอบไม่เขียนตรง ๆ แต่ต้องมีประโยคในบทความรองรับ ตัดตัวที่ 'ฟังดูสมเหตุผล' แต่หาหลักฐานไม่เจอ"

# ============================================================ G10 reading 2
G10_RULES = {
    "N1": "ข้อ NOT: หาตัวเลือกในบทความทีละตัว เจอแล้วตัด ตัวที่หาไม่เจอ (หรือบทความบอกตรงข้าม) คือคำตอบ",
    "N2": "อนุมาน (inferred / most likely): คำตอบต้องมีประโยคในบทความรองรับ ไม่ใช้ความรู้รอบตัว",
    "N3": "คำในบริบท: ใส่ตัวเลือกแทนในประโยค ข้อสอบมักใช้ความหมายรอง (model = แบบอย่าง, grateful = ขอบคุณ)",
    "N4": "จุดประสงค์และความรู้สึกของผู้เขียน: ดูย่อหน้าแรกและคำแสดงอารมณ์ (worried, grateful, unfortunately)",
}
P = "GOV-G10"
G10_PRAC = [
 {"group_id": f"{P}-PG01", "passage_kind": "single", "passages": [passage("article", "Village waste bank helps families save",
  "Ban Nong Bua has become the first village in the district to run a \"waste bank\". Every Sunday morning, residents bring plastic bottles, cans and paper to the village hall, where volunteers weigh them and record their value in a small savings book. The money is paid out twice a year, just before the start of the school year and before New Year.\n\nThe village head, Mr. Somkid Jaidee, said the idea came from a group of high school students who had visited a waste bank in another province. \"At first, many people did not believe it would work,\" he said. \"Now more than 200 families take part, and the streets are much cleaner.\"\n\nThe district office plans to use Ban Nong Bua as a model and will help five more villages start similar projects next year.")],
  "items": [
   rq(P, "P01", "N4", "main_idea_purpose", 3, "What is the article mainly about?",
      ["A village project that turns waste into savings", "A school trip to another province", "A new law about recycling", "The election of a new village head"], "A",
      "ทั้งบทความเล่าเรื่องธนาคารขยะของหมู่บ้านที่เปลี่ยนขยะเป็นเงินออม",
      {"B": "นักเรียนไปดูงานเป็นแค่ที่มาของไอเดีย", "C": "ไม่ได้พูดถึงกฎหมาย", "D": "ผู้ใหญ่บ้านถูกสัมภาษณ์ ไม่ได้พูดถึงการเลือกตั้ง"}, T_PURP, "strategy"),
   rq(P, "P02", "N1", "not_true", 3, "What is NOT collected by the waste bank?",
      ["Plastic bottles", "Cans", "Paper", "Food waste"], "D",
      "ประโยคที่ 2 บอกว่ารับขวดพลาสติก กระป๋อง และกระดาษ ไม่มีเศษอาหาร",
      {"A": "มีในบทความ: plastic bottles", "B": "มีในบทความ: cans", "C": "มีในบทความ: paper"}, T_NOT, "narrow"),
   rq(P, "P03", "N2", "inference", 5, "Why is the money most likely paid out just before the school year starts?",
      ["The volunteers are students.", "The bank is closed during the holidays.", "Families need money for school expenses at that time.", "The district office requires it."], "C",
      "ช่วงเปิดเทอมครอบครัวต้องใช้เงินค่าเล่าเรียนและอุปกรณ์ การจ่ายเงินช่วงนั้นจึงช่วยครอบครัว ส่วนอีกรอบคือก่อนปีใหม่ซึ่งเป็นช่วงใช้เงินเช่นกัน",
      {"A": "อาสาสมัครไม่ได้ถูกบอกว่าเป็นนักเรียน", "B": "ไม่ได้พูดถึงการปิดช่วงวันหยุด", "D": "อำเภอไม่ได้กำหนดเวลาจ่ายเงิน"},
      T_INF + " ช่วงเวลาที่จ่ายเงิน (เปิดเทอม ปีใหม่) บอกว่าเงินใช้ทำอะไร", "strategy"),
   rq(P, "P04", "N2", "inference", 4, "What does Mr. Somkid mean by \"At first, many people did not believe it would work\"?",
      ["The project was cancelled at first.", "Some residents doubted the project in the beginning.", "The students did not want to help.", "The bank lost money in the first year."], "B",
      "did not believe it would work = ไม่เชื่อว่าจะได้ผล คือมีคนสงสัยในตอนแรก",
      {"A": "ไม่ได้บอกว่าโครงการถูกยกเลิก", "C": "นักเรียนเป็นคนเสนอไอเดีย ไม่ใช่คนที่ไม่อยากช่วย", "D": "ไม่ได้พูดถึงการขาดทุน"},
      "ข้อ 'หมายความว่าอะไร': แปลประโยคที่ยกมาให้ตรงตัวที่สุด แล้วหาตัวเลือกที่ใช้คำต่างแต่ความหมายเดียวกัน (did not believe = doubted)", "strategy"),
   rq(P, "P05", "N3", "word_in_context", 4, "In paragraph 3, the word \"model\" is closest in meaning to",
      ["an example to follow", "a small copy of a building", "a person who wears clothes for photos", "a type of car"], "A",
      "use Ban Nong Bua as a model and will help five more villages start similar projects = ใช้เป็นแบบอย่างให้หมู่บ้านอื่นทำตาม",
      {"B": "หุ่นจำลอง เป็นความหมายหนึ่งของ model แต่ไม่เข้าบริบท", "C": "นายแบบ/นางแบบ ไม่เข้าบริบท", "D": "รุ่นรถ ไม่เข้าบริบท"}, T_WORD, "narrow"),
  ]},
 {"group_id": f"{P}-PG02", "passage_kind": "single", "passages": [passage("email", "To: Mueang Municipality | From: Pranee Wongsa | Subject: Broken street lights on Soi 5",
  "Dear Sir or Madam,\n\nI am writing about the street lights on Soi 5, near Wat Klang School. Three of the five lights have not worked for more than a month. I reported the problem by phone on 2 May and again on 16 May, but nothing has been done.\n\nThe street is very dark at night, and many students walk along it after their evening classes. Last week, an elderly neighbor fell and hurt her arm because she could not see a hole in the road. I am worried that someone will be seriously injured.\n\nI would be grateful if the lights could be repaired as soon as possible. I would also like to know when the hole in the road will be fixed.\n\nYours faithfully,\nPranee Wongsa")],
  "items": [
   rq(P, "P06", "N4", "main_idea_purpose", 3, "Why did Ms. Pranee write the email?",
      ["To thank the municipality for its help", "To ask the municipality to repair the street lights", "To report a student who was hurt", "To ask for a job at the municipality"], "B",
      "ย่อหน้าแรกและย่อหน้าสุดท้าย: ไฟถนนเสียและขอให้ซ่อมโดยเร็ว",
      {"A": "เธอไม่ได้ขอบคุณ เพราะยังไม่มีใครมาซ่อม", "C": "คนที่บาดเจ็บคือเพื่อนบ้านสูงอายุ ไม่ใช่นักเรียน", "D": "ไม่ได้พูดถึงการสมัครงาน"}, T_PURP, "strategy"),
   rq(P, "P07", "N4", "inference", 4, "How does Ms. Pranee most likely feel?",
      ["Happy and grateful", "Bored and tired", "Angry with the students", "Worried and disappointed"], "D",
      "เธอเขียนว่า I am worried และแจ้งปัญหาไป 2 ครั้งแต่ไม่มีใครแก้ จึงทั้งกังวลและผิดหวัง",
      {"A": "grateful อยู่ในประโยคขอร้องสุภาพ ไม่ได้แปลว่าเธอพอใจ", "B": "ไม่มีหลักฐานว่าเบื่อ", "C": "นักเรียนถูกพูดถึงในฐานะคนที่อาจได้รับอันตราย"},
      "ข้อความรู้สึก: หาคำแสดงอารมณ์ในบทความ (worried) และดูว่าเกิดอะไรขึ้นกับผู้เขียน (แจ้ง 2 ครั้งไม่มีใครแก้) ระวังคำสุภาพอย่าง grateful", "strategy"),
   rq(P, "P08", "N1", "not_true", 5, "What is NOT stated in the email?",
      ["Some street lights do not work.", "The municipality promised to repair the lights.", "Ms. Pranee has called the municipality before.", "A neighbor was injured."], "B",
      "อีเมลบอกว่าแจ้งไปแล้วแต่ nothing has been done ไม่มีตรงไหนบอกว่าเทศบาลสัญญาว่าจะซ่อม",
      {"A": "มีในบทความ: Three of the five lights have not worked", "C": "มีในบทความ: reported the problem by phone on 2 May and again on 16 May", "D": "มีในบทความ: an elderly neighbor fell and hurt her arm"}, T_NOT, "narrow"),
   rq(P, "P09", "N3", "word_in_context", 4, "In paragraph 3, the word \"grateful\" is closest in meaning to",
      ["thankful", "surprised", "sorry", "careful"], "A",
      "I would be grateful if... = จะขอบคุณมากถ้า... เป็นสำนวนขอร้องสุภาพในจดหมาย",
      {"B": "surprised = ประหลาดใจ", "C": "sorry = เสียใจ", "D": "careful = ระมัดระวัง สะกดคล้าย (-ful) แต่ความหมายต่าง"}, T_WORD, "meaning"),
   rq(P, "P10", "N2", "inference", 5, "What can be inferred about the hole in the road?",
      ["It was made by students.", "It is next to the municipal office.", "It still needs to be repaired.", "It was fixed on 16 May."], "C",
      "ประโยคสุดท้าย: I would also like to know when the hole in the road will be fixed = ยังไม่ได้ซ่อม",
      {"A": "ไม่ได้บอกว่าใครทำให้เกิดหลุม", "B": "หลุมอยู่ในซอย 5 ไม่ใช่ข้างสำนักงานเทศบาล", "D": "16 พ.ค. คือวันที่แจ้งปัญหาครั้งที่ 2"}, T_INF, "strategy"),
  ]},
 {"group_id": f"{P}-PG03", "passage_kind": "single", "passages": [passage("notice", "City Bus Route 7: Temporary change",
  "NOTICE TO PASSENGERS\n\nFrom 1 August, City Bus Route 7 will no longer stop at the old railway station, which is closing for repairs. Instead, buses will stop at a new temporary stop on Charoen Road, about 300 metres away. All other stops will remain the same.\n\nBecause of road works on Charoen Road, journeys may take up to 10 minutes longer than usual during the morning rush hour. Passengers who need to reach the provincial hall before 8:30 a.m. are advised to take an earlier bus.\n\nThe railway station is expected to reopen in February next year, and Route 7 will return to its normal route at that time.")],
  "items": [
   rq(P, "P11", "N4", "audience", 3, "Who is the notice mainly for?",
      ["People who use Bus Route 7", "Workers at the railway station", "Drivers on Charoen Road", "Staff at the provincial hall"], "A",
      "หัวเรื่อง NOTICE TO PASSENGERS และทั้งประกาศพูดถึงรถเมล์สาย 7",
      {"B": "สถานีรถไฟเป็นแค่จุดที่ปิดซ่อม", "C": "ถนนเจริญเป็นที่ตั้งป้ายชั่วคราว ไม่ได้เขียนถึงคนขับรถทั่วไป", "D": "ศาลากลางถูกพูดถึงเป็นจุดหมายของผู้โดยสาร"},
      "ข้อ 'สำหรับใคร': ดูหัวเรื่อง (TO PASSENGERS) และเรื่องหลักของประกาศ", "strategy"),
   rq(P, "P12", "N2", "inference", 5, "What can be inferred about the temporary stop?",
      ["It is inside the railway station.", "It will probably be used until February.", "It is far from Charoen Road.", "It is only for morning buses."], "B",
      "ป้ายชั่วคราวใช้แทนสถานีที่ปิดซ่อม และสถานีจะเปิดอีกครั้งในเดือนกุมภาพันธ์ ป้ายชั่วคราวจึงน่าจะใช้ถึงตอนนั้น",
      {"A": "ป้ายอยู่บนถนนเจริญ ห่างจากสถานี 300 เมตร", "C": "ป้ายอยู่บนถนนเจริญเลย", "D": "ช่วงเช้าเป็นแค่ช่วงที่อาจช้า ไม่ได้บอกว่าใช้เฉพาะตอนเช้า"},
      T_INF + " โยง 2 ประโยค: ป้ายชั่วคราวแทนสถานี + สถานีเปิดเดือนกุมภาพันธ์", "strategy"),
   rq(P, "P13", "N1", "not_true", 4, "What is NOT mentioned in the notice?",
      ["The reason the station is closing", "The location of the new stop", "The bus fare", "When the station will reopen"], "C",
      "ประกาศบอกเหตุผล (closing for repairs), ที่ตั้ง (Charoen Road) และเวลาเปิด (February) แต่ไม่ได้พูดถึงค่าโดยสาร",
      {"A": "มีในบทความ: closing for repairs", "B": "มีในบทความ: a new temporary stop on Charoen Road", "D": "มีในบทความ: expected to reopen in February"}, T_NOT, "narrow"),
   rq(P, "P14", "N3", "word_in_context", 4, "In paragraph 1, the word \"remain\" is closest in meaning to",
      ["move", "close", "change", "stay"], "D",
      "All other stops will remain the same = ป้ายอื่นยังเหมือนเดิม remain = คงอยู่",
      {"A": "move = ย้าย ตรงข้ามกับ remain the same", "B": "close = ปิด", "C": "change = เปลี่ยน ตรงข้ามกับ remain the same"}, T_WORD, "meaning"),
  ]},
]
G10_MINI = [
 {"group_id": f"{P}-MG01", "passage_kind": "single", "passages": [passage("article", "Rubber farmers join together",
  "Rubber prices fell sharply last year, and many small farmers in Trang struggled to earn enough to support their families. To reduce their risk, about 60 farmers in Na Yong District formed a cooperative in March. By selling their rubber together, members can negotiate better prices with factories instead of accepting whatever price a middleman offers.\n\nThe cooperative has also started growing vegetables and raising chickens between the rubber trees. \"We cannot control rubber prices,\" said the cooperative's chairperson, Mrs. Sunee Thongdee. \"But if we have more than one source of income, a bad year for rubber will not be a disaster for our families.\"\n\nThe provincial agriculture office has provided training on vegetable farming and plans to help the cooperative sell its products at local markets.")],
  "items": [
   rq(P, "M01", "N4", "main_idea_purpose", 4, "What is the article mainly about?",
      ["Why rubber prices fell last year", "How to grow vegetables between trees", "How farmers are reducing their dependence on rubber", "A new factory in Na Yong District"], "C",
      "ทั้งบทความเล่าว่าเกษตรกรรวมกลุ่มขายยาง และหารายได้ทางอื่น เพื่อไม่ต้องพึ่งยางอย่างเดียว",
      {"A": "ราคายางตกเป็นแค่ที่มา ไม่ได้อธิบายสาเหตุ", "B": "การปลูกผักเป็นรายละเอียดหนึ่งในบทความ", "D": "ไม่มีโรงงานใหม่"}, T_PURP, "strategy"),
   rq(P, "M02", "N3", "word_in_context", 4, "In paragraph 1, the word \"negotiate\" is closest in meaning to",
      ["discuss to reach an agreement on", "refuse to accept", "pay in advance for", "write down"], "A",
      "negotiate better prices with factories = ต่อรองราคากับโรงงาน คือคุยเพื่อตกลงกัน",
      {"B": "ปฏิเสธ ไม่ใช่ต่อรอง", "C": "จ่ายล่วงหน้า ไม่เกี่ยว", "D": "จดบันทึก ไม่เกี่ยว"}, T_WORD, "meaning"),
   rq(P, "M03", "N2", "inference", 5, "What can be inferred about middlemen?",
      ["They work for the factories.", "They often paid farmers low prices.", "They joined the cooperative.", "They grow vegetables."], "B",
      "การรวมกลุ่มทำให้ได้ราคาดีกว่า instead of accepting whatever price a middleman offers แปลว่าเดิมพ่อค้าคนกลางให้ราคาต่ำ",
      {"A": "ไม่ได้บอกว่าพ่อค้าคนกลางทำงานให้โรงงาน", "C": "สมาชิกคือเกษตรกร ไม่ใช่พ่อค้าคนกลาง", "D": "คนที่ปลูกผักคือสมาชิกสหกรณ์"},
      T_INF + " คำว่า better prices ... instead of ... middleman บอกว่าราคาเดิมแย่กว่า", "strategy"),
   rq(P, "M04", "N1", "not_true", 4, "What is NOT mentioned as something the cooperative does?",
      ["Selling rubber together", "Growing vegetables", "Raising chickens", "Lending money to members"], "D",
      "บทความพูดถึงการขายยางร่วมกัน ปลูกผัก และเลี้ยงไก่ ไม่ได้พูดถึงการให้กู้เงิน",
      {"A": "มีในบทความ: By selling their rubber together", "B": "มีในบทความ: growing vegetables", "C": "มีในบทความ: raising chickens"}, T_NOT, "narrow"),
  ]},
 {"group_id": f"{P}-MG02", "passage_kind": "single", "passages": [passage("notice", "Khun Han District Education Office: Volunteers wanted",
  "VOLUNTEERS WANTED\n\nThe Khun Han District Education Office is looking for volunteers to teach basic reading and math to children at three small schools in the mountains. Many of these schools have only two or three teachers for six grades, so extra help is greatly needed.\n\nVolunteers should be at least 20 years old and able to stay at a school for at least two weeks between June and September. Teaching experience is an advantage but is not essential. Accommodation and meals will be provided by the schools, but volunteers must pay for their own travel to the district.\n\nTo apply, send a short letter explaining why you want to volunteer to the District Education Office by 15 May. Selected volunteers will attend a one-day training session in Khun Han on 1 June.")],
  "items": [
   rq(P, "M05", "N4", "main_idea_purpose", 3, "What is the main purpose of the notice?",
      ["To find people to help teach at small schools", "To announce new schools in the mountains", "To advertise a training course for teachers", "To ask parents to send children to school"], "A",
      "หัวเรื่อง VOLUNTEERS WANTED และประโยคแรก: looking for volunteers to teach",
      {"B": "โรงเรียนมีอยู่แล้ว ไม่ได้ประกาศเปิดใหม่", "C": "การอบรม 1 วันเป็นแค่ขั้นตอนหลังได้รับคัดเลือก", "D": "ไม่ได้ขอให้ผู้ปกครองทำอะไร"}, T_PURP, "strategy"),
   rq(P, "M06", "N2", "inference", 4, "Why is extra help needed at the schools?",
      ["The schools are new.", "There are too few teachers for the number of grades.", "The children cannot read at all.", "The teachers are on holiday."], "B",
      "only two or three teachers for six grades = ครูไม่พอกับจำนวนชั้นเรียน",
      {"A": "ไม่ได้บอกว่าโรงเรียนเพิ่งเปิด", "C": "บทความบอกว่าสอนพื้นฐานการอ่าน ไม่ได้บอกว่าเด็กอ่านไม่ได้เลย", "D": "ไม่ได้พูดถึงครูลาพัก"},
      "คำถาม Why → scan หา so / because ในบทความ เหตุผลอยู่ก่อน so: only two or three teachers for six grades", "strategy"),
   rq(P, "M07", "N3", "word_in_context", 4, "In paragraph 2, the word \"essential\" is closest in meaning to",
      ["useful", "difficult", "necessary", "paid"], "C",
      "Teaching experience is an advantage but is not essential = มีประสบการณ์สอนจะดี แต่ไม่จำเป็น",
      {"A": "useful = มีประโยชน์ ใกล้กับ advantage แต่ but บอกว่าคำหลังต่างจากคำหน้า", "B": "difficult = ยาก", "D": "paid = ได้รับเงิน"},
      T_WORD + " but บอกว่า essential ต่างจาก advantage (ข้อดี) จึงตัด useful", "narrow"),
   rq(P, "M08", "N1", "detail", 5, "What will volunteers have to pay for themselves?",
      ["Meals", "Accommodation", "The training session", "Travel to the district"], "D",
      "Accommodation and meals will be provided ... but volunteers must pay for their own travel to the district",
      {"A": "โรงเรียนจัดอาหารให้", "B": "โรงเรียนจัดที่พักให้", "C": "บทความไม่ได้บอกว่าต้องจ่ายค่าอบรม"},
      "scan หา pay แล้วอ่านทั้งประโยค ตัวเลือกที่อยู่ก่อน but (meals, accommodation) คือสิ่งที่ได้ฟรี", "strategy"),
  ]},
]

# ============================================================ G11 strategy review
G = "GOV-G11"
gs = lambda *a, **k: sent(G, *a, **k)
G11_P = [
 gs("P01", "conversation", "function", "C2", 2, "A: Sorry to keep you waiting.\nB: ______", ["That's all right.", "You're welcome.", "Same to you.", "Help yourself."], "A",
    "A ขอโทษที่ให้รอ ตอบรับคำขอโทษ That's all right", {"B": "ตอบคำขอบคุณ", "C": "ตอบคำอวยพร", "D": "เชิญหยิบอาหาร"},
    "Sorry → That's all right / Never mind (G02 กฎ C2)", "solve"),
 gs("P02", "grammar", "tense", "T2", 2, "The governor ______ the new hospital two weeks ago.", ["opens", "opened", "has opened", "will open"], "B",
    "two weeks ago บอกอดีต ใช้ past simple: opened", {"A": "ปัจจุบัน ขัดกับ ago", "C": "has + V3 ใช้กับ ago ไม่ได้", "D": "อนาคต ขัดกับ ago"},
    "ago → V2 (G03 กฎ T2)", "solve"),
 gs("P03", "vocabulary", "vocabulary", "V1", 3, "Please ______ your application before 30 April.", ["apply", "approve", "submit", "receive"], "C",
    "ผู้สมัครยื่น (submit) ใบสมัคร", {"A": "apply ใช้กับ for (apply for a job) ไม่ใช้กับ application", "B": "อนุมัติเป็นงานของหน่วยงาน", "D": "รับเป็นงานของหน่วยงาน"},
    "submit + application / documents = ยื่น (G05 กฎ V1)", "meaning"),
 gs("P04", "conversation", "function", "C7", 3, "A: Can I speak to Khun Lek?\nB: ______ Who's calling, please?", ["She's not here. Goodbye.", "You have the wrong number.", "I'm Khun Lek's phone.", "Hold on a moment."], "D",
    "B ถามต่อว่าใครโทรมา แปลว่ากำลังจะโอนสาย จึงบอกให้รอ", {"A": "บอกลาแล้วจะถามชื่อต่อไม่ได้", "B": "โทรผิดก็ไม่ต้องถามชื่อ", "C": "ไม่ใช่ประโยคที่ใช้จริง"},
    "ประโยคหลังช่อง Who's calling? = กำลังรับเรื่อง → Hold on (G07 กฎ C7)", "solve"),
 gs("P05", "grammar", "agreement_passive", "SV1", 3, "The list of successful candidates ______ been posted on the website.", ["has", "have", "are", "were"], "A",
    "ประธานจริงคือ The list (เอกพจน์) จึงใช้ has", {"B": "ผันตาม candidates ในวลีคั่น", "C": "are ใช้กับ been ไม่ได้", "D": "were ใช้กับ been ไม่ได้"},
    "ตัด of successful candidates ออก → The list → has (G04 กฎ SV1)", "solve"),
 gs("P06", "vocabulary", "vocabulary", "PH", 4, "The ceremony was called off because of the flood." + SYN.format(w="called off"), ["postponed", "cancelled", "held", "moved"], "B",
    "call off = ยกเลิก", {"A": "postponed = เลื่อน คือ put off", "C": "held = จัดขึ้น ตรงข้าม", "D": "moved = ย้าย"},
    "call off = cancel · put off = postpone (G09 กฎ PH)", "meaning"),
 gs("P07", "conversation", "function", "C5", 4, "A: Would you mind closing the window?\nB: ______", ["Yes, I'd mind.", "Yes, please.", "Not at all.", "No, I won't."], "C",
    "ยอมปิดหน้าต่างต้องตอบ Not at all (ไม่รังเกียจ)", {"A": "Yes = รังเกียจ และไม่ใช่สำนวน", "B": "ใช้ตอบรับคำเสนอ", "D": "won't = จะไม่ทำ ปฏิเสธไม่สุภาพ"},
    "Would you mind → ยอม = No / Not at all ตัด Yes ทั้งหมด (G02 กฎ C5)", "solve"),
 gs("P08", "grammar", "conditional_modal_relative", "IF1", 4, "If the documents ______ correct, we will issue your license today.", ["will be", "were", "had been", "are"], "D",
    "ประโยคหลักใช้ will จึงเป็น if แบบที่ 1 ประโยค if ใช้ present: are", {"A": "ห้ามใช้ will ในประโยค if", "B": "ใช้คู่กับ would", "C": "ใช้คู่กับ would have"},
    "อีกประโยคมี will → if + present (G08 กฎ IF1)", "solve"),
 gs("P09", "vocabulary", "vocabulary", "V3", 4, "The ______ of yesterday's meeting will be sent to all participants.", ["minutes", "agenda", "quorum", "chair"], "A",
    "สิ่งที่ส่งหลังประชุมเมื่อวานคือรายงานการประชุม minutes", {"B": "วาระส่งก่อนประชุม ไม่ใช่หลัง", "C": "องค์ประชุมส่งให้คนไม่ได้", "D": "ประธานส่งให้คนไม่ได้"},
    "yesterday's meeting (ประชุมไปแล้ว) → minutes ส่วน agenda ใช้ก่อนประชุม (G05 กฎ V3)", "meaning"),
 gs("P10", "grammar", "conditional_modal_relative", "RC", 5, "The officer ______ signature is on the form must be contacted.", ["who", "whose", "which", "whom"], "B",
    "หลังช่องเป็นคำนาม signature จึงใช้ whose", {"A": "who ตามด้วยกริยา", "C": "which ใช้กับสิ่งของ", "D": "whom ตามด้วยประธาน+กริยา"},
    "หลังช่องเป็นคำนาม → whose (G08 กฎ RC)", "solve"),
 gs("P11", "conversation", "function", "C11", 5, "A: How about going to the seminar together?\nB: ______ I have another appointment.", ["Good idea.", "Because I'm busy.", "I'm afraid I can't.", "I've been there."], "C",
    "ประโยคหลังบอกว่ามีนัดอื่น จึงปฏิเสธสุภาพ", {"A": "ตอบรับ ขัดกับประโยคหลัง", "B": "How about ไม่ได้ถามเหตุผล", "D": "ไม่ได้ตอบคำชวน"},
    "ประโยคหลังช่องมีธุระ → ปฏิเสธสุภาพ (G07 กฎ C11)", "solve"),
 gs("P12", "grammar", "agreement_passive", "PV2", 5, "All complaints ______ within seven working days.", ["answer", "are answering", "will answer", "will be answered"], "D",
    "คำร้องเรียนถูกตอบ (ไม่ได้ตอบเอง) และหลังช่องไม่มีกรรม จึงใช้ will be answered", {"A": "active", "B": "active", "C": "active"},
    "หลังช่องไม่มีกรรม + ประธานเป็นสิ่งของ → be + V3 (G04 กฎ PV1–PV2)", "solve"),
 gs("P13", "vocabulary", "vocabulary", "CX", 5, "The instructions were so ambiguous that each officer understood them differently." + SYN.format(w="ambiguous"), ["unclear", "short", "strict", "official"], "A",
    "each officer understood them differently บอกว่าคำสั่งตีความได้หลายแบบ ambiguous = กำกวม ไม่ชัดเจน",
    {"B": "สั้นไม่ได้ทำให้เข้าใจต่างกันเสมอไป", "C": "เข้มงวดไม่ได้ทำให้เข้าใจต่างกัน", "D": "เป็นทางการไม่ได้ทำให้เข้าใจต่างกัน"},
    "so ... that + ผลลัพธ์ (เข้าใจต่างกัน) อธิบายคำนั้น (G09 กฎ CX)", "narrow"),
 gs("P14", "grammar", "conditional_modal_relative", "MD", 6, "Visitors ______ wear a uniform, but they must wear polite clothes.", ["must", "don't have to", "should", "have to"], "B",
    "but บอกว่าสองส่วนขัดกัน: ส่วนหลังต้องแต่งสุภาพ ส่วนแรกจึงเป็นไม่จำเป็นต้องใส่เครื่องแบบ", {"A": "ต้องใส่ ไม่ขัดกับส่วนหลัง จึงใช้ but ไม่ได้", "C": "ควรใส่ ไม่ขัดกับส่วนหลัง", "D": "ต้องใส่ ไม่ขัดกับส่วนหลัง"},
    "but → ส่วนแรกต้องตรงข้ามกับ must ในส่วนหลัง = don't have to (G08 กฎ MD)", "meaning"),
]
G11_M = [
 gs("M01", "conversation", "function", "C1", 3, "A: Thanks for the information.\nB: ______", ["Don't mention it.", "Never mind.", "Same to you.", "I'm sorry."], "A",
    "ตอบคำขอบคุณ Don't mention it", {"B": "ตอบคำขอโทษ", "C": "ตอบคำอวยพร", "D": "ขอโทษ"}, "Thanks → Don't mention it / You're welcome", "solve"),
 gs("M02", "grammar", "tense", "T4", 3, "We ______ here since 2018.", ["live", "have lived", "lived", "are living"], "B",
    "since 2018 ใช้ present perfect", {"A": "ปัจจุบันใช้กับ since ไม่ได้", "C": "อดีตใช้กับ since ไม่ได้", "D": "continuous ใช้กับ since ไม่ได้"}, "since → have + V3", "solve"),
 gs("M03", "vocabulary", "vocabulary", "V5", 3, "We must ______ a decision by Friday.", ["do", "take part", "make", "carry"], "C",
    "make a decision = ตัดสินใจ", {"A": "do ไม่ใช้กับ decision", "B": "take part ต้องตามด้วย in", "D": "carry ไม่ใช้กับ decision"}, "decision คู่กับ make", "solve"),
 gs("M04", "conversation", "function", "C9", 4, "A: How far is the city hall from here?\nB: ______", ["By taxi.", "At 8:30.", "It's very big.", "About two kilometres."], "D",
    "How far ถามระยะทาง", {"A": "ตอบวิธีเดินทาง", "B": "ตอบเวลา", "C": "ตอบขนาด"}, "How far → ระยะทาง / เวลาเดินทาง", "solve"),
 gs("M05", "grammar", "agreement_passive", "SV3", 4, "Everyone ______ to attend the safety training.", ["is required", "are required", "require", "requiring"], "A",
    "Everyone เป็นเอกพจน์ และถูกกำหนดให้เข้าอบรม จึงใช้ is required", {"B": "are เป็นพหูพจน์", "C": "active และไม่เติม s", "D": "V-ing เป็นกริยาแท้ไม่ได้"},
    "Everyone → เอกพจน์ + ถูกกำหนดให้ → is required", "solve"),
 gs("M06", "vocabulary", "vocabulary", "PF", 4, "The form was incomplete." + OPP.format(w="incomplete"), ["missing", "complete", "late", "wrong"], "B",
    "ตัด in- ออกได้ complete คำตรงข้าม", {"A": "missing = ขาดหาย ความหมายใกล้กับ incomplete", "C": "late = ช้า", "D": "wrong = ผิด"}, "ตัด prefix in- ได้คำตรงข้ามทันที", "solve"),
 gs("M07", "grammar", "conditional_modal_relative", "IF2", 5, "If I ______ the director, I would change the rule.", ["am", "will be", "were", "have been"], "C",
    "ประโยคหลักใช้ would จึงเป็น if แบบที่ 2 ใช้ were กับทุกประธาน", {"A": "ใช้คู่กับ will", "B": "ห้ามใช้ will ในประโยค if", "D": "ไม่ใช้ใน if แบบที่ 2"}, "อีกประโยคมี would → if + V2 (were)", "solve"),
 gs("M08", "vocabulary", "vocabulary", "V2", 5, "The province will allocate more money to education." + SYN.format(w="allocate"), ["borrow", "count", "spend all", "set aside"], "D",
    "allocate = จัดสรร กันเงินไว้สำหรับเรื่องหนึ่ง", {"A": "กู้ยืม", "B": "นับ", "C": "ใช้หมด ไม่ใช่จัดสรร"}, "allocate + money + to → กันเงินไว้ให้ = set aside", "meaning"),
 gs("M09", "grammar", "conditional_modal_relative", "MD", 5, "Staff ______ smoke inside the building. It is against the rules.", ["must not", "don't have to", "needn't", "may"], "A",
    "against the rules = ผิดกฎ จึงใช้ must not = ห้าม", {"B": "ไม่จำเป็น ไม่ได้แปลว่าห้าม", "C": "ไม่จำเป็น", "D": "อนุญาต ตรงข้าม"}, "ประโยคหลังบอกว่าผิดกฎ → must not", "meaning"),
 gs("M10", "grammar", "conditional_modal_relative", "RC", 6, "This is the village ______ the new school was built.", ["which", "where", "who", "whose"], "B",
    "the village เป็นสถานที่ และหลังช่องเป็นประโยคครบ (the new school was built) จึงใช้ where",
    {"A": "which ต้องทำหน้าที่ประธานหรือกรรมของประโยคหลัง แต่ประโยคครบแล้ว", "C": "who ใช้กับคน", "D": "whose ตามด้วยคำนามที่เป็นของคำหน้า"},
    "สถานที่ + ประโยคครบ → where", "solve"),
]

# ============================================================ G12 mocks (KP format)
def kp(set_id, conv, gram, vocab, reading):
    its, n = [], 1
    for sec, rows in (("conversation", conv), ("grammar", gram), ("vocabulary", vocab)):
        for r in rows:
            d = sent(set_id, f"{n:02d}", sec, r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8], r[9], extra={"n": n})
            its.append(d); n += 1
    sets = []
    for gid, ptype, title, body, qs in reading:
        items = []
        for q in qs:
            items.append(rq(set_id, f"{n:02d}", q[0], q[1], q[2], q[3], q[4], q[5], q[6], q[7], q[8], q[9], extra={"n": n})); n += 1
        sets.append({"group_id": f"{set_id}-{gid}", "section": "reading", "passages": [passage(ptype, "", body)], "items": items})
    allq = its + [q for s in sets for q in s["items"]]
    assert len(allq) == 25
    keys(set_id, allq)
    return {"set_id": set_id, "exam": "ocsc_pak_kor_english_style", "version": 1, "created": "2026-11-27",
            "note": "EZPZ original mock in the style of the ก.พ. ภาค ก English paper; used in GOV-ENG G12. Not an official OCSC paper.",
            "pass_items": 13, "minutes": 30, "items": its, "sets": sets}


KP2 = kp("KP-002",
 [("function", "C3", 3, "A: Excuse me, could you tell me where the toilet is?\nB: ______", ["Yes, I could tell you.", "Sure. It's at the end of the corridor.", "I'm sorry to hear that.", "You're welcome."], "B",
   "Could you tell me...? เป็นการขอร้อง ตอบรับและบอกทาง", {"A": "ตอบ could ตรงตัว ไม่ได้บอกทาง", "C": "ใช้กับข่าวร้าย", "D": "ใช้ตอบคำขอบคุณ"},
   "Could you...? = ขอร้อง → Sure + ข้อมูลที่ขอ ตัด Yes, I could", "solve"),
  ("function", "C2", 3, "A: I'm sorry, I spilled coffee on your report.\nB: ______ I can print another copy.", ["You're welcome.", "Congratulations.", "Yes, you are sorry.", "Don't worry about it."], "D",
   "A ขอโทษ และประโยคหลังบอกว่าพิมพ์ใหม่ได้ จึงตอบ Don't worry about it", {"A": "ตอบคำขอบคุณ", "B": "แสดงความยินดี", "C": "ทวนคำ sorry และไม่สุภาพ"},
   "I'm sorry → Don't worry / That's all right ตัดตัวที่ทวนคำ sorry", "solve"),
  ("function", "C5", 4, "A: Would you mind if I left the meeting a little early?\nB: ______ Just let the chairperson know.", ["No, not at all.", "Yes, I would.", "Yes, please leave.", "I mind it."], "A",
   "ประโยคหลังบอกให้แจ้งประธาน แปลว่ายอมให้กลับก่อน จึงตอบ No, not at all", {"B": "Yes = รังเกียจ ขัดกับประโยคหลัง", "C": "Yes ต่อ Would you mind = รังเกียจ แต่เชิญให้ไป ขัดกันเอง", "D": "รังเกียจ และไม่ใช่สำนวน"},
   "Would you mind → ยอม = No / Not at all ตัด Yes ทั้งหมด", "solve"),
  ("function", "C8", 4, "A: Hello, Land Office. How may I help you?\nB: ______", ["Fine, thank you.", "I'm helping you.", "I'd like to ask about land tax payments.", "Hold on, please."], "C",
   "เจ้าหน้าที่ถามว่าให้ช่วยอะไร ผู้โทรตอบเรื่องที่ต้องการ", {"A": "ตอบ How are you?", "B": "ทวนคำ help และความหมายผิด", "D": "เป็นคำของผู้รับสาย"},
   "How may I help you? → I'd like to... + เรื่องที่ต้องการ ตัดตัวที่ทวนคำ help", "solve"),
  ("function", "C6", 5, "A: Good luck with your interview tomorrow!\nB: ______", ["Same to you!", "Thanks. I'll do my best.", "Never mind.", "Yes, I have."], "B",
   "A อวยพรให้ B โชคดีในการสัมภาษณ์ของ B เอง จึงตอบขอบคุณ", {"A": "Same to you ใช้เมื่อคำอวยพรใช้กับทั้งคู่ แต่ A ไม่ได้ไปสัมภาษณ์", "C": "ตอบคำขอโทษ", "D": "แปลตรงตัว"},
   "Good luck with YOUR... (เรื่องของ B คนเดียว) → Thanks ส่วน Same to you ใช้เมื่อทั้งคู่ทำเรื่องเดียวกัน เช่น Have a nice weekend", "solve")],
 [("agreement_passive", "PV2", 3, "The new staff members ______ to the director last Monday.", ["introduce", "have introduced", "were introduced", "are introducing"], "C",
   "พนักงานใหม่ถูกแนะนำต่อผู้อำนวยการ และ last Monday เป็นอดีต: were introduced", {"A": "active ปัจจุบัน", "B": "active และใช้กับ last ไม่ได้", "D": "active continuous"},
   "หลังช่องไม่มีกรรม (to the director ไม่ใช่กรรม) → passive + last → were + V3", "solve"),
  ("agreement_passive", "SV3", 3, "Each of the applicants ______ an interview next week.", ["has", "have", "are having", "were"], "A",
   "Each of + พหูพจน์ ยังเป็นเอกพจน์: has", {"B": "ผันตาม applicants", "C": "are เป็นพหูพจน์", "D": "อดีตและเป็นพหูพจน์"},
   "Each (of) → เอกพจน์เสมอ ตัด have / are / were", "solve"),
  ("conditional_modal_relative", "IF1", 4, "If the weather ______ good tomorrow, the ceremony will be held outside.", ["will be", "would be", "was", "is"], "D",
   "ประโยคหลักใช้ will จึงเป็น if แบบที่ 1 ประโยค if ใช้ present: is", {"A": "ห้ามใช้ will ในประโยค if", "B": "would ไม่ใช้ในประโยค if", "C": "อดีตใช้คู่กับ would"},
   "อีกประโยคมี will → if + present แม้มี tomorrow", "solve"),
  ("tense", "T4", 4, "The city ______ a new bus route since January.", ["launched", "has launched", "launches", "is launch"], "B",
   "since January ใช้ present perfect", {"A": "อดีตใช้กับ since ไม่ได้", "C": "ปัจจุบันใช้กับ since ไม่ได้", "D": "ผิดไวยากรณ์"}, "since → has/have + V3", "solve"),
  ("conditional_modal_relative", "RC", 5, "The officer ______ car was damaged in the flood received compensation.", ["who", "which", "whose", "whom"], "C",
   "หลังช่องเป็นคำนาม car (รถของเจ้าหน้าที่) จึงใช้ whose", {"A": "who ตามด้วยกริยา", "B": "which ใช้กับสิ่งของ", "D": "whom ตามด้วยประธาน+กริยา"}, "หลังช่องเป็นคำนาม → whose", "solve")],
 [("vocabulary", "V2", 3, "The district office will distribute free masks to residents." + SYN.format(w="distribute"), ["hand out", "sell", "collect", "produce"], "A",
   "distribute = แจกจ่าย ตรงกับ hand out", {"B": "ขาย ขัดกับ free", "C": "เก็บรวบรวม ทิศตรงข้าม", "D": "ผลิต"},
   "distribute ... to residents (ให้ประชาชน) + free → hand out ตัด sell ที่ขัดกับ free", "meaning"),
  ("vocabulary", "V4", 4, "Applicants must have at least two years of relevant experience." + SYN.format(w="relevant"), ["recent", "long", "paid", "related"], "D",
   "relevant experience = ประสบการณ์ที่เกี่ยวข้อง", {"A": "ล่าสุด", "B": "ยาวนาน ซ้ำกับ two years", "C": "ได้รับเงิน"},
   "relevant = related (เกี่ยวข้อง) พบบ่อยในประกาศรับสมัครงาน", "meaning"),
  ("vocabulary", "V6", 4, "The new bridge will be beneficial to local farmers." + OPP.format(w="beneficial"), ["useful", "harmful", "expensive", "helpful"], "B",
   "beneficial = เป็นประโยชน์ ตรงข้ามคือ harmful = เป็นอันตราย", {"A": "ความหมายเหมือน", "C": "แพง ไม่ใช่คำตรงข้าม", "D": "ความหมายเหมือน"},
   "ข้อ OPPOSITE: ตัดคำความหมายเหมือน 2 ตัว (useful, helpful) ก่อน", "narrow"),
  ("vocabulary", "V5", 3, "Please ______ the document carefully before you sign it.", ["look", "see", "read", "watch"], "C",
   "อ่านเอกสาร = read the document", {"A": "look ต้องมี at", "B": "see = เห็น ไม่ใช่อ่านอย่างตั้งใจ", "D": "watch ใช้กับสิ่งที่เคลื่อนไหว"},
   "เอกสารคู่กับ read ส่วน look ต้องมี at ตามหลัง", "solve"),
  ("vocabulary", "V6", 5, "The mayor gave a brief speech at the opening ceremony." + SYN.format(w="brief"), ["short", "long", "formal", "funny"], "A",
   "brief = สั้น กระชับ", {"B": "ความหมายตรงข้าม", "C": "เป็นทางการ", "D": "ตลก"}, "brief = short ตัดคำตรงข้าม (long) ก่อน", "meaning")],
 [("R1", "notice", "", "SUMMER READING PROGRAM FOR CHILDREN\n\nThe Nakhon City Public Library invites children aged 7 to 12 to join its free Summer Reading Program from 1 April to 31 May. Children who read ten books during the program will receive a certificate and a small gift. Parents can register their children at the library's front desk or on the library's Facebook page. Each child will receive a reading record book, which must be stamped by library staff after every book.\n\nStorytelling sessions will be held every Saturday at 10:00 a.m. in the children's room. Places are limited to 25 children per session, so please arrive early. Please note that the library will be closed from 13 to 15 April for the Songkran holiday.\n\nFor more information, contact the library at 042-511-200.",
   [("S1", "main_idea_purpose", 3, "What is the main purpose of the notice?", ["To invite children to join a reading program", "To announce that the library is closing", "To ask parents to donate books", "To advertise jobs at the library"], "A",
     "หัวเรื่องและประโยคแรก: invites children ... to join its free Summer Reading Program", {"B": "ปิดแค่ช่วงสงกรานต์ เป็นรายละเอียด", "C": "ไม่ได้ขอบริจาคหนังสือ", "D": "ไม่ได้รับสมัครงาน"}, T_PURP, "strategy"),
    ("S2", "detail", 3, "What must children do to receive a certificate?", ["Attend every storytelling session", "Register on Facebook", "Read ten books during the program", "Visit the library every Saturday"], "C",
     "Children who read ten books during the program will receive a certificate", {"A": "ไม่ได้บังคับเข้าทุกครั้ง", "B": "Facebook เป็นแค่ช่องทางลงทะเบียน", "D": "วันเสาร์คือวันเล่านิทาน ไม่ใช่เงื่อนไข"},
     "scan หา certificate แล้วอ่านประโยคนั้นทั้งประโยค", "strategy"),
    ("S4", "word_in_context", 4, "In paragraph 2, the word \"limited\" is closest in meaning to", ["increased", "restricted", "free", "booked"], "B",
     "Places are limited to 25 children = จำกัดที่ 25 คน", {"A": "เพิ่มขึ้น ความหมายตรงข้าม", "C": "ฟรี ไม่เกี่ยวกับจำนวน", "D": "จองแล้ว ไม่ใช่ความหมายของ limited"}, T_WORD, "meaning"),
    ("N2", "inference", 5, "What can be inferred about the storytelling sessions?", ["They are only for parents.", "They last all day.", "They cost 25 baht.", "They may become full."], "D",
     "ที่นั่งจำกัด 25 คนและแนะนำให้มาเร็ว แปลว่าอาจเต็ม", {"A": "จัดในห้องเด็ก สำหรับเด็ก", "B": "เริ่ม 10 โมง ไม่ได้บอกว่าทั้งวัน", "C": "25 คือจำนวนที่นั่ง ไม่ใช่ราคา"},
     T_INF + " limited + arrive early = อาจเต็ม ระวังตัวเลข 25 ที่ถูกเปลี่ยนเป็นราคา", "strategy"),
    ("S2", "detail", 3, "When is the library closed?", ["Every Saturday", "On 1 April", "On 31 May", "On 14 April"], "D",
     "the library will be closed from 13 to 15 April ซึ่งรวมวันที่ 14 เมษายน", {"A": "วันเสาร์มีเล่านิทาน ห้องสมุดเปิด", "B": "วันเริ่มโครงการ", "C": "วันจบโครงการ"},
     "scan หา closed ระวังวันที่อื่นในบทความ (1 April, 31 May = ช่วงโครงการ)", "strategy")]),
  ("R2", "email", "", "To: All department heads\nFrom: Provincial Governor's Office\nSubject: Energy-saving measures\n\nDear department heads,\n\nThe province's electricity bill rose by 18 percent last year. To reduce costs, the following measures will start on 1 June. Air conditioners must be set at 26°C or higher and turned off during the lunch break from 12:00 to 1:00 p.m. Lights in meeting rooms must be switched off when the rooms are not in use. Staff are also encouraged to use the stairs instead of the lift when going up or down one or two floors.\n\nEach department should choose one officer to check that the measures are followed and report to this office at the end of every month. The department that saves the most energy by December will receive a certificate from the governor.\n\nThank you for your cooperation.",
   [("S1", "main_idea_purpose", 3, "What is the email mainly about?", ["A new air-conditioning system", "A plan to hire more officers", "Ways to reduce electricity use", "The governor's visit in December"], "C",
     "ทั้งอีเมลพูดถึงมาตรการประหยัดไฟ (Energy-saving measures)", {"A": "แอร์เป็นแค่ส่วนหนึ่งของมาตรการ ไม่มีระบบใหม่", "B": "ให้เลือกเจ้าหน้าที่ที่มีอยู่ ไม่ได้จ้างเพิ่ม", "D": "ธันวาคมคือเวลาประกาศหน่วยงานที่ประหยัดที่สุด"}, T_PURP, "strategy"),
    ("N2", "inference", 4, "Why are these measures being introduced?", ["Because electricity costs have gone up", "Because the lifts are broken", "Because staff work too late", "Because the governor received a certificate"], "A",
     "ประโยคแรก: ค่าไฟเพิ่ม 18% ตามด้วย To reduce costs", {"B": "ไม่ได้บอกว่าลิฟต์เสีย", "C": "ไม่ได้พูดถึงการทำงานดึก", "D": "ใบประกาศเป็นรางวัลให้หน่วยงาน ไม่ใช่เหตุผล"},
     "คำถาม Why → หา To + กริยา / because ในบทความ (To reduce costs) แล้วดูประโยคก่อนหน้า", "strategy"),
    ("N1", "not_true", 5, "Which of the following is NOT a required measure?", ["Setting air conditioners at 26°C or higher", "Turning off air conditioners at lunchtime", "Switching off lights in empty meeting rooms", "Using the stairs instead of the lift"], "D",
     "ข้อ A, B, C ใช้คำว่า must (บังคับ) ส่วนการใช้บันไดใช้ encouraged (สนับสนุน ไม่บังคับ)", {"A": "บังคับ: must be set at 26°C", "B": "บังคับ: turned off during the lunch break", "C": "บังคับ: must be switched off"},
     "ข้อ NOT ข้อนี้ทุกตัวมีในบทความ ต้องดูระดับ: must (บังคับ) ต่างจาก encouraged (สนับสนุน) คำถามถามเฉพาะ required", "narrow"),
    ("S4", "word_in_context", 4, "In paragraph 2, the word \"followed\" is closest in meaning to", ["chased", "obeyed", "written", "announced"], "B",
     "check that the measures are followed = ตรวจว่ามีการปฏิบัติตามมาตรการ", {"A": "ไล่ตาม ความหมายที่คุ้นของ follow แต่ไม่เข้าประโยค", "C": "เขียน", "D": "ประกาศ"}, T_WORD, "narrow"),
    ("S2", "detail", 3, "What will the department that saves the most energy receive?", ["Extra budget", "A new air conditioner", "A certificate from the governor", "A day off"], "C",
     "will receive a certificate from the governor", {"A": "ไม่ได้พูดถึงงบเพิ่ม", "B": "ไม่ได้พูดถึงแอร์ใหม่", "D": "ไม่ได้พูดถึงวันหยุด"}, "scan หา receive แล้วอ่านประโยคนั้น", "strategy")])])

KP3 = kp("KP-003",
 [("function", "C1", 3, "A: Thank you for showing me around the office.\nB: ______", ["Never mind.", "Help yourself.", "My pleasure. Let me know if you need anything.", "Same to you."], "C",
   "ตอบคำขอบคุณ My pleasure", {"A": "ตอบคำขอโทษ", "B": "เชิญหยิบอาหาร", "D": "ตอบคำอวยพร"}, "Thank you → My pleasure / You're welcome", "solve"),
  ("function", "C4", 3, "A: Can I pay the fee by credit card?\nB: ______ We only accept cash.", ["I'm afraid not.", "Of course. Go ahead.", "Yes, you can pay.", "Here you are."], "A",
   "ประโยคหลังบอกว่ารับแต่เงินสด จึงไม่อนุญาต", {"B": "อนุญาต ขัดกับประโยคหลัง", "C": "อนุญาต ขัดกับประโยคหลัง", "D": "ใช้ตอนยื่นของให้"},
   "ประโยคหลังช่อง only accept cash → ไม่อนุญาต: I'm afraid not", "solve"),
  ("function", "C3", 4, "A: Could you speak more slowly, please?\nB: ______", ["Yes, I could speak.", "No, I'm speaking.", "I'm slow.", "Of course. Sorry about that."], "D",
   "Could you...please? เป็นการขอร้อง ตอบรับ Of course", {"A": "ตอบ could ตรงตัว", "B": "ทวนคำ speaking", "C": "ทวนคำ slow ความหมายผิด"},
   "Could you + please = ขอร้อง → Of course / Sure ตัดตัวที่ทวนคำ", "solve"),
  ("function", "C6", 4, "A: My mother is in hospital.\nB: ______ I hope she gets well soon.", ["Congratulations.", "I'm sorry to hear that.", "Never mind.", "That's a good idea."], "B",
   "ข่าวร้าย ตอบ I'm sorry to hear that", {"A": "ใช้กับข่าวดี", "C": "ใช้ตอบคำขอโทษ", "D": "ใช้ตอบคำแนะนำ"}, "ข่าวร้าย → I'm sorry to hear that · ข่าวดี → Congratulations", "solve"),
  ("function", "C6", 5, "A: Shall I send you the minutes by email?\nB: ______ I'd like to read them before Friday.", ["No, thanks. I don't need them.", "I sent them.", "Yes, please. That would be great.", "You're welcome."], "C",
   "Shall I...? เป็นการเสนอ ประโยคหลังบอกว่าอยากอ่าน จึงตอบรับ", {"A": "ปฏิเสธ ขัดกับประโยคหลัง", "B": "ทวนคำ send", "D": "ตอบคำขอบคุณ"},
   "Shall I...? = เสนอ → Yes, please / No, thanks ประโยคหลังช่องตัดสินว่ารับหรือไม่", "solve")],
 [("agreement_passive", "SV2", 3, "Neither the manager nor the assistants ______ aware of the change.", ["were", "was", "has", "is"], "A",
   "neither...nor ตามคำนามที่ใกล้ช่อง the assistants (พหูพจน์): were", {"B": "ผันตาม the manager", "C": "has ใช้กับ aware ไม่ได้", "D": "เอกพจน์"},
   "neither...nor → ดูคำที่ติดช่อง", "solve"),
  ("agreement_passive", "PV3", 3, "The application form can ______ from the website.", ["download", "downloading", "downloaded", "be downloaded"], "D",
   "แบบฟอร์มถูกดาวน์โหลด หลัง can ใช้ be + V3", {"A": "active แบบฟอร์มดาวน์โหลดเองไม่ได้", "B": "หลัง can ใช้ V-ing ไม่ได้", "C": "หลัง can ต้องมี be"},
   "can + ___ + ไม่มีกรรม → be + V3", "solve"),
  ("conditional_modal_relative", "IF2", 4, "If I ______ the answer, I would tell you.", ["know", "knew", "will know", "had known"], "B",
   "ประโยคหลักใช้ would + V1 จึงเป็น if แบบที่ 2: knew", {"A": "ใช้คู่กับ will", "C": "ห้ามใช้ will ในประโยค if", "D": "ใช้คู่กับ would have"},
   "อีกประโยคมี would + V1 → if + V2", "solve"),
  ("tense", "T4", 4, "She ______ in this department for five years, and she still enjoys her job.", ["worked", "works", "has worked", "is working"], "C",
   "for five years + still = ทำมาแล้วและยังทำอยู่ ใช้ present perfect", {"A": "จบแล้ว ขัดกับ still", "B": "ใช้กับ for + ระยะเวลาที่นับถึงตอนนี้ไม่ได้", "D": "ไม่ใช้กับ for five years"},
   "for + ระยะเวลา + ยังทำอยู่ (still) → has + V3", "solve"),
  ("conditional_modal_relative", "RC", 5, "This is the room ______ the interviews will take place.", ["where", "which", "who", "whose"], "A",
   "the room เป็นสถานที่ และหลังช่องเป็นประโยคครบ จึงใช้ where", {"B": "ประโยคหลังครบแล้ว ใช้ which ไม่ได้", "C": "ใช้กับคน", "D": "ตามด้วยคำนามที่เป็นของคำหน้า"},
   "สถานที่ + ประโยคครบ (the interviews will take place) → where", "solve")],
 [("vocabulary", "V2", 4, "The government will subsidize the cost of school lunches." + SYN.format(w="subsidize"), ["increase", "help pay for", "reduce the quality of", "check"], "B",
   "subsidize = อุดหนุน ช่วยออกค่าใช้จ่าย", {"A": "เพิ่ม", "C": "ลดคุณภาพ", "D": "ตรวจสอบ"}, "subsidize = รัฐช่วยจ่าย ศัพท์นโยบายที่ออกบ่อย", "meaning"),
  ("vocabulary", "V1", 4, "Please keep your receipt as proof of payment." + SYN.format(w="proof"), ["copy", "amount", "reason", "evidence"], "D",
   "proof of payment = หลักฐานการชำระเงิน", {"A": "สำเนา", "B": "จำนวนเงิน", "C": "เหตุผล"}, "proof = evidence (หลักฐาน)", "meaning"),
  ("vocabulary", "CX", 4, "The director's instructions were vague, so nobody knew what to do." + SYN.format(w="vague"), ["unclear", "strict", "long", "new"], "A",
   "so nobody knew what to do บอกว่าคำสั่งไม่ชัดเจน", {"B": "เข้มงวดยังรู้ว่าต้องทำอะไร", "C": "ยาวไม่ได้ทำให้ไม่รู้ว่าต้องทำอะไร", "D": "ใหม่"},
   "so + ผลลัพธ์ (ไม่มีใครรู้ว่าต้องทำอะไร) อธิบายคำนั้น → unclear", "narrow"),
  ("vocabulary", "V5", 3, "Residents are asked to ______ their rubbish into the correct bins.", ["make", "give", "sort", "bring"], "C",
   "sort rubbish = คัดแยกขยะ", {"A": "make ไม่ใช้กับ rubbish ในความหมายนี้", "B": "give ไม่ใช้กับ into the correct bins", "D": "bring ไม่บอกการแยก"},
   "into the correct bins (ลงถังที่ถูก) → sort (คัดแยก)", "meaning"),
  ("vocabulary", "V6", 5, "The number of tourists has declined since last year." + OPP.format(w="declined"), ["fallen", "increased", "stayed the same", "changed"], "B",
   "declined = ลดลง ตรงข้ามคือ increased", {"A": "ความหมายเหมือน", "C": "คงที่ ไม่ใช่ตรงข้าม", "D": "เปลี่ยนแปลง กว้างเกินไป"},
   "ข้อ OPPOSITE: ตัดคำความหมายเหมือน (fallen) แล้วหาทิศตรงข้าม (ลด ↔ เพิ่ม)", "narrow")],
 [("R1", "email", "", "To: Mr. Thanapon Srisuk\nFrom: Recruitment Unit, Provincial Tourism Office\nSubject: Written test\n\nDear Mr. Thanapon,\n\nWe are pleased to inform you that you have passed the first round of selection for the position of Tourism Officer. You are invited to take a written test on Monday, 9 March, at 9:00 a.m. at the Provincial Training Center, Room 302. The test will last two hours and will cover English, tourism laws and general knowledge of Thai tourism.\n\nPlease bring your national ID card and the test admission card attached to this email. Candidates who arrive more than 15 minutes late will not be allowed to enter the room. Mobile phones and other electronic devices must be left outside.\n\nThe results will be announced on our website on 20 March. Successful candidates will be invited to an interview.",
   [("S1", "main_idea_purpose", 3, "Why was the email sent?", ["To offer Mr. Thanapon a job", "To invite Mr. Thanapon to a written test", "To ask Mr. Thanapon to send his ID card", "To tell Mr. Thanapon the interview results"], "B",
     "ย่อหน้าแรก: You are invited to take a written test", {"A": "ยังเป็นแค่การสอบรอบสอง ไม่ใช่เสนองาน", "C": "ให้นำบัตรประชาชนไปวันสอบ ไม่ได้ให้ส่ง", "D": "สัมภาษณ์ยังไม่เกิด"}, T_PURP, "strategy"),
    ("S2", "detail", 3, "How long will the test take?", ["15 minutes", "One hour", "Three hours", "Two hours"], "D",
     "The test will last two hours", {"A": "15 นาทีคือเวลาสายที่ยังให้เข้าห้อง", "B": "ไม่มีในบทความ", "C": "ไม่มีในบทความ"}, "scan หา last (ระยะเวลา) ระวังตัวเลข 15 ที่เป็นเรื่องมาสาย", "strategy"),
    ("N2", "inference", 4, "What can be inferred about Mr. Thanapon?", ["He applied for a job with the tourism office.", "He has already had an interview.", "He works at the Training Center.", "He failed the first round."], "A",
     "เขาผ่านการคัดเลือกรอบแรกของตำแหน่งเจ้าหน้าที่ท่องเที่ยว แปลว่าเขาสมัครงานนี้",
     {"B": "สัมภาษณ์จะมีหลังประกาศผลสอบ", "C": "ศูนย์ฝึกอบรมเป็นแค่สถานที่สอบ", "D": "เขาผ่านรอบแรก"}, T_INF, "strategy"),
    ("N1", "not_true", 4, "What is NOT mentioned as a subject of the test?", ["English", "Tourism laws", "Computer skills", "General knowledge of Thai tourism"], "C",
     "วิชาที่สอบคือ English, tourism laws และ general knowledge of Thai tourism ไม่มีคอมพิวเตอร์",
     {"A": "มีในบทความ", "B": "มีในบทความ", "D": "มีในบทความ"}, T_NOT, "narrow"),
    ("S2", "detail", 4, "What will happen on 20 March?", ["The interview will take place.", "The results will be published online.", "The written test will be held.", "Admission cards will be sent."], "B",
     "The results will be announced on our website on 20 March", {"A": "สัมภาษณ์หลังประกาศผล ไม่ได้บอกวันที่", "C": "สอบวันที่ 9 มีนาคม", "D": "บัตรเข้าสอบแนบมากับอีเมลนี้แล้ว"},
     "scan หา 20 March แล้วเทียบคำ: announced on our website = published online", "strategy")]),
  ("R2", "notice", "", "FREE ENGLISH FOR MARKET VENDORS\n\nAs the number of foreign visitors to the night market continues to grow, Mueang Municipality will offer free English classes for market vendors. The course will focus on useful phrases for greeting customers, giving prices and explaining products. No previous knowledge of English is required.\n\nClasses will be held every Tuesday and Thursday from 3:00 to 4:30 p.m. for eight weeks, starting on 4 June, at the municipal meeting hall. This time was chosen so that vendors can attend before the market opens at 5:00 p.m.\n\nThe course is open to the first 40 people who register. To register, please visit the Community Development Section with a copy of your vendor license. Vendors who attend at least 12 of the 16 classes will receive a certificate.",
   [("N2", "inference", 4, "Why is the municipality offering the course?", ["Because vendors asked for it", "Because the market is closing", "Because the municipality needs new staff", "Because more foreign visitors are coming to the market"], "D",
     "ประโยคแรก: As the number of foreign visitors ... continues to grow = นักท่องเที่ยวต่างชาติมากขึ้น",
     {"A": "ไม่ได้บอกว่าพ่อค้าแม่ค้าขอ", "B": "ตลาดยังเปิด 5 โมงเย็น", "C": "ไม่ได้รับสมัครพนักงาน"}, "คำถาม Why → ดูประโยคแรก As + เหตุผล", "strategy"),
    ("S2", "detail", 4, "Why are the classes held in the afternoon?", ["So vendors can attend before the market opens", "Because the hall is free only then", "Because the teacher works in the morning", "So tourists can join"], "A",
     "This time was chosen so that vendors can attend before the market opens at 5:00 p.m.",
     {"B": "ไม่ได้พูดถึงห้องว่าง", "C": "ไม่ได้พูดถึงครู", "D": "คอร์สสำหรับพ่อค้าแม่ค้า ไม่ใช่นักท่องเที่ยว"}, "scan หา so that (เพื่อที่จะ) คำตอบอยู่หลัง so that", "strategy"),
    ("S4", "word_in_context", 4, "In paragraph 1, the word \"required\" is closest in meaning to", ["allowed", "taught", "needed", "tested"], "C",
     "No previous knowledge of English is required = ไม่จำเป็นต้องมีพื้นภาษาอังกฤษมาก่อน", {"A": "อนุญาต", "B": "สอน", "D": "ทดสอบ"}, T_WORD, "meaning"),
    ("S2", "detail", 3, "How many classes must a vendor attend to get a certificate?", ["8", "16", "40", "12"], "D",
     "attend at least 12 of the 16 classes", {"A": "8 คือจำนวนสัปดาห์", "B": "16 คือจำนวนคาบทั้งหมด", "C": "40 คือจำนวนที่รับ"}, "scan หา certificate ระวังตัวเลขอื่น (8 สัปดาห์, 16 คาบ, 40 คน)", "strategy"),
    ("N1", "not_true", 5, "What is NOT mentioned about the course?", ["When it starts", "Where it is held", "The teacher's name", "How many people can join"], "C",
     "ประกาศบอกวันเริ่ม (4 June), สถานที่ (municipal meeting hall), จำนวนคน (40) แต่ไม่ได้บอกชื่อครู", {"A": "มีในบทความ", "B": "มีในบทความ", "D": "มีในบทความ"}, T_NOT, "narrow")])])


def write_lesson(lesson, rules, prac, mini, mini_mode, groups):
    d = LES / lesson
    dump(d / "rules.json", rules)
    k = "sets" if groups else "items"
    pm = "practice: untimed; read the passage, answer, then check" if groups else "practice: untimed, instant feedback, adaptive order (start level 3, +1 after 2 right, -1 after a wrong)"
    dump(d / "practice.json", {"set_id": f"GOV-{lesson}-P", "lesson": lesson, "version": 1, "created": "2026-11-27", "mode": pm, **({"part": 7} if groups else {}), k: prac})
    dump(d / "minitest.json", {"set_id": f"GOV-{lesson}-M", "lesson": lesson, "version": 1, "created": "2026-11-27", "mode": mini_mode, **({"part": 7} if groups else {}), k: mini})


keys("G10 practice", [q for s in G10_PRAC for q in s["items"]])
keys("G10 mini", [q for s in G10_MINI for q in s["items"]])
write_lesson("G10", G10_RULES, G10_PRAC, G10_MINI, "timed: 2 passages, 8 items, 9 min 0 s total (about 1 min per item); pass 6/8", True)

# G11 rules: strategy rules + the earlier rules its review items use (so "กฎที่ใช้" shows text)
g11_rules = {
    "ST1": "ลำดับทำข้อ: บทสนทนา → ไวยากรณ์ → คำศัพท์ → การอ่าน (หมวดที่ตอบเร็วก่อน)",
    "ST2": "งบเวลา: 15 ข้อแรกประมาณ 12 นาที (ข้อละไม่เกิน 45 วินาที) การอ่าน 10 ข้อประมาณ 18 นาที",
    "ST3": "ห้ามเว้นว่าง: ข้อผิดไม่หักคะแนน ข้อที่ไม่รู้ให้ตัดตัวเลือกแล้วเดา",
    "ST4": "ข้อที่คิดเกิน 1 นาทีให้เดาและทำเครื่องหมายไว้ กลับมาดูถ้าเหลือเวลา",
    "ST5": "ก.พ. ท้องถิ่น ครูผู้ช่วย: รูปแบบใกล้กัน แต่จำนวนข้อ เวลา และเกณฑ์ต้องเช็กจากประกาศของปีนั้น",
}
for it in G11_P + G11_M:
    if it["rule"] not in g11_rules:
        for f in sorted(LES.glob("G*/rules.json")):
            r = json.loads(f.read_text(encoding="utf-8"))
            if it["rule"] in r:
                g11_rules[it["rule"]] = r[it["rule"]] + f" (ทวนที่ {f.parent.name})"
                break
missing = {it["rule"] for it in G11_P + G11_M} - set(g11_rules)
assert not missing, missing
keys("G11 practice", G11_P)
keys("G11 mini", G11_M)
write_lesson("G11", g11_rules, G11_P, G11_M, "timed: 10 items, 7 min 30 s total (45 s per item, the ก.พ. pace); pass 7/10", False)

dump(ROOT / "items" / "gov" / "KP-002.json", KP2)
dump(ROOT / "items" / "gov" / "KP-003.json", KP3)
