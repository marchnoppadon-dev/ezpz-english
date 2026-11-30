"""items/uni/UA-003.json: full A-Level 82 English mock, set 2 (80 items, 90 min), calibrated to the real exam.
Same layout as UA-001 (ls 20 · ra 18 · rg 10 · rl 12 · wt 15 · wp 5), but harder: target mix A2 4 / B1 28 / B2 40 / C1 8
(average level ~5.7), long articles of 500-600 words, denser texts, inference / tone / vocabulary in context.
Real A-Level English national mean is about 42-46%, so a typical taker should score far lower here than on UA-001.
Usage: python -X utf8 tools/generators/make_ua3.py [repo root]"""
import json
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2]
L = "ABCD"
CEFR = {3: "A2", 4: "B1", 5: "B1", 6: "B2", 7: "B2", 8: "C1", 9: "C1"}
S, N, M, ST = "solve", "narrow", "meaning", "strategy"
P = "UA-003"
KEYS = list(L * 20)
random.Random(3003).shuffle(KEYS)  # balanced (20 each), fixed order -> reproducible


def item(n, section, qtype, rule, lvl, text, correct, wrongs, why, wnotes, trick, tlevel, kind):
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
    d = {"item_id": f"{P}-{n:02d}", "n": n, "section": section, "question_type": qtype, "rule": rule, "difficulty_level": lvl, "cefr": CEFR[lvl],
         "domain": "student_life", "options": dict(zip(L, opts)), "key": key, "rationale_th": why, "distractor_notes_th": notes,
         "trick_th": trick, "trick_level": tlevel, "status": "draft", "pool": "course"}
    d["blank" if kind == "blank" else "question"] = text
    return d


sets, counter = [], [0]


def add_set(gid, section, ptype, body, rows, kind, qtype, graphic=None, title=""):
    its = []
    for r in rows:
        counter[0] += 1
        n = counter[0]
        rule, lvl, text, c, w, why, wn, tr, tl = r[:9]
        qt = r[9] if len(r) > 9 else (qtype if isinstance(qtype, str) else qtype[rule])
        if kind == "blank":
            assert text == n and f"[{n}]" in body, (gid, n)
        if kind == "dialogue":
            assert f"[{n}]" in body, (gid, n)
        its.append(item(n, section, qt, rule, lvl, text, c, w, why, wn, tr, tl, kind))
    g = {"group_id": f"{P}-{gid}", "section": section, "passages": [{"passage_type": ptype, "title": title, "body": body}], "items": its}
    if graphic:
        g["graphic"] = graphic
    sets.append(g)
    print("  ", gid, section, len(body.split()), "words,", len(its), "items")


TA = "ประโยคหลังช่องตัดสินคำตอบ"
TQ = "ช่องอยู่ก่อนคำตอบ → ดูคำตอบแล้วหาคำถาม"
TI = "สำนวนและท่าทีต้องตรงกับสิ่งที่อีกฝ่ายเพิ่งพูด และต่อกับประโยคหลังได้"

# ============================================================ Part 1 listening & speaking (1-20)
SC1 = ("Nina: Have you heard from Krit about the slides? The presentation's on Friday.\nPloy: [1] He keeps saying he'll send them \"tonight\", but nothing ever arrives.\n"
       "Nina: This is the third time. [2]\nPloy: I know, but I don't want to make things awkward. We still have to work with him all term.\n"
       "Nina: [3] If we say nothing, we'll end up doing his part again.\nPloy: Fair point. Maybe we could talk to him together after class?\n"
       "Nina: [4] It'll sound less like an attack if we both go.")
add_set("SC1", "ls", "dialogue", SC1, [
 ("D1", 4, 1, "Not a word, I'm afraid.", ["Yes, they look amazing.", "He's already presented them.", "I sent them to him last night."],
  "ประโยคหลังบอกว่าเขาสัญญาว่าจะส่ง แต่ไม่เคยส่งมา แปลว่ายังไม่ได้ข่าวเลย (Not a word = ไม่มีข่าวสักคำ)",
  ["ถ้าได้สไลด์แล้วคงไม่บ่นว่า nothing ever arrives", "การนำเสนอยังไม่ถึง (วันศุกร์)", "คนที่ต้องส่งคือกฤษ ไม่ใช่พลอย"], TA, S),
 ("I2", 5, 2, "We can't just let it slide.", ["Let's give him another week.", "At least he's always on time.", "I'm sure the slides are finished."],
  "นีน่าเสนอว่าต้องทำอะไรสักอย่าง พลอยจึงตอบว่า I know, but ... ไม่อยากให้อึดอัด (let it slide = ปล่อยผ่าน)",
  ["พลอยตอบว่าไม่อยากให้อึดอัด แปลว่านีน่าเสนอให้คุยกับเขา ไม่ใช่รอต่อ", "ขัดกับที่เขาผิดนัดมาสามครั้ง", "ขัดกับที่ยังไม่ได้สไลด์"],
  "คำตอบที่ขึ้นด้วย I know, but... แปลว่าอีกฝ่ายเพิ่งเสนอสิ่งที่ผู้พูดลังเลจะทำ", M),
 ("I2", 6, 3, "I get that, but staying quiet hasn't worked.", ["You're right, let's forget the whole thing.", "That's exactly why I'm angry with you.", "Awkward? He's our most helpful member."],
  "นีน่ายอมรับความรู้สึกของพลอย (I get that) แล้วแย้งต่อว่าเงียบไม่ได้ผล ซึ่งต่อกับ If we say nothing ...",
  ["ขัดกับประโยคหลังที่ยังยืนยันว่าต้องพูด", "นีน่าไม่ได้โกรธพลอย", "ขัดกับที่กฤษไม่ส่งงาน"], "รับความเห็น + but + แย้ง = ท่าทีสุภาพที่ข้อสอบชอบ", M),
 ("I3", 3, 4, "That's a much better idea.", ["I'd rather go on my own.", "Let's not bother.", "Class finishes too late."],
  "ประโยคหลัง if we both go แปลว่านีน่าเห็นด้วยที่จะไปคุยด้วยกัน",
  ["ขัดกับ if we both go", "ขัดกับที่นีน่าอยากคุยมาตลอด", "ขัดกับที่ยังวางแผนจะไปด้วยกัน"], TA, S)], "dialogue", "conversation_fill")

SC2 = ("Agent: Good afternoon, BrightBuy customer service. How can I help?\nCustomer: Hi. I ordered a blue backpack last week, but the one that arrived is grey. [5]\n"
       "Agent: I'm sorry about that. [6]\nCustomer: Sure, it's BB-40217.\nAgent: Thank you. I can see the mistake was on our side. [7]\n"
       "Customer: That would be great, but I need it before the 15th – I'm going on a trip.\n"
       "Agent: [8] If we can't get it to you by then, we'll refund you in full and you can keep the grey one.\nCustomer: That's very fair. Thank you.")
add_set("SC2", "ls", "dialogue", SC2, [
 ("D1", 4, 5, "Could you sort it out for me?", ["Grey is actually my favourite colour.", "I'd like to order another grey one.", "Who delivered it to your office?"],
  "ลูกค้าโทรมาแจ้งของผิดสี จึงขอให้ช่วยแก้ไข (sort it out = จัดการแก้ปัญหา) พนักงานจึงขอโทษ",
  ["ถ้าชอบสีเทาก็ไม่ต้องโทรมาร้องเรียน", "ลูกค้าต้องการสีน้ำเงิน", "ลูกค้าเป็นคนได้รับของ ไม่ใช่พนักงาน"], "บทโทรร้องเรียน: แจ้งปัญหา → ขอให้แก้ไข", S),
 ("D2", 3, 6, "Could I have your order number, please?", ["Could I have your home address, please?", "When did you place the order?", "What colour would you like instead?"],
  "ลูกค้าตอบเป็นรหัส BB-40217 ซึ่งคือเลขคำสั่งซื้อ",
  ["คำตอบไม่ใช่ที่อยู่", "คำตอบไม่ใช่เวลา", "ลูกค้าบอกแล้วว่าอยากได้สีน้ำเงิน และคำตอบไม่ใช่สี"], TQ, S),
 ("I3", 5, 7, "We'll send you a blue one at no extra cost.", ["I'm afraid we can't do anything about it.", "You'll need to pay for the return postage.", "Please send us the blue one first."],
  "พนักงานยอมรับว่าผิดเอง แล้วเสนอส่งสีน้ำเงินให้ฟรี ลูกค้าจึงตอบ That would be great",
  ["ขัดกับ That would be great", "ลูกค้าคงไม่ตอบว่า great กับการต้องจ่ายเงิน และร้านเป็นฝ่ายผิด", "ลูกค้าไม่มีกระเป๋าสีน้ำเงิน"],
  "ประโยคหลังตอบรับ (That would be great) → ช่องต้องเป็นข้อเสนอที่ดีต่อลูกค้า", S),
 ("D1", 7, 8, "I can't promise that, but we'll do our best.", ["It's guaranteed to arrive by tomorrow.", "Then you'll have to cancel your trip.", "Sorry, we don't deliver to your area."],
  "ประโยคหลังมีเงื่อนไข If we can't get it to you by then แปลว่าพนักงานรับประกันไม่ได้ แต่จะพยายาม",
  ["ถ้ารับประกันแล้วไม่ต้องพูดว่า If we can't", "ขัดกับข้อเสนอคืนเงินที่ตามมา และไม่สุภาพ", "ขัดกับที่เพิ่งส่งของมาให้ลูกค้าได้"],
  "ประโยคหลังมี if ... can't → ช่องต้องเป็นคำตอบที่ไม่แน่นอน (can't promise / we'll try)", N)], "dialogue", "conversation_fill")

SC3 = ("Mai: So, did you decide about the exchange programme in Korea?\nTon: Not yet. [9]\nMai: What's holding you back? You've wanted this for ages.\n"
       "Ton: Mainly the cost. The scholarship only covers tuition, not housing. [10]\nMai: Have you looked into the university dorms? They're usually much cheaper than renting.\n"
       "Ton: [11] Apparently there's a waiting list, and international students are last in line.\n"
       "Mai: That's annoying. But you could still apply and see. [12]\nTon: True. I'll fill in the form tonight, just in case.")
add_set("SC3", "ls", "dialogue", SC3, [
 ("D1", 5, 9, "I'm still weighing it up.", ["I've already bought my ticket.", "I decided last month.", "I've never heard of it."],
  "ต้นตอบ Not yet แล้วบอกว่ายังชั่งใจอยู่ (weigh up = ชั่งข้อดีข้อเสีย) ไหมจึงถามว่าอะไรทำให้ลังเล",
  ["ขัดกับ Not yet", "ขัดกับ Not yet", "ขัดกับที่ไหมบอกว่าอยากไปมานาน"], TA, S),
 ("I2", 5, 10, "And Seoul isn't exactly cheap.", ["So money isn't a problem at all.", "Housing there is free for everyone.", "That's why I've already said yes."],
  "ต้นกังวลเรื่องค่าที่พัก จึงเสริมว่าโซลค่าครองชีพไม่ถูกเลย (isn't exactly cheap = แพงพอสมควร)",
  ["ขัดกับ Mainly the cost", "ขัดกับที่ทุนไม่ครอบคลุมค่าที่พัก", "ต้นยังไม่ได้ตัดสินใจ"], "isn't exactly + คำบวก = พูดอ้อม ๆ ว่าตรงข้าม", M),
 ("I2", 6, 11, "I have, but there's a catch.", ["Yes, and I've already got a room there.", "No, I'd rather pay more for a flat.", "They're actually more expensive than renting."],
  "ต้นเคยดูหอแล้ว แต่มีข้อติด (a catch = เงื่อนไขที่เป็นปัญหา) คือคิวยาวและนักศึกษาต่างชาติอยู่ท้ายคิว",
  ["ถ้าได้ห้องแล้วจะไม่มีปัญหาคิวรอ", "ขัดกับที่ต้นกังวลเรื่องเงิน", "ประโยคหลังพูดเรื่องคิว ไม่ใช่ราคา"], TA, M),
 ("I1", 4, 12, "You've got nothing to lose.", ["It's far too late for that.", "You'd better give up on Korea.", "There's no point in trying."],
  "ไหมให้กำลังใจให้สมัครหอไว้ก่อน ต้นตอบ True แล้วจะกรอกฟอร์มคืนนี้",
  ["ขัดกับ you could still apply", "ขัดกับการให้กำลังใจ", "ขัดกับ True. I'll fill in the form"], "สำนวน nothing to lose = ลองไปก็ไม่เสียอะไร", M)], "dialogue", "conversation_fill")

LC = ("Dr Hale: Come in, Pim. [13]\nPim: Yes, it's about my essay. I got a C, and honestly I expected more.\nDr Hale: I understand. [14]\n"
      "Pim: Well, I did a lot of research. I used over twenty sources.\nDr Hale: You certainly did, and that showed. The problem wasn't the amount of research. [15]\n"
      "Pim: What do you mean?\nDr Hale: Most of the essay summarises what other writers think, one after another. [16]\n"
      "Pim: So you're saying I need more of my own argument.\nDr Hale: Exactly. [17] A strong essay uses sources to support a position, not to replace one.\n"
      "Pim: [18] Is it too late to improve this one?\nDr Hale: You can't resubmit it, I'm afraid, but the next essay is worth twice as much. [19]\n"
      "Pim: That would really help. Could I send you an outline next week?\nDr Hale: [20] Just keep it to one page.\nPim: I will. Thanks for being so honest.")
add_set("LC1", "ls", "dialogue", LC, [
 ("D2", 4, 13, "Are you here about the essay results?", ["What did you think of today's lecture?", "When is your next exam?", "Why didn't you hand in your essay?"],
  "พิมตอบ Yes, it's about my essay คำถามจึงต้องเป็น Yes/No เรื่องเรียงความ",
  ["Yes ตอบคำถามความเห็นไม่ได้", "คำตอบไม่ใช่เวลา", "พิมส่งแล้วและได้เกรด C"], TQ, S),
 ("D2", 5, 14, "What makes you feel it deserved more?", ["Let's not talk about grades today.", "A C is the highest grade I give.", "Then you should change your major."],
  "พิมตอบด้วยเหตุผล (I did a lot of research) ช่องจึงถามว่าทำไมคิดว่าควรได้มากกว่านี้",
  ["ขัดกับที่คุยเรื่องเกรดต่อ", "ไม่สมเหตุผล และพิมคงไม่ผิดหวัง", "ไม่สุภาพ และไม่ต่อกับเหตุผลที่พิมให้"], TQ, S),
 ("I2", 6, 15, "It was what you did with it.", ["You didn't use enough sources.", "Your research was far too short.", "It was mainly your spelling."],
  "อาจารย์บอกว่าปัญหาไม่ใช่ปริมาณข้อมูล แต่เป็นวิธีใช้ข้อมูล ซึ่งอธิบายต่อว่าเอาแต่สรุปความเห็นคนอื่น",
  ["ขัดกับ The problem wasn't the amount", "ขัดกับ The problem wasn't the amount", "ขัดกับคำอธิบายที่ตามมาเรื่องการสรุปความคนอื่น"],
  "not A ... → ช่องต้องเป็น B ที่ต่างจาก A และต่อกับคำอธิบายข้างหลัง", N),
 ("I2", 8, 16, "I kept waiting to hear what you thought.", ["That's exactly what a good essay does.", "Your own opinions were far too strong.", "You should have used more quotations."],
  "อาจารย์ติอ้อม ๆ ว่าอ่านแล้วไม่เจอความเห็นของพิมเอง พิมจึงสรุปว่าต้องมี argument ของตัวเองมากขึ้น",
  ["ขัดกับที่อาจารย์กำลังติ", "ตรงข้าม ปัญหาคือแทบไม่มีความเห็นตัวเอง", "การยกคำพูดเพิ่มยิ่งเป็นการสรุปคนอื่นมากขึ้น"],
  "ดูประโยคสรุปของอีกฝ่าย (So you're saying ...) แล้วเลือกตัวที่สื่อความเดียวกันแบบอ้อม ๆ", M),
 ("I2", 6, 17, "The reader wants to know where you stand.", ["The reader wants a list of every source.", "Opinions don't belong in academic essays.", "You should stop reading other writers."],
  "อาจารย์ยืนยันว่าต้องแสดงจุดยืนของตัวเอง (where you stand) และใช้แหล่งข้อมูลสนับสนุนจุดยืนนั้น",
  ["ขัดกับ not to replace one", "ขัดกับ Exactly ที่ยืนยันว่าต้องมีความเห็นตัวเอง", "อาจารย์ยังให้ใช้แหล่งข้อมูลสนับสนุน"], TI, M),
 ("I2", 6, 18, "That makes a lot of sense.", ["So the research was the problem after all.", "Then I'll just add more sources.", "I see, so my grade will be changed."],
  "พิมยอมรับคำแนะนำ แล้วถามต่อว่ายังแก้งานนี้ทันไหม",
  ["อาจารย์บอกแล้วว่าปัญหาไม่ใช่ปริมาณการค้นคว้า", "เข้าใจผิด ปัญหาไม่ใช่จำนวนแหล่งข้อมูล", "ขัดกับที่พิมถามต่อว่าสายไปไหมที่จะแก้"],
  "ตัดตัวเลือกที่แสดงว่าผู้พูดเข้าใจผิด เหลือตัวที่รับคำแนะนำ", N),
 ("I3", 4, 19, "I'm happy to look at a plan before you start.", ["So this grade doesn't matter at all.", "Don't ask anyone for help with it.", "I won't be marking that one, though."],
  "อาจารย์เสนอช่วยดูโครงงานก่อนเขียน พิมจึงตอบ That would really help และขอส่ง outline",
  ["อาจารย์ไม่ได้บอกว่าเกรดนี้ไม่สำคัญ", "ขัดกับ That would really help", "ไม่ใช่ข้อเสนอที่ช่วยพิม"], "ประโยคหลังตอบ That would really help → ช่องเป็นข้อเสนอช่วยเหลือ", S),
 ("I1", 6, 20, "By all means.", ["I'd rather you didn't.", "It's too late for that.", "Only if it's ten pages long."],
  "By all means = ได้เลย ยินดี อาจารย์อนุญาตแล้วเสริมว่าขอแค่หน้าเดียว",
  ["ขัดกับ Just keep it to one page", "ขัดกับที่อาจารย์เพิ่งเสนอช่วย", "ขัดกับ one page"], "สำนวนตอบรับ: By all means / Go ahead / Sure thing", M)], "dialogue", "conversation_fill")

# ============================================================ Part 2 reading (21-60)
TD = "scan หาคำสำคัญจากคำถาม อ่านแค่ประโยคนั้น"
AD1 = ("NORTHGATE STUDY HUB – Quiet space, 24 hours a day\n\nTired of noisy cafés and crowded libraries? Northgate Study Hub offers silent desks, group rooms and "
       "high-speed Wi-Fi just five minutes' walk from the university gate.\n\n• Day pass: 120 baht (8 a.m.–8 p.m.)\n• Night pass: 90 baht (8 p.m.–8 a.m.)\n"
       "• 10-visit card: 900 baht – valid for 60 days, any time of day\n\nGroup rooms (up to 6 people) cost an extra 50 baht per hour and must be booked at least "
       "24 hours in advance. Food is allowed in the lounge only. During the exam period (1–20 March), the 10-visit card is not available for purchase, so buy yours early!")
add_set("AD1", "ra", "advertisement", AD1, [
 ("A1", 3, "What is being advertised?", "A place where people can study", ["A café that serves late-night food", "A university library", "A company that rents out laptops"],
  "หัวโฆษณาและประโยคแรก: พื้นที่อ่านหนังสือเงียบ ๆ เปิด 24 ชั่วโมง",
  ["โฆษณาบอกว่าดีกว่าคาเฟ่ที่เสียงดัง", "อยู่ใกล้มหาวิทยาลัย แต่ไม่ใช่ห้องสมุดของมหาวิทยาลัย", "ไม่ได้พูดถึงการเช่าคอมพิวเตอร์"], "หัวโฆษณา + ประโยคแรก = สิ่งที่ขาย", ST),
 ("A4", 5, "A student wants to study there from 9 a.m. to 5 p.m. on ten days in April. What is the cheapest way to pay?", "Buy one 10-visit card",
  ["Buy ten day passes", "Buy ten night passes", "Buy five day and five night passes"],
  "บัตร 10 ครั้ง 900 บาท ใช้ได้ทุกเวลาภายใน 60 วัน ถูกกว่าบัตรรายวัน 10 ใบ (1,200 บาท) และเดือนเมษายนไม่ใช่ช่วงงดขาย",
  ["10 × 120 = 1,200 บาท แพงกว่า", "ราคาเท่ากัน แต่บัตรกลางคืนใช้ได้แค่ 2 ทุ่ม–8 โมงเช้า ไม่ตรงเวลาที่ต้องการ", "บัตรกลางคืนใช้ช่วงกลางวันไม่ได้"],
  "คำนวณราคาแล้วเช็กเงื่อนไขเวลา ตัวเลือกที่ราคาเท่ากันมักผิดเงื่อนไข", ST),
 ("A5", 5, "What can be inferred about the 10-visit card?", "It costs less per visit than a day pass.",
  ["It can only be used at night.", "It can be bought at any time of year.", "It includes free use of group rooms."],
  "900 ÷ 10 = 90 บาทต่อครั้ง ถูกกว่าบัตรรายวัน 120 บาท",
  ["any time of day = ใช้ได้ทุกเวลา", "ช่วง 1–20 มีนาคมไม่ขาย", "ห้องกลุ่มต้องจ่ายเพิ่ม 50 บาทต่อชั่วโมง"], "อนุมานจากตัวเลข: หารราคาต่อครั้งแล้วเทียบ", ST),
 ("A5", 6, "Why does the advertisement tell readers to \"buy yours early\"?", "The card will not be on sale in early March.",
  ["Prices will rise after the exam period.", "Only a few cards are left in stock.", "The hub will close during the exams."],
  "ประโยคก่อนหน้าบอกว่าช่วงสอบ 1–20 มีนาคมงดขายบัตร 10 ครั้ง จึงควรซื้อไว้ก่อน",
  ["ไม่ได้พูดถึงการขึ้นราคา", "ไม่ได้บอกว่าบัตรใกล้หมด", "เปิด 24 ชั่วโมง แค่งดขายบัตร"], "so + คำแนะนำ → เหตุผลอยู่ในส่วนก่อน so", ST)],
 "", {"A1": "detail", "A4": "detail_number", "A5": "inference"})

AD2 = ("PART-TIME RESEARCH ASSISTANT WANTED\nFaculty of Public Health – Air Quality Project\n\nWe are looking for a reliable undergraduate to help collect and enter data "
       "for a six-month study of air pollution near schools in Chiang Mai.\n\nDuties: visiting three schools twice a week to check air sensors; entering readings into a "
       "spreadsheet; occasionally helping with interviews with teachers.\n\nRequirements: second-year student or above; basic Excel skills; own motorbike and licence. "
       "Knowledge of Northern Thai is an advantage but not essential.\n\nPay: 180 baht per hour (around 10 hours a week). Travel costs are reimbursed.\n\n"
       "Apply by e-mail with a short CV and your class timetable by 30 June. Only shortlisted applicants will be contacted.")
add_set("AD2", "ra", "advertisement", AD2, [
 ("A1", 3, "What is the main purpose of the advertisement?", "To find a student to help with research",
  ["To invite schools to join a study", "To advertise a course in data science", "To warn people about air pollution"],
  "หัวประกาศ: รับสมัครผู้ช่วยวิจัย (Research Assistant Wanted)",
  ["โรงเรียนเป็นสถานที่เก็บข้อมูล ไม่ได้ถูกเชิญ", "ไม่ใช่การเปิดคอร์ส", "มลพิษเป็นหัวข้อวิจัย ไม่ใช่จุดประสงค์ของประกาศ"], "หัวประกาศ = จุดประสงค์", ST),
 ("A1", 4, "Which applicant meets ALL the requirements?", "A third-year student with Excel skills, a motorbike and a licence",
  ["A first-year student who has a motorbike and uses Excel", "A fourth-year student who speaks Northern Thai but cannot drive", "A second-year student with a licence who has never used Excel"],
  "ต้องเป็นปี 2 ขึ้นไป ใช้ Excel ได้ มีมอเตอร์ไซค์และใบขับขี่ ตัวเลือกนี้ครบทุกข้อ",
  ["ปี 1 ยังไม่ถึงเกณฑ์", "ขับรถไม่ได้ และภาษาเหนือเป็นแค่ข้อได้เปรียบ", "ไม่มีทักษะ Excel"],
  "ข้อ ALL: ทำรายการเงื่อนไขก่อน แล้วตัดตัวเลือกที่ขาดข้อใดข้อหนึ่ง", N),
 ("A5", 5, "The phrase \"an advantage but not essential\" means that Northern Thai is", "helpful but not required",
  ["required for all applicants", "not allowed during interviews", "more important than Excel"],
  "an advantage = ข้อได้เปรียบ not essential = ไม่จำเป็น",
  ["ตรงข้ามกับ not essential", "ไม่มีข้อห้าม", "Excel เป็นเงื่อนไขบังคับ จึงสำคัญกว่า"], "แปลทีละส่วน: advantage (+) but not essential (−)", M, "word_in_context"),
 ("A5", 7, "Why do applicants most likely need to send their class timetable?", "To show when they can visit the schools",
  ["To show how good their grades are", "So the faculty can choose their courses", "Because the pay depends on their classes"],
  "งานต้องไปโรงเรียนสัปดาห์ละสองครั้ง คณะจึงต้องรู้ว่าผู้สมัครว่างช่วงไหน",
  ["ตารางเรียนไม่ได้บอกเกรด", "คณะไม่ได้เลือกวิชาให้", "ค่าจ้างคิดรายชั่วโมง ไม่เกี่ยวกับวิชาที่เรียน"],
  "อนุมาน: โยงสิ่งที่ขอ (timetable) กับหน้าที่งาน (visit twice a week)", ST)],
 "", {"A1": "detail", "A5": "inference"})

RV = ("Book review: The Quiet Hour by Dana Whitlock\n\nWhitlock's argument is simple enough to fit on a postcard: we are drowning in noise, and we have forgotten how to be "
      "bored. Her new book spends 300 pages repeating it. That is not to say the book lacks value. The early chapters, in which she describes a month spent without a phone in "
      "a small fishing village, are genuinely moving, and her account of how children's attention spans have changed is carefully researched and worrying.\n\n"
      "The trouble begins when Whitlock moves from describing the problem to solving it. Her advice – switch off notifications, take walks, keep a notebook – will surprise "
      "nobody who has read a magazine in the past decade. And her claim that \"one quiet hour a day can cure modern anxiety\" is the kind of promise the rest of the book seems "
      "too intelligent to make.\n\nStill, readers who have never questioned their screen habits may find it a useful wake-up call. Everyone else can safely read the first half and stop.")
add_set("RV1", "ra", "review", RV, [
 ("A2", 6, "What is the reviewer's overall opinion of the book?", "Parts are valuable, but it has clear weaknesses.",
  ["It is the best book on the subject so far.", "It is badly researched from start to finish.", "It is too difficult for most readers."],
  "ชมครึ่งแรก (moving, carefully researched) แต่ติว่ายาวซ้ำ และคำแนะนำไม่ใหม่",
  ["ไม่มีคำชมระดับนี้ และติหลายจุด", "บอกว่าส่วนเรื่องเด็กค้นคว้าอย่างดี", "ไม่ได้บอกว่ายาก"], "รีวิวแบบผสม: หาคำชม + คำติ (That is not to say / The trouble / Still)", ST),
 ("A5", 6, "The phrase \"simple enough to fit on a postcard\" suggests that the argument is", "easy to sum up in a few words",
  ["too personal to share publicly", "written mainly for travellers", "difficult for readers to believe"],
  "โปสการ์ดเขียนได้ไม่กี่คำ แปลว่าแนวคิดสรุปสั้น ๆ ได้ และผู้รีวิวบอกต่อว่าหนังสือยาว 300 หน้าพูดซ้ำแค่เรื่องนี้",
  ["โปสการ์ดในที่นี้ใช้เปรียบขนาด ไม่ใช่ความเป็นส่วนตัว", "แปลตรงตัวเกินไป", "ไม่ได้พูดถึงความน่าเชื่อ"], "สำนวนเปรียบเทียบ: ถามว่าภาพนั้นสื่อคุณสมบัติอะไร (โปสการ์ด = สั้น)", M, "word_in_context"),
 ("A2", 5, "According to the reviewer, which part of the book is most successful?", "The account of a month without a phone",
  ["The practical advice in the second half", "The promise about curing anxiety", "The list of useful magazines"],
  "The early chapters ... are genuinely moving = ประทับใจจริง ๆ",
  ["ผู้รีวิวบอกว่าไม่ใหม่", "ผู้รีวิวติว่าเป็นคำสัญญาที่เกินจริง", "นิตยสารถูกพูดถึงเพื่อติ ไม่ได้มีรายการ"], "หาคำชมที่แรงที่สุด (genuinely moving)", ST),
 ("A5", 6, "Why does the reviewer say the advice \"will surprise nobody who has read a magazine in the past decade\"?", "To suggest the advice is not original",
  ["To recommend reading magazines instead", "To show the advice is too difficult", "To praise the author's magazine work"],
  "ไม่มีใครแปลกใจ = เป็นคำแนะนำที่ทุกคนเคยได้ยินแล้ว ไม่ใหม่",
  ["ไม่ได้แนะนำให้อ่านนิตยสาร", "คำแนะนำง่ายมาก ไม่ใช่ยาก", "ไม่ได้พูดถึงงานนิตยสารของผู้เขียน"], "จุดประสงค์ของประโยค: อยู่ในย่อหน้า The trouble → เป็นการติ", ST),
 ("A5", 8, "What does the reviewer imply in the final sentence?", "The book's second half adds little of value.",
  ["Most readers will not finish the first half.", "The book should be read at least twice.", "Only experts will enjoy the second half."],
  "อ่านครึ่งแรกแล้วหยุดได้อย่างปลอดภัย = ครึ่งหลังไม่ได้ให้อะไรเพิ่ม",
  ["ผู้รีวิวแนะนำให้อ่านครึ่งแรก", "ตรงข้าม ให้หยุดครึ่งทาง", "ไม่ได้พูดถึงผู้เชี่ยวชาญ"], "safely ... stop = ไม่เสียอะไรถ้าไม่อ่านต่อ → ส่วนที่เหลือไม่มีค่า", M)],
 "", {"A2": "attitude", "A5": "inference"})

NW = ("Four-Day Week Trial for Rural Schools Divides Parents\n\nNAN – Twelve rural secondary schools in Nan province will move to a four-day teaching week from next "
      "semester under a two-year pilot approved by the provincial education office on Monday. Pupils will attend classes from Monday to Thursday, with slightly longer "
      "school days, while Fridays will be used for optional sports, tutoring and teacher training.\n\nOfficials say the change is intended to cut transport costs and reduce "
      "teacher burnout, citing a recent survey in which nearly 60 percent of local teachers reported working more than 55 hours a week. Supporters also point to similar "
      "schemes abroad, where attendance reportedly improved.\n\nNot everyone is convinced. Some parents who work on Fridays fear they will have to pay for childcare, and a "
      "local pupils' association has questioned whether longer days will simply leave students too tired to concentrate in afternoon lessons. \"Nobody asked us,\" said one "
      "Year 10 student.\n\nThe education office says it will publish attendance and test results after each semester and that schools may leave the scheme early if results fall.")
add_set("NW1", "ra", "news", NW, [
 ("A3", 5, "What is the news mainly about?", "A shorter school week and mixed reactions to it",
  ["The closing of twelve rural schools", "A survey on teachers' working hours", "A new sports programme for pupils"],
  "พาดหัวและย่อหน้าแรก: ทดลองเรียน 4 วัน และย่อหน้าต่อมาเล่าทั้งฝ่ายหนุนและฝ่ายค้าน",
  ["โรงเรียนไม่ได้ปิด แค่ลดวันเรียน", "แบบสำรวจเป็นแค่เหตุผลประกอบ", "กีฬาเป็นแค่กิจกรรมวันศุกร์"], "พาดหัว + ย่อหน้าแรก = ใจความหลัก ระวังตัวเลือกที่เป็นรายละเอียด", ST),
 ("A1", 4, "According to the article, what will happen on Fridays?", "Pupils can choose whether to join activities.",
  ["Normal lessons will run for fewer hours.", "Schools will be completely closed.", "Teachers will give weekly exams."],
  "optional sports, tutoring = กิจกรรมไม่บังคับ นักเรียนเลือกเองได้",
  ["เรียนปกติแค่จันทร์–พฤหัส", "ยังมีกิจกรรมและการอบรมครูที่โรงเรียน", "ไม่ได้พูดถึงการสอบ"], "optional = เลือกได้ ไม่บังคับ", M),
 ("A5", 5, "The word \"burnout\" in paragraph 2 is closest in meaning to", "exhaustion caused by overwork",
  ["a fire in a school building", "the loss of a teaching job", "a lack of proper training"],
  "ประโยคถัดมายกผลสำรวจว่าครูทำงานเกิน 55 ชั่วโมงต่อสัปดาห์ จึงหมายถึงความเหนื่อยล้าจากงานหนัก",
  ["แปลตรงตัวจาก burn", "ไม่มีใครตกงาน", "ไม่ได้พูดถึงการขาดการอบรม"], "หาหลักฐานในประโยคถัดไป (55 hours a week)", M, "word_in_context"),
 ("A5", 7, "Why does the writer include the quotation \"Nobody asked us\"?", "To show some pupils feel left out of the decision",
  ["To prove the teachers' survey was never done", "To suggest that pupils support the change", "To explain why the trial was approved"],
  "อยู่ในย่อหน้า Not everyone is convinced นักเรียนบ่นว่าไม่มีใครถามความเห็น",
  ["แบบสำรวจเป็นของครู และไม่มีหลักฐานว่าไม่ได้ทำ", "อยู่ฝั่งคนที่ไม่เห็นด้วย", "เหตุผลที่อนุมัติอยู่ย่อหน้า 2"], "คำพูดที่ยกมาสนับสนุนประโยคหัวย่อหน้า (Not everyone is convinced)", ST),
 ("A5", 7, "Which statement is supported by the article?", "The trial could end before two years have passed.",
  ["All schools in Nan will change from next semester.", "Parents who work on Fridays support the plan.", "Similar schemes abroad have lowered attendance."],
  "schools may leave the scheme early if results fall = ออกก่อนกำหนดได้",
  ["มีแค่ 12 โรงเรียน", "ผู้ปกครองกลุ่มนี้กังวลเรื่องค่าดูแลลูก", "ข่าวบอกว่า attendance improved"], "ข้อ supported: หาหลักฐานทีละตัวเลือก ระวังคำ All", N)],
 "", {"A1": "detail", "A3": "main_idea_purpose", "A5": "inference"})

GR1 = ("A student union surveyed 1,200 undergraduates about their average monthly spending. Its report argued that rising housing costs are \"squeezing\" other areas of "
       "student life, although spending in one category grew even faster than rent.")
GR1_T = {"type": "table", "title": "Average Monthly Spending per Student (baht)", "columns": ["Category", "2024", "2026"],
         "rows": [["Rent", "4,000", "4,800"], ["Food", "3,500", "3,850"], ["Transport", "1,200", "1,080"], ["Mobile & internet", "400", "600"], ["Leisure", "1,500", "1,200"]]}
TT = "ข้อ TRUE กับตาราง: เทียบตัวเลขทุกตัวในตัวเลือก ระวังคำ more / less / smallest"
add_set("GR1", "rg", "text", GR1, [
 ("G3", 6, "Which category increased by the largest percentage?", "Mobile & internet", ["Rent", "Food", "Leisure"],
  "Mobile & internet 400 → 600 เพิ่ม 50% (ข้อความก็บอกว่ามีหมวดหนึ่งโตเร็วกว่าค่าเช่า)",
  ["เพิ่มมากที่สุดเป็นบาท (800) แต่เป็น 20%", "เพิ่ม 10%", "ลดลง 20%"], "เปอร์เซ็นต์ ≠ จำนวนบาท: หารส่วนต่างด้วยค่าปีแรก", N),
 ("G3", 6, "By what percentage did rent rise between 2024 and 2026?", "20%", ["about 17%", "8%", "80%"],
  "(4,800 − 4,000) ÷ 4,000 = 800 ÷ 4,000 = 20%",
  ["หารด้วยค่าปีหลัง (4,800) ผิดฐาน", "เอา 800 ไปเทียบผิดหลัก", "เลื่อนจุดทศนิยมผิด"], "เปอร์เซ็นต์การเปลี่ยนแปลง = ส่วนต่าง ÷ ค่าปีแรก", S),
 ("G4", 5, "Which figures best support the report's claim that rent is \"squeezing\" other areas?", "The falls in transport and leisure",
  ["The rises in food and leisure", "The rises in rent and food", "The fall in mobile & internet"],
  "ค่าเช่าสูงขึ้นแล้วหมวดอื่นถูกบีบให้ลด: transport 1,200 → 1,080 และ leisure 1,500 → 1,200",
  ["leisure ลดลง ไม่ได้เพิ่ม", "หมวดที่เพิ่มไม่ได้แสดงการถูกบีบ", "mobile เพิ่มขึ้น"], "squeeze = บีบให้เล็กลง → หาแถวที่ลดลง", ST),
 ("G3", 7, "Roughly what share of total monthly spending went on rent in 2026?", "about 40%", ["about 30%", "about 50%", "about 60%"],
  "รวมปี 2026 = 11,530 บาท ค่าเช่า 4,800 ÷ 11,530 ≈ 42%",
  ["ต่ำเกินไป", "ต้องมีค่าเช่าประมาณ 5,800 บาทจึงจะถึง 50%", "สูงเกินไปมาก"], "รวมทั้งคอลัมน์ก่อน แล้วหารแบบประมาณ", S),
 ("G5", 7, "Which statement is TRUE?", "Total spending rose by less than 1,000 baht.",
  ["Food spending rose by more baht than rent.", "Leisure spending fell by 200 baht.", "Transport was the smallest category in both years."],
  "รวม 10,600 → 11,530 เพิ่ม 930 บาท",
  ["อาหารเพิ่ม 350 ค่าเช่าเพิ่ม 800", "ลดลง 300", "Mobile & internet น้อยที่สุดทั้งสองปี"], TT, N)],
 "", {"G3": "graphic_calculation", "G4": "graphic_text_link", "G5": "true_statement"}, graphic=GR1_T)

GR2 = ("A university asked 800 students – 200 from each year group – where they most often study. The library director admitted that \"the library loses students as they "
       "move through university\", but argued that this reflected changes in how older students work rather than any problem with the library itself.")
GR2_T = {"type": "table", "title": "Where Students Most Often Study (% of each year group)", "columns": ["Location", "Year 1", "Year 2", "Year 3", "Year 4"],
         "rows": [["Library", "45", "38", "30", "22"], ["Dormitory / home", "30", "32", "35", "33"], ["Café", "15", "18", "20", "20"], ["Faculty study room", "10", "12", "15", "25"]]}
add_set("GR2", "rg", "text", GR2, [
 ("G3", 4, "How many Year 1 students said they most often study in the library?", "90", ["45", "22", "180"],
  "ตารางเป็นเปอร์เซ็นต์ ปี 1 มี 200 คน → 45% × 200 = 90 คน",
  ["เป็นเปอร์เซ็นต์ ไม่ใช่จำนวนคน", "เป็นเปอร์เซ็นต์ของปี 4", "คิดจาก 400 คน"], "ดูหน่วยในชื่อตาราง (%) แล้วแปลงเป็นจำนวนคนด้วยข้อมูลในข้อความ", S),
 ("G2", 6, "Which location's share rose from each year group to the next?", "Faculty study room", ["Café", "Dormitory / home", "Library"],
  "10 → 12 → 15 → 25 เพิ่มขึ้นทุกปี",
  ["ปี 3 และปี 4 เท่ากัน (20) ไม่ได้เพิ่ม", "ลดจาก 35 เป็น 33 ในปี 4", "ลดลงทุกปี"], "เช็กทุกช่องในแถว ระวังช่องที่เท่ากัน", N),
 ("G2", 6, "In which year group did dormitory / home FIRST become more popular than the library?", "Year 3", ["Year 1", "Year 2", "Year 4"],
  "ปี 3: หอพัก/บ้าน 35 มากกว่าห้องสมุด 30 เป็นครั้งแรก",
  ["ห้องสมุด 45 มากกว่า", "ห้องสมุด 38 มากกว่า 32", "หอพักมากกว่าจริง แต่ไม่ใช่ครั้งแรก"], "คำว่า FIRST: ไล่จากซ้ายไปขวาแล้วหยุดที่ช่องแรกที่ตรงเงื่อนไข", N),
 ("G4", 6, "Which figures best support the director's statement that \"the library loses students\"?", "Its share falls from 45% to 22%.",
  ["Café use is equal in Years 3 and 4.", "Dormitory / home is top in Year 3.", "Faculty rooms are least used in Year 1."],
  "ห้องสมุดลดลงทุกปีจาก 45% เหลือ 22% ตรงกับคำว่า loses students",
  ["จริง แต่ไม่ได้พูดถึงห้องสมุด", "จริง แต่ไม่แสดงการเปลี่ยนแปลงของห้องสมุดตามชั้นปี", "จริง แต่ไม่ได้พูดถึงห้องสมุด"],
  "ข้อ support: ตัวเลือกอาจจริงทุกข้อ ให้เลือกตัวที่ตรงกับคำกล่าวที่สุด", ST),
 ("G5", 7, "Which statement is TRUE?", "In Year 4, the faculty study room beat the library.",
  ["Café use doubled between Years 1 and 4.", "About half of Year 2 students studied at home.", "Fewer than 40 Year 4 students chose the library."],
  "ปี 4: ห้องเรียนคณะ 25% มากกว่าห้องสมุด 22%",
  ["15 → 20 ไม่ถึงสองเท่า", "32% ไม่ใช่ครึ่ง", "22% × 200 = 44 คน มากกว่า 40"], TT, N)],
 "", {"G2": "graphic_detail", "G3": "graphic_calculation", "G4": "graphic_text_link", "G5": "true_statement"}, graphic=GR2_T)

LA1 = ("[1] On a summer afternoon in Bangkok, the temperature on a busy road can be several degrees higher than in a leafy park only a kilometre away. This difference is not "
       "an accident of weather. It is the result of what scientists call the urban heat island effect: the tendency of cities to trap and generate heat in ways that the "
       "surrounding countryside does not. As more of the world's population moves into cities, understanding this effect has become less a matter of academic curiosity "
       "and more a matter of public health.\n\n"
       "[2] Several factors combine to produce the effect. Dark surfaces such as asphalt roads and roofs absorb most of the sunlight that falls on them and release it slowly "
       "as heat, often long after sunset. Tall buildings block wind that might otherwise carry warm air away, and they reflect heat back and forth between their walls. Air "
       "conditioners, cars and factories add heat of their own. Perhaps most importantly, cities have replaced soil and plants with concrete. In the countryside, plants "
       "release water through their leaves, a process that cools the air in much the same way that sweat cools the skin. Concrete offers no such relief.\n\n"
       "[3] The consequences go far beyond discomfort. During heatwaves, death rates rise sharply, especially among elderly people and those with heart or lung conditions. "
       "Because heat islands are strongest at night, residents of the hottest neighbourhoods may get little chance to recover from the heat of the day. Energy use climbs "
       "as people run air conditioners for longer, which adds both to electricity bills and to the waste heat pumped into the streets – a cycle that is difficult to break. "
       "The burden is rarely shared equally: poorer districts tend to have fewer trees, more densely packed housing and less money for cooling.\n\n"
       "[4] Fortunately, the effect can be reduced, and some of the most promising solutions are surprisingly low-tech. Painting roofs white or light grey allows them to "
       "reflect sunlight rather than absorb it; studies in several cities have found that \"cool roofs\" can lower the temperature inside top-floor rooms by two or three "
       "degrees. Planting trees along streets provides shade and moisture at the same time. Medellín, in Colombia, turned dozens of roads and waterways into \"green "
       "corridors\" and reported falls in local temperatures of around two degrees within a few years.\n\n"
       "[5] Such projects are not without difficulties, however. Trees take years to grow, need water during dry seasons and compete for space with roads, power lines and "
       "car parks. White roofs can cause glare for neighbours in taller buildings, and in cooler climates they may slightly increase heating costs in winter. Critics also "
       "warn that greening projects can raise property values so much that the low-income residents they were meant to help are eventually priced out of their own "
       "neighbourhoods.\n\n"
       "[6] None of these problems is a reason to do nothing. Rather, they suggest that cooling a city is as much a question of planning as of technology. The most "
       "successful schemes have involved residents from the start, choosing locally suitable trees and protecting affordable housing alongside new parks. As summers grow "
       "hotter, cities that treat shade as a basic public service, like clean water or street lighting, are likely to be the ones that remain liveable.")
TL = "บทความยาว: อ่านคำถามก่อน จดใจความรายย่อหน้า แล้วตอบข้อภาพรวมท้ายสุด"
add_set("LA1", "rl", "article", LA1, [
 ("L2", 6, "Which of the following best states the main idea of the passage?", "Cities trap heat in harmful ways, but good planning can reduce it.",
  ["White roofs are the most effective way to cool any city.", "The countryside is becoming as hot as the city.", "Heat islands mainly affect people who own air conditioners."],
  "ย่อหน้า 1–3 อธิบายสาเหตุและผลเสีย ย่อหน้า 4–6 เสนอทางแก้และสรุปว่าต้องวางแผนให้ดี",
  ["เป็นแค่ตัวอย่างหนึ่ง และย่อหน้า 5 บอกข้อเสียของหลังคาขาว", "บทความบอกว่าชนบทเย็นกว่า", "คนจนที่มีเงินซื้อแอร์น้อยได้รับผลกระทบมากกว่า"], TL, ST),
 ("L1", 4, "According to paragraph 2, how do plants help to cool the air?", "By releasing water through their leaves",
  ["By blocking the wind between buildings", "By reflecting sunlight back into the sky", "By absorbing heat and releasing it at night"],
  "plants release water through their leaves, a process that cools the air",
  ["ตึกสูงเป็นตัวบังลม และนั่นทำให้ร้อนขึ้น", "หลังคาสีขาวสะท้อนแสง (ย่อหน้า 4)", "เป็นคุณสมบัติของพื้นผิวสีเข้ม"], "อ่านเฉพาะย่อหน้าที่ระบุ ระวังตัวเลือกที่ยกมาจากประโยคอื่น", ST),
 ("L6", 8, "In paragraph 3, \"a cycle that is difficult to break\" refers to the way that", "cooling buildings creates heat that increases the need for cooling",
  ["heatwaves return to the city every summer", "electricity companies raise their prices each year", "elderly people cannot recover from the heat at night"],
  "เปิดแอร์นานขึ้น → ปล่อยความร้อนออกสู่ถนน → ร้อนขึ้นอีก → ต้องเปิดแอร์มากขึ้น วนเป็นวงจร",
  ["ไม่ได้พูดถึงฤดูร้อนที่วนกลับมา", "ค่าไฟสูงขึ้นเพราะใช้มากขึ้น ไม่ใช่เพราะบริษัทขึ้นราคา", "อยู่ในประโยคก่อนหน้า ไม่ใช่วงจรนี้"],
  "คำอ้างอิงหลังขีด (–) ชี้กลับไปที่ทั้งประโยคหน้า หาว่าอะไรวนกลับมาเป็นเหตุของตัวเอง", M, "word_in_context"),
 ("L5", 7, "What can be inferred from paragraph 3 about heat and inequality?", "People with the least money may face the greatest heat risk.",
  ["Wealthy districts are hotter because they use more air conditioning.", "Poorer districts have reduced the effect by planting trees.", "Heat affects every resident of a city to the same degree."],
  "ย่านคนจนมีต้นไม้น้อย บ้านแออัด และมีเงินซื้อความเย็นน้อย จึงเสี่ยงมากที่สุด",
  ["บทความไม่ได้บอกว่าย่านรวยร้อนกว่า", "ย่านคนจนมีต้นไม้น้อยกว่า", "ขัดกับ rarely shared equally"], "อนุมาน: รวมรายละเอียดหลายข้อในประโยคเดียวเป็นข้อสรุป", ST),
 ("L3", 7, "What is the main purpose of paragraph 5?", "To point out drawbacks of the solutions in paragraph 4",
  ["To introduce a new cause of urban heat islands", "To argue that cities should stop planting trees", "To give more evidence that cool roofs work"],
  "Such projects are not without difficulties = ทางแก้ในย่อหน้า 4 ก็มีข้อเสีย แล้วไล่ข้อเสียของต้นไม้และหลังคาขาว",
  ["สาเหตุอยู่ย่อหน้า 2", "ย่อหน้า 6 บอกว่าไม่ใช่เหตุผลที่จะไม่ทำอะไร", "ตรงข้าม พูดถึงข้อเสียของหลังคาขาว"],
  "หน้าที่ของย่อหน้า: ประโยคแรก + คำเชื่อม (however) บอกว่าย่อหน้านี้ทำอะไรกับย่อหน้าก่อน", ST, "paragraph_function"),
 ("L4", 8, "Which statement best reflects the writer's view in the final paragraph?", "Keeping cities cool should be treated as an essential public duty.",
  ["Technology alone will soon solve the problem.", "The problems in paragraph 5 make greening too risky.", "Only wealthy cities can afford to fight urban heat."],
  "ผู้เขียนเปรียบร่มเงาเป็นบริการสาธารณะพื้นฐานเหมือนน้ำสะอาดและไฟถนน",
  ["ผู้เขียนบอกว่าเป็นเรื่องการวางแผนพอ ๆ กับเทคโนโลยี", "None of these problems is a reason to do nothing", "ทางแก้หลายอย่างราคาถูก (low-tech) และไม่ได้พูดถึงเมืองรวย"],
  "ทัศนคติ: ดูการเปรียบเทียบและคำตัดสินท้ายบท (a basic public service)", ST)],
 "", {"L1": "detail", "L2": "main_idea_purpose", "L3": "paragraph_function", "L4": "attitude", "L5": "inference", "L6": "word_in_context"}, title="Why cities are hotter")

LA2 = ("[1] For much of the twentieth century, parents were often warned that raising a child with two languages would cause confusion and slow the child's development. "
       "By the early 2000s, the story had been turned on its head. A series of widely reported studies suggested that bilingual people performed better on tasks requiring "
       "\"executive control\" – the mental skills we use to ignore distractions, switch between activities and keep information in mind. Speaking two languages, it seemed, "
       "was a kind of daily workout for the brain.\n\n"
       "[2] The explanation sounded convincing. A bilingual speaker, researchers argued, must constantly keep one language quiet while using the other, choosing \"perro\" "
       "rather than \"dog\", for instance, in a conversation in Spanish. This constant practice in suppressing the unwanted word was thought to strengthen the brain's general "
       "ability to manage competing demands. Some studies went further, reporting that lifelong bilinguals developed symptoms of dementia several years later than people who "
       "spoke only one language.\n\n"
       "[3] Yet as the number of studies grew, the picture became less clear. Many of the early experiments had involved fairly small groups, sometimes fewer than thirty "
       "people, and small studies are more likely to produce striking results by chance. When larger teams tried to repeat them with hundreds or even thousands of "
       "participants, the advantage frequently shrank or disappeared altogether. One review of the research found that studies reporting a bilingual advantage were "
       "considerably more likely to be published than those that found no difference – a pattern suggesting that the published evidence gave an overly flattering impression.\n\n"
       "[4] There is also the problem of comparison. Bilingual and monolingual groups often differ in ways that have nothing to do with language. In some studies, the "
       "bilingual participants were immigrants who had moved countries, an experience that may itself require flexibility and determination. In others, they came from "
       "wealthier families with better access to education. Separating the effect of a second language from the effects of income, culture and schooling has proved "
       "extremely difficult, and critics argue that some apparent advantages may have been produced by these hidden differences rather than by bilingualism.\n\n"
       "[5] None of this means that learning a second language is worthless. Even researchers who doubt the mental advantage agree that bilingualism brings obvious "
       "benefits: it opens doors to other cultures, to wider job opportunities and to friendships that would otherwise be impossible. The debate is narrower than headlines "
       "sometimes suggest. It concerns whether speaking two languages makes people better at tasks that have nothing to do with language, such as ignoring a flashing light "
       "on a computer screen.\n\n"
       "[6] For now, the most honest answer may be that any such advantage, if it exists, is smaller and less reliable than was once believed. That conclusion is less "
       "exciting than the claim that two languages build a better brain, and it is unlikely to make headlines. But it is a useful reminder of how science corrects itself: "
       "not through a single dramatic discovery, but through the slow, often unglamorous work of checking whether the first results can be repeated.")
add_set("LA2", "rl", "article", LA2, [
 ("L2", 6, "What is the passage mainly about?", "Why a popular claim about bilingualism now looks doubtful",
  ["How children should be taught a second language", "Why bilinguals are less likely to develop dementia", "The difficulty of learning Spanish as an adult"],
  "บทความเล่าว่าเคยเชื่อว่าสองภาษาทำให้สมองดีขึ้น แล้วอธิบายว่าทำไมหลักฐานอ่อนลง (ย่อหน้า 3–4) และสรุปในย่อหน้า 6",
  ["ไม่ได้สอนวิธีสอนภาษา", "เป็นแค่ข้ออ้างในย่อหน้า 2 ที่ถูกตั้งคำถาม", "ภาษาสเปนเป็นแค่ตัวอย่าง"], TL, ST),
 ("L1", 6, "According to paragraph 2, why was bilingualism thought to train the brain?", "Speakers constantly hold back one language while using the other.",
  ["Speakers must learn twice as many grammar rules.", "Speakers usually have to move between countries.", "Speakers spend more time reading than others."],
  "must constantly keep one language quiet while using the other = ต้องกดอีกภาษาไว้ตลอด",
  ["ไม่ได้พูดถึงกฎไวยากรณ์", "การย้ายประเทศอยู่ย่อหน้า 4 และเป็นข้อโต้แย้ง ไม่ใช่คำอธิบาย", "ไม่ได้พูดถึงการอ่าน"], "อ่านเฉพาะย่อหน้าที่ระบุ จับคำ keep ... quiet = hold back", ST),
 ("L5", 7, "The writer mentions studies with \"fewer than thirty people\" in order to", "suggest why some early results may be unreliable",
  ["show that bilingual speakers are rare", "prove that the bilingual advantage is real", "criticise studies that used too many people"],
  "ประโยคเดียวกันบอกว่างานวิจัยกลุ่มเล็กมีโอกาสได้ผลน่าตื่นเต้นโดยบังเอิญ",
  ["กลุ่มเล็กเพราะการออกแบบงานวิจัย ไม่ใช่เพราะคนสองภาษาหายาก", "ตรงข้าม ใช้เพื่อตั้งข้อสงสัย", "ตรงข้าม ปัญหาคือกลุ่มเล็กเกินไป"],
  "ข้อ in order to: ดูว่ารายละเอียดนั้นอยู่ในย่อหน้าที่เปิดด้วยอะไร (Yet ... less clear)", ST, "paragraph_function"),
 ("L6", 7, "In paragraph 3, \"an overly flattering impression\" means that the published evidence", "made the advantage look bigger than it was",
  ["praised the researchers too much", "was too difficult for ordinary readers", "hid the names of the participants"],
  "งานที่พบผลดีได้ตีพิมพ์มากกว่างานที่ไม่พบความต่าง จึงทำให้ข้อได้เปรียบดูดีเกินจริง",
  ["flattering ในที่นี้ไม่ได้หมายถึงชมนักวิจัย", "ไม่ได้พูดถึงความยาก", "ไม่ได้พูดถึงชื่อผู้เข้าร่วม"], "overly = มากเกินไป flattering = ทำให้ดูดี → ดูดีเกินจริง", M, "word_in_context"),
 ("L5", 8, "Which study would the critics in paragraph 4 most likely see as a problem?", "One comparing rich bilingual children with poorer monolingual ones",
  ["One testing the same children before and after learning a language", "One using thousands of participants from a single city", "One measuring skills that have nothing to do with language"],
  "นักวิจารณ์กังวลว่ากลุ่มที่เทียบกันต่างกันเรื่องรายได้และการศึกษา ผลที่ได้อาจมาจากความรวย ไม่ใช่ภาษา",
  ["เทียบเด็กกลุ่มเดียวกันจึงไม่มีความต่างแอบแฝง", "กลุ่มใหญ่เป็นสิ่งที่ย่อหน้า 3 ชม และเมืองเดียวกันไม่ได้สร้างความต่างเรื่องรายได้", "นี่คือสิ่งที่การถกเถียงต้องการวัด (ย่อหน้า 5) ไม่ใช่ปัญหา"],
  "ข้อประยุกต์: สรุปหลักการของย่อหน้าก่อน (กลุ่มต่างกันหลายอย่าง) แล้วหาสถานการณ์ที่ตรงหลักการ", ST),
 ("L4", 8, "What is the writer's attitude toward how the debate has developed?", "Positive about how science checks its own claims",
  ["Upset that newspapers ignored the early studies", "Certain that the advantage has been fully proven", "Doubtful that science can correct its mistakes"],
  "ย่อหน้าสุดท้าย: ข้อสรุปตื่นเต้นน้อยลง But ... a useful reminder of how science corrects itself",
  ["งานแรก ๆ ถูกรายงานอย่างกว้างขวาง (widely reported)", "ผู้เขียนบอกว่าถ้ามีก็น้อยกว่าที่เคยเชื่อ", "ตรงข้ามกับ science corrects itself"],
  "ทัศนคติ: ประโยคหลัง But ในตอนจบคือความเห็นจริงของผู้เขียน", ST)],
 "", {"L1": "detail", "L2": "main_idea_purpose", "L4": "attitude", "L5": "inference", "L6": "word_in_context"}, title="The bilingual brain debate")

# ============================================================ Part 3 writing (61-80)
TC1 = ("Coral reefs cover less than one percent of the ocean floor, [61] they support around a quarter of all marine species. In recent decades, rising sea temperatures "
       "have caused widespread \"bleaching\", a process [62] corals push out the tiny algae that give them both colour and food. If temperatures return to normal quickly, "
       "the corals can recover; [63], they starve and die. Scientists are now experimenting with heat-resistant corals, but most agree that such efforts can only [64] time. "
       "Without deep cuts in carbon emissions, reefs [65] to decline.")
QW = "text_completion"
add_set("TC1", "wt", "article", TC1, [
 ("K1", 4, 61, "yet", ["so", "because", "unless"], "พื้นที่น้อยมาก แต่รองรับสัตว์ทะเลจำนวนมาก = ขัดกัน yet = แต่",
  ["ไม่ใช่ผลของประโยคแรก", "พื้นที่น้อยไม่ใช่เหตุผลที่สัตว์เยอะ", "ไม่ใช่เงื่อนไข"], "น้อย ↔ มาก = ขัดกัน → yet / but", N),
 ("R1", 7, 62, "in which", ["which", "whose", "what"], "a process + ประโยคครบ (corals push out the algae) ต้องใช้ in which = ซึ่งในกระบวนการนั้น",
  ["หลัง which ต้องขาดประธานหรือกรรม แต่ประโยคนี้ครบแล้ว", "whose + คำนามที่เป็นของ process ไม่เข้าความหมาย", "what ไม่ใช้ขยายคำนาม"],
  "คำนาม + ___ + ประโยคครบ → บุพบท + which (in which / where)", S),
 ("K3", 5, 63, "otherwise", ["therefore", "moreover", "for instance"], "ถ้าอุณหภูมิกลับปกติเร็วปะการังฟื้นได้ ไม่อย่างนั้น (otherwise) จะอดตาย",
  ["ไม่ใช่ผลของการฟื้นตัว", "ไม่ใช่การเพิ่มข้อมูลไปทางเดียวกัน", "ไม่ใช่ตัวอย่าง"], "ประโยคหน้าบอกเงื่อนไขดี + ประโยคหลังบอกผลถ้าไม่เป็นอย่างนั้น → otherwise", N),
 ("E7", 7, 64, "buy", ["spend", "pass", "kill"], "buy time = ยื้อเวลา ความพยายามนี้แค่ช่วยถ่วงเวลา ถ้าไม่ลดคาร์บอน ปะการังก็ยังลดลง",
  ["spend time = ใช้เวลา ไม่เข้าความหมาย", "pass time = ฆ่าเวลาแบบไม่ทำอะไร", "kill time = ฆ่าเวลาระหว่างรอ ไม่เข้าความหมาย"],
  "collocation กับ time: buy time (ยื้อ), save time (ประหยัด), kill time (ฆ่าเวลา)", M),
 ("T1", 6, 65, "will continue", ["continued", "had continued", "would have continued"], "Without ... = If there are no ... (เงื่อนไขที่เป็นไปได้ในอนาคต) จึงใช้ will",
  ["อดีต ไม่เข้ากับคำเตือนเรื่องอนาคต", "past perfect ใช้กับเหตุการณ์ก่อนอดีต", "third conditional ใช้กับอดีตที่ไม่ได้เกิดขึ้น"],
  "Without + คำนาม = If not ... → ดูเวลาของเรื่อง (คำเตือนอนาคต → will)", S)], "blank", QW)

TC2 = ("Employers increasingly complain that new graduates lack \"soft skills\" such as teamwork and communication. [66] these skills are difficult to judge from a CV alone, "
       "many companies now ask candidates to complete group tasks during interviews. Candidates who dominate the discussion are not necessarily the ones [67] get hired; "
       "recruiters are often more impressed by those who listen carefully and [68] on other people's ideas. For students, the lesson is clear: group projects are worth "
       "taking seriously, [69] frustrating they may sometimes be. Universities, too, are being urged to [70] greater emphasis on such skills.")
add_set("TC2", "wt", "article", TC2, [
 ("K2", 4, 66, "As", ["Unless", "Despite", "So that"], "ทักษะเหล่านี้ดูจาก CV ยาก บริษัทจึงให้ทำงานกลุ่ม = เหตุผล As = เพราะ",
  ["ไม่ใช่เงื่อนไข", "Despite ต้องตามด้วยคำนาม ไม่ใช่ประโยค", "so that บอกจุดประสงค์ และต้องอยู่หลังประโยคหลัก"], "ประโยคแรก = เหตุ ประโยคหลัง = ผล → As / Since / Because", N),
 ("R1", 4, 67, "who", ["whom", "whose", "what"], "the ones = คน หลังช่องเป็นกริยา get ทันที จึงต้องใช้ who เป็นประธาน",
  ["whom เป็นกรรม ใช้เป็นประธานของ get ไม่ได้", "whose ต้องตามด้วยคำนาม", "what ไม่ขยายคำนาม"], "คน + ___ + กริยา → who", S),
 ("G1", 6, 68, "build", ["building", "built", "to build"], "who listen carefully and build ... ใช้ and เชื่อมกริยาแท้สองตัวให้เป็นรูปเดียวกัน (parallel)",
  ["ไม่ขนานกับ listen", "เวลาไม่ตรงกับ listen (ปัจจุบัน)", "ไม่ขนานกับ listen"], "and เชื่อมสิ่งที่เท่ากัน → รูปเดียวกับกริยาตัวแรก", S),
 ("K1", 8, 69, "however", ["although", "no matter", "even"], "however + adj + ประธาน + กริยา = ไม่ว่าจะ...แค่ไหน (however frustrating they may be)",
  ["although ต้องตามด้วยประโยคเรียงปกติ ไม่ใช่ adj ขึ้นก่อน", "ต้องเป็น no matter how", "even + adj วางหน้าประโยคแบบนี้ไม่ได้"],
  "___ + adj + they may be → however (= no matter how)", N),
 ("E7", 7, 70, "place", ["make", "do", "take"], "collocation: place / put emphasis on = ให้ความสำคัญกับ",
  ["ไม่ใช้ make emphasis", "ไม่ใช้ do emphasis", "ไม่ใช้ take emphasis"], "emphasis มากับ place / put / lay เท่านั้น", M)], "blank", QW)

TC3 = ("\"Voluntourism\" – short trips in which travellers pay to work on projects abroad – has grown into a multi-million-dollar industry. Supporters say it gives young "
       "people valuable experience [71] bringing much-needed help to poor communities. Critics, [72], argue that unskilled volunteers who build schools or care for "
       "orphans for a week or two may do more harm than good. Local builders lose paid work, and children can become [73] to adults who appear and then disappear. Some "
       "organisations have responded by [74] volunteers to stay longer and to work only under local supervision. Had such rules been introduced earlier, many problems "
       "[75] avoided.")
add_set("TC3", "wt", "article", TC3, [
 ("K1", 6, 71, "while", ["during", "despite", "unless"], "while + V-ing = ในขณะเดียวกันก็ ได้ประสบการณ์ไปพร้อมกับช่วยชุมชน",
  ["during ต้องตามด้วยคำนาม ไม่ใช่ V-ing", "ความหมายขัดกัน แต่สองอย่างนี้เป็นข้อดีทั้งคู่", "ไม่ใช่เงื่อนไข"], "สองข้อดีเกิดพร้อมกัน + V-ing → while", N),
 ("K1", 4, 72, "however", ["therefore", "for example", "as a result"], "ฝ่ายสนับสนุนพูดข้อดี ฝ่ายวิจารณ์แย้ง = ขัดกัน",
  ["ไม่ใช่ผลของประโยคก่อน", "ไม่ใช่ตัวอย่าง", "ไม่ใช่ผล"], "Supporters say ... Critics, ___, argue → however", S),
 ("W1", 4, 73, "attached", ["attaching", "attachment", "attach"], "become + คำคุณศัพท์ become attached to = ผูกพันกับ",
  ["become attaching ไม่ใช่รูปที่ใช้", "หลัง become ต้องการคำคุณศัพท์ และไม่มี an", "หลัง become ใช้กริยารูปปกติไม่ได้"], "become + adj (-ed เมื่อพูดถึงความรู้สึกของคน)", S),
 ("G1", 6, 74, "requiring", ["require", "required", "to require"], "หลังบุพบท by ต้องใช้ V-ing",
  ["หลังบุพบทใช้กริยารูปปกติไม่ได้", "หลังบุพบทใช้ V3 ไม่ได้", "หลังบุพบทใช้ to V ไม่ได้"], "บุพบท (by / for / without) + V-ing", S),
 ("T1", 8, 75, "would have been", ["will be", "had been", "are being"], "Had + ประธาน + V3 = If ... had been (third conditional) ผลต้องเป็น would have + V3",
  ["first conditional ไม่เข้ากับอดีตที่ไม่ได้เกิด", "ใช้ในส่วนเงื่อนไข ไม่ใช่ส่วนผล", "ปัจจุบันกำลังเกิด ไม่เข้ากับเงื่อนไขในอดีต"],
  "ประโยคขึ้นต้น Had + ประธาน = If ... had (inversion) → would have + V3", S)], "blank", QW)


def paragraph(gid, sents, disp, wrong_orders, lvl, rule, why, trick):
    num = {ch: i + 1 for i, ch in enumerate(disp)}
    body = "\n".join(f"({i + 1}) {sents['abcd'.index(ch)]}" for i, ch in enumerate(disp))
    seq = lambda letters: "-".join(str(num[c]) for c in letters)
    fmt = lambda t: t.format(**num)
    order = " → ".join(f"({num[c]})" for c in "abcd")
    row = (rule, lvl, "Which is the most logical order of the sentences?", seq("abcd"), [seq(o) for o, _ in wrong_orders],
           f"ลำดับที่ถูกคือ {order} " + fmt(why), [fmt(t) for _, t in wrong_orders], trick, N)
    add_set(gid, "wp", "paragraph", body, [row], "question", "paragraph_organisation")


TO = "ตามคำอ้างอิง (this, such, neither) และคำเชื่อม (In fact, Yet, However) แล้วตัดตัวเลือกที่ขัดกับคู่ที่ชัดที่สุด"
paragraph("PO1", ["Many people assume that bees matter mainly because they produce honey.",
                  "In fact, their main value lies in pollination, the process that allows many plants to produce fruit and seeds.",
                  "Without this service, crops such as almonds and apples would yield only a fraction of their current harvests.",
                  "This is why the recent decline in bee numbers worries farmers far more than honey lovers."], "bdac",
          [("bacd", "In fact ({b}) ใช้แย้งความเชื่อ จึงต้องตามหลัง ({a})"), ("acbd", "this service ({c}) อ้างถึง pollination ซึ่งยังไม่ถูกพูดถึงก่อน ({b})"),
           ("abdc", "This is why ({d}) เป็นข้อสรุป ต้องตามหลังผลต่อพืชผลใน ({c})")], 5, "O2",
          "({a}) ความเชื่อทั่วไป → ({b}) In fact แย้ง → ({c}) this service = pollination → ({d}) This is why สรุป", TO)
paragraph("PO2", ["When the city introduced a fee for plastic bags in 2019, many shop owners predicted angry customers and falling sales.",
                  "Neither prediction came true.",
                  "Within a year, bag use had dropped by almost 80 percent, and complaints had all but disappeared.",
                  "The scheme's success has since encouraged officials to consider a similar fee for disposable cups."], "cadb",
          [("bacd", "Neither prediction ({b}) ขึ้นต้นไม่ได้ เพราะยังไม่มีคำทำนาย"), ("acbd", "Neither prediction ({b}) ต้องตามหลังคำทำนายใน ({a}) ทันที ก่อนผลลัพธ์ ({c})"),
           ("abdc", "The scheme's success ({d}) ต้องตามหลังผลสำเร็จใน ({c})")], 6, "O2",
          "({a}) เหตุการณ์และคำทำนาย → ({b}) Neither prediction → ({c}) ตัวเลขยืนยัน → ({d}) ผลต่อเนื่องปัจจุบัน", TO)
paragraph("PO3", ["Scientists once believed that the adult brain could not grow new nerve cells.",
                  "This view began to change in the 1990s, when researchers found new cells forming in a region linked to memory.",
                  "Such findings raised the hope that damaged brains might one day be helped to repair themselves.",
                  "However, more recent studies disagree about how much of this growth continues into old age."], "dbca",
          [("bacd", "This view ({b}) ต้องตามหลังความเชื่อใน ({a})"), ("adbc", "However ({d}) แย้งการค้นพบที่ยังไม่ได้พูดถึง และ this growth ต้องมีการเติบโตก่อน"),
           ("abdc", "Such findings ({c}) อ้างถึงการค้นพบใน ({b}) ไม่ใช่ความเห็นแย้งใน ({d})")], 6, "O4",
          "({a}) ความเชื่อเดิม → ({b}) This view เปลี่ยน → ({c}) Such findings ให้ความหวัง → ({d}) However แย้งด้วยงานใหม่", TO)
paragraph("PO4", ["Online reviews have become one of the most powerful forces in the restaurant business.",
                  "A single extra star on a popular website can raise a restaurant's income by several percent.",
                  "Not surprisingly, some owners have been tempted to post fake reviews of their own businesses.",
                  "In response, several websites now use software to detect such posts, and offenders risk having their pages removed."], "cbda",
          [("acbd", "Not surprisingly ({c}) ต้องตามเหตุผลเรื่องรายได้ใน ({b})"), ("abdc", "such posts ({d}) อ้างถึงรีวิวปลอมใน ({c}) จึงต้องมาหลัง"),
           ("bacd", "({b}) เป็นหลักฐานของพลังรีวิว ต้องตามหลังประโยคหัวข้อ ({a})")], 7, "O2",
          "({a}) หัวข้อ → ({b}) หลักฐาน → ({c}) Not surprisingly ผลที่ตามมา → ({d}) In response การแก้ปัญหา", TO)
paragraph("PO5", ["Most of us believe we can tell when someone is lying.",
                  "Yet in laboratory tests, people identify lies correctly only slightly more often than they would by guessing.",
                  "Part of the problem is that we rely on signs, such as avoiding eye contact, that have little real connection with dishonesty.",
                  "Experts therefore suggest paying attention to what people say, rather than how they look while saying it."], "adcb",
          [("bacd", "Yet ({b}) แย้งความเชื่อใน ({a}) จึงขึ้นต้นไม่ได้"), ("acbd", "Part of the problem ({c}) ต้องตามหลังปัญหาใน ({b})"),
           ("abdc", "therefore ({d}) เป็นข้อเสนอที่มาจากสาเหตุใน ({c})")], 7, "O4",
          "({a}) ความเชื่อ → ({b}) Yet ผลทดลองแย้ง → ({c}) Part of the problem สาเหตุ → ({d}) therefore ข้อแนะนำ", TO)

allq = [q for s in sets for q in s["items"]]
assert len(allq) == 80 and [q["n"] for q in allq] == list(range(1, 81)), len(allq)
for s in sets:
    if s["section"] == "rl":
        assert 500 <= len(s["passages"][0]["body"].split()) <= 600, s["group_id"]
cef = Counter(q["cefr"] for q in allq)
avg = sum(q["difficulty_level"] for q in allq) / len(allq)
print(P, len(allq), dict(sorted(Counter(q["key"] for q in allq).items())), dict(sorted(Counter(q["difficulty_level"] for q in allq).items())), dict(sorted(cef.items())), f"avg {avg:.2f}")
assert dict(cef) == {"A2": 4, "B1": 28, "B2": 40, "C1": 8}, cef
mock = {"set_id": P, "exam": "tcas_a_level_82_english_style", "version": 1, "created": "2026-12-01",
        "note": "EZPZ original full-length mock (set 2) in the A-Level 82 English format (mytcas blueprint: 80 items, 90 minutes; listening & speaking 20, reading 40, "
                "writing 20). Calibrated to the real exam: A2 4 / B1 28 / B2 40 / C1 8 items, long articles of 500-600 words, so scores should sit near the real national "
                "mean (about 42-46%). Listening & speaking items are written dialogues, as in the blueprint samples. Used in UNI-ENG U16. Not an official TCAS paper.",
        "minutes": 90, "pass_items": None,
        "sections": [["ls", "ฟัง-พูด"], ["ra", "อ่าน: โฆษณา รีวิว ข่าว"], ["rg", "อ่าน: ตาราง"], ["rl", "อ่าน: บทความยาว"], ["wt", "เขียน: เติมข้อความ"], ["wp", "เขียน: เรียงประโยค"]],
        "meta": {"title": "Mock A-Level อังกฤษ ชุด 2 · ระดับข้อสอบจริง", "bar": "Mock A-Level 80 ข้อ 90 นาที · แนะนำ: ฟัง-พูด 15 · อ่าน 50 · เขียน 25 นาที",
                 "note": "ข้อสอบชุดนี้ EZPZ แต่งขึ้นใหม่ จำนวนข้อ เวลา และสัดส่วนเท่ากับ A-Level ภาษาอังกฤษตาม Blueprint และปรับความยากให้ใกล้ข้อสอบจริง "
                         "(ค่าเฉลี่ยระดับประเทศประมาณ 42–46%) คะแนนชุดนี้จึงมักต่ำกว่าชุดที่ 1 เป็นเรื่องปกติ ส่วนฟัง-พูดเป็นบทสนทนาแบบอ่านเหมือนตัวอย่างใน Blueprint "
                         "ไม่ใช่ข้อสอบจริงและไม่ได้มาจาก ทปอ.",
                 "error_note": "ทุกข้อคะแนนเท่ากัน (1.25 คะแนน) ตามสัดส่วนใน Blueprint จำนวนข้อและเวลาเท่าข้อสอบจริง แต่ข้อสอบจริงแต่ละปียากไม่เท่ากัน ใช้ดูระดับ ไม่ใช่การทำนายคะแนนจริง",
                 "scale": 100, "national_mean": 42.42, "mean_year": "2569",
                 "top_advice": "คะแนนระดับนี้แข่งคณะที่ใช้ A-Level อังกฤษสูงได้ ทำ Mock ซ้ำเพื่อรักษาความเร็ว โดยเฉพาะบทความยาว",
                 "quick_win": "บทสนทนาและการเติมข้อความ (สำนวนและโครงสร้าง)",
                 "low_advice": "เริ่มจากส่วนที่ตอบได้ด้วยโครงสร้าง: บทสนทนา (U14) และเติมข้อความ (U09) ก่อนฝึกบทความยาว",
                 "lessons": {"ls": "U14", "ra": "U11", "rg": "U12", "rl": "U13", "wt": "U09", "wp": "U10"},
                 "goal": "สอบเข้ามหาวิทยาลัย (TGAT / A-Level)", "src": "u16-alevel-mock2"},
        "items": [], "sets": sets}
(ROOT / "items" / "uni" / "UA-003.json").write_text(json.dumps(mock, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("wrote UA-003")
