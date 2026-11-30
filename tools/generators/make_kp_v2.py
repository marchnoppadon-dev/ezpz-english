"""Write the ก.พ. ภาค ก English sets at the real paper's level (version 2, 2026-12-01):
items/gov/KP-001.json (free diagnostic), KP-002.json and KP-003.json (G12 mocks).

Owner decision 1 Dec 2026: as hard as the real exam (review/exam-difficulty-2026-12.md section 3).
Each set: 25 items (conversation 5, grammar 5, vocabulary 5, reading 2 passages x 5), pass 13,
CEFR A2 6 + B1 14 + B2 5, average level 4.4 (scale 3 = A2, 4-5 = B1, 6-7 = B2).
All content is original EZPZ writing; nothing is copied from any OCSC paper.

Each row lists the right answer first and the 3 wrong answers with their reasons; the letter of the key
comes from the set's KEYS string, the wrong answers fill the other letters in order.
Usage (repo root): py -3.12 -X utf8 tools/generators/make_kp_v2.py   then rerun tools/apply_patches.py
"""
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
L = "ABCD"
CEFR = {3: "A2", 4: "B1", 5: "B1", 6: "B2", 7: "B2"}
SYN = "\nThe word \"{w}\" is closest in meaning to ______."
OPP = "\nWhich word is OPPOSITE in meaning to \"{w}\"? ______"
STOP = set("a an the to of in on at for and or but is are was were be been it this that with by as from i you he she we they".split())
NOTE_V2 = (" Recalibrated on 2026-12-01 to the real paper's level (owner decision): A2 6, B1 14, B2 5 items, "
           "average difficulty level about 4.4; B1 grammar, formal notices and letters, office and government-service vocabulary.")


def toks(s):
    return re.findall(r"[a-z']+", (s or "").lower())


def item(set_id, n, letter, section, row, pool, reading=False):
    qtype, rule, lvl, text, key, wrong, why, trick, tlevel = row
    assert len(wrong) == 3 and letter in L
    others = [x for x in L if x != letter]
    opts = {letter: key}
    notes = {}
    for x, (d, note) in zip(others, wrong):
        opts[x] = d
        assert note.strip(), (set_id, n, d)
        notes[x] = note
    opts = {x: opts[x] for x in L}
    iid = f"{set_id}-{n:02d}"
    # the same checks as tools/qc_items.py, so a bad row fails here
    vals = [v.strip().lower() for v in opts.values()]
    assert len(set(vals)) == 4, (iid, "OPT")
    kl, mo = len(key), max(len(d) for d, _ in wrong)
    assert not (kl > 25 and kl > 1.6 * mo), (iid, "LONG", kl, mo)
    if "______" in text:
        st = set(toks(text)) - STOP
        echo = {w for w in (set(toks(key)) - STOP) & st if len(w) > 3}
        assert not echo or any(echo & (set(toks(d)) - STOP) for d, _ in wrong), (iid, "ECHO", echo)
    if not reading:
        assert text.count("______") == 1, iid
    d = {"item_id": iid, "section": section, "question_type": qtype, "rule": rule, "difficulty_level": lvl,
         "cefr": CEFR[lvl], "domain": "civil_service", ("question" if reading else "stem"): text, "options": opts,
         "key": letter, "rationale_th": why, "distractor_notes_th": notes, "trick_th": trick, "trick_level": tlevel,
         "status": "draft", "pool": pool, "n": n}
    return d


def build(set_id, pool, keys, conv, gram, vocab, reading, old_note):
    keys = keys.replace(" ", "")
    assert len(keys) == 25
    its, n = [], 1
    for sec, rows in (("conversation", conv), ("grammar", gram), ("vocabulary", vocab)):
        assert len(rows) == 5, (set_id, sec)
        for r in rows:
            its.append(item(set_id, n, keys[n - 1], sec, r, pool)); n += 1
    sets = []
    assert len(reading) == 2
    for gid, ptype, title, body, qs in reading:
        w = len(body.split())
        assert 130 <= w <= 230, (set_id, gid, w)
        assert len(qs) == 5
        g = {"group_id": f"{set_id}-{gid}", "section": "reading",
             "passages": [{"passage_type": ptype, "title": title, "body": body}], "items": []}
        for q in qs:
            g["items"].append(item(set_id, n, keys[n - 1], "reading", q, pool, reading=True)); n += 1
        sets.append(g)
    allq = its + [q for g in sets for q in g["items"]]
    cefr = Counter(q["cefr"] for q in allq)
    assert cefr == {"A2": 6, "B1": 14, "B2": 5}, (set_id, cefr)
    kc = Counter(q["key"] for q in allq)
    assert max(kc.values()) <= 7, (set_id, kc)
    avg = sum(q["difficulty_level"] for q in allq) / 25
    assert 4.3 <= avg <= 4.5, (set_id, avg)
    print(set_id, dict(sorted(cefr.items())), f"avg {avg:.2f}", dict(sorted(kc.items())),
          "words", [len(g["passages"][0]["body"].split()) for g in sets])
    return {"set_id": set_id, "exam": "ocsc_pak_kor_english_style", "version": 2, "created": "2026-11-27",
            "updated": "2026-12-01", "note": old_note + NOTE_V2, "pass_items": 13, "minutes": 30,
            "items": its, "sets": sets}


# =====================================================================================  KP-001 (free diagnostic)
KP1_CONV = [
 ("function", "C8", 3, "A: Good morning. I have an appointment with the district officer at ten.\nB: ______ He'll see you in a few minutes.",
  "Please take a seat.",
  [("Yes, I'm the district officer.", "B บอกต่อว่า He'll see you แปลว่า B ไม่ใช่นายอำเภอเอง จึงขัดกัน"),
   ("You're welcome. Any time.", "ใช้ตอบคำขอบคุณ แต่ A แค่แจ้งว่ามีนัด ไม่ได้ขอบคุณ"),
   ("I'm sorry to hear that.", "ใช้ตอบข่าวร้าย การมีนัดไม่ใช่ข่าวร้าย")],
  "A แจ้งว่ามีนัด และ B บอกว่าอีกไม่กี่นาทีจะได้พบ จึงเชิญให้นั่งรอก่อน",
  "อ่านประโยคหลังช่องก่อน (He'll see you in a few minutes = รอแป๊บ) → คำเชิญให้นั่งรอ", "solve"),
 ("function", "C2", 3, "A: I'm terribly sorry. I sent you the wrong file this morning.\nB: ______ Just send me the correct one before noon.",
  "No problem at all.",
  [("It was my pleasure.", "ใช้ตอบคำขอบคุณ แต่ A กำลังขอโทษ"),
   ("I'm glad to hear that.", "ใช้ตอบข่าวดี การส่งไฟล์ผิดไม่ใช่ข่าวดี"),
   ("Yes, you are very sorry.", "ทวนคำ sorry ของ A และฟังไม่สุภาพ ไม่ใช่การรับคำขอโทษ")],
  "A ขอโทษที่ส่งไฟล์ผิด B ไม่ถือโทษ แล้วขอให้ส่งไฟล์ที่ถูกมา จึงตอบ No problem at all",
  "I'm sorry → No problem / That's all right ตัดตัวที่ทวนคำ sorry", "solve"),
 ("function", "C8", 3, "A: I'd like to apply for a new ID card. Mine has expired.\nB: ______",
  "Please take a queue number first.",
  [("Congratulations on your new card.", "ยินดีด้วยไม่เข้ากับคนที่มาขอทำบัตรใหม่เพราะบัตรหมดอายุ"),
   ("I applied for mine online.", "เล่าเรื่องของตัวเอง ไม่ได้บอกขั้นตอนให้ผู้มาติดต่อ"),
   ("Your card will expire next year.", "A บอกแล้วว่าบัตรหมดอายุแล้ว จะหมดปีหน้าไม่ได้")],
  "เจ้าหน้าที่ตอบผู้มาขอทำบัตรด้วยขั้นตอนแรก คือให้รับบัตรคิว",
  "ผู้มาติดต่อขอบริการ → เจ้าหน้าที่บอกขั้นตอนต่อไป (take a queue / fill in this form)", "solve"),
 ("function", "C11", 4, "A: Would you be able to cover my shift at the service counter on Friday?\nB: ______ I've already promised to attend a training course that day.",
  "I'd like to, but I'm afraid I can't.",
  [("Yes, of course. I'm free all day.", "บอกว่าว่างทั้งวัน ขัดกับประโยคหลังที่บอกว่าต้องไปอบรม"),
   ("Not at all. Please go ahead.", "ใช้ตอบ Would you mind...? (ไม่รังเกียจ) แต่ A ถามว่า B ทำแทนได้ไหม"),
   ("That's very kind of you to offer.", "ใช้ขอบคุณเมื่ออีกฝ่ายเสนอช่วย แต่ A เป็นฝ่ายขอร้อง")],
  "ประโยคหลังช่องบอกว่า B ต้องไปอบรมวันนั้น จึงต้องปฏิเสธอย่างสุภาพ I'd like to, but...",
  "ประโยคหลังช่องให้เหตุผลว่าไม่ว่าง → ตอบปฏิเสธสุภาพ I'd like to, but... / I'm afraid...", "solve"),
 ("function", "C8", 5, "A: Do you happen to know when the new regulations take effect?\nB: ______ You'd better ask the Legal Affairs Division.",
  "I'm not sure, to be honest.",
  [("On 1 October, according to the memo.", "ถ้า B รู้วันที่แล้ว ก็ไม่ต้องแนะนำให้ไปถามกองกฎหมาย จึงขัดกับประโยคหลัง"),
   ("Yes, I happen to know them.", "ทวนคำ happen และตอบว่ารู้จักกฎ (know them) แต่ไม่ได้บอกวัน"),
   ("They took effect very well.", "take effect = มีผลบังคับใช้ ไม่ได้แปลว่าได้ผลดี และเป็นอดีตทั้งที่ A ถามถึงกฎใหม่")],
  "B แนะนำให้ไปถามกองกฎหมาย แปลว่า B ไม่รู้คำตอบ จึงตอบ I'm not sure",
  "You'd better ask... (ไปถามคนอื่นเถอะ) = ผู้พูดไม่รู้ → ตัดตัวที่ให้คำตอบชัด ๆ", "meaning"),
]
KP1_GRAM = [
 ("agreement", "SV3", 3, "Each of the request forms ______ its own reference number.",
  "has",
  [("have", "ประธานจริงคือ Each ซึ่งเป็นเอกพจน์ ไม่ใช่ forms จึงใช้ have ไม่ได้"),
   ("having", "V-ing ทำหน้าที่กริยาแท้ของประโยคเองไม่ได้"),
   ("were having", "have ที่แปลว่า 'มี' ไม่ใช้รูป continuous และ were เป็นพหูพจน์")],
  "Each of + นามพหูพจน์ ยังใช้กริยาเอกพจน์ จึงใช้ has",
  "Each / Every / Each of → กริยาเอกพจน์ (has / is)", "solve"),
 ("tense", "T4", 4, "The district office ______ more than 2,000 complaints since the hotline opened in May.",
  "has received",
  [("received", "past simple ใช้กับเรื่องที่จบแล้ว แต่ since บอกว่านับต่อเนื่องมาถึงตอนนี้"),
   ("receives", "present simple ใช้กับเรื่องที่ทำเป็นประจำ ใช้คู่กับ since ไม่ได้"),
   ("is receiving", "บอกว่ากำลังรับอยู่ขณะนี้ ไม่ได้บอกยอดรวมตั้งแต่เดือนพฤษภาคม")],
  "since + จุดเริ่มต้นในอดีต และนับยอดรวมมาถึงปัจจุบัน ใช้ present perfect: has received",
  "เห็น since / for + ช่วงเวลา → has / have + V3", "solve"),
 ("connector", "CX", 4, "______ the heavy rain, the vaccination service continued as planned.",
  "Despite",
  [("Although", "Although ต้องตามด้วยประโยค (ประธาน + กริยา) แต่ the heavy rain เป็นแค่คำนาม"),
   ("Because", "Because ต้องตามด้วยประโยค และความหมายผิด ฝนไม่ได้เป็นเหตุให้บริการดำเนินต่อ"),
   ("However", "However ใช้เชื่อมสองประโยคและตามด้วยจุลภาค วางหน้าคำนามแบบนี้ไม่ได้")],
  "หลังช่องเป็นคำนาม (the heavy rain) และความหมายขัดกัน (ฝนตกหนัก แต่ยังให้บริการ) จึงใช้ Despite",
  "ดูสิ่งที่ตามหลังช่อง: คำนาม → Despite / Because of · ประโยค → Although / Because แล้วค่อยดูความหมาย ขัดกัน = Despite", "solve"),
 ("relative", "RC", 4, "Applicants ______ documents are incomplete will be contacted by e-mail.",
  "whose",
  [("who", "who ต้องตามด้วยกริยา แต่หลังช่องเป็นคำนาม documents"),
   ("which", "which ใช้แทนสิ่งของ แต่คำหน้าเป็นคน (Applicants)"),
   ("whom", "whom เป็นกรรม ต้องตามด้วยประธาน + กริยา ไม่ใช่คำนามที่เป็นของคำหน้า")],
  "documents เป็นของผู้สมัคร (เอกสารของผู้สมัคร) จึงใช้ whose + คำนาม",
  "หลังช่องเป็นคำนามที่เป็นของคำหน้า → whose", "solve"),
 ("conditional", "IF3", 5, "If the committee had read the report more carefully, it ______ the error.",
  "would have noticed",
  [("would notice", "เป็น if แบบที่ 2 (สมมติตอนนี้) แต่ประโยค if ใช้ had read ซึ่งเป็นแบบที่ 3"),
   ("will notice", "เป็น if แบบที่ 1 ใช้กับเรื่องที่ยังเป็นไปได้ ไม่ใช่เรื่องในอดีตที่ไม่ได้เกิด"),
   ("had noticed", "had + V3 ใช้ในประโยค if ส่วนประโยคหลักของแบบที่ 3 ต้องมี would have")],
  "had read = สมมติเรื่องในอดีตที่ไม่ได้เกิด (if แบบที่ 3) ประโยคหลักใช้ would have + V3",
  "If + had + V3 → would have + V3", "solve"),
]
KP1_VOCAB = [
 ("context", "V1", 5, "Please ______ a copy of your house registration to the application form.",
  "attach",
  [("apply", "apply = สมัคร ยื่นคำขอ ใช้กับ for ไม่ได้แปลว่าแนบเอกสาร"),
   ("attend", "attend = เข้าร่วม (ประชุม อบรม) ไม่ใช้กับเอกสาร"),
   ("attract", "attract = ดึงดูด สะกดคล้ายแต่ความหมายไม่เข้า")],
  "attach ... to ... = แนบ...กับ... ใช้กับสำเนาเอกสารที่แนบคำร้อง",
  "ดูคำคู่: attach A to B (แนบ) ตัวเลือกที่สะกดคล้ายกัน (att-) เป็นตัวลวง", "meaning"),
 ("synonym", "V3", 6, "The meeting was adjourned until Monday because several members were absent." + SYN.format(w="adjourned"),
  "suspended",
  [("cancelled", "cancelled = ยกเลิกไปเลย แต่ until Monday บอกว่าจะประชุมต่อวันจันทร์"),
   ("recorded", "recorded = บันทึกไว้ ไม่เกี่ยวกับการหยุดประชุม"),
   ("extended", "extended = ขยายเวลาให้นานขึ้น ตรงข้ามกับการหยุดพักไว้ก่อน")],
  "adjourn = พักหรือเลื่อนการประชุมไปต่อภายหลัง ตรงกับ suspended (ระงับไว้ชั่วคราว) และมี until Monday ยืนยัน",
  "until Monday = ยังจะประชุมต่อ → ตัด cancelled ที่แปลว่าเลิกเลย", "meaning"),
 ("synonym", "V1", 6, "Officials must not disclose personal information about applicants." + SYN.format(w="disclose"),
  "reveal",
  [("collect", "collect = เก็บรวบรวม เจ้าหน้าที่ต้องเก็บข้อมูลผู้สมัครอยู่แล้ว จึงไม่ใช่สิ่งที่ห้าม"),
   ("protect", "protect = ปกป้อง ความหมายตรงข้าม เพราะห้ามเปิดเผยก็เพื่อปกป้องข้อมูล"),
   ("update", "update = ปรับให้เป็นปัจจุบัน ไม่เกี่ยวกับการเปิดเผย")],
  "disclose = เปิดเผย ตรงกับ reveal ประโยคนี้คือห้ามเปิดเผยข้อมูลส่วนตัว",
  "dis- + close (ปิด) = เปิดออก → reveal แล้วลองแทนในประโยค", "meaning"),
 ("synonym", "V2", 6, "The government has allocated 50 million baht to flood relief this year." + SYN.format(w="allocated"),
  "set aside",
  [("borrowed", "borrowed = กู้ยืมมา ไม่ใช่การกันงบไว้ใช้"),
   ("collected", "collected = เก็บรวบรวม (เช่น ภาษี เงินบริจาค) ไม่ใช่การจัดสรรไปให้"),
   ("refunded", "refunded = คืนเงิน ไม่เกี่ยวกับการจัดงบให้งานช่วยน้ำท่วม")],
  "allocate ... to ... = จัดสรร กันเงินไว้สำหรับงานใดงานหนึ่ง ตรงกับ set aside",
  "คำศัพท์งบประมาณ: allocate / set aside = กันงบไว้ให้ ...to + งาน", "meaning"),
 ("collocation", "V5", 5, "All units must ______ the deadline of 30 September for budget requests.",
  "meet",
  [("make", "make ใช้กับ decision, request แต่ไม่ใช้กับ deadline"),
   ("do", "do ใช้กับงาน (do the work) ไม่ใช้กับ deadline"),
   ("take", "take ใช้กับ action, part แต่ take the deadline ไม่ใช่ภาษาอังกฤษ")],
  "meet a deadline = ทำเสร็จทันกำหนดส่ง เป็นคำคู่ที่ต้องจำ",
  "คำคู่: meet a deadline / make a decision / take action", "solve"),
]
KP1_R1 = """NOTICE TO RESIDENTS
Change to Civil Registration Services

With effect from 1 March, Ban Suan Municipality will introduce an online appointment system at its Civil Registration Office. Residents who wish to register a birth, notify a change of address or request a copy of a house registration document are advised to book a time slot on the municipality website no later than one working day before their visit. Walk-in applicants will continue to be served, but only between 1:00 p.m. and 3:00 p.m., and priority will be given to those with appointments.

The new system is intended to reduce congestion during the morning, when the office has traditionally received the largest number of visitors. Residents aged 60 or over who are unable to use the internet may make an appointment by telephone. All applicants must present their national ID card together with the original versions of any supporting documents; photocopies on their own will not be accepted.

Enquiries should be directed to the Civil Registration Office at 053-123-456, Monday to Friday, 8:30 a.m. to 4:30 p.m."""
KP1_R1_Q = [
 ("purpose", "S1", 3, "What is the notice mainly about?",
  "A new way to book registration services",
  [("The closure of the Civil Registration Office", "สำนักงานยังเปิดและยังรับ walk-in ช่วงบ่าย ไม่มีการปิด"),
   ("A new telephone number for the office", "เบอร์โทรท้ายประกาศเป็นช่องทางสอบถาม ไม่ได้บอกว่าเป็นเบอร์ใหม่"),
   ("New fees for house registration copies", "ประกาศไม่ได้พูดถึงค่าธรรมเนียมเลย")],
  "หัวข้อและย่อหน้าแรกบอกว่าเริ่มใช้ระบบนัดหมายออนไลน์ คือวิธีใหม่ในการจองรับบริการ",
  "ข้อ main idea: อ่านหัวเรื่องและประโยคแรก (introduce an online appointment system)", "strategy"),
 ("detail", "S3", 4, "According to the notice, who may book an appointment by phone?",
  "Older residents who cannot go online",
  [("Any resident who dislikes the website", "ประกาศให้จองทางโทรศัพท์เฉพาะผู้อายุ 60 ขึ้นไปที่ใช้อินเทอร์เน็ตไม่ได้ ไม่ใช่ทุกคน"),
   ("Applicants who need to register a birth", "แจ้งเกิดเป็นบริการหนึ่งที่ต้องจองทางเว็บตามปกติ"),
   ("Walk-in applicants arriving after 1 p.m.", "walk-in คือคนที่ไม่ได้จอง ประกาศไม่ได้ให้คนกลุ่มนี้โทรจอง")],
  "ประกาศบอกว่า Residents aged 60 or over who are unable to use the internet จองทางโทรศัพท์ได้ ตรงกับ older residents who cannot go online",
  "paraphrase: aged 60 or over = older · unable to use the internet = cannot go online", "strategy"),
 ("word_in_context", "N3", 5, "The word \"congestion\" in paragraph 2 is closest in meaning to ______.",
  "crowding",
  [("pollution", "pollution = มลพิษ ใช้กับรถติดบนถนนได้ แต่ในสำนักงานหมายถึงคนแน่น"),
   ("confusion", "confusion = ความสับสน ไม่ได้หมายถึงคนมาก"),
   ("delay", "delay = ความล่าช้า เป็นผลของคนแน่น แต่ไม่ใช่ความหมายของคำนี้")],
  "ประโยคถัดมาบอกว่าช่วงเช้ามีคนมามากที่สุด congestion จึงหมายถึงความแออัด = crowding",
  "ใช้บริบท: when the office has ... the largest number of visitors → คนแน่น", "meaning"),
 ("inference", "N2", 6, "What can be inferred about a resident who arrives at 2:00 p.m. without an appointment?",
  "They may wait longer than people who booked.",
  [("They will not be served that day.", "ประกาศบอกว่า walk-in ยังได้รับบริการช่วง 13.00–15.00 น."),
   ("They must come back before 1:00 p.m.", "ก่อน 13.00 น. เป็นช่วงสำหรับคนที่จองไว้ walk-in มาได้เฉพาะช่วงบ่าย"),
   ("They need to show photocopies only.", "ประกาศบอกว่าสำเนาอย่างเดียวไม่รับ ต้องมีเอกสารตัวจริง")],
  "walk-in ได้รับบริการ แต่ priority will be given to those with appointments คนที่จองได้ก่อน จึงน่าจะต้องรอนานกว่า",
  "อนุมาน: ต้องมีประโยครองรับ (priority ... appointments) ตัดตัวที่ขัดกับบทความตรง ๆ", "strategy"),
 ("detail", "S2", 3, "What must every applicant bring?",
  "Their ID card and original documents",
  [("Only photocopies of their documents", "บทความบอกตรง ๆ ว่า photocopies on their own will not be accepted"),
   ("A printed copy of their appointment", "ประกาศไม่ได้ขอให้พิมพ์ใบนัดมา"),
   ("A letter from the municipality", "ประกาศไม่ได้พูดถึงจดหมายจากเทศบาล")],
  "ย่อหน้าที่ 2 บอกว่าต้องแสดงบัตรประชาชนและเอกสารตัวจริง (original versions)",
  "scan หาคำว่า must present แล้วเทียบตัวเลือก ระวังตัวลวงที่บทความบอกว่าไม่รับ", "strategy"),
]
KP1_R2 = """To: All officers appointed in 2026
From: Human Resources Division
Subject: Compulsory orientation programme

Dear colleagues,

On behalf of the Department of Provincial Development, I would like to welcome you to the civil service. In accordance with Department policy, all newly appointed officers are required to complete a two-day orientation programme, which will be held on 18-19 June in Room 401 of the Training Centre. The programme covers the structure of the Department, the preparation of official correspondence and the code of conduct for state officials.

On the afternoon of the second day, participants will work in small groups to draft official letters, which will then be reviewed by senior staff. Lunch and refreshments will be provided; however, participants are responsible for their own travel arrangements.

Officers who are unable to attend owing to urgent official duties must notify both their supervisor and this Division in writing no later than 10 June. Those who are excused will be enrolled in the next programme in September. Failure to complete the programme within the probation period may delay confirmation of appointment.

Yours sincerely,
Human Resources Division"""
KP1_R2_Q = [
 ("purpose", "S1", 4, "Why was this message sent?",
  "To tell new officers about a training they must attend",
  [("To invite senior staff to review official letters", "senior staff ถูกพูดถึงในฐานะผู้ตรวจจดหมาย แต่ผู้รับข้อความคือข้าราชการบรรจุใหม่"),
   ("To announce changes to the code of conduct", "code of conduct เป็นแค่หัวข้อหนึ่งในการอบรม ไม่มีการเปลี่ยนแปลง"),
   ("To ask officers to apply for a training post", "ไม่มีการรับสมัครตำแหน่งใด ๆ")],
  "ผู้รับคือ officers appointed in 2026 และย่อหน้าแรกบอกว่าทุกคนต้องเข้าอบรมปฐมนิเทศ (compulsory)",
  "ดู To / Subject ก่อน: ผู้รับ + Compulsory orientation = แจ้งการอบรมที่ต้องเข้า", "strategy"),
 ("detail", "S2", 4, "What will participants do on the afternoon of 19 June?",
  "Write draft letters in groups",
  [("Take a test on the code of conduct", "ข้อความไม่ได้พูดถึงการสอบ"),
   ("Visit the Department's provincial offices", "การอบรมจัดในห้อง 401 ของศูนย์ฝึกอบรม ไม่มีการไปดูงาน"),
   ("Review letters written by senior staff", "สลับบทบาท ในข้อความผู้อาวุโสเป็นคนตรวจจดหมายของผู้เข้าอบรม")],
  "19 มิ.ย. คือวันที่สอง ช่วงบ่ายผู้เข้าอบรมแบ่งกลุ่มร่างหนังสือราชการ (draft official letters)",
  "แปลงวันที่เป็น 'วันที่สอง' แล้ว scan หา second day ระวังตัวลวงที่สลับว่าใครทำอะไร", "strategy"),
 ("not_true", "N1", 4, "Which of the following is NOT provided by the Department?",
  "Transport to the Training Centre",
  [("Lunch", "ข้อความบอกว่ามีอาหารกลางวันให้ (Lunch ... will be provided)"),
   ("Refreshments", "ข้อความบอกว่ามีอาหารว่างให้ (refreshments will be provided)"),
   ("Feedback on draft letters", "จดหมายที่ร่างจะถูกผู้อาวุโสตรวจ จึงได้รับคำแนะนำ")],
  "however, participants are responsible for their own travel arrangements = ต้องเดินทางเอง กรมไม่ได้จัดรถให้",
  "ข้อ NOT: หาทีละตัวในบทความ เจอแล้วตัด ตัวที่เหลือคือคำตอบ คำว่า however มักชี้จุดที่ต่างออกไป", "strategy"),
 ("word_in_context", "N3", 5, "The phrase \"owing to\" in paragraph 3 is closest in meaning to ______.",
  "because of",
  [("in spite of", "in spite of = ทั้งที่ ความหมายขัดแย้ง แต่ประโยคนี้บอกเหตุผล"),
   ("instead of", "instead of = แทนที่จะ ไม่ได้บอกเหตุผล"),
   ("according to", "according to = ตามที่...บอก ใช้อ้างแหล่งข้อมูล ไม่ใช่เหตุผล")],
  "unable to attend owing to urgent official duties = มาไม่ได้เพราะติดราชการด่วน owing to = because of",
  "ลองแทนในประโยค: มาไม่ได้ ___ ติดงานด่วน → ต้องเป็นคำบอกเหตุผล", "meaning"),
 ("inference", "N2", 6, "What will most likely happen to an officer who does not complete the programme during probation?",
  "Their appointment may be confirmed late.",
  [("They will be moved to another department.", "ข้อความไม่ได้พูดถึงการย้ายกรม"),
   ("They will have to pay for the training.", "ข้อความไม่ได้พูดถึงค่าใช้จ่ายในการอบรม"),
   ("They must join the September session online.", "รุ่นกันยายนสำหรับคนที่ได้รับอนุญาตให้เลื่อน และไม่ได้บอกว่าเป็นออนไลน์")],
  "ประโยคสุดท้ายบอกว่าถ้าอบรมไม่ครบในช่วงทดลองงาน อาจทำให้การยืนยันการบรรจุล่าช้า (delay confirmation of appointment)",
  "หาประโยคที่พูดถึงเงื่อนไขในคำถาม (Failure to complete ... probation) แล้วจับคู่กับตัวเลือกที่ใช้คำต่างแต่ความหมายเดียวกัน", "strategy"),
]

# =====================================================================================  KP-002 (G12 mock 1)
KP2_CONV = [
 ("function", "C3", 3, "A: Excuse me. Could you tell me where I can renew my driving licence?\nB: ______",
  "Sure. It's Counter 4, upstairs.",
  [("Yes, I could renew it for you.", "ตอบ could ตรงตัวและทวนคำ renew แต่ A ถามว่าต้องไปที่ไหน"),
   ("It usually takes two years.", "ตอบเรื่องระยะเวลา ไม่ได้บอกสถานที่ที่ A ถาม"),
   ("I'm sorry to hear about that.", "ใช้ตอบข่าวร้าย แต่ A กำลังขอให้ช่วยบอกทาง")],
  "Could you tell me where...? ถามสถานที่ จึงตอบรับ (Sure) แล้วบอกว่าอยู่ช่อง 4 ชั้นบน",
  "Could you tell me where...? → Sure + สถานที่ ตัดตัวที่ตอบ Yes, I could ตรงตัว", "solve"),
 ("function", "C1", 3, "A: Thank you for helping me fill in the tax form.\nB: ______",
  "Don't mention it.",
  [("That's all right. It wasn't your fault.", "ใช้ตอบคำขอโทษ แต่ A กำลังขอบคุณ"),
   ("Help yourself to the forms.", "ใช้เชิญให้หยิบของเอง ไม่ได้ตอบคำขอบคุณ"),
   ("Same to you.", "ใช้ตอบคำอวยพร เช่น Have a nice day ไม่ใช่คำขอบคุณ")],
  "ตอบคำขอบคุณใช้ Don't mention it / You're welcome",
  "Thank you → You're welcome / Don't mention it / My pleasure", "solve"),
 ("function", "C4", 3, "A: May I use your stapler for a moment?\nB: ______",
  "Sure, go ahead.",
  [("No, thanks. I've got one.", "ใช้ปฏิเสธเมื่ออีกฝ่ายเสนอของให้ แต่ A เป็นฝ่ายขอยืม"),
   ("Yes, you may be right.", "ทวนคำ may แต่ may be right แปลว่า 'อาจจะถูก' ไม่ใช่การอนุญาต"),
   ("It was nice to meet you.", "ใช้ตอนลากันหลังพบกันครั้งแรก ไม่เกี่ยวกับการขอยืม")],
  "May I...? เป็นการขออนุญาต ตอบให้ยืมได้ด้วย Sure, go ahead",
  "May I / Can I...? → Sure / Go ahead / Of course", "solve"),
 ("function", "C7", 5, "A: Planning Division, Somsak speaking.\nB: Hello. Could I speak to Ms. Ladda, please?\nA: ______ Would you like to leave a message?",
  "I'm afraid she's out of the office today.",
  [("Speaking. What can I do for you?", "Speaking ใช้เมื่อผู้รับสายคือคนที่ถูกขอพูดด้วย แต่ผู้รับสายคือสมศักดิ์ ไม่ใช่ลัดดา"),
   ("Yes, I'll put you through right away.", "ถ้าโอนสายได้ก็ไม่ต้องถามว่าจะฝากข้อความไหม จึงขัดกับประโยคหลัง"),
   ("Sorry, I can't speak English well.", "Could I speak to...? แปลว่าขอพูดกับ... ไม่ได้ถามว่าพูดภาษาได้ไหม")],
  "A ถามต่อว่าจะฝากข้อความไหม แปลว่าคุณลัดดาไม่อยู่ จึงตอบ I'm afraid she's out...",
  "ประโยคหลังช่อง leave a message → คนที่ถูกขอสายไม่อยู่ ตัดตัวที่โอนสายได้", "meaning"),
 ("function", "C6", 4, "A: We're collecting money for the staff who lost their homes in the flood.\nB: ______ How much do people usually give?",
  "I'd be glad to help.",
  [("That's none of my business.", "ปฏิเสธแบบไม่สุภาพ และขัดกับคำถามต่อว่าคนอื่นให้เท่าไร"),
   ("It wasn't my fault at all.", "ใช้แก้ตัวเมื่อถูกกล่าวหา ไม่มีใครกล่าวหา B"),
   ("No, I haven't lost anything.", "ทวนคำ lost แต่ A ไม่ได้ถามว่า B ทำของหาย")],
  "B ถามต่อว่าคนอื่นบริจาคเท่าไร แปลว่า B ยินดีร่วมบริจาค",
  "คำถามหลังช่อง (How much do people usually give?) บอกว่า B ตอบรับ → เลือกคำตอบรับ", "meaning"),
]
KP2_GRAM = [
 ("agreement_passive", "SV1", 3, "The list of successful candidates ______ on the notice board every Friday.",
  "is posted",
  [("are posted", "ประธานจริงคือ The list (เอกพจน์) ไม่ใช่ candidates จึงใช้ are ไม่ได้"),
   ("posts", "active: รายชื่อไม่ได้ติดประกาศเอง ต้องเป็นผู้ถูกกระทำ"),
   ("post", "active และเป็นรูปพหูพจน์ ผิดทั้งความหมายและการผันตามประธาน")],
  "ตัดวลี of successful candidates ออก ประธานจริงคือ The list (เอกพจน์) และรายชื่อถูกติดประกาศ จึงใช้ is posted",
  "ตัด of + นาม ออกแล้วหาประธานจริง + หลังช่องไม่มีกรรม → is/are + V3", "solve"),
 ("passive", "PV3", 4, "All complaints must ______ in writing within 30 days of the incident.",
  "be submitted",
  [("submit", "active: เรื่องร้องเรียนไม่ได้ยื่นเอง ต้องเป็นผู้ถูกยื่น"),
   ("submitted", "หลัง must ต้องเป็น V1 ใส่ V3 ตรง ๆ ไม่ได้ ต้องมี be"),
   ("be submitting", "เป็น continuous แบบ active ยังแปลว่าเรื่องร้องเรียนเป็นผู้ยื่นเอง")],
  "complaints ถูกยื่น จึงเป็น passive และหลัง must ใช้ be + V3: must be submitted",
  "modal + passive → must / should / will + be + V3", "solve"),
 ("tense", "T2", 4, "By the time the inspectors arrived, the staff ______ all the files.",
  "had prepared",
  [("have prepared", "present perfect ผูกกับปัจจุบัน แต่เหตุการณ์ในประโยคนี้จบในอดีตแล้ว (arrived)"),
   ("prepare", "present simple ใช้กับนิสัยหรือความจริง ไม่ตรงกับเรื่องในอดีต"),
   ("will prepare", "future ใช้กับอนาคต แต่ arrived เป็นอดีต")],
  "เตรียมแฟ้มเสร็จก่อนผู้ตรวจมาถึง (อดีตที่เกิดก่อนอีกอดีต) ใช้ past perfect: had prepared",
  "By the time + past simple → อีกประโยคใช้ had + V3", "solve"),
 ("connector", "CX", 4, "The new online service saves time; ______, some older residents still prefer to visit the office in person.",
  "however",
  [("therefore", "therefore = ดังนั้น บอกผลลัพธ์ แต่ประโยคหลังขัดกับประโยคแรก"),
   ("moreover", "moreover = นอกจากนี้ ใช้เพิ่มข้อมูลไปทางเดียวกัน แต่ประโยคหลังขัดกัน"),
   ("because", "because เป็นคำเชื่อมประโยคโดยตรง ไม่ใช้หลัง ; และตามด้วยจุลภาค")],
  "ประโยคแรกบอกข้อดีของบริการออนไลน์ ประโยคหลังบอกว่าบางคนยังชอบมาเอง (still) เป็นความขัดแย้ง จึงใช้ however",
  "; ____ , → คำเชื่อมกลุ่ม however / therefore / moreover ดูว่าขัดกัน (however) หรือเป็นผล (therefore)", "meaning"),
 ("conditional", "IF2", 5, "If the department ______ more staff, it could process applications much faster.",
  "had",
  [("has", "has เป็น if แบบที่ 1 ประโยคหลักต้องใช้ will แต่ประโยคนี้ใช้ could"),
   ("would have", "ห้ามใช้ would ในประโยค if ใช้ได้เฉพาะประโยคหลัก"),
   ("will have", "ห้ามใช้ will ในประโยค if และไม่เข้ากับ could ในประโยคหลัก")],
  "ประโยคหลังใช้ could + V1 = สมมติสิ่งที่ไม่จริงตอนนี้ (if แบบที่ 2) ประโยค if ใช้ past: had",
  "ประโยคหลัง would / could + V1 → ประโยค if ใช้ V2 (were / had)", "solve"),
]
KP2_VOCAB = [
 ("context", "V4", 5, "Mr. Prasert will ______ next September, when he reaches the age of 60.",
  "retire",
  [("resign", "resign = ลาออกเอง ไม่ได้เกิดเพราะอายุครบ 60"),
   ("recruit", "recruit = รับคนเข้าทำงาน เป็นสิ่งที่หน่วยงานทำ ไม่ใช่สิ่งที่คนอายุครบ 60 ทำ"),
   ("remain", "remain = อยู่ต่อ ขัดกับเหตุผลเรื่องอายุครบ 60")],
  "reaches the age of 60 = อายุครบเกษียณ จึงใช้ retire (เกษียณอายุ)",
  "เบาะแสในประโยค (age of 60) ชี้ความหมาย ระวัง resign / retire ที่สะกดคล้ายกัน", "meaning"),
 ("synonym", "V2", 6, "The ministry will scrutinise every budget request before approving it." + SYN.format(w="scrutinise"),
  "examine carefully",
  [("sign quickly", "ตรงข้ามกับความหมาย scrutinise คือดูอย่างละเอียด ไม่ใช่รีบเซ็น"),
   ("turn down", "turn down = ปฏิเสธ แต่ประโยคบอกว่าจะตรวจก่อนอนุมัติ ไม่ใช่ปฏิเสธ"),
   ("send back", "send back = ส่งคืน ไม่ได้บอกเรื่องการตรวจ")],
  "scrutinise = ตรวจพิจารณาอย่างละเอียด ตรงกับ examine carefully",
  "before approving it = ทำก่อนอนุมัติ → การตรวจ ตัดตัวที่เป็นผลลัพธ์ (ปฏิเสธ ส่งคืน)", "meaning"),
 ("synonym", "V4", 6, "Several staff members were reluctant to transfer to the new provincial office." + SYN.format(w="reluctant"),
  "unwilling",
  [("eager", "eager = กระตือรือร้นอยากทำ ความหมายตรงข้าม"),
   ("unable", "unable = ทำไม่ได้ แต่ reluctant คือทำได้แต่ไม่อยากทำ"),
   ("invited", "invited = ได้รับเชิญ ไม่ได้บอกความรู้สึก")],
  "reluctant = ไม่เต็มใจ ลังเล ตรงกับ unwilling",
  "ระวังคู่ unwilling (ไม่อยาก) กับ unable (ไม่สามารถ)", "meaning"),
 ("antonym", "V6", 6, "Wearing a safety helmet is mandatory for all workers on the site." + OPP.format(w="mandatory"),
  "optional",
  [("compulsory", "compulsory = บังคับ ความหมายเหมือน mandatory ไม่ใช่ตรงข้าม"),
   ("official", "official = เป็นทางการ ไม่ได้ตรงข้ามกับคำว่าบังคับ"),
   ("dangerous", "dangerous = อันตราย ไม่เกี่ยวกับการบังคับหรือไม่บังคับ")],
  "mandatory = บังคับ ตรงข้ามคือ optional = เลือกได้ ไม่บังคับ",
  "ข้อ OPPOSITE: ตัวเลือกที่ความหมายเหมือน (compulsory) คือกับดักอันดับหนึ่ง", "meaning"),
 ("phrasal_verb", "PH", 5, "Because of the storm warning, the district has ______ the boat race planned for Sunday.",
  "called off",
  [("called on", "call on = ไปเยี่ยม หรือขอให้ใครทำ ไม่ใช่การยกเลิกงาน"),
   ("put on", "put on = จัดงานขึ้น ขัดกับเหตุผลเรื่องพายุ"),
   ("looked into", "look into = ตรวจสอบ สืบหา ไม่เข้ากับงานแข่งเรือ")],
  "มีพายุจึงต้องยกเลิกงาน call off = cancel",
  "phrasal verb = กริยาคำเดียว: call off = cancel · look into = investigate", "meaning"),
]
KP2_R1 = """NA SAI MUNICIPAL WATERWORKS
Notice of Temporary Water Supply Interruption

Please be informed that the water supply to Moo 2, Moo 5 and Moo 7 of Tambon Na Sai will be interrupted from 9:00 p.m. on Tuesday, 14 April, until 5:00 a.m. on Wednesday, 15 April. The interruption is necessary so that a damaged main pipe beside Route 211 can be replaced. The work has been scheduled overnight in order to minimise inconvenience to households and businesses.

Customers are advised to store enough water for at least one night before the interruption begins. When the supply is restored, the water may look cloudy for a short period. This is not harmful, but customers should let the tap run for a few minutes before use.

If the supply has not returned by 7:00 a.m. on 15 April, please contact the waterworks office on 042-810-330 or report the problem through the office's LINE account. We apologise for any inconvenience caused."""
KP2_R1_Q = [
 ("purpose", "S1", 3, "What is the purpose of this notice?",
  "To warn users that water will be cut off for repairs",
  [("To ask customers to pay their water bills", "ประกาศไม่ได้พูดถึงการชำระค่าน้ำ"),
   ("To announce a new way to report problems", "LINE เป็นช่องทางแจ้งปัญหาท้ายประกาศ ไม่ใช่เรื่องหลัก"),
   ("To explain why water prices will rise", "ประกาศไม่ได้พูดถึงราคาน้ำ")],
  "ประกาศแจ้งว่าน้ำจะหยุดไหลชั่วคราวเพื่อเปลี่ยนท่อที่ชำรุด",
  "หัวเรื่อง (Temporary Water Supply Interruption) บอกจุดประสงค์ ตัดตัวที่เป็นรายละเอียดท้ายประกาศ", "strategy"),
 ("detail", "S2", 3, "How long will the water supply be interrupted?",
  "About eight hours",
  [("About two hours", "ตัวเลข 2 มาจาก Moo 2 ไม่ใช่จำนวนชั่วโมง"),
   ("One full day", "เริ่ม 3 ทุ่มถึงตี 5 ไม่ถึงหนึ่งวัน"),
   ("Two days", "วันที่ 14–15 เม.ย. เป็นคืนเดียวต่อเนื่อง ไม่ใช่สองวันเต็ม")],
  "21.00 น. ถึง 05.00 น. = 8 ชั่วโมง",
  "ข้อเวลา: นับจากเวลาเริ่มถึงเวลาสิ้นสุด อย่าดูแค่วันที่", "strategy"),
 ("detail", "S3", 4, "Why will the work be done at night?",
  "To cause fewer problems for water users",
  [("Because the road is closed during the day", "ประกาศไม่ได้บอกว่าถนนปิดตอนกลางวัน"),
   ("Because the pipe gets too hot in the day", "ประกาศไม่ได้พูดถึงอุณหภูมิของท่อ"),
   ("To save electricity for the office", "ประกาศไม่ได้พูดถึงการประหยัดไฟ")],
  "in order to minimise inconvenience to households and businesses = เพื่อให้ผู้ใช้น้ำเดือดร้อนน้อยที่สุด",
  "paraphrase: minimise inconvenience = cause fewer problems · households and businesses = water users", "strategy"),
 ("word_in_context", "N3", 5, "The word \"restored\" in paragraph 2 is closest in meaning to ______.",
  "brought back",
  [("cleaned", "น้ำที่กลับมาอาจยังขุ่น จึงไม่ได้แปลว่าทำให้สะอาด"),
   ("increased", "increased = เพิ่มขึ้น แต่ประโยคหมายถึงน้ำกลับมาไหลอีกครั้ง"),
   ("checked", "checked = ตรวจสอบ ไม่ได้แปลว่ากลับมาใช้ได้")],
  "When the supply is restored = เมื่อน้ำกลับมาไหลตามเดิม restore = นำกลับคืน",
  "re- = กลับมาอีกครั้ง แล้วลองแทนในประโยค: When the supply is brought back", "meaning"),
 ("inference", "N2", 6, "What should a customer most likely do if the water looks cloudy at 6:00 a.m. on 15 April?",
  "Let the tap run for a few minutes",
  [("Call the waterworks office at once", "ให้โทรแจ้งเมื่อน้ำยังไม่มาถึง 7 โมง แต่ตอนนี้น้ำมาแล้ว แค่ขุ่น"),
   ("Store more water for another night", "การเก็บน้ำต้องทำก่อนน้ำหยุดไหล ไม่ใช่หลังน้ำกลับมา"),
   ("Stop using the water for a whole day", "ประกาศบอกว่าน้ำขุ่นไม่เป็นอันตราย แค่เปิดทิ้งไว้สักครู่")],
  "6 โมงเช้าน้ำกลับมาแล้ว (หลังตี 5) และประกาศบอกว่าน้ำขุ่นไม่อันตราย ให้เปิดก๊อกทิ้งไว้ไม่กี่นาที",
  "อนุมาน: ใส่สถานการณ์ในคำถามลงในเงื่อนไขของบทความ (น้ำมาแล้ว + ขุ่น) แล้วหาประโยคที่ตรงเงื่อนไขนั้น", "strategy"),
]
KP2_R2 = """Provincial hospital widens video consultation service

Patients with long-term illnesses at Thung Sai Provincial Hospital will soon be able to see their doctors by video call instead of travelling to the hospital for every check-up, the hospital director announced on Monday.

The service, which was tested with 300 diabetes patients last year, will be extended to patients with high blood pressure and heart disease from 1 July. According to the hospital, patients in the trial saved an average of 450 baht per visit on transport and did not have to take a day off work. Medicines prescribed during a video call are sent to the patient's nearest sub-district health centre, where they can be collected free of charge.

However, the director stressed that video calls are not suitable for every patient. Those who need blood tests, or whose condition has become worse, must still attend in person. Patients who wish to join should register with a nurse at their next appointment and must have a smartphone with an internet connection.

The hospital hopes the scheme will cut waiting times at its outpatient department, where about 1,200 patients are seen each day."""
KP2_R2_Q = [
 ("main_idea_purpose", "S1", 4, "What is the article mainly about?",
  "A hospital widening its online doctor service",
  [("A new hospital being built in the province", "บทความพูดถึงบริการของโรงพยาบาลเดิม ไม่มีการสร้างโรงพยาบาลใหม่"),
   ("A shortage of doctors at the hospital", "บทความไม่ได้บอกว่าหมอขาดแคลน"),
   ("A rise in the number of diabetes patients", "ผู้ป่วยเบาหวาน 300 คนเป็นกลุ่มทดลอง ไม่ใช่ข่าวว่าผู้ป่วยเพิ่มขึ้น")],
  "หัวข่าวและย่อหน้าแรกบอกว่าโรงพยาบาลขยายบริการพบแพทย์ทางวิดีโอ",
  "ข่าว: หัวข่าว + ย่อหน้าแรกคือใจความหลัก ตัวเลขในย่อหน้าต่อมาเป็นรายละเอียด", "strategy"),
 ("detail", "S2", 4, "Who could use the service before 1 July?",
  "Diabetes patients in the trial",
  [("All patients with heart disease", "ผู้ป่วยโรคหัวใจจะเริ่มใช้ได้ตั้งแต่ 1 ก.ค. ไม่ใช่ก่อนหน้านั้น"),
   ("Anyone who owns a smartphone", "สมาร์ตโฟนเป็นเงื่อนไขหนึ่ง แต่ไม่ได้แปลว่าใครก็ใช้ได้"),
   ("Patients with high blood pressure", "ผู้ป่วยความดันสูงจะเริ่มใช้ได้ตั้งแต่ 1 ก.ค.")],
  "บริการนี้ทดลองกับผู้ป่วยเบาหวาน 300 คนเมื่อปีที่แล้ว และจะขยายไปกลุ่มอื่นตั้งแต่ 1 ก.ค.",
  "คำถามมีวันที่ (before 1 July) → scan หาวันที่นั้น แล้วดูว่ากลุ่มไหนอยู่ก่อนหรือหลัง", "strategy"),
 ("not_true", "N1", 4, "Which is NOT mentioned as a benefit for patients in the trial?",
  "Having blood tests at home",
  [("Saving money on transport", "บทความบอกว่าประหยัดค่าเดินทางเฉลี่ย 450 บาทต่อครั้ง"),
   ("Not having to take a day off", "บทความบอกว่าไม่ต้องลางาน (did not have to take a day off work)"),
   ("Collecting medicine nearby", "บทความบอกว่ารับยาได้ที่ รพ.สต. ใกล้บ้านโดยไม่เสียเงิน")],
  "บทความบอกว่าผู้ที่ต้องตรวจเลือดยังต้องมาโรงพยาบาล จึงไม่มีการตรวจเลือดที่บ้าน",
  "ข้อ NOT: หาทีละตัวในบทความแล้วตัด ตัวที่บทความบอกตรงข้าม (ต้องมาตรวจเลือดเอง) คือคำตอบ", "strategy"),
 ("word_in_context", "N3", 5, "The word \"stressed\" in paragraph 3 is closest in meaning to ______.",
  "emphasised",
  [("worried", "stressed ที่แปลว่า 'เครียด' ใช้กับความรู้สึก แต่ในประโยคนี้ตามด้วย that + ข้อความที่พูด"),
   ("denied", "denied = ปฏิเสธว่าไม่จริง แต่ผู้อำนวยการยืนยันข้อความนั้น"),
   ("suggested", "suggested = เสนอแนะ เบากว่า ไม่ได้มีความหมายว่าย้ำ")],
  "the director stressed that... = ผู้อำนวยการย้ำว่า... stress ในที่นี้ = emphasise",
  "stress + that + ข้อความ = ย้ำ ไม่ใช่เครียด ข้อสอบชอบใช้ความหมายที่สองของคำ", "meaning"),
 ("inference", "N2", 6, "Which patient would most likely be asked to come to the hospital in person?",
  "A heart patient whose symptoms are worse",
  [("A diabetes patient whose condition is stable", "อาการคงที่จึงใช้วิดีโอคอลได้ตามปกติ"),
   ("A patient who lives far from the hospital", "คนบ้านไกลคือกลุ่มที่บริการนี้ช่วยประหยัดค่าเดินทาง"),
   ("A patient who works on weekdays", "บริการนี้ช่วยให้ไม่ต้องลางาน คนทำงานจึงเหมาะกับวิดีโอคอล")],
  "ผู้ที่อาการแย่ลง (whose condition has become worse) ต้องมาพบแพทย์ที่โรงพยาบาล",
  "อนุมาน: จับคู่ตัวเลือกกับเงื่อนไข must still attend in person (ตรวจเลือด / อาการแย่ลง)", "strategy"),
]

# =====================================================================================  KP-003 (G12 mock 2)
KP3_CONV = [
 ("function", "C9", 3, "A: Excuse me. How can I get to the Provincial Hall from here?\nB: ______",
  "Take bus number 8 to the end.",
  [("It takes about twenty minutes.", "ตอบว่าใช้เวลานานเท่าไร แต่ A ถามว่าไปอย่างไร (How can I get to)"),
   ("Yes, you can get it here.", "ตอบ Yes/No ทั้งที่เป็นคำถาม How และทวนคำ get"),
   ("It was built in 1975.", "ตอบเรื่องปีที่สร้าง ไม่เกี่ยวกับการเดินทาง")],
  "How can I get to...? ถามวิธีเดินทาง จึงตอบให้ขึ้นรถเมล์สาย 8",
  "How can I get to...? → บอกวิธีไป (take a bus / go straight) ตัด How long ที่ถามเวลา", "solve"),
 ("function", "C11", 3, "A: Would you like to join us for dinner after the seminar?\nB: ______ I have to finish a report tonight.",
  "I'd love to, but I can't.",
  [("Yes, I'd love to come.", "ตอบรับคำชวน แต่ประโยคหลังบอกว่าต้องทำรายงาน จึงขัดกัน"),
   ("Sure, it was delicious.", "เป็นอดีต (was) ใช้พูดถึงอาหารที่กินไปแล้ว ไม่ใช่ตอบคำชวน"),
   ("No, I don't like you.", "ไม่สุภาพ และไม่ตรงกับเหตุผลเรื่องรายงาน")],
  "B ต้องทำรายงานคืนนี้ จึงปฏิเสธคำชวนอย่างสุภาพ I'd love to, but...",
  "ประโยคหลังช่องเป็นเหตุผลว่าไม่ว่าง → ปฏิเสธสุภาพ I'd love to, but...", "solve"),
 ("function", "C6", 3, "A: I've just been offered a position at the Ministry of Commerce.\nB: ______",
  "Congratulations! Well done.",
  [("I'm sorry to hear that.", "ใช้ตอบข่าวร้าย แต่การได้งานเป็นข่าวดี"),
   ("Never mind. Try again.", "ใช้ให้กำลังใจคนที่ทำไม่สำเร็จ แต่ A ได้งานแล้ว"),
   ("Thank you. You too.", "ใช้ตอบคำอวยพร แต่ A แค่บอกข่าว ไม่ได้อวยพร B")],
  "A บอกข่าวดีว่าได้งาน จึงแสดงความยินดี",
  "ข่าวดี → Congratulations · ข่าวร้าย → I'm sorry to hear that", "solve"),
 ("function", "C8", 4, "A: I'd like to apply for a business licence. What do I need to bring?\nB: ______",
  "A copy of your ID card and two photos.",
  [("It usually takes five working days.", "ตอบเรื่องระยะเวลา แต่ A ถามว่าต้องนำอะไรมา"),
   ("You can collect it at Counter 2.", "บอกจุดรับใบอนุญาต ซึ่งเป็นขั้นหลัง ไม่ได้ตอบว่าต้องนำอะไรมา"),
   ("I'm afraid I've lost my licence.", "เป็นคำพูดของคนทำใบอนุญาตหาย ไม่ใช่คำตอบของเจ้าหน้าที่")],
  "What do I need to bring? ถามเอกสารที่ต้องใช้ จึงตอบสำเนาบัตรประชาชนและรูปถ่าย",
  "จับคำถามหลัก (What ... bring?) → คำตอบต้องเป็นสิ่งของหรือเอกสาร ตัดคำตอบเรื่องเวลาและสถานที่", "solve"),
 ("function", "C5", 5, "A: Do you mind if I record this meeting for the minutes?\nB: ______ Just make sure you delete the file afterwards.",
  "No, go ahead.",
  [("Yes, I mind it a lot.", "Yes ต่อ Do you mind = รังเกียจ แต่ประโยคหลังยังให้บันทึกได้ จึงขัดกัน"),
   ("Sure, I'd love to come.", "ใช้ตอบรับคำชวน แต่ A ขออนุญาต ไม่ได้ชวน"),
   ("Yes, the minutes are long.", "ทวนคำ minutes และตอบเรื่องความยาว ไม่ได้ตอบว่าอนุญาตไหม")],
  "Do you mind...? ถามว่ารังเกียจไหม ถ้ายอมต้องตอบ No แล้วเชิญ go ahead",
  "Do / Would you mind...? → ยอม = No / Not at all · ตอบ Yes = ไม่ยอม", "solve"),
]
KP3_GRAM = [
 ("tense", "T2", 3, "The governor ______ the new health centre two weeks ago.",
  "opened",
  [("has opened", "present perfect ใช้กับคำบอกเวลาในอดีตที่ชัดเจน (two weeks ago) ไม่ได้"),
   ("opens", "present simple ไม่ตรงกับ ago ที่บอกอดีต"),
   ("was opened", "passive แต่หลังช่องมีกรรม (the new health centre) ผู้ว่าฯ เป็นผู้เปิด")],
  "ago บอกอดีตที่จบแล้ว และผู้ว่าฯ เป็นผู้กระทำ จึงใช้ past simple: opened",
  "เห็น ago / yesterday / last... → V2 และถ้าหลังช่องมีกรรม → active", "solve"),
 ("passive", "PV2", 4, "The new parking rules ______ to all staff by e-mail next Monday.",
  "will be sent",
  [("will send", "active: กฎไม่ได้ส่งเอง ต้องเป็นผู้ถูกส่ง"),
   ("were sent", "were เป็นอดีต แต่ next Monday เป็นอนาคต"),
   ("are sending", "active continuous ยังแปลว่ากฎเป็นผู้ส่งเอง")],
  "กฎถูกส่ง (passive) และ next Monday เป็นอนาคต จึงใช้ will be + V3",
  "หลังช่องไม่มีกรรม → passive แล้วดูคำบอกเวลา (next → will be + V3)", "solve"),
 ("relative", "RC", 4, "The office ______ I renewed my passport has moved to a bigger building.",
  "where",
  [("which", "which ต้องเป็นประธานหรือกรรมของประโยคย่อย แต่ I renewed my passport ครบแล้ว"),
   ("whom", "whom ใช้แทนคน แต่ the office เป็นสถานที่"),
   ("whose", "whose ต้องตามด้วยคำนามที่เป็นของคำหน้า แต่หลังช่องเป็นประธาน I")],
  "the office เป็นสถานที่ และประโยคหลังช่อง (I renewed my passport) ครบแล้ว จึงใช้ where",
  "สถานที่ + ประโยคครบ (มีประธาน กริยา กรรม) → where · ประโยคขาดกรรม → which", "solve"),
 ("connector", "CX", 4, "______ he had all the required documents, his application was rejected because it arrived late.",
  "Although",
  [("Because", "Because บอกเหตุผล แต่การมีเอกสารครบไม่ใช่เหตุที่ถูกปฏิเสธ"),
   ("Unless", "Unless = ถ้าไม่ ใช้กับเงื่อนไข ไม่ใช่เรื่องที่เกิดขึ้นแล้ว"),
   ("Despite", "Despite ต้องตามด้วยคำนามหรือ V-ing แต่หลังช่องเป็นประโยค (he had ...)")],
  "มีเอกสารครบ แต่กลับถูกปฏิเสธ เป็นความขัดแย้ง และหลังช่องเป็นประโยค จึงใช้ Although",
  "ขัดกัน + ประโยค → Although · ขัดกัน + คำนาม → Despite", "solve"),
 ("conditional", "IF1", 5, "Applications will not be accepted ______ they are signed by the head of the unit.",
  "unless",
  [("if", "if ทำให้ความหมายกลับกัน คือเอกสารที่เซ็นแล้วจะไม่รับ"),
   ("because", "because ทำให้แปลว่าไม่รับเพราะเซ็นแล้ว ซึ่งไม่สมเหตุผล"),
   ("although", "although = ถึงแม้ แปลว่าเซ็นแล้วก็ยังไม่รับ ขัดกับจุดประสงค์ของกฎ")],
  "ไม่รับใบสมัคร ถ้าหัวหน้าหน่วยไม่ได้เซ็น unless = if ... not",
  "ประโยคหลักปฏิเสธ (will not be accepted) + เงื่อนไขที่ต้องทำ → unless", "meaning"),
]
KP3_VOCAB = [
 ("synonym", "V3", 5, "The minutes of the last meeting were approved without any changes." + SYN.format(w="minutes"),
  "written record",
  [("short time", "minutes ที่แปลว่า 'นาที' ใช้บอกเวลา แต่สิ่งที่ถูกอนุมัติในที่ประชุมคือเอกสาร"),
   ("agenda", "agenda = วาระการประชุม เป็นรายการเรื่องที่จะคุย ไม่ใช่บันทึกหลังประชุม"),
   ("attendance list", "attendance list = รายชื่อผู้เข้าประชุม เป็นแค่ส่วนหนึ่ง ไม่ใช่บันทึกทั้งหมด")],
  "minutes of the meeting = รายงานการประชุม ที่ประชุมรับรองรายงานครั้งก่อนโดยไม่แก้ไข",
  "คำศัพท์การประชุม: minutes = รายงานการประชุม ข้อสอบชอบใช้ความหมายที่สองของคำ", "meaning"),
 ("synonym", "V2", 6, "The online system has streamlined the process of paying local taxes." + SYN.format(w="streamlined"),
  "simplified",
  [("complicated", "complicated = ทำให้ซับซ้อน ความหมายตรงข้าม"),
   ("delayed", "delayed = ทำให้ล่าช้า ขัดกับข้อดีของระบบออนไลน์"),
   ("advertised", "advertised = โฆษณา ไม่ได้บอกว่าขั้นตอนเปลี่ยนไป")],
  "streamline = ปรับขั้นตอนให้ง่ายและเร็วขึ้น ตรงกับ simplified",
  "ระบบออนไลน์มักทำให้ง่ายขึ้น → ตัดตัวที่เป็นผลเสีย (complicated, delayed) แล้วลองแทนในประโยค", "meaning"),
 ("synonym", "V2", 6, "Last year the department's spending exceeded its budget by 5 percent." + SYN.format(w="exceeded"),
  "went beyond",
  [("fell below", "fell below = ต่ำกว่า ความหมายตรงข้าม"),
   ("matched", "matched = เท่ากับ แต่ by 5 percent บอกว่ามีส่วนต่าง"),
   ("reduced", "reduced = ลดลง ไม่ได้เปรียบเทียบกับงบ")],
  "exceed = เกิน ใช้จ่ายเกินงบ 5% ตรงกับ went beyond",
  "ex- = ออกไปเกิน + by 5 percent บอกส่วนที่เกิน", "meaning"),
 ("antonym", "V6", 6, "The director gave a vague answer about next year's budget." + OPP.format(w="vague"),
  "precise",
  [("unclear", "unclear = ไม่ชัดเจน ความหมายเหมือน vague ไม่ใช่ตรงข้าม"),
   ("brief", "brief = สั้น คำตอบสั้นอาจชัดเจนหรือไม่ชัดก็ได้ จึงไม่ใช่คำตรงข้าม"),
   ("polite", "polite = สุภาพ ไม่เกี่ยวกับความชัดเจน")],
  "vague = คลุมเครือ ไม่ชัดเจน ตรงข้ามคือ precise = แม่นยำ ชัดเจน",
  "ข้อ OPPOSITE: ตัดตัวที่ความหมายเหมือน (unclear) ก่อน แล้วหาคำที่ตรงข้ามจริง", "meaning"),
 ("phrasal_verb", "PH", 5, "The committee will ______ the complaint and report its findings within 30 days.",
  "look into",
  [("look after", "look after = ดูแล (คน สัตว์ สิ่งของ) ไม่ใช้กับเรื่องร้องเรียน"),
   ("look forward to", "look forward to = ตั้งตารอ ไม่เข้ากับการรายงานผลการตรวจสอบ"),
   ("look up", "look up = ค้นหาคำหรือข้อมูลในหนังสือหรือเว็บ ไม่ใช่การสอบสวนเรื่อง")],
  "report its findings = รายงานผลการตรวจสอบ จึงใช้ look into = ตรวจสอบ สืบหา",
  "เบาะแส findings (ผลการตรวจสอบ) → look into = investigate", "meaning"),
]
KP3_R1 = """Mueang Sai Municipality
88 Ratchadamnoen Road
12 August 2026

Dear Mrs. Wannee Thongdee,

Re: Your complaint about street lighting on Soi 7

Thank you for your letter of 2 August regarding the street lights on Soi 7, which you reported had not been working for over three weeks. We apologise for the delay in dealing with this matter.

Our technical team inspected the area on 8 August and found that the problem was caused by an underground cable that had been damaged during recent drainage work. Because the cable belongs to the electricity provider, the repair cannot be carried out by the municipality alone. We have therefore asked the provider to replace the cable as a matter of urgency, and we expect the work to be completed by the end of this month.

In the meantime, two temporary lamps have been installed at the entrance to the soi. Should the lights still not be working after 31 August, please contact our Public Works Division directly on 044-215-600.

Yours sincerely,
Kittisak Phromma
Head, Public Works Division"""
KP3_R1_Q = [
 ("main_idea_purpose", "S1", 3, "Why did Mr. Kittisak write this letter?",
  "To reply to a complaint from a resident",
  [("To announce new drainage work on Soi 7", "งานระบายน้ำเกิดขึ้นไปแล้วและเป็นสาเหตุที่สายไฟเสีย ไม่ใช่การประกาศงานใหม่"),
   ("To ask residents to pay for new lamps", "จดหมายไม่ได้ขอให้ใครจ่ายเงิน"),
   ("To apply for a job with the provider", "ผู้เขียนเป็นหัวหน้ากองช่างอยู่แล้ว ไม่ได้สมัครงาน")],
  "บรรทัด Re: บอกว่าเป็นเรื่องที่คุณวรรณีร้องเรียน และย่อหน้าแรกขอบคุณสำหรับจดหมายของเธอ",
  "จดหมาย: อ่านบรรทัด Re: และประโยคแรก (Thank you for your letter...) = จดหมายตอบกลับ", "strategy"),
 ("detail", "S2", 3, "When did the technical team check Soi 7?",
  "On 8 August",
  [("On 2 August", "2 ส.ค. คือวันที่คุณวรรณีเขียนจดหมายร้องเรียน"),
   ("On 12 August", "12 ส.ค. คือวันที่เขียนจดหมายฉบับนี้"),
   ("On 31 August", "31 ส.ค. คือวันที่คาดว่าจะซ่อมเสร็จ")],
  "Our technical team inspected the area on 8 August",
  "จดหมายมีหลายวันที่: scan หาคำกริยาในคำถาม (check = inspected) แล้วดูวันที่ข้างๆ", "strategy"),
 ("detail", "S3", 4, "What caused the street lights to stop working?",
  "A cable was damaged during other work",
  [("The lamps were too old to use", "จดหมายไม่ได้พูดถึงอายุของหลอดไฟ"),
   ("Someone stole part of the cable", "จดหมายบอกว่าสายเสียหายจากงานระบายน้ำ ไม่ได้ถูกขโมย"),
   ("The municipality cut off the power", "เทศบาลไม่ได้ตัดไฟ แต่กำลังประสานให้ซ่อม")],
  "the problem was caused by an underground cable that had been damaged during recent drainage work",
  "paraphrase: drainage work = other work · was caused by = เหตุ", "strategy"),
 ("word_in_context", "N3", 5, "The phrase \"in the meantime\" in the last paragraph is closest in meaning to ______.",
  "until then",
  [("after that", "after that = หลังจากนั้น แต่โคมชั่วคราวติดไว้ระหว่างรอซ่อม ไม่ใช่หลังซ่อมเสร็จ"),
   ("in short", "in short = สรุปสั้น ๆ ใช้สรุปความ ไม่ได้บอกเวลา"),
   ("as usual", "as usual = เหมือนเคย แต่โคมชั่วคราวเป็นเรื่องใหม่")],
  "ระหว่างรอเปลี่ยนสายไฟ (ซึ่งจะเสร็จสิ้นเดือน) ได้ติดโคมชั่วคราวไว้ก่อน in the meantime = until then",
  "เชื่อมกับประโยคก่อนหน้า (จะซ่อมเสร็จสิ้นเดือน) → ระหว่างรอ", "meaning"),
 ("inference", "N2", 6, "What can be inferred from the letter?",
  "The municipality needs outside help to fix it.",
  [("Mrs. Wannee lives at the entrance to the soi.", "จดหมายบอกตำแหน่งโคมชั่วคราว ไม่ได้บอกว่าบ้านคุณวรรณีอยู่ตรงไหน"),
   ("The drainage work will restart on 31 August.", "31 ส.ค. เกี่ยวกับการซ่อมสายไฟ ไม่ใช่งานระบายน้ำ"),
   ("The street lights were fixed on 8 August.", "8 ส.ค. เป็นวันตรวจพบปัญหา ยังไม่ได้ซ่อม")],
  "สายไฟเป็นของผู้ให้บริการไฟฟ้า และเทศบาลซ่อมเองลำพังไม่ได้ (cannot be carried out by the municipality alone)",
  "อนุมาน: ต้องมีประโยครองรับ (cannot ... alone) ตัดตัวที่เอาตัวเลขวันที่มาผิดเรื่อง", "strategy"),
]
KP3_R2 = """ANNOUNCEMENT
Recruitment of Temporary Data Entry Officers

The Provincial Statistics Office invites applications for six temporary data entry officers to work on the 2027 household survey. The contract will run for six months, from 1 February to 31 July 2027, with a monthly salary of 15,000 baht.

Applicants must hold at least a vocational certificate and be able to type at a minimum speed of 35 words per minute in Thai. Previous experience with spreadsheet software is desirable but not essential. Successful candidates will be based at the provincial office and may occasionally be asked to travel to districts to collect missing data.

Application forms can be obtained from the office or downloaded from its website. Completed forms, together with a copy of the applicant's certificate and two recent photographs, must reach the office by 4:30 p.m. on 15 December 2026. Shortlisted applicants will take a typing test on 22 December. Late or incomplete applications will not be considered."""
KP3_R2_Q = [
 ("detail", "S2", 4, "How long will the successful applicants be employed?",
  "For six months",
  [("For one year", "สัญญาเริ่ม ก.พ. ถึง ก.ค. ไม่ถึงหนึ่งปี"),
   ("For six weeks", "ตัวเลข 6 ถูก แต่หน่วยเป็นเดือน ไม่ใช่สัปดาห์"),
   ("Until 15 December", "15 ธ.ค. คือวันปิดรับใบสมัคร ไม่ใช่วันสิ้นสุดสัญญา")],
  "The contract will run for six months, from 1 February to 31 July 2027",
  "ระวังตัวเลขที่ถูกเปลี่ยนหน่วย (months → weeks) และวันที่ที่เป็นเรื่องอื่น", "strategy"),
 ("not_true", "N1", 4, "Which of the following is NOT a requirement for applicants?",
  "Experience with spreadsheets",
  [("A vocational certificate", "ประกาศบอกว่าต้องมีวุฒิอาชีวะขึ้นไป (must hold)"),
   ("Typing 35 words a minute", "ประกาศบอกว่าต้องพิมพ์ได้อย่างน้อย 35 คำต่อนาที"),
   ("Two recent photographs", "ต้องแนบรูปถ่าย 2 รูปมากับใบสมัคร")],
  "ประสบการณ์ใช้โปรแกรมตารางคำนวณเป็น desirable but not essential = มีก็ดี แต่ไม่บังคับ",
  "ข้อ NOT requirement: มองหา not essential / optional / preferred ในบทความ", "strategy"),
 ("detail", "S3", 4, "What may the officers sometimes have to do?",
  "Travel to districts to collect data",
  [("Train new survey staff", "ประกาศไม่ได้พูดถึงการฝึกอบรมพนักงาน"),
   ("Work at weekends without pay", "ประกาศไม่ได้พูดถึงการทำงานวันหยุด"),
   ("Design the household survey", "เจ้าหน้าที่บันทึกข้อมูลไม่ได้ออกแบบแบบสำรวจ")],
  "may occasionally be asked to travel to districts to collect missing data",
  "paraphrase: occasionally = sometimes แล้ว scan หาคำนั้นในบทความ", "strategy"),
 ("word_in_context", "N3", 6, "The word \"desirable\" in paragraph 2 is closest in meaning to ______.",
  "preferred",
  [("required", "required = บังคับ แต่ประโยคบอกว่า not essential (ไม่จำเป็น) จึงขัดกัน"),
   ("expensive", "expensive = แพง ไม่เกี่ยวกับคุณสมบัติผู้สมัคร"),
   ("available", "available = มีให้ใช้ ว่าง ไม่ได้บอกว่าอยากได้")],
  "desirable but not essential = มีก็ดี แต่ไม่บังคับ ตรงกับ preferred (ต้องการมากกว่า)",
  "ใช้คำที่ตามมา (but not essential) ตัดคำที่แปลว่าบังคับออก", "meaning"),
 ("inference", "N2", 5, "What will most likely happen to an application that arrives on 16 December?",
  "It will not be considered.",
  [("It will be sent back for changes.", "ประกาศไม่ได้บอกว่าจะส่งใบสมัครคืนให้แก้"),
   ("It will be accepted with a fee.", "ประกาศไม่ได้พูดถึงค่าธรรมเนียมเลย"),
   ("Its owner will take a later test.", "ไม่มีการสอบรอบหลัง การสอบพิมพ์มีวันเดียวคือ 22 ธ.ค.")],
  "ต้องส่งถึงภายใน 15 ธ.ค. วันที่ 16 จึงเป็นใบสมัครล่าช้า และ Late ... applications will not be considered",
  "เทียบวันที่ในคำถามกับกำหนดส่ง แล้วหาประโยคเรื่องใบสมัครล่าช้า", "strategy"),
]

OLD1 = ("EZPZ original diagnostic in the style of the ก.พ. ภาค ก English subject (25 items, pass 13). "
        "Written from the public topic scope only; no item copied from any published or recalled exam.")
OLD23 = "EZPZ original mock in the style of the ก.พ. ภาค ก English paper; used in GOV-ENG G12. Not an official OCSC paper."

KP1 = build("KP-001", "free_gov_diag", "CADBA BDCAD ACBDA BDACB CADBC", KP1_CONV, KP1_GRAM, KP1_VOCAB,
            [("R1", "notice", "Ban Suan Municipality: online appointments", KP1_R1, KP1_R1_Q),
             ("R2", "email", "Orientation programme", KP1_R2, KP1_R2_Q)], OLD1)
KP2 = build("KP-002", "course", "BDCAB ACDBA DBACD CABDA BCDAC", KP2_CONV, KP2_GRAM, KP2_VOCAB,
            [("R1", "notice", "", KP2_R1, KP2_R1_Q), ("R2", "article", "", KP2_R2, KP2_R2_Q)], OLD23)
KP3 = build("KP-003", "course", "DBACD CABDB ADCBA CDABC BADCA", KP3_CONV, KP3_GRAM, KP3_VOCAB,
            [("R1", "letter", "", KP3_R1, KP3_R1_Q), ("R2", "notice", "", KP3_R2, KP3_R2_Q)], OLD23)

for s in (KP1, KP2, KP3):
    p = ROOT / "items" / "gov" / f"{s['set_id']}.json"
    p.write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("wrote", p.relative_to(ROOT))
