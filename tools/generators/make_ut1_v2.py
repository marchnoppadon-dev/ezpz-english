"""Write items/uni/UT-001.json version 2: the free 30-item TGAT1 test (#tgat, also the U01 pre-test),
recalibrated on 2026-12-01 to the real TGAT1 difficulty (national mean about 40%).
Same set_id, item ids, sections, group layout, minutes and meta keys as version 1 (make_ut1.py); all items are new.
Target mix: A2 3 / B1 15 / B2 10 / C1 2 (average difficulty_level about 5.0).
Rows give the correct option first; the key letter cycles A-D by item number.
Usage: python -I -X utf8 tools/generators/make_ut1_v2.py [repo root]"""
import json, sys
from collections import Counter
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2]
L = "ABCD"
CEFR = {2: "A2", 3: "A2", 4: "B1", 5: "B1", 6: "B2", 7: "B2", 8: "C1", 9: "C1"}
S, N, M, ST = "solve", "narrow", "meaning", "strategy"
P = "UT-001"


def item(n, section, qtype, rule, lvl, text, correct, wrongs, why, wnotes, trick, tlevel, kind):
    iid = f"{P}-{n:02d}"
    assert len(wrongs) == 3 and len(wnotes) == 3, iid
    longest = max(len(w) for w in wrongs)
    assert not (len(correct) > 25 and len(correct) > 1.6 * longest), (iid, "LONG")
    assert len({correct.lower(), *(w.lower() for w in wrongs)}) == 4, (iid, "OPT")
    key = L[(n - 1) % 4]
    opts, notes, w = [], {}, 0
    for letter in L:
        if letter == key:
            opts.append(correct)
        else:
            opts.append(wrongs[w]); notes[letter] = wnotes[w]; w += 1
    d = {"item_id": iid, "n": n, "question_type": qtype, "rule": rule, "difficulty_level": lvl, "cefr": CEFR[lvl],
         "options": dict(zip(L, opts)), "key": key, "rationale_th": why, "distractor_notes_th": notes,
         "trick_th": trick, "trick_level": tlevel, "status": "draft", "pool": "free_tgat_diag"}
    if kind == "stem":
        assert text.count("______") == 1, iid
        d["stem"] = text
    elif kind == "blank":
        d["blank"] = text
    else:
        d["question"] = text
    d["section"] = section
    return d


# ------------------------------------------------------------ 1-5 question-response
QR = [
 (None, 3, "A: Could you tell me what time the next bus to the airport leaves?\nB: ______",
  "In about twenty minutes, I think.", ["It takes about an hour.", "From the stop over there.", "Yes, I could tell you."],
  "Could you tell me what time...? ใจจริงถามเวลารถออก จึงตอบเวลา (อีกราว 20 นาที)",
  ["บอกระยะเวลาเดินทาง (How long) ไม่ใช่เวลาที่รถออก", "บอกที่ขึ้นรถ (Where) ไม่ได้บอกเวลา", "ตอบ Yes ตามรูป Could you แต่ไม่ให้ข้อมูลที่ถามเลย"],
  "คำถามซ้อน Could you tell me + what time → ตอบเวลา ตัดตัวที่ตอบ how long / where และตัวที่ตอบแค่ Yes", S),
 (None, 4, "A: I'm really sorry, but I spilled coffee on the book you lent me.\nB: ______ It was an old copy anyway.",
  "Don't worry about it.", ["It's my pleasure.", "I'm glad you enjoyed it.", "That's very kind of you."],
  "A ขอโทษที่ทำหนังสือเปื้อน ประโยคหลังบอกว่าเป็นเล่มเก่าอยู่แล้ว B จึงบอกว่าไม่เป็นไร",
  ["ใช้ตอบคำขอบคุณ ไม่ใช่ตอบคำขอโทษ", "ตอบเหมือน A ชมหนังสือ แต่ A กำลังขอโทษ", "ใช้ตอบเมื่ออีกฝ่ายมีน้ำใจหรือเสนอช่วย แต่ A ทำของเสียหาย"],
  "I'm sorry + ประโยคหลังไม่ถือสา (old copy anyway) → Don't worry / Never mind ตัดคำตอบของ Thank you", S),
 (None, 5, "A: Shall we take a taxi to the concert? It's starting to rain.\nB: ______ The traffic downtown is terrible on Friday nights. Let's take the Skytrain.",
  "I'd rather not.", ["Good idea, let's.", "Yes, it's raining.", "I'd love to come."],
  "B เสนอขึ้นรถไฟฟ้าแทนเพราะรถติด จึงปฏิเสธข้อเสนอเรื่องแท็กซี่อย่างสุภาพ",
  ["ตกลงขึ้นแท็กซี่ ขัดกับ Let's take the Skytrain", "ตอบเรื่องฝนตามคำในโจทย์ ไม่ได้ตอบข้อเสนอ", "ใช้ตอบคำชวนไปงาน แต่ทั้งคู่จะไปอยู่แล้ว A ถามแค่วิธีเดินทาง"],
  "Shall we...? = ข้อเสนอ → ดูประโยคหลัง: เสนอทางอื่น (Let's take the Skytrain) = ปฏิเสธ → I'd rather not", S),
 (None, 6, "A: Do you think Mr. Somchai will let us hand in the report late?\nB: ______ He's never accepted late work from anyone, not even when students were sick.",
  "I wouldn't count on it.", ["I'm sure he won't mind.", "Yes, he's very easygoing.", "He's already handed it in."],
  "count on = หวังพึ่ง / มั่นใจว่าจะเกิด I wouldn't count on it = อย่าหวังเลย ตรงกับประโยคหลังที่ว่าครูไม่เคยรับงานส่งช้า",
  ["บอกว่าครูไม่ว่าอะไร ขัดกับ never accepted late work", "easygoing = ใจดี ผ่อนปรน ขัดกับประโยคหลัง", "สลับคนส่งงาน ครูไม่ได้เป็นคนส่งรายงาน"],
  "ประโยคหลังช่อง (never accepted... not even when sick) = ไม่มีทาง → เลือกสำนวนแปลว่าอย่าหวัง ตัดทุกตัวที่แปลว่าครูยอม", M),
 (None, 8, "A: Mook says she can learn all twelve chapters in the two nights before the final.\nB: ______ She hasn't even opened the textbook yet.",
  "I'll believe it when I see it.", ["She's always been a quick learner.", "That's the spirit!", "So that's why she looks so tired."],
  "I'll believe it when I see it = ไม่เชื่อจนกว่าจะเห็นกับตา (สงสัย) ตรงกับประโยคหลังที่ว่ามุกยังไม่เปิดหนังสือเลย",
  ["สนับสนุนว่ามุกทำได้ ขัดกับน้ำเสียงไม่เชื่อใน hasn't even", "That's the spirit = ให้กำลังใจ ใช้ตอบคนตรงหน้าที่มีความตั้งใจ ไม่เข้ากับการสงสัย", "แปลว่ามุกอ่านหนักจนเหนื่อย ขัดกับที่ยังไม่เปิดหนังสือ"],
  "even ในประโยคหลัง = น้ำเสียงไม่เชื่อ → เลือกสำนวนแสดงความสงสัย ตัดตัวที่ชมหรือให้กำลังใจ", M),
]
qr = [item(i, "qr", "question_response", r, lv, st, c, w, why, wn, tr, tl, "stem") for i, (r, lv, st, c, w, why, wn, tr, tl) in enumerate(QR, 1)]

# ------------------------------------------------------------ 6-15 conversations
CONV1 = ("Clerk: Good afternoon. [6]\nStudent: Hi. I booked a train ticket to Chiang Mai for the 14th, but I've just found out my exam has been moved to that day.\n"
         "Clerk: [7] Do you have your booking reference?\nStudent: Yes, here it is. Is it possible to travel on the 16th instead?\n"
         "Clerk: Let me check... [8] There are only upper berths left.\nStudent: That's fine. [9]\n"
         "Clerk: There's a 50-baht fee for changing the date, because it's more than 24 hours before departure.\nStudent: [10] Here you are.\n"
         "Clerk: Thank you. Here's your new ticket. Good luck with your exam.")
CONV2 = ("Beam: Have you looked at the group slides yet? Our presentation is on Thursday.\nNan: [11] I finished my part last night. What about Kit's section?\n"
         "Beam: That's the problem. He hasn't sent anything, and he isn't answering his messages.\nNan: [12] He did the same thing last term.\n"
         "Beam: Should we tell Ms. Ratana?\nNan: [13] Let's give him until tomorrow evening first. Maybe something has happened at home.\n"
         "Beam: Fair enough. But if he doesn't reply by then, [14]\nNan: Agreed. We can split his part between us. It's only four slides.\n"
         "Beam: [15] I'll message him one more time tonight.")
CONV = {
 6: (3, "How can I help you?", ["Have a nice trip.", "Here's your new ticket.", "You're welcome."],
     "พนักงานทักลูกค้าแล้วถามว่าให้ช่วยอะไร นักศึกษาจึงเล่าธุระ",
     ["ใช้ตอนลูกค้ากำลังจะไป ไม่ใช่ตอนเพิ่งมาถึง", "ยังไม่ได้เปลี่ยนตั๋วเลย จะยื่นตั๋วใหม่ไม่ได้", "ใช้ตอบคำขอบคุณ แต่ยังไม่มีใครขอบคุณ"],
     "ต้นบทสนทนาฝั่งพนักงาน → ถามว่าให้ช่วยอะไร (How can I help you?) ตัดคำพูดตอนจบ", S),
 7: (4, "Let's see what we can do.", ["Good luck with your exam.", "Sorry, tickets can't be changed.", "Chiang Mai is lovely in winter."],
     "นักศึกษาเล่าปัญหา พนักงานรับเรื่องว่าจะช่วยหาทาง แล้วขอเลขการจอง",
     ["เป็นคำอวยพรตอนจบ ยังไม่ได้ช่วยแก้ปัญหา", "ขัดกับที่พนักงานขอเลขการจองแล้วเปลี่ยนตั๋วให้จริง", "ไม่เกี่ยวกับปัญหาที่นักศึกษาเล่า"],
     "ลูกค้าเล่าปัญหา + ประโยคหลังขอข้อมูล (booking reference) → พนักงานตอบรับว่าจะช่วย ตัดตัวที่ปฏิเสธ", S),
 8: (5, "Yes, but it's almost full.", ["I'm afraid it's fully booked.", "Yes, the 14th is still free.", "Sorry, there's no train that day."],
     "เหลือแค่เตียงชั้นบน แปลว่าวันที่ 16 ยังมีที่แต่ใกล้เต็ม",
     ["เต็มแล้วจะเหลือเตียงชั้นบนไม่ได้", "นักศึกษาถามวันที่ 16 ไม่ใช่วันที่ 14 ซึ่งเป็นวันสอบ", "ถ้าไม่มีรถไฟ จะเหลือเตียงชั้นบนไม่ได้"],
     "ประโยคหลังช่อง (only upper berths left) = มีที่แต่น้อย → Yes, but ตัดตัวที่บอกว่าไม่มีที่", N),
 9: (6, "Will there be any extra charge?", ["How long does the journey take?", "Can I have a lower berth, then?", "Could I get a full refund instead?"],
     "พนักงานตอบเรื่องค่าธรรมเนียมเปลี่ยนวัน คำถามจึงต้องถามว่าต้องจ่ายเพิ่มไหม",
     ["คำตอบไม่ได้บอกระยะเวลาเดินทาง", "พนักงานเพิ่งบอกว่าเหลือแต่ชั้นบน และนักศึกษาตอบ That's fine ไปแล้ว", "นักศึกษาตัดสินใจเปลี่ยนวันแล้ว และคำตอบพูดถึงค่าเปลี่ยนวัน ไม่ใช่การคืนเงิน"],
     "ช่องอยู่ก่อนคำตอบ → อ่านคำตอบ (a 50-baht fee) แล้วหาคำถามที่ตรง (extra charge)", N),
 10: (4, "OK, that's fine.", ["Sorry, I can't pay that.", "Oh, is it free, then?", "I'll pay it next week."],
      "นักศึกษายอมจ่ายค่าธรรมเนียม แล้วยื่นเงิน (Here you are)",
      ["ขัดกับ Here you are ที่ยื่นเงินให้ทันที", "พนักงานเพิ่งบอกว่ามีค่าธรรมเนียม 50 บาท", "ขัดกับที่ยื่นเงินให้ตอนนี้"],
      "ประโยคหลังช่อง Here you are = ยื่นของ/จ่ายเงิน → ยอมรับ ตัดทุกตัวที่ไม่จ่ายตอนนี้", S),
 11: (4, "Just quickly this morning.", ["No, I haven't started my part.", "Yes, I'll look on Thursday.", "Sorry, what presentation?"],
      "น่านตอบว่าดูแล้ว (เมื่อเช้า) และบอกว่าทำส่วนของตัวเองเสร็จแล้ว",
      ["ขัดกับ I finished my part last night", "Have you...yet? ถามสิ่งที่ทำแล้ว ตอบ Yes แต่ใช้อนาคต ขัดกันเอง และวันพฤหัสคือวันนำเสนอ", "ขัดกับที่น่านทำส่วนของตัวเองเสร็จแล้ว"],
      "Have you...yet? → ตอบว่าทำแล้ว/ยัง และต้องเข้ากับประโยคหลัง (finished my part)", S),
 12: (5, "That doesn't surprise me.", ["That's not like him at all.", "I'm glad he's so helpful.", "He sent me his part yesterday."],
      "ประโยคหลังบอกว่าคิทเคยทำแบบนี้เมื่อเทอมก่อน น่านจึงไม่แปลกใจ",
      ["= ไม่ใช่นิสัยเขาเลย ขัดกับ did the same thing last term", "ขัดกับที่คิทไม่ส่งงานและไม่ตอบข้อความ", "น่านเพิ่งถามว่าส่วนของคิทเป็นยังไง แปลว่ายังไม่ได้รับ"],
      "ประโยคหลังช่อง (did the same thing last term) = เคยเป็นแบบนี้ → ไม่แปลกใจ ตัดตัวที่แปลว่าผิดปกติ", M),
 13: (6, "Let's hold off on that.", ["Yes, let's email her now.", "We told her last week.", "She already knows about it."],
      "hold off = เลื่อนไว้ก่อน ตรงกับประโยคหลังที่ให้เวลาคิทถึงพรุ่งนี้เย็นก่อน (first)",
      ["ขัดกับ Let's give him until tomorrow evening first", "ถ้าบอกไปแล้ว บีมคงไม่ถามว่าควรบอกไหม", "ถ้าครูรู้แล้ว ไม่ต้องรอให้เวลาคิทก่อนแล้วค่อยบอก"],
      "ประโยคหลังช่องมี first = ทำอย่างอื่นก่อน → ยังไม่บอกครู ตัดตัวที่แปลว่าบอกแล้วหรือจะบอกเดี๋ยวนี้", M),
 14: (6, "we'll have to do it ourselves.", ["we should wait another week.", "he'll probably finish it in time.", "we'd better cancel the talk."],
      "น่านตอบ Agreed แล้วเสนอแบ่งงานของคิทกันทำเอง บีมจึงพูดว่าถ้าคิทไม่ตอบ ต้องทำเอง",
      ["นำเสนอวันพฤหัส รออีกสัปดาห์ไม่ได้ และขัดกับการแบ่งงาน", "if he doesn't reply แล้วจะเสร็จทันได้อย่างไร ขัดกันเอง", "น่านตอบ Agreed แล้วเสนอแบ่งสไลด์ แปลว่ายังจะนำเสนอ"],
      "ช่องถูกตัดสินด้วยคำตอบถัดไป (Agreed + split his part) → ทำส่วนของคิทเอง", N),
 15: (4, "Sounds like a plan.", ["Four slides is far too many.", "No, let's wait until Friday.", "Then let's tell Ms. Ratana now."],
      "บีมเห็นด้วยกับแผนแบ่งงาน และจะส่งข้อความหาคิทอีกครั้งตามที่ตกลงกันไว้",
      ["ขัดกับ It's only four slides", "นำเสนอวันพฤหัส และขัดกับที่จะส่งข้อความคืนนี้", "ตกลงกันแล้วว่าจะให้เวลาคิทก่อน และบีมจะส่งข้อความหาคิทคืนนี้"],
      "อีกฝ่ายเสนอแผน + ประโยคหลังลงมือตามแผน → เห็นด้วย (Sounds like a plan / Good idea)", S),
}
conv1 = [item(n, "conv", "conversation_fill", None, CONV[n][0], n, *CONV[n][1:], "blank") for n in range(6, 11)]
conv2 = [item(n, "conv", "conversation_fill", None, CONV[n][0], n, *CONV[n][1:], "blank") for n in range(11, 16)]

# ------------------------------------------------------------ 16-23 text completion
TC = ("Along much of Thailand's coastline, thick forests of mangrove trees grow where the land meets the sea. For a long time, many people [16] these forests as useless swamps. "
      "Between the 1960s and the 1990s, large areas [17] to make way for shrimp farms and tourist resorts.\n\n"
      "Scientists now understand that this was a costly mistake. Mangrove roots hold the soil in place and reduce the force of waves, [18] protects villages from storms and erosion. "
      "They also provide a safe place for young fish and crabs to grow, [19] many fishing communities depend on them for their income. "
      "[20], mangroves store far more carbon per square metre than most land forests, which makes them important in the fight against climate change.\n\n"
      "In recent years, local groups have planted thousands of young trees. Planting, however, is only the first step. Young mangroves need the right amount of salt water and mud, "
      "and many of them [21] if they are planted in the wrong place. Experts therefore recommend studying how water moves along a coast [22] deciding where to plant. "
      "If communities had followed this advice from the start, far fewer seedlings [23].")
TCI = {
 16: ("collocation", 5, "saw", ["thought", "called", "looked"],
      "see A as B = มอง A ว่าเป็น B (เล่าอดีตจึงใช้ saw) หลังช่องมี these forests as useless swamps",
      ["think ต้องเป็น thought of A as B ขาด of", "call A B ไม่ต้องมี as (called them useless swamps)", "look ใช้ look at / look on A as ไม่ตามด้วยกรรมตรง ๆ"],
      "ดูคำหลังช่อง: ___ + กรรม + as → see / regard A as B ตัดกริยาที่ต้องมีบุพบทหรือไม่ใช้ as", N),
 17: ("passive", 6, "were cleared", ["cleared", "have been cleared", "were clearing"],
      "พื้นที่ป่า (large areas) ถูกถาง จึงเป็น passive และ Between the 1960s and the 1990s เป็นช่วงเวลาที่จบไปแล้ว ใช้ past simple",
      ["active = พื้นที่ถางเอง ผิดความหมาย", "present perfect ใช้กับช่วงเวลาที่จบแล้ว (1960s–1990s) ไม่ได้", "active progressive = พื้นที่กำลังถางอะไรบางอย่าง ผิดความหมาย"],
      "ประธานเป็นสิ่งที่ถูกกระทำ (areas) + ช่วงเวลาในอดีตที่จบแล้ว → was/were + V3", S),
 18: ("relative", 6, "which", ["that", "what", "it"],
      ", which ขยายทั้งประโยคก่อนหน้า (การที่รากยึดดินและลดแรงคลื่น) และทำหน้าที่ประธานของ protects",
      ["that ใช้หลังเครื่องหมายจุลภาคเพื่อขยายทั้งประโยคไม่ได้", "what ไม่ใช้ขยายสิ่งที่พูดไปแล้ว (= the thing that)", "it + protects ทำให้เป็นสองประโยคต่อกันด้วยจุลภาค (comma splice)"],
      "ประโยคสมบูรณ์ + , ___ + กริยา → , which (ขยายทั้งประโยค) ตัด that หลังจุลภาค", S),
 19: ("connector", 4, "so", ["but", "although", "because"],
      "ปลาและปูได้ที่เติบโต จึงเป็นเหตุให้ชุมชนประมงพึ่งพาป่าโกงกาง ส่วนหลังเป็นผล จึงใช้ so",
      ["but ใช้กับสองส่วนที่ขัดกัน แต่สองส่วนนี้สอดคล้องกัน", "although ใช้กับความขัดแย้ง", "because กลับเหตุกับผล ชุมชนพึ่งป่าไม่ได้ทำให้ปลามีที่เติบโต"],
      "ส่วนแรก = เหตุ ส่วนหลัง = ผล → so ตัดคำเชื่อมขัดแย้งและ because ที่กลับทิศ", N),
 20: ("connector", 6, "What is more", ["As a result", "On the contrary", "For instance"],
      "ย่อหน้านี้ไล่ประโยชน์ของป่าโกงกางทีละข้อ เรื่องเก็บคาร์บอนเป็นประโยชน์ข้อใหม่ จึงใช้ What is more (= นอกจากนี้)",
      ["การเก็บคาร์บอนไม่ใช่ผลของการที่ปลามีที่อยู่", "ไม่มีการแย้งความเดิม ทุกประโยคพูดถึงข้อดี", "คาร์บอนไม่ใช่ตัวอย่างของเรื่องปลาและปูในประโยคก่อน"],
      "ประโยชน์ข้อ 1, 2 แล้วต่อด้วยข้อ 3 → คำเชื่อมเพิ่มเติม (What is more / In addition / Moreover)", N),
 21: ("tense", 3, "die", ["dies", "died", "dying"],
      "ประธาน many of them เป็นพหูพจน์ และเป็นความจริงทั่วไปคู่กับ if they are planted จึงใช้ die",
      ["เติม s ใช้กับประธานเอกพจน์", "เป็นอดีต ไม่เข้ากับ are planted ที่เป็นปัจจุบัน", "V-ing เป็นกริยาแท้เองไม่ได้"],
      "ช่องคือกริยาแท้ของ many of them (พหูพจน์) + ประโยค if เป็นปัจจุบัน → กริยาช่อง 1 ไม่เติม s", S),
 22: ("preposition", 5, "before", ["after", "instead of", "unless"],
      "ต้องศึกษาการไหลของน้ำก่อนเลือกที่ปลูก (ข้อความก่อนหน้าบอกว่าปลูกผิดที่แล้วตาย)",
      ["ศึกษาหลังจากเลือกที่ไปแล้วไม่ช่วยอะไร", "instead of = แทนที่จะ แต่ยังต้องเลือกที่ปลูกอยู่ดี", "unless เป็นคำเชื่อมเงื่อนไข ไม่ตามด้วย deciding แบบนี้ และความหมายไม่เข้า"],
      "ลำดับเหตุการณ์: ศึกษา → เลือกที่ปลูก → before + V-ing", M),
 23: ("conditional", 6, "would have died", ["would die", "will have died", "had died"],
      "If + had + V3 = เงื่อนไขในอดีตที่ไม่ได้เกิดจริง (third conditional) ส่วนผลต้องเป็น would have + V3",
      ["would + V1 ใช้คู่กับ If + past simple (เรื่องสมมติปัจจุบัน)", "will have + V3 ไม่ใช้ในประโยคเงื่อนไขสมมติ", "had + V3 ใช้ในส่วน if ไม่ใช่ส่วนผล"],
      "If ... had followed → ส่วนผล would have + V3 ตัดทันทีโดยไม่ต้องแปล", S),
}
tc = [item(n, "tc", "text_completion", r, lv, n, c, w, why, wn, tr, tl, "blank") for n, (r, lv, c, w, why, wn, tr, tl) in TCI.items()]

# ------------------------------------------------------------ 24-30 reading comprehension
RC = ("Three years ago, the town council of Ban Rai, a small riverside town in northern Thailand, made an unusual decision: every Sunday from 7 a.m. to 2 p.m., "
      "cars and motorbikes would be banned from the four streets around the old market.\n\n"
      "Not everyone welcomed the idea. Shop owners feared that customers who could not park nearby would simply drive to the shopping mall on the highway instead. "
      "Some older residents complained that they would have to walk too far to the temple.\n\n"
      "The first few weekends seemed to prove the critics right. Several shops reported fewer sales, and the streets looked half empty. Then, slowly, things began to change. "
      "Families started cycling in from nearby villages, street musicians appeared, and a group of teenagers set up a weekly second-hand book stall. "
      "The council also added a free electric shuttle for elderly residents.\n\n"
      "Today, Sunday sales in the market area are about thirty percent higher than before the ban, according to a survey by the local business association. "
      "Mrs. Wanida, who has sold rice noodles on the same corner for twenty years, admits she was one of the loudest opponents. "
      "\"I was wrong,\" she says, laughing. \"But don't tell the council I said so.\"")
TM = "ใจความหลัก: อ่านย่อหน้าแรกและย่อหน้าสุดท้าย ตัดตัวเลือกที่เป็นแค่รายละเอียดย่อย"
TD = "scan หาคำสำคัญจากคำถาม แล้วอ่านแค่ประโยคนั้น"
RCI = [
 ("main_idea_purpose", 4, "What is the passage mainly about?",
  "How a town's car-free Sundays became a success", ["Why older people dislike walking to temples", "The history of Ban Rai's old market", "How to start a second-hand book stall"],
  "บทความเล่าตั้งแต่ตัดสินใจห้ามรถ มีคนค้าน แล้วสุดท้ายยอดขายเพิ่ม 30% คือเรื่องนโยบายถนนปลอดรถที่ประสบผลสำเร็จ",
  ["เป็นแค่ข้อกังวลหนึ่งในย่อหน้า 2", "ไม่ได้เล่าประวัติตลาด", "แผงหนังสือเป็นรายละเอียดเล็ก ๆ ในย่อหน้า 3"], TM, ST),
 ("detail", 4, "Why were shop owners against the plan at first?",
  "They expected to lose customers to the mall.", ["They had to walk too far to the temple.", "They thought the shuttle would cost too much.", "They did not want musicians near their shops."],
  "ย่อหน้า 2: เจ้าของร้านกลัวลูกค้าที่จอดรถไม่ได้จะขับไปห้างริมทางหลวงแทน",
  ["เป็นข้อบ่นของผู้สูงอายุ ไม่ใช่เจ้าของร้าน", "รถรับส่งเพิ่มมาทีหลัง และบทความไม่ได้พูดถึงค่าใช้จ่าย", "นักดนตรีมาทีหลังและไม่มีใครค้าน"],
  "scan หา Shop owners แล้วอ่านประโยคนั้น: feared that customers... drive to the shopping mall", ST),
 ("reference", 4, "In paragraph 2, the word \"they\" in \"they would have to walk too far\" refers to",
  "some older residents", ["shop owners", "customers", "the town council"],
  "Some older residents complained that they... ประธานของประโยคคือผู้สูงอายุ they จึงหมายถึงกลุ่มนี้",
  ["เจ้าของร้านอยู่ในประโยคก่อนหน้า และกังวลเรื่องลูกค้า ไม่ใช่การเดิน", "ลูกค้าอยู่ในประโยคก่อนหน้า ไม่ใช่คนที่บ่นในประโยคนี้", "สภาเมืองเป็นคนออกนโยบาย ไม่ได้บ่นว่าต้องเดินไกล"],
  "สรรพนามในประโยค complained that they... มักหมายถึงประธานของประโยคเดียวกัน (Some older residents)", S),
 ("vocabulary", 6, "In paragraph 4, the word \"opponents\" is closest in meaning to",
  "people who were against the plan", ["people who sell food in markets", "people who compete in a sport", "people who make a lot of noise"],
  "ย่อหน้า 2 บอกว่าหลายคนไม่เห็นด้วย และวนิดายอมรับว่า I was wrong แปลว่าเธอเคยค้านนโยบายอย่างหนัก opponent ในที่นี้ = ผู้คัดค้าน",
  ["วนิดาขายก๋วยเตี๋ยวจริง แต่เป็นข้อมูลของเธอ ไม่ใช่ความหมายของคำ", "เป็นความหมายของ opponent ในบริบทกีฬา ไม่เข้ากับบทความ", "หลอกจากคำว่า loudest ที่ใช้ขยาย ไม่ใช่ความหมายของ opponents"],
  "คำศัพท์ในบริบท: ดูประโยครอบ ๆ (I was wrong) → เคยไม่เห็นด้วย ระวังตัวที่เป็นความหมายอื่นของคำเดียวกัน", M),
 ("inference", 6, "Which statement about the free electric shuttle is best supported by the passage?",
  "It answered a complaint from older residents.", ["It was the main reason sales went up.", "It was planned before the ban started.", "It replaced the shop owners' cars."],
  "ผู้สูงอายุบ่นว่าต้องเดินไกล (ย่อหน้า 2) แล้วสภาเพิ่มรถรับส่งสำหรับผู้สูงอายุ (ย่อหน้า 3) จึงเป็นการแก้ข้อร้องเรียนนั้น",
  ["บทความบอกหลายสาเหตุและไม่ได้บอกว่ารถรับส่งเป็นสาเหตุหลัก", "ใช้คำว่า also added หลังเหตุการณ์ช่วงแรก แปลว่าเพิ่มทีหลัง", "รถรับส่งทำไว้สำหรับผู้สูงอายุ ไม่ได้เกี่ยวกับรถของเจ้าของร้าน"],
  "อนุมาน: จับคู่ปัญหา (ย่อหน้า 2) กับทางแก้ (ย่อหน้า 3) ตัดตัวที่พูดเกินกว่าบทความ (main reason)", ST),
 ("detail", 5, "According to the passage, which of these did NOT happen after the ban?",
  "The council moved the market to the highway.", ["Families cycled into town from nearby villages.", "Teenagers started selling used books.", "Musicians began performing in the streets."],
  "บทความไม่ได้บอกว่าย้ายตลาด ห้างริมทางหลวงเป็นแค่สิ่งที่เจ้าของร้านกลัวว่าลูกค้าจะไป",
  ["ย่อหน้า 3: Families started cycling in from nearby villages", "ย่อหน้า 3: teenagers set up a weekly second-hand book stall (used = second-hand)", "ย่อหน้า 3: street musicians appeared"],
  "คำถาม NOT → เช็กทีละตัวกับย่อหน้า 3 ตัวที่หาในบทความไม่เจอคือคำตอบ ระวังคำที่ยกมาจากส่วนอื่น (highway)", ST),
 ("inference", 8, "Mrs. Wanida's final words (\"But don't tell the council I said so\") suggest that she",
  "is admitting her mistake in a light-hearted way.", ["still believes the ban is a bad idea.", "is afraid the council will punish her.", "wants the council to end car-free Sundays."],
  "เธอพูดว่า I was wrong พร้อมหัวเราะ ประโยคสุดท้ายจึงเป็นการพูดเล่น ยอมรับว่าผิดแต่ไม่อยากเสียหน้าต่อสภา",
  ["ขัดกับ I was wrong", "แปลตรงตัวเกินไป เธอพูดขณะหัวเราะ ไม่ได้กลัวจริง", "ขัดกับที่เธอยอมรับว่าเคยคิดผิด และยอดขายเพิ่มขึ้น"],
  "น้ำเสียงผู้พูด: ดูคำบรรยายรอบคำพูด (laughing) + I was wrong → พูดเล่น ไม่ใช่ความหมายตรงตัว", M),
]
rc = [item(n, "rc", qt, None, lv, q, c, w, why, wn, tr, tl, "question") for n, (qt, lv, q, c, w, why, wn, tr, tl) in enumerate(RCI, 24)]

allq = qr + conv1 + conv2 + tc + rc
assert len(allq) == 30 and [i["n"] for i in allq] == list(range(1, 31))
lv = [i["difficulty_level"] for i in allq]
cef = Counter(i["cefr"] for i in allq)
assert dict(cef) == {"A2": 3, "B1": 15, "B2": 10, "C1": 2}, cef
print("keys", dict(sorted(Counter(i["key"] for i in allq).items())), "cefr", dict(sorted(cef.items())), "avg level", round(sum(lv) / len(lv), 2))
for body in (CONV1, CONV2, TC, RC):
    print("words", len(body.split()))
for b, body in ((range(6, 11), CONV1), (range(11, 16), CONV2), (range(16, 24), TC)):
    assert all(f"[{n}]" in body for n in b)

out = {"set_id": "UT-001", "exam": "tcas_tgat1_english_style", "version": 2, "created": "2026-11-27",
       "note": "EZPZ original 30-item short test in the style of TGAT1 (mytcas blueprint 91). Not an official TCAS paper. "
               "Version 2 (2026-12-01): all items rewritten and recalibrated to the real TGAT1 difficulty (national mean about 40%; mix A2 3 / B1 15 / B2 10 / C1 2, average level about 5.0).",
       "minutes": 30, "pass_items": None,
       "sections": [["qr", "ถาม-ตอบ"], ["conv", "บทสนทนา"], ["tc", "เติมข้อความ"], ["rc", "อ่านจับใจความ"]],
       "meta": {"title": "TGAT1 ภาษาอังกฤษ แบบสั้น", "bar": "TGAT1 แบบสั้น 30 ข้อ · แนะนำ: ถาม-ตอบ + บทสนทนา 12 นาที เติมข้อความ + อ่าน 18 นาที",
                "note": "ข้อสอบชุดนี้ EZPZ แต่งขึ้นใหม่ตามโครงสร้าง TGAT1 การสื่อสารภาษาอังกฤษ (ครึ่งหนึ่งของข้อสอบจริง) ไม่ใช่ข้อสอบจริงและไม่ได้มาจาก ทปอ. "
                        "ปรับความยากให้ใกล้ข้อสอบจริงแล้ว (ค่าเฉลี่ยระดับประเทศราว 40%) จึงเทียบกับค่าเฉลี่ยประเทศได้คร่าว ๆ คะแนนที่ได้เป็นค่าประมาณ",
                "scale": 100, "national_mean": 40.17, "mean_year": "2569",
                "lessons": {"qr": "U02", "conv": "U03", "tc": "U04, U05", "rc": "U07, U08"},
                "goal": "สอบเข้ามหาวิทยาลัย (TGAT / A-Level)", "src": "tgat"},
       "items": qr,
       "sets": [
           {"group_id": "UT-001-C1", "section": "conv", "passages": [{"passage_type": "dialogue", "title": "", "body": CONV1}], "items": conv1},
           {"group_id": "UT-001-C2", "section": "conv", "passages": [{"passage_type": "dialogue", "title": "", "body": CONV2}], "items": conv2},
           {"group_id": "UT-001-T1", "section": "tc", "passages": [{"passage_type": "article", "title": "", "body": TC}], "items": tc},
           {"group_id": "UT-001-R1", "section": "rc", "passages": [{"passage_type": "article", "title": "", "body": RC}], "items": rc},
       ]}
p = ROOT / "items" / "uni" / "UT-001.json"
p.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("wrote", p)
