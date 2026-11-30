"""Booster Full Mock, Listening: P1-005 (6), P2-004 (25), P3-003 (39), P4-003 (30)."""
from bmock_common import key_plan, place, base, save, CREATED, NOTE

SA, RW, WQ, AS, M, NS, CT, MN, WT = "sound_alike", "repeated_word", "wrong_q_type", "association", "meaning", "not_in_stimulus", "contradiction", "mentioned_not_answer", "wrong_time"
ABCD, ABC = "ABCD", "ABC"

# ---------------------------------------------------------------- Part 1
# (qtype, level, domain, accent, photo_brief, [key, d1, d2, d3], [dts], rationale, [notes])
P1 = [
    ("person_action", 4, "office_facilities", "UK",
     "A man in a light blue shirt is kneeling on the carpet of an office, plugging cables into the back of a desktop computer under a desk. An open red toolbox sits on the floor beside him, and an office chair has been pushed away from the desk.",
     ["He's plugging in some cables.", "He's typing at a computer.", "He's putting tools on a shelf.", "He's sitting in an office chair."], [AS, AS, AS],
     "ผู้ชายกำลังเสียบสายเข้าด้านหลังคอมพิวเตอร์", ["มีคอมพิวเตอร์แต่เขาไม่ได้พิมพ์", "มีกล่องเครื่องมือแต่ไม่มีชั้นวาง", "เก้าอี้ถูกดันออก เขาคุกเข่า"]),
    ("people_action", 5, "dining_catering", "US",
     "Two waiters wearing white aprons are setting a long banquet table in a hotel ballroom, placing wine glasses beside white plates. Empty chairs line both sides of the table, and a large chandelier hangs from the ceiling above them.",
     ["They're arranging glasses on a table.", "They're serving food to some guests.", "They're stacking chairs against a wall.", "Some guests are sitting at the table."], [AS, M, M],
     "พนักงานสองคนวางแก้วบนโต๊ะจัดเลี้ยง", ["ยังไม่มีอาหารและแขก", "เก้าอี้วางรอบโต๊ะ ไม่ได้ซ้อน", "เก้าอี้ว่าง ไม่มีแขก"]),
    ("object_position", 6, "shipping_logistics", "AU",
     "Inside a large warehouse, cardboard boxes of different sizes are stacked high on wooden pallets in a row. A yellow forklift is parked next to the pallets with no driver, and there are no people anywhere in the photo.",
     ["Boxes have been stacked on some pallets.", "A worker is driving a forklift.", "Boxes are being loaded onto a truck.", "The pallets are being repaired."], [AS, M, M],
     "has been stacked = ถูกวางซ้อนไว้แล้ว (สภาพ) ตรงกับภาพที่ไม่มีคน", ["รถยกจอดอยู่ ไม่มีคนขับ", "being = กำลังทำ แต่ไม่มีคน", "being = กำลังทำ แต่ไม่มีคน"]),
    ("person_action", 6, "health_clinic", "CA",
     "A woman in a white lab coat and safety glasses is looking through a microscope at a laboratory counter. A rack of test tubes stands beside her, and an open notebook and a pen lie on the counter to her left.",
     ["She's looking into a microscope.", "She's writing in a notebook.", "She's washing some test tubes.", "She's handing a sample to a colleague."], [AS, AS, M],
     "ผู้หญิงกำลังส่องกล้องจุลทรรศน์", ["สมุดวางอยู่ แต่เธอไม่ได้เขียน", "หลอดทดลองตั้งอยู่ในชั้น", "ไม่มีเพื่อนร่วมงานในภาพ"]),
    ("people_action", 7, "office_meetings", "US",
     "Three colleagues are standing around a whiteboard in a bright meeting room. A woman is pointing at a bar chart drawn on the board while two men watch her. Two open laptops sit on the table behind them.",
     ["A woman is pointing at a chart.", "The men are erasing the whiteboard.", "They're seated around a table.", "Some laptops are being put into bags."], [M, M, AS],
     "ผู้หญิงชี้ไปที่กราฟบนกระดาน", ["ผู้ชายยืนดู", "ทุกคนยืน", "แล็ปท็อปเปิดอยู่บนโต๊ะ"]),
    ("object_state", 7, "travel_hotels", "UK",
     "An empty hotel lobby with a wooden reception desk and a small silver bell on the counter. Several armchairs are arranged around a low glass table, and a tall plant stands in a corner next to a large window. No people are present.",
     ["The reception area is unoccupied.", "A receptionist is greeting a guest.", "Some chairs are being moved.", "A plant is being watered."], [M, M, AS],
     "ล็อบบี้ว่าง ไม่มีคน (unoccupied)", ["ไม่มีคน", "being = กำลังทำ แต่ไม่มีคน", "มีต้นไม้ แต่ไม่มีคนรดน้ำ"]),
]

# ---------------------------------------------------------------- Part 2
# (qtype, level, domain, prompt, [key, d1, d2], [dt1, dt2], indirect, acc_prompt, acc_resp, rationale, [n1, n2])
P2 = [
    ("wh_where", 3, "office_facilities", "Where are the extra printer cartridges kept?", ["In the supply room on the second floor.", "Yes, I printed them yesterday.", "About twenty pages."], [WQ, AS], False, "US", "UK",
     "Where → สถานที่", ["Yes/No ตอบ Where ไม่ได้", "เกี่ยวกับการพิมพ์แต่ไม่ใช่สถานที่"]),
    ("wh_when", 3, "travel_hotels", "When does the shuttle to the airport leave?", ["Every thirty minutes from the main entrance.", "It's about an hour's drive.", "I'll leave it at the front desk."], [AS, RW], False, "AU", "CA",
     "When → เวลา (ทุก 30 นาที)", ["ระยะเวลาเดินทาง ไม่ใช่เวลาออก", "leave ซ้ำแต่คนละความหมาย"]),
    ("yes_no", 4, "purchasing_orders", "Have you ordered the new office chairs yet?", ["I'm waiting for the manager to approve the budget.", "They're very comfortable chairs.", "No, I didn't order any food."], [RW, RW], True, "UK", "US",
     "ตอบอ้อม: ยังไม่ได้สั่งเพราะรออนุมัติงบ", ["chairs ซ้ำแต่ไม่ตอบ", "order ซ้ำแต่พูดถึงอาหาร"]),
    ("wh_who", 4, "hr_recruiting", "Who's interviewing the candidates this afternoon?", ["Ms. Chen from the sales team.", "At two o'clock in Room 5.", "Yes, they're very qualified."], [WQ, WQ], False, "CA", "AU",
     "Who → บุคคล", ["ตอบเวลา/สถานที่", "Yes/No ตอบ Who ไม่ได้"]),
    ("choice", 4, "dining_catering", "Would you like to sit inside or on the patio?", ["Inside, please. It's a bit windy.", "Yes, I'd like that.", "The patio was painted last week."], [WQ, RW], False, "US", "AU",
     "คำถามเลือก → เลือกหนึ่งอย่าง", ["Yes ตอบคำถามเลือกไม่ได้", "patio ซ้ำแต่ไม่ตอบ"]),
    ("wh_why", 5, "finance_budget", "Why was the budget meeting moved to Thursday?", ["The director had a schedule conflict.", "It was moved to Room 4.", "Yes, on Thursday morning."], [RW, WQ], False, "UK", "CA",
     "Why → เหตุผล", ["moved ซ้ำแต่พูดถึงห้อง", "Yes/No ตอบ Why ไม่ได้"]),
    ("request_offer_suggestion", 5, "technology_it", "Could you help me set up the new projector?", ["Sure, I'll be free after lunch.", "The project is almost finished.", "It was set up last year."], [SA, RW], False, "AU", "US",
     "ขอความช่วยเหลือ → ตอบรับ", ["project เสียงคล้าย projector", "set up ซ้ำแต่ผิดกาล"]),
    ("wh_how", 5, "marketing_sales", "How did the new advertisement perform last month?", ["Sales went up by about ten percent.", "It was performed by a local band.", "By e-mail, please."], [RW, WQ], True, "CA", "UK",
     "ตอบอ้อมด้วยผล (ยอดขายขึ้น)", ["perform ซ้ำคนละความหมาย", "ตอบวิธีส่ง"]),
    ("statement", 5, "office_meetings", "The projector in the conference room isn't working again.", ["I'll call the IT department.", "Yes, I'm working late today.", "The conference was in May."], [RW, RW], True, "US", "CA",
     "ตอบข้อความด้วยการแก้ปัญหา", ["working ซ้ำ", "conference ซ้ำ"]),
    ("wh_what", 5, "health_clinic", "What time does Dr. Patel start seeing patients?", ["She usually arrives around nine.", "I'm feeling much better, thanks.", "For about thirty minutes."], [AS, WQ], False, "UK", "AU",
     "What time → เวลา", ["เกี่ยวกับคนไข้แต่ไม่ตอบ", "ตอบระยะเวลา"]),
    ("negative_or_tag", 6, "shipping_logistics", "Shouldn't the package have arrived by now?", ["The tracking page says it's been delayed.", "Yes, I packed it myself.", "I'll arrive at the office by nine."], [SA, RW], True, "AU", "UK",
     "ตอบอ้อมด้วยข้อมูลการติดตามพัสดุ", ["packed เสียงคล้าย package", "arrive ซ้ำแต่พูดถึงตัวเอง"]),
    ("wh_where", 6, "housing_property", "Where should we hold the tenants' meeting?", ["The lobby has plenty of space.", "Every month, I think.", "She's a new tenant."], [WQ, RW], True, "CA", "US",
     "ตอบอ้อม: เสนอล็อบบี้", ["ตอบความถี่", "tenant ซ้ำ"]),
    ("yes_no", 6, "entertainment_community", "Are you going to the charity concert on Saturday?", ["I haven't decided yet.", "It was a very good concert.", "Yes, it's a charity for children."], [RW, RW], True, "US", "UK",
     "ยังไม่ตัดสินใจ = ตอบอ้อม", ["concert ซ้ำแต่ผิดกาล", "Yes แต่ไม่ได้ตอบว่าจะไป"]),
    ("wh_when", 6, "customer_service", "When will my replacement phone be ready?", ["We should have it by Friday.", "Yes, it's ready to use.", "I'll replace the battery."], [WQ, SA], False, "UK", "CA",
     "When → เวลา", ["Yes/No ตอบ When ไม่ได้", "replace เสียงคล้าย replacement"]),
    ("request_offer_suggestion", 6, "office_facilities", "Why don't we order lunch for the whole team?", ["That's a good idea.", "Because the team is busy.", "I ordered the paper on Monday."], [WQ, RW], False, "AU", "US",
     "Why don't we = ชวน → ตอบรับ", ["ตอบเหมือนถาม Why จริง", "order ซ้ำ"]),
    ("wh_who", 6, "manufacturing", "Who's responsible for checking the machines each morning?", ["That's on the night shift's list now.", "Every morning at seven.", "Yes, they're working fine."], [WQ, WQ], True, "CA", "AU",
     "ตอบอ้อม: เป็นหน้าที่กะกลางคืน", ["ตอบเวลา", "Yes/No ตอบ Who ไม่ได้"]),
    ("choice", 7, "travel_hotels", "Should we take the train or fly to Chiang Mai?", ["The flight is only an hour.", "I've already booked a hotel.", "Yes, let's do that."], [RW, WQ], True, "CA", "UK",
     "ตอบอ้อม: เลือกบินเพราะเร็ว", ["book ซ้ำความคิดแต่ไม่ตอบ", "Yes ตอบคำถามเลือกไม่ได้"]),
    ("wh_how", 7, "finance_budget", "How much will the new accounting software cost?", ["Let me check with the vendor.", "It's much easier to use.", "Around three weeks."], [RW, WQ], True, "US", "AU",
     "ยังไม่รู้ → จะเช็กให้ (ตอบอ้อม)", ["much ซ้ำ", "ตอบระยะเวลา"]),
    ("statement", 7, "hr_recruiting", "I heard Maria is moving to the Singapore office.", ["Yes, she starts there next month.", "The office is on Main Street.", "I'll move the boxes later."], [RW, SA], False, "AU", "CA",
     "ยืนยันข้อมูล", ["office ซ้ำ", "move เสียงใกล้ moving"]),
    ("negative_or_tag", 7, "dining_catering", "You've confirmed the catering order, haven't you?", ["I'm calling them right now.", "Yes, the food was delicious.", "The order number is on the receipt."], [AS, RW], True, "UK", "US",
     "ตอบอ้อม: กำลังโทรยืนยัน", ["เกี่ยวกับอาหารแต่ผิดกาล", "order ซ้ำ"]),
    ("wh_why", 7, "technology_it", "Why is the website loading so slowly today?", ["The IT team is updating the server.", "It loads in the morning.", "Yes, very slowly."], [RW, WQ], False, "CA", "US",
     "Why → เหตุผล", ["load ซ้ำ", "Yes ตอบ Why ไม่ได้"]),
    ("yes_no", 8, "marketing_sales", "Did the client approve the new logo design?", ["She wants to see a few more options.", "Yes, the logo is on the sign.", "I designed it in an hour."], [RW, RW], True, "AU", "UK",
     "ตอบอ้อม: ยังไม่อนุมัติ ขอดูเพิ่ม", ["logo ซ้ำ", "design ซ้ำ"]),
    ("request_offer_suggestion", 8, "office_meetings", "Would you mind taking notes at tomorrow's meeting?", ["Not at all. What time does it start?", "Yes, the notes are on my desk.", "It was a long meeting."], [RW, RW], False, "US", "CA",
     "Would you mind → Not at all = ยินดี", ["notes ซ้ำ", "meeting ซ้ำแต่ผิดกาล"]),
    ("wh_what", 8, "purchasing_orders", "What's the best way to contact the supplier?", ["Mr. Lopez prefers e-mail.", "Take the number 12 bus.", "Yes, they supplied the parts."], [AS, RW], False, "UK", "AU",
     "What's the best way → วิธี (อีเมล)", ["วิธีเดินทาง", "supply ซ้ำ"]),
    ("yes_no", 8, "health_clinic", "Is the clinic open on public holidays?", ["Only for emergencies.", "Yes, it's a public hospital.", "I'm open to suggestions."], [RW, RW], False, "CA", "UK",
     "เปิดเฉพาะเหตุฉุกเฉิน", ["public ซ้ำ", "open ซ้ำคนละความหมาย"]),
]

# ---------------------------------------------------------------- Part 3
# conv: (domain, [(label, gender, accent)], [(speaker, text)], graphic_or_None, [(qtype, level, question, [opts], [dts], rationale, [notes], keep_index_or_None)])
P3 = [
    ("office_facilities", [("W", "F", "US"), ("M", "M", "UK")], [
        ("W", "Hi, Daniel. The heating on the fourth floor hasn't been working since this morning. Everyone's wearing their coats at their desks."),
        ("M", "Sorry about that. The technician found a problem with the boiler, and he's waiting for a replacement part."),
        ("W", "Do you know how long that will take? We have a client workshop in the big meeting room tomorrow."),
        ("M", "The part should arrive this afternoon, so it'll probably be fixed by tonight. In the meantime, I can bring up a couple of portable heaters."),
        ("W", "That would help a lot. Could you put one in the meeting room as well?"),
        ("M", "Sure. I'll bring them up in about twenty minutes.")], None, [
        ("gist", 4, "What problem are the speakers discussing?", ["The heating is not working.", "A meeting room is double-booked.", "A client workshop was canceled.", "Some coats were left in the office."], [NS, CT, MN],
         "the heating ... hasn't been working", ["ไม่ได้กล่าวถึง", "workshop ยังมีพรุ่งนี้", "coats ถูกพูดถึงแต่ไม่ใช่ปัญหา"], None),
        ("detail", 5, "What is the technician waiting for?", ["A replacement part", "A client's approval", "A new boiler manual", "An assistant"], [NS, NS, NS],
         "he's waiting for a replacement part", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("next_action", 5, "What will the man do next?", ["Bring some heaters upstairs", "Call the client", "Cancel the workshop", "Order a new boiler"], [NS, CT, NS],
         "I'll bring them up in about twenty minutes", ["ไม่ได้กล่าวถึง", "ไม่ได้ยกเลิก", "รอแค่อะไหล่"], None)]),
    ("travel_hotels", [("M", "M", "AU"), ("W", "F", "CA")], [
        ("M", "Excuse me, I booked a room with a sea view, but my room faces the parking lot."),
        ("W", "I'm very sorry, Mr. Harris. We were overbooked last night, so some guests had to be moved."),
        ("M", "I see. I'm here for a business conference, and I was hoping to relax in the evenings."),
        ("W", "A sea-view room will become available tomorrow morning. If you'd like, we can move your luggage while you're at the conference."),
        ("M", "That would be great. I'll leave my suitcase packed."),
        ("W", "Perfect. And breakfast will be free for you tomorrow, to make up for the trouble.")], None, [
        ("gist", 4, "Where most likely are the speakers?", ["At a hotel front desk", "At a conference center", "At an airport", "At a travel agency"], [MN, NS, NS],
         "ห้องพัก วิวทะเล ย้ายกระเป๋า = โรงแรม", ["conference เป็นที่ที่เขาจะไป", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("reason_problem", 5, "What is the man's problem?", ["He did not get the room he booked.", "His luggage was lost.", "His conference was canceled.", "He was charged twice."], [NS, CT, NS],
         "จองวิวทะเลแต่ได้ห้องหันไปที่จอดรถ", ["ไม่ได้กล่าวถึง", "เขายังไปประชุม", "ไม่ได้กล่าวถึง"], None),
        ("suggestion_request", 5, "What does the woman offer to do?", ["Move the man's luggage to a new room", "Give him a full refund", "Book him a taxi", "Change his conference schedule"], [NS, NS, NS],
         "we can move your luggage while you're at the conference", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None)]),
    ("marketing_sales", [("W", "F", "UK"), ("M", "M", "US"), ("W2", "F", "AU")], [
        ("W", "Ken, Mei, I've just seen the sales figures for our new sports drink. They're lower than we expected for the first month."),
        ("M", "I noticed that too. Our survey says most customers like the taste, but they don't know where to buy it."),
        ("W2", "That's because it's only in convenience stores right now. Supermarkets won't stock it until March."),
        ("W", "So should we increase our advertising budget?"),
        ("M", "Well, the TV campaign already cost a fortune."),
        ("W2", "I agree with Ken. Let's focus on free samples in supermarkets once it's available there.")], None, [
        ("gist", 5, "What are the speakers mainly discussing?", ["Sales of a new product", "A new store location", "A customer complaint", "A change in a product's taste"], [NS, NS, CT],
         "sales figures for our new sports drink", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ลูกค้าชอบรสชาติ"], None),
        ("detail", 5, "Where is the drink currently sold?", ["In convenience stores", "In supermarkets", "Only online", "In sports centers"], [WT, NS, NS],
         "it's only in convenience stores right now", ["ซูเปอร์มาร์เก็ตเริ่มเดือนมีนาคม", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("implied_meaning", 6, "What does the man imply when he says, \"the TV campaign already cost a fortune\"?", ["He does not want to spend more on advertising.", "He thinks the campaign was successful.", "He wants to make a new TV advertisement.", "He did not see the campaign."], [M, CT, NS],
         "ตอบคำถามเรื่องเพิ่มงบโฆษณา = ไม่อยากเพิ่ม", ["ไม่ได้บอกว่าสำเร็จ", "ตรงข้าม", "ไม่ได้กล่าวถึง"], None)]),
    ("finance_budget", [("M", "M", "CA"), ("W", "F", "UK")], [
        ("M", "Laura, I need to book flights for our team's trip to the Tokyo trade show. Do you know how much travel budget we have left?"),
        ("W", "Let me check the spreadsheet. Hmm, our department has the least money left of any team this quarter."),
        ("M", "Really? That's going to be a problem. The flights alone will cost about three thousand dollars."),
        ("W", "You could ask the finance director to approve extra funds. She approved a request from the sales team last month."),
        ("M", "Good idea. I'll send her an e-mail this afternoon with the trade show details.")],
     {"type": "table", "title": "Travel Budget Remaining (Quarter 3)", "columns": ["Department", "Remaining"],
      "rows": [["Sales", "$4,200"], ["Marketing", "$2,800"], ["Engineering", "$6,500"], ["Customer Support", "$1,100"]]}, [
        ("gist", 5, "What is the man planning?", ["A business trip to a trade show", "A new budget spreadsheet", "A meeting with the sales team", "A product launch in Tokyo"], [MN, MN, NS],
         "book flights for our team's trip to the Tokyo trade show", ["spreadsheet ใช้เช็กงบ", "sales team ถูกพูดถึงเป็นตัวอย่าง", "ไม่ได้กล่าวถึง"], None),
        ("detail", 6, "How much will the flights cost?", ["About $3,000", "About $1,100", "About $2,800", "About $4,200"], [NS, NS, NS],
         "The flights alone will cost about three thousand dollars", ["เป็นตัวเลขในตาราง", "เป็นตัวเลขในตาราง", "เป็นตัวเลขในตาราง"], None),
        ("graphic", 7, "Look at the graphic. Which department do the speakers most likely work in?", ["Sales", "Marketing", "Engineering", "Customer Support"], [MN, M, M],
         "the least money left → ตารางแสดง Customer Support เหลือน้อยสุด ($1,100)", ["sales team เป็นแผนกอื่นที่ได้รับอนุมัติ", "ไม่ใช่น้อยที่สุด", "มากที่สุด"], 3)]),
    ("health_clinic", [("M", "M", "US"), ("W", "F", "AU")], [
        ("M", "Hello, I'm calling to reschedule my dental check-up. It's on Thursday at ten."),
        ("W", "Certainly. May I have your name, please?"),
        ("M", "It's Robert Klein. I'm afraid I have to fly to Singapore for work that day."),
        ("W", "I see, Mr. Klein. Dr. Tan has an opening next Monday at four thirty, or Wednesday morning at nine."),
        ("M", "Monday at four thirty works better for me."),
        ("W", "Done. I'll send you a text message to confirm. Please remember to bring your new insurance card.")], None, [
        ("gist", 4, "Why is the man calling?", ["To change an appointment", "To book a flight", "To ask about insurance", "To cancel a delivery"], [AS, MN, NS],
         "calling to reschedule my dental check-up", ["เขาจะบินแต่ไม่ได้จองกับคลินิก", "บัตรประกันถูกพูดถึงตอนท้าย", "ไม่ได้กล่าวถึง"], None),
        ("reason_problem", 5, "Why can't the man come on Thursday?", ["He will be traveling for work.", "He is feeling sick.", "The dentist is on vacation.", "His insurance has expired."], [NS, NS, NS],
         "I have to fly to Singapore for work that day", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("next_action", 5, "What will the woman do next?", ["Send a text message", "Call Dr. Tan", "E-mail an insurance form", "Book a flight"], [NS, MN, AS],
         "I'll send you a text message to confirm", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ผู้ชายจะบิน"], None)]),
    ("technology_it", [("M", "M", "UK"), ("W", "F", "CA")], [
        ("M", "Priya, the company is switching to a new video-conferencing system next week. Have you tried it yet?"),
        ("W", "Only briefly. It looks easier to use, but I couldn't figure out how to share my screen."),
        ("M", "There's a training session for managers on Wednesday at three."),
        ("W", "Hmm, I'm presenting to the board at three on Wednesday."),
        ("M", "Then you could watch the recording afterward. IT is posting it on the intranet."),
        ("W", "Perfect. I'll do that on Thursday morning.")], None, [
        ("gist", 5, "What are the speakers mainly discussing?", ["A new video-conferencing system", "A board meeting agenda", "A problem with the intranet", "Hiring a new manager"], [MN, NS, NS],
         "switching to a new video-conferencing system", ["ประชุมบอร์ดถูกพูดถึงแต่ไม่ใช่หัวข้อ", "ไม่ได้กล่าวถึงปัญหา", "ไม่ได้กล่าวถึง"], None),
        ("detail", 5, "What does the woman say she could not do?", ["Share her screen", "Join a meeting", "Find the intranet", "Log in to the system"], [NS, NS, NS],
         "I couldn't figure out how to share my screen", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("implied_meaning", 6, "What does the woman imply when she says, \"I'm presenting to the board at three on Wednesday\"?", ["She cannot attend the training.", "She wants help with her presentation.", "The board meeting has been canceled.", "She has already completed the training."], [NS, CT, CT],
         "การอบรมเวลาเดียวกัน → ไปไม่ได้", ["ไม่ได้ขอความช่วยเหลือ", "ยังมีประชุม", "เธอเพิ่งลองแค่นิดหน่อย"], None)]),
    ("shipping_logistics", [("W", "F", "US"), ("M", "M", "AU")], [
        ("W", "Somchai, a customer in the north just placed a large order, and she needs it by tomorrow."),
        ("M", "Which city is she in?"),
        ("W", "Chiang Mai. Can we still put it on today's truck?"),
        ("M", "The Chiang Mai truck has already left. But we could put the order on the next truck and have our partner company transfer it from there."),
        ("W", "Will it still arrive tomorrow?"),
        ("M", "It should. I'll call the partner company now to arrange the transfer.")],
     {"type": "schedule", "title": "Truck Departures – Central Warehouse", "columns": ["Destination", "Departs"],
      "rows": [["Chiang Mai", "8:00 A.M."], ["Khon Kaen", "10:30 A.M."], ["Hat Yai", "1:00 P.M."], ["Pattaya", "3:30 P.M."]]}, [
        ("gist", 5, "What are the speakers mainly discussing?", ["How to deliver an urgent order", "A delay at a factory", "A new truck driver", "A complaint about damaged goods"], [NS, NS, NS],
         "ลูกค้าต้องการของพรุ่งนี้ จะส่งอย่างไร", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("detail", 5, "Where is the customer located?", ["In Chiang Mai", "In Khon Kaen", "In Hat Yai", "In Pattaya"], [NS, NS, NS],
         "Chiang Mai", ["อยู่ในตารางแต่ไม่ใช่เมืองลูกค้า", "อยู่ในตาราง", "อยู่ในตาราง"], None),
        ("graphic", 7, "Look at the graphic. When will the order most likely leave the warehouse?", ["8:00 A.M.", "10:30 A.M.", "1:00 P.M.", "3:30 P.M."], [CT, M, M],
         "รถไปเชียงใหม่ออกไปแล้ว → รถคันถัดไปคือ 10:30", ["รถคันนี้ออกไปแล้ว", "ไม่ใช่คันถัดไป", "ไม่ใช่คันถัดไป"], 1)]),
    ("hr_recruiting", [("M", "M", "CA"), ("W", "F", "UK"), ("M2", "M", "US")], [
        ("M", "Grace, Victor, thanks for joining. We need to decide on the new graphic designer today."),
        ("W", "I liked Anna Kim. Her portfolio was excellent, and she has experience with packaging design."),
        ("M2", "I agree she's talented, but she can't start until April, and our big product launch is in March."),
        ("M", "That's a concern. Didn't the other candidate say she could start immediately?"),
        ("W", "Yes, but she has much less experience. Why don't we offer Anna a short freelance contract for the launch until she can join full-time?"),
        ("M2", "That could work. I'll contact her this afternoon.")], None, [
        ("gist", 5, "What is the purpose of the meeting?", ["To choose a new employee", "To plan a launch party", "To review a packaging design", "To set a freelance budget"], [NS, MN, NS],
         "decide on the new graphic designer", ["การเปิดตัวสินค้าถูกพูดถึงเป็นเหตุผล", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("reason_problem", 6, "What concern is raised about Anna Kim?", ["She cannot start until April.", "Her portfolio is weak.", "She has no packaging experience.", "She asked for a high salary."], [CT, CT, NS],
         "she can't start until April", ["ตรงข้าม", "ตรงข้าม", "ไม่ได้กล่าวถึง"], None),
        ("next_action", 6, "What will one of the men do this afternoon?", ["Contact a candidate", "Review a portfolio", "Post a job advertisement", "Plan the product launch"], [NS, NS, NS],
         "I'll contact her this afternoon", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None)]),
    ("dining_catering", [("W", "F", "CA"), ("M", "M", "UK")], [
        ("W", "Hi, I'm organizing a lunch for forty people next Friday. Do you have a private room available?"),
        ("M", "Our private room only seats thirty, but we could reserve the whole back section of the main dining area for you."),
        ("W", "That should be fine. Most of our guests are coming from overseas, so we'd like to offer some local dishes."),
        ("M", "In that case, I'd recommend our Thai set menu. It includes six dishes and a dessert, and we can adjust the spice level."),
        ("W", "Sounds perfect. Could you e-mail me the menu and the price?"),
        ("M", "Of course. I'll send it within the hour.")], None, [
        ("gist", 4, "What is the woman doing?", ["Arranging a group lunch", "Applying for a job", "Complaining about a meal", "Booking a hotel room"], [NS, NS, NS],
         "organizing a lunch for forty people", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("detail", 5, "What does the man say about the private room?", ["It is too small for the group.", "It is being renovated.", "It is already booked.", "It is too expensive."], [NS, NS, NS],
         "only seats thirty (กลุ่มมี 40)", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("suggestion_request", 5, "What does the man recommend?", ["A Thai set menu", "A larger restaurant", "A different date", "A buffet lunch"], [NS, NS, NS],
         "I'd recommend our Thai set menu", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None)]),
    ("housing_property", [("M", "M", "US"), ("W", "F", "AU")], [
        ("M", "Hi, this is Mark Evans in apartment 7B. The kitchen sink has been leaking since last night."),
        ("W", "Oh no. Is there water on the floor?"),
        ("M", "A little. I've put a towel down, but it keeps dripping."),
        ("W", "Please turn off the water valve under the sink for now. Our plumber is at another building this morning, but he can come by around two."),
        ("M", "Two o'clock is fine, but I'll be at work. Can he let himself in?"),
        ("W", "Yes, if you sign the entry permission form. I'll e-mail it to you right now.")], None, [
        ("gist", 5, "Who most likely is the woman?", ["A property manager", "A plumber", "A neighbor", "A real estate agent"], [MN, NS, NS],
         "รับแจ้งปัญหาห้อง ส่งช่าง ส่งแบบฟอร์ม = ผู้จัดการอาคาร", ["ช่างคือคนที่จะมา", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("reason_problem", 5, "What problem does the man report?", ["A leaking sink", "A broken window", "A noisy neighbor", "A lost key"], [NS, NS, NS],
         "The kitchen sink has been leaking", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("next_action", 6, "What will the woman send the man?", ["A permission form", "A plumber's bill", "A new lease", "A spare key"], [NS, NS, NS],
         "I'll e-mail it [the entry permission form] to you right now", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None)]),
    ("entertainment_community", [("W", "F", "UK"), ("M", "M", "CA")], [
        ("W", "Are you going to the arts festival on Saturday?"),
        ("M", "Yes, I'm volunteering at the painting workshop in the afternoon."),
        ("W", "That sounds fun. I didn't know you painted."),
        ("M", "I've been taking classes for about two years now. The organizers needed extra helpers, so I signed up."),
        ("W", "Oh, I wanted to take my kids to that. Do they need to register?"),
        ("M", "They do, but registration is online, and it closes on Thursday. Children under twelve get in free."),
        ("W", "Great. I'll sign them up tonight."),
        ("M", "Wonderful. If you see me there, come over and say hello.")],
     {"type": "table", "title": "Riverside Arts Festival – Saturday Events", "columns": ["Event", "Location"],
      "rows": [["Jazz concert", "Main Stage"], ["Painting workshop", "Tent A"], ["Film screening", "Library Hall"], ["Food market", "North Lawn"]]}, [
        ("graphic", 6, "Look at the graphic. Where will the man be on Saturday afternoon?", ["Main Stage", "Tent A", "Library Hall", "North Lawn"], [M, M, M],
         "อาสาที่เวิร์กช็อปวาดภาพ → ตาราง: Tent A", ["คอนเสิร์ต", "ฉายภาพยนตร์", "ตลาดอาหาร"], 1),
        ("detail", 6, "What does the man say about children under twelve?", ["They can attend for free.", "They must come with a parent.", "They need to bring paint.", "They can register at the door."], [NS, NS, CT],
         "Children under twelve get in free", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ลงทะเบียนออนไลน์"], None),
        ("next_action", 6, "What will the woman do tonight?", ["Register her children online", "Volunteer at the festival", "Buy concert tickets", "Call the library"], [MN, NS, NS],
         "I'll sign them up tonight", ["ผู้ชายเป็นอาสา", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None)]),
    ("purchasing_orders", [("M", "M", "AU"), ("W", "F", "US")], [
        ("M", "Jenny, did you see the new quote from our paper supplier? They've raised their prices by fifteen percent."),
        ("W", "I saw it. That's a big jump. We order a lot of paper every month."),
        ("M", "I asked another supplier, Office Plus, for a quote. Theirs is about ten percent cheaper than what we're paying now."),
        ("W", "Their delivery times are a bit long, though."),
        ("M", "True, but we usually order two weeks in advance anyway."),
        ("W", "Fair point. Let's ask Office Plus for a few samples first. I'll call them this afternoon.")], None, [
        ("detail", 6, "By how much has the current supplier raised its prices?", ["Fifteen percent", "Ten percent", "Five percent", "Twenty percent"], [MN, NS, NS],
         "raised their prices by fifteen percent", ["ส่วนลดของเจ้าใหม่", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("implied_meaning", 7, "What does the man imply when he says, \"we usually order two weeks in advance anyway\"?", ["Slower delivery will not be a problem.", "They should order more often.", "The current supplier is too slow.", "Their orders are usually small."], [NS, NS, CT],
         "ตอบข้อกังวลเรื่องส่งช้า = ไม่เป็นปัญหา", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "สั่งกระดาษจำนวนมาก"], None),
        ("next_action", 6, "What will the woman do this afternoon?", ["Contact a supplier", "Place a large order", "Cancel a contract", "Visit a warehouse"], [NS, NS, NS],
         "I'll call them [Office Plus] this afternoon", ["ขอตัวอย่างก่อน", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None)]),
    ("manufacturing", [("W", "F", "CA"), ("M", "M", "UK")], [
        ("W", "Tom, the quality team found scratches on about five percent of the phone cases from line three."),
        ("M", "That's much higher than usual. Has anything changed on that line?"),
        ("W", "We started using a new cutting machine on Monday. I think the blades might not be set correctly."),
        ("M", "Then we should stop line three until a technician checks the machine."),
        ("W", "That will slow down our order for Lumen Electronics."),
        ("M", "I know, but sending damaged products would be worse. I'll call the client and explain the delay.")], None, [
        ("reason_problem", 6, "What problem has the quality team found?", ["Some products are scratched.", "A machine has broken down.", "An order went to the wrong client.", "Line three is understaffed."], [MN, NS, NS],
         "found scratches on about five percent of the phone cases", ["เครื่องตั้งค่าผิด ไม่ได้เสีย", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("suggestion_request", 7, "What does the man suggest?", ["Stopping a production line", "Buying a new machine", "Hiring more technicians", "Sending the products anyway"], [NS, NS, CT],
         "we should stop line three", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ตรงข้าม"], None),
        ("next_action", 7, "What will the man do next?", ["Call a client", "Adjust the blades himself", "Order new phone cases", "Train the quality team"], [NS, NS, NS],
         "I'll call the client and explain the delay", ["ช่างจะตรวจ", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None)]),
]

# ---------------------------------------------------------------- Part 4
# talk: (talk_type, domain, gender, accent, [script lines], graphic_or_None, [(qtype, level, question, [opts], [dts], rationale, [notes], keep)])
P4 = [
    ("telephone_message", "customer_service", "F", "US", [
        "Hello, this message is for Mr. Andrew Lee. This is Karen calling from Clearview Opticians.",
        "Your new glasses are ready, but there's one thing I need to mention.",
        "The thinner lenses you ordered were out of stock, so we used a standard lens instead, and we've refunded the price difference to your credit card.",
        "If you'd prefer to wait for the thinner lenses, they'll arrive in about ten days.",
        "You can pick up your glasses any weekday until seven P.M. Please call me back at 555-0190 to let me know what you'd like to do."], None, [
        ("speaker_or_audience", 5, "Where does the speaker work?", ["At an optician's shop", "At a bank", "At a pharmacy", "At a dental clinic"], [AS, NS, NS],
         "Clearview Opticians + glasses", ["credit card ถูกพูดถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("detail", 5, "What problem does the speaker mention?", ["Some lenses were out of stock.", "The glasses were damaged.", "A payment was declined.", "The shop will close early."], [NS, NS, NS],
         "The thinner lenses you ordered were out of stock", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("next_action_request", 5, "What does the speaker ask the listener to do?", ["Call her back", "Visit on Saturday", "Pay the price difference", "Choose new frames"], [CT, CT, NS],
         "Please call me back", ["มารับได้เฉพาะวันธรรมดา", "ร้านคืนเงินให้แล้ว", "ไม่ได้กล่าวถึง"], None)]),
    ("announcement", "travel_hotels", "M", "UK", [
        "Attention, passengers on Skyway Airlines Flight 482 to Seoul.",
        "Because of a technical check on the aircraft, this flight will now depart at four fifteen instead of two thirty.",
        "The flight will also depart from Gate 27 rather than Gate 12.",
        "We are sorry for this delay, and we will continue to update you as more information becomes available.",
        "To apologize for the inconvenience, we are offering each passenger a meal voucher worth fifteen dollars.",
        "Please show your boarding pass at the service desk next to Gate 12 to receive your voucher. Thank you for your patience."], None, [
        ("purpose", 5, "What is the purpose of the announcement?", ["To report a schedule change", "To announce a new route", "To introduce a crew member", "To advertise a duty-free sale"], [NS, NS, NS],
         "เปลี่ยนเวลาและประตูขึ้นเครื่อง", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("detail", 5, "Why has the flight been delayed?", ["The plane needs a technical check.", "The weather is bad.", "The crew arrived late.", "The airport is crowded."], [NS, NS, NS],
         "Because of a technical check on the aircraft", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("next_action_request", 6, "What are listeners asked to do to receive a voucher?", ["Show their boarding pass", "Go to Gate 27", "Call the airline", "Fill out a form"], [MN, NS, NS],
         "Please show your boarding pass at the service desk", ["ประตูขึ้นเครื่องใหม่ ไม่ใช่ที่รับคูปอง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None)]),
    ("broadcast_news", "technology_it", "F", "AU", [
        "In local news, the city council has announced that free Wi-Fi will be available in all twelve city parks starting next month.",
        "The project, which will cost about two million dollars, is part of the city's plan to support students and small businesses.",
        "Council member Ruth Okafor said the network will be fast enough for video calls.",
        "However, some residents have raised concerns about the cost, and the council will hold a public meeting at City Hall next Tuesday evening to answer questions.",
        "And now, here's Mike with the weather."], None, [
        ("detail", 5, "What will be available in city parks?", ["Free Internet access", "Outdoor offices", "Electric bicycles", "Food trucks"], [NS, NS, NS],
         "free Wi-Fi will be available in all twelve city parks", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("detail", 6, "According to the speaker, who is the project intended to help?", ["Students and small businesses", "Tourists visiting the city", "Workers in the city's parks", "Elderly residents of the city"], [NS, NS, MN],
         "to support students and small businesses", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ผู้อยู่อาศัยกังวลเรื่องค่าใช้จ่าย"], None),
        ("next_action_request", 6, "What will listeners most likely hear next?", ["A weather report", "A sports update", "An interview", "An advertisement"], [NS, NS, NS],
         "here's Mike with the weather", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None)]),
    ("advertisement", "housing_property", "M", "CA", [
        "Moving to a new home or office? Let Easy Move take the stress out of your next move.",
        "Our trained teams pack, transport, and unpack your belongings, and we even assemble your furniture at no extra cost.",
        "Whether you're moving across the street or across the country, our friendly staff will make sure everything arrives safely and on time.",
        "Every move is fully insured, so you don't have to worry about damage.",
        "This month only, customers who book online receive twenty percent off.",
        "Visit easymove dot com today to get a free quote in under five minutes."], None, [
        ("purpose", 5, "What is being advertised?", ["A moving service", "A furniture store", "An insurance company", "A cleaning company"], [MN, MN, NS],
         "Easy Move ขนย้ายของ", ["ประกอบเฟอร์นิเจอร์เป็นบริการเสริม", "มีประกันแต่ไม่ใช่บริษัทประกัน", "ไม่ได้กล่าวถึง"], None),
        ("detail", 6, "What does the company do at no extra cost?", ["Assemble furniture", "Clean the new home", "Store belongings", "Provide moving boxes"], [NS, NS, NS],
         "we even assemble your furniture at no extra cost", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("next_action_request", 6, "How can listeners get a discount?", ["By booking online", "By calling the office", "By moving on a weekday", "By buying insurance"], [NS, NS, CT],
         "customers who book online receive twenty percent off", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ประกันรวมอยู่แล้ว"], None)]),
    ("tour_guide", "manufacturing", "F", "UK", [
        "Welcome to the Golden Bean chocolate factory. My name is Emma, and I'll be your guide for the next hour.",
        "We'll start in the roasting room, where cocoa beans are heated to bring out their flavor, and then we'll see the machines that shape our chocolate bars.",
        "For safety reasons, please wear the hairnets and shoe covers you received at the entrance.",
        "Photography is allowed everywhere except the packaging area, because some of our designs haven't been released yet.",
        "At the end of the tour, you'll get to taste three new flavors."], None, [
        ("speaker_or_audience", 5, "Who most likely are the listeners?", ["Visitors on a factory tour", "New factory employees", "Chocolate shop owners", "Safety inspectors"], [NS, NS, AS],
         "guide for the next hour + tour", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "พูดถึงความปลอดภัยแต่ไม่ใช่ผู้ตรวจ"], None),
        ("detail", 6, "Why is photography not allowed in the packaging area?", ["Some designs have not been released.", "The machines are dangerous.", "The lights are too bright.", "The workers prefer privacy."], [NS, NS, NS],
         "because some of our designs haven't been released yet", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("detail", 6, "What will listeners do at the end of the tour?", ["Taste some new flavors", "Buy chocolate at a discount", "Watch a short video", "Meet the factory owner"], [NS, NS, NS],
         "you'll get to taste three new flavors", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None)]),
    ("meeting_excerpt", "marketing_sales", "M", "US", [
        "Thanks for coming, everyone. Let's start with our first-quarter results.",
        "As you can see, total sales were up compared with last year, and the East region did especially well thanks to the new shopping mall there.",
        "Online sales also grew, mostly because of the free delivery offer we introduced in January.",
        "However, one region had the lowest sales of all four, and that's where we need to focus.",
        "I'd like the regional managers there to prepare a plan to improve sales by the end of the month.",
        "I'll also be visiting their stores next week to talk with staff."],
     {"type": "chart", "title": "First-Quarter Sales by Region", "columns": ["Region", "Sales"],
      "rows": [["North", "$1.2 million"], ["South", "$0.8 million"], ["East", "$1.5 million"], ["West", "$0.6 million"]]}, [
        ("detail", 5, "Why did the East region do especially well?", ["A new shopping mall opened there.", "Prices were reduced there.", "More staff were hired there.", "A new manager was appointed there."], [NS, NS, NS],
         "thanks to the new shopping mall there", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("graphic", 7, "Look at the graphic. Which region will the speaker visit next week?", ["North", "South", "East", "West"], [M, M, MN],
         "ภูมิภาคที่ยอดขายต่ำสุด → ตาราง: West", ["ไม่ใช่ต่ำสุด", "ไม่ใช่ต่ำสุด", "ทำได้ดีที่สุด"], 3),
        ("next_action_request", 6, "What does the speaker ask the regional managers to do?", ["Prepare a plan", "Hire more staff", "Visit the East region", "Reduce their prices"], [NS, MN, NS],
         "prepare a plan to improve sales", ["ไม่ได้กล่าวถึง", "East ถูกพูดถึงเป็นตัวอย่างที่ดี", "ไม่ได้กล่าวถึง"], None)]),
    ("telephone_message", "hr_recruiting", "F", "CA", [
        "Hi, Mr. Nakamura, this is Olivia Grant from the human resources department at Brightway Logistics.",
        "I'm calling with good news. We'd like to offer you the position of warehouse supervisor.",
        "Before we send the official contract, we need a copy of your forklift license, which you mentioned in your interview. Could you e-mail it to me by Friday?",
        "Oh, and the start date we discussed, March third, is still fine with your future manager.",
        "If you have any questions about the contract or your benefits, you can reach me directly at extension 315.",
        "Congratulations, and I look forward to working with you."], None, [
        ("purpose", 5, "Why is the speaker calling?", ["To offer a job", "To schedule an interview", "To cancel a contract", "To change a start date"], [WT, NS, CT],
         "We'd like to offer you the position", ["สัมภาษณ์ไปแล้ว", "ไม่ได้กล่าวถึง", "วันเริ่มงานเหมือนเดิม"], None),
        ("next_action_request", 6, "What does the speaker ask Mr. Nakamura to send?", ["A copy of a license", "A signed contract", "A list of references", "A recent photo"], [WT, NS, NS],
         "we need a copy of your forklift license", ["สัญญาจะส่งให้ภายหลัง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("implied_meaning", 7, "What does the speaker imply when she says, \"the start date we discussed, March third, is still fine\"?", ["Mr. Nakamura does not need to change his plans.", "The start date has been moved.", "The manager has not decided yet.", "The contract must be signed on March third."], [CT, CT, NS],
         "วันเริ่มงานเดิมยังใช้ได้ = ไม่ต้องเปลี่ยนแผน", ["ตรงข้าม", "ผู้จัดการตกลงแล้ว", "ไม่ได้กล่าวถึง"], None)]),
    ("announcement", "dining_catering", "M", "AU", [
        "Good morning, everyone. This is a short announcement from the building management office.",
        "Starting today, Tuesday, the cafeteria on the ground floor will be closed for three days for renovation.",
        "During this time, lunch will be served in the conference hall on the third floor.",
        "Because there's less kitchen equipment in the hall, tomorrow's lunch special will be replaced with sandwiches.",
        "The renovation will give us a larger seating area and a new coffee counter, which many of you asked for in our recent survey.",
        "Please remember to return your trays to the tables at the back of the hall. We look forward to showing you the new cafeteria next week."],
     {"type": "table", "title": "Cafeteria Lunch Specials", "columns": ["Day", "Special"],
      "rows": [["Monday", "Green curry"], ["Tuesday", "Pasta salad"], ["Wednesday", "Fried rice"], ["Thursday", "Noodle soup"]]}, [
        ("speaker_or_audience", 5, "Who most likely is the speaker?", ["A building manager", "A chef", "A restaurant critic", "A conference organizer"], [AS, NS, MN],
         "from the building management office", ["พูดเรื่องอาหารแต่ไม่ใช่เชฟ", "ไม่ได้กล่าวถึง", "conference hall เป็นสถานที่"], None),
        ("detail", 5, "Where will lunch be served this week?", ["In a conference hall", "At a nearby restaurant", "In the lobby", "In the garden"], [NS, NS, NS],
         "lunch will be served in the conference hall", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("graphic", 7, "Look at the graphic. Which dish will not be served as planned?", ["Green curry", "Pasta salad", "Fried rice", "Noodle soup"], [WT, WT, WT],
         "วันนี้วันอังคาร → พรุ่งนี้วันพุธ = Fried rice ถูกเปลี่ยนเป็นแซนด์วิช", ["วันจันทร์ผ่านไปแล้ว", "เมนูวันนี้", "วันพฤหัส"], 2)]),
    ("speaker_introduction", "finance_budget", "F", "US", [
        "Good evening, and welcome to the third session of our small business finance series.",
        "Tonight's speaker is Dr. Helen Ward, who has spent twenty years helping restaurants and shops manage their cash flow.",
        "Before starting her own consulting firm, she worked as an advisor at the National Bank.",
        "She is also the author of a popular book on budgeting for new business owners.",
        "Dr. Ward will talk about simple ways to reduce costs without cutting staff.",
        "Please hold your questions until the end of her talk, when we'll have about twenty minutes for discussion. Please join me in welcoming Dr. Ward."], None, [
        ("purpose", 5, "What is the purpose of the talk?", ["To introduce a speaker", "To announce a new bank", "To open a restaurant", "To explain a tax law"], [MN, MN, NS],
         "Tonight's speaker is Dr. Helen Ward + welcoming", ["ธนาคารเป็นที่ทำงานเก่า", "ร้านอาหารเป็นลูกค้า", "ไม่ได้กล่าวถึง"], None),
        ("detail", 6, "Where did Dr. Ward work before starting her firm?", ["At a bank", "At a restaurant", "At a university", "At a government office"], [MN, NS, NS],
         "she worked as an advisor at the National Bank", ["เธอช่วยร้านอาหาร ไม่ได้ทำงานที่ร้าน", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None),
        ("next_action_request", 6, "What are listeners asked to do?", ["Wait until the end to ask questions", "Turn off their phones", "Sign up for the next session", "Write down their questions"], [NS, NS, NS],
         "Please hold your questions until the end", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], None)]),
    ("meeting_excerpt", "technology_it", "M", "UK", [
        "Before we finish, I want to update you on the new customer database.",
        "The software company has finished the installation, and staff training will begin next Monday.",
        "The new system will let us see each customer's full order history on one screen, which should make our work much faster.",
        "Each training session lasts two hours, and everyone must attend one before the old system is switched off at the end of the month.",
        "I know many of you are busy with year-end reports. But the old system won't be available after the thirtieth.",
        "So please sign up for a session on the intranet by this Friday."], None, [
        ("detail", 6, "When will staff training begin?", ["Next Monday", "This Friday", "At the end of the month", "On the thirtieth"], [MN, MN, MN],
         "staff training will begin next Monday", ["วันสุดท้ายของการลงชื่อ", "วันปิดระบบเก่า", "วันปิดระบบเก่า"], None),
        ("implied_meaning", 7, "What does the speaker imply when he says, \"the old system won't be available after the thirtieth\"?", ["Staff must complete the training this month.", "The reports should be finished early.", "The new database will be free to use.", "The installation has been delayed."], [AS, NS, CT],
         "ระบบเก่าจะหยุด → ต้องอบรมให้เสร็จก่อน (แม้จะยุ่ง)", ["ไม่ได้บอกให้ทำรายงานเร็วขึ้น", "ไม่ได้กล่าวถึง", "ติดตั้งเสร็จแล้ว"], None),
        ("next_action_request", 6, "What are listeners asked to do by Friday?", ["Sign up for a training session", "Finish their year-end reports", "Test the new database", "Switch off the old system"], [AS, NS, MN],
         "please sign up for a session on the intranet by this Friday", ["งานที่พวกเขากำลังยุ่ง", "ไม่ได้กล่าวถึง", "ระบบจะถูกปิดเอง"], None)]),
]


def group_items(groups, part, prefix, seed, sid):
    flat = [q for g in groups for q in g[-1]]
    fixed = {i: ABCD[q[7]] for i, q in enumerate(flat) if q[7] is not None}
    ks = key_plan(len(flat), ABCD, seed, fixed)
    out, n = [], 0
    for g in groups:
        dom = g[1] if part == 4 else g[0]
        its = []
        for (qt, lvl, q, opts, dts, rat, notes, keep) in g[-1]:
            o, k, dt, dn = place(opts, dts, notes, ks[n], ABCD, keep)
            it = base(f"{sid}-{n + 1:02d}", part, "listening", qt, lvl, dom, k, dt, rat, dn)
            it.update(question=q, options=o)
            its.append(it)
            n += 1
        out.append(its)
    return out


def build():
    # Part 1
    ks = key_plan(len(P1), ABCD, 1005)
    items = []
    for i, (qt, lvl, dom, acc, brief, opts, dts, rat, notes) in enumerate(P1):
        o, k, dt, dn = place(opts, dts, notes, ks[i], ABCD)
        it = base(f"P1-005-{i + 1:02d}", 1, "listening", qt, lvl, dom, k, dt, rat, dn)
        it.update(accent=acc, photo_brief=brief, photo=f"photos/P1-005-{i + 1:02d}.jpg", statements=o)
        items.append(it)
    save("part1/P1-005", {"set_id": "P1-005", "part": 1, "version": 1, "created": CREATED, "note": NOTE,
                          "audio": {"start_number": 1, "gap_after_item_sec": 5}, "items": items})
    # Part 2
    ks = key_plan(len(P2), ABC, 2004)
    items = []
    for i, (qt, lvl, dom, prompt, opts, dts, ind, ap, ar, rat, notes) in enumerate(P2):
        o, k, dt, dn = place(opts, dts, notes, ks[i], ABC)
        it = base(f"P2-004-{i + 1:02d}", 2, "listening", qt, lvl, dom, k, dt, rat, dn)
        it.update(prompt_text=prompt, responses=o, accent_prompt=ap, accent_response=ar, indirect_key=ind)
        items.append(it)
    save("part2/P2-004", {"set_id": "P2-004", "part": 2, "version": 1, "created": CREATED, "note": NOTE,
                          "audio": {"directions": "standard_part2", "gap_after_item_sec": 5, "start_number": 7}, "items": items})
    # Part 3
    its = group_items(P3, 3, "P3", 3003, "P3-003")
    convs = []
    for ci, ((dom, speakers, script, graphic, _), qs) in enumerate(zip(P3, its)):
        convs.append({"conv_id": f"P3-003-C{ci + 1:02d}", "domain": dom,
                      "speakers": [{"label": l, "gender": g, "accent": a} for l, g, a in speakers],
                      "script": [{"speaker": s, "text": t} for s, t in script], "graphic": graphic, "items": qs})
    save("part3/P3-003", {"set_id": "P3-003", "part": 3, "version": 1, "created": CREATED, "note": NOTE,
                          "audio": {"start_number": 32, "gap_after_question_sec": 8, "gap_after_graphic_question_sec": 12}, "conversations": convs})
    # Part 4
    its = group_items(P4, 4, "P4", 4003, "P4-003")
    talks = []
    for ti, ((tt, dom, g, a, lines, graphic, _), qs) in enumerate(zip(P4, its)):
        talks.append({"talk_id": f"P4-003-T{ti + 1:02d}", "talk_type": tt, "domain": dom, "speaker": {"gender": g, "accent": a},
                      "script": lines, "graphic": graphic, "items": qs})
    save("part4/P4-003", {"set_id": "P4-003", "part": 4, "version": 1, "created": CREATED, "note": NOTE,
                          "audio": {"start_number": 71, "gap_after_question_sec": 8, "gap_after_graphic_question_sec": 12}, "talks": talks})


if __name__ == "__main__":
    build()
