"""AB-003: ไปเรียนต่อ Full Mock, IELTS Academic style (Listening 40 in 4 sections + Reading 40 in 3 passages).
Multiple choice only (owner decision 2026-11-28). Written by EZPZ; not real IELTS material."""
import json
import random
from kr_common import item, ROOT

SID = "AB-003"
POOL = "course_mock"
YNNG = ["Yes", "No", "Not Given"]
TFNG = ["True", "False", "Not Given"]


def Q(qt, lvl, q, opts, rat, notes, trick, tl="narrow"):
    """4-option question; opts[0] is the key."""
    return (None, qt, lvl, "B2" if lvl <= 6 else "C1", q, opts, rat, notes, trick, tl)


def J(lvl, q, ki, rat, notes, trick, yn=False):
    """True/False/Not Given (or Yes/No/Not Given) statement; ki = index of the key."""
    return (None, "ynng" if yn else "tfng", lvl, "B2" if lvl <= 6 else "C1", q, YNNG if yn else TFNG, rat, notes, trick,
            "narrow", "keep", ki)


def key_plan(n, seed):
    rng = random.Random(seed)
    for _ in range(5000):
        ks = [("ABCD")[i % 4] for i in range(n)]
        rng.shuffle(ks)
        if all(not (ks[i] == ks[i + 1] == ks[i + 2]) for i in range(n - 2)):
            return ks
    raise RuntimeError("no plan")


NO = "ไม่ได้กล่าวถึง"

# ============================================================ LISTENING
# Section 1: conversation, everyday/social (homestay booking)
S1_SPK = [("Agent", "F", "UK"), ("Daniel", "M", "AU")]
S1A = [("Agent", "Good afternoon, Greenfield Homestay Services, Sarah speaking. How can I help?"),
       ("Daniel", "Hi. I'm starting a course at Westbridge University next month, and I'd like to find a homestay."),
       ("Agent", "Of course. Let me take some details first. What's your name?"),
       ("Daniel", "It's Daniel Forsythe."),
       ("Agent", "Could you spell the surname for me, please?"),
       ("Daniel", "Sure. F, O, R, S, Y, T, H, E."),
       ("Agent", "Thank you. And when will you arrive in the UK?"),
       ("Daniel", "My flight lands on the twelfth of September. Oh, actually, sorry, I changed it last week. It's the fourteenth now."),
       ("Agent", "The fourteenth of September. And how long would you like to stay with a family?"),
       ("Daniel", "Well, my course lasts a whole year, but I'd like to start with one term, that's about ten weeks, and then decide whether to move into a flat with some friends."),
       ("Agent", "That's very common. Now, our homestays range from a hundred and sixty to two hundred and forty pounds a week. Do you have a budget in mind?"),
       ("Daniel", "I was hoping to pay no more than two hundred."),
       ("Agent", "That's fine. Most of our families are in that range. Do you have any dietary requirements?"),
       ("Daniel", "I don't eat meat, but I'm happy to eat fish."),
       ("Agent", "So, no meat, but fish is fine. I'll note that down.")]
S1A_Q = [
    Q("spelling", 4, "How does the student spell his surname?", ["FORSYTHE", "FORSYTH", "FORSIGHT", "FOSYTHE"],
      "เขาสะกดว่า F-O-R-S-Y-T-H-E", ["ขาด E ตัวท้าย", "ออกเสียงคล้ายแต่สะกดต่าง", "ขาด R"], "ข้อสะกดชื่อ: จดทีละตัวอักษรตอนได้ยิน"),
    Q("date_correction", 5, "When will the student arrive?", ["14 September", "12 September", "4 September", "24 September"],
      "เปลี่ยนวันแล้ว: It's the fourteenth now", ["เป็นวันเดิมที่ยกเลิกไปแล้ว", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"],
      "IELTS ชอบให้แก้ข้อมูล: actually, sorry → คำตอบคือข้อมูลหลังคำนี้"),
    Q("detail", 5, "How long does the student want to stay with a family at first?",
      ["about ten weeks", "a full academic year", "around twenty weeks", "just four weeks"],
      "start with one term, that's about ten weeks", ["ระยะเวลาของคอร์ส ไม่ใช่โฮมสเตย์", NO, NO], "but I'd like... → ข้อมูลที่ต้องการจริงอยู่หลัง but"),
    Q("number", 4, "What is the most the student wants to pay per week?", ["£200", "£160", "£240", "£180"],
      "no more than two hundred", ["ราคาต่ำสุดของบริษัท", "ราคาสูงสุดของบริษัท", NO], "no more than = เพดาน"),
    Q("detail", 4, "Which food does the student avoid?", ["meat", "fish", "eggs", "rice"],
      "I don't eat meat", ["กินได้ (happy to eat fish)", NO, NO], "ฟัง don't ... but ... แยกสองอย่างให้ออก"),
]
S1B = [("Agent", "Right, I have two families near Westbridge that might suit you. The first is the Harper family. They live in Elmwood, which is about twenty-five minutes from the campus by bus."),
       ("Agent", "The second is the Okafor family in Southgate. That's further, around forty minutes, but they have a large garden and two teenage children."),
       ("Daniel", "I think I'd prefer to be closer to the university. I'll have quite a few early lectures."),
       ("Agent", "Then the Harpers would be better. They're a retired couple, and they've hosted students for over ten years."),
       ("Daniel", "That sounds great. Is there a bus at night? I might be studying late at the library."),
       ("Agent", "Yes, the number nine runs until midnight. Now, I should mention our airport pickup service. It isn't included in the weekly price. It's a one-off fee of forty-five pounds."),
       ("Daniel", "Forty-five? That's fine. I'd like to book it, because my flight arrives quite late."),
       ("Agent", "Good. Every room has a desk and Wi-Fi, and bed linen is provided, so you don't need to bring sheets. You will need your own towels, though."),
       ("Daniel", "OK, towels. Got it."),
       ("Agent", "Finally, to confirm the booking, we need a deposit of one week's rent. I'll email you a form this afternoon. Please send it back with a copy of your passport."),
       ("Daniel", "I will. Thanks very much for your help.")]
S1B_Q = [
    Q("number", 4, "How long does it take to get from the Harpers' house to the campus?",
      ["about 25 minutes", "about 40 minutes", "about 10 minutes", "about an hour"],
      "Elmwood ... about twenty-five minutes from the campus", ["เป็นเวลาของบ้าน Okafor", "10 คือจำนวนปีที่รับนักเรียน", NO],
      "มีสองบ้าน สองตัวเลข: จับคู่ตัวเลขกับชื่อบ้านให้ถูก"),
    Q("reason", 5, "Why does the student choose the Harper family?",
      ["He wants to live near the university.", "He would like a home with a garden.", "He wants to live with teenagers.", "Their weekly rent is lower."],
      "I'd prefer to be closer to the university", ["เป็นจุดเด่นของบ้าน Okafor", "เป็นจุดเด่นของบ้าน Okafor", NO],
      "I'd prefer... = เหตุผลของผู้พูด"),
    Q("detail", 5, "What is true about the airport pickup?",
      ["It costs £45 on top of the rent.", "It is included in the weekly price.", "It is only available in the day.", "It costs £45 every week."],
      "isn't included ... a one-off fee of forty-five pounds", ["ตรงข้าม isn't included", NO, "one-off = จ่ายครั้งเดียว ไม่ใช่ทุกสัปดาห์"],
      "one-off fee = ค่าใช้จ่ายครั้งเดียว"),
    Q("detail", 4, "What does the student need to bring?", ["towels", "bed sheets", "a desk lamp", "a Wi-Fi router"],
      "You will need your own towels", ["ทางบ้านมีให้ (bed linen is provided)", NO, "ห้องมี Wi-Fi อยู่แล้ว"], "though ท้ายประโยค = ข้อยกเว้น"),
    Q("next_action", 5, "What will the agent do this afternoon?",
      ["email a booking form", "send a bus timetable", "phone the Harper family", "post a receipt for the deposit"],
      "I'll email you a form this afternoon", [NO, NO, NO], "this afternoon → ฟังคำกริยาหลัง I'll"),
]
# Section 2: monologue, everyday/social (campus orientation)
S2_SPK = ("M", "UK")
S2A = ["Good morning, everyone, and welcome to Westbridge. My name's Tom, and I'm the student union's welfare officer. I'm going to give you a quick guide to the services you'll use most in your first few weeks.",
       "Let's start with the library. The main library is open twenty-four hours a day during term time, but the help desk is only staffed from nine in the morning until six in the evening. In the exam period, though, the desk stays open until ten at night.",
       "One thing new students often don't realise is that you can borrow laptops from the library for up to four hours at a time. You just need your student card.",
       "Next, the IT centre. You'll get your university email address when you enrol, but you won't be able to log in until you've completed the online safety course. It only takes about twenty minutes, so please do it this week.",
       "Moving on to health. Every student should register with the medical centre, which is next to the sports hall, not in the main building as the old maps show. Registration is free, and you can do it online.",
       "And if you're feeling stressed or homesick, our counselling service is completely confidential. You can book a session by phone, or simply drop in on Wednesday afternoons, when no appointment is needed."]
S2A_Q = [
    Q("time", 5, "When is the library help desk open during normal term time?",
      ["from 9 a.m. to 6 p.m.", "24 hours a day", "from 9 a.m. to 10 p.m.", "from 10 a.m. to 6 p.m."],
      "the help desk is only staffed from nine ... until six", ["เป็นเวลาของห้องสมุด ไม่ใช่โต๊ะบริการ", "เป็นเวลาช่วงสอบ", NO],
      "แยก library กับ help desk และ term time กับ exam period"),
    Q("detail", 4, "What can students borrow from the library for up to four hours?", ["laptops", "cameras", "study rooms", "reserved textbooks"],
      "you can borrow laptops ... for up to four hours", [NO, NO, NO], "up to four hours → ฟังคำนามก่อนหน้า"),
    Q("condition", 5, "Before students can use their university email, they must",
      ["complete an online safety course", "visit the IT centre in person", "pay their enrolment fees", "choose a new password"],
      "won't be able to log in until you've completed the online safety course", [NO, NO, NO], "not ... until = ต้องทำสิ่งนั้นก่อน"),
    Q("location", 5, "Where is the medical centre?", ["next to the sports hall", "in the main building", "opposite the library", "behind the student union"],
      "next to the sports hall, not in the main building", ["เป็นข้อมูลเก่าในแผนที่", NO, NO], "..., not ... = ข้อมูลหลัง not เป็นตัวลวง"),
    Q("detail", 5, "How can students see a counsellor without an appointment?",
      ["by going on a Wednesday afternoon", "by phoning the service first", "by emailing the welfare officer", "by visiting on a Monday morning"],
      "drop in on Wednesday afternoons, when no appointment is needed", ["โทรคือการจองนัด", NO, NO], "no appointment needed = drop in"),
]
S2B = ["Now, a few words about getting involved. The sports centre offers a free trial week, so you can try the classes before you buy a membership. A full-year membership costs ninety pounds, but if you join before the end of October, it's only sixty.",
       "There are over a hundred and fifty student clubs and societies. The Societies Fair takes place next Thursday in the Great Hall, not on Tuesday, as it says in your welcome pack. We had to move it because of a graduation ceremony.",
       "Many of you will want a part-time job. International students on a student visa can usually work up to twenty hours a week during term. The Careers Office runs a jobs board, and I'd strongly recommend going to one of their CV workshops first, because local employers expect a particular style of CV.",
       "Finally, money. If you have unexpected financial problems, the university has a hardship fund. You don't have to pay this money back, but you'll need to show bank statements from the last three months.",
       "Right, that's all from me. Next, Professor Clarke will talk to you about academic writing."]
S2B_Q = [
    Q("number", 5, "How much does a full-year sports membership cost for students who join early?", ["£60", "£90", "£150", "£20"],
      "if you join before the end of October, it's only sixty", ["ราคาปกติ", "150 คือจำนวนชมรม", "20 คือชั่วโมงทำงาน"], "but if... = ราคาพิเศษ"),
    Q("date_correction", 5, "When will the Societies Fair take place?",
      ["next Thursday", "next Tuesday", "at the end of October", "on Wednesday afternoon"],
      "next Thursday ... not on Tuesday", ["วันที่ผิดในเอกสาร", "เป็นกำหนดสมัครสมาชิกกีฬา", "เป็นเวลาของบริการให้คำปรึกษา"],
      "not ..., as it says = ข้อมูลเก่าที่ถูกแก้"),
    Q("reason", 5, "Why was the Societies Fair moved?",
      ["because of a graduation ceremony", "because the Great Hall was too small", "because of bad weather forecasts", "because of a sports competition"],
      "We had to move it because of a graduation ceremony", [NO, NO, NO], "because of → เหตุผล"),
    Q("advice", 5, "What does the speaker recommend before applying for a part-time job?",
      ["attending a CV workshop", "reading the visa rules online", "asking a tutor for a reference", "working fewer than 20 hours"],
      "I'd strongly recommend going to one of their CV workshops first", ["พูดถึงวีซ่าแต่ไม่ได้แนะนำ", NO, "20 ชั่วโมงเป็นข้อจำกัด ไม่ใช่คำแนะนำ"],
      "I'd strongly recommend → คำตอบ"),
    Q("condition", 5, "To receive money from the hardship fund, students must",
      ["show recent bank statements", "pay the money back within a year", "be a member of a society", "already have a part-time job"],
      "you'll need to show bank statements from the last three months", ["ตรงข้าม don't have to pay back", NO, NO], "you'll need to = เงื่อนไข"),
]
# Section 3: conversation, education (two students + tutor)
S3_SPK = [("Tutor", "F", "CA"), ("Maya", "F", "US"), ("Leo", "M", "UK")]
S3A = [("Tutor", "So, Maya, Leo, how's your project on community gardens going?"),
       ("Maya", "Quite well, I think. We've decided to focus on how gardens affect people's wellbeing, rather than on food production. There's already a lot of research on how much food they produce."),
       ("Tutor", "Good, that's a sensible choice. How are you collecting your data?"),
       ("Leo", "We were going to use an online questionnaire, but then we realised that many of the gardeners are elderly and don't use the internet much. So we're doing face-to-face interviews at three gardens instead."),
       ("Tutor", "That will take longer, but the data will be much richer. How many people have you interviewed so far?"),
       ("Maya", "Eighteen. We're aiming for thirty in total."),
       ("Tutor", "And what have you found?"),
       ("Leo", "The most surprising thing was that people hardly mentioned the fresh food. What they talked about most was meeting their neighbours, the social side of it."),
       ("Maya", "Yes, and several people said gardening had helped them recover after an illness, which we hadn't expected at all."),
       ("Tutor", "Interesting. Have you thought about the limitations of your study?"),
       ("Maya", "Well, the people we interviewed had all chosen to join a garden, so they probably had positive attitudes already."),
       ("Tutor", "Exactly. That's an important point to include in your discussion section.")]
S3A_Q = [
    Q("main_topic", 5, "What is the main focus of the students' project?",
      ["the effect of gardens on wellbeing", "how much food gardens can produce", "the cost of running a garden", "the history of community gardens"],
      "focus on how gardens affect people's wellbeing, rather than on food production", ["rather than = ไม่ได้เลือก", NO, NO],
      "A rather than B → คำตอบคือ A"),
    Q("reason", 6, "Why did the students change their method of collecting data?",
      ["Many gardeners rarely use the internet.", "Their questionnaire was far too long.", "Their tutor asked them to do interviews.", "Interviews take much less time."],
      "many of the gardeners are elderly and don't use the internet much", [NO, NO, "ตรงข้าม ติวเตอร์บอกว่า take longer"],
      "We were going to..., but... → เหตุผลอยู่หลัง but"),
    Q("number", 5, "How many interviews do the students plan to do altogether?", ["thirty", "eighteen", "three", "twelve"],
      "We're aiming for thirty in total", ["จำนวนที่ทำไปแล้ว", "จำนวนสวน", NO], "in total / altogether = ยอดรวมเป้าหมาย"),
    Q("detail", 6, "What did the gardeners talk about most?", ["meeting other people", "growing fresh food", "saving money on food", "getting more exercise"],
      "What they talked about most was meeting their neighbours", ["hardly mentioned = แทบไม่พูดถึง", NO, NO],
      "hardly = เกือบไม่ (ตัวลวงคือสิ่งที่ถูกปฏิเสธ)"),
    Q("limitation", 6, "What limitation of the study does Maya mention?",
      ["The participants already had positive views.", "The number of participants was too small.", "Some of the interviews were very short.", "All the gardens were in the same area."],
      "had all chosen to join a garden, so they probably had positive attitudes already", [NO, NO, NO], "positive attitudes = positive views (paraphrase)"),
]
S3B = [("Tutor", "Now, your presentation is on the twenty-third. How are you dividing up the work?"),
       ("Leo", "I'll present the methods and the results, and Maya will do the introduction and the conclusion."),
       ("Maya", "Actually, Leo, I think it'd be better if I did the results. I did most of the analysis, so I know the numbers better."),
       ("Leo", "Fair point. Then I'll do the introduction and the methods."),
       ("Tutor", "Good. What about visuals?"),
       ("Maya", "We'd like to use photos of the gardens, but some of the people we interviewed didn't want to be photographed."),
       ("Tutor", "Then use photos of the plants and the spaces, without people. You'll also need a chart for your interview results. A bar chart would be clearer than a pie chart here, because you're comparing several themes."),
       ("Leo", "OK. How long should the presentation be?"),
       ("Tutor", "Fifteen minutes, plus five minutes for questions. Most groups go over time, so practise with a timer at least twice."),
       ("Maya", "Should we give out a printed summary?"),
       ("Tutor", "There's no need for paper handouts. Just upload your slides to the course website afterwards.")]
S3B_Q = [
    Q("who", 6, "Who will present the introduction?", ["Leo", "Maya", "both students", "the tutor"],
      "Then I'll do the introduction and the methods (Leo)", ["แผนเดิมก่อนเปลี่ยน", NO, NO], "Actually = มีการเปลี่ยนแผน ฟังข้อสรุปสุดท้าย"),
    Q("problem", 5, "What problem do the students have with photographs?",
      ["Some interviewees did not want photos taken.", "Their photos were of poor quality.", "The gardens were closed for winter.", "They had forgotten to take a camera."],
      "some of the people we interviewed didn't want to be photographed", [NO, NO, NO], "but ... = ปัญหา"),
    Q("reason", 6, "Why does the tutor suggest using a bar chart?",
      ["It is clearer for comparing several themes.", "It is easier to make than a pie chart.", "The department requires bar charts.", "It takes up less space on a slide."],
      "would be clearer ... because you're comparing several themes", [NO, NO, NO], "because → เหตุผล"),
    Q("number", 5, "How long should the presentation itself last?", ["15 minutes", "20 minutes", "5 minutes", "25 minutes"],
      "Fifteen minutes, plus five minutes for questions", ["15+5 รวมเวลาถามตอบ", "เวลาถามตอบ", NO], "plus = บวกเพิ่ม (ระวังตัวเลขรวม)"),
    Q("next_action", 5, "What does the tutor want the students to do after the presentation?",
      ["upload their slides online", "hand out a printed summary", "practise with a timer", "email her their results"],
      "Just upload your slides to the course website afterwards", ["ตรงข้าม no need", "ทำก่อนนำเสนอ ไม่ใช่หลัง", NO], "afterwards = หลังนำเสนอ"),
]
# Section 4: academic lecture
S4_SPK = ("F", "AU")
S4A = ["Today I'd like to talk about bioluminescence, the ability of living things to produce light. On land it's quite rare; fireflies are probably the best-known example. But in the deep ocean, it's the rule rather than the exception.",
       "Scientists estimate that around seventy-five percent of the animals living between two hundred and a thousand metres below the surface can produce light.",
       "So how does it work? The light comes from a chemical reaction. A substance called luciferin reacts with oxygen, and the reaction is controlled by an enzyme. Interestingly, very little heat is produced, which is why it's sometimes called cold light.",
       "The colour of the light is usually blue or green. The reason is simple: blue-green light travels furthest in seawater, while red light is absorbed within the first few metres. In fact, most deep-sea animals can't see red light at all.",
       "Now, not every animal makes its own light. Some, such as certain squid, keep bacteria in special organs, and it's the bacteria that glow. The squid provides food and shelter, and in return it gets light. It's a classic example of a partnership that benefits both sides."]
S4A_Q = [
    Q("number", 5, "About what proportion of animals at 200 to 1,000 metres can produce light?",
      ["about three quarters", "about one quarter", "about half", "almost all of them"],
      "around seventy-five percent = three quarters", [NO, NO, NO], "75% = three quarters (ข้อสอบชอบเปลี่ยนรูปตัวเลข)"),
    Q("reason", 6, "Why is bioluminescence sometimes called 'cold light'?",
      ["It produces very little heat.", "It only occurs in cold water.", "It is usually blue, not red.", "It does not need any oxygen."],
      "very little heat is produced, which is why it's sometimes called cold light", [NO, "สีเป็นอีกประเด็นหนึ่ง", "ตรงข้าม ต้องใช้ oxygen"],
      "which is why = เหตุผลอยู่ก่อนหน้า"),
    Q("reason", 6, "Why is most deep-sea light blue or green?",
      ["That colour travels furthest in water.", "Those colours need the least energy.", "Red light attracts more predators.", "Luciferin is naturally blue in colour."],
      "blue-green light travels furthest in seawater", [NO, NO, NO], "The reason is simple: → คำตอบตามมา"),
    Q("detail", 6, "What does the lecturer say about red light?",
      ["Most deep-sea animals cannot see it.", "Many fish use it to find their food.", "It travels further than blue light.", "It is mainly produced by bacteria."],
      "most deep-sea animals can't see red light at all", [NO, "ตรงข้าม red ถูกดูดกลืนเร็ว", NO], "In fact, = ข้อมูลเสริมที่มักถูกถาม"),
    Q("detail", 6, "What is said about certain squid?",
      ["They use bacteria to produce light.", "They feed on glowing bacteria.", "They produce red light at night.", "They live near the sea surface."],
      "keep bacteria in special organs, and it's the bacteria that glow", ["หมึกให้อาหารแบคทีเรีย ไม่ได้กินแบคทีเรีย", NO, NO],
      "it's the bacteria that glow = แบคทีเรียเป็นตัวสร้างแสง"),
]
S4B = ["Let's move on to why animals produce light. There are three main uses. The first is finding food. The anglerfish, for example, has a glowing lure that hangs in front of its mouth and attracts smaller fish.",
       "The second is defence. Some shrimp, when they're attacked, release a cloud of glowing liquid, rather like an octopus releasing ink, which confuses the predator while the shrimp escapes.",
       "The third, and perhaps the cleverest, is camouflage. Many fish have lights on their bellies. When a predator looks up from below, the fish's shape would normally show up against the light coming from the surface. By matching that light, the fish becomes almost invisible. This is known as counter-illumination.",
       "Finally, a word on why this matters to us. Bioluminescent proteins have become important tools in medical research. Scientists attach them to cells, such as cancer cells, so they can watch how those cells grow and spread.",
       "And looking ahead, some researchers are even experimenting with glowing trees as a form of street lighting, although I have to say that is still a very long way from being practical."]
S4B_Q = [
    Q("purpose", 5, "How does the anglerfish use its light?", ["to attract its prey", "to frighten predators", "to find a partner", "to hide from larger fish"],
      "a glowing lure ... attracts smaller fish (= prey)", ["เป็นการใช้แสงของกุ้ง", NO, "เป็นการพรางตัวของปลาอื่น"], "The first is finding food → ตัวอย่างตามมา"),
    Q("purpose", 6, "Why do some shrimp release a glowing liquid?", ["to confuse an attacker", "to attract small fish", "to signal to other shrimp", "to light up the seabed"],
      "which confuses the predator while the shrimp escapes", ["เป็นการใช้แสงของ anglerfish", NO, NO], "defence → ป้องกันตัว"),
    Q("definition", 7, "What is counter-illumination?",
      ["matching the light from above with belly lights", "flashing lights to warn other fish of danger", "switching lights off when a predator is near", "copying the colour of the sea floor"],
      "lights on their bellies ... By matching that light, the fish becomes almost invisible", [NO, NO, NO],
      "This is known as → นิยามอยู่ก่อนหน้า"),
    Q("use", 6, "How are bioluminescent proteins used in medical research?",
      ["to watch how cells grow and spread", "to destroy cancer cells directly", "to light up hospital operating rooms", "to produce new types of medicine"],
      "so they can watch how those cells grow and spread", [NO, NO, NO], "so (that) they can = จุดประสงค์"),
    Q("opinion", 6, "What is the lecturer's view of glowing trees as street lights?",
      ["They are far from being practical.", "They will soon become common.", "They are too costly to test.", "They could harm the environment."],
      "still a very long way from being practical", ["ตรงข้าม", NO, NO], "although I have to say = ความเห็นผู้พูด"),
]

# ============================================================ READING
P1_TITLE = "The Return of the Night Train"
P1 = """Night trains, once a common way to travel across Europe, almost disappeared in the early 2000s. Between 2000 and 2015, dozens of overnight routes were closed as budget airlines offered cheap, fast alternatives and national rail companies decided that sleeper services were too expensive to run. Germany's national operator, Deutsche Bahn, ended its last sleeper trains in 2016, arguing that the service had been losing money for years.

Yet only a few years later, night trains are back. In December 2016, Austrian Federal Railways (ÖBB) took over several of the routes that Deutsche Bahn had abandoned and relaunched them under the name Nightjet. The decision surprised many observers, but it proved successful: by 2019, Nightjet was carrying around 1.5 million passengers a year, and the company has since ordered new trains.

Several factors explain this revival. The most frequently mentioned is concern about climate change. A passenger travelling from Vienna to Brussels by night train is responsible for a small fraction of the carbon emissions of the same journey by plane. In Sweden, the word flygskam, or 'flight shame', became popular in 2018 to describe the guilt some travellers feel about flying, and rail operators were quick to use the idea in their advertising.

However, environmental concern alone does not explain the trend. Many passengers say they choose night trains for practical reasons. A train that leaves in the evening and arrives in a city centre early the next morning saves the cost of a hotel night, and it avoids long security queues and the journey to and from airports, which are often far outside the city. For business travellers, arriving rested at 8 a.m. can be more valuable than a shorter journey time.

Governments have also played a part. The European Union declared 2021 the 'European Year of Rail', and several countries now support international routes with public money. France, which had cut most of its own sleeper services, reopened the Paris to Nice route in 2021 after a gap of four years.

Despite this enthusiasm, night trains face serious challenges. They are expensive to operate because each carriage carries far fewer passengers than a day train: a sleeping car with beds might hold thirty people, compared with eighty in a normal seated carriage. Staff must work through the night, and the trains spend much of the day standing still, which means that expensive equipment is not being used. In addition, every country has its own rules for electricity supply and signalling, so trains that cross several borders need special, more costly locomotives.

Ticket prices are another issue. A bed in a shared compartment can cost more than a flight on the same route, especially when airlines offer promotional fares. Some experts argue that until aviation fuel is taxed in the same way as the fuel used by trains, night trains will struggle to compete on price.

Still, operators remain optimistic. New designs aim to make better use of space; Nightjet's latest trains include 'mini cabins', small private pods for one person that are cheaper than a full compartment but more private than a seat. Whether such ideas can make night trains profitable in the long term remains to be seen, but for now, the sound of a sleeper train leaving a station in the evening has returned to many European cities."""
P1_Q = [
    J(5, "Deutsche Bahn stopped its sleeper services because they were not profitable.", 0,
      "the service had been losing money for years", ["ตรงกับบทความ", "บทความระบุเหตุผลไว้"], "losing money = not profitable → True"),
    J(5, "Most observers expected ÖBB's decision to relaunch night trains.", 1,
      "The decision surprised many observers", ["ขัดกับ surprised", "บทความพูดถึงเรื่องนี้"], "surprised ↔ expected → False"),
    J(6, "Nightjet carried more passengers in 2019 than Deutsche Bahn's sleeper trains did in 2015.", 2,
      "บทความไม่ได้ให้จำนวนผู้โดยสารของ Deutsche Bahn", ["ไม่มีข้อมูลยืนยัน", "ไม่มีข้อมูลขัดแย้ง"], "ต้องมีตัวเลขทั้งสองฝั่งจึงเทียบได้ → Not Given"),
    J(5, "Rail companies used the idea of 'flight shame' to promote their services.", 0,
      "rail operators were quick to use the idea in their advertising", ["ตรงกับบทความ", "บทความระบุไว้"], "advertising = promote → True"),
    J(6, "The Paris to Nice route was reopened with money from the European Union.", 2,
      "บทความบอกว่าเปิดใหม่ปี 2021 แต่ไม่ได้บอกว่าใครออกเงิน", ["ไม่มีข้อมูลยืนยัน", "ไม่มีข้อมูลขัดแย้ง"],
      "EU ถูกพูดถึงในประโยคก่อนหน้า แต่ไม่ได้โยงกับเส้นทางนี้ → Not Given"),
    J(5, "A sleeping car can carry more passengers than a normal seated carriage.", 1,
      "thirty people, compared with eighty in a normal seated carriage", ["ขัดกับตัวเลข 30 < 80", "บทความให้ตัวเลขไว้"], "30 < 80 → False"),
    Q("cause", 5, "What was one reason for the decline of night trains?",
      ["Budget airlines offered cheaper options.", "Passengers complained about comfort.", "New safety rules were introduced.", "Old tracks needed costly repairs."],
      "budget airlines offered cheap, fast alternatives", [NO, NO, NO], "ย่อหน้า 1: as = because"),
    Q("detail", 5, "Which practical advantage of night trains does the writer mention?",
      ["Travellers save the cost of a hotel.", "Trains are faster than planes.", "Tickets can be changed for free.", "Trains offer better internet access."],
      "saves the cost of a hotel night", ["ตรงข้าม shorter journey time เป็นของเครื่องบิน", NO, NO], "practical reasons → ย่อหน้า 4"),
    Q("reason", 6, "Why might business travellers prefer night trains?",
      ["They arrive rested early in the morning.", "Their companies pay for first class.", "They can hold meetings on board.", "Night trains are always cheaper."],
      "arriving rested at 8 a.m. can be more valuable", [NO, NO, "ขัดกับย่อหน้า 7 ที่ว่าตั๋วอาจแพงกว่า"], "For business travellers → ประโยคเดียวกัน"),
    Q("cause", 6, "Why are night trains expensive to operate?",
      ["Each carriage carries relatively few people.", "They use more fuel than day trains do.", "Most of their tickets are sold online.", "They travel more slowly than day trains."],
      "each carriage carries far fewer passengers than a day train", [NO, NO, NO], "expensive to operate because → ประโยคเดียวกัน"),
    Q("cause", 6, "Why do trains that cross several borders cost more?",
      ["Countries use different technical systems.", "Each country charges a border tax.", "Staff must change at every border.", "Passengers need extra security checks."],
      "every country has its own rules for electricity supply and signalling", [NO, NO, NO], "In addition, ... so → เหตุและผล"),
    Q("opinion", 7, "What do some experts say would help night trains compete on price?",
      ["taxing aviation fuel like train fuel", "removing beds from sleeping cars", "reducing the number of night staff", "offering more promotional fares"],
      "until aviation fuel is taxed in the same way as the fuel used by trains", [NO, NO, "promotional fares เป็นของสายการบิน"],
      "until ... will struggle = ต้องเกิดสิ่งนี้ก่อน"),
    Q("definition", 5, "What are the 'mini cabins' on Nightjet's newest trains?",
      ["private spaces for one traveller", "small cafés on board the train", "shared rooms for four people", "storage areas for luggage"],
      "small private pods for one person", [NO, NO, NO], "คำในเครื่องหมายคำพูด → นิยามอยู่หลังจุลภาค"),
]

P2_TITLE = "Cooling the City"
P2 = """A. On a hot summer afternoon, the centre of a large city can be several degrees warmer than the countryside around it. This effect, known as the urban heat island, was first described in the early nineteenth century by Luke Howard, an amateur scientist who recorded temperatures in and around London. Today, measurements show that the difference can reach 10°C at night, when the countryside cools quickly but city streets continue to release the heat they have stored during the day.

B. The causes are well understood. Dark surfaces such as asphalt roads and roofs absorb most of the sunlight that falls on them, rather than reflecting it. Concrete and brick store this heat and release it slowly. Tall buildings trap warm air and reduce wind, while air conditioners, vehicles and factories add heat of their own. At the same time, cities have far less vegetation than rural areas, so they lose the cooling effect that plants provide when water evaporates from their leaves.

C. Higher temperatures are not just uncomfortable. During the European heatwave of 2003, an estimated 70,000 people died, many of them elderly people living alone in city apartments. Heat also increases energy use, as more people switch on air conditioning, which in turn releases more heat into the streets. It worsens air quality too, because the chemical reactions that produce ground-level ozone happen faster in warm conditions.

D. One of the simplest responses is to change the colour of surfaces. Painting roofs white or covering them with special reflective coatings can lower roof temperatures by as much as 30°C on a sunny day and reduce the energy needed to cool the building below. In Los Angeles, the city has experimented with coating streets in a light grey material; early results showed surface temperatures falling by about 6°C, although some residents complained about glare from the brighter roads.

E. Plants offer another solution. Trees provide shade and cool the air through evaporation, and studies in several cities have found that streets with a full tree canopy can be several degrees cooler than similar streets without trees. Green roofs, which are covered with soil and plants, also help, and they bring additional benefits: they absorb rainwater, which reduces flooding, and they provide a habitat for insects and birds. Their main disadvantages are cost and weight, as many older buildings cannot support them without structural work.

F. Experts agree, however, that no single measure is enough. Singapore, one of the most densely populated cities in the world, has combined several strategies, including strict rules on the amount of greenery that new developments must include and detailed computer models that show how wind moves between buildings. Planners there use these models to decide where to place new towers so that they block as little breeze as possible. Such approaches require long-term planning, but they suggest that cities can be designed to stay cooler, even as the climate warms."""
H = {"i": "The origin of a scientific observation", "ii": "Why cities trap heat", "iii": "The human and environmental costs of heat",
     "iv": "Changing surfaces to reflect sunlight", "v": "The benefits and drawbacks of greenery", "vi": "Combining approaches through planning",
     "vii": "The rising cost of air conditioning", "viii": "Why rural areas are getting warmer", "ix": "Complaints from city residents",
     "x": "Preventing floods in older buildings"}


def head(par, lvl, keys, rat, notes, trick):
    return Q("heading", lvl, f"Which heading best fits paragraph {par}?", [H[k] for k in keys], rat, notes, trick, "strategy")


P2_Q = [
    head("B", 5, ["ii", "vii", "i", "viii"], "B อธิบายสาเหตุทั้งหมด (The causes are well understood)",
         ["แอร์เป็นแค่ 1 สาเหตุ ไม่ได้พูดเรื่องราคา", "เป็นใจความของ A", "ไม่ได้กล่าวถึง"], "ประโยคแรกของย่อหน้าบอกใจความ"),
    head("C", 6, ["iii", "ii", "vii", "iv"], "C: ผู้เสียชีวิต พลังงาน คุณภาพอากาศ = ผลเสีย",
         ["เป็นใจความของ B", "แอร์เป็นรายละเอียดย่อย", "เป็นใจความของ D"], "not just uncomfortable → ผลกระทบหลายด้าน"),
    head("D", 5, ["iv", "v", "vi", "ix"], "D: ทาสีหลังคา/ถนนให้สะท้อนแสง",
         ["เป็นใจความของ E", "เป็นใจความของ F", "เสียงบ่นเป็นรายละเอียดท้ายย่อหน้า"], "อย่าเลือกหัวข้อที่เป็นแค่รายละเอียดเดียว"),
    head("E", 6, ["v", "iv", "x", "ii"], "E: ข้อดี (ร่มเงา น้ำฝน ที่อยู่สัตว์) และข้อเสีย (ราคา น้ำหนัก) ของพืช",
         ["เป็นใจความของ D", "น้ำท่วมเป็นข้อดีย่อยข้อหนึ่ง", "เป็นใจความของ B"], "benefits ... disadvantages → หัวข้อต้องครอบคลุมทั้งสองด้าน"),
    head("F", 6, ["vi", "vii", "v", "viii"], "F: no single measure is enough + Singapore วางแผนหลายทาง",
         [NO, "เป็นใจความของ E", NO], "however ต้นย่อหน้า = เปลี่ยนประเด็นสู่ข้อสรุป"),
    Q("detail", 5, "According to paragraph A, when is the temperature difference greatest?",
      ["at night", "around midday", "in the early morning", "during winter"],
      "the difference can reach 10°C at night", ["ย่อหน้าพูดถึงบ่ายร้อนแต่ไม่ใช่จุดที่ต่างที่สุด", NO, NO], "scan ตัวเลข 10°C → ประโยคเดียวกัน"),
    Q("process", 6, "According to paragraph B, how do plants cool the air?",
      ["Water evaporates from their leaves.", "They reflect sunlight into the sky.", "They block the wind between buildings.", "They absorb heat from the roads."],
      "the cooling effect that plants provide when water evaporates from their leaves", ["การสะท้อนแสงเป็นเรื่องของพื้นผิว", "ตึกสูงต่างหากที่บังลม", NO],
      "when → อธิบายวิธี"),
    Q("detail", 6, "What does the writer say about air conditioning in paragraph C?",
      ["It adds more heat to the streets.", "It caused most deaths in 2003.", "It helps reduce ground-level ozone.", "It is rarely used in Europe."],
      "which in turn releases more heat into the streets", [NO, "ozone เพิ่มขึ้นเพราะความร้อน", NO], "in turn = วงจรที่ทำให้แย่ลง"),
    Q("problem", 6, "What problem with the light grey streets in Los Angeles is mentioned?",
      ["Some residents disliked the glare.", "The coating wore away very quickly.", "Temperatures did not fall at all.", "The material was too expensive."],
      "some residents complained about glare from the brighter roads", [NO, "ตรงข้าม ลดลงประมาณ 6°C", NO], "although → ข้อเสีย"),
    Q("number", 5, "On a sunny day, reflective roof coatings can reduce roof temperatures by as much as ______.",
      ["30°C", "6°C", "10°C", "3°C"], "lower roof temperatures by as much as 30°C", ["เป็นตัวเลขของถนนใน LA", "เป็นความต่างเมือง-ชนบท", NO],
      "as much as = ค่าสูงสุด ตัวเลขอื่นเป็นของเรื่องอื่น"),
    Q("detail", 6, "Besides cooling, green roofs help to ______.",
      ["reduce flooding", "lower building costs", "reduce glare from roads", "make buildings lighter"],
      "they absorb rainwater, which reduces flooding", ["ตรงข้าม ราคาเป็นข้อเสีย", "glare เป็นเรื่องของถนนใน D", "ตรงข้าม น้ำหนักเป็นข้อเสีย"],
      "additional benefits: → รายการคำตอบ"),
    Q("cause", 6, "Many older buildings cannot have green roofs because ______.",
      ["they are unable to support the weight", "their roofs are not flat enough", "they are too far from parks", "local laws do not allow it"],
      "many older buildings cannot support them without structural work", [NO, NO, NO], "weight + support → ประโยคสุดท้ายของ E"),
    Q("purpose", 6, "In Singapore, computer models are used to decide ______.",
      ["where to place new tall buildings", "how many trees each street needs", "which roofs should be painted white", "when to switch on street fountains"],
      "decide where to place new towers so that they block as little breeze as possible", ["กฎเรื่องพืชเป็นอีกมาตรการ", NO, NO],
      "towers = tall buildings (paraphrase)"),
]

P3_TITLE = "The Bilingual Brain"
P3 = """For much of the twentieth century, raising a child with two languages was widely considered a risk. Early studies, many of them conducted in the 1920s, reported that bilingual children scored lower on intelligence tests than their monolingual peers, and parents were often advised to choose one language and abandon the other. In retrospect, these studies were deeply flawed. Many tested children in a language they did not speak well, and they rarely took account of the fact that the bilingual children often came from poorer immigrant families with fewer educational opportunities.

The picture began to change in 1962, when Elizabeth Peal and Wallace Lambert, two researchers in Montreal, compared bilingual and monolingual children who were matched for social background. To their surprise, the bilingual group performed better on a range of tests, particularly those that required mental flexibility. Their study marked a turning point, and over the following decades researchers began to look not for the costs of bilingualism but for its possible benefits.

Much of this later research has focused on what psychologists call executive function: the set of mental skills that allow us to plan, switch between tasks and ignore distractions. The theory is straightforward. Because both of a bilingual person's languages are active in the brain at all times, the speaker must constantly suppress the language that is not needed. This continuous practice, it is argued, strengthens the brain's general control system. In a well-known experiment, Ellen Bialystok and her colleagues in Toronto found that bilingual children were faster than monolingual children at sorting cards by one rule and then switching to another.

Perhaps the most striking claim concerns ageing. In a 2007 study of patients at a memory clinic, Bialystok's team found that bilingual patients had developed symptoms of dementia around four years later, on average, than monolingual patients. The researchers did not suggest that bilingualism prevents the disease; rather, they proposed that a lifetime of managing two languages builds up a 'cognitive reserve' that allows the brain to keep functioning despite damage.

In recent years, however, this optimistic view has come under attack. A number of large studies have failed to find any executive-function advantage at all. In 2015, a team led by Kenneth Paap reviewed the evidence and concluded that the advantage either does not exist or appears only under very specific conditions. Critics have also pointed to a problem known as publication bias: studies that find a positive effect are more likely to be published than those that find nothing, which can make an effect appear stronger than it really is. One analysis of conference presentations found that studies supporting a bilingual advantage were far more likely to appear later in journals than those that did not.

How can such contradictory results be explained? One possibility is that 'bilingual' is too broad a category. A child who uses two languages every day at home differs greatly from an adult who learned a second language at school and rarely uses it. The age at which a language is learned, how often each language is used, and whether speakers switch between languages in the same conversation may all affect the results. Studies that treat bilinguals as a single group may therefore hide real differences.

In my view, the debate has been distorted by the search for a simple headline. Whether or not bilingualism makes people better at sorting cards, its practical value is not in doubt: two languages open access to two cultures, two job markets and, often, a closer relationship with family members. Parents who are deciding whether to raise their children bilingually should not wait for psychologists to settle the argument. The evidence that bilingualism harms children's development, which once seemed so convincing, has long since disappeared, and that, surely, is the most important finding of all."""
P3_Q = [
    J(6, "The early studies of bilingual children were reliable.", 1,
      "In retrospect, these studies were deeply flawed", ["ขัดกับ deeply flawed", "ผู้เขียนแสดงความเห็นไว้ชัด"], "flawed ↔ reliable → No", yn=True),
    J(6, "The study by Peal and Lambert changed the direction of research.", 0,
      "Their study marked a turning point ... began to look ... for its possible benefits", ["ตรงกับบทความ", "บทความระบุไว้"],
      "turning point = changed direction → Yes", yn=True),
    J(7, "Bialystok's 2007 study included patients from several different countries.", 2,
      "บทความบอกแค่ว่าเป็นผู้ป่วยในคลินิกความจำ ไม่ได้บอกประเทศ", ["ไม่มีข้อมูลยืนยัน", "ไม่มีข้อมูลขัดแย้ง"],
      "รายละเอียดที่บทความไม่ได้ให้ → Not Given", yn=True),
    J(6, "Publication bias may make the bilingual advantage seem larger than it really is.", 0,
      "can make an effect appear stronger than it really is", ["ตรงกับบทความ", "บทความอธิบายไว้"], "appear stronger = seem larger → Yes", yn=True),
    J(7, "Parents should delay their decision until researchers reach agreement.", 1,
      "should not wait for psychologists to settle the argument", ["ขัดกับ should not wait", "ผู้เขียนแสดงความเห็นไว้ชัด"],
      "In my view → ย่อหน้าสุดท้าย คือความเห็นผู้เขียน", yn=True),
    Q("cause", 6, "Why were the early studies of bilingual children flawed?",
      ["Children were often tested in a weak language.", "The tests were much too easy for most children.", "Too few children took part in each study.", "Only very young children were ever tested."],
      "Many tested children in a language they did not speak well", [NO, NO, NO], "did not speak well = weak language (paraphrase)"),
    Q("method", 7, "What did Peal and Lambert do differently from earlier researchers?",
      ["They matched the groups for social background.", "They tested the children in both languages.", "They studied adults as well as children.", "They used much larger groups of children."],
      "compared ... children who were matched for social background", [NO, NO, NO],
      "เทียบกับข้อบกพร่องในย่อหน้า 1 (poorer families) → สิ่งที่แก้"),
    Q("process", 7, "According to the theory, how do bilinguals develop stronger control skills?",
      ["by constantly suppressing one language", "by studying grammar rules more often", "by learning new words more quickly", "by translating between their languages"],
      "the speaker must constantly suppress the language that is not needed. This continuous practice ... strengthens", [NO, NO, NO],
      "This continuous practice → ย้อนกลับไปดูประโยคก่อนหน้า"),
    Q("finding", 6, "What did the 2007 study find?",
      ["Bilingual patients showed symptoms about four years later.", "Bilingual patients recovered from dementia more quickly.", "Bilingual patients had less damage to the brain.", "Bilingual patients forgot their second language first."],
      "bilingual patients had developed symptoms of dementia around four years later", [NO, "ตรงข้าม ยังมีความเสียหายแต่ทำงานได้ (despite damage)", NO],
      "scan 2007 → ตัวเลข four years"),
    Q("finding", 7, "What did Paap's 2015 review conclude about the advantage?",
      ["It is either absent or very limited.", "It grows stronger as people age.", "It was invented by earlier researchers.", "It appears only in young children."],
      "either does not exist or appears only under very specific conditions", [NO, NO, NO], "either ... or ... = สรุปสองทาง"),
    Q("finding", 7, "The analysis of conference presentations suggested that ______.",
      ["positive results were more likely to be published", "most studies were presented far too early", "negative results were usually more reliable", "few researchers attended the conferences"],
      "studies supporting a bilingual advantage were far more likely to appear later in journals", [NO, NO, NO],
      "appear in journals = be published (paraphrase)"),
    Q("opinion", 7, "According to the writer, the term 'bilingual' may be ______.",
      ["too general to be useful in research", "too difficult for children to understand", "used only for people born abroad", "less common than it once was"],
      "'bilingual' is too broad a category", [NO, NO, NO], "too broad = too general"),
    Q("detail", 7, "Factors that may affect the results of studies include ______.",
      ["how often each language is used", "the income level of each family", "the number of brothers and sisters", "the type of school a child attends"],
      "how often each language is used ... may all affect the results", ["รายได้ถูกพูดถึงในย่อหน้า 1 ไม่ใช่ปัจจัยในย่อหน้านี้", NO, NO],
      "รายการ 3 อย่างในย่อหน้า 6: อายุที่เรียน ความถี่ การสลับภาษา"),
    Q("opinion", 7, "The writer believes the most important finding is that ______.",
      ["bilingualism does not harm children's development", "bilinguals are better at sorting cards", "bilingual adults find jobs more easily", "learning languages prevents dementia"],
      "The evidence that bilingualism harms children's development ... has long since disappeared, ... the most important finding",
      ["ผู้เขียนบอกว่าไม่ใช่ประเด็นหลัก (Whether or not)", "เป็นประโยชน์ที่พูดถึงแต่ไม่ใช่ the most important finding", "ขัดกับย่อหน้า 4 (did not suggest ... prevents)"],
      "the most important finding of all → ประโยคสุดท้าย"),
]

# ============================================================ BUILD
LISTEN = [
    ("Section 1", "conv", "S1A", S1_SPK, S1A, S1A_Q), ("Section 1", "conv", "S1B", S1_SPK, S1B, S1B_Q),
    ("Section 2", "talk", "S2A", S2_SPK, S2A, S2A_Q), ("Section 2", "talk", "S2B", S2_SPK, S2B, S2B_Q),
    ("Section 3", "conv", "S3A", S3_SPK, S3A, S3A_Q), ("Section 3", "conv", "S3B", S3_SPK, S3B, S3B_Q),
    ("Section 4", "talk", "S4A", S4_SPK, S4A, S4A_Q), ("Section 4", "talk", "S4B", S4_SPK, S4B, S4B_Q),
]
READ = [("Passage 1", P1_TITLE, P1, P1_Q), ("Passage 2", P2_TITLE, P2, P2_Q), ("Passage 3", P3_TITLE, P3, P3_Q)]
SECTIONS_META = [
    {"label": "Section 1", "part": 1, "groups": ["AB-003-S1A", "AB-003-S1B"], "lessons": ["A07"],
     "tip": "บทสนทนาเรื่องชีวิตประจำวัน (จองโฮมสเตย์) ระวังการแก้ข้อมูล เช่น actually, sorry",
     "intro": ["Section 1. You will hear a telephone conversation between a student and an agent at a homestay company. First, you have some time to look at questions 1 to 5.",
               "Before you hear the rest of the conversation, you have some time to look at questions 6 to 10."]},
    {"label": "Section 2", "part": 2, "groups": ["AB-003-S2A", "AB-003-S2B"], "lessons": ["A06", "A07"],
     "tip": "ผู้พูดคนเดียว แนะนำบริการในมหาวิทยาลัย ฟังสถานที่ เวลา และเงื่อนไข",
     "intro": ["Section 2. You will hear a student union officer talking to new students. First, you have some time to look at questions 11 to 15.",
               "Now look at questions 16 to 20."]},
    {"label": "Section 3", "part": 3, "groups": ["AB-003-S3A", "AB-003-S3B"], "lessons": ["A08"],
     "tip": "นักศึกษา 2 คนคุยกับอาจารย์เรื่องโปรเจกต์ ฟังว่าใครพูดอะไร และข้อสรุปสุดท้าย",
     "intro": ["Section 3. You will hear two students, Maya and Leo, talking to their tutor about a research project. First, you have some time to look at questions 21 to 25.",
               "Now look at questions 26 to 30."]},
    {"label": "Section 4", "part": 4, "groups": ["AB-003-S4A", "AB-003-S4B"], "lessons": ["A06"],
     "tip": "เลกเชอร์วิชาการ ฟัง signposts (The first..., Moving on..., Finally...) เพื่อตามโครงเรื่อง",
     "intro": ["Section 4. You will hear part of a lecture about bioluminescence in the ocean. First, you have some time to look at questions 31 to 35.",
               "Now look at questions 36 to 40."]},
]
READ_META = [
    {"label": "Passage 1", "part": 5, "groups": ["AB-003-RD1"], "lessons": ["A02", "A03"], "advice_min": 17},
    {"label": "Passage 2", "part": 6, "groups": ["AB-003-RD2"], "lessons": ["A02", "A04"], "advice_min": 20},
    {"label": "Passage 3", "part": 7, "groups": ["AB-003-RD3"], "lessons": ["A03", "A05"], "advice_min": 23},
]


def main():
    four = sum(1 for *_, qs in LISTEN for t in qs) + sum(1 for *_, qs in READ for t in qs if len(t) <= 10)
    ks = iter(key_plan(four, 303))
    n = 0

    def mk(t, section):
        nonlocal n
        n += 1
        keep = len(t) > 10
        d = item(f"{SID}-{n:02d}", section, t[:4] + (None,) + t[5:], "A" if keep else next(ks), pool=POOL)
        d["question"], d["n"] = t[4], n
        return d

    convs, talks = [], []
    for label, kind, tag, spk, script, qs in LISTEN:
        gid = f"{SID}-{tag}"
        its = [mk(t, "listening") for t in qs]
        if kind == "conv":
            convs.append({"conv_id": gid, "section_label": label, "domain": "education",
                          "speakers": [{"label": l, "gender": g, "accent": a} for l, g, a in spk],
                          "script": [{"speaker": s, "text": x} for s, x in script], "graphic": None, "items": its})
        else:
            talks.append({"talk_id": gid, "section_label": label, "talk_type": "lecture", "domain": "education",
                          "speaker": {"gender": spk[0], "accent": spk[1]}, "script": script, "graphic": None, "items": its})
    sets = []
    for gi, (label, title, body, qs) in enumerate(READ):
        sets.append({"group_id": f"{SID}-RD{gi + 1}", "section": "rd", "section_label": label,
                     "passages": [{"passage_type": "article", "title": title, "body": body}], "items": [mk(t, "rd") for t in qs]})
    data = {"set_id": SID, "exam": "ielts_academic_style", "version": 1, "created": "2026-11-28", "minutes": 60,
            "pass_items": 52, "sections": [["listening", "Listening"], ["rd", "Reading"]],
            "note": "EZPZ Full Mock for A12 (ไปเรียนต่อ): IELTS Academic style, multiple choice only (no gap-fill, writing or speaking). "
                    "Written by EZPZ; not real IELTS material and not an official band score.",
            "ielts": {"listening": SECTIONS_META, "reading": READ_META, "reading_minutes": 60},
            "items": [], "conversations": convs, "talks": talks, "sets": sets}
    allq = [q for g in convs + talks + sets for q in g["items"]]
    assert len(allq) == 80, len(allq)
    from collections import Counter
    print("keys", Counter(q["key"] for q in allq), "words", [len(b.split()) for _, _, b, _ in READ])
    out = ROOT / "items" / "abroad" / f"{SID}.json"
    out.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("wrote", out)


if __name__ == "__main__":
    main()
