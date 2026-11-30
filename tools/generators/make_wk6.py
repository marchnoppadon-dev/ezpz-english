"""Week-6 lessons: L16 (Part 4 talk types), L17 (Part 6 passages), L18 (Part 4 implied meaning + graphics)."""
import json
from pathlib import Path

BASE = Path(r"D:\ClaudeCode\ezpz-english\course\toeic-foundation\lessons")
src = Path(__file__).with_name("make_wk3.py").read_text(encoding="utf-8")
ns = {}
exec(src.split('W = "wrong_q_type"')[0], ns)
place = ns["place"]
CEFR = lambda l: "A2" if l <= 3 else "B1" if l <= 5 else "B2"
MN = "mentioned_not_answer"; AS = "association"; NI = "not_in_stimulus"; CO = "contradiction"; RW = "repeated_word"
ME = "meaning"; GR = "grammar"; WF = "word_form"; CL = "collocation"; WT = "wrong_time"


def Q(qt, lvl, q, opts, dts, why, notes, fixed=None):
    return (qt, lvl, q, opts, dts, why, notes, fixed)


def build_items(qs, set_id, start, keys, k, domain, extra=lambda qi: {}):
    items = []
    for qi, (qt, lvl, question, opts, dts, why, notes, fixed) in enumerate(qs):
        if fixed:
            o = dict(zip("ABCD", opts)); key = fixed
            others = [x for x in "ABCD" if x != key]
            nt, dt = dict(zip(others, notes)), dict(zip(others, dts))
        else:
            o, nt, dt = place(opts, [None] + notes, [None] + dts, keys[k], "ABCD"); key = keys[k]
        k += 1
        it = {"item_id": f"{set_id}{start + qi:02d}", "question_type": qt, "difficulty_level": lvl, "cefr": CEFR(lvl),
              "domain": domain}
        if question is not None:
            it["question"] = question
        it.update(extra(qi))
        it.update({"options": o, "key": key, "distractor_types": dt, "rationale_th": why,
                   "distractor_notes_th": nt, "status": "draft", "pool": "course"})
        items.append(it)
    return items, k


def part4(lesson, name, set_id, mode, talks, keys):
    out, k = [], 0
    for ti, t in enumerate(talks):
        its, k = build_items(t["qs"], set_id, ti * 3 + 1, keys, k, t["domain"])
        for it in its:
            it.update(part=4, skill="listening")
        out.append({"talk_id": f"{set_id}T{ti + 1:02d}", "talk_type": t["type"], "domain": t["domain"],
                    "speaker": {"gender": t["sp"][0], "accent": t["sp"][1]}, "script": t["script"],
                    "graphic": t.get("graphic"), "items": its})
    write(lesson, name, {"set_id": set_id, "lesson": lesson, "part": 4, "version": 1, "created": "2026-11-26", "mode": mode,
                         "audio": {"start_number": 1, "gap_after_question_sec": 8, "gap_after_graphic_question_sec": 12},
                         "talks": out})


def part6(lesson, name, set_id, mode, texts, keys):
    out, k = [], 0
    for ti, t in enumerate(texts):
        qs = [Q(qt, lvl, None, opts, dts, why, notes) for (qt, lvl, opts, dts, why, notes, _) in t["qs"]]
        its, k = build_items(qs, set_id, ti * 4 + 1, keys, k, t["domain"],
                             extra=lambda qi, t=t: {"blank": qi + 1, "rule": t["qs"][qi][6]})
        for it in its:
            it.update(part=6, skill="reading")
        out.append({"text_id": f"{set_id}T{ti + 1:02d}", "text_type": t["type"], "domain": t["domain"],
                    "heading": t["heading"], "body": t["body"], "items": its})
    write(lesson, name, {"set_id": set_id, "lesson": lesson, "part": 6, "version": 1, "created": "2026-11-26",
                         "mode": mode, "texts": out})


def write(lesson, name, data):
    (BASE / lesson).mkdir(exist_ok=True)
    (BASE / lesson / f"{name}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


# ---------------- L16 Part 4: talk types ----------------
L16P = [
 {"type": "announcement", "domain": "travel_hotels", "sp": ("M", "US"), "script": [
  "Attention, passengers on Skyline Airways Flight 208 to Vancouver.",
  "We're sorry to announce that the departure of this flight has been delayed by about forty-five minutes. Our maintenance team is completing a routine check of one of the aircraft's engines, and we expect to begin boarding at around eleven fifteen.",
  "Please note that the flight will now depart from Gate 14 instead of Gate 9. Gate 14 is located at the end of this hallway, past the bookstore.",
  "Passengers traveling with small children or who need extra help will be invited to board first. While you wait, please have your boarding pass ready. Thank you for your patience."],
  "qs": [
   Q("speaker_or_audience", 3, "Who most likely are the listeners?", ["Airline passengers", "Maintenance workers", "Bookstore employees", "Flight attendants"], [AS, MN, AS],
     "ประโยคแรก Attention, passengers on ... Flight 208 คนฟังคือผู้โดยสาร", ["ทีมซ่อมถูกพูดถึง แต่ไม่ใช่คนฟัง", "ร้านหนังสือเป็นแค่จุดบอกทาง", "เกี่ยวกับเครื่องบินแต่ไม่ได้พูดถึง"]),
   Q("detail", 4, "Why has the flight been delayed?", ["An engine is being checked.", "The weather is bad.", "A crew member is late.", "A gate is being repaired."], [NI, NI, AS],
     "ทีมซ่อมกำลังตรวจเครื่องยนต์ (routine check of one of the engines)", ["ไม่มีการพูดถึง", "ไม่มีการพูดถึง", "ประตูถูกเปลี่ยน แต่ไม่ได้ซ่อม"]),
   Q("next_action_request", 4, "What are the listeners asked to do?", ["Have their boarding passes ready", "Go to Gate 9", "Visit the bookstore", "Call the airline"], [CO, MN, NI],
     "please have your boarding pass ready", ["เปลี่ยนจาก Gate 9 เป็น Gate 14", "ร้านหนังสือเป็นแค่จุดบอกทาง", "ไม่มีการพูดถึง"])]},
 {"type": "telephone_message", "domain": "purchasing_orders", "sp": ("F", "AU"), "script": [
  "Hello, this message is for Mr. Wong. This is Lisa calling from Greenleaf Furniture.",
  "I'm calling about the dining table you ordered from our website last week. Unfortunately, the oak version you chose is currently out of stock, and our supplier won't have more until the end of next month.",
  "However, we do have the same table in walnut, which is a slightly darker wood. If you'd like to switch, we can deliver it this Saturday at no extra cost, even though walnut is normally fifty dollars more.",
  "Please call me back by Thursday to let me know what you'd like to do. Thank you."],
  "qs": [
   Q("purpose", 4, "Why is the speaker calling?", ["To discuss a problem with an order", "To confirm a delivery time", "To advertise a sale", "To request a payment"], [AS, NI, NI],
     "โต๊ะที่สั่งไว้ของหมด จึงโทรมาแจ้งปัญหาของคำสั่งซื้อ", ["วันเสาร์เป็นข้อเสนอ ยังไม่ได้ยืนยัน", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"]),
   Q("detail", 5, "What does the speaker offer?", ["A different product at no extra charge", "A full refund", "Free assembly", "A discount on oak furniture"], [NI, NI, CO],
     "เสนอโต๊ะไม้ walnut ไม่คิดเงินเพิ่ม (at no extra cost)", ["ไม่มีการพูดถึง", "ไม่มีการพูดถึง", "ไม้โอ๊กหมดแล้ว"]),
   Q("next_action_request", 4, "What does the speaker ask the listener to do?", ["Return her call", "Visit the store", "Pay fifty dollars", "Order online again"], [NI, MN, AS],
     "please call me back by Thursday", ["ไม่มีการพูดถึง", "50 ดอลลาร์คือราคาปกติที่ไม่ต้องจ่าย", "สั่งออนไลน์คือสิ่งที่ทำไปแล้ว"])]},
 {"type": "advertisement", "domain": "technology_it", "sp": ("M", "CA"), "script": [
  "Is your computer running slowly? Are you worried about losing important files? Bring it to FastFix Computer Repair on Main Street.",
  "Our certified technicians can repair most laptops and desktops in just one day, and we'll back up all your files for free before we start. This month only, we're also offering twenty percent off screen replacements.",
  "And for busy business owners, we now offer an on-site service. Just book a visit on our website, and a technician will come to your office.",
  "FastFix is open seven days a week, from nine A.M. to eight P.M."],
  "qs": [
   Q("purpose", 3, "What is being advertised?", ["A computer repair service", "An electronics store", "A software program", "An online storage service"], [AS, NI, AS],
     "FastFix Computer Repair ซ่อมคอมพิวเตอร์", ["ไม่ได้ขายของ", "ไม่มีการพูดถึง", "สำรองไฟล์เป็นบริการเสริม ไม่ใช่สิ่งที่โฆษณา"]),
   Q("detail", 5, "What does the business provide for free?", ["File backup", "Screen replacement", "Home delivery", "A new laptop"], [MN, NI, NI],
     "we'll back up all your files for free", ["จอได้ส่วนลด 20% ไม่ฟรี", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"]),
   Q("detail", 5, "How can business owners arrange an office visit?", ["By booking online", "By calling the shop", "By visiting Main Street", "By sending an email"], [NI, MN, NI],
     "book a visit on our website = จองออนไลน์", ["ไม่มีการพูดถึง", "Main Street คือที่ตั้งร้าน", "ไม่มีการพูดถึง"])]},
 {"type": "tour_guide", "domain": "manufacturing", "sp": ("F", "US"), "script": [
  "Good morning, everyone, and welcome to the Sunny Hill Chocolate Factory. My name is Emma, and I'll be your guide today. Our tour will last about an hour.",
  "We'll start in the history room, where you'll see how our founder started making chocolate in his kitchen sixty years ago. Then we'll walk through the production area, where our machines produce over ten thousand bars a day.",
  "For safety reasons, please put on the hair nets I'm handing out now, and stay behind the yellow lines at all times.",
  "At the end of the tour, you'll get to taste three of our newest flavors in the gift shop."],
  "qs": [
   Q("speaker_or_audience", 3, "Who is the speaker?", ["A tour guide", "The company founder", "A shop clerk", "A machine operator"], [MN, AS, AS],
     "I'll be your guide today", ["ผู้ก่อตั้งถูกพูดถึงในประวัติ", "ร้านของฝากคือจุดสุดท้าย", "เครื่องจักรถูกพูดถึง แต่เธอไม่ได้คุม"]),
   Q("detail", 4, "What happened sixty years ago?", ["The business was started.", "A machine was invented.", "The factory moved.", "A new flavor was created."], [AS, NI, AS],
     "ผู้ก่อตั้งเริ่มทำช็อกโกแลตในครัวเมื่อ 60 ปีก่อน = เริ่มกิจการ", ["เครื่องจักรพูดถึงแต่ไม่ใช่เรื่อง 60 ปีก่อน", "ไม่มีการพูดถึง", "รสใหม่คือที่จะชิมวันนี้"]),
   Q("next_action_request", 4, "What are the listeners asked to do?", ["Wear hair nets", "Taste some chocolate", "Buy some gifts", "Take photos"], [WT, AS, NI],
     "please put on the hair nets", ["ชิมช็อกโกแลตตอนจบทัวร์ ไม่ใช่สิ่งที่ขอให้ทำ", "ร้านของฝากถูกพูดถึงแต่ไม่ได้ขอให้ซื้อ", "ไม่มีการพูดถึง"])]},
]
L16M = [
 {"type": "broadcast_news", "domain": "entertainment_community", "sp": ("M", "UK"), "script": [
  "This is Radio 98 with your local news. The city council announced today that work on the new Riverside Bridge will begin next Monday. The project is expected to take about eight months.",
  "During construction, River Road will be closed to all traffic between First Street and Park Avenue. Drivers are advised to use Hill Street instead, which may add ten to fifteen minutes to their trip.",
  "To help commuters, the city will run extra buses on Route 5 during morning and evening rush hours. The mayor says the new bridge will be wider and will include a bicycle lane.",
  "Now, here's Jenny with the weather."],
  "qs": [
   Q("purpose", 4, "What is the news report mainly about?", ["A construction project", "A new bus company", "A bicycle race", "A city election"], [AS, AS, NI],
     "ข่าวเรื่องการสร้างสะพานใหม่", ["มีรถเมล์เสริม แต่ไม่ใช่บริษัทใหม่", "พูดถึงเลนจักรยาน ไม่ใช่การแข่ง", "ไม่มีการพูดถึง"]),
   Q("detail", 4, "How long will the project take?", ["About eight months", "About fifteen minutes", "One week", "Five years"], [MN, NI, AS],
     "expected to take about eight months", ["15 นาทีคือเวลาเดินทางที่เพิ่ม", "ไม่มีการพูดถึง", "5 คือเลขสายรถเมล์"]),
   Q("next_action_request", 5, "What are drivers advised to do?", ["Take a different road", "Ride a bicycle", "Park on First Street", "Listen to the weather report"], [AS, MN, MN],
     "use Hill Street instead = ใช้ถนนอื่น", ["เลนจักรยานเป็นของสะพานใหม่", "First Street เป็นจุดที่ปิดถนน", "ข่าวอากาศเป็นรายการถัดไป"])]},
 {"type": "meeting_excerpt", "domain": "customer_service", "sp": ("F", "CA"), "script": [
  "Before we finish today's meeting, I have one more announcement. As many of you know, our team has been receiving more calls than ever since the company launched its new mobile app.",
  "To handle the extra work, we've decided to hire five new customer service representatives. They'll start on the first of next month.",
  "I'd like each of you to spend some time with one new team member during their first week, so they can learn how we handle common questions.",
  "I'll send around a sign-up sheet this afternoon. Please put your name down by Friday and choose the days that work best for you."],
  "qs": [
   Q("speaker_or_audience", 5, "Who most likely are the listeners?", ["Customer service staff", "App developers", "Job applicants", "New customers"], [AS, AS, NI],
     "ทีมที่รับสายลูกค้า และจะจ้าง customer service representatives เพิ่ม", ["แอปถูกพูดถึงแต่คนฟังไม่ได้ทำแอป", "คนใหม่ยังไม่เริ่มงาน", "ไม่มีการพูดถึง"]),
   Q("detail", 5, "Why are new employees being hired?", ["The number of calls has increased.", "Some staff members have left.", "A new office has opened.", "The app has technical problems."], [NI, NI, AS],
     "receiving more calls than ever", ["ไม่มีการพูดถึง", "ไม่มีการพูดถึง", "แอปใหม่ทำให้มีสายมาก แต่ไม่ได้บอกว่ามีปัญหา"]),
   Q("next_action_request", 6, "What does the speaker ask the listeners to do?", ["Volunteer to help new team members", "Download the new app", "Interview some candidates", "Answer more calls on Friday"], [AS, AS, MN],
     "ให้ลงชื่อเพื่อประกบพนักงานใหม่ (sign-up sheet)", ["แอปถูกพูดถึงแต่ไม่ได้ขอ", "จ้างแล้ว ไม่ต้องสัมภาษณ์", "Friday คือกำหนดลงชื่อ"])]},
 {"type": "speaker_introduction", "domain": "manufacturing", "sp": ("M", "AU"), "script": [
  "Good evening, and thank you all for coming to this year's Bayview Business Awards. Our first speaker tonight is someone many of you already know.",
  "Dr. Helen Cho founded Greenway Packaging fifteen years ago with just three employees. Today, her company has over four hundred workers and makes packaging from recycled materials for clients around the world.",
  "Tonight, Dr. Cho will talk about how small companies can reduce waste and save money at the same time.",
  "After her talk, there will be a short question-and-answer session, so please write your questions on the cards on your tables. Please join me in welcoming Dr. Helen Cho."],
  "qs": [
   Q("speaker_or_audience", 5, "Where most likely is the talk taking place?", ["At an awards event", "At a recycling plant", "At a job fair", "At a packaging factory"], [AS, NI, AS],
     "this year's Bayview Business Awards", ["รีไซเคิลคือวัสดุของบริษัท", "ไม่มีการพูดถึง", "บริษัทของผู้บรรยาย ไม่ใช่สถานที่จัดงาน"]),
   Q("detail", 5, "What is Greenway Packaging known for?", ["Using recycled materials", "Hiring young workers", "Offering low prices", "Having offices worldwide"], [NI, NI, AS],
     "makes packaging from recycled materials", ["ไม่มีการพูดถึง", "ไม่มีการพูดถึง", "ลูกค้าอยู่ทั่วโลก ไม่ใช่สำนักงาน"]),
   Q("next_action_request", 6, "What are the listeners asked to do?", ["Write down their questions", "Vote for an award winner", "Visit a website", "Recycle their cards"], [AS, NI, AS],
     "please write your questions on the cards", ["เป็นงานมอบรางวัล แต่ไม่ได้ขอให้โหวต", "ไม่มีการพูดถึง", "ใช้การ์ดเขียนคำถาม ไม่ใช่รีไซเคิล"])]},
]

# ---------------- L18 Part 4: implied meaning + graphics ----------------
L18P = [
 {"type": "meeting_excerpt", "domain": "office_meetings", "sp": ("F", "US"), "script": [
  "OK, everyone, let's get started. As you know, the company is moving to a new project management system next month.",
  "I know some of you are worried about learning new software while we're this busy. But I tried it myself last weekend. It took me twenty minutes. Really, the basic features are very simple, and there's a short video guide on the company website.",
  "I'd like everyone to watch it before Wednesday, when the IT team will hold a question-and-answer session in Room 3.",
  "If you can't attend, you can send your questions to Mark in IT by email."],
  "qs": [
   Q("implied_meaning", 6, "Why does the speaker say, \"It took me twenty minutes\"?", ["To show that the system is easy to learn", "To complain that the software is slow", "To explain why she was late", "To ask for more training time"], [CO, NI, CO],
     "พูดต่อจากที่คนกังวลว่าต้องเรียนซอฟต์แวร์ใหม่ บอกว่าใช้แค่ 20 นาที = เรียนง่าย", ["ความหมายกลับกัน 20 นาทีคือเร็ว", "ไม่มีการพูดถึงการมาสาย", "เธอกำลังบอกว่าไม่ต้องใช้เวลามาก"]),
   Q("detail", 5, "What will happen on Wednesday?", ["A question-and-answer session", "The new system will start", "A video will be recorded", "Mark will visit the office"], [WT, AS, MN],
     "IT team will hold a question-and-answer session", ["ระบบใหม่เริ่มเดือนหน้า", "วิดีโอมีอยู่แล้ว", "Mark รับคำถามทางอีเมล"]),
   Q("next_action_request", 5, "What are the listeners asked to do before Wednesday?", ["Watch a video guide", "Email Mark", "Install new software", "Book Room 3"], [MN, AS, MN],
     "watch it (video guide) before Wednesday", ["ส่งอีเมลเฉพาะคนที่มาไม่ได้", "ยังไม่ได้ขอให้ติดตั้ง", "ห้อง 3 คือที่จัด ไม่ต้องจอง"])]},
 {"type": "announcement", "domain": "travel_hotels", "sp": ("M", "UK"),
  "graphic": {"type": "schedule", "title": "Central Rail: Afternoon Departures", "columns": ["Destination", "Platform"],
              "rows": [["Oxford", "Platform 1"], ["Cardiff", "Platform 2"], ["Bath", "Platform 3"], ["Bristol", "Platform 4"]]},
  "script": [
  "Good afternoon. This is an announcement for passengers traveling to Bath.",
  "Because of repair work on the tracks, the three fifteen train to Bath will not leave from its usual platform today. Instead, it will depart from the same platform as the train to Cardiff, which leaves ten minutes earlier. Please check the sign on the front of the train before you get on, so you don't board the wrong train by mistake.",
  "We also apologize that the cafe car will be closed on this service. Snacks and drinks are available from the shop near the main entrance.",
  "Thank you for traveling with Central Rail."],
  "qs": [
   Q("graphic", 6, "Look at the graphic. Which platform should passengers for Bath go to?", ["Platform 1", "Platform 2", "Platform 3", "Platform 4"], [AS, MN, AS],
     "รถไป Bath ออกจากชานชาลาเดียวกับรถไป Cardiff ดูตารางคือ Platform 2", ["ชานชาลาของ Oxford", "ชานชาลาปกติของ Bath ที่วันนี้ใช้ไม่ได้", "ชานชาลาของ Bristol"], fixed="B"),
   Q("detail", 5, "Why has the change been made?", ["Some tracks are being repaired.", "A train is running late.", "The weather is bad.", "A platform is too crowded."], [AS, NI, NI],
     "because of repair work on the tracks", ["มีรถออกก่อน 10 นาที แต่ไม่ได้ล่าช้า", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"]),
   Q("detail", 5, "What does the speaker say about the cafe car?", ["It will be closed.", "It sells new snacks.", "It is near the entrance.", "It accepts only cards."], [AS, MN, NI],
     "the cafe car will be closed", ["ขนมขายที่ร้านอื่น", "ร้านใกล้ทางเข้าคืออีกที่หนึ่ง", "ไม่มีการพูดถึง"])]},
 {"type": "telephone_message", "domain": "dining_catering", "sp": ("M", "AU"), "script": [
  "Hi Sarah, it's Ben from Harbor Catering. I'm calling about the lunch for your board meeting on Friday.",
  "You asked for sixty boxed lunches, but the room you booked holds thirty people. Are you sure about that number? I just want to make sure we don't prepare too much food.",
  "Also, our chef suggested adding a fruit plate, since a few guests asked for healthier options last time. It's only forty dollars extra.",
  "Could you call me back today and confirm the final number? We need to order the ingredients by tomorrow morning."],
  "qs": [
   Q("implied_meaning", 6, "Why does the speaker say, \"Are you sure about that number\"?", ["He thinks the order may be too large.", "He wants to increase the order.", "He did not hear the number clearly.", "He is offering a discount."], [CO, NI, NI],
     "ห้องจุ 30 คนแต่สั่ง 60 กล่อง และเขาไม่อยากทำอาหารเกิน = คิดว่าสั่งมากไป", ["กลับกัน เขาคิดว่าเยอะไป", "เขาพูดตัวเลข 60 ได้ถูก", "ไม่มีการพูดถึงส่วนลด"]),
   Q("next_action_request", 5, "What does the chef suggest?", ["Adding a fruit plate", "Changing the whole menu", "Moving the meeting", "Booking a larger room"], [NI, NI, AS],
     "chef suggested adding a fruit plate", ["ไม่มีการพูดถึง", "ไม่มีการพูดถึง", "เกี่ยวกับขนาดห้อง แต่ไม่ได้เสนอ"]),
   Q("detail", 6, "Why does the speaker need a reply today?", ["Ingredients must be ordered soon.", "The chef is going on vacation.", "Prices will increase tomorrow.", "The room must be reserved."], [NI, NI, AS],
     "ต้องสั่งวัตถุดิบภายในพรุ่งนี้เช้า", ["ไม่มีการพูดถึง", "ไม่มีการพูดถึง", "ห้องจองไว้แล้ว"])]},
 {"type": "tour_guide", "domain": "entertainment_community", "sp": ("F", "CA"),
  "graphic": {"type": "schedule", "title": "Lakeside Gardens: Afternoon Activities", "columns": ["Time", "Activity"],
              "rows": [["1:00 P.M.", "Bird Walk"], ["2:00 P.M.", "Rose Garden Talk"], ["3:00 P.M.", "Pond Feeding"], ["4:00 P.M.", "Photo Contest"]]},
  "script": [
  "Welcome to Lakeside Gardens, everyone. I'm Olivia, and I'll walk with you for the first part of your visit. We'll start by the main lake, then follow the path through the forest area.",
  "Before we begin, I have a quick update about this afternoon's program. Unfortunately, the two o'clock activity has been canceled because our garden expert is sick today. All the other activities will take place as planned.",
  "If you'd like to enter the photo contest, bring your best picture to the visitor center before closing time.",
  "Finally, please stay on the marked paths, as some plants here are very delicate."],
  "qs": [
   Q("speaker_or_audience", 4, "Who most likely is the speaker?", ["A tour guide", "A garden expert", "A photographer", "A visitor"], [MN, AS, NI],
     "I'll walk with you for the first part of your visit = ไกด์", ["ผู้เชี่ยวชาญคือคนที่ป่วย", "การประกวดภาพถูกพูดถึงเท่านั้น", "เธอเป็นคนพาเที่ยว"]),
   Q("graphic", 6, "Look at the graphic. Which activity has been canceled?", ["Bird Walk", "Rose Garden Talk", "Pond Feeding", "Photo Contest"], [AS, AS, MN],
     "กิจกรรมบ่ายสองโมงถูกยกเลิก ดูตารางคือ Rose Garden Talk", ["กิจกรรม 13:00", "กิจกรรม 15:00", "ประกวดภาพยังจัดตามปกติ"], fixed="B"),
   Q("next_action_request", 5, "What does the speaker ask the listeners to do?", ["Keep to the marked paths", "Give their photos to her", "Feed the birds", "Visit the lake later"], [CO, AS, CO],
     "please stay on the marked paths", ["ให้ส่งภาพที่ศูนย์บริการนักท่องเที่ยว", "นกเป็นกิจกรรมในตาราง", "จะเริ่มที่ทะเลสาบเลย"])]},
]
L18M = [
 {"type": "telephone_message", "domain": "shipping_logistics", "sp": ("F", "UK"),
  "graphic": {"type": "price_list", "title": "Speedy Post: International Delivery", "columns": ["Service", "Price"],
              "rows": [["Economy", "$8"], ["Standard", "$12"], ["Express", "$20"], ["Overnight", "$35"]]},
  "script": [
  "Hello, this is Karen from Speedy Post returning your call about sending some documents to Singapore. You said the package needs to arrive by Thursday.",
  "Our cheapest option takes about ten days, so that won't work. The next option up won't arrive in time either. However, the one after that will get there in three days, which is fine. Overnight is also possible, but I don't think you need to pay that much.",
  "If you bring the package to our King Street office before five, we can send it today. Please remember to bring photo identification with you."],
  "qs": [
   Q("purpose", 4, "Why is the speaker calling?", ["To answer a question about shipping", "To report a lost package", "To confirm a delivery", "To offer a job"], [NI, AS, NI],
     "returning your call about sending documents = โทรกลับเพื่อตอบเรื่องการส่งของ", ["ไม่มีของหาย", "ยังไม่ได้ส่ง", "ไม่มีการพูดถึง"]),
   Q("graphic", 6, "Look at the graphic. How much will the listener most likely pay?", ["$8", "$12", "$20", "$35"], [MN, MN, AS],
     "ตัวที่ถูกสุดและตัวถัดไปไม่ทัน ตัวที่ 3 ทัน = Express $20", ["Economy ใช้ 10 วัน", "Standard ไม่ทัน", "Overnight แพงเกินจำเป็น"], fixed="C"),
   Q("next_action_request", 5, "What is the listener asked to bring?", ["Photo identification", "A printed label", "A payment receipt", "A shipping box"], [NI, NI, AS],
     "bring photo identification", ["ไม่มีการพูดถึง", "ไม่มีการพูดถึง", "นำพัสดุมาเอง แต่ไม่ได้ขอกล่อง"])]},
 {"type": "meeting_excerpt", "domain": "marketing_sales", "sp": ("M", "US"), "script": [
  "Thanks for coming, everyone. I have the sales results for our new energy drink. In the first month, we sold twice as many cans as we expected, and several stores have already asked for more.",
  "I know some of you thought the price was too high. Well, we've got our answer.",
  "Now, the challenge is production. Our factory can't make enough to meet demand, so we're going to work with a second manufacturer starting in May.",
  "I'd like the marketing team to hold off on new advertising until then. We don't want customers looking for a product they can't find."],
  "qs": [
   Q("implied_meaning", 7, "Why does the speaker say, \"Well, we've got our answer\"?", ["To show that the price was not a problem", "To introduce the results of a survey", "To ask the listeners for their opinions", "To announce a lower price"], [AS, CO, CO],
     "ขายได้ 2 เท่าของที่คาด ทั้งที่บางคนว่าแพง = ราคาไม่ใช่ปัญหา", ["ไม่ได้ทำแบบสำรวจ คำตอบมาจากยอดขาย", "เขากำลังสรุป ไม่ได้ถามความเห็น", "ไม่มีการลดราคา"]),
   Q("detail", 6, "What will happen in May?", ["Another company will help with production.", "A new drink will be launched.", "Prices will go up.", "A new factory will be built."], [NI, NI, AS],
     "work with a second manufacturer starting in May", ["ไม่มีการพูดถึง", "ไม่มีการพูดถึง", "ใช้ผู้ผลิตอีกราย ไม่ได้สร้างโรงงาน"]),
   Q("next_action_request", 6, "What does the speaker ask the marketing team to do?", ["Delay new advertising", "Lower the price", "Visit some stores", "Design new cans"], [AS, MN, RW],
     "hold off on new advertising = เลื่อนโฆษณาใหม่", ["ราคาไม่ได้เปลี่ยน", "ร้านค้าขอสินค้าเพิ่ม แต่ไม่ได้ให้ไปเยี่ยม", "cans ซ้ำแต่ไม่ได้ออกแบบใหม่"])]},
 {"type": "announcement", "domain": "office_facilities", "sp": ("F", "AU"), "script": [
  "Attention, all staff. As you know, the parking garage will be repainted this weekend, so it will be closed on Saturday and Sunday.",
  "Some of you have asked whether you can park on the street instead. Well, the street has two-hour parking limits, and the city checks often.",
  "If you're coming in this weekend, we suggest taking the train. The station is only a five-minute walk away, and the company will pay for your tickets.",
  "Just keep your receipts and give them to Ms. Tran in accounting by the end of next week."],
  "qs": [
   Q("implied_meaning", 6, "Why does the speaker say, \"the city checks often\"?", ["To warn that street parking may cause problems", "To praise the city's services", "To explain why the garage is closed", "To ask staff to contact the city"], [CO, AS, NI],
     "ที่จอดริมถนนจำกัด 2 ชม. และตรวจบ่อย = เตือนว่าอาจโดนปรับ", ["ไม่ได้ชม", "โรงจอดรถปิดเพราะทาสี", "ไม่มีการพูดถึง"]),
   Q("next_action_request", 5, "What does the speaker suggest?", ["Using public transportation", "Parking on the street", "Working from home", "Walking to the station from home"], [CO, NI, MN],
     "we suggest taking the train", ["เธอบอกเป็นนัยว่าไม่ควร", "ไม่มีการพูดถึง", "เดิน 5 นาทีคือจากสถานีถึงที่ทำงาน"]),
   Q("detail", 5, "What should staff give to Ms. Tran?", ["Their receipts", "Their parking permits", "Train schedules", "Time sheets"], [AS, MN, NI],
     "keep your receipts and give them to Ms. Tran", ["เกี่ยวกับที่จอดรถแต่ไม่ได้พูดถึง", "รถไฟถูกพูดถึง แต่ไม่ใช่ตาราง", "ไม่มีการพูดถึง"])]},
]

# ---------------- L17 Part 6 ----------------
# (question_type, level, options[key first], distractor types, why, notes, rule)
L17P = [
 {"type": "email", "domain": "office_meetings", "heading": "To: All staff\nFrom: Daniel Ruiz, Office Manager\nSubject: Kitchen cleaning schedule",
  "body": "Dear colleagues,\n\nStarting next Monday, we will introduce a new cleaning schedule for the staff kitchen. Each team [1] responsible for keeping the kitchen clean for one week at a time. The schedule is posted on the kitchen door. [2]\n\nDuring your team's week, please make sure the dishwasher is emptied every morning and the counters are wiped before 6 P.M. [3], please remember to label any food you leave in the refrigerator with your name and the date. All unlabeled items will be thrown away every Friday afternoon.\n\nThank you for helping to keep our workplace pleasant. If you have [4] about the schedule, please contact me directly.\n\nBest regards,\nDaniel Ruiz",
  "qs": [
   ("tense_voice_agreement", 3, ["will be", "have been", "being", "to be"], [GR, GR, GR],
    "Starting next Monday บอกว่าเป็นอนาคต จึงใช้ will be", ["เป็นอดีตถึงปัจจุบัน แต่ตารางยังไม่เริ่ม", "-ing เป็นกริยาแท้ไม่ได้", "to V เป็นกริยาแท้ไม่ได้"], "P1"),
   ("sentence_insertion", 4, ["You can also find a copy on the company intranet.", "The kitchen was renovated last year.", "Lunch will be provided on Friday.", "Please submit your expense reports by Monday."], [ME, NI, NI],
    "ประโยคก่อนหน้าบอกว่าตารางติดที่ประตู ประโยคนี้บอกอีกที่ที่หาได้ (also) จึงต่อกันพอดี", ["เป็นอดีต ไม่เกี่ยวกับตาราง", "ไม่เกี่ยวกับเรื่องทำความสะอาด", "ไม่เกี่ยวกับเรื่องในอีเมล"], "P4"),
   ("conjunction_connector", 4, ["In addition", "However", "Therefore", "Instead"], [ME, ME, ME],
    "เพิ่มอีกเรื่องที่ต้องทำ (ติดชื่อบนอาหาร) จึงใช้ In addition", ["ไม่ได้ขัดแย้งกับประโยคก่อน", "ไม่ใช่ผลของประโยคก่อน", "ไม่ได้ทำแทนสิ่งที่พูดก่อน"], "P2"),
   ("vocabulary_collocation", 3, ["questions", "answers", "reasons", "results"], [ME, ME, ME],
    "If you have questions ... contact me = มีคำถามให้ติดต่อ", ["ผู้อ่านไม่ได้มีคำตอบ", "ความหมายไม่เข้ากับ contact me", "ความหมายไม่เข้ากัน"], "P3")]},
 {"type": "advertisement", "domain": "marketing_sales", "heading": "Grand Opening: Bloom Home & Garden",
  "body": "Bloom Home & Garden is excited to announce the opening of its second store, located at 210 Lake Street. The new store is [1] than our original shop and carries over 5,000 products, from indoor plants to outdoor furniture. [2]\n\nTo celebrate, we will offer 15 percent off all purchases during our opening weekend, March 8 and 9. The first 100 customers each day will also receive a free potted herb. [3], our gardening experts will be available all weekend to answer your questions.\n\nParking is free in the lot behind the store. We look forward to [4] you there!",
  "qs": [
   ("word_form", 3, ["larger", "large", "largest", "largely"], [WF, WF, WF],
    "มี than ตามหลัง ต้องใช้ขั้นกว่า larger", ["ขั้นปกติใช้กับ than ไม่ได้", "ขั้นสุดใช้กับ than ไม่ได้", "คำกริยาวิเศษณ์ใช้หลัง is ไม่ได้"], "P1"),
   ("sentence_insertion", 5, ["It also has a cafe where shoppers can relax.", "Our original store will close next month.", "Plants should be watered twice a week.", "Applications for store managers are due on Friday."], [CO, ME, NI],
    "ย่อหน้าแรกบรรยายร้านใหม่ ประโยคนี้บอกสิ่งที่ร้านมีเพิ่ม (also has) จึงต่อกัน", ["ไม่มีข้อมูลว่าร้านเดิมจะปิด", "เป็นวิธีดูแลต้นไม้ ไม่เข้ากับโฆษณาร้าน", "เรื่องรับสมัครงานไม่เกี่ยว"], "P4"),
   ("conjunction_connector", 5, ["Moreover", "Otherwise", "However", "Instead"], [ME, ME, ME],
    "เพิ่มข้อดีอีกข้อของงานเปิดร้าน จึงใช้ Moreover", ["otherwise = มิฉะนั้น ไม่เข้ากัน", "ไม่ได้ขัดแย้งกัน", "ไม่ได้มาแทนส่วนลด"], "P2"),
   ("word_form", 4, ["seeing", "see", "saw", "be seen"], [GR, GR, GR],
    "look forward to + V-ing (to เป็นบุพบท)", ["to ในวลีนี้ไม่ใช่ to V", "V2 ใช้ไม่ได้", "passive ไม่ถูกความหมาย"], "P1")]},
 {"type": "press_release", "domain": "technology_it", "heading": "FOR IMMEDIATE RELEASE",
  "body": "TORONTO, May 3 - Brightline Software announced today that it [1] a new office in Vancouver this fall. The office will employ about 60 people, most of whom will work on the company's popular scheduling app, PlanIt. [2]\n\n\"Vancouver has a large pool of talented developers,\" said CEO Maria Lopez. \"Opening an office there will help us [3] new features more quickly.\" Brightline will begin hiring in June. Job openings will be posted on the company's Web site, and [4] candidates can apply online.\n\nFounded in 2015, Brightline now serves more than two million users worldwide.",
  "qs": [
   ("tense_voice_agreement", 5, ["will open", "opened", "has opened", "opening"], [WT, WT, GR],
    "this fall คืออนาคต จึงใช้ will open", ["อดีต ขัดกับ this fall", "ทำไปแล้ว ขัดกับ this fall", "-ing เป็นกริยาแท้ไม่ได้"], "P1"),
   ("sentence_insertion", 6, ["PlanIt helps small businesses manage staff shifts and appointments.", "The Toronto office will close at the end of the year.", "Ms. Lopez thanked the city for the award.", "Interviews for the positions were held last month."], [NI, NI, WT],
    "ประโยคก่อนพูดถึงแอป PlanIt ประโยคนี้อธิบายว่าแอปทำอะไร จึงต่อกัน", ["ไม่มีข้อมูลว่าจะปิด", "ไม่มีการพูดถึงรางวัล", "ขัดกับที่บอกว่าจะเริ่มรับคนเดือนมิถุนายน"], "P4"),
   ("vocabulary_collocation", 5, ["develop", "establish", "employ", "attend"], [CL, ME, ME],
    "develop new features = พัฒนาฟีเจอร์ใหม่", ["establish ใช้กับบริษัท/ระบบ ไม่ใช้กับ features", "employ ใช้กับคน", "attend ใช้กับงาน/ประชุม"], "P3"),
   ("word_form", 5, ["interested", "interesting", "interest", "interestingly"], [WF, WF, WF],
    "ผู้สมัครที่สนใจ (คนที่รู้สึก) = interested", ["-ing = สิ่งที่น่าสนใจ ใช้กับคนในที่นี้ไม่ได้", "คำนาม", "คำกริยาวิเศษณ์"], "P1")]},
]
L17M = [
 {"type": "email", "domain": "customer_service", "heading": "To: Laura Kim\nFrom: Orion Electronics Customer Care\nSubject: Your repair request",
  "body": "Dear Ms. Kim,\n\nThank you for contacting Orion Electronics about your coffee machine. We are sorry to hear that it stopped working after only three months. Because your machine is still under warranty, the repair will be [1] of charge.\n\nPlease pack the machine carefully in its original box, if possible, and send it to our service center using the prepaid shipping label attached to this e-mail. [2] Once we receive the machine, our technicians will inspect it within two business days. If the problem cannot be fixed, we will send you a [3] machine at no cost.\n\nWe apologize for the inconvenience. [4] you have any further questions, please reply to this e-mail.\n\nSincerely,\nOrion Electronics Customer Care",
  "qs": [
   ("vocabulary_collocation", 4, ["free", "without", "out", "clear"], [CL, CL, CL],
    "free of charge = ไม่เสียค่าใช้จ่าย", ["without charge ไม่มี of", "out of charge ไม่มีความหมายนี้", "clear of charge ไม่ใช้"], "P3"),
   ("sentence_insertion", 5, ["Simply print the label and attach it to the box.", "Our new coffee machines will be released next month.", "Thank you for your recent purchase of a laptop.", "Unfortunately, your warranty has expired."], [NI, CO, CO],
    "ประโยคก่อนพูดถึงฉลากส่งของที่แนบมา ประโยคนี้บอกวิธีใช้ฉลาก", ["เรื่องสินค้าใหม่ไม่เกี่ยว", "สินค้าคือเครื่องชงกาแฟ", "ขัดกับที่บอกว่ายังอยู่ในประกัน"], "P4"),
   ("word_form", 5, ["replacement", "replaced", "replacing", "replace"], [WF, WF, WF],
    "a ___ machine ต้องเป็นคำนามขยายคำนาม replacement machine = เครื่องทดแทน", ["V3 ความหมายไม่ถูก (เครื่องที่ถูกแทน)", "-ing ไม่ถูกความหมาย", "กริยาวางตรงนี้ไม่ได้"], "P1"),
   ("conjunction_connector", 4, ["If", "Unless", "Although", "Because"], [ME, ME, ME],
    "ถ้ามีคำถามเพิ่ม ให้ตอบกลับ = If", ["unless = ถ้าไม่ ความหมายกลับกัน", "although = แม้ว่า ไม่เข้ากัน", "because ไม่ใช่เหตุผล"], "P2")]},
 {"type": "notice", "domain": "housing_property", "heading": "NOTICE TO RESIDENTS",
  "body": "Maple Court Apartments will replace the windows in all units on the north side of the building next month. The work [1] on May 5 and is expected to take three weeks. Each apartment will need about one day of work. [2]\n\nOn the day of the work, please move furniture at least one meter away from the windows. Workers will cover your floors to protect them from dust. [3], we recommend keeping small children and pets in another room while the windows are being replaced.\n\nThe new windows will keep apartments warmer in winter and help residents [4] on heating costs. Thank you for your cooperation.\nMaple Court Management",
  "qs": [
   ("tense_voice_agreement", 4, ["will begin", "began", "has begun", "beginning"], [WT, WT, GR],
    "next month คืออนาคต ใช้ will begin", ["อดีต ขัดกับ next month", "ทำไปแล้ว ขัดกับ next month", "-ing เป็นกริยาแท้ไม่ได้"], "P1"),
   ("sentence_insertion", 6, ["You will receive a notice with your scheduled date one week in advance.", "The parking lot will be repainted in June.", "Rent is due on the first day of each month.", "The windows were last replaced two years ago."], [NI, NI, CO],
    "ประโยคก่อนบอกว่าแต่ละห้องใช้ 1 วัน ประโยคนี้บอกว่าจะแจ้งวันของแต่ละห้อง จึงต่อกัน", ["เรื่องที่จอดรถไม่เกี่ยว", "เรื่องค่าเช่าไม่เกี่ยว", "ขัดกับเรื่องที่ต้องเปลี่ยนหน้าต่างเก่า"], "P4"),
   ("conjunction_connector", 5, ["In addition", "However", "As a result", "Otherwise"], [ME, ME, ME],
    "เพิ่มคำแนะนำอีกข้อ (ให้เด็กและสัตว์อยู่อีกห้อง) จึงใช้ In addition", ["ไม่ได้ขัดแย้ง", "ไม่ใช่ผลของการคลุมพื้น", "otherwise = มิฉะนั้น ไม่เข้ากัน"], "P2"),
   ("vocabulary_collocation", 4, ["save", "spend", "pay", "cost"], [CL, ME, CL],
    "save on heating costs = ประหยัดค่าทำความร้อน", ["หน้าต่างใหม่ช่วยให้จ่ายน้อยลง ไม่ใช่ใช้มากขึ้น", "pay on ไม่ใช้", "cost เป็นกริยาไม่ใช้กับคนแบบนี้"], "P3")]},
]

PM4 = "practice: untimed; read the 3 questions, play the talk (up to 2 times), answer, then see the transcript"
MM4 = "timed like the real Part 4: each talk plays once; 8 s per question (12 s for graphic) after it ends; pass 7/9"
PM6 = "practice: untimed; read the passage, fill the 4 blanks, then check"
MM6 = "timed: 8 items, 5 min 20 s total (40 s per item, real Part 6 pace); pass 6/8"
part4("L16", "practice", "FND-L16-P", PM4, L16P, "BDACCADBDABC")
part4("L16", "minitest", "FND-L16-M", MM4, L16M, "ACBDBACDA")
part4("L18", "practice", "FND-L18-P", PM4, L18P, "CADBBDACDBBA")
part4("L18", "minitest", "FND-L18-M", MM4, L18M, "BCADACBDB")
part6("L17", "practice", "FND-L17-P", PM6, L17P, "BDACCABDADBC")
part6("L17", "minitest", "FND-L17-M", MM6, L17M, "CADBBDAC")
print("ok")
