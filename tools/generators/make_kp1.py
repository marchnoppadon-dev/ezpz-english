"""Generate items/gov/KP-001.json: EZPZ original ก.พ.-style English diagnostic (25 items)."""
import json, collections, sys
from pathlib import Path

OUT = Path(r"D:\ClaudeCode\ezpz-english\items\gov\KP-001.json")
L = "ABCD"

# (section, qtype, level, cefr, stem, [opts], key, why_th)
SINGLE = [
 ("conversation", "function", 3, "A2",
  "A: I'm afraid Mr. Somchai is in a meeting right now.\nB: ______",
  ["Could I leave a message for him?", "Yes, he is very afraid.", "I'm in a meeting too.", "No, thank you. I'm full."], "A",
  "เมื่อคนที่ต้องการคุยด้วยไม่ว่าง ประโยคที่เหมาะคือขอฝากข้อความ I'm afraid ในที่นี้แปลว่า 'เสียใจที่ต้องบอกว่า' ไม่ใช่ 'กลัว'"),
 ("conversation", "function", 4, "B1",
  "A: Would you mind if I opened the window?\nB: ______",
  ["Yes, please open it.", "Not at all. It's quite warm in here.", "I don't mind the door.", "Yes, I'd love to."], "B",
  "Would you mind...? ถามว่า 'คุณรังเกียจไหม' ถ้าอนุญาตต้องตอบปฏิเสธ (Not at all) ตอบ Yes แปลว่ารังเกียจ"),
 ("conversation", "function", 3, "A2",
  "A: Thank you so much for your help with the report.\nB: ______",
  ["Help yourself.", "Never mind.", "It was my pleasure.", "Same to you."], "C",
  "ตอบรับคำขอบคุณใช้ It was my pleasure / You're welcome ส่วน Help yourself ใช้เชิญให้หยิบเอง Never mind ใช้ตอบคำขอโทษ"),
 ("conversation", "function", 3, "A2",
  "A: Good morning. I'd like to renew my passport.\nB: Certainly. ______",
  ["I renewed mine last year.", "How long will you stay renewed?", "Please don't mention it.", "Have you filled in the application form?"], "D",
  "เจ้าหน้าที่ตอบรับแล้วถามขั้นตอนต่อไป คือกรอกแบบฟอร์มแล้วหรือยัง ตัวเลือกอื่นไม่ต่อเนื่องกับคำขอ"),
 ("conversation", "function", 2, "A2",
  "A: How about having lunch at the new café across the street?\nB: ______ I've heard the food there is great.",
  ["That sounds like a good idea.", "I'm afraid I can't stand.", "It's across from here.", "No, I've had lunch tomorrow."], "A",
  "How about...? เป็นการชวน ประโยคหลังช่องว่างบอกว่าอาหารดี จึงต้องตอบรับคำชวน"),
 ("grammar", "passive", 4, "B1",
  "The new regulations ______ by the committee last month.",
  ["approve", "approved", "were approved", "have approved"], "C",
  "กฎระเบียบถูกอนุมัติ (มี by the committee) ต้องใช้ passive และ last month บอกอดีต จึงเป็น were approved"),
 ("grammar", "agreement", 5, "B1",
  "Neither the director nor his assistants ______ attending the seminar.",
  ["is", "are", "has", "was"], "B",
  "neither...nor ให้กริยาตามคำนามตัวที่อยู่ใกล้ที่สุด คือ assistants (พหูพจน์) จึงใช้ are"),
 ("grammar", "conditional", 4, "B1",
  "If the budget ______ approved, the project will start in January.",
  ["is", "will be", "would be", "had been"], "A",
  "if แบบที่ 1: ประโยค if ใช้ present (is) ประโยคหลักใช้ will ห้ามใช้ will ในประโยค if"),
 ("grammar", "tense", 4, "B1",
  "She ______ in the public sector since she graduated in 2020.",
  ["works", "worked", "has worked", "is working"], "C",
  "since + จุดเริ่มต้นในอดีต ทำต่อเนื่องถึงปัจจุบัน ใช้ present perfect (has worked)"),
 ("grammar", "relative", 3, "A2",
  "The officer ______ handled my request was very helpful.",
  ["which", "who", "whom", "whose"], "B",
  "officer เป็นคน และช่องว่างทำหน้าที่ประธานของ handled จึงใช้ who"),
 ("vocabulary", "synonym", 3, "A2",
  "All applicants must submit their documents before the deadline.\nThe word \"submit\" is closest in meaning to ______.",
  ["hand in", "receive", "copy", "cancel"], "A",
  "submit = ยื่น ส่ง ตรงกับ hand in ส่วน receive คือฝั่งผู้รับ"),
 ("vocabulary", "synonym", 5, "B2",
  "The ministry plans to implement the new policy next year.\nThe word \"implement\" is closest in meaning to ______.",
  ["announce", "postpone", "criticize", "carry out"], "D",
  "implement = นำไปปฏิบัติ ตรงกับ carry out คำนี้พบบ่อยมากในข่าวนโยบายและเอกสารราชการ"),
 ("vocabulary", "synonym", 4, "B1",
  "Due to heavy rain, the outdoor ceremony was postponed.\nThe word \"postponed\" is closest in meaning to ______.",
  ["cancelled", "moved indoors", "delayed", "shortened"], "C",
  "postpone = เลื่อนออกไป ตรงกับ delayed ตัวลวงคือ cancelled (ยกเลิก) ซึ่งหมายถึงไม่จัดเลย"),
 ("vocabulary", "context", 4, "B1",
  "The ______ of this survey is to find out what citizens think about public transport.",
  ["property", "purchase", "proposal", "purpose"], "D",
  "ประโยคบอกว่าแบบสำรวจทำ 'เพื่อ' อะไร จึงใช้ purpose (จุดประสงค์) ตัวเลือกอื่นสะกดคล้ายแต่ความหมายไม่เข้า"),
 ("vocabulary", "antonym", 3, "A2",
  "The instructions were quite complicated.\nWhich word is OPPOSITE in meaning to \"complicated\"?",
  ["careful", "detailed", "simple", "expensive"], "C",
  "complicated = ซับซ้อน ตรงข้ามคือ simple (ง่าย) detailed เป็นตัวลวงเพราะความหมายไปทางเดียวกัน"),
]

P1 = ("NOTICE TO RESIDENTS\n\n"
 "From 1 March, Ban Suan Municipality will introduce an online appointment system for all services at the Civil "
 "Registration Office. Residents who need to register a birth, change their address or apply for a new house "
 "registration book should book a time slot on the municipality website at least one day in advance. Walk-in "
 "visitors will still be served, but only between 1:00 p.m. and 3:00 p.m., and waiting times may be long.\n\n"
 "The new system aims to reduce crowding in the morning, when most residents usually visit. Staff will also be "
 "available by phone to help elderly residents who are not familiar with the internet. Please bring your national "
 "ID card and the original copies of all related documents to your appointment. Photocopies alone will not be "
 "accepted.\n\n"
 "For more information, call the Civil Registration Office at 053-123-456 during office hours.")
P2 = ("To: All new officers\nFrom: Human Resources Division\nSubject: Orientation training\n\n"
 "Welcome to the Department of Provincial Development. All officers who joined the department this year are "
 "required to attend a two-day orientation training on 18-19 June at the Training Center on the 4th floor. The "
 "program will introduce the structure of the department, the rules on official documents, and the code of ethics "
 "for government officials.\n\n"
 "On the second afternoon, participants will be divided into small groups to practise writing official letters. "
 "Please bring a laptop if you have one. Lunch and refreshments will be provided, but participants must arrange "
 "their own transportation.\n\n"
 "Officers who cannot attend because of urgent duties must inform their supervisor and the Human Resources "
 "Division in writing by 10 June. They will be asked to join the next session in September.\n\n"
 "Kind regards,\nHuman Resources Division")

READ = [
 ("KP-001-R1", "notice", "Ban Suan Municipality: online appointments", P1, [
  ("purpose", 3, "B1", "What is the main purpose of the notice?",
   ["To announce a change in how residents get services", "To ask residents to move to a new address",
    "To explain why the office will close in March", "To recruit staff for the registration office"], "A",
   "ทั้งประกาศพูดถึงระบบนัดหมายออนไลน์แบบใหม่ คือการเปลี่ยนวิธีรับบริการ"),
  ("detail", 3, "A2", "When can residents visit the office without an appointment?",
   ["Before 9:00 a.m.", "Between 1:00 p.m. and 3:00 p.m.", "At any time during office hours", "Only on weekends"], "B",
   "ย่อหน้าแรกบอกว่า walk-in ยังรับ แต่เฉพาะ 13.00–15.00 น."),
  ("inference", 4, "B1", "Why does the notice mention the morning?",
   ["Staff work only in the morning", "The website works only in the morning",
    "It is usually the busiest time at the office", "Elderly residents prefer to visit then"], "C",
   "ระบบใหม่ต้องการลดความแออัดตอนเช้า ซึ่งเป็นเวลาที่คนมามากที่สุด แปลว่าช่วงเช้าคนแน่นที่สุด"),
  ("word_in_context", 4, "B1", "The phrase \"familiar with\" in paragraph 2 is closest in meaning to ______.",
   ["afraid of", "interested in", "related to", "experienced with"], "D",
   "not familiar with the internet = ไม่คุ้นเคย ไม่มีประสบการณ์ใช้อินเทอร์เน็ต ตรงกับ experienced with"),
  ("detail", 4, "B1", "What must residents bring to their appointment?",
   ["Photocopies of their documents only", "A printed page from the website",
    "Their national ID card and original documents", "A recent photograph"], "C",
   "ย่อหน้าที่ 2 ให้นำบัตรประชาชนและเอกสารตัวจริง และบอกว่าสำเนาอย่างเดียวไม่รับ (ตัวลวง A)"),
 ]),
 ("KP-001-R2", "email", "Orientation training", P2, [
  ("audience", 3, "A2", "Who is the email written for?",
   ["Officers who started working this year", "Supervisors of the department", "Trainers at the Training Center", "People applying for jobs"], "A",
   "ผู้รับคือ All new officers และเนื้อหาบอกว่าคนที่เข้าทำงานปีนี้ต้องเข้าอบรม"),
  ("detail", 4, "B1", "What will participants do on the afternoon of 19 June?",
   ["Take a test on the code of ethics", "Practise writing official letters in groups",
    "Visit offices around the province", "Meet the director of the department"], "B",
   "อบรม 18–19 มิ.ย. 'บ่ายวันที่สอง' (19 มิ.ย.) แบ่งกลุ่มฝึกเขียนหนังสือราชการ"),
  ("not_true", 5, "B1", "What is NOT provided for participants?",
   ["Lunch", "Refreshments", "Training on official documents", "Transportation"], "D",
   "อีเมลบอกว่ามีอาหารกลางวันและของว่าง และอบรมเรื่องหนังสือราชการ แต่ผู้เข้าอบรมต้องจัดการเดินทางเอง"),
  ("word_in_context", 4, "B1", "The word \"required\" in paragraph 1 is closest in meaning to ______.",
   ["allowed", "obliged", "encouraged", "paid"], "B",
   "are required to attend = ต้องเข้าร่วม (บังคับ) ตรงกับ obliged ส่วน encouraged แค่สนับสนุน ไม่บังคับ"),
  ("inference", 5, "B1", "What will most likely happen to an officer who cannot attend in June?",
   ["They will lose their position", "They will take the training online", "They will pay a fine", "They will attend the session in September"], "D",
   "ย่อหน้าสุดท้ายบอกว่าคนที่ติดภารกิจจะถูกขอให้เข้ารอบถัดไปในเดือนกันยายน"),
 ]),
]

items, n = [], 1
for sec, qt, lv, cefr, stem, opts, key, why in SINGLE:
    items.append({"item_id": f"KP-001-{n:02d}", "n": n, "section": sec, "question_type": qt, "difficulty_level": lv,
                  "cefr": cefr, "stem": stem, "options": dict(zip(L, opts)), "key": key, "rationale_th": why,
                  "status": "draft", "pool": "free_gov_diag"})
    n += 1
sets = []
for gid, ptype, title, body, qs in READ:
    g = {"group_id": gid, "section": "reading", "passages": [{"passage_type": ptype, "title": title, "body": body}], "items": []}
    for qt, lv, cefr, q, opts, key, why in qs:
        g["items"].append({"item_id": f"KP-001-{n:02d}", "n": n, "section": "reading", "question_type": qt,
                           "difficulty_level": lv, "cefr": cefr, "question": q, "options": dict(zip(L, opts)),
                           "key": key, "rationale_th": why, "status": "draft", "pool": "free_gov_diag"})
        n += 1
    sets.append(g)

allq = items + [q for g in sets for q in g["items"]]
keys = collections.Counter(q["key"] for q in allq)
secs = collections.Counter(q["section"] for q in allq)
assert len(allq) == 25 and secs == {"conversation": 5, "grammar": 5, "vocabulary": 5, "reading": 10}, secs
assert max(keys.values()) - min(keys.values()) <= 1, keys
for q in allq:
    assert len(set(q["options"].values())) == 4, q["item_id"]
for w in (len(P1.split()), len(P2.split())):
    assert 130 <= w <= 230, w

data = {"set_id": "KP-001", "exam": "ocsc_pak_kor_english_style", "version": 1, "created": "2026-11-27",
        "note": "EZPZ original diagnostic in the style of the ก.พ. ภาค ก English subject (25 items, pass 13). "
                "Written from the public topic scope only; no item copied from any published or recalled exam.",
        "pass_items": 13, "minutes": 30, "items": items, "sets": sets}
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
lv = collections.Counter(q["difficulty_level"] for q in allq)
print("ok", dict(keys), dict(secs), "levels", dict(sorted(lv.items())), "words", len(P1.split()), len(P2.split()))
