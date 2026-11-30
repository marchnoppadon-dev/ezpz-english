"""Free A-Level English short test UA-002 (30 items, 35 min) -> items/uni/UA-002.json. Usage: python -X utf8 <this> <repo root>"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = sys.argv[1]
CEFR = {2: "A2", 3: "A2", 4: "B1", 5: "B1", 6: "B2"}
S, N, M = "solve", "narrow", "meaning"


def it(n, sec, qtype, lvl, key, opts, why, notes, trick, tl, kind="q", text=None):
    assert set(notes) == set("ABCD") - {key} and len(set(opts)) == 4, n
    d = {"item_id": f"UA-002-{n:02d}", "n": n, "section": sec, "question_type": qtype, "difficulty_level": lvl, "cefr": CEFR[lvl],
         "domain": "student_life", "options": dict(zip("ABCD", opts)), "key": key, "rationale_th": why, "distractor_notes_th": notes,
         "trick_th": trick, "trick_level": tl, "status": "draft", "pool": "free_alevel"}
    if kind == "blank":
        d["blank"] = n
    else:
        d["question"] = text
    return d


def st(gid, sec, ptype, body, items, title="", graphic=None):
    for i in items:
        if "blank" in i:
            assert f"[{i['n']}]" in body, i["n"]
    g = {"group_id": f"UA-002-{gid}", "section": sec, "passages": [{"passage_type": ptype, "title": title, "body": body}], "items": items}
    if graphic:
        g["graphic"] = graphic
    return g


B = "blank"
SETS = [
 st("SC1", "ls", "dialogue", "Nina: Hi, Ploy! Are you going to the career fair tomorrow?\nPloy: [1] I have a group presentation in the morning.\nNina: That's too bad. Some big companies will be there.\nPloy: [2] What time does it finish?\nNina: At four. [3]\nPloy: Great. Then I'll go after my presentation.", [
  it(1, "ls", "conversation_fill", 3, "A", ["I'd love to, but I can't go early.", "Yes, I went yesterday.", "No, I don't like careers.", "It's on the second floor."], "อยากไปแต่ไปช่วงเช้าไม่ได้ เพราะมีพรีเซนต์ตอนเช้า",
     {"B": "งานคือพรุ่งนี้", "C": "ขัดกับที่สุดท้ายจะไป", "D": "ไม่ได้ตอบคำถาม"}, "อ่านประโยคหลังช่อง (presentation in the morning) แล้วเลือกคำตอบที่โยงกัน", N, B),
  it(2, "ls", "conversation_fill", 3, "B", ["I don't know them.", "I know. Maybe I can go later.", "They finished it already.", "I work for a big company."], "รู้ว่ามีบริษัทใหญ่ อาจไปทีหลัง แล้วถามเวลาปิด",
     {"A": "ไม่โยงกับคำถามต่อไป", "C": "ผิดเหตุการณ์", "D": "ไม่เกี่ยว"}, "ประโยคหลังช่องถาม What time does it finish? → ต้องเป็นแผนจะไปทีหลัง", N, B),
  it(3, "ls", "conversation_fill", 4, "C", ["It started at nine this morning.", "The fair was cancelled because of the rain.", "So you'll still have time in the afternoon.", "Four people from our class are going."], "ปิดสี่โมง จึงยังมีเวลาช่วงบ่าย และ Ploy ตอบว่าจะไปหลังพรีเซนต์",
     {"A": "ไม่ได้ช่วยตอบ", "B": "ขัดกับ Great", "D": "เล่นคำ four"}, "ประโยคถัดไป (Great. Then I'll go...) ยืนยันว่ายังมีเวลา", N, B)]),
 st("SC2", "ls", "dialogue", "Clerk: Good afternoon. How can I help you?\nBen: I bought these headphones here last week, but the left side doesn't work.\nClerk: [4]\nBen: Yes, here it is.\nClerk: Thank you. [5]\nBen: An exchange, please. I really like this model.\nClerk: [6] I'll get a new pair from the back.", [
  it(4, "ls", "conversation_fill", 2, "D", ["What color do you want?", "How much were they?", "Do you like music?", "Do you have the receipt?"], "Ben ตอบ Yes, here it is = ยื่นใบเสร็จ",
     {"A": "ตอบ Yes ไม่ได้", "B": "ตอบ Yes ไม่ได้", "C": "ไม่เกี่ยวกับการคืนของ"}, "ดูคำตอบถัดไป: Yes, here it is → ขอสิ่งของ (receipt)", S, B),
  it(5, "ls", "conversation_fill", 3, "A", ["Would you like a refund or an exchange?", "Where did you buy them, in this shop?", "Can I try them on before you decide?", "When will you come back to the shop?"], "Ben ตอบ An exchange → คำถามให้เลือกคืนเงินหรือเปลี่ยน",
     {"B": "รู้แล้วว่าซื้อที่นี่", "C": "พนักงานไม่ลองหูฟัง", "D": "ไม่ตรงกับคำตอบ"}, "คำตอบถัดไปเป็นตัวเลือก → คำถาม A or B", S, B),
  it(6, "ls", "conversation_fill", 2, "B", ["Sorry, we don't sell headphones.", "No problem.", "I'm afraid it's broken.", "Yes, you can borrow them."], "ตอบรับการเปลี่ยน แล้วไปหยิบคู่ใหม่",
     {"A": "ขัดกับการไปหยิบคู่ใหม่", "C": "ไม่เข้ากับบริบท", "D": "ไม่ใช่การยืม"}, "ประโยคหลังช่อง (I'll get a new pair) → ตอบรับ", S, B)]),
 st("AD1", "ra", "advertisement", "GREEN CUP CAFÉ – STUDY CORNER\n\nNeed a quiet place to study? Our new Study Corner on the second floor is open to students every day from 8 a.m. to 10 p.m.\n• Free Wi-Fi and power outlets at every table\n• Buy any drink and stay as long as you like\n• Students with a valid ID get 10% off all drinks after 6 p.m.\n\nPlease keep phone calls to the balcony area. Group study rooms can be booked online for up to four people.", [
  it(7, "ra", "main_idea", 2, "A", ["A study space in a café", "A new phone shop", "A job for students", "A university library"], "Study Corner ในคาเฟ่", {"B": "โทรศัพท์เป็นกฎ", "C": "ไม่ได้รับสมัครงาน", "D": "เป็นคาเฟ่ ไม่ใช่ห้องสมุด"}, "หัวข้อโฆษณา = ชื่อ + ประโยคแรก", S, text="What is the advertisement mainly about?"),
  it(8, "ra", "detail", 3, "B", ["Show a student ID", "Buy a drink", "Book a table online", "Arrive before 8 a.m."], "Buy any drink and stay as long as you like", {"A": "บัตรใช้รับส่วนลด", "C": "จองเฉพาะห้องกลุ่ม", "D": "เปิด 8 โมง"}, "หาเงื่อนไขในรายการ •", S, text="What must customers do to stay in the Study Corner?"),
  it(9, "ra", "detail", 3, "C", ["In the study rooms", "At the counter", "On the balcony", "On the first floor"], "keep phone calls to the balcony area", {"A": "ไม่ได้กล่าวถึง", "B": "ไม่ได้กล่าวถึง", "D": "Study Corner อยู่ชั้น 2"}, "phone calls → scan หาคำนี้", S, text="Where should customers make phone calls?"),
  it(10, "ra", "detail", 4, "D", ["Anyone after 8 a.m.", "Groups of four", "Customers who book online", "Students with ID in the evening"], "Students with a valid ID get 10% off after 6 p.m. (ตอนเย็น)", {"A": "เวลาเปิด", "B": "ขนาดห้องกลุ่ม", "C": "ไม่ได้ส่วนลด"}, "after 6 p.m. = in the evening (paraphrase)", M, text="Who can get a discount?")]),
 st("RV1", "ra", "review", "★★★☆☆ Review of \"Ocean Days\" (film) by Mint_K\n\nI had high hopes for \"Ocean Days\" because the trailer looked amazing, and the underwater scenes really are beautiful. Unfortunately, the story is slow. The first hour is mostly the main character walking on the beach and thinking. The ending, however, is surprising and moving, and the music is excellent throughout. I would recommend it to people who love nature films, but if you want action, choose something else.", [
  it(11, "ra", "detail", 3, "B", ["The ticket price", "The underwater scenes", "The first hour", "The action"], "underwater scenes really are beautiful", {"A": "ไม่ได้กล่าวถึง", "C": "ช้า (ข้อเสีย)", "D": "ไม่มีแอ็กชัน"}, "สิ่งที่ชอบ = คำบวก (beautiful, excellent)", S, text="What did the reviewer like about the film?"),
  it(12, "ra", "detail", 3, "A", ["The story is slow", "The music is too loud", "The ending is boring", "The film is too short"], "Unfortunately, the story is slow", {"B": "ดนตรีดีเยี่ยม", "C": "ตอนจบน่าประทับใจ", "D": "ไม่ได้กล่าวถึง"}, "problem → ประโยคหลัง Unfortunately", S, text="What problem does the reviewer mention?"),
  it(13, "ra", "vocabulary", 4, "C", ["changing places", "traveling", "emotionally touching", "fast"], "moving ending = ตอนจบที่ซึ้ง", {"A": "ความหมายย้ายที่", "B": "ความหมายเดินทาง", "D": "ไม่เกี่ยว"}, "moving + ending / story = touching", M, text="The word \"moving\" in the review is closest in meaning to"),
  it(14, "ra", "inference", 4, "D", ["Fans of action films", "Young children", "Students of music", "People who enjoy nature"], "recommend it to people who love nature films", {"A": "บอกให้เลือกเรื่องอื่น", "B": "ไม่ได้กล่าวถึง", "C": "ไม่ได้กล่าวถึง"}, "recommend → ประโยคสุดท้าย", S, text="Who would the reviewer most likely recommend the film to?")]),
 st("GR1", "rg", "text", "A survey asked 1,000 university students how they usually get to campus. The results for this year and five years ago are shown below.", [
  it(15, "rg", "graphic_detail", 2, "A", ["Bus", "Motorcycle", "Electric scooter", "Car"], "This year: Bus 28% สูงสุด", {"B": "25", "C": "20", "D": "15"}, "most → ค่ามากสุดในคอลัมน์ที่ถาม (This year)", S, text="Which type of transport was used most this year?"),
  it(16, "rg", "graphic_detail", 3, "D", ["Bicycle", "Car", "Bus", "Electric scooter"], "5 ปีก่อน 0% ปีนี้ 20%", {"A": "มีมาก่อน (10)", "B": "มีมาก่อน (20)", "C": "มีมาก่อน (40)"}, "new → ค่าเดิมเป็น 0", S, text="Which type of transport is new compared with five years ago?"),
  it(17, "rg", "graphic_calculation", 4, "B", ["8", "12", "28", "40"], "40 − 28 = 12", {"A": "คิดผิด", "C": "ค่าปีนี้", "D": "ค่าเดิม"}, "fall by → ลบค่าเก่า − ค่าใหม่", N, text="By how many percentage points did bus use fall?"),
  it(18, "rg", "graphic_inference", 5, "C", ["More students drive cars now.", "Motorcycles are now the most popular.", "Bicycle use increased slightly.", "Scooters replaced all buses."], "จักรยาน 10 → 12 = เพิ่มเล็กน้อย",
     {"A": "รถยนต์ลดลง 20 → 15", "B": "รถเมล์ยังมากสุด", "D": "รถเมล์ยังเหลือ 28%"}, "supported by the table → ตรวจทุกตัวกับตัวเลข ระวังคำว่า all / most", N, text="Which statement is supported by the table?")],
  graphic={"type": "table", "title": "How Students Travel to Campus (%)", "columns": ["Transport", "5 years ago", "This year"],
           "rows": [["Bus", "40", "28"], ["Motorcycle", "30", "25"], ["Bicycle", "10", "12"], ["Electric scooter", "0", "20"], ["Car", "20", "15"]]}),
 st("LA1", "rl", "article", "[1] Parents often complain that teenagers stay up late and then cannot get out of bed in the morning. Many assume this is simply a sign of laziness or too much time on smartphones. However, scientists say the real reason is mostly biological.\n\n[2] During the teenage years, the body releases melatonin, the hormone that makes us feel sleepy, about two hours later than it does in children or adults. As a result, most teenagers do not feel tired until around 11 p.m., even if they try to sleep earlier. At the same time, they still need eight to ten hours of sleep each night to stay healthy.\n\n[3] This creates a problem when schools start early. A student who falls asleep at 11 p.m. and wakes up at 6 a.m. gets only seven hours of sleep. Over a week, the missing hours add up, and tired students find it harder to concentrate, remember lessons, and control their emotions.\n\n[4] Some schools have tried starting classes later. In one study in the United States, students at schools that moved their start time from 7:30 to 8:30 a.m. slept about 34 minutes longer each night, and their grades and attendance improved. Of course, screens still matter: experts recommend turning off phones an hour before bed. But the evidence suggests that adults should stop blaming teenagers and start adjusting the timetable.", [
  it(19, "rl", "main_idea_purpose", 4, "A", ["Teenagers' late sleep is mainly caused by their biology.", "Smartphones are the main cause of teenage tiredness.", "Schools in the US start later than others.", "Melatonin is harmful to teenagers."], "ย่อหน้าแรกบอกว่าสาเหตุหลักคือชีววิทยา ทั้งบทอธิบายเรื่องนี้",
     {"B": "บทความแย้งความเชื่อนี้", "C": "เป็นแค่ตัวอย่าง", "D": "ไม่ได้บอกว่าเป็นอันตราย"}, "main idea → ประโยคหลัง However ในย่อหน้าแรก + ย่อหน้าสุดท้าย", N, text="What is the main idea of the article?"),
  it(20, "rl", "detail", 3, "B", ["Around 9 p.m.", "Around 11 p.m.", "Two hours after school", "At 6 a.m."], "do not feel tired until around 11 p.m.", {"A": "ไม่ได้กล่าวถึง", "C": "เล่นคำ two hours", "D": "เวลาตื่น"}, "ข้อที่ระบุย่อหน้า → อ่านเฉพาะย่อหน้านั้น", S, text="According to paragraph 2, when do most teenagers start to feel tired?"),
  it(21, "rl", "detail", 4, "C", ["Students used phones less.", "Teachers worked fewer hours.", "Students slept longer and did better.", "Classes became shorter."], "slept about 34 minutes longer + grades and attendance improved",
     {"A": "คำแนะนำเรื่องโทรศัพท์ไม่ใช่ผลการศึกษา", "B": "ไม่ได้กล่าวถึง", "D": "ไม่ได้กล่าวถึง"}, "did better = grades improved (paraphrase)", M, text="What happened at the schools that started at 8:30 a.m.?"),
  it(22, "rl", "attitude", 5, "D", ["The writer agrees with it.", "The writer is unsure.", "The writer finds it funny.", "The writer thinks it is mostly unfair."], "adults should stop blaming teenagers = มองว่าไม่ยุติธรรม",
     {"A": "ขัดกับประโยคสุดท้าย", "B": "ผู้เขียนสรุปชัด", "C": "ไม่มีน้ำเสียงขบขัน"}, "ทัศนคติผู้เขียน → ประโยคสุดท้ายของบท (should stop...)", N, text="What is the writer's attitude toward blaming teenagers for sleeping late?")],
  title="Why Some Teenagers Can't Wake Up"),
 st("TC1", "wt", "article", "Floating markets were once the main places where people in central Thailand [23] goods. Before roads were built, farmers [24] fruit and vegetables along the canals in small wooden boats. Today, most people shop in supermarkets, [25] some floating markets have become popular with tourists. Visitors enjoy eating noodles [26] directly on the boats. However, some local people worry that the markets now exist [27] for tourists than for the community.", [
  it(23, "wt", "text_completion", 3, "A", ["bought and sold", "buys and sells", "were bought", "buying"], "were once = อดีต + คนซื้อขายเอง → bought and sold", {"B": "ปัจจุบัน", "C": "passive ความหมายผิด", "D": "ไม่ใช่กริยาแท้"}, "were once → อดีต", S, B),
  it(24, "wt", "text_completion", 3, "B", ["transport", "transported", "are transported", "transporting"], "Before roads were built = อดีต ชาวนาขนส่งเอง", {"A": "ปัจจุบัน", "C": "passive และปัจจุบัน", "D": "ไม่ใช่กริยาแท้"}, "Before ... were built → V2", S, B),
  it(25, "wt", "text_completion", 4, "C", ["because", "so", "but", "unless"], "คนส่วนใหญ่ไปซูเปอร์ แต่ตลาดน้ำบางแห่งนิยมในหมู่นักท่องเที่ยว", {"A": "ไม่ใช่เหตุผล", "B": "ไม่ใช่ผลลัพธ์", "D": "ถ้าไม่"}, "สองประโยคขัดกัน → but", S, B),
  it(26, "wt", "text_completion", 4, "D", ["cooking", "cooks", "to cook", "cooked"], "บะหมี่ถูกทำ → V3 ขยายคำนาม", {"A": "บะหมี่ทำอาหารเองไม่ได้", "B": "กริยาแท้ซ้อน", "C": "ความหมายผิด"}, "คำนาม + ___ (ถูกกระทำ) → V3", N, B),
  it(27, "wt", "text_completion", 5, "A", ["more", "most", "much", "many"], "มี than ตามหลัง → ขั้นกว่า more", {"B": "ขั้นสุดใช้กับ than ไม่ได้", "C": "ไม่ใช่ขั้นกว่า", "D": "ไม่ใช่ขั้นกว่า"}, "than → more / -er", S, B)]),
 st("PO1", "wp", "paragraph", "(1) Then, add the noodles and cook for three minutes.\n(2) Making instant noodles healthier is easy.\n(3) Finally, add an egg and some vegetables before serving.\n(4) First, boil 500 ml of water in a pot.", [
  it(28, "wp", "paragraph_organisation", 3, "B", ["4-2-1-3", "2-4-1-3", "2-1-4-3", "2-4-3-1"], "(2) หัวข้อ → (4) First → (1) Then → (3) Finally", {"A": "หัวข้อต้องมาก่อน", "C": "Then มาก่อน First ไม่ได้", "D": "Finally ต้องอยู่ท้าย"}, "หาประโยคหัวข้อ แล้วเรียงตาม First / Then / Finally", S, text="Which is the most logical order of the sentences?")]),
 st("PO2", "wp", "paragraph", "(1) As a result, the club now has over 200 members.\n(2) Our school's photography club started with only five students in 2020.\n(3) The next year, members began posting their photos online.\n(4) Their pictures became popular, and many new students wanted to join.", [
  it(29, "wp", "paragraph_organisation", 4, "C", ["2-4-3-1", "3-2-4-1", "2-3-4-1", "2-3-1-4"], "(2) เริ่มต้น 2020 → (3) ปีถัดมา → (4) รูปดัง → (1) ผลลัพธ์", {"A": "Their pictures ต้องมาหลังการโพสต์", "B": "The next year ต้องมีปีก่อนหน้า", "D": "As a result ต้องอยู่ท้าย"}, "ลำดับเวลา + As a result อยู่ท้าย", N, text="Which is the most logical order of the sentences?")]),
 st("PO3", "wp", "paragraph", "(1) However, it is also important to rest between study sessions.\n(2) Many students study for hours without a break before exams.\n(3) This is because the brain needs time to store new information.\n(4) They believe more time always means better results.", [
  it(30, "wp", "paragraph_organisation", 5, "D", ["2-1-4-3", "2-4-3-1", "4-2-1-3", "2-4-1-3"], "(2) ปัญหา → (4) They = students → (1) However แย้ง → (3) This is because อธิบายเหตุผลของ (1)",
     {"A": "However ต้องตามหลังความเชื่อที่ถูกแย้ง", "B": "This is because ต้องอธิบายประโยคก่อนหน้า (1)", "C": "They ต้องมีคำนามก่อนหน้า"}, "ตามคำอ้างอิง (They, This) และคำเชื่อม (However)", N, text="Which is the most logical order of the sentences?")]),
]
META = {"title": "A-Level ภาษาอังกฤษ แบบสั้น",
        "bar": "A-Level แบบสั้น 30 ข้อ 35 นาที · แนะนำ: ฟัง-พูด 5 · อ่าน 22 · เขียน 8 นาที",
        "note": "ข้อสอบชุดนี้ EZPZ แต่งขึ้นใหม่ตามโครงสร้าง A-Level ภาษาอังกฤษ (ฟัง-พูด อ่าน เขียน สัดส่วนประมาณ 1 ใน 3 ของข้อสอบจริง) ส่วนฟัง-พูดเป็นบทสนทนาแบบอ่าน ไม่ใช่ข้อสอบจริงและไม่ได้มาจาก ทปอ. คะแนนที่ได้เป็นค่าประมาณ",
        "error_note": "ข้อสอบ 30 ข้อคลาดเคลื่อนได้ประมาณ ±8 คะแนน และข้อสอบจริงมี 80 ข้อ ใช้ดูระดับคร่าว ๆ ไม่ใช่การทำนายคะแนนจริง",
        "scale": 100, "national_mean": 42.42, "mean_year": "2569",
        "top_advice": "คะแนนระดับนี้แข่งคณะที่ใช้ A-Level อังกฤษสูงได้ ฝึก Mock เต็ม 80 ข้อ (U16) เพื่อรักษาความเร็วกับบทความยาว",
        "quick_win": "บทสนทนาและการเติมข้อความ (สำนวนและโครงสร้าง)",
        "low_advice": "เริ่มจากส่วนที่ตอบได้ด้วยโครงสร้าง: บทสนทนา (U14) และเติมข้อความ (U09) ก่อนฝึกบทความยาว (U13)",
        "lessons": {"ls": "U14", "ra": "U11", "rg": "U12", "rl": "U13", "wt": "U09", "wp": "U10"},
        "goal": "สอบเข้ามหาวิทยาลัย (TGAT / A-Level)", "src": "alevel"}

if __name__ == "__main__":
    allit = [i for g in SETS for i in g["items"]]
    assert [i["n"] for i in allit] == list(range(1, 31))
    print("UA-002", len(allit), dict(sorted(Counter(i["key"] for i in allit).items())), Counter(i["section"] for i in allit))
    s = {"set_id": "UA-002", "exam": "tcas_a_level_82_english_style", "version": 1, "created": "2026-11-27",
         "note": "EZPZ original free 30-item short test in the A-Level 82 English format (about 1/3 of the blueprint). Page route #alevel. Not an official TCAS paper.",
         "minutes": 35, "pass_items": None,
         "sections": [["ls", "ฟัง-พูด"], ["ra", "อ่าน: โฆษณา รีวิว"], ["rg", "อ่าน: ตาราง"], ["rl", "อ่าน: บทความยาว"], ["wt", "เขียน: เติมข้อความ"], ["wp", "เขียน: เรียงประโยค"]],
         "meta": META, "items": [], "sets": SETS}
    (Path(ROOT) / "items" / "uni" / "UA-002.json").write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
