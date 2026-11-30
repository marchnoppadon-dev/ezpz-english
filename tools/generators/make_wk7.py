"""Week-7 lessons: L19 (Part 7 skim/scan), L20 (NOT, inference, sentence position, writer intent), L21 (double/triple)."""
import json
from pathlib import Path

BASE = Path(r"D:\ClaudeCode\ezpz-english\course\toeic-foundation\lessons")
src = Path(__file__).with_name("make_wk3.py").read_text(encoding="utf-8")
ns = {}
exec(src.split('W = "wrong_q_type"')[0], ns)
place = ns["place"]
CEFR = lambda l: "A2" if l <= 3 else "B1" if l <= 5 else "B2"
MN = "mentioned_not_answer"; AS = "association"; NI = "not_in_stimulus"; CO = "contradiction"; RW = "repeated_word"
ME = "meaning"; WT = "wrong_time"; WS = "wrong_speaker"
SP = "In which of the positions marked [1], [2], [3], and [4] does the following sentence best belong?"


def Q(qt, lvl, q, opts, dts, why, notes, needs=(1,), rule=None, fixed=None):
    return (qt, lvl, q, opts, dts, why, notes, list(needs), rule, fixed)


def SPQ(lvl, sentence, key, why, notes, rule):
    return Q("sentence_position", lvl, f'{SP}\n"{sentence}"', ["[1]", "[2]", "[3]", "[4]"], [ME, ME, ME], why, notes, (1,), rule, key)


def part7(lesson, name, set_id, mode, sets, keys):
    out, k, n = [], 0, 1
    for gi, s in enumerate(sets):
        items = []
        for (qt, lvl, question, opts, dts, why, notes, needs, rule, fixed) in s["qs"]:
            if fixed:
                o = dict(zip("ABCD", opts)); key = fixed
                others = [x for x in "ABCD" if x != key]
                nt, dt = dict(zip(others, notes)), dict(zip(others, dts))
            else:
                o, nt, dt = place(opts, [None] + notes, [None] + dts, keys[k], "ABCD"); key = keys[k]
            k += 1
            items.append({"item_id": f"{set_id}{n:02d}", "part": 7, "skill": "reading", "question_type": qt,
                          "needs_passages": needs, "difficulty_level": lvl, "cefr": CEFR(lvl), "domain": s["domain"],
                          "question": question, "options": o, "key": key, "distractor_types": dt, "rule": rule,
                          "rationale_th": why, "distractor_notes_th": nt, "status": "draft", "pool": "course"})
            n += 1
        out.append({"group_id": f"{set_id}G{gi + 1:02d}", "passage_kind": s["kind"], "domain": s["domain"],
                    "passages": [{"passage_type": t, "title": ti, "body": b} for t, ti, b in s["passages"]], "items": items})
    (BASE / lesson).mkdir(exist_ok=True)
    (BASE / lesson / f"{name}.json").write_text(json.dumps(
        {"set_id": set_id, "lesson": lesson, "part": 7, "version": 1, "created": "2026-11-26", "mode": mode, "sets": out},
        ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


# ---------------- L19: skim / scan, single passages ----------------
L19P = [
 {"kind": "single", "domain": "hr_recruiting", "passages": [("email", "To: Kevin Moore | From: Alicia Grant, Brightwave Media | Date: April 8 | Subject: Interview invitation",
  "Dear Mr. Moore,\n\nThank you for applying for the position of graphic designer at Brightwave Media. We were impressed by the portfolio you sent, and we would like to invite you to an interview at our office on Thursday, April 17, at 10:00 A.M.\n\nThe interview will last about an hour. You will first meet with our creative director, Paul Ivers, and then complete a short design task on one of our computers. You do not need to bring your own laptop.\n\nPlease reply to this e-mail by April 11 to confirm that you can attend. If the time is not convenient, we can offer an afternoon slot on the same day.\n\nBest regards,\nAlicia Grant\nHuman Resources")],
  "qs": [
   Q("main_idea_purpose", 3, "Why was the e-mail sent?", ["To invite an applicant to an interview", "To offer someone a job", "To request a portfolio", "To introduce a new director"], [AS, CO, AS],
     "ย่อหน้าแรก: we would like to invite you to an interview", ["ยังเป็นแค่การสัมภาษณ์ ไม่ใช่เสนองาน", "ผู้สมัครส่งพอร์ตมาแล้ว", "ผู้อำนวยการถูกพูดถึง แต่ไม่ได้แนะนำว่าเป็นคนใหม่"], rule="S1"),
   Q("detail", 4, "What will Mr. Moore do during the interview?", ["Complete a design task", "Give a presentation", "Use his own laptop", "Meet with the head of human resources"], [NI, CO, AS],
     "then complete a short design task", ["ไม่มีการพูดถึง", "ไม่ต้องนำโน้ตบุ๊กมาเอง", "เขาจะพบ creative director ไม่ใช่ฝ่ายบุคคล"], rule="S2"),
   Q("detail", 4, "What is Mr. Moore asked to do by April 11?", ["Confirm that he will attend", "Send more examples of his work", "Choose an interview topic", "Visit the office"], [CO, NI, WT],
     "reply by April 11 to confirm that you can attend", ["ส่งพอร์ตแล้ว", "ไม่มีการพูดถึง", "มาที่ออฟฟิศคือวันที่ 17"], rule="S3")]},
 {"kind": "single", "domain": "dining_catering", "passages": [("advertisement", "Sunrise Kitchen: Now Delivering!",
  "Sunrise Kitchen, the popular breakfast restaurant on Oak Street, now offers delivery to homes and offices within five kilometers. Order from our full menu, including our famous banana pancakes and fresh fruit smoothies, between 7:00 A.M. and 2:00 P.M. every day.\n\nOrders can be placed through our Web site or by phone. Delivery is free for orders over $25; a $3 fee applies to smaller orders. Office customers ordering for ten or more people should call at least one day ahead.\n\nFor our first month of delivery, every order will include a free cookie.")],
  "qs": [
   Q("main_idea_purpose", 3, "What is being advertised?", ["A new service from a restaurant", "The opening of a new restaurant", "A cooking class", "A fruit market"], [AS, NI, AS],
     "now offers delivery = บริการใหม่ของร้านที่มีอยู่แล้ว", ["ร้านเปิดอยู่แล้ว (popular) สิ่งที่ใหม่คือบริการส่ง", "ไม่มีการพูดถึง", "ผลไม้อยู่ในเมนูเท่านั้น"], rule="S1"),
   Q("detail", 4, "How can customers avoid paying a delivery fee?", ["By spending more than $25", "By ordering before 7:00 A.M.", "By ordering through the Web site", "By picking up a free cookie"], [CO, MN, AS],
     "Delivery is free for orders over $25", ["ร้านเริ่มรับ 7 โมง", "สั่งผ่านเว็บได้ แต่ไม่ทำให้ส่งฟรี", "คุกกี้ฟรีเป็นของแถม"], rule="S3"),
   Q("detail", 4, "What are large office groups asked to do?", ["Order a day in advance", "Pay before delivery", "Visit the restaurant", "Choose from a special menu"], [NI, NI, NI],
     "should call at least one day ahead", ["ไม่มีการพูดถึง", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"], rule="S3")]},
 {"kind": "single", "domain": "office_facilities", "passages": [("notice", "Notice: Building Fire Drill",
  "A fire drill will take place in the Lakeview Office Tower on Wednesday, May 7, at 2:30 P.M. When the alarm sounds, all employees must leave the building using the nearest stairway. Do not use the elevators.\n\nPlease gather in the parking lot across Main Street, where floor leaders will check that everyone is present. The drill should take about 20 minutes. Employees with meetings scheduled at that time are asked to reschedule them.")],
  "qs": [
   Q("detail", 3, "Where should employees go during the drill?", ["To the parking lot across the street", "To the nearest elevator", "To the main lobby", "To a meeting room"], [CO, NI, AS],
     "gather in the parking lot across Main Street", ["ห้ามใช้ลิฟต์", "ไม่มีการพูดถึง", "ให้เลื่อนประชุม"], rule="S2"),
   Q("detail", 4, "What are employees with meetings at 2:30 P.M. asked to do?", ["Change the time of their meetings", "Hold their meetings outside", "Invite the floor leaders", "Finish their meetings early"], [AS, AS, NI],
     "reschedule = เปลี่ยนเวลา", ["ไปลานจอดรถเพื่อเช็กชื่อ ไม่ใช่ประชุม", "หัวหน้าชั้นเช็กชื่อพนักงาน", "ไม่มีการพูดถึง"], rule="S3")]},
 {"kind": "single", "domain": "shipping_logistics", "passages": [("text_message_chain", "Text messages",
  "Jake Turner [9:12 A.M.]\nHi Mina. The truck with the new shelves just arrived, but the driver says there are only 8 boxes. We ordered 12.\n\nMina Cho [9:14 A.M.]\nThat's strange. Let me check the order form.\n\nMina Cho [9:20 A.M.]\nYou're right, 12 boxes. I just called the supplier. The other 4 will come on a second truck this afternoon.\n\nJake Turner [9:21 A.M.]\nOK. Should I sign for these 8 now?\n\nMina Cho [9:22 A.M.]\nYes, but write \"4 boxes missing\" on the delivery form first.")],
  "qs": [
   Q("detail", 3, "What problem does Mr. Turner mention?", ["Part of a delivery has not arrived.", "Some shelves are damaged.", "A truck is late.", "An order form was lost."], [NI, AS, AS],
     "สั่ง 12 กล่อง แต่มาแค่ 8", ["ไม่มีการพูดถึง", "รถมาถึงแล้ว", "ใบสั่งยังอยู่ เธอเปิดดูได้"], rule="S1"),
   Q("detail", 4, "What did Ms. Cho do at 9:20 A.M.?", ["She contacted the supplier.", "She canceled the order.", "She drove a second truck.", "She signed the delivery form."], [NI, AS, WS],
     "I just called the supplier", ["ไม่มีการยกเลิก", "รถคันที่สองเป็นของซัพพลายเออร์", "Mr. Turner เป็นคนเซ็น"], rule="S2"),
   Q("detail", 4, "What is Mr. Turner told to do before signing?", ["Note a problem on a form", "Count the boxes again", "Call the driver", "Wait for the second truck"], [NI, NI, CO],
     "write \"4 boxes missing\" on the delivery form first", ["ไม่มีการพูดถึง", "ไม่มีการพูดถึง", "ให้เซ็นรับ 8 กล่องตอนนี้"], rule="S3")]},
 {"kind": "single", "domain": "travel_hotels", "passages": [("schedule", "Harbor City Walking Tours: Summer Schedule",
  "Old Town History Walk | Daily, 9:00 A.M. | 2 hours | $18\nWaterfront Food Tour | Fri-Sun, 11:30 A.M. | 3 hours | $45 (includes tastings)\nNight Lights Tour | Wed-Sat, 8:00 P.M. | 90 minutes | $22\nArt and Murals Walk | Tue and Thu, 4:00 P.M. | 90 minutes | $15\n\nAll tours start at the Visitor Center on Pier Road. Children under 12 join free with a paying adult. Tickets can be bought online or at the Visitor Center. Tours run rain or shine.")],
  "qs": [
   Q("detail", 3, "Which tour is offered every day?", ["Old Town History Walk", "Waterfront Food Tour", "Night Lights Tour", "Art and Murals Walk"], [MN, MN, MN],
     "Old Town History Walk | Daily", ["ศุกร์-อาทิตย์", "พุธ-เสาร์", "อังคารและพฤหัส"], rule="S2"),
   Q("detail", 4, "What is true about all the tours?", ["They begin at the same place.", "They last two hours.", "They are canceled when it rains.", "Tickets are sold only online."], [MN, CO, CO],
     "All tours start at the Visitor Center", ["บางทัวร์ 90 นาที หรือ 3 ชม.", "rain or shine = จัดทุกสภาพอากาศ", "ซื้อที่ Visitor Center ได้ด้วย"], rule="S3"),
   Q("detail", 5, "How much would one adult and a 10-year-old child pay for the Night Lights Tour?", ["$22", "$44", "$15", "$18"], [AS, MN, MN],
     "เด็กอายุต่ำกว่า 12 ฟรีเมื่อมากับผู้ใหญ่ จ่ายแค่ $22", ["ลืมว่าเด็กฟรี", "ราคาทัวร์อื่น", "ราคาทัวร์อื่น"], rule="S2")]},
]
L19M = [
 {"kind": "single", "domain": "customer_service", "passages": [("email", "To: FitZone Members | From: The FitZone Team | Subject: Changes to class bookings",
  "Dear FitZone Members,\n\nStarting June 1, all group fitness classes must be booked through the FitZone mobile app. Until now, members could simply arrive and join a class, but many popular classes have become too crowded.\n\nYou can book a class up to seven days in advance. If you cannot attend, please cancel at least two hours before the class starts so that another member can take your place. Members who miss three booked classes in one month without canceling will not be able to book classes for one week.\n\nThe app can be downloaded for free. Our front desk staff will be happy to help you set it up.\n\nThe FitZone Team")],
  "qs": [
   Q("main_idea_purpose", 4, "Why was the e-mail written?", ["To explain a new way to reserve classes", "To announce new fitness classes", "To advertise an app for sale", "To report that the gym will close"], [AS, CO, NI],
     "ต้องจองคลาสผ่านแอป = วิธีจองแบบใหม่", ["ไม่มีคลาสใหม่", "แอปดาวน์โหลดฟรี", "ไม่มีการพูดถึง"], rule="S1"),
   Q("detail", 4, "Why is the change being made?", ["Some classes have too many people.", "Members asked for an app.", "There are not enough staff.", "The gym is being renovated."], [NI, AS, NI],
     "many popular classes have become too crowded", ["ไม่มีการพูดถึง", "พนักงานช่วยตั้งค่าแอป ไม่ได้ขาดคน", "ไม่มีการพูดถึง"], rule="S3"),
   Q("detail", 5, "What happens to members who miss three booked classes in a month without canceling?", ["They cannot book classes for a period.", "They must pay a fine.", "Their membership is canceled.", "They must speak to the front desk."], [NI, AS, AS],
     "will not be able to book classes for one week", ["ไม่มีการพูดถึง", "แค่จองไม่ได้ 1 สัปดาห์", "front desk ช่วยตั้งค่าแอป"], rule="S3")]},
 {"kind": "single", "domain": "technology_it", "passages": [("notice", "IT Department Notice",
  "On Saturday, October 12, from 8:00 A.M. to 6:00 P.M., the company e-mail system will be unavailable while we move it to a new server. Messages sent to you during this time will not be lost; they will be delivered once the system is back online.\n\nIf you need to contact a client urgently on Saturday, please use your company phone. For questions, contact the IT help desk at extension 400.")],
  "qs": [
   Q("main_idea_purpose", 4, "What is the notice mainly about?", ["A planned break in a service", "A new phone system", "Changes to office hours", "A security problem"], [AS, AS, NI],
     "อีเมลใช้ไม่ได้ชั่วคราวเพราะย้ายเซิร์ฟเวอร์ = หยุดบริการตามแผน", ["โทรศัพท์เป็นทางเลือกชั่วคราว", "เวลา 8-18 คือช่วงปิดระบบ", "ไม่มีการพูดถึง"], rule="S1"),
   Q("detail", 5, "What is stated about e-mails sent to employees on Saturday?", ["They will arrive later.", "They will be deleted.", "They will be forwarded to phones.", "They will go to the help desk."], [CO, AS, AS],
     "will be delivered once the system is back online", ["will not be lost", "ให้ใช้โทรศัพท์ติดต่อลูกค้า", "help desk สำหรับคำถาม"], rule="S3")]},
 {"kind": "single", "domain": "purchasing_orders", "passages": [("online_chat", "Online chat",
  "Linda Park [3:02 P.M.]\nHi team, the printer paper we usually order from Office Hub has gone up by 15 percent.\n\nOmar Haddad [3:04 P.M.]\nThat's a lot. Did you check other suppliers?\n\nLinda Park [3:05 P.M.]\nPaperPlus sells the same brand for about the same price we paid before, but delivery takes a week instead of two days.\n\nRosa Diaz [3:07 P.M.]\nWe have enough paper for about three weeks, so a week is fine.\n\nOmar Haddad [3:08 P.M.]\nAgreed. Linda, can you set up an account with PaperPlus?\n\nLinda Park [3:09 P.M.]\nSure, I'll do it today.")],
  "qs": [
   Q("detail", 4, "What problem are the writers discussing?", ["A supplier has raised its price.", "The office has run out of paper.", "A delivery arrived late.", "A printer is broken."], [CO, AS, AS],
     "has gone up by 15 percent = ขึ้นราคา", ["ยังมีกระดาษพอ 3 สัปดาห์", "ไม่มีการส่งช้า", "ไม่มีการพูดถึง"], rule="S1"),
   Q("detail", 5, "What is true about PaperPlus?", ["Its deliveries take longer.", "It sells a different brand.", "It is more expensive than Office Hub.", "It delivers in two days."], [CO, CO, MN],
     "delivery takes a week instead of two days", ["ยี่ห้อเดียวกัน", "ราคาเท่าที่เคยจ่าย ถูกกว่า Office Hub ตอนนี้", "2 วันคือของ Office Hub"], rule="S3"),
   Q("detail", 4, "What will Ms. Park do today?", ["Open an account with a new supplier", "Order three weeks of paper", "Call Office Hub", "Check the paper supply"], [AS, NI, WS],
     "set up an account with PaperPlus ... I'll do it today", ["3 สัปดาห์คือกระดาษที่เหลือ", "ไม่มีการพูดถึง", "Ms. Diaz เป็นคนบอกปริมาณกระดาษ"], rule="S2")]},
 {"kind": "single", "domain": "housing_property", "passages": [("invoice", "Sparkle Cleaning Services: INVOICE",
  "Invoice number: SC-0457\nDate: September 30\nCustomer: Mr. Daniel Reyes, 22 Birch Lane, Apt. 5B\n\nRegular cleaning (4 visits x $60): $240.00\nWindow cleaning (September 18): $45.00\nCarpet shampoo (living room): $80.00\nTotal: $365.00\n\nPayment is due by October 15. Customers who sign up for automatic monthly payments receive 5% off all future invoices. To sign up, visit www.sparkleclean.com/billing.")],
  "qs": [
   Q("detail", 4, "When were the windows cleaned?", ["On September 18", "On September 30", "On October 15", "Every week"], [MN, MN, AS],
     "Window cleaning (September 18)", ["วันที่ออกใบแจ้งหนี้", "วันครบกำหนดชำระ", "ทำความสะอาดปกติ 4 ครั้ง"], rule="S2"),
   Q("detail", 5, "How can Mr. Reyes get a discount?", ["By setting up automatic payments", "By paying before September 30", "By booking more cleaning visits", "By paying in cash"], [WT, NI, NI],
     "sign up for automatic monthly payments receive 5% off", ["ไม่มีการพูดถึง", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"], rule="S3")]},
]

# ---------------- L20: NOT, inference, sentence position, writer intent ----------------
L20P = [
 {"kind": "single", "domain": "entertainment_community", "passages": [("article", "Riverside Theater Reopens After Renovation",
  "GREENVILLE (March 3) - The Riverside Theater will reopen on April 5 after a ten-month renovation. - [1] - The 90-year-old building now has 600 new seats, a larger stage, and an elevator that makes all three floors accessible to wheelchair users.\n\n\"We wanted to keep the building's history while making it comfortable for modern audiences,\" said theater director Anna Kowalski. - [2] - Workers carefully restored the original painted ceiling, which had been hidden behind panels since the 1970s.\n\nThe opening night will feature a performance by the Greenville Symphony Orchestra. - [3] - Tickets go on sale March 10 and can be purchased online or at the box office. - [4] - Residents of Greenville will receive a 10 percent discount on all shows in April.")],
  "qs": [
   Q("not_true", 4, "What is NOT mentioned as part of the renovation?", ["A new parking area", "New seats", "A bigger stage", "An elevator"], [MN, MN, MN],
     "บทความพูดถึงที่นั่ง เวที และลิฟต์ ไม่มีที่จอดรถ", ["มี: 600 new seats", "มี: a larger stage", "มี: an elevator"], rule="N1"),
   Q("inference", 5, "What is suggested about the painted ceiling?", ["It could not be seen for many years.", "It was painted last year.", "It was removed from the building.", "It is on the second floor."], [CO, CO, NI],
     "hidden behind panels since the 1970s = มองไม่เห็นมาหลายสิบปี", ["เป็นของเดิม (original)", "ถูกบูรณะ ไม่ได้ถูกรื้อ", "ไม่มีการพูดถึง"], rule="N2"),
   SPQ(6, "The orchestra will play music that was written for the theater's first opening in 1935.", "C",
       "ประโยคพูดถึง The orchestra จึงต้องอยู่หลังประโยคที่แนะนำวงออร์เคสตราครั้งแรก = [3]", ["ยังไม่มีการพูดถึงวงดนตรี", "ช่วงนี้พูดถึงเพดาน", "ช่วงนี้พูดถึงตั๋ว"], "N3")]},
 {"kind": "single", "domain": "office_meetings", "passages": [("online_chat", "Online chat",
  "Ken Ito [11:02 A.M.]\nThe client just moved our presentation from Friday to tomorrow morning.\n\nSara Malik [11:03 A.M.]\nTomorrow? The sales figures aren't even in the slides yet.\n\nBen Ruiz [11:05 A.M.]\nI have the figures. I can add them by three this afternoon.\n\nKen Ito [11:06 A.M.]\nGreat. Sara, could you practice the opening with me at four?\n\nSara Malik [11:07 A.M.]\nI'll be there.\n\nBen Ruiz [11:08 A.M.]\nI'll also print copies for the client, just in case the projector doesn't work.")],
  "qs": [
   Q("writer_intent", 5, "At 11:03 A.M., what does Ms. Malik most likely mean when she writes, \"The sales figures aren't even in the slides yet\"?", ["She is worried that the presentation is not ready.", "She wants to cancel the presentation.", "She thinks the figures are wrong.", "She has finished the slides."], [NI, ME, CO],
     "พูดต่อจากที่ลูกค้าเลื่อนมาเป็นพรุ่งนี้ = กังวลว่าเตรียมไม่ทัน", ["ไม่มีใครเสนอยกเลิก", "ตัวเลขยังไม่ได้ใส่ ไม่ได้บอกว่าผิด", "กลับกัน สไลด์ยังไม่เสร็จ"], rule="N4"),
   Q("inference", 5, "What is suggested about Mr. Ruiz?", ["He has information needed for the slides.", "He will give the presentation alone.", "He works for the client.", "He will not attend tomorrow."], [NI, AS, NI],
     "I have the figures = มีข้อมูลที่สไลด์ต้องใช้", ["ไม่มีการพูดถึง", "เขาจะพิมพ์เอกสารให้ลูกค้า แต่เป็นทีมเดียวกัน", "ไม่มีการพูดถึง"], rule="N2"),
   Q("not_true", 5, "What is NOT mentioned as something the writers will do?", ["Call the client", "Add the sales figures", "Practice the opening", "Print copies"], [MN, MN, MN],
     "ไม่มีใครบอกว่าจะโทรหาลูกค้า", ["Mr. Ruiz จะใส่ตัวเลข", "Ken กับ Sara ซ้อมตอน 4 โมง", "Mr. Ruiz จะพิมพ์สำเนา"], rule="N1")]},
 {"kind": "single", "domain": "finance_budget", "passages": [("email", "To: All Employees | From: Grace Lin, Finance | Date: January 20 | Subject: New expense app",
  "Dear colleagues,\n\nBeginning February 1, all expense claims must be submitted through our new app, ExpenseEasy, instead of on paper forms. With the app, you can take a photo of each receipt with your phone, and the amount and date will be filled in automatically. Claims will be approved by your manager within three working days, and payments will be added to your next paycheck.\n\nPaper forms will still be accepted until January 31. Training sessions on the app will be held in Room 210 on January 27 and 28. Each session lasts 30 minutes, and no sign-up is needed.\n\nGrace Lin\nFinance Department")],
  "qs": [
   Q("not_true", 5, "What is NOT stated about ExpenseEasy?", ["It converts foreign currencies.", "It reads information from receipt photos.", "It can be used on a phone.", "It replaces paper forms."], [MN, MN, MN],
     "ไม่มีการพูดถึงการแปลงสกุลเงิน", ["มี: amount and date filled in automatically", "มี: take a photo with your phone", "มี: instead of on paper forms"], rule="N1"),
   Q("inference", 4, "What is suggested about the training sessions?", ["Employees can attend without registering.", "They last one hour.", "They take place online.", "They are required for managers only."], [CO, CO, NI],
     "no sign-up is needed", ["ครั้งละ 30 นาที", "จัดที่ห้อง 210", "ไม่มีการพูดถึง"], rule="N2"),
   Q("inference", 6, "What will most likely happen to a paper form submitted on February 3?", ["It will not be accepted.", "It will be paid more quickly.", "It will be approved by Ms. Lin.", "It will be added to the next paycheck."], [CO, AS, AS],
     "ฟอร์มกระดาษรับถึง 31 ม.ค. หลังจากนั้นต้องใช้แอป จึงไม่รับ", ["ไม่มีเหตุผลให้เร็วขึ้น", "ผู้จัดการเป็นคนอนุมัติ", "ใช้กับคำขอผ่านแอปที่อนุมัติแล้ว"], rule="N2")]},
 {"kind": "single", "domain": "customer_service", "passages": [("letter", "Greenleaf Bank | 45 King Street | May 2",
  "Dear Ms. Alvarez,\n\nThank you for being a Greenleaf Bank customer for over ten years. - [1] - We are writing to let you know that our King Street branch will move to a new location at 180 Harbor Road on June 16. - [2] -\n\nThe new branch will have longer opening hours, from 8:00 A.M. to 6:00 P.M. on weekdays, as well as a free parking lot for customers. - [3] - Your account number and online banking details will not change.\n\nIf you have a safe deposit box at King Street, please visit us before June 9 to arrange its transfer. - [4] -\n\nSincerely,\nTom Becker, Branch Manager")],
  "qs": [
   Q("inference", 5, "Why most likely did Ms. Alvarez receive the letter?", ["She uses the King Street branch.", "She recently opened an account.", "She asked about a safe deposit box.", "She lives on Harbor Road."], [CO, AS, AS],
     "จดหมายแจ้งว่าสาขา King Street จะย้าย จึงส่งถึงลูกค้าของสาขานี้", ["เป็นลูกค้ามากว่า 10 ปี", "ตู้นิรภัยพูดถึงแบบมีเงื่อนไข if", "Harbor Road คือที่ตั้งใหม่"], rule="N2"),
   Q("not_true", 5, "What is NOT mentioned about the new branch?", ["It will open on weekends.", "It will have longer hours.", "It will offer free parking.", "It will be on Harbor Road."], [MN, MN, MN],
     "บอกเวลาเฉพาะวันธรรมดา ไม่ได้พูดถึงวันหยุด", ["มี: longer opening hours", "มี: free parking lot", "มี: 180 Harbor Road"], rule="N1"),
   SPQ(6, "Our staff will help you move its contents to a box at the new branch.", "D",
       "its contents หมายถึงตู้นิรภัย จึงต้องอยู่หลังประโยค safe deposit box = [4]", ["ยังไม่มีการพูดถึงตู้", "ช่วงนี้พูดถึงการย้ายสาขา", "ช่วงนี้พูดถึงเวลาเปิดและที่จอดรถ"], "N3")]},
]
L20M = [
 {"kind": "single", "domain": "technology_it", "passages": [("article", "Local Start-Up Wins Design Award",
  "BAYSIDE (August 12) - Nestwise, a three-year-old company based in Bayside, has won this year's National Product Design Award for its smart thermostat, the Nestwise Home. - [1] - The device learns a household's daily routine and adjusts the temperature automatically, which the company says can lower heating bills by up to 20 percent.\n\nNestwise was founded by engineers Priya Shah and Leo Grant, who met while working at a large electronics company. - [2] - They started the business in Ms. Shah's garage with money from friends and family. Today, the company has 45 employees.\n\nThe award comes with a $50,000 prize. - [3] - Mr. Grant said the money will be used to develop a version of the thermostat for small offices. - [4] - That product is expected to go on sale next year.")],
  "qs": [
   Q("inference", 5, "What is suggested about Ms. Shah and Mr. Grant?", ["They once worked for the same company.", "They are related to each other.", "They judged the design award.", "They still work in a garage."], [NI, AS, CO],
     "met while working at a large electronics company = เคยทำงานที่เดียวกัน", ["ไม่มีการพูดถึง", "พวกเขาเป็นผู้ชนะ", "เริ่มในโรงรถ แต่ตอนนี้มีพนักงาน 45 คน"], rule="N2"),
   Q("not_true", 5, "What is NOT stated about the Nestwise Home?", ["It is sold in other countries.", "It learns a household's routine.", "It changes the temperature by itself.", "It can reduce heating costs."], [MN, MN, MN],
     "ไม่มีการพูดถึงการขายต่างประเทศ", ["มี: learns daily routine", "มี: adjusts automatically", "มี: lower heating bills"], rule="N1"),
   Q("inference", 6, "What will Nestwise most likely do next year?", ["Release a product for businesses", "Move to a larger office", "Hire 45 more employees", "Enter another design contest"], [NI, MN, NI],
     "รุ่นสำหรับสำนักงานขนาดเล็กจะวางขายปีหน้า", ["ไม่มีการพูดถึง", "45 คือจำนวนพนักงานตอนนี้", "ไม่มีการพูดถึง"], rule="N2"),
   SPQ(6, "It was chosen from more than 300 entries.", "A",
       "It หมายถึงเครื่อง Nestwise Home ที่ได้รางวัล ต้องอยู่ต่อจากประโยคที่บอกว่าชนะรางวัล = [1]", ["ช่วงนี้พูดถึงผู้ก่อตั้ง", "ช่วงนี้พูดถึงเงินรางวัล", "ช่วงนี้พูดถึงสินค้าใหม่"], "N3")]},
 {"kind": "single", "domain": "dining_catering", "passages": [("text_message_chain", "Text messages",
  "Amy Chen [4:40 P.M.]\nHi Luis, the bakery just called. They can't deliver the cake for Mr. Hart's retirement party until 6:30.\n\nLuis Moreno [4:42 P.M.]\nThe party starts at 6:00, and he's giving his speech first.\n\nAmy Chen [4:43 P.M.]\nSo it might work. Speeches usually take half an hour.\n\nLuis Moreno [4:45 P.M.]\nTrue. But let's ask the restaurant to keep it in their kitchen until we're ready, so he doesn't see it when it arrives.\n\nAmy Chen [4:46 P.M.]\nGood idea. I'll call them now.")],
  "qs": [
   Q("writer_intent", 6, "At 4:42 P.M., what does Mr. Moreno most likely mean when he writes, \"he's giving his speech first\"?", ["The cake is not needed at the start of the party.", "He wants Mr. Hart to give a shorter speech.", "He would like Ms. Chen to give a speech.", "The party should start later."], [NI, NI, AS],
     "งานเริ่ม 6 โมงด้วยสุนทรพจน์ เค้กมา 6:30 จึงยังทันได้ (Ms. Chen ตอบว่า So it might work)", ["ไม่มีการพูดถึง", "ไม่มีการพูดถึง", "เวลาไม่ได้เปลี่ยน"], rule="N4"),
   Q("inference", 5, "What is suggested about the cake?", ["It is meant to be a surprise.", "It is for a birthday.", "It has been canceled.", "It was made by the restaurant."], [CO, CO, CO],
     "so he doesn't see it when it arrives = ตั้งใจให้เซอร์ไพรส์", ["เป็นงานเกษียณ", "ยังส่งแต่ช้า", "ร้านเบเกอรี่เป็นคนทำ"], rule="N2"),
   Q("inference", 4, "What will Ms. Chen most likely do next?", ["Contact the restaurant", "Call the bakery", "Give a speech", "Pick up the cake"], [AS, AS, NI],
     "I'll call them now (them = ร้านอาหาร)", ["ร้านเบเกอรี่โทรมาแล้ว", "Mr. Hart เป็นคนพูด", "ไม่มีการพูดถึง"], rule="N2")]},
 {"kind": "single", "domain": "travel_hotels", "passages": [("web_page", "Pine Lake Lodge: Guest Information",
  "Check-in begins at 3:00 P.M., and check-out is at 11:00 A.M. Guests arriving after 10:00 P.M. should contact the front desk in advance to receive a door code.\n\nAll rooms include free Wi-Fi, a coffee maker, and a view of the lake. Breakfast is served in the dining room from 7:00 to 10:00 A.M. and is included in the room rate. Kayaks and bicycles can be borrowed free of charge from the equipment shed; life jackets are provided.\n\nPets are welcome in our ground-floor cabins for an additional $20 per night. Please note that the lodge does not accept cash payments.")],
  "qs": [
   Q("not_true", 5, "What is NOT included in the room rate?", ["Bringing a pet", "Breakfast", "Wi-Fi", "Use of a kayak"], [MN, MN, MN],
     "สัตว์เลี้ยงต้องจ่ายเพิ่ม $20 ต่อคืน", ["included in the room rate", "free Wi-Fi", "free of charge"], rule="N1"),
   Q("inference", 5, "What is suggested about a guest who arrives at 11:00 P.M.?", ["The guest will need a code to enter.", "The guest will miss breakfast.", "The guest must pay an extra fee.", "The guest cannot check in."], [NI, AS, CO],
     "มาหลัง 4 ทุ่มต้องขอรหัสประตูล่วงหน้า", ["อาหารเช้าคือเช้าวันถัดไป", "ค่าธรรมเนียมคือของสัตว์เลี้ยง", "เช็กอินได้ด้วยรหัส"], rule="N2"),
   Q("inference", 6, "How will guests most likely pay for their stay?", ["By card", "In cash at the front desk", "With coupons from the dining room", "With life jackets"], [CO, NI, AS],
     "ไม่รับเงินสด จึงน่าจะจ่ายด้วยบัตร", ["ไม่รับเงินสด", "ไม่มีการพูดถึง", "เสื้อชูชีพให้ยืมพร้อมเรือคายัค"], rule="N2")]},
]

# ---------------- L21: double / triple passages ----------------
L21P = [
 {"kind": "double", "domain": "travel_hotels", "passages": [
  ("web_page", "Seaview Hotel: Meeting Rooms",
   "Coral Room | up to 20 people | $150 per half day | projector included\nPearl Room | up to 40 people | $250 per half day | projector and microphones included\nOcean Hall | up to 120 people | $600 per half day | full sound system and stage\n\nHalf day = 8:00 A.M.-12:00 P.M. or 1:00 P.M.-5:00 P.M. Coffee and tea service can be added for $5 per person. Bookings made at least 30 days in advance receive a 10% discount."),
  ("email", "To: events@seaviewhotel.com | From: Mark Olsen | Date: March 2 | Subject: Room booking",
   "Hello,\n\nI would like to book a meeting room for our company's sales training on April 15. We expect 35 participants, and the session will run from 1:00 to 5:00 P.M. Our trainer will use slides, and since the room will be fairly large, she will also need a microphone.\n\nCould you also add coffee and tea for everyone? Finally, several participants will be traveling from out of town. Do you offer a special room rate for guests attending events at the hotel?\n\nBest regards,\nMark Olsen\nTraining Coordinator, Delta Supplies")],
  "qs": [
   Q("main_idea_purpose", 4, "Why did Mr. Olsen write the e-mail?", ["To reserve a space for an event", "To cancel a booking", "To apply for a trainer position", "To complain about a room"], [NI, AS, NI],
     "I would like to book a meeting room", ["ไม่มีการยกเลิก", "เทรนเนอร์ถูกพูดถึง แต่ไม่ได้สมัครงาน", "ไม่มีการพูดถึง"], (2,), "X1"),
   Q("cross_reference", 5, "Which room will Mr. Olsen most likely book?", ["The Pearl Room", "The Coral Room", "Ocean Hall", "The dining room"], [CO, AS, NI],
     "อีเมล: 35 คน + ไมโครโฟน / เว็บ: Pearl Room รับ 40 คน มีไมค์", ["รับได้แค่ 20 คน", "ใหญ่และแพงเกินจำเป็น", "ไม่มีในรายการ"], (1, 2), "X2"),
   Q("cross_reference", 5, "How much will the coffee and tea service cost?", ["$175", "$5", "$150", "$250"], [MN, MN, MN],
     "35 คน x $5 = $175 (จำนวนคนจากอีเมล ราคาจากเว็บ)", ["ราคาต่อคน", "ราคาห้อง Coral", "ราคาห้อง Pearl"], (1, 2), "X2"),
   Q("inference", 6, "What is suggested about Mr. Olsen's booking?", ["It will receive a discount.", "It is for a morning session.", "It includes a stage.", "It is for 120 people."], [CO, AS, MN],
     "จองวันที่ 2 มี.ค. สำหรับ 15 เม.ย. = ล่วงหน้าเกิน 30 วัน ได้ลด 10%", ["อบรมช่วงบ่าย", "เวทีอยู่ใน Ocean Hall", "120 คือความจุ Ocean Hall"], (1, 2), "X2"),
   Q("detail", 4, "What does Mr. Olsen ask about?", ["Special hotel room prices for participants", "Parking for participants", "Transportation from the airport", "The lunch menu"], [NI, AS, NI],
     "Do you offer a special room rate for guests attending events?", ["ไม่มีการพูดถึง", "คนเดินทางมาจากต่างเมือง แต่ไม่ได้ถามเรื่องรถรับส่ง", "ไม่มีการพูดถึง"], (2,), "X1")]},
 {"kind": "triple", "domain": "hr_recruiting", "passages": [
  ("advertisement", "Job Opening: Customer Support Specialist, Tallis Software",
   "Tallis Software is hiring a full-time customer support specialist to help users of our accounting program by phone and online chat. Applicants must have at least one year of customer service experience. The ability to speak Spanish or Japanese in addition to English is preferred.\n\nThe position is based at our Denver office, but employees may work from home two days a week after completing three months of training. Send your resume to careers@tallis.com by June 20."),
  ("email", "To: careers@tallis.com | From: Nina Park | Date: June 14 | Subject: Customer Support Specialist application",
   "Dear Hiring Manager,\n\nI am writing to apply for the customer support specialist position advertised on your Web site. For the past two years, I have worked at the help desk of Brightline Electronics, where I answer customer questions by phone and e-mail. I grew up in Osaka and speak Japanese fluently.\n\nI have attached my resume. I am available for an interview any day except June 24, when I will be attending a training course.\n\nSincerely,\nNina Park"),
  ("schedule", "Tallis Software: Interview Schedule, Customer Support Specialist",
   "June 23 | 10:00 A.M. | Carlos Mendez\nJune 23 | 2:00 P.M. | Ruth Abara\nJune 24 | 10:00 A.M. | Owen Fisher\nJune 25 | 11:00 A.M. | Nina Park\n\nAll interviews will be held in Meeting Room 3 with support team manager Dana Lee. Candidates will also complete a 20-minute written test on handling customer complaints.")],
  "qs": [
   Q("detail", 4, "What is indicated about the job?", ["Some work from home is possible after training.", "It is a part-time position.", "It requires a degree in accounting.", "It is based in Osaka."], [CO, AS, AS],
     "work from home two days a week after three months of training", ["เป็นงาน full-time", "โปรแกรมบัญชีคือสินค้า ไม่ใช่คุณสมบัติ", "Osaka คือบ้านเกิดของผู้สมัคร"], (1,), "X1"),
   Q("cross_reference", 5, "Why is Ms. Park likely a strong candidate?", ["She speaks a language that the company prefers.", "She has five years of experience.", "She lives in Denver.", "She has used Tallis's accounting program."], [CO, NI, AS],
     "โฆษณา: ต้องการคนพูดญี่ปุ่น / อีเมล: พูดญี่ปุ่นคล่อง", ["ประสบการณ์ 2 ปี", "ไม่มีการพูดถึง", "ไม่มีการพูดถึง"], (1, 2), "X2"),
   Q("cross_reference", 6, "Why was Ms. Park's interview most likely scheduled for June 25?", ["She is not available on June 24.", "She asked for an afternoon interview.", "Ms. Lee is away on June 23.", "The written test is held only on June 25."], [CO, CO, NI],
     "อีเมล: ไม่ว่างวันที่ 24 / ตาราง: นัดวันที่ 25", ["นัด 11 โมงเช้า และเธอไม่ได้ขอช่วงบ่าย", "วันที่ 23 มีสัมภาษณ์ 2 คน", "ทุกคนทำข้อเขียน"], (2, 3), "X2"),
   Q("detail", 4, "What will all candidates do?", ["Take a written test", "Give a presentation", "Meet the company president", "Use the accounting program"], [NI, AS, AS],
     "Candidates will also complete a 20-minute written test", ["ไม่มีการพูดถึง", "สัมภาษณ์กับผู้จัดการทีม Dana Lee", "ไม่มีการพูดถึง"], (3,), "X1"),
   Q("vocabulary_in_context", 5, "In the e-mail, the word \"available\" in paragraph 2, line 1, is closest in meaning to", ["free", "useful", "present", "ready"], [ME, ME, ME],
     "available for an interview = ว่าง (free)", ["useful = มีประโยชน์", "present = อยู่ ณ ที่นั้น ไม่เข้ากับ any day", "ready = พร้อม ใกล้แต่ไม่ใช่ความหมายของวันว่าง"], (2,), "X1")]},
]
L21M = [
 {"kind": "double", "domain": "shipping_logistics", "passages": [
  ("invoice", "Order Confirmation: Brightwell Office Supply | Order #88412 | Date: October 3",
   "Customer: Rosa Lim, Harper & Lane Architects\n\nItem | Qty | Price\nA4 printer paper (box) | 10 | $280.00\nBlack ink cartridge | 6 | $150.00\nDesk lamp, model DL-2 | 4 | $120.00\nWhiteboard markers (pack) | 5 | $25.00\nTotal: $575.00\n\nStandard delivery (free): 3-5 business days. Damaged items must be reported within 7 days of delivery for a full refund or replacement."),
  ("email", "To: support@brightwell.com | From: Rosa Lim | Date: October 9 | Subject: Order #88412",
   "Hello,\n\nOur order arrived yesterday, and everything was there except one item. Instead of desk lamps, we received four table fans. Since it is autumn, we have no use for them. Could you please send the correct items and arrange for the fans to be picked up?\n\nAlso, one of the ink cartridges was leaking when we opened the box. I would like a replacement for it rather than a refund.\n\nThank you,\nRosa Lim")],
  "qs": [
   Q("main_idea_purpose", 4, "Why did Ms. Lim write the e-mail?", ["To report problems with an order", "To place a new order", "To cancel an order", "To complain about a late delivery"], [AS, NI, NI],
     "ได้ของผิด และหมึกรั่ว = แจ้งปัญหาของคำสั่งซื้อ", ["ขอของที่ถูกต้อง ไม่ใช่สั่งใหม่", "ไม่มีการยกเลิก", "ไม่ได้บ่นเรื่องส่งช้า"], (2,), "X1"),
   Q("cross_reference", 5, "How much did the item that was not delivered cost?", ["$120", "$150", "$575", "$25"], [MN, MN, MN],
     "อีเมล: ไม่ได้โคมไฟ / ใบสั่ง: โคมไฟ $120", ["ราคาหมึก", "ยอดรวม", "ราคาปากกา"], (1, 2), "X2"),
   Q("cross_reference", 6, "Why will Ms. Lim most likely receive a replacement cartridge?", ["She reported the damage within the time limit.", "She paid an extra fee.", "She returned all the cartridges.", "She ordered more than five cartridges."], [NI, NI, AS],
     "ของมาถึง 8 ต.ค. แจ้งวันที่ 9 ต.ค. อยู่ในกำหนด 7 วัน", ["ไม่มีการพูดถึง", "เปลี่ยนแค่ตลับเดียว", "จำนวนไม่ใช่เงื่อนไข"], (1, 2), "X2"),
   Q("detail", 4, "What does Ms. Lim want the company to do with the fans?", ["Collect them", "Send more of them", "Refund them", "Repair them"], [CO, AS, NI],
     "arrange for the fans to be picked up", ["เธอไม่ต้องการพัดลม", "คืนเงินเป็นเรื่องตลับหมึก (และเธอไม่เอา)", "ไม่มีการพูดถึง"], (2,), "X1"),
   Q("vocabulary_in_context", 5, "In the e-mail, the word \"arrange\" in paragraph 1, line 4, is closest in meaning to", ["organize", "decorate", "agree", "list"], [ME, ME, ME],
     "arrange for something = จัดการให้เกิด (organize)", ["arrange flowers = จัดตกแต่ง ไม่ใช่ความหมายนี้", "ความหมายไม่ตรง", "ความหมายไม่ตรง"], (2,), "X1")]},
 {"kind": "triple", "domain": "entertainment_community", "passages": [
  ("web_page", "Maple Valley Food Festival: Saturday, July 19",
   "Main Stage schedule:\n11:00 A.M. | Cooking demo: Summer Salads | Chef Lena Ortiz\n1:00 P.M. | Baking contest judging\n3:00 P.M. | Cooking demo: Grilling Fish | Chef Sam Burke\n5:00 P.M. | Live music: The Riverside Band\n\nEntry is free. Food tickets cost $1 each and can be bought at the information tent. Volunteers receive a free festival T-shirt and 10 food tickets."),
  ("email", "To: volunteers@mvfoodfest.org | From: Jenna Cole | Date: July 2 | Subject: Volunteering",
   "Hello,\n\nI'd like to volunteer at this year's festival. I can help from 10:00 A.M. until 2:00 P.M., but I have to leave after that to pick up my son. I worked at the information tent last year, so I'm familiar with selling food tickets.\n\nI'm also a big fan of Chef Ortiz and would love to help with her demonstration if possible.\n\nJenna Cole"),
  ("email", "To: Jenna Cole | From: Victor Hale, Volunteer Coordinator | Date: July 5 | Subject: RE: Volunteering",
   "Dear Ms. Cole,\n\nThank you for offering to help again. Because of your experience, I'd like you to work at the information tent from 10:00 A.M. to noon. After that, you can assist Chef Ortiz's team as they pack up their equipment. Unfortunately, her demonstration will already be over by then.\n\nPlease come to the volunteer check-in table at 9:45 A.M. to collect your T-shirt and food tickets.\n\nVictor Hale")],
  "qs": [
   Q("detail", 4, "What is indicated about the festival?", ["Visitors do not pay to enter.", "All food is free.", "It lasts two days.", "It is held indoors."], [CO, NI, NI],
     "Entry is free", ["อาหารต้องใช้ตั๋วราคา $1", "จัดวันเสาร์วันเดียว", "ไม่มีการพูดถึง"], (1,), "X1"),
   Q("cross_reference", 5, "Which event is Ms. Cole most interested in?", ["The 11:00 A.M. cooking demonstration", "The 1:00 P.M. baking contest", "The 3:00 P.M. cooking demonstration", "The 5:00 P.M. concert"], [NI, MN, NI],
     "อีเมล: ชอบ Chef Ortiz / ตาราง: Chef Ortiz สาธิต 11 โมง", ["ไม่มีการพูดถึง", "เป็นการสาธิตของ Chef Burke", "เธอกลับก่อน 2 โมง"], (1, 2), "X2"),
   Q("cross_reference", 5, "Why most likely did Mr. Hale assign Ms. Cole to the information tent?", ["She did the same job before.", "She asked to sell T-shirts.", "She knows Chef Ortiz personally.", "The tent is near the main stage."], [NI, AS, NI],
     "อีเมล 1: เคยทำที่เต็นท์ข้อมูลปีที่แล้ว / อีเมล 2: Because of your experience", ["ไม่มีการพูดถึง", "เธอเป็นแฟน ไม่ได้รู้จักส่วนตัว", "ไม่มีการพูดถึง"], (2, 3), "X2"),
   Q("inference", 6, "What is suggested about Ms. Cole's request to help Chef Ortiz?", ["It can only be partly met.", "It has been fully accepted.", "It was rejected because of her schedule.", "It means she will cook on stage."], [CO, CO, NI],
     "ช่วยเก็บของได้ แต่ช่วยตอนสาธิตไม่ได้ เพราะสาธิตจบก่อนแล้ว", ["ไม่ได้ช่วยตอนสาธิต", "ยังได้ช่วยทีมเชฟ", "ไม่มีการพูดถึง"], (2, 3), "X2"),
   Q("cross_reference", 5, "How many food tickets will Ms. Cole receive at 9:45 A.M.?", ["10", "1", "5", "19"], [MN, NI, NI],
     "อีเมล 2: มารับตั๋วอาหาร 9:45 / เว็บ: อาสาสมัครได้ 10 ใบ", ["ราคาตั๋วคือ $1", "ไม่มีการพูดถึง", "19 คือวันที่จัดงาน"], (1, 3), "X2")]},
]

PM = "practice: untimed; read the passage(s), answer the questions, then check"
part7("L19", "practice", "FND-L19-P", PM, L19P, "BCADDABCACDBAD")
part7("L19", "minitest", "FND-L19-M", "timed: 10 items, 10 min 0 s total (about 1 min per item, real Part 7 pace); pass 7/10", L19M, "CABDBDACAB")
part7("L20", "practice", "FND-L20-P", PM, L20P, "BDACADBCAABD")
part7("L20", "minitest", "FND-L20-M", "timed: 10 items, 10 min 0 s total (about 1 min per item, real Part 7 pace); pass 7/10", L20M, "CBDABCDACB")
part7("L21", "practice", "FND-L21-P", PM, L21P, "ACBDBDACBA")
part7("L21", "minitest", "FND-L21-M", "timed: 10 items, 11 min 0 s total (multi-passage sets need a little more time); pass 7/10", L21M, "BDACDCABDA")
print("ok")
