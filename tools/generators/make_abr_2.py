"""ABR-ENG part 2: A06-A08 listening (talk / conversation sets with edge-tts audio built by tools/build_audio_part3/4.py)."""
import json
from abr_common import T, video
from kr_common import write_lesson, item, key_plan, ROOT, CREATED

GAPS = {"start_number": 1, "gap_after_question_sec": 8, "gap_after_graphic_question_sec": 12}
PMODE = "practice: each recording can be replayed, transcript after answering"
MMODE = "timed like IELTS Listening: 8 s to read the questions, the recording plays once, 8 s per question; pass 7/9"


def Q(rule, qt, lvl, q, opts, rat, notes, trick, tl="narrow"):
    return T(rule, qt, lvl, "B2", q, opts, rat, notes, trick, tl)


def _items(prefix, gid, qs, ks, k0, part):
    out = []
    for j, t in enumerate(qs):
        d = item(f"{gid}-{j + 1}", "listening", t[:4] + (None,) + t[5:], ks[k0 + j])
        d.update(part=part, skill="listening", question=t[4])
        out.append(d)
    return out


def talk_set(lesson, tag, talks, mode, seed):
    ks, k = key_plan(sum(len(t[4]) for t in talks), seed), 0
    groups = []
    for i, (accent, gender, ttype, lines, qs) in enumerate(talks):
        gid = f"ABR-{lesson}-{tag}T{i + 1:02d}"
        groups.append({"talk_id": gid, "talk_type": ttype, "domain": "education", "speaker": {"gender": gender, "accent": accent},
                       "script": lines, "graphic": None, "items": _items("ABR", gid, qs, ks, k, 4)})
        k += len(qs)
    return {"set_id": f"ABR-{lesson}-{tag}", "lesson": lesson, "part": 4, "version": 1, "created": CREATED, "mode": mode,
            "audio": GAPS, "talks": groups}


def conv_set(lesson, tag, convs, mode, seed):
    ks, k = key_plan(sum(len(c[2]) for c in convs), seed), 0
    groups = []
    for i, (speakers, lines, qs) in enumerate(convs):
        gid = f"ABR-{lesson}-{tag}C{i + 1:02d}"
        groups.append({"conv_id": gid, "domain": "education",
                       "speakers": [{"label": l, "gender": g, "accent": a} for l, g, a in speakers],
                       "script": [{"speaker": s, "text": t} for s, t in lines], "graphic": None, "items": _items("ABR", gid, qs, ks, k, 3)})
        k += len(qs)
    return {"set_id": f"ABR-{lesson}-{tag}", "lesson": lesson, "part": 3, "version": 1, "created": CREATED, "mode": mode,
            "audio": GAPS, "conversations": groups}


# ======================================================================= A06 lectures
A06_RULES = {"LS1": "signposts บอกโครงเลกเชอร์: First / Then I'll move on to / On the other hand / To sum up",
             "LS2": "หัวข้อหลักอยู่ในประโยคแนะนำ: Today I'm going to talk about... / In this part, I want to focus on...",
             "LS3": "ประโยคเน้น: the key point is... / the main message is... / my advice is... → มักเป็นคำตอบ"}
A06_P = [
    ("UK", "M", "talk", ["Good morning, everyone. Today I'm going to talk about why so many cities are building cycle lanes.",
                         "First, I'll look at the health benefits, and then I'll move on to the effects on traffic.",
                         "Studies in Copenhagen show that people who cycle to work take fewer sick days.",
                         "Moving on to traffic, the key point is that one cycle lane can carry about five times as many people as a car lane of the same width.",
                         "To sum up, cycle lanes are not just good for the environment; they are an efficient use of road space."], [
        Q("LS2", "main_topic", 4, "What is the lecture mainly about?", ["why cities are building cycle lanes", "how to repair bicycles", "the history of Copenhagen", "the cost of public transport"],
          "Today I'm going to talk about why so many cities are building cycle lanes", ["ไม่ได้กล่าวถึง", "Copenhagen เป็นแค่ตัวอย่าง", "ไม่ได้กล่าวถึง"], "หัวข้อ = ประโยค Today I'm going to talk about"),
        Q("LS1", "detail", 5, "According to the speaker, people who cycle to work ______.", ["take fewer sick days", "live closer to the city", "earn higher salaries", "travel more slowly"],
          "people who cycle to work take fewer sick days", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "health benefits → sick days"),
        Q("LS3", "key_point", 5, "What does the speaker say is the key point about traffic?",
          ["A cycle lane carries far more people than a car lane.", "Cycle lanes are much cheaper to build than roads.",
           "Most people in cities still prefer driving cars.", "Car lanes should be made wider to reduce traffic."],
          "the key point is that one cycle lane can carry about five times as many people", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "the key point is → คำตอบ")]),
    ("AU", "F", "talk", ["In this part of the lecture, I want to focus on coral bleaching.",
                         "Coral gets its colour from tiny algae that live inside it. When the water becomes too warm, the coral pushes the algae out and turns white.",
                         "This is what we call bleaching. On the other hand, bleached coral is not dead yet; if temperatures fall quickly, it can recover.",
                         "However, if the water stays warm for more than a few weeks, the coral usually dies.",
                         "So the main message is that the length of a heatwave matters as much as its temperature."], [
        Q("LS1", "cause", 5, "Coral turns white because ______.", ["it loses the algae that live inside it", "it is eaten by fish", "the sea becomes too cold", "it grows too quickly"],
          "the coral pushes the algae out and turns white", ["ไม่ได้กล่าวถึง", "ตรงข้าม (อุ่นเกินไป)", "ไม่ได้กล่าวถึง"], "turns white → ฟังประโยคก่อนหน้า"),
        Q("LS1", "detail", 5, "What does the speaker say about bleached coral?",
          ["It can recover if temperatures fall quickly.", "It is always already dead.", "It changes colour every summer.", "It cannot be studied by scientists."],
          "On the other hand, bleached coral is not dead yet; ... it can recover", ["ขัดกับ not dead yet", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "On the other hand → ข้อมูลที่ขัดกับความคาดหมาย"),
        Q("LS3", "main_message", 5, "What is the main message of this part of the lecture?",
          ["How long the heat lasts is very important.", "Coral reefs are growing quickly.", "Algae are harmful to coral.", "Cold water kills most coral."],
          "the length of a heatwave matters as much as its temperature", ["ไม่ได้กล่าวถึง", "ตรงข้าม algae ทำให้ปะการังมีสี", "ไม่ได้กล่าวถึง"], "the main message is → คำตอบ")]),
    ("US", "F", "talk", ["Last week we discussed attention. Today, let's look at multitasking.",
                         "Many students believe they can study while checking their phones. Research suggests otherwise.",
                         "In one study, students who texted during a lecture scored about twenty percent lower on a test afterwards.",
                         "The reason is that the brain doesn't really do two things at once; it switches between them, and each switch costs time.",
                         "My advice, then, is simple: put your phone in another room when you study."], [
        Q("LS2", "previous_topic", 5, "What was the topic of the previous lecture?", ["attention", "multitasking", "phone design", "exam preparation"],
          "Last week we discussed attention", ["เป็นหัวข้อวันนี้", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "Last week → หัวข้อก่อนหน้า ไม่ใช่วันนี้"),
        Q("LS1", "detail", 5, "Students who texted during a lecture ______.", ["scored about 20 percent lower", "finished the test faster", "remembered more details", "took better notes"],
          "scored about twenty percent lower on a test", ["ไม่ได้กล่าวถึง", "ตรงข้าม", "ไม่ได้กล่าวถึง"], "ฟังตัวเลข twenty percent"),
        Q("LS3", "advice", 4, "What does the speaker recommend?", ["keeping the phone in another room", "turning the phone to silent", "texting only during breaks", "using a phone to take notes"],
          "My advice ... put your phone in another room", ["ไม่ได้แนะนำ", "ไม่ได้แนะนำ", "ไม่ได้แนะนำ"], "My advice → คำตอบ")]),
]
A06_M = [
    ("UK", "F", "talk", ["Today's topic is bilingual children. For many years, parents were told that learning two languages would confuse young children.",
                         "More recent studies, however, show the opposite. Bilingual children are often better at switching between tasks and ignoring distractions.",
                         "That said, bilingual children may know fewer words in each language at first, although their total vocabulary is usually similar.",
                         "The important thing for parents is to use each language consistently."], [
        Q("LS2", "past_belief", 5, "What were parents told in the past?", ["Two languages would confuse children.", "Children should learn three languages.", "Bilingual children learn faster.", "Schools should teach in English only."],
          "parents were told that learning two languages would confuse young children", ["ไม่ได้กล่าวถึง", "เป็นผลวิจัยใหม่ ไม่ใช่สิ่งที่บอกในอดีต", "ไม่ได้กล่าวถึง"], "For many years, parents were told → ความเชื่อเก่า"),
        Q("LS1", "detail", 5, "According to recent studies, bilingual children are often better at ______.", ["switching between tasks", "spelling long words", "learning mathematics", "remembering names"],
          "better at switching between tasks and ignoring distractions", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "however → ข้อมูลใหม่"),
        Q("LS3", "key_point", 5, "What is the important thing for parents?", ["using each language consistently", "starting lessons before age two", "correcting every mistake", "choosing one main language"],
          "The important thing for parents is to use each language consistently", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "The important thing → คำตอบ")]),
    ("AU", "M", "talk", ["Next, I'd like to turn to a surprising example of farming in the desert.",
                         "In southern Jordan, a project uses seawater and sunlight to grow vegetables. Solar panels produce electricity, which is used to remove salt from seawater.",
                         "The fresh water is then used in greenhouses, where it is cooled by the same seawater.",
                         "The result is that crops can be grown using about one tenth of the fresh water needed on a normal farm.",
                         "The main limitation, of course, is the high cost of building the system."], [
        Q("LS1", "place", 4, "Where is the project located?", ["in southern Jordan", "in northern Egypt", "in central Australia", "on a Pacific island"],
          "In southern Jordan", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "ฟังชื่อสถานที่ช่วงต้น", "solve"),
        Q("LS1", "detail", 5, "What is the electricity from the solar panels used for?", ["removing salt from seawater", "heating the greenhouses", "powering farm vehicles", "pumping groundwater"],
          "electricity, which is used to remove salt from seawater", ["ตรงข้าม เรือนกระจกถูกทำให้เย็น", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "which is used to → คำตอบ"),
        Q("LS3", "limitation", 5, "What is the main limitation of the system?", ["its high building cost", "its low crop quality", "its need for rain", "its loud noise"],
          "The main limitation ... is the high cost of building the system", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "The main limitation → คำตอบ")]),
    ("US", "M", "talk", ["Before we begin, a few words about taking notes in lectures.",
                         "Many students try to write down everything the lecturer says. This is usually a mistake.",
                         "Instead, listen for signposts such as firstly, however and to sum up. They tell you how the ideas are organised.",
                         "Research also shows that students who take notes by hand remember concepts better than those who type, probably because they have to summarise instead of copying.",
                         "So, keep your notes short and organised around the main points."], [
        Q("LS3", "mistake", 5, "What mistake do many students make?", ["trying to write down everything", "not attending lectures", "typing too slowly", "asking too many questions"],
          "try to write down everything ... This is usually a mistake", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "This is a mistake → ฟังประโยคก่อนหน้า"),
        Q("LS1", "purpose", 6, "Why does the speaker mention words like \"firstly\" and \"however\"?", ["They show how ideas are organised.", "They are difficult to spell.", "They are often tested in exams.", "They are only used in writing."],
          "They tell you how the ideas are organised", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "Why mention → ประโยคถัดไปอธิบาย"),
        Q("LS1", "detail", 5, "Students who take notes by hand ______.", ["remember concepts better", "write more words", "finish lectures earlier", "make fewer spelling mistakes"],
          "students who take notes by hand remember concepts better", ["ตรงข้าม (สรุปแทนการลอก)", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "by hand → remember concepts better")]),
]

# ======================================================================= A07 campus information
A07_RULES = {"LN1": "ตัวเลข/ราคา/วันที่: ระวังเสียงคล้าย fifteen–fifty, thirteen–thirty และหน่วย (a week / a year)",
             "LN2": "การแก้ข้อมูล: Sorry, I mean... / not ... as it says → คำตอบคือข้อมูลหลังการแก้",
             "LN3": "อ่านคำถามก่อนฟัง เดาประเภทคำตอบ (เวลา ราคา สถานที่) แล้วฟังเฉพาะจุดนั้น"}
A07_P = [
    ("UK", "F", "announcement", ["Welcome to the university library. The main building is open from eight a.m. to ten p.m. on weekdays, and from ten a.m. to six p.m. at weekends.",
                                 "You can borrow up to twelve books at a time. Most books can be kept for three weeks, but short-loan books must be returned within two days.",
                                 "If you return a book late, the fine is fifty pence per day. Sorry, I mean per book, per day.",
                                 "Group study rooms can be booked online, up to a week in advance."], [
        Q("LN1", "time", 4, "What time does the library close on weekdays?", ["10 p.m.", "8 p.m.", "6 p.m.", "midnight"],
          "open from eight a.m. to ten p.m. on weekdays", ["เวลาเปิด", "เวลาปิดวันหยุด", "ไม่ได้กล่าวถึง"], "weekdays vs weekends → ฟังให้ตรงวัน", "solve"),
        Q("LN1", "duration", 4, "How long can short-loan books be kept?", ["two days", "one week", "three weeks", "twelve days"],
          "short-loan books must be returned within two days", ["ไม่ได้กล่าวถึง", "หนังสือทั่วไป", "12 คือจำนวนเล่ม"], "short-loan → ฟังหลัง but", "solve"),
        Q("LN3", "method", 4, "How can students book a group study room?", ["online, up to a week ahead", "at the front desk, on the day", "by phoning the library office", "by emailing their own tutor"],
          "booked online, up to a week in advance", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "How → ฟังวิธี (online)", "solve")]),
    ("AU", "M", "announcement", ["Hi, I'm Sam from the accommodation office. First-year students are guaranteed a room in a hall of residence.",
                                "Single rooms cost two hundred and fifteen dollars a week, and that includes electricity and internet. Shared rooms are a hundred and sixty dollars.",
                                "Applications open on the first of March and close on the thirtieth of April.",
                                "If you have a disability or medical condition, please contact us before you apply, so we can find a suitable room."], [
        Q("LN1", "price", 4, "How much does a single room cost per week?", ["$215", "$250", "$160", "$115"],
          "Single rooms cost two hundred and fifteen dollars a week", ["ไม่ได้กล่าวถึง", "ห้องรวม", "ไม่ได้กล่าวถึง"], "single vs shared → ฟังให้ตรงประเภท", "solve"),
        Q("LN1", "date", 4, "When do applications close?", ["30 April", "1 March", "13 April", "30 March"],
          "close on the thirtieth of April", ["วันเปิดรับ", "thirteenth ≠ thirtieth", "เดือนผิด"], "open vs close → ฟังคำว่า close", "solve"),
        Q("LN3", "who", 5, "Who should contact the office before applying?",
          ["students with a disability or medical condition", "students who want a shared room", "international students only", "students arriving after April"],
          "If you have a disability or medical condition, please contact us before you apply", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "before you apply → ฟังเงื่อนไข If")]),
    ("UK", "M", "tour_guide", ["OK, everyone, we're now standing in front of the Student Union building. On the ground floor you'll find the café and the bank.",
                               "The careers centre is on the first floor, next to the computer lab, not on the second floor as it says on your old map.",
                               "The sports centre is across the road, behind the car park. Membership costs forty pounds a year for students.",
                               "Our next stop is the science building, which is about a five-minute walk from here."], [
        Q("LN2", "location", 5, "Where is the careers centre?", ["on the first floor", "on the ground floor", "on the second floor", "across the road"],
          "on the first floor ... not on the second floor as it says on your old map", ["คาเฟ่และธนาคาร", "ข้อมูลเก่าที่ถูกแก้", "ศูนย์กีฬา"], "not ... as it says → ข้อมูลเก่าเป็นตัวลวง", "solve"),
        Q("LN1", "price", 4, "How much is student membership of the sports centre?", ["£40 a year", "£14 a year", "£40 a month", "£4 a week"],
          "forty pounds a year", ["fourteen ≠ forty", "หน่วยผิด", "ไม่ได้กล่าวถึง"], "ฟังทั้งตัวเลขและหน่วย", "solve"),
        Q("LN3", "next", 4, "What will the group visit next?", ["the science building", "the car park", "the computer lab", "the café"],
          "Our next stop is the science building", ["บอกตำแหน่งเท่านั้น", "บอกตำแหน่งเท่านั้น", "บอกตำแหน่งเท่านั้น"], "next stop → คำตอบ", "solve")]),
]
A07_M = [
    ("US", "F", "announcement", ["Registration for second-semester courses opens on Monday the fifteenth of January at nine a.m.",
                                 "Each student can register for a maximum of five courses. If you want to take a sixth course, you'll need written permission from your academic adviser.",
                                 "The deadline to change courses is the end of week two. After that, there's a fee of twenty-five dollars for each change.",
                                 "Please note that the registration website will be closed for maintenance on Sunday night."], [
        Q("LN1", "date", 4, "When does registration open?", ["Monday, 15 January", "Sunday, 15 January", "Monday, 5 January", "Friday, 15 June"],
          "opens on Monday the fifteenth of January", ["วันอาทิตย์เว็บปิด", "fifteenth ≠ fifth", "ไม่ได้กล่าวถึง"], "ฟังทั้งวันและวันที่", "solve"),
        Q("LN3", "requirement", 5, "What is needed to take a sixth course?", ["written permission from an academic adviser", "an extra fee of twenty-five dollars", "a high grade point average", "a form from the library"],
          "you'll need written permission from your academic adviser", ["ค่าธรรมเนียมเปลี่ยนวิชา", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "sixth course → ประโยค If you want"),
        Q("LN1", "rule", 5, "What happens after the end of week two?", ["Each change costs $25.", "Courses cannot be changed at all.", "The website closes for good.", "Students pay for all courses again."],
          "After that, there's a fee of twenty-five dollars for each change", ["ยังเปลี่ยนได้แต่เสียค่าธรรมเนียม", "เว็บปิดแค่คืนวันอาทิตย์", "ไม่ได้กล่าวถึง"], "After that → ฟังประโยคต่อไป")]),
    ("UK", "M", "announcement", ["Right, some details about Friday's field trip to the coast. The coach leaves from outside the geography building at seven thirty, so please be there by seven fifteen.",
                                 "We'll spend about four hours collecting rock samples, so bring strong boots and a waterproof jacket.",
                                 "Lunch is not provided, but there's a café near the beach. The coach will return at around five p.m.",
                                 "The trip costs eighteen pounds, which you can pay at the department office until Wednesday."], [
        Q("LN3", "time", 5, "What time should students arrive for the coach?", ["7:15", "7:30", "7:50", "5:00"],
          "please be there by seven fifteen", ["เวลารถออก", "ไม่ได้กล่าวถึง", "เวลากลับ"], "should arrive ≠ leaves → ฟังคำว่า be there by", "solve"),
        Q("LN3", "items", 4, "What should students bring?", ["strong boots and a waterproof jacket", "their own lunch box and a drink", "a camera and a small notebook", "a rock hammer and some gloves"],
          "bring strong boots and a waterproof jacket", ["ไม่ได้บอกให้นำ (มีคาเฟ่)", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "bring → คำตอบ", "solve"),
        Q("LN1", "price", 4, "How much does the trip cost?", ["£18", "£80", "£8", "£15"],
          "costs eighteen pounds", ["eighty ≠ eighteen", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "-teen เน้นพยางค์หลัง / -ty เน้นพยางค์หน้า", "solve")]),
    ("AU", "F", "announcement", ["The campus health centre is in Building C, opposite the main library. It's open Monday to Friday, eight thirty to five.",
                                 "Appointments with a doctor are free for students, but you'll need to bring your student card.",
                                 "For urgent problems outside opening hours, call the after-hours number on the back of your card, not the main university number.",
                                 "We also offer free counselling sessions; you can book up to six sessions per semester."], [
        Q("LN1", "location", 4, "Where is the health centre?", ["Building C, opposite the library", "Building B, by the sports centre", "inside the main library", "Building D, behind the car park"],
          "in Building C, opposite the main library", ["ไม่ได้กล่าวถึง", "ห้องสมุดอยู่ตรงข้าม ไม่ใช่ข้างใน", "ไม่ได้กล่าวถึง"], "ฟังชื่ออาคาร", "solve"),
        Q("LN3", "requirement", 4, "What do students need for a doctor's appointment?", ["their student card", "a payment of twenty dollars", "a letter from a tutor", "their passport"],
          "you'll need to bring your student card", ["ฟรีสำหรับนักศึกษา", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "need to bring → คำตอบ", "solve"),
        Q("LN1", "number", 4, "How many counselling sessions can a student book per semester?", ["up to six", "up to two", "up to sixteen", "an unlimited number"],
          "you can book up to six sessions per semester", ["ไม่ได้กล่าวถึง", "sixteen ≠ six", "มีจำกัด"], "ฟังตัวเลขหลัง up to", "solve")]),
]

# ======================================================================= A08 discussions
A08_RULES = {"LD1": "ใครพูดอะไร: จำบทบาท (tutor / student) และชื่อ คำถามมักถามว่า 'What will Anna do?'",
             "LD2": "สัญญาณเห็นด้วย/ไม่เห็นด้วย: I agree / That's a fair point · I'm not so sure / Hmm",
             "LD3": "ข้อสรุปและสิ่งที่จะทำต่อ อยู่ท้ายบทสนทนา: Let's... / I'll... / You can resubmit by..."}
A08_P = [
    ([("W", "F", "UK"), ("M", "M", "UK")], [
        ("W", "Tom, have you decided on the topic for our presentation?"),
        ("M", "I was thinking about renewable energy, but I'm worried it's too broad."),
        ("W", "I agree. What if we focus only on solar power in Southeast Asia?"),
        ("M", "That's better. We could use Thailand and Vietnam as case studies."),
        ("W", "Great. I'll find the government data, and you can look for recent news articles."),
        ("M", "Fine. Let's meet again on Thursday to put it all together.")], [
        Q("LD2", "reason", 5, "Why is Tom worried about his first idea?", ["It is too broad.", "It is too difficult.", "It has no data.", "It is not interesting."],
          "I'm worried it's too broad", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "worried → เหตุผลตามมา"),
        Q("LD3", "decision", 5, "What topic do they choose?", ["solar power in Southeast Asia", "renewable energy in Europe", "wind power in Thailand", "energy prices in Vietnam"],
          "focus only on solar power in Southeast Asia → That's better", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "ข้อเสนอที่อีกฝ่ายตอบ That's better"),
        Q("LD1", "who_does", 5, "What will the woman do?", ["find government data", "look for news articles", "write the conclusion", "book a meeting room"],
          "I'll find the government data", ["เป็นงานของ Tom", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "I'll ... vs you can ... → แยกใครทำอะไร")]),
    ([("W", "F", "AU"), ("M", "M", "US")], [
        ("W", "Your essay has some good ideas, Daniel, but the structure needs work."),
        ("M", "Do you mean the introduction?"),
        ("W", "Not really. Your introduction is clear. The problem is that each paragraph contains several different ideas."),
        ("M", "So I should have one main idea per paragraph?"),
        ("W", "Exactly. And support each one with evidence from your reading. You can resubmit it by next Friday."),
        ("M", "Thank you. I'll revise it over the weekend.")], [
        Q("LD1", "opinion", 5, "What does the tutor say about the introduction?", ["It is clear.", "It is too long.", "It has no main idea.", "It needs more evidence."],
          "Your introduction is clear", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "evidence ใช้กับย่อหน้าเนื้อหา"], "Not really → แก้ความเข้าใจของนักศึกษา"),
        Q("LD2", "problem", 5, "What is the main problem with the essay?", ["Each paragraph has too many ideas.", "The essay is far too short.", "There are many spelling errors.", "It has no conclusion."],
          "each paragraph contains several different ideas", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "The problem is → คำตอบ"),
        Q("LD3", "deadline", 4, "When can Daniel resubmit the essay?", ["by next Friday", "this weekend", "on Thursday", "at the end of the month"],
          "You can resubmit it by next Friday", ["เวลาที่ Daniel จะแก้", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "resubmit → ฟังวันหลัง by", "solve")]),
    ([("W", "F", "UK"), ("M", "M", "AU")], [
        ("W", "Leo, did you finish reading the article on online learning?"),
        ("M", "Yes. I found it convincing. The authors say online students did just as well as students in class."),
        ("W", "Hmm, I'm not so sure. They only studied one university, and the students were all volunteers."),
        ("M", "That's a fair point. Volunteers are probably more motivated."),
        ("W", "Exactly. So I don't think we can say the results apply to everyone."),
        ("M", "OK, let's mention that as a limitation in our report.")], [
        Q("LD2", "opinion", 5, "What is the man's first opinion of the article?", ["He finds it convincing.", "He thinks it is too long.", "He disagrees with it.", "He hasn't read it yet."],
          "I found it convincing", ["ไม่ได้กล่าวถึง", "ตอนแรกเห็นด้วย", "เขาอ่านจบแล้ว"], "first opinion → ประโยคแรกของเขา"),
        Q("LD2", "reason", 6, "Why does the woman doubt the results?", ["The study used only volunteers from one university.", "The article was published many years ago.", "The authors are not experts in education.", "The sample of students was far too large."],
          "They only studied one university, and the students were all volunteers", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ตรงข้าม กลุ่มตัวอย่างแคบ"], "I'm not so sure → เหตุผลตามมา"),
        Q("LD3", "decision", 5, "What do they decide to do?", ["mention the limitation in their report", "find a different article", "contact the authors", "ignore the article"],
          "let's mention that as a limitation in our report", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "let's → ข้อสรุป")]),
]
A08_M = [
    ([("M", "M", "UK"), ("W", "F", "US")], [
        ("M", "So, Nok, how is your dissertation going?"),
        ("W", "Slowly. I've collected the survey data, but I'm not sure how to analyse it."),
        ("M", "Have you thought about a statistics workshop? The library runs one every Tuesday afternoon."),
        ("W", "I didn't know that. Do I need to register?"),
        ("M", "Yes, online, at least two days before. And please send me your first chapter by the end of the month."),
        ("W", "Will do. Thank you.")], [
        Q("LD1", "problem", 5, "What is the student's problem?", ["She doesn't know how to analyse her data.", "She hasn't collected any data.", "She has lost her survey.", "She can't find a topic."],
          "I'm not sure how to analyse it", ["เก็บข้อมูลแล้ว", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "but I'm not sure → ปัญหา"),
        Q("LD3", "time", 4, "When does the library run the workshop?", ["every Tuesday afternoon", "every Thursday morning", "once a month", "only in the summer"],
          "every Tuesday afternoon", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "ฟังวันและช่วงเวลา", "solve"),
        Q("LD3", "task", 5, "What must the student send the tutor?", ["her first chapter", "her survey questions", "a registration form", "her timetable"],
          "send me your first chapter by the end of the month", ["ไม่ได้กล่าวถึง", "ลงทะเบียนออนไลน์", "ไม่ได้กล่าวถึง"], "send me → คำตอบ")]),
    ([("W", "F", "UK"), ("M", "M", "US")], [
        ("W", "The deadline for our group project is next Monday, and we haven't written the conclusion yet."),
        ("M", "I know. I think we should also add a chart to the results section."),
        ("W", "Good idea, but it might take too long. Let's finish the conclusion first."),
        ("M", "Fair enough. If we have time on Sunday, I'll make the chart."),
        ("W", "Perfect. I'll write the conclusion tonight and send it to you.")], [
        Q("LD3", "deadline", 4, "When is the project deadline?", ["next Monday", "this Sunday", "tonight", "next Friday"],
          "The deadline for our group project is next Monday", ["วันที่อาจทำกราฟ", "เวลาที่เขียนบทสรุป", "ไม่ได้กล่าวถึง"], "deadline → ประโยคแรก", "solve"),
        Q("LD2", "reason", 5, "Why does the woman hesitate about the chart?", ["It might take too long.", "It is not allowed.", "The man can't make charts.", "The results are wrong."],
          "Good idea, but it might take too long", ["ไม่ได้กล่าวถึง", "เขาจะทำเอง", "ไม่ได้กล่าวถึง"], "Good idea, but → เหตุผลที่ลังเล"),
        Q("LD1", "who_does", 5, "What will the woman do tonight?", ["write the conclusion", "make the chart", "check the results", "meet the man"],
          "I'll write the conclusion tonight", ["งานของผู้ชาย (ถ้ามีเวลา)", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "I'll ... tonight")]),
    ([("W", "F", "AU"), ("M", "M", "UK")], [
        ("W", "Oliver, your presentation was well organised, but you spoke a little too fast."),
        ("M", "I was nervous. I wanted to finish within the time limit."),
        ("W", "That's understandable. Next time, try cutting one or two slides instead of speaking faster."),
        ("M", "That makes sense. Was the content all right?"),
        ("W", "Yes, your examples were excellent. Just make sure you cite your sources on the slides.")], [
        Q("LD2", "problem", 4, "What was the problem with the student's presentation?", ["He spoke too fast.", "It was badly organised.", "It was too short.", "His examples were weak."],
          "you spoke a little too fast", ["ตรงข้าม well organised", "ไม่ได้กล่าวถึง", "ตรงข้าม excellent"], "but → ปัญหา"),
        Q("LD3", "advice", 5, "What does the tutor suggest?", ["using fewer slides", "practising with friends", "adding more examples", "speaking more loudly"],
          "try cutting one or two slides", ["ไม่ได้กล่าวถึง", "ตัวอย่างดีอยู่แล้ว", "ไม่ได้กล่าวถึง"], "Next time, try → คำแนะนำ"),
        Q("LD3", "task", 5, "What should the student add to his slides?", ["his sources", "more pictures", "a summary", "his contact details"],
          "make sure you cite your sources on the slides", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "make sure → สิ่งที่ต้องทำ")]),
]


def sheet(code, title, intro, rules, body, checklist):
    rows = "\n".join(f"| {k} | {v} |" for k, v in rules.items())
    cl = "\n".join(f"- [ ] {c}" for c in checklist)
    return f"# {code} เอกสารสรุป: {title}\n\n{intro}\n\n## กฎในบทนี้\n\n| กฎ | ใช้อย่างไร |\n|---|---|\n{rows}\n\n{body}\n\n## เช็กลิสต์\n\n{cl}\n"


A06_SHEET = sheet("A06", "ฟังเลกเชอร์: Signposts", "**หลักคิด:** เลกเชอร์ภาษาอังกฤษมี 'ป้ายบอกทาง' ตลอด ฟังป้ายเหล่านี้แล้วจะรู้ว่าคำตอบกำลังจะมา", A06_RULES,
    "## Signposts ที่พบบ่อย\n\n| หน้าที่ | ตัวอย่าง |\n|---|---|\n| บอกหัวข้อ | Today I'm going to talk about... / In this part, I want to focus on... |\n| ลำดับ | First... Then I'll move on to... / Moving on to... |\n| ขัดแย้ง | However... / On the other hand... / That said... |\n| เน้น | The key point is... / The main message is... / The important thing is... |\n| สรุป | To sum up... / So... / My advice, then, is... |\n\n## กับดัก\n\n- Last week we discussed... = หัวข้อเก่า ไม่ใช่หัวข้อวันนี้\n- ตัวอย่าง (Copenhagen) ไม่ใช่หัวข้อหลัก",
    ["อ่านคำถามก่อนฟังทุกครั้ง", "จดเฉพาะคำสำคัญหลังป้ายเน้น"])
A07_SHEET = sheet("A07", "ฟังข้อมูล ตัวเลข และการแก้ข้อมูล", "**หลักคิด:** IELTS Listening ส่วนที่ 1–2 เป็นข้อมูลชีวิตจริง (ห้องสมุด หอพัก ทัวร์) ข้อผิดส่วนใหญ่มาจากตัวเลขและการแก้ข้อมูล", A07_RULES,
    "## ตัวเลขที่ฟังสับสน\n\n| ฟังว่า | เขียน |\n|---|---|\n| fif**TEEN** (เน้นท้าย) | 15 |\n| **FIF**ty (เน้นหน้า) | 50 |\n| the thirtieth of April | 30 April |\n| two hundred and fifteen | 215 |\n\n## สัญญาณการแก้ข้อมูล\n\nSorry, I mean... · Actually... · not ..., as it says on... · No, wait...",
    ["ขีดเส้นใต้หน่วย (a week / a year) ในคำถาม", "ฟังข้อมูลหลังคำว่า Sorry, I mean"])
A08_SHEET = sheet("A08", "ฟังการอภิปรายและติวเตอร์", "**หลักคิด:** IELTS Listening ส่วนที่ 3 เป็นการคุยของนักศึกษากับติวเตอร์ คำถามถามว่าใครคิดอะไร และตกลงทำอะไร", A08_RULES,
    "## สัญญาณที่ต้องฟัง\n\n| ฟังว่า | แปลว่า |\n|---|---|\n| I agree / That's a fair point / Exactly | เห็นด้วย |\n| I'm not so sure / Hmm / Good idea, but... | ไม่เห็นด้วยหรือลังเล |\n| Let's... / I'll... / You can... | ข้อสรุป / ใครทำอะไร |\n\n## กับดัก\n\n- ความเห็นแรกของผู้พูดอาจเปลี่ยนในตอนท้าย\n- I'll (ฉันทำ) vs you can (คุณทำ)",
    ["จดชื่อและบทบาทของผู้พูด", "ฟังประโยคสุดท้ายของบทสนทนาเสมอ"])
_rows = lambda a, b: [("0:00–0:40", "Hook", a, "ภาพห้องเรียน"), ("0:40–4:00", "กฎในบท", b, "ตารางสัญญาณ"), ("4:00–8:00", "สาธิตฟัง 1 บท", "ดูด้านล่าง", "ข้อความเสียง + คำถาม"), ("8:00–8:30", "สรุป + งานต่อไป", "\"ทำแบบฝึก 9 ข้อ\"", "ปุ่ม \"เริ่มแบบฝึก\"")]
A06_VIDEO = video("A06", "ฟังเลกเชอร์ให้ทันด้วย Signposts", 9, _rows("\"เลกเชอร์ไม่ได้เร็วเกินไป คุณแค่ยังไม่ได้ฟังป้ายบอกทาง\"", "บอกหัวข้อ ลำดับ ขัดแย้ง เน้น สรุป"),
    "**เลกเชอร์ cycle lanes:** \"ประโยคแรก *Today I'm going to talk about...* คือหัวข้อ · *the key point is* ตามด้วยคำตอบข้อ 3 ทันที: **one cycle lane can carry five times as many people**\"")
A07_VIDEO = video("A07", "ตัวเลข วันที่ และการแก้ข้อมูล", 9, _rows("\"fifteen หรือ fifty? ฟังที่เสียงเน้น\"", "ตัวเลขเสียงคล้าย หน่วย และการแก้ข้อมูล"),
    "**ทัวร์ Student Union:** \"*The careers centre is on the first floor ... not on the second floor as it says on your old map* ข้อมูลเก่า (second floor) คือตัวลวง ตอบ **first floor**\"")
A08_VIDEO = video("A08", "ใครคิดอะไร ใครทำอะไร: ฟังการอภิปราย", 9, _rows("\"Section 3 ยากเพราะมีหลายเสียง จับบทบาทให้ได้ก่อน\"", "เห็นด้วย ไม่เห็นด้วย ข้อสรุป"),
    "**Maya กับ Leo:** \"Leo บอก *I found it convincing* แต่ Maya ตอบ *Hmm, I'm not so sure* แล้วให้เหตุผล: เฉพาะมหาวิทยาลัยเดียว + อาสาสมัคร → ข้อสรุปท้าย *let's mention that as a limitation*\"")


def main():
    write_lesson("A06", A06_RULES, A06_SHEET, A06_VIDEO, talk_set("A06", "P", A06_P, PMODE, 406), talk_set("A06", "M", A06_M, MMODE, 506))
    write_lesson("A07", A07_RULES, A07_SHEET, A07_VIDEO, talk_set("A07", "P", A07_P, PMODE, 407), talk_set("A07", "M", A07_M, MMODE, 507))
    write_lesson("A08", A08_RULES, A08_SHEET, A08_VIDEO, conv_set("A08", "P", A08_P, PMODE, 408), conv_set("A08", "M", A08_M, MMODE, 508))


if __name__ == "__main__":
    main()
