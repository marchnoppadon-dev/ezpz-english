"""Booster Full Mock, Reading: P5-004 (30), P6-003 (16), P7-003 (54)."""
from bmock_common import key_plan, place, base, save, CREATED, NOTE

G, WF, M, C, NS, CT, MN, TB, TN = "grammar", "word_form", "meaning", "collocation", "not_in_stimulus", "contradiction", "mentioned_not_answer", "too_broad", "too_narrow"
ABCD = "ABCD"

# ---------------------------------------------------------------- Part 5
# (qtype, level, domain, stem, [key, d1, d2, d3], [dt1, dt2, dt3], rationale, [n1, n2, n3])
P5 = [
    ("word_form", 3, "hr_recruiting", "Applicants who are ______ in the marketing position should send a cover letter to the HR department.",
     ["interested", "interesting", "interest", "interestingly"], [WF, WF, WF], "คนเป็นผู้รู้สึก → interested in", ["-ing ใช้กับสิ่งที่ทำให้รู้สึก", "คำนาม/กริยา", "กริยาวิเศษณ์"]),
    ("tense_voice_agreement", 4, "travel_hotels", "The hotel ______ its rooftop restaurant until the renovation work is complete.",
     ["has closed", "closing", "to close", "have closed"], [G, G, G], "ประธานเอกพจน์ + ปิดไปแล้วและยังปิดอยู่ → has closed", ["ไม่ใช่กริยาแท้", "ไม่ใช่กริยาแท้", "have ใช้กับพหูพจน์"]),
    ("preposition", 3, "finance_budget", "The finance team will review all expense reports ______ the end of the month.",
     ["by", "since", "among", "along"], [G, M, M], "by + เวลา = ภายใน/ไม่เกิน", ["since ใช้กับ present perfect", "among = ท่ามกลาง (3 สิ่งขึ้นไป)", "along = ตามแนว"]),
    ("word_form", 4, "technology_it", "The new software allows staff to complete routine tasks more ______.",
     ["efficiently", "efficient", "efficiency", "efficiencies"], [WF, WF, WF], "ขยายกริยา complete → adverb", ["คุณศัพท์", "คำนาม", "คำนามพหูพจน์"]),
    ("vocabulary_collocation", 4, "customer_service", "Customers can ______ a refund within thirty days of purchase if the item has not been used.",
     ["request", "deliver", "respond", "explain"], [M, G, M], "request a refund = ขอเงินคืน", ["deliver = ส่งของ", "respond ต้องมี to", "explain = อธิบาย"]),
    ("conjunction_connector", 4, "office_meetings", "______ the meeting ran late, several participants missed their train home.",
     ["Because", "Despite", "Unless", "Whereas"], [G, M, M], "เหตุ (ประชุมเลิกช้า) → ผล (ตกรถไฟ)", ["ตามด้วยคำนาม ไม่ใช่ประโยค", "เงื่อนไข ไม่เข้าความหมาย", "เปรียบเทียบตรงข้าม"]),
    ("pronoun_determiner", 4, "purchasing_orders", "Ms. Tan asked the suppliers to send ______ updated price lists before Thursday.",
     ["their", "them", "theirs", "themselves"], [G, G, G], "หน้าคำนาม → คำแสดงความเป็นเจ้าของ their", ["กรรม", "ใช้แทนคำนาม", "สรรพนามสะท้อน"]),
    ("word_form", 5, "manufacturing", "Production at the Rayong plant increased ______ after the new assembly line was installed.",
     ["significantly", "significant", "significance", "signify"], [WF, WF, WF], "ขยายกริยา increased → adverb", ["คุณศัพท์", "คำนาม", "กริยา"]),
    ("tense_voice_agreement", 5, "marketing_sales", "By the time the campaign ends next month, the company ______ more than 10,000 free samples.",
     ["will have distributed", "distributes", "has distributed", "distributed"], [G, G, G], "By the time + อนาคต → will have + V3", ["ปัจจุบัน", "นับถึงปัจจุบัน", "อดีต"]),
    ("vocabulary_collocation", 5, "health_clinic", "Patients are asked to arrive fifteen minutes early to ______ any necessary forms.",
     ["complete", "compete", "compose", "comply"], [M, M, G], "complete a form = กรอกแบบฟอร์ม", ["แข่งขัน", "แต่ง (เพลง/จดหมาย)", "comply ต้องมี with"]),
    ("word_form", 5, "housing_property", "The apartment complex offers ______ views of the river from every balcony.",
     ["impressive", "impress", "impression", "impressively"], [WF, WF, WF], "หน้าคำนาม views → คุณศัพท์", ["กริยา", "คำนาม", "กริยาวิเศษณ์"]),
    ("preposition", 5, "entertainment_community", "Tickets for the outdoor concert are available ______ the community center's front desk.",
     ["at", "over", "into", "upon"], [G, G, G], "at + จุด/สถานที่เฉพาะ (front desk)", ["ไม่ใช้", "ใช้กับการเคลื่อนเข้า", "ไม่ใช้"]),
    ("conjunction_connector", 5, "shipping_logistics", "The shipment will be delayed ______ the customs documents are submitted today.",
     ["unless", "because", "so that", "although"], [M, M, M], "unless = ถ้าไม่ (ส่งเอกสารวันนี้ จึงจะไม่ล่าช้า)", ["ความหมายกลับกัน", "จุดประสงค์", "ขัดแย้ง"]),
    ("pronoun_determiner", 5, "office_facilities", "Employees who park in the visitor area will have ______ vehicles moved.",
     ["their", "they", "them", "theirs"], [G, G, G], "หน้าคำนาม vehicles → their", ["ประธาน", "กรรม", "ใช้แทนคำนาม"]),
    ("word_form", 5, "dining_catering", "The caterer's ______ to detail impressed everyone at the awards dinner.",
     ["attention", "attentive", "attentively", "attend"], [WF, WF, WF], "หลัง 's + ประธานของประโยค → คำนาม (attention to detail)", ["คุณศัพท์", "กริยาวิเศษณ์", "กริยา"]),
    ("tense_voice_agreement", 6, "hr_recruiting", "Ms. Rossi ______ for the company for twelve years when she was promoted to director.",
     ["had worked", "has worked", "works", "will work"], [G, G, G], "ก่อนเหตุการณ์ในอดีต (was promoted) → had + V3", ["นับถึงปัจจุบัน", "ปัจจุบัน", "อนาคต"]),
    ("vocabulary_collocation", 6, "finance_budget", "The board has ______ a budget increase for the research division next year.",
     ["approved", "appeared", "applied", "approached"], [M, M, M], "approve a budget = อนุมัติงบ", ["ปรากฏ (ไม่มีกรรม)", "สมัคร/ใช้ ต้องมี for/to", "เข้าใกล้"]),
    ("conjunction_connector", 6, "travel_hotels", "Guests may cancel their reservations without charge ______ they do so at least 48 hours before arrival.",
     ["provided that", "even though", "so that", "in case of"], [M, M, G], "provided that = โดยมีเงื่อนไขว่า", ["ขัดแย้ง", "จุดประสงค์", "ตามด้วยคำนาม"]),
    ("word_form", 6, "technology_it", "The IT department recommends that all passwords be changed ______.",
     ["periodically", "periodic", "period", "periodical"], [WF, WF, WF], "ขยายกริยา be changed → adverb", ["คุณศัพท์", "คำนาม", "คุณศัพท์/วารสาร"]),
    ("preposition", 6, "marketing_sales", "Sales of the new energy drink rose sharply ______ the summer months.",
     ["during", "while", "among", "between"], [G, G, M], "during + ช่วงเวลา (คำนาม)", ["while ตามด้วยประโยค", "ท่ามกลาง", "ต้องมี and"]),
    ("word_form", 7, "manufacturing", "Only ______ technicians are allowed to operate the cutting machines.",
     ["certified", "certify", "certification", "certifying"], [WF, WF, WF], "หน้าคำนาม technicians → คุณศัพท์ (V3 = ได้รับการรับรอง)", ["กริยา", "คำนาม", "V-ing = ผู้รับรอง"]),
    ("tense_voice_agreement", 7, "office_meetings", "The quarterly results ______ to shareholders at next Monday's meeting.",
     ["will be presented", "will present", "are presenting", "presented"], [G, G, G], "ผลประกอบการถูกนำเสนอ (passive) ในอนาคต", ["active: ผลนำเสนอเองไม่ได้", "active", "อดีต/active"]),
    ("vocabulary_collocation", 7, "customer_service", "The manager offered a sincere apology and a discount to ______ the customer for the inconvenience.",
     ["compensate", "compete", "comprise", "compile"], [M, M, M], "compensate someone for = ชดเชย", ["แข่งขัน", "ประกอบด้วย", "รวบรวม"]),
    ("pronoun_determiner", 7, "purchasing_orders", "Neither of the two suppliers could deliver the parts on time, so we are looking for ______ else.",
     ["someone", "no one", "each other", "whoever"], [M, G, G], "someone else = เจ้าอื่น", ["ขัดกับ looking for", "ใช้กับการกระทำต่อกัน", "ต้องตามด้วยประโยค"]),
    ("word_form", 7, "health_clinic", "The clinic has become increasingly ______ among young professionals.",
     ["popular", "popularity", "popularly", "popularize"], [WF, WF, WF], "become + คุณศัพท์", ["คำนาม", "กริยาวิเศษณ์", "กริยา"]),
    ("conjunction_connector", 7, "entertainment_community", "______ the weather forecast, the organizers decided to move the festival indoors.",
     ["Given", "Although", "Unless", "So that"], [G, G, G], "Given + คำนาม = เมื่อพิจารณาจาก", ["ต้องตามด้วยประโยค", "ต้องตามด้วยประโยค", "ต้องตามด้วยประโยค"]),
    ("preposition", 8, "finance_budget", "Expenses ______ 5,000 dollars must be approved by a department head.",
     ["in excess of", "on behalf of", "in spite of", "by means of"], [M, M, M], "in excess of = เกิน", ["ในนามของ", "แม้ว่า", "โดยวิธี"]),
    ("tense_voice_agreement", 8, "housing_property", "If the landlord ______ the repairs earlier, the tenants would not have complained.",
     ["had made", "made", "has made", "would make"], [G, G, G], "if แบบที่ 3 (would not have) → had + V3", ["if แบบที่ 2", "ไม่ใช้ใน if", "ไม่ใช้ would ใน if"]),
    ("word_form", 8, "shipping_logistics", "The new tracking system has made deliveries far more ______ than before.",
     ["reliable", "reliably", "reliability", "rely"], [WF, WF, WF], "make + กรรม + คุณศัพท์", ["กริยาวิเศษณ์", "คำนาม", "กริยา"]),
    ("vocabulary_collocation", 8, "dining_catering", "The restaurant ______ its menu every season to feature local ingredients.",
     ["revises", "reverses", "resumes", "retains"], [M, M, M], "revise a menu = ปรับเมนู", ["กลับด้าน", "เริ่มใหม่", "เก็บไว้ (ขัดกับ every season)"]),
]

# ---------------------------------------------------------------- Part 6
# (text_type, domain, heading, body, [(blank, qtype, level, [key, d1, d2, d3], [dts], rat, [notes])])
P6 = [
    ("email", "customer_service", "To: All Brightline customers\nFrom: Brightline Internet\nSubject: Scheduled maintenance",
     "Dear Customer,\n\nWe are writing to let you know that Brightline Internet will carry out scheduled maintenance on Saturday, March 14, from 1:00 A.M. to 5:00 A.M. The work will allow us to increase speeds in your area by up to 30 percent. During this time, your internet service may be [1]. We have chosen these hours because very few customers are online overnight.\n\n[2] If you experience problems after 5:00 A.M., please restart your router. This simple step usually [3] the connection within a few minutes.\n\nWe apologize for any inconvenience and thank you for your [4].\n\nBrightline Customer Care",
     [(1, "word_form", 4, ["interrupted", "interruption", "interrupting", "interrupts"], [WF, WF, WF], "may be + V3 (passive) = อาจถูกขัดจังหวะ", ["คำนาม", "V-ing ไม่เข้ากับ may be ในความหมายนี้", "กริยาเติม s"]),
      (2, "sentence_insertion", 5, ["You do not need to take any action before the work begins.", "Our new office will open downtown next month.", "Please pay your bill by the end of the week.", "Thank you for applying for a position with us."], [M, NS, NS],
       "ประโยคเชื่อมกับย่อหน้าที่บอกสิ่งที่ลูกค้าต้องทำ (หลังงานเสร็จค่อยรีสตาร์ต)", ["ไม่เกี่ยวกับการปรับปรุงระบบ", "ไม่เกี่ยวกับการปรับปรุงระบบ", "ไม่เกี่ยวกับลูกค้าอินเทอร์เน็ต"]),
      (3, "tense_voice_agreement", 5, ["restores", "restored", "will be restored", "restoring"], [G, G, G], "usually + ประธานเอกพจน์ → present simple", ["อดีต", "passive แต่มีกรรม the connection", "ไม่ใช่กริยาแท้"]),
      (4, "vocabulary_collocation", 4, ["patience", "payment", "preference", "presence"], [M, M, M], "thank you for your patience = ขอบคุณที่อดทนรอ", ["ไม่เข้ากับการขอโทษ", "ไม่เข้าบริบท", "ไม่เข้าบริบท"])]),
    ("notice", "office_facilities", "NOTICE TO ALL STAFF",
     "Starting Monday, May 4, the parking garage on Elm Street will be closed for resurfacing. The work is expected to take about three weeks. [1] this period, employees may park in the public lot on Cedar Avenue at no charge. Simply show your staff ID card [2] you leave the lot.\n\nPlease note that spaces in the Cedar Avenue lot are limited. [3] We therefore encourage staff to share rides or use public transportation whenever possible.\n\nWe will send another notice when the garage [4]. Thank you for your cooperation.\n\nFacilities Management",
     [(1, "preposition", 5, ["During", "While", "Since", "Among"], [G, G, M], "During + ช่วงเวลา (คำนาม)", ["While ตามด้วยประโยค", "Since ใช้กับจุดเริ่มต้น", "ท่ามกลาง"]),
      (2, "conjunction_connector", 5, ["when", "unless", "so that", "even though"], [M, M, M], "แสดงบัตรตอน (when) ออกจากลาน", ["เงื่อนไขกลับกัน", "จุดประสงค์", "ขัดแย้ง"]),
      (3, "sentence_insertion", 6, ["They are usually full by 8:30 A.M. on weekdays.", "The garage was built more than twenty years ago.", "Staff ID cards can be replaced at the security office.", "The cafeteria will also extend its opening hours."], [NS, M, NS],
       "ขยายประโยค spaces are limited และเชื่อมกับ therefore ที่ตามมา", ["ไม่เชื่อมกับที่จอดจำกัด", "ไม่เชื่อมกับ therefore", "ไม่เกี่ยว"]),
      (4, "tense_voice_agreement", 6, ["reopens", "reopened", "reopening", "had reopened"], [G, G, G], "when + อนาคต → present simple", ["อดีต", "ไม่ใช่กริยาแท้", "ผิดกาล"])]),
    ("article", "marketing_sales", "Greenleaf Foods Launches Plant-Based Line",
     "BANGKOK — Greenleaf Foods announced on Tuesday that it will launch a new line of plant-based ready meals next month. The products, which include curries and noodle dishes, will be sold in more than 400 supermarkets nationwide.\n\nAccording to the company, demand for meat-free meals has grown [1] over the past three years, especially among customers under 35. [2] \"Our research showed that people want healthy food that is also quick to prepare,\" said marketing director Pim Chaiyaporn.\n\nGreenleaf plans to support the launch with an online advertising campaign and free tastings in stores. If the line is successful, the company [3] to export the meals to neighboring countries. Ms. Chaiyaporn added that all packaging will be fully [4].",
     [(1, "word_form", 6, ["steadily", "steady", "steadiness", "steadied"], [WF, WF, WF], "ขยายกริยา has grown → adverb", ["คุณศัพท์", "คำนาม", "V2/V3"]),
      (2, "sentence_insertion", 7, ["Sales of such products rose by 40 percent last year alone.", "The company was founded by two brothers in 1998.", "Supermarket parking will be free during the holidays.", "Many customers prefer to eat meat at every meal."], [NS, NS, CT],
       "สนับสนุนประโยคก่อนหน้าว่าความต้องการเพิ่มขึ้น", ["ไม่เกี่ยวกับความต้องการ", "ไม่เกี่ยว", "ขัดกับแนวโน้มที่กล่าว"]),
      (3, "tense_voice_agreement", 7, ["intends", "intended", "intending", "had intended"], [G, G, G], "If + present → ประโยคหลักปัจจุบัน/อนาคต: intends", ["อดีต", "ไม่ใช่กริยาแท้", "ผิดกาล"]),
      (4, "vocabulary_collocation", 6, ["recyclable", "reliable", "reachable", "readable"], [M, M, M], "packaging + recyclable = รีไซเคิลได้", ["เชื่อถือได้", "เข้าถึงได้", "อ่านได้"])]),
    ("memo", "hr_recruiting", "MEMO\nTo: Department Managers\nFrom: Daniel Wu, Human Resources\nRe: Summer internship program",
     "This year, our summer internship program will run from June 15 to August 21. We have received over 300 applications, and we plan to offer twelve positions. [1] managers who would like to host an intern should complete the attached request form by May 1.\n\nEach intern will work on a real project and will be supervised by a member of your team. [2] The supervisor will also be responsible for completing a short evaluation at the end of the program.\n\nInterns will receive a monthly allowance, which will be paid by HR rather than from [3] department budgets. If you have questions about the program, please contact me [4] extension 2214.",
     [(1, "pronoun_determiner", 6, ["Any", "Every", "Much", "Another"], [G, G, G], "Any + นามพหูพจน์ (managers)", ["Every ตามด้วยเอกพจน์", "Much ใช้กับนามนับไม่ได้", "Another ตามด้วยเอกพจน์"]),
      (2, "sentence_insertion", 7, ["We ask supervisors to meet with their intern at least once a week.", "Applications for next year's program are now closed.", "The cafeteria offers a discount for all interns.", "Most of our managers joined the company last year."], [NS, NS, NS],
       "ต่อจาก supervised by และนำไปสู่ The supervisor will also...", ["ไม่เกี่ยวกับผู้ดูแล", "ไม่เกี่ยวกับผู้ดูแล", "ไม่เกี่ยว"]),
      (3, "word_form", 7, ["individual", "individually", "individuality", "individuals"], [WF, WF, WF], "หน้าคำนาม department budgets → คุณศัพท์", ["กริยาวิเศษณ์", "คำนาม", "คำนามพหูพจน์"]),
      (4, "preposition", 6, ["at", "in", "for", "to"], [G, G, G], "contact me at + เบอร์/extension", ["ไม่ใช้", "ไม่ใช้", "ไม่ใช้"])]),
]

# ---------------------------------------------------------------- Part 7
# set: (kind, domain, [(ptype, title, body)], [(qtype, level, question, needs, [key, d1, d2, d3], [dts], rat, [notes], keep_index_or_None)])
SP = ["[1]", "[2]", "[3]", "[4]"]
P7 = [
    ("single", "office_meetings", [("text_message_chain", "Text messages",
        "Kenji Mori [9:12 A.M.]\nHi Lisa, the projector in Meeting Room 4 isn't turning on, and the client arrives at ten.\n\nLisa Grant [9:14 A.M.]\nDid you check the power switch on the wall? Someone always turns it off.\n\nKenji Mori [9:15 A.M.]\nYes, it's on. I think the bulb has gone.\n\nLisa Grant [9:16 A.M.]\nRoom 6 is free all morning. I'll ask reception to change your booking.\n\nKenji Mori [9:17 A.M.]\nThat works. I'll move my laptop and the handouts now.")], [
        ("main_idea_purpose", 4, "Why does Mr. Mori contact Ms. Grant?", [1], ["A projector is not working.", "A client has canceled a meeting.", "He cannot find the handouts.", "He needs a new laptop."], [NS, NS, MN],
         "ข้อความแรก: the projector ... isn't turning on", ["ลูกค้ายังมา", "เขามีเอกสารแล้ว", "laptop ถูกพูดถึงแต่ไม่ใช่ปัญหา"], None),
        ("writer_intent", 5, "At 9:16 A.M., what does Ms. Grant most likely mean when she writes, \"Room 6 is free all morning\"?", [1],
         ["Mr. Mori can use a different room.", "The meeting should be postponed.", "Room 6 needs to be cleaned.", "She will join the meeting."], [M, M, M],
         "เสนอห้องอื่นแทน และจะเปลี่ยนการจองให้", ["ไม่ได้เสนอเลื่อน", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None)]),
    ("single", "travel_hotels", [("notice", "Harbor View Hotel – Guest Notice",
        "From November 3 to November 10, the hotel's indoor swimming pool will be closed for scheduled maintenance. During this time, guests may use the pool at our sister property, the Seaside Grand Hotel, free of charge. A shuttle bus will leave from our main entrance every hour between 7:00 A.M. and 7:00 P.M. Please show your room key to the shuttle driver. The fitness center on the second floor will remain open as usual. We apologize for any inconvenience.")], [
        ("detail", 4, "What will happen from November 3 to November 10?", [1], ["The swimming pool will be unavailable.", "The fitness center will close early.", "A shuttle service will be canceled.", "Room prices will increase."], [CT, CT, NS],
         "the indoor swimming pool will be closed", ["ฟิตเนสเปิดตามปกติ", "มีรถรับส่งเพิ่ม", "ไม่ได้กล่าวถึง"], None),
        ("detail", 4, "What must guests do to use the shuttle bus?", [1], ["Show their room key", "Book a seat in advance", "Pay a small fee", "Call the front desk"], [NS, CT, NS],
         "Please show your room key to the shuttle driver", ["ไม่ได้กล่าวถึง", "ฟรี", "ไม่ได้กล่าวถึง"], None)]),
    ("single", "housing_property", [("advertisement", "Apartment for Rent – Riverside District",
        "Bright two-bedroom apartment on the 12th floor of Riverside Tower, available from January 1. Features include a fully equipped kitchen, a large balcony with river views, and a washing machine. Building facilities include a gym, a rooftop garden, and 24-hour security. The apartment is a five-minute walk from Riverside Station. Rent is $1,200 per month, including water and internet; electricity is extra. Minimum lease: 12 months. To arrange a viewing, call Somchai at 081-555-2390 between 9 A.M. and 6 P.M.")], [
        ("not_true", 5, "What is NOT mentioned as a feature of the apartment or building?", [1], ["A swimming pool", "A balcony", "A gym", "A washing machine"], [MN, MN, MN],
         "ไม่มีสระว่ายน้ำในโฆษณา", ["มีระเบียง", "มียิม", "มีเครื่องซักผ้า"], None),
        ("inference", 5, "Who would most likely be interested in this apartment?", [1],
         ["Someone who wants to rent for at least a year", "A visitor staying for one month", "A family looking for a house with a yard", "A buyer who wants to purchase property"], [CT, CT, M],
         "Minimum lease: 12 months", ["สัญญาขั้นต่ำ 12 เดือน", "เป็นอพาร์ตเมนต์ ไม่ใช่บ้าน", "เป็นการเช่า ไม่ใช่ขาย"], None)]),
    ("single", "purchasing_orders", [("email", "To: orders@deltapaper.com | From: Helen Park, Sunrise Printing | Subject: Order #4471",
        "Dear Delta Paper team,\n\nThank you for the quick delivery of our order #4471 on Monday. [1] Unfortunately, when we opened the boxes, we found that we had received A3 paper instead of the A4 paper we ordered. [2]\n\nSince we have a large printing job due on Friday, we need the correct paper by Thursday at the latest. [3] Could you arrange an exchange and let me know when the driver will come? We will keep the A3 paper in our warehouse until then.\n\n[4] Thank you for your help.\n\nBest regards,\nHelen Park\nPurchasing Manager, Sunrise Printing")], [
        ("main_idea_purpose", 5, "Why did Ms. Park write the e-mail?", [1], ["To report that the wrong product was delivered", "To place an order for A3 paper", "To complain about a late delivery", "To cancel a printing job"], [CT, CT, NS],
         "ได้กระดาษ A3 แทน A4 ที่สั่ง", ["เธอสั่ง A4", "ส่งเร็ว (quick delivery)", "ไม่ได้ยกเลิก"], None),
        ("detail", 5, "By when does Sunrise Printing need the correct paper?", [1], ["Thursday", "Monday", "Friday", "Wednesday"], [MN, MN, NS],
         "by Thursday at the latest", ["วันส่งของ", "วันส่งงานพิมพ์", "ไม่ได้กล่าวถึง"], None),
        ("sentence_position", 6, "In which of the positions marked [1], [2], [3], and [4] does the following sentence best belong?\n\"The order number and quantity on the packing slip were correct, however.\"", [1],
         SP, [M, M, M], "however แสดงความขัดกับประโยคก่อน (ได้กระดาษผิด) จึงอยู่ที่ [2]", ["ยังไม่ได้พูดถึงปัญหา", "อยู่ในย่อหน้าขอให้เปลี่ยน", "เป็นคำปิดท้าย"], 1)]),
    ("single", "customer_service", [("online_chat", "Online chat",
        "Agent (Mia) [2:03 P.M.]: Hello, and welcome to SkyMart support. How can I help you today?\nArun Patel [2:04 P.M.]: Hi. I ordered a coffee machine last week, but the tracking page hasn't changed for four days.\nAgent (Mia) [2:05 P.M.]: I'm sorry about that. Could you give me your order number?\nArun Patel [2:05 P.M.]: It's SM-88213.\nAgent (Mia) [2:07 P.M.]: Thank you. It looks like the package was sent to our old warehouse by mistake. I've arranged for it to be sent out again today by express delivery, at no extra cost.\nArun Patel [2:08 P.M.]: That's a relief. When should it arrive?\nAgent (Mia) [2:08 P.M.]: You should have it by Friday. I've also added a 10 percent discount code to your account for your next order.\nArun Patel [2:09 P.M.]: I appreciate that. Thanks!")], [
        ("detail", 5, "What problem does Mr. Patel report?", [1], ["His order tracking has not been updated.", "His coffee machine is broken.", "He was charged twice.", "He received the wrong item."], [NS, NS, NS],
         "the tracking page hasn't changed for four days", ["ยังไม่ได้รับสินค้า", "ไม่ได้กล่าวถึง", "ยังไม่ได้รับสินค้า"], None),
        ("inference", 6, "Why most likely does the agent give Mr. Patel a discount code?", [1],
         ["To make up for the delay", "Because it is his first order", "Because he paid for express delivery", "To thank him for a product review"], [NS, CT, NS],
         "ให้หลังจากยอมรับความผิดพลาด = ชดเชยความล่าช้า", ["ไม่ได้กล่าวถึง", "จัดส่งด่วนให้ฟรี", "ไม่ได้กล่าวถึง"], None),
        ("writer_intent", 6, "At 2:08 P.M., what does Mr. Patel mean when he writes, \"That's a relief\"?", [1],
         ["He is glad the problem is being solved.", "He wants to cancel his order.", "He is worried about the cost.", "He has already received the package."], [CT, CT, CT],
         "โล่งใจที่จะส่งใหม่แบบด่วนโดยไม่เสียเงิน", ["ตรงข้าม", "ฟรี ไม่มีค่าใช้จ่าย", "ยังไม่ได้รับ"], None)]),
    ("single", "technology_it", [("article", "Clearwater Bank Moves to Cloud Storage",
        "Clearwater Bank has completed the transfer of its customer records to a cloud-based system, the bank announced on Monday. [1] The project, which took eighteen months, involved moving data from more than 200 branches.\n\nAccording to chief technology officer Rina Takeda, the new system will allow staff to access customer information more quickly and will cut storage costs by about 30 percent. [2] \"Our customers will notice shorter waiting times at the counter,\" she said.\n\nSome customers have expressed concern about data security. [3] The bank says that all information is encrypted and that the system is monitored around the clock. [4]")], [
        ("main_idea_purpose", 5, "What is the article mainly about?", [1], ["A bank's new data storage system", "The opening of new bank branches", "A rise in customer waiting times", "A change in the bank's management"], [MN, CT, NS],
         "ทั้งบทพูดถึงการย้ายข้อมูลไประบบคลาวด์", ["200 สาขามีอยู่แล้ว", "ตรงข้าม รอนานน้อยลง", "ไม่ได้กล่าวถึง"], None),
        ("vocabulary_in_context", 6, "The word \"cut\" in paragraph 2, line 2, is closest in meaning to", [1], ["reduce", "divide", "remove", "interrupt"], [M, M, M],
         "cut costs = ลดค่าใช้จ่าย", ["แบ่ง", "เอาออก", "ขัดจังหวะ"], None),
        ("sentence_position", 7, "In which of the positions marked [1], [2], [3], and [4] does the following sentence best belong?\n\"It also plans to hold information sessions for customers at several branches next month.\"", [1],
         SP, [M, M, M], "also + ต่อจากการตอบเรื่องความปลอดภัย จึงอยู่ท้ายสุด [4]", ["ยังไม่มีเรื่องที่ต้องชี้แจงลูกค้า", "อยู่ระหว่างคำพูดของ CTO", "ต้องตามหลังคำตอบของธนาคาร"], 3)]),
    ("single", "finance_budget", [("form", "Expense Reimbursement Form – Atlas Consulting",
        "Employee: Narin Suksawat\nDepartment: Sales\nTrip: Client meetings in Singapore, October 14–16\n\nExpenses:\nFlight (economy, round trip): $420\nHotel (2 nights): $310\nTaxis: $65\nClient dinner (4 people): $280\n\nTotal claimed: $1,075\n\nNotes: Receipts for all items are attached except taxis; the taxi receipts were lost. Under company policy, meal expenses over $250 require approval from a department head.\nApproved by: ____________")], [
        ("detail", 5, "What was the purpose of Mr. Suksawat's trip?", [1], ["To meet clients", "To attend a training course", "To visit a branch office", "To speak at a conference"], [NS, NS, NS],
         "Trip: Client meetings in Singapore", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("detail", 5, "Which expense does NOT have a receipt?", [1], ["Taxis", "Flight", "Hotel", "Client dinner"], [CT, CT, CT],
         "except taxis; the taxi receipts were lost", ["มีใบเสร็จ", "มีใบเสร็จ", "มีใบเสร็จ"], None),
        ("inference", 6, "What will most likely happen before the claim is paid?", [1],
         ["A department head must approve the dinner expense.", "The flight must be changed to business class.", "Mr. Suksawat must return to Singapore.", "The hotel must send a new bill."], [NS, NS, NS],
         "ค่าอาหาร $280 เกิน $250 จึงต้องให้หัวหน้าแผนกอนุมัติ", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None)]),
    ("single", "health_clinic", [("letter", "Green Valley Medical Center",
        "Dear Ms. Johnson,\n\nOur records show that you are due for your annual health check-up. Green Valley Medical Center now offers early-morning appointments from 7:00 A.M. on weekdays, so you can visit before work.\n\nPlease note that you should not eat or drink anything except water for eight hours before your appointment, as some blood tests require this. The check-up usually takes about 90 minutes.\n\nTo book, please use our online system or call us at 02-555-0142. If you have moved or changed insurance providers, please bring your new insurance card.\n\nSincerely,\nPatient Services Team")], [
        ("main_idea_purpose", 5, "What is the purpose of the letter?", [1], ["To remind a patient to book a check-up", "To announce the opening of a clinic", "To explain a change in insurance law", "To confirm a canceled appointment"], [NS, MN, NS],
         "you are due for your annual health check-up + วิธีจอง", ["ไม่ได้เปิดใหม่", "พูดถึงบัตรประกันแต่ไม่ใช่กฎหมาย", "ไม่ได้กล่าวถึง"], None),
        ("detail", 5, "What is Ms. Johnson asked to do before her appointment?", [1], ["Avoid eating for eight hours", "Arrive at exactly 7:00 A.M.", "Call her insurance provider", "Bring a list of medicines"], [MN, NS, NS],
         "should not eat or drink anything except water for eight hours", ["7:00 คือเวลาเปิดเร็วที่สุด", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("not_true", 6, "What is NOT mentioned in the letter?", [1], ["The cost of the check-up", "The length of the check-up", "Ways to book an appointment", "Early-morning appointment times"], [MN, MN, MN],
         "ไม่มีราคา", ["90 minutes", "online / phone", "from 7:00 A.M."], None)]),
    ("single", "manufacturing", [("article", "Lumina Electronics Opens Second Factory",
        "Lumina Electronics opened its second factory in Chonburi last week, doubling its production capacity. The plant will manufacture batteries for electric scooters, a market that has expanded rapidly in Southeast Asia. [1]\n\nThe factory employs 450 workers, most of whom were hired locally. [2] Lumina has also partnered with a nearby technical college to train new staff in battery assembly and safety. Chief executive Thanawat Rojana said the company chose the site because of its access to the port and its skilled workforce. [3]\n\nLumina expects the new plant to be fully operational by March. [4] The company's shares rose 6 percent after the announcement.")], [
        ("main_idea_purpose", 5, "What is the main topic of the article?", [1], ["The opening of a new production facility", "A new type of electric scooter", "Training programs at a local college", "A fall in Lumina's share price"], [MN, TN, CT],
         "Lumina opened its second factory", ["ผลิตแบตเตอรี่ ไม่ใช่สกูตเตอร์", "เป็นรายละเอียด", "หุ้นขึ้น"], None),
        ("detail", 6, "Why was the Chonburi site chosen?", [1], ["It is near a port and has skilled workers.", "Land there is cheaper than elsewhere.", "The government offered tax benefits.", "Lumina's first factory is in the same area."], [NS, NS, NS],
         "because of its access to the port and its skilled workforce", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("vocabulary_in_context", 6, "The word \"capacity\" in paragraph 1, line 2, is closest in meaning to", [1], ["ability to produce", "size of a room", "legal power", "job title"], [M, M, M],
         "production capacity = กำลังการผลิต", ["ความจุของห้อง", "อำนาจ", "ตำแหน่งงาน"], None),
        ("sentence_position", 7, "In which of the positions marked [1], [2], [3], and [4] does the following sentence best belong?\n\"Production at the site is expected to reach one million batteries a year.\"", [1],
         SP, [M, M, M], "ต่อจากประโยคที่บอกว่าโรงงานผลิตแบตเตอรี่ → [1]", ["อยู่ในย่อหน้าเรื่องพนักงาน", "อยู่หลังเหตุผลเลือกที่ตั้ง", "อยู่ก่อนเรื่องราคาหุ้น"], 0)]),
    ("single", "entertainment_community", [("web_page", "Northside Community Center – Spring Classes",
        "Registration for spring classes opens on February 1. Classes run for eight weeks, starting March 2.\n\nPottery for Beginners – Tuesdays, 6:00–8:00 P.M. – $120 (materials included)\nPhotography with Your Phone – Thursdays, 7:00–8:30 P.M. – $80\nThai Cooking – Saturdays, 10:00 A.M.–12:00 P.M. – $150 (ingredients included)\nYoga for Seniors – Mondays and Wednesdays, 9:00–10:00 A.M. – $60\n\nMembers of the community center receive a 15 percent discount on all classes. Classes with fewer than six registered students may be canceled; in that case, fees will be fully refunded. Register online or at the front desk.")], [
        ("detail", 5, "When do spring classes begin?", [1], ["March 2", "February 1", "March 1", "February 15"], [MN, NS, NS],
         "starting March 2", ["วันเปิดลงทะเบียน", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("detail", 5, "Which class meets twice a week?", [1], ["Yoga for Seniors", "Pottery for Beginners", "Thai Cooking", "Photography with Your Phone"], [CT, CT, CT],
         "Mondays and Wednesdays", ["วันอังคารวันเดียว", "วันเสาร์วันเดียว", "วันพฤหัสวันเดียว"], None),
        ("inference", 6, "What is suggested about the Thai Cooking class?", [1], ["Its price covers the cost of ingredients.", "It is the most popular class.", "It is taught online.", "It is only for members."], [NS, NS, CT],
         "(ingredients included)", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ทุกคนลงได้ สมาชิกได้ส่วนลด"], None),
        ("not_true", 6, "What is NOT stated about registration?", [1], ["It closes on March 1.", "It can be done online.", "It can be done at the front desk.", "It opens on February 1."], [MN, MN, MN],
         "ไม่ได้บอกวันปิดลงทะเบียน", ["Register online", "or at the front desk", "opens on February 1"], None)]),
    ("double", "hr_recruiting", [
        ("email", "To: Interview candidates | From: Joy Lim, Orion Logistics HR | Subject: Second-round interviews",
         "Dear candidates,\n\nCongratulations on being selected for the second round of interviews for the Operations Analyst position. Each interview will last about 45 minutes and will include a short data exercise. Please bring a laptop, as our meeting rooms do not have computers available for candidates.\n\nThe attached schedule shows your assigned time. If you cannot attend at that time, please reply by Wednesday so that we can offer you another slot. Interviews will take place on the fifth floor of our head office.\n\nBest regards,\nJoy Lim"),
        ("schedule", "Second-Round Interview Schedule – Friday, June 12",
         "9:00 A.M. – Daniel Cho – Room 501\n10:00 A.M. – Priya Nair – Room 502\n11:00 A.M. – Tom Becker – Room 501\n1:30 P.M. – Aya Suzuki – Room 503\n2:30 P.M. – Marco Silva – Room 502\n\nInterviewers: Joy Lim (HR) and Kevin Ross (Operations Manager)")], [
        ("main_idea_purpose", 6, "What is the purpose of the e-mail?", [1], ["To give candidates details about their next interview", "To offer a candidate a job", "To announce a new office location", "To request copies of candidates' résumés"], [CT, NS, NS],
         "แจ้งรายละเอียดการสัมภาษณ์รอบสอง", ["ยังไม่ได้เสนองาน", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("detail", 6, "What are candidates asked to bring?", [1], ["A laptop", "A printed résumé", "An ID card", "A data report"], [NS, NS, MN],
         "Please bring a laptop", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "data exercise ทำในห้อง"], None),
        ("vocabulary_in_context", 6, "In the e-mail, the word \"slot\" in paragraph 2, line 2, is closest in meaning to", [1], ["time", "narrow opening", "coin machine", "parking space"], [M, M, M],
         "another slot = ช่วงเวลาอื่น", ["ความหมายทั่วไปที่ไม่เข้าบริบท", "ไม่เข้าบริบท", "ไม่เข้าบริบท"], None),
        ("cross_reference", 7, "Where will Ms. Nair's interview take place?", [1, 2], ["In Room 502 on the fifth floor", "In Room 501 on the fifth floor", "In Room 502 on the second floor", "In Room 503 on the first floor"], [MN, CT, CT],
         "ตาราง: Room 502 + อีเมล: fifth floor", ["ห้องของ Cho/Becker", "ผิดชั้น", "ผิดห้องและชั้น"], None),
        ("inference", 7, "What is suggested about Mr. Ross?", [2], ["He will interview all five candidates.", "He is applying for the analyst job.", "He works in the HR department.", "He will not be available on June 12."], [CT, MN, CT],
         "ชื่อเขาอยู่ในรายชื่อผู้สัมภาษณ์ของทุกคน", ["เป็นผู้สัมภาษณ์", "เขาเป็น Operations Manager", "อยู่ในตารางวันนั้น"], None)]),
    ("double", "dining_catering", [
        ("advertisement", "Bella Cucina Catering",
         "Planning an office party or a business lunch? Bella Cucina Catering offers fresh Italian food delivered to your workplace.\n\nLunch Box Set – $12 per person (pasta, salad, and dessert)\nBuffet Package – $25 per person (three hot dishes, salad bar, desserts, and drinks)\nPremium Buffet – $40 per person (includes a chef who cooks on site)\n\nOrders for 30 people or more receive free delivery. All orders must be placed at least three days in advance. Vegetarian options are available for every package."),
        ("email", "To: orders@bellacucina.com | From: Wanda Ortiz | Subject: Order for March 20",
         "Hello,\n\nI would like to order your Buffet Package for our company's tenth-anniversary lunch on March 20. We expect 35 guests, and six of them are vegetarian. Could you also provide plates, glasses, and cutlery? Our office is at 18 King Street, and lunch will start at 12:30 P.M., so please arrive by 11:45 A.M. to set up.\n\nPlease send me an invoice so that our finance team can arrange payment in advance.\n\nThank you,\nWanda Ortiz")], [
        ("detail", 6, "What does the advertisement say about orders?", [1], ["They must be placed at least three days ahead.", "They can be paid for only in cash.", "They are limited to 30 people.", "They include a chef for every package."], [NS, M, TN],
         "All orders must be placed at least three days in advance", ["ไม่ได้กล่าวถึง", "30 คนคือเกณฑ์ส่งฟรี", "เชฟมีเฉพาะ Premium"], None),
        ("cross_reference", 7, "How much will Ms. Ortiz's company most likely pay per person?", [1, 2], ["$25", "$12", "$40", "$35"], [MN, MN, MN],
         "อีเมลสั่ง Buffet Package + โฆษณา: $25", ["Lunch Box", "Premium Buffet", "35 คือจำนวนแขก"], None),
        ("cross_reference", 7, "What is suggested about the delivery of Ms. Ortiz's order?", [1, 2], ["It will be free of charge.", "It will cost an extra $25.", "It must be arranged by her finance team.", "It will arrive after 12:30 P.M."], [NS, MN, CT],
         "35 แขก ≥ 30 → ส่งฟรี", ["ไม่ได้กล่าวถึง", "ฝ่ายการเงินจัดการค่าใช้จ่าย", "ขอให้มาถึง 11:45"], None),
        ("detail", 6, "What does Ms. Ortiz ask the caterer to provide?", [2], ["Plates, glasses, and cutlery", "A cake for the anniversary", "Extra chairs and tables", "A list of ingredients"], [NS, NS, NS],
         "Could you also provide plates, glasses, and cutlery?", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("not_true", 7, "What is NOT mentioned in Ms. Ortiz's e-mail?", [2], ["The name of her company", "The number of guests", "The delivery address", "The time of the lunch"], [MN, MN, MN],
         "ไม่ได้บอกชื่อบริษัท", ["35 guests", "18 King Street", "12:30 P.M."], None)]),
    ("triple", "travel_hotels", [
        ("web_page", "Lotus Bay Resort – Meeting Packages",
         "Lotus Bay Resort, just 40 minutes from Phuket International Airport, offers three meeting packages:\n\nHalf-Day Package – meeting room for 4 hours, coffee break – $35 per person\nFull-Day Package – meeting room for 8 hours, lunch, two coffee breaks – $60 per person\nTeam Retreat Package – Full-Day Package plus an evening beach barbecue – $85 per person\n\nAll packages include a projector and free Wi-Fi. Groups of 20 or more receive a free airport transfer for each guest."),
        ("email", "To: events@lotusbay.com | From: Carlos Mendes | Subject: Booking confirmation",
         "Dear Events Team,\n\nThank you for confirming our booking for April 8. As discussed, our group of 24 sales staff will need the meeting room from 9:00 A.M. to 5:00 P.M., followed by the beach barbecue in the evening. Two members of our team do not eat seafood, so please prepare a chicken option for them.\n\nOur flight arrives at 7:30 A.M. Could you please confirm that the airport transfer will be ready?\n\nBest regards,\nCarlos Mendes"),
        ("review", "Online review by C. Mendes – posted April 12",
         "We held our annual sales meeting at Lotus Bay Resort and were very pleased. The meeting room was spacious and the projector worked perfectly. The barbecue was the highlight of the day, and the staff remembered our special meal requests. My only complaint is that the Wi-Fi was slow in the afternoon, which made our online presentation difficult. I would still recommend the resort for business groups.")], [
        ("cross_reference", 7, "Which package did Mr. Mendes most likely book?", [1, 2], ["The Team Retreat Package", "The Full-Day Package", "The Half-Day Package", "A custom package"], [TN, CT, NS],
         "ห้องประชุม 8 ชม. + บาร์บีคิวตอนเย็น = Team Retreat", ["ไม่มีบาร์บีคิว", "แค่ 4 ชั่วโมง", "ไม่ได้กล่าวถึง"], None),
        ("inference", 7, "What is suggested about Mr. Mendes's group?", [1, 2], ["They qualify for free airport transfers.", "They will stay at the resort for a week.", "They all work at an office in Phuket.", "They booked the resort for April 12."], [NS, NS, MN],
         "กลุ่ม 24 คน ≥ 20 → รับส่งสนามบินฟรี", ["ไม่ได้กล่าวถึง", "พวกเขาบินมา", "12 เมษายนคือวันโพสต์รีวิว"], None),
        ("detail", 7, "What does Mr. Mendes request in his e-mail?", [2], ["A chicken option for two guests", "A larger meeting room", "A later check-out time", "A second projector"], [NS, NS, NS],
         "please prepare a chicken option for them", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("vocabulary_in_context", 7, "In the review, the word \"highlight\" in line 2 is closest in meaning to", [3], ["best part", "bright light", "main topic", "final stage"], [M, M, M],
         "the highlight of the day = ช่วงที่ดีที่สุด", ["ความหมายตามตัว", "ไม่เข้าบริบท", "ไม่เข้าบริบท"], None),
        ("detail", 7, "What problem does Mr. Mendes mention in his review?", [3], ["The Internet connection was slow.", "The projector did not work.", "The meeting room was too small.", "The barbecue started late."], [CT, CT, NS],
         "the Wi-Fi was slow in the afternoon", ["ทำงานได้ดี", "กว้างขวาง", "ไม่ได้กล่าวถึง"], None)]),
    ("triple", "shipping_logistics", [
        ("notice", "Swift Couriers – Holiday Service Notice",
         "During the New Year holiday, Swift Couriers will operate on a reduced schedule. From December 30 to January 2, we will deliver to business addresses only on December 30. Residential deliveries will continue every day except January 1. Packages sent with Express Service during this period will arrive within two business days instead of one. Customers who need to send urgent items should do so before December 29."),
        ("form", "Swift Couriers – Delivery Request",
         "Sender: Orchid Pharmacy, 22 Silom Road\nRecipient: Dr. Somsak Pongpan, 145 Moo 3, Hang Dong (home address)\nService: Express\nContents: medical supplies (keep cool)\nDate sent: December 31\nSpecial instructions: Leave with the security guard if no one is home."),
        ("email", "To: customer.service@swiftcouriers.com | From: Somsak Pongpan | Subject: Missing package",
         "Hello,\n\nI was expecting a package of medical supplies from Orchid Pharmacy, which was sent by Express on December 31. It has not arrived yet, and the tracking page says only \"In transit.\" Because the supplies must be kept cool, I am worried about them being left outside. Could you tell me when it will be delivered? I will be at home all day on January 3.\n\nThank you,\nSomsak Pongpan")], [
        ("main_idea_purpose", 7, "What is the purpose of the notice?", [1], ["To explain changes to delivery services", "To announce new office hours", "To introduce a new Express Service", "To apologize for lost packages"], [NS, MN, NS],
         "แจ้งตารางส่งของช่วงปีใหม่ที่ลดลง", ["ไม่ได้กล่าวถึง", "Express มีอยู่แล้ว", "ไม่ได้กล่าวถึง"], None),
        ("cross_reference", 8, "When should Dr. Pongpan's package most likely arrive?", [1, 2], ["Within two business days", "On the next day", "On January 1", "Before December 29"], [CT, CT, MN],
         "ส่ง Express วันที่ 31 ธ.ค. (ช่วงวันหยุด) → ภายใน 2 วันทำการ", ["ช่วงนี้ไม่ใช่ 1 วัน", "ไม่ส่งวันที่ 1 ม.ค.", "เป็นคำแนะนำให้ส่งของด่วน"], None),
        ("detail", 7, "What is indicated about the package?", [2], ["Its contents must be kept cool.", "It was sent to a business address.", "It was sent by regular service.", "It contains office equipment."], [CT, CT, CT],
         "medical supplies (keep cool)", ["ส่งไปบ้าน", "ส่งแบบ Express", "เป็นเวชภัณฑ์"], None),
        ("inference", 8, "Why is Dr. Pongpan concerned?", [3], ["The supplies may be damaged by heat.", "The package went to the wrong city.", "He was charged too much.", "He will not be home on January 3."], [NS, NS, CT],
         "worried about them being left outside + keep cool", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "เขาอยู่บ้านทั้งวัน"], None),
        ("not_true", 8, "What is NOT included in the delivery request?", [2], ["The recipient's phone number", "The sender's address", "The type of service", "Special instructions"], [MN, MN, MN],
         "ไม่มีเบอร์โทรผู้รับ", ["22 Silom Road", "Express", "Leave with the security guard"], None)]),
    ("triple", "marketing_sales", [
        ("article", "Coffee Chain Tests Reusable Cup Program",
         "Bean & Leaf, a coffee chain with 60 stores in Thailand, has started testing a reusable cup program in ten of its Bangkok branches. Customers pay a deposit of 50 baht for a cup, which they can return to any participating store for a full refund. The company hopes to reduce the number of paper cups it uses by one million a year. If the three-month trial is successful, the program will expand to all branches in June."),
        ("email", "To: Store managers (trial branches) | From: Lena Ross, Marketing | Subject: Reusable cup trial – week 6 update",
         "Dear managers,\n\nThank you for your hard work during the first six weeks of the trial. So far, customers have borrowed 18,000 cups, and 85 percent have been returned. The Silom and Ari branches have the highest return rates. However, several branches have reported that they are running out of clean cups during the morning rush. Starting next Monday, each trial branch will receive 200 extra cups. Please also remind staff to offer the reusable cup to every customer.\n\nBest,\nLena"),
        ("text_message", "Text message from Tom (Ari branch manager) to Lena Ross, 8:15 A.M.",
         "Hi Lena, the extra cups arrived this morning, just in time. We had a line out the door at 7:30! Customers keep asking whether they can return cups at the Siam branch near their office.")], [
        ("main_idea_purpose", 7, "What is the article mainly about?", [1], ["A trial program to reduce paper cup use", "The opening of ten new branches", "A rise in coffee prices", "A new loyalty card for customers"], [MN, NS, NS],
         "ทดลองแก้วใช้ซ้ำเพื่อลดแก้วกระดาษ", ["10 สาขาที่ร่วมทดลอง ไม่ใช่สาขาใหม่", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("detail", 7, "According to the e-mail, what problem have some branches had?", [2], ["Not enough clean cups in the morning", "Customers refusing to pay deposits", "Staff forgetting to wash cups", "Too many cups being returned"], [NS, NS, CT],
         "running out of clean cups during the morning rush", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ขัดกับปัญหาที่กล่าว"], None),
        ("cross_reference", 8, "On what day did Tom's branch most likely receive the extra cups?", [2, 3], ["On a Monday", "On a Friday", "In June", "In the first week of the trial"], [NS, MN, CT],
         "อีเมล: Starting next Monday + ข้อความ: arrived this morning", ["ไม่ได้กล่าวถึง", "เดือนที่จะขยายโครงการ", "อีเมลส่งสัปดาห์ที่ 6"], None),
        ("inference", 8, "What is suggested about the Siam branch?", [1, 3], ["It is not part of the trial.", "It has the highest return rate.", "It closed for renovation.", "It opens at 7:30 A.M."], [MN, NS, MN],
         "ทดลองแค่ 10 สาขา และลูกค้าถามว่าคืนที่ Siam ได้ไหม → ไม่ได้ร่วม", ["Silom และ Ari สูงสุด", "ไม่ได้กล่าวถึง", "7:30 คือเวลาที่ Ari คิวยาว"], None),
        ("writer_intent", 8, "In the text message, what does Tom most likely mean when he writes, \"We had a line out the door at 7:30\"?", [3],
         ["The store was very busy.", "The store opened late.", "Customers were waiting for a refund.", "A delivery arrived early."], [CT, NS, MN],
         "คิวยาวจนล้นออกนอกร้าน = ยุ่งมาก (แก้วจึงมาทันเวลา)", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "แก้วมาถึงแล้วแต่ไม่ใช่ความหมายของประโยค"], None)]),
]


def build():
    # Part 5
    ks = key_plan(len(P5), ABCD, 5004)
    items = []
    for i, (qt, lvl, dom, stem, opts, dts, rat, notes) in enumerate(P5):
        o, k, dt, dn = place(opts, dts, notes, ks[i], ABCD)
        it = base(f"P5-004-{i + 1:02d}", 5, "reading", qt, lvl, dom, k, dt, rat, dn)
        it.update(stem=stem, options=o)
        items.append(it)
    save("part5/P5-004", {"set_id": "P5-004", "part": 5, "version": 1, "created": CREATED, "note": NOTE, "start_number": 101, "items": items})
    # Part 6
    flat = [b for t in P6 for b in t[4]]
    ks = key_plan(len(flat), ABCD, 6003)
    texts, n = [], 0
    for ti, (tt, dom, head, body, blanks) in enumerate(P6):
        its = []
        for (blank, qt, lvl, opts, dts, rat, notes) in blanks:
            o, k, dt, dn = place(opts, dts, notes, ks[n], ABCD)
            it = base(f"P6-003-{n + 1:02d}", 6, "reading", qt, lvl, dom, k, dt, rat, dn)
            it.update(blank=blank, options=o)
            its.append(it)
            n += 1
        texts.append({"text_id": f"P6-003-T{ti + 1:02d}", "text_type": tt, "domain": dom, "heading": head, "body": body, "items": its})
    save("part6/P6-003", {"set_id": "P6-003", "part": 6, "version": 1, "created": CREATED, "note": NOTE, "start_number": 131, "texts": texts})
    # Part 7
    flat = [q for s in P7 for q in s[3]]
    fixed = {i: ABCD[q[8]] for i, q in enumerate(flat) if q[8] is not None}
    ks = key_plan(len(flat), ABCD, 7003, fixed)
    sets, n = [], 0
    for si, (kind, dom, passages, qs) in enumerate(P7):
        its = []
        for (qt, lvl, q, needs, opts, dts, rat, notes, keep) in qs:
            o, k, dt, dn = place(opts, dts, notes, ks[n], ABCD, keep)
            it = base(f"P7-003-{n + 1:02d}", 7, "reading", qt, lvl, dom, k, dt, rat, dn)
            it.update(question=q, needs_passages=needs, options=o)
            its.append(it)
            n += 1
        sets.append({"group_id": f"P7-003-G{si + 1:02d}", "passage_kind": kind, "domain": dom,
                     "passages": [{"passage_type": pt, "title": ti, "body": b} for pt, ti, b in passages], "items": its})
    save("part7/P7-003", {"set_id": "P7-003", "part": 7, "version": 1, "created": CREATED, "note": NOTE, "start_number": 147, "sets": sets})


if __name__ == "__main__":
    build()
