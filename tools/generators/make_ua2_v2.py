"""items/uni/UA-002.json v2: free A-Level English short test (30 items, 35 min, page route #alevel), recalibrated 2026-12-01
to the real exam (owner decision 1 Dec 2026). Same set_id, item ids, sections and group layout as v1
(ls 6 · ra 8 · rg 4 · rl 4 · wt 5 · wp 3), but harder: CEFR mix A2 2 / B1 10 / B2 15 / C1 3 (average level ~5.7),
long article ~500 words (blueprint 500-600), phrase-level text completion, cohesion-based paragraph ordering.
All new passages and items (none reused from v1, UA-001 or UA-003).
Usage: python -X utf8 tools/generators/make_ua2_v2.py [repo root]"""
import json
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2]
L = "ABCD"
CEFR = {3: "A2", 4: "B1", 5: "B1", 6: "B2", 7: "B2", 8: "C1", 9: "C1"}
S, N, M, ST = "solve", "narrow", "meaning", "strategy"
P = "UA-002"
KEYS = list("A" * 8 + "B" * 8 + "C" * 7 + "D" * 7)
random.Random(2002).shuffle(KEYS)  # balanced, fixed order -> reproducible
ORDER_Q = "Which is the most logical order of the sentences?"


def item(n, section, qtype, lvl, text, correct, wrongs, why, wnotes, trick, tlevel, kind):
    key = KEYS[n - 1]
    assert len(wrongs) == 3 and len(wnotes) == 3, n
    opts, notes, w = [], {}, 0
    for letter in L:
        if letter == key:
            opts.append(correct)
        else:
            opts.append(wrongs[w]); notes[letter] = wnotes[w]; w += 1
    assert len({o.strip().lower() for o in opts}) == 4, n
    kl, mo = len(correct), max(len(x) for x in wrongs)
    assert not (kl > 25 and kl > 1.6 * mo), (n, "LONG")
    d = {"item_id": f"{P}-{n:02d}", "n": n, "section": section, "question_type": qtype, "difficulty_level": lvl, "cefr": CEFR[lvl],
         "domain": "student_life", "options": dict(zip(L, opts)), "key": key, "rationale_th": why, "distractor_notes_th": notes,
         "trick_th": trick, "trick_level": tlevel, "status": "draft", "pool": "free_alevel"}
    d["blank" if kind == "blank" else "question"] = text
    return d


sets, counter = [], [0]


def add_set(gid, section, ptype, body, rows, kind, qtype, graphic=None, title=""):
    its = []
    for r in rows:
        counter[0] += 1
        n = counter[0]
        lvl, text, c, w, why, wn, tr, tl = r[:8]
        qt = r[8] if len(r) > 8 else qtype
        if kind == "blank":
            assert text == n and f"[{n}]" in body, (gid, n)
        its.append(item(n, section, qt, lvl, text, c, w, why, wn, tr, tl, kind))
    g = {"group_id": f"{P}-{gid}", "section": section, "passages": [{"passage_type": ptype, "title": title, "body": body}], "items": its}
    if graphic:
        g["graphic"] = graphic
    sets.append(g)
    print("  ", gid, section, len(body.split()), "words,", len(its), "items")


TA = "ประโยคหลังช่องตัดสินคำตอบ"
TQ = "ช่องอยู่ก่อนคำตอบ → ดูคำตอบของอีกฝ่ายแล้วย้อนหาคำถาม"

# ============================================================ ฟัง-พูด (1-6)
SC1 = ("Arm: Have you seen this month's electricity bill? It's almost double what we paid in October.\n"
       "Bank: [1] I've been running the air conditioner all night because of the heat.\n"
       "Arm: I figured. I'm not blaming you, but I think we should split it differently from now on.\n"
       "Bank: [2] Why don't we check the meter each week, and I'll cover whatever is above our usual amount?\n"
       "Arm: That sounds more than fair. [3]\n"
       "Bank: Deal. I'll set the timer so it switches off at three.")
add_set("SC1", "ls", "dialogue", SC1, [
 (4, 1, "Sorry, that's probably down to me.", ["Yes, I paid it at the shop yesterday.", "Don't worry, the landlord covers it.", "No, I've been away all month."],
  "แบงก์อธิบายต่อทันทีว่าเปิดแอร์ทั้งคืน แปลว่ากำลังยอมรับว่าค่าไฟที่สูงเป็นเพราะตัวเอง (down to me = เป็นเพราะฉัน)",
  ["ประโยคหลังเป็นเหตุผลว่าทำไมค่าไฟแพง ไม่ใช่เรื่องจ่ายบิลแล้ว", "ถ้าเจ้าของห้องจ่าย ทั้งคู่คงไม่ต้องคุยกันเรื่องแบ่งค่าไฟ", "ขัดกับที่บอกว่าเปิดแอร์ทุกคืน"], TA, N),
 (6, 2, "That's only fair, since I'm the one using it.", ["Why should I? We agreed to share everything.", "You're right, so you should pay the extra.", "Let's just stop paying the bill altogether."],
  "อาร์มเสนอให้แบ่งใหม่ แบงก์ยอมรับว่าสมควร เพราะตัวเองใช้ไฟมาก แล้วเสนอวิธีจ่ายส่วนเกินเอง ซึ่งไปทางเดียวกัน",
  ["ปฏิเสธ แต่ประโยคถัดมาแบงก์กลับเสนอจะจ่ายส่วนเกินเอง ขัดกัน", "กลับด้าน คนที่เปิดแอร์คือแบงก์ ไม่ใช่อาร์ม", "ไม่สมเหตุสมผล และไม่ต่อกับข้อเสนอให้เช็กมิเตอร์ทุกสัปดาห์"],
  "ดูทั้งประโยคก่อนและหลังช่อง คำตอบต้องสอดคล้องกับข้อเสนอที่ผู้พูดคนเดิมพูดต่อ", N),
 (6, 3, "Could you also avoid leaving it on all night?", ["So I'll pay more than you from now on.", "Did you remember to set the timer last night?", "I'd rather we kept splitting it in half."],
  "แบงก์ตอบ Deal (ตกลง) แล้วบอกว่าจะตั้งเวลาปิดแอร์ แปลว่าอาร์มเพิ่งขอร้องเรื่องการเปิดแอร์ทั้งคืน",
  ["ขัดกับข้อตกลงที่แบงก์จะจ่ายส่วนเกิน (อาร์มไม่ได้ใช้ไฟเพิ่ม)", "เป็นคำถามเรื่องอดีต คำว่า Deal ใช้ตอบข้อเสนอ ไม่ใช่ตอบคำถามแบบนี้", "ขัดกับที่อาร์มเพิ่งบอกว่าข้อเสนอนั้น more than fair"],
  "Deal / Sure / Fine ตามหลังช่อง → ช่องต้องเป็นคำขอหรือข้อเสนอ แล้วดูว่าประโยคต่อไปตอบรับเรื่องอะไร", N),
], "dialogue", "conversation_fill")

SC2 = ("Staff: Student Centre, Dao speaking.\n"
       "Jay: Hi. Our band has booked Music Room 1 for six tomorrow evening, but there won't be enough space for all of us. [4]\n"
       "Staff: Let me see... Room 3 is bigger, and it's free at that time.\n"
       "Jay: Great. [5]\n"
       "Staff: It's 200 baht an hour, but students get half price before five.\n"
       "Jay: [6] We'll keep it at six, then. Most of us have classes until half past five.\n"
       "Staff: No problem. I'll move your booking to Room 3.")
add_set("SC2", "ls", "dialogue", SC2, [
 (3, 4, "Do you have a larger room?", ["What time do you close?", "Can I cancel the booking?", "Where can I buy a guitar?"],
  "เจย์บอกว่าห้องไม่พอ แล้วพนักงานตอบว่าห้อง 3 ใหญ่กว่าและว่าง จึงต้องเป็นคำถามขอห้องที่ใหญ่กว่า",
  ["พนักงานไม่ได้ตอบเรื่องเวลาปิด", "เจย์ยังอยากซ้อม และพนักงานเสนอห้องใหม่ ไม่ได้ยกเลิก", "ไม่เกี่ยวกับการจองห้อง"], TQ, S),
 (5, 5, "Does Room 3 cost more?", ["Is Room 3 on the same floor?", "Can we bring our own drums?", "How long has Room 3 been open?"],
  "พนักงานตอบเป็นราคา (200 บาทต่อชั่วโมง) คำถามจึงต้องถามเรื่องค่าห้อง",
  ["คำตอบไม่ได้บอกตำแหน่งห้อง", "คำตอบไม่ได้พูดเรื่องอุปกรณ์", "คำตอบไม่ได้บอกว่าห้องเปิดมานานเท่าไร"],
  "คำตอบเป็นตัวเลขเงิน → คำถามต้องเกี่ยวกับราคา แม้ไม่มีคำว่า how much", S),
 (6, 6, "Thanks, but the cheaper slot won't work for us.", ["Great, let's move it to four o'clock instead.", "That's too expensive, so please cancel it.", "Half price? Then let's book both rooms."],
  "เจย์บอกต่อว่าจะคงเวลาหกโมงไว้ เพราะเลิกเรียนห้าโมงครึ่ง จึงปฏิเสธส่วนลดก่อนห้าโมงอย่างสุภาพ",
  ["ขัดกับ We'll keep it at six", "ขัดกับที่พนักงานย้ายการจองให้ต่อ ไม่ได้ยกเลิก", "เจย์ไม่ได้จองสองห้อง พนักงานแค่ย้ายไปห้อง 3"],
  "ประโยคหลังช่อง (keep it at six + เหตุผล) บอกว่าผู้พูดไม่รับข้อเสนอ → เลือกคำปฏิเสธสุภาพ", N),
], "dialogue", "conversation_fill")

# ============================================================ อ่าน: โฆษณา รีวิว (7-14)
AD1 = ("MOONLIGHT 10K – RUN FOR THE RIVER\nSaturday 14 March · Start and finish: University Main Gate · 7 p.m.\n\n"
       "Join over 2,000 runners on a floodlit route along the riverbank! All profits go to the Clean River Project, which removes rubbish from the city's canals.\n\n"
       "• Entry: 400 baht (students 250 baht with a valid ID). Prices rise by 100 baht for everyone after 28 February.\n"
       "• Not ready for 10 km? Choose the 4 km Fun Walk – same night, same riverside route.\n"
       "• Every finisher receives a medal made from recycled plastic.\n"
       "• Runners under 16 must be accompanied by an adult registered for the same distance.\n\n"
       "There is no bag storage at the start line, so please travel light. Registration closes when places run out – last year, every place was taken within a week.")
add_set("AD1", "ra", "advertisement", AD1, [
 (3, "What is the main purpose of the event?", "To raise money for cleaning waterways", ["To train students for a marathon", "To sell medals made from plastic", "To open a new route along the river"],
  "All profits go to the Clean River Project ที่เก็บขยะในคลอง = หาเงินไปทำความสะอาดแหล่งน้ำ",
  ["เป็นงานวิ่ง 10 กม. ครั้งเดียว ไม่ใช่การฝึกมาราธอน", "เหรียญเป็นของที่ระลึกสำหรับผู้วิ่งจบ ไม่ได้ขาย", "เส้นทางริมแม่น้ำเป็นแค่สถานที่จัด ไม่ใช่เปิดเส้นทางใหม่"],
  "purpose ของงานการกุศล → หาคำว่า profits go to / money goes to", S, "main_idea"),
 (4, "How much would a student with a valid ID pay to register on 5 March?", "350 baht", ["250 baht", "400 baht", "500 baht"],
  "นักศึกษา 250 บาท แต่หลัง 28 ก.พ. ขึ้นราคา 100 บาทสำหรับทุกคน → 250 + 100 = 350",
  ["เป็นราคานักศึกษาก่อน 28 ก.พ.", "เป็นราคาบุคคลทั่วไปก่อน 28 ก.พ.", "เป็นราคาบุคคลทั่วไปหลัง 28 ก.พ."],
  "ข้อมีวันที่ → เช็กเงื่อนไขเวลา (after 28 February ... for everyone) แล้วบวกเพิ่ม", N, "detail"),
 (5, "What can be inferred about a 14-year-old who wants to run 10 km?", "An adult must also enter the 10K and go with them.", ["They can only take part in the Fun Walk.", "They must pay the full adult entry price.", "They need a valid student ID to enter."],
  "Runners under 16 must be accompanied by an adult registered for the same distance → ผู้ใหญ่ต้องสมัครระยะ 10 กม. เหมือนกัน",
  ["ไม่มีข้อห้ามวิ่ง 10 กม. แค่ต้องมีผู้ใหญ่", "โฆษณาไม่ได้พูดถึงราคาสำหรับเด็ก", "บัตรนักศึกษาใช้รับส่วนลด ไม่ใช่เงื่อนไขการสมัคร"],
  "under 16 → หาเงื่อนไขอายุ แล้วอ่านคำว่า the same distance ให้ครบ", N, "inference"),
 (6, "Why does the advertisement mention what happened last year?", "To encourage people to register early", ["To show that last year's run was too crowded", "To explain why prices rise in March", "To warn runners not to bring bags"],
  "every place was taken within a week = ที่เต็มเร็วมาก จึงเป็นการกระตุ้นให้รีบสมัคร",
  ["ไม่ได้บ่นว่าคนแน่น แต่บอกว่าที่นั่งหมดเร็ว", "การขึ้นราคาเป็นอีกเงื่อนไขหนึ่ง ไม่ได้อธิบายด้วยเรื่องปีที่แล้ว", "เรื่องกระเป๋าอยู่ประโยคก่อนหน้า ไม่เกี่ยวกับปีที่แล้ว"],
  "ถามว่า why mention → ถามหน้าที่ของข้อมูล ให้ดูว่าผู้เขียนอยากให้ผู้อ่านทำอะไร", M, "purpose"),
], "q", "detail")

RV1 = ("★★★☆☆ \"Great location, shame about the walls\" – Lanna Loft Hostel, Chiang Mai. Review by travelling_tam\n\n"
       "Let me start with the positives, because there are plenty. Lanna Loft sits five minutes' walk from the Old City gate, the rooftop has the best sunset view I found anywhere in town, "
       "and the staff went out of their way to help me rebook a bus I had missed. Breakfast is basic but free, and the coffee is surprisingly good.\n\n"
       "That said, anyone hoping for a decent night's sleep should think twice. The walls are so thin that I could follow my neighbours' entire conversation about their tour plans, "
       "and the bar downstairs played music until well past midnight. Earplugs are provided at reception, which tells you the owners know exactly what the problem is.\n\n"
       "Would I stay again? Probably – but only for a night or two, and only if I planned to be out exploring most of the day. Light sleepers, look elsewhere.")
add_set("RV1", "ra", "review", RV1, [
 (5, "Which of the following does the reviewer NOT praise?", "The size of the rooms", ["The helpfulness of the staff", "The view from the roof", "The quality of the coffee"],
  "รีวิวไม่ได้พูดถึงขนาดห้องเลย ส่วนอีกสามข้อถูกชมในย่อหน้าแรก",
  ["ชมว่า staff went out of their way to help", "ชมว่า rooftop has the best sunset view", "ชมว่า coffee is surprisingly good"],
  "ข้อ NOT → ติ๊กสิ่งที่เจอในบทออกทีละข้อ ตัวที่เหลือคือคำตอบ", S, "detail"),
 (6, "The phrase \"think twice\" in paragraph 2 is closest in meaning to", "consider carefully first", ["read the review again", "stay for two nights", "ask the staff twice"],
  "think twice = คิดให้ดีก่อนตัดสินใจ (ก่อนจองที่นี่) เพราะห้องเสียงดัง",
  ["แปลตามตัวอักษร ไม่ใช่ความหมายของสำนวน", "เล่นคำ twice กับจำนวนคืน", "เล่นคำ twice ไม่เกี่ยวกับพนักงาน"],
  "สำนวน → อย่าแปลทีละคำ ดูบริบท: ประโยคต่อไปเล่าข้อเสียทั้งหมด", M, "vocabulary"),
 (7, "Which statement best sums up the reviewer's overall opinion?", "Fine for a short, busy stay despite the noise", ["Excellent value for every kind of traveller", "A disappointing place that nobody should book", "Comfortable, but far from the main sights"],
  "ให้ 3 ดาว ชมทำเลและบริการ แต่บอกว่าจะพักแค่ 1-2 คืนถ้าออกไปเที่ยวทั้งวัน = โอเคสำหรับพักสั้น ๆ แม้มีเสียงดัง",
  ["ขัดกับ Light sleepers, look elsewhere (ไม่เหมาะกับทุกคน)", "ผู้เขียนบอกว่า Would I stay again? Probably จึงไม่ได้แย่ขนาดนั้น", "กลับด้าน ห้องไม่สบายเพราะเสียงดัง และทำเลใกล้เมืองเก่า"],
  "ความเห็นรวม → รวมดาว + ย่อหน้าสุดท้าย ตัดตัวเลือกที่สุดโต่ง (every, nobody)", N, "main_idea"),
 (8, "What is the reviewer's tone in paragraph 2?", "dryly critical", ["openly furious", "warmly approving", "carefully neutral"],
  "ใช้การพูดเกินจริง (ได้ยินบทสนทนาเพื่อนห้องข้าง ๆ ทั้งหมด) และประชด (มีที่อุดหูแจก = เจ้าของรู้ปัญหาดีแต่ไม่แก้) = วิจารณ์แบบประชดเรียบ ๆ",
  ["ไม่มีคำแรงหรือการด่า ยังใช้ภาษาสุภาพและขำ ๆ", "ย่อหน้านี้เป็นข้อเสียทั้งหมด ไม่ได้ชม", "ผู้เขียนแสดงความเห็นชัดว่าไม่ดี จึงไม่เป็นกลาง"],
  "tone → ดูประโยคที่พูดอ้อม ๆ (which tells you ...) ถ้าชมแต่ความหมายจริงเป็นติ = ประชด (dry / ironic)", M, "attitude"),
], "q", "detail")

# ============================================================ อ่าน: ตาราง (15-18)
GR1 = ("In June, a university installed free drinking-water refill stations in three of its four main buildings. The table shows the average number of plastic water bottles "
       "sold each week in each building's shop in May (before) and in August (after). The sustainability office announced that the stations had \"more than halved bottle sales on campus\".")
GRAPHIC = {"type": "table", "title": "Plastic water bottles sold per week", "columns": ["Building", "Refill station", "May", "August"],
           "rows": [["Library", "Yes", "1,200", "500"], ["Science", "Yes", "900", "450"], ["Arts", "Yes", "600", "360"], ["Sports Centre", "No", "1,300", "1,290"]]}
add_set("GR1", "rg", "text", GR1, [
 (4, "In which building did weekly sales fall by the largest number of bottles?", "Library", ["Science", "Arts", "Sports Centre"],
  "ห้องสมุดลดลง 1,200 − 500 = 700 ขวด มากที่สุด",
  ["ลดลง 450", "ลดลง 240", "ลดลงแค่ 10 และยอดขายยังสูงสุด"],
  "largest number → ลบ May − August ทีละแถว แล้วเทียบ", S, "graphic_detail"),
 (5, "How many fewer bottles were sold per week in August than in May across all four buildings?", "1,400", ["1,390", "2,600", "4,000"],
  "พฤษภาคมรวม 4,000 สิงหาคมรวม 2,600 → ลดลง 1,400",
  ["ลืมรวมอาคารกีฬา (700 + 450 + 240)", "เป็นยอดรวมเดือนสิงหาคม ไม่ใช่ส่วนที่ลด", "เป็นยอดรวมเดือนพฤษภาคม"],
  "all four → อย่าลืมแถวที่ไม่มีสถานีเติมน้ำ", N, "graphic_calculation"),
 (6, "In which building were sales cut by exactly half?", "Science", ["Library", "Arts", "Sports Centre"],
  "อาคารวิทยาศาสตร์ 900 → 450 = ลดลงครึ่งหนึ่งพอดี",
  ["ลดลง 700 จาก 1,200 = ประมาณ 58% (มากกว่าครึ่ง)", "ลดลง 240 จาก 600 = 40%", "แทบไม่ลดเลย"],
  "half → ค่าหลัง × 2 = ค่าก่อน เช็กเร็วกว่าคิดเปอร์เซ็นต์", S, "graphic_detail"),
 (7, "Why is the sustainability office's claim misleading?", "Total sales fell by only about a third.", ["Sales rose in the building without a station.", "The library now sells fewer bottles than arts.", "Sales fell most in the Sports Centre."],
  "คำกล่าวอ้างว่า 'ลดลงเกินครึ่งทั้งแคมปัส' แต่รวมแล้วลดจาก 4,000 เหลือ 2,600 = ลด 35% ประมาณหนึ่งในสาม",
  ["อาคารกีฬายอดลดลงเล็กน้อย (1,300 → 1,290) ไม่ได้เพิ่ม", "ห้องสมุด 500 ยังมากกว่าศิลปะ 360", "อาคารกีฬาลดน้อยที่สุด"],
  "ข้อจับผิดคำกล่าวอ้าง → คำนวณตัวเลขรวมก่อน แล้วเทียบกับคำว่า more than halved", N, "graphic_inference"),
], "q", "graphic_detail", graphic=GRAPHIC)

# ============================================================ อ่าน: บทความยาว (19-22)
LA1 = ("[1] Imagine walking into a lecture hall late, wearing a T-shirt with a large cartoon face on the front. The shirt has been chosen precisely because it is a little embarrassing. Most people would expect half the room to notice and remember it. "
       "In a well-known series of experiments, psychologists asked students to do almost exactly this, and then asked them to guess how many of their classmates had noticed the shirt. "
       "The students' estimates were roughly double the real figure. Only about a quarter of the people in the room could later say what the shirt showed.\n\n"
       "[2] Researchers call this tendency the \"spotlight effect\": the belief that others pay far more attention to our appearance and behaviour than they actually do. "
       "It appears in many situations. People who stumble over a word during a presentation assume the audience has registered the mistake, when most listeners have not. A student with an unfortunate haircut may spend a whole day convinced that the class is discussing it. "
       "Players who miss an easy shot in a team game imagine that everyone is replaying it in their heads, while their teammates have already moved on to the next point.\n\n"
       "[3] The reason lies less in vanity than in the way attention works. Each of us experiences the world from the inside, and our own actions, worries and embarrassments are constantly in view. Our own inner world is simply too loud to ignore. "
       "It is therefore difficult to remember that other people are in exactly the same position – busy with their own concerns and standing in their own imagined spotlights. "
       "When we try to guess what an observer has noticed, we start from our own experience and adjust away from it, but the adjustment is rarely large enough.\n\n"
       "[4] The effect has a cost. Because people overestimate how closely, and how harshly, they will be judged, they may avoid speaking up in class, asking a question in a meeting, "
       "or trying a new activity in public. Over a school year or a career, these small acts of avoidance can add up to a long list of missed opportunities. The same research, however, suggests that observers are also kinder than we expect. When participants were asked to imagine a classmate "
       "making an embarrassing mistake, they judged that person far less severely than people in the same situation judged themselves.\n\n"
       "[5] Simply knowing about the spotlight effect appears to weaken it. In one study, students who were told about the research before giving a speech felt less anxious and were "
       "rated as better speakers than those who were not. This does not mean that nobody ever notices anything; a truly unusual act will still attract attention. "
       "But for the everyday slips that keep many of us awake at night, the audience is smaller, and more forgiving, than it seems. "
       "The light that feels so bright is, for the most part, one we are shining on ourselves.")
add_set("LA1", "rl", "article", LA1, [
 (6, "What is the main idea of the article?", "People overestimate how much others notice them.", ["Unusual clothes are a good way to get noticed.", "Students who arrive late are judged harshly.", "Most people watch their classmates closely."],
  "ทั้งบทอธิบาย spotlight effect = เราคิดว่าคนอื่นสังเกตเรามากกว่าความจริง (ย่อหน้า 2 นิยาม ย่อหน้า 5 สรุป)",
  ["เสื้อตัวการ์ตูนเป็นแค่ตัวอย่างการทดลอง และคนสังเกตเห็นน้อยกว่าที่คิด", "ขัดกับบทความที่บอกว่าคนอื่นตัดสินเราใจดีกว่าที่คิด", "กลับด้าน บทความบอกว่าคนอื่นสนใจเราน้อย"],
  "main idea → ดูนิยามในย่อหน้า 2 + ข้อสรุปย่อหน้าสุดท้าย ระวังตัวเลือกที่เป็นแค่ตัวอย่าง", N, "main_idea_purpose"),
 (7, "According to paragraph 3, why does the spotlight effect happen?", "We start from our own view and adjust too little.", ["Most people care mainly about their own looks.", "Observers hide what they have really noticed.", "People recall others' mistakes better than their own."],
  "ย่อหน้า 3: we start from our own experience and adjust away from it, but the adjustment is rarely large enough",
  ["บทบอกชัดว่า less in vanity (ไม่ใช่เพราะหลงตัวเอง)", "ไม่ได้กล่าวว่าผู้สังเกตปิดบัง", "บทบอกว่าคนอื่นมักไม่เห็นความผิดพลาดของเราด้วยซ้ำ"],
  "The reason lies less in X than in Y → คำตอบคือ Y ส่วน X เป็นตัวลวง", N, "detail"),
 (7, "Which situation would be another example of the spotlight effect?", "A singer forgets a line and thinks everyone noticed.", ["A teacher notices that one student is always late.", "A driver fails to see a cyclist at a crossing.", "A student forgets his best friend's birthday."],
  "ตรงกับนิยาม: คนพลาดเล็กน้อยแล้วคิดว่าทุกคนเห็น เหมือนตัวอย่างคนพูดติดขัดในย่อหน้า 2",
  ["เป็นการสังเกตคนอื่นจริง ๆ ไม่ใช่การคิดว่าคนอื่นมองเรา", "เป็นเรื่องไม่เห็นสิ่งรอบตัว ไม่เกี่ยวกับการคิดว่าถูกจับตามอง", "เป็นความขี้ลืม ไม่มีเรื่องคิดว่าคนอื่นมอง"],
  "ข้อประยุกต์ → สรุปนิยามสั้น ๆ (ฉันพลาด + คิดว่าคนอื่นเห็นหมด) แล้วหาตัวเลือกที่มีครบทั้งสองส่วน", N, "inference"),
 (8, "What does the writer suggest in the final sentence of the article?", "Most of the pressure we feel comes from ourselves.", ["Being seen in public always makes people anxious.", "Others judge us more harshly than we judge ourselves.", "Most people secretly enjoy attention from others."],
  "the light ... is one we are shining on ourselves = สปอตไลต์ (ความกดดัน) ส่วนใหญ่เราสร้างขึ้นเอง",
  ["บทบอกว่าคนอื่นไม่ค่อยสังเกตเรา ความกังวลจึงไม่จำเป็นเสมอไป", "กลับด้านกับย่อหน้า 4 ที่บอกว่าคนอื่นใจดีกว่าที่เราตัดสินตัวเอง", "บทไม่ได้พูดว่าคนชอบเป็นจุดสนใจ"],
  "ประโยคเปรียบเทียบตอนจบ → แปลภาพเปรียบเป็นความหมายตรง (light = การถูกจับตามอง, ourselves = ต้นเหตุคือตัวเรา)", M, "inference"),
], "q", "detail", title="Nobody is watching (as much as you think)")

# ============================================================ เขียน: เติมข้อความ (23-27)
TC1 = ("In a vertical farm, crops such as lettuce and herbs are grown indoors on shelves [23] on top of one another, under LED lights instead of sunlight. "
       "Supporters say the method uses up to 95 percent less water than ordinary farming and [24] the need for pesticides altogether. "
       "[25], vertical farms can be built in the middle of cities, so food travels only a few kilometres to reach shoppers. "
       "The main obstacle is energy: replacing the sun with electric light is expensive, [26] many early vertical farms have gone out of business. "
       "For now, the method works best for small, valuable crops; growing rice or wheat this way would cost far more than it [27] earn.")
add_set("TC1", "wt", "article", TC1, [
 (4, 23, "stacked", ["stack", "are stacked", "stacks"],
  "shelves (which are) stacked on top of one another = ชั้นที่ถูกวางซ้อนกัน ใช้ V3 ขยายคำนาม",
  ["เป็นกริยาแท้ ประโยคมีกริยาแท้ are grown แล้ว", "ไม่มี which นำหน้า จึงใส่กริยาแท้ไม่ได้", "กริยาแท้และไม่เข้ากับประธานพหูพจน์ shelves"],
  "ประโยคมีกริยาแท้แล้ว + คำนามถูกกระทำ → V3 ขยายคำนาม (ลดรูป which are)", S),
 (6, 24, "removes", ["raises", "depends on", "makes up"],
  "altogether = ทั้งหมดเลย ใช้กับการตัดออกไปทั้งหมด: removes the need for pesticides = ไม่ต้องใช้ยาฆ่าแมลงเลย และเป็นข้อดีตามที่ supporters พูด",
  ["เพิ่มความต้องการยาฆ่าแมลง เป็นข้อเสีย ขัดกับผู้สนับสนุน", "พึ่งพายาฆ่าแมลง ความหมายกลับด้าน", "make up = ประกอบเป็น / ชดเชย ไม่เข้ากับ the need for"],
  "ดูคำบอกทิศทาง (Supporters say = ข้อดี) + คำท้ายประโยค (altogether)", M),
 (7, 25, "What is more", ["Even so", "Otherwise", "In contrast"],
  "ประโยคนี้เพิ่มข้อดีอีกข้อ (สร้างกลางเมืองได้ ขนส่งใกล้) ต่อจากข้อดีเรื่องน้ำและยา → What is more = ยิ่งไปกว่านั้น",
  ["ใช้แย้งประโยคก่อน แต่ทั้งสองประโยคเป็นข้อดีเหมือนกัน", "แปลว่า มิฉะนั้น ใช้บอกผลถ้าไม่ทำตาม ไม่เข้าบริบท", "ใช้เทียบสิ่งที่ต่างกัน แต่ที่นี่เป็นข้อดีต่อเนื่อง"],
  "คำเชื่อม → ดูความสัมพันธ์สองประโยค: บวก + บวก = เพิ่มเติม (What is more, Moreover)", N),
 (8, 26, "which is partly why", ["in spite of which", "as a result of whom", "by which time"],
  "ค่าไฟแพง จึงเป็นส่วนหนึ่งของเหตุผลที่ฟาร์มแนวตั้งยุคแรกเจ๊ง → which is partly why (ซึ่งเป็นเหตุผลส่วนหนึ่งที่...)",
  ["แปลว่า ทั้ง ๆ ที่ ความหมายกลับด้าน ค่าใช้จ่ายสูงเป็นเหตุ ไม่ใช่สิ่งที่ขัด", "whom ใช้แทนคน แต่สิ่งที่อ้างถึงคือค่าไฟแพง", "บอกเวลา (ถึงตอนนั้น) ไม่ได้บอกเหตุผล"],
  "which อ้างถึงทั้งอนุประโยคก่อนหน้า → ดูว่าความสัมพันธ์เป็นเหตุ-ผล (which is why) หรือขัดแย้ง (in spite of which)", N),
 (5, 27, "could ever", ["has ever", "should never", "is able"],
  "cost far more than it could ever earn = ต้นทุนสูงกว่ารายได้ที่จะทำได้เสียอีก ต้องใช้ modal + V1 (earn)",
  ["has ต้องตามด้วย V3 (earned) แต่ในประโยคเป็น earn", "ความหมายผิด: ไม่ใช่เรื่องว่าไม่ควรทำรายได้", "is able ต้องมี to ก่อน earn"],
  "ดูคำหลังช่อง (earn = V1) → ช่องต้องเป็น modal เช่น can / could / would", S),
], "blank", "text_completion")

# ============================================================ เขียน: เรียงประโยค (28-30)
PO1 = ("(1) Today, the collection has grown to more than 300 items, from drills to camping tents.\n"
       "(2) Our city library has started lending more than just books.\n"
       "(3) As a result, many residents no longer buy things they will use only once.\n"
       "(4) It began last year, when local residents donated twenty tools.")
add_set("PO1", "wp", "paragraph", PO1, [
 (4, ORDER_Q, "2-4-1-3", ["2-1-4-3", "4-2-1-3", "2-4-3-1"],
  "ลำดับที่ถูกคือ (2) → (4) → (1) → (3): (2) หัวข้อ → (4) It began last year จุดเริ่มต้น → (1) Today ปัจจุบัน → (3) As a result ผลที่ตามมา",
  ["Today (1) ต้องมาหลังเรื่องที่เริ่มเมื่อปีที่แล้ว (4)", "It (4) ต้องมีสิ่งที่อ้างถึงก่อน คือบริการให้ยืมใน (2)", "As a result (3) เป็นผลของคลังของที่ใหญ่ขึ้น ควรอยู่ท้ายสุด"],
  "หาประโยคหัวข้อ แล้วเรียงตามเวลา (last year → Today) และให้ As a result อยู่ท้าย", S, "paragraph_organisation"),
], "q", "paragraph_organisation")

PO2 = ("(1) Yet the evidence for these benefits is surprisingly weak.\n"
       "(2) Standing desks have become a common sight in modern offices.\n"
       "(3) Their supporters claim they burn calories and protect workers from back pain.\n"
       "(4) Most studies, for example, find that standing burns only a few more calories per hour than sitting.")
add_set("PO2", "wp", "paragraph", PO2, [
 (6, ORDER_Q, "2-3-1-4", ["2-1-3-4", "3-2-1-4", "2-3-4-1"],
  "ลำดับที่ถูกคือ (2) → (3) → (1) → (4): (2) หัวข้อ → (3) Their supporters claim ข้ออ้าง → (1) Yet ... these benefits แย้ง → (4) for example หลักฐานสนับสนุนข้อแย้ง",
  ["these benefits (1) ต้องอ้างถึงประโยชน์ที่กล่าวไปแล้วใน (3)", "Their (3) ต้องมีคำนามพหูพจน์ก่อนหน้า คือ standing desks ใน (2)", "for example (4) เป็นตัวอย่างของหลักฐานที่อ่อน ต้องตามหลัง (1)"],
  "ตามคำอ้างอิง (Their, these) และคำเชื่อม (Yet, for example) จับคู่ที่ชัดที่สุดก่อน", N, "paragraph_organisation"),
], "q", "paragraph_organisation")

PO3 = ("(1) This is because honey contains very little water, so bacteria cannot survive in it.\n"
       "(2) Archaeologists exploring ancient Egyptian tombs have found pots of honey that were thousands of years old.\n"
       "(3) Bees also add an enzyme that produces small amounts of hydrogen peroxide, which offers further protection.\n"
       "(4) Remarkably, the honey was still safe to eat.")
add_set("PO3", "wp", "paragraph", PO3, [
 (6, ORDER_Q, "2-4-1-3", ["2-1-4-3", "4-2-1-3", "2-4-3-1"],
  "ลำดับที่ถูกคือ (2) → (4) → (1) → (3): (2) การค้นพบ → (4) Remarkably ข้อเท็จจริงน่าทึ่ง → (1) This is because อธิบายเหตุ → (3) also เหตุผลที่สอง",
  ["This is because (1) ต้องอธิบายข้อเท็จจริงที่น่าแปลกใจใน (4) ซึ่งต้องมาก่อน", "the honey (4) ต้องมีน้ำผึ้งที่กล่าวถึงก่อนใน (2)", "also (3) เป็นเหตุผลเพิ่มเติม ต้องตามหลังเหตุผลแรกใน (1)"],
  "This is because ต้องตามหลังสิ่งที่ต้องอธิบาย และ also ต้องมาหลังเหตุผลแรกเสมอ", N, "paragraph_organisation"),
], "q", "paragraph_organisation")

META = {"title": "A-Level ภาษาอังกฤษ แบบสั้น",
        "bar": "A-Level แบบสั้น 30 ข้อ 35 นาที · แนะนำ: ฟัง-พูด 5 · อ่าน 22 · เขียน 8 นาที",
        "note": "ข้อสอบชุดนี้ EZPZ แต่งขึ้นใหม่ตามโครงสร้าง A-Level ภาษาอังกฤษ (ฟัง-พูด อ่าน เขียน สัดส่วนประมาณ 1 ใน 3 ของข้อสอบจริง) และปรับความยากให้ใกล้ข้อสอบจริงแล้ว (ปรับเมื่อ 1 ธ.ค. 2569) ค่าเฉลี่ยระดับประเทศอยู่ที่ประมาณ 42–46% ได้คะแนนไม่ถึงครึ่งจึงเป็นเรื่องปกติ ส่วนฟัง-พูดเป็นบทสนทนาแบบอ่าน ไม่ใช่ข้อสอบจริงและไม่ได้มาจาก ทปอ. คะแนนที่ได้เป็นค่าประมาณ",
        "error_note": "ข้อสอบ 30 ข้อคลาดเคลื่อนได้ประมาณ ±8 คะแนน และข้อสอบจริงมี 80 ข้อ ใช้ดูระดับคร่าว ๆ ไม่ใช่การทำนายคะแนนจริง",
        "scale": 100, "national_mean": 42.42, "mean_year": "2569",
        "top_advice": "คะแนนระดับนี้แข่งคณะที่ใช้ A-Level อังกฤษสูงได้ ฝึก Mock เต็ม 80 ข้อ (U16) เพื่อรักษาความเร็วกับบทความยาว",
        "quick_win": "บทสนทนาและการเติมข้อความ (สำนวนและโครงสร้าง)",
        "low_advice": "เริ่มจากส่วนที่ตอบได้ด้วยโครงสร้าง: บทสนทนา (U14) และเติมข้อความ (U09) ก่อนฝึกบทความยาว (U13)",
        "lessons": {"ls": "U14", "ra": "U11", "rg": "U12", "rl": "U13", "wt": "U09", "wp": "U10"},
        "goal": "สอบเข้ามหาวิทยาลัย (TGAT / A-Level)", "src": "alevel"}

if __name__ == "__main__":
    allit = [i for g in sets for i in g["items"]]
    assert [i["n"] for i in allit] == list(range(1, 31))
    lv = [i["difficulty_level"] for i in allit]
    print("UA-002 v2", len(allit), "keys", dict(sorted(Counter(i["key"] for i in allit).items())), "cefr", dict(Counter(i["cefr"] for i in allit)),
          "avg level", round(sum(lv) / len(lv), 2), dict(Counter(i["section"] for i in allit)))
    s = {"set_id": "UA-002", "exam": "tcas_a_level_82_english_style", "version": 2, "created": "2026-11-27",
         "note": "EZPZ original free 30-item short test in the A-Level 82 English format (about 1/3 of the blueprint). Page route #alevel. Not an official TCAS paper. "
                 "v2 2026-12-01: recalibrated to the real exam (owner decision 1 Dec 2026; national mean ~42-46%): all items rewritten, CEFR A2 2 / B1 10 / B2 15 / C1 3 "
                 "(average level ~5.7), long article ~500 words. Generator: tools/generators/make_ua2_v2.py.",
         "minutes": 35, "pass_items": None,
         "sections": [["ls", "ฟัง-พูด"], ["ra", "อ่าน: โฆษณา รีวิว"], ["rg", "อ่าน: ตาราง"], ["rl", "อ่าน: บทความยาว"], ["wt", "เขียน: เติมข้อความ"], ["wp", "เขียน: เรียงประโยค"]],
         "meta": META, "items": [], "sets": sets}
    (ROOT / "items" / "uni" / "UA-002.json").write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
