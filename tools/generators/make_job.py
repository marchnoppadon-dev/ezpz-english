"""JOB-ENG (Job Ready English): J01-J08 lessons + exit test items/job/JR-001.json."""
import json
import kr_common as kc
from kr_common import write_lesson, sentence_set, item, key_plan, ROOT

kc.LES = ROOT / "course" / "job-english" / "lessons"
kc.PREFIX = "JOB"
kc.SECTIONS = [["interview", "สัมภาษณ์งาน"], ["email", "อีเมลงาน"], ["cv", "CV และเรซูเม่"], ["workplace", "ภาษาในที่ทำงาน"]]
MINI = "timed: 8 items, 8 min 0 s total (1 min per item); pass 6/8"
PRAC = "untimed practice, explanation after each item"
IN, EM, CV, WP = "interview", "email", "cv", "workplace"


def T(rule, qt, lvl, cefr, stem, opts, rat, notes, trick, tl="narrow"):
    return (rule, qt, lvl, cefr, stem, opts, rat, notes, trick, tl)


def video(code, title, minutes, rows, demo):
    head = f"# {code} วิดีโอ: \"{title}\" (ยาวประมาณ {minutes} นาที)\n\n**รูปแบบ:** ผู้สอนพูดภาษาไทย สถานการณ์จำลองในที่ทำงาน\n**ใต้คลิป:** ปุ่มเปิดเอกสารสรุป และปุ่มเริ่มแบบฝึก\n\n| เวลา | หัวข้อ | สิ่งที่พูด (สรุป) | บนจอ |\n|---|---|---|---|\n"
    body = "\n".join(f"| {a} | {b} | {c} | {d} |" for a, b, c, d in rows)
    return head + body + "\n\n## สคริปต์ช่วงสาธิต\n\n" + demo + "\n\n## โน้ตการผลิต\n- ทุกข้อเป็นข้อที่ EZPZ แต่งเอง ชื่อคนและบริษัทเป็นชื่อสมมติ\n"


# ======================================================================= J01
J01_RULES = {"IN1": "Tell me about yourself = ปัจจุบัน (ตอนนี้เป็นใคร) → อดีต (ประสบการณ์ที่เกี่ยวข้อง) → อนาคต (ทำไมงานนี้) ไม่เล่าเรื่องส่วนตัว",
             "IN2": "ภาษาสัมภาษณ์: interested in, experience (in) + V-ing, graduated from, คำศัพท์ CV / job description / referee"}
J01_P = [
    T("IN1", "self_intro", 4, "B1", "Which is the best opening for \"Tell me about yourself\"?",
      ["I'm a marketing graduate with two years' experience in social media campaigns.", "I was born in Chiang Mai and I have two older brothers.",
       "I like eating, travelling and watching movies at weekends.", "I need this job because my rent is very expensive now."],
      "เริ่มจากตัวตนทางอาชีพและประสบการณ์ที่เกี่ยวกับงาน", ["ข้อมูลครอบครัวไม่เกี่ยวกับงาน", "งานอดิเรกไม่ใช่จุดเริ่มที่ดี", "เหตุผลส่วนตัว ไม่ใช่สิ่งที่นายจ้างอยากฟัง"],
      "เลือกประโยคที่พูดถึงงาน/ทักษะ ไม่ใช่ชีวิตส่วนตัว"),
    T("IN1", "self_intro_order", 4, "B1", "Which order works best for a \"Tell me about yourself\" answer?",
      ["present role → past experience → why this job", "hobbies → family → expected salary", "weaknesses → strengths → salary", "school grades → hobbies → questions"],
      "ปัจจุบัน → อดีต → อนาคต เป็นโครงที่ชัดและเชื่อมไปที่ตำแหน่งงาน", ["ไม่เกี่ยวกับงาน", "ไม่ควรเริ่มด้วยจุดอ่อน", "ไม่เกี่ยวกับตำแหน่งงาน"],
      "Present → Past → Future"),
    T("IN2", "job_vocab", 3, "A2", "A ______ is a short document that lists your education, work experience and skills.",
      ["CV", "cover letter", "job description", "contract"], "CV (résumé) = เอกสารสรุปการศึกษา ประสบการณ์ ทักษะ",
      ["จดหมายแนะนำตัวที่แนบไปกับ CV", "รายละเอียดหน้าที่ของตำแหน่ง", "สัญญาจ้าง"], "lists education + experience → CV", "meaning"),
    T("IN2", "job_vocab", 4, "B1", "The list of duties and requirements for a position is called the ______.",
      ["job description", "pay slip", "résumé", "reference"], "job description = รายละเอียดหน้าที่และคุณสมบัติ",
      ["ใบแจ้งเงินเดือน", "เอกสารของผู้สมัคร", "การรับรองจากคนอื่น"], "duties + requirements → job description", "meaning"),
    T("IN2", "job_vocab", 5, "B1", "Someone who can tell an employer about your work and character is your ______.",
      ["referee", "recruiter", "receptionist", "retiree"], "referee = บุคคลอ้างอิง",
      ["recruiter = ผู้สรรหาบุคลากร", "receptionist = พนักงานต้อนรับ", "retiree = ผู้เกษียณ"], "tell about your work → referee", "meaning"),
    T("IN2", "adjective_ed_ing", 4, "B1", "I'm very ______ in this position because it matches my customer-service experience.",
      ["interested", "interesting", "interest", "interests"], "ความรู้สึกของคน → -ed (interested in)",
      ["-ing ใช้กับสิ่งที่ทำให้รู้สึก", "เป็นคำนาม/กริยา", "เป็นกริยาเติม s"], "คนรู้สึก → -ed", "solve"),
    T("IN2", "experience_ing", 5, "B1", "I have experience ______ large customer databases.",
      ["managing", "to manage", "manage", "managed"], "experience (in) + V-ing",
      ["experience ไม่ตามด้วย to V", "ต้องเป็น V-ing", "V3 ไม่เข้าโครงสร้าง"], "experience → V-ing", "solve"),
    T("IN1", "professional_tone", 4, "B1", "Which sentence sounds the most professional in an interview?",
      ["I enjoy solving problems and working with different teams.", "I'm kind of good at stuff, I guess, maybe.",
       "My last boss was terrible, so I just quit.", "I don't really know what I want to do yet."],
      "บอกจุดแข็งชัดเจนและเป็นบวก", ["ภาษาไม่เป็นทางการและไม่มั่นใจ", "พูดถึงหัวหน้าเก่าในแง่ลบ", "ไม่แสดงเป้าหมาย"], "สัมภาษณ์ = บวก ชัด เกี่ยวกับงาน"),
    T("IN2", "preposition", 3, "A2", "I graduated ______ Chiang Mai University in 2023.",
      ["from", "of", "by", "to"], "graduate from + มหาวิทยาลัย", ["ไม่ใช้ graduate of ในรูปกริยา", "ไม่ใช้ by", "ไม่ใช้ to"], "graduate from", "solve"),
    T("IN1", "closing_line", 4, "B1", "Which line best ends a self-introduction?",
      ["That's why I'm excited about this role at your company.", "That's all. Do you have any questions?",
       "So, how much is the salary for this job?", "Anyway, I'm still not sure about this job."],
      "ปิดด้วยการเชื่อมกลับไปที่ตำแหน่งงาน (อนาคต)", ["จบห้วนเกินไป", "ถามเงินเดือนเร็วเกินไป", "แสดงความไม่มั่นใจ"], "ปิด = ทำไมงานนี้"),
]
J01_SHEET = """
# J01 เอกสารสรุป: เริ่มต้น Job Ready English + แนะนำตัวในการสัมภาษณ์

**คอร์สนี้สำหรับใคร:** คนที่กำลังหางานหรืออยากย้ายงานที่ใช้ภาษาอังกฤษ ระดับประมาณ B1 อยากสัมภาษณ์ เขียนอีเมล และเขียน CV ได้อย่างมืออาชีพ

## 1. แผน 4 สัปดาห์

| สัปดาห์ | บท |
|---|---|
| 1 | J01 แนะนำตัว · J02 คำถามสัมภาษณ์ยอดฮิต + STAR |
| 2 | J03 ถามกลับ เงินเดือน ปิดการสัมภาษณ์ · J04 อีเมลงาน 1: โครงสร้างและความสุภาพ |
| 3 | J05 อีเมลงาน 2: ขอร้อง ติดตาม ขอโทษ cover letter · J06 ภาษาใน CV |
| 4 | J07 โทรศัพท์ ประชุม small talk · J08 แบบทดสอบท้ายคอร์ส 30 ข้อ + เช็กลิสต์ |

## 2. "Tell me about yourself" (IN1)

ตอบ 45–60 วินาที ตามโครง **ปัจจุบัน → อดีต → อนาคต**

> *I'm a marketing graduate with two years' experience in social media.* (ปัจจุบัน)
> *At my last company, I managed campaigns for three hotel brands.* (อดีต)
> *I'm excited about this role because I want to work on international projects.* (อนาคต)

**อย่าพูด:** อายุ ครอบครัว ศาสนา เรื่องเงินส่วนตัว การบ่นงานเก่า

## 3. ภาษาที่ใช้บ่อย (IN2)

| ใช้ | ไม่ใช้ |
|---|---|
| I'm **interested in** this position. | I'm interesting in... |
| I have experience **managing** teams. | experience to manage |
| I **graduated from** XYZ University. | graduated of / graduated XYZ |

**คำศัพท์:** CV / résumé · cover letter · job description · referee · recruiter · shortlist

## 4. เช็กลิสต์

- [ ] เขียนคำตอบ Tell me about yourself ของตัวเอง 3 ประโยค
- [ ] อ่านออกเสียงจับเวลาไม่เกิน 60 วินาที
"""
J01_VIDEO = video("J01", "แนะนำตัวในการสัมภาษณ์ใน 60 วินาที", 7, [
    ("0:00–0:40", "Hook", "\"คำถามแรกของเกือบทุกการสัมภาษณ์คือ Tell me about yourself และหลายคนตอบผิดตั้งแต่ประโยคแรก\"", "คำถามบนจอ"),
    ("0:40–2:30", "โครง ปัจจุบัน → อดีต → อนาคต (IN1)", "ตัวอย่างคำตอบดีและไม่ดีเทียบกัน", "ตาราง 3 ช่อง"),
    ("2:30–4:00", "ภาษาที่ใช้บ่อย (IN2)", "interested in, experience + V-ing, graduated from", "การ์ดถูก/ผิด"),
    ("4:00–6:20", "สาธิตแก้คำตอบ 3 แบบ", "ดูด้านล่าง", "ข้อความก่อน/หลังแก้"),
    ("6:20–7:00", "สรุป + งานต่อไป", "\"เขียนคำตอบของคุณ 3 ประโยค แล้วทำแบบฝึก 10 ข้อ\"", "ปุ่ม \"เริ่มแบบฝึก\""),
], "**ก่อนแก้:** *I was born in Chiang Mai and I have two brothers.*\n\"ไม่เกี่ยวกับงาน เปลี่ยนเป็น **I'm a marketing graduate with two years' experience in social media campaigns.**\"\n\n**ก่อนแก้:** *I have experience to manage databases.*\n\"experience ตามด้วย V-ing → **experience managing databases**\"\n\n**ก่อนแก้:** *That's all.*\n\"ปิดให้เชื่อมกับงาน → **That's why I'm excited about this role.**\"")

# ======================================================================= J02
J02_RULES = {"IN3": "STAR: Situation (สถานการณ์) → Task (หน้าที่) → Action (สิ่งที่ฉันทำ) → Result (ผล + ตัวเลข)",
             "IN4": "จุดแข็ง = คุณสมบัติ + ตัวอย่างจริง · จุดอ่อน = จุดอ่อนจริงที่ไม่ร้ายแรง + กำลังแก้อย่างไร",
             "IN5": "เล่าเรื่องที่จบแล้ว → past simple (led, handled) · ประสบการณ์ถึงตอนนี้ → present perfect (have worked since/for)"}
J02_P = [
    T("IN3", "star", 4, "B1", "In the STAR method, the \"A\" stands for ______.", ["Action", "Answer", "Attitude", "Ability"],
      "STAR = Situation, Task, Action, Result", ["ไม่ใช่ส่วนของ STAR", "ไม่ใช่ส่วนของ STAR", "ไม่ใช่ส่วนของ STAR"], "S-T-A-R = สถานการณ์ หน้าที่ การกระทำ ผล", "solve"),
    T("IN3", "star", 5, "B1", "Which part of a STAR answer is this?\n\"As a result, customer complaints fell by 30 percent.\"", ["Result", "Situation", "Task", "Action"],
      "As a result + ตัวเลข = ผลลัพธ์", ["Situation คือพื้นหลัง", "Task คือหน้าที่ที่ได้รับ", "Action คือสิ่งที่ทำ"], "As a result → Result", "solve"),
    T("IN4", "weakness", 5, "B1", "Which is the best answer to \"What is your greatest weakness?\"",
      ["I sometimes spend too long on details, so now I set time limits.", "I honestly don't have any weaknesses at all.",
       "I'm always late, but that's just who I am.", "My weakness is that I'm too perfect for most jobs."],
      "บอกจุดอ่อนจริงที่ไม่ร้ายแรง และบอกวิธีแก้", ["ไม่น่าเชื่อ", "จุดอ่อนร้ายแรงและไม่แก้", "หยิ่งและไม่ตอบคำถาม"], "จุดอ่อน + so now I... (วิธีแก้)"),
    T("IN4", "strength_evidence", 5, "B1", "Which answer best shows a strength with evidence?",
      ["I'm organised; I planned a 200-person event with no delays.", "I'm the most organised person in the whole world.",
       "People say I'm organised, I think, sometimes.", "Being organised is my strength because I like it."],
      "จุดแข็ง + ตัวอย่างที่วัดได้", ["เกินจริงและไม่มีหลักฐาน", "ไม่มั่นใจและไม่มีตัวอย่าง", "ไม่มีหลักฐาน"], "strength + ตัวอย่างจริง/ตัวเลข"),
    T("IN5", "past_simple", 4, "B1", "Last year I ______ a team of five volunteers.", ["led", "have led", "lead", "was leading"],
      "Last year = อดีตที่จบแล้ว → past simple", ["present perfect ใช้กับ last year ไม่ได้", "ปัจจุบัน ขัดกับ last year", "continuous ไม่เหมาะกับเรื่องที่จบแล้วทั้งปี"], "last year → V2", "solve"),
    T("IN5", "present_perfect", 5, "B1", "I ______ in hotels for three years, and I still enjoy it.", ["have worked", "worked", "work", "had worked"],
      "for three years + still = ยังทำอยู่ → present perfect", ["V2 = จบแล้ว ขัดกับ still", "ไม่บอกระยะเวลา", "past perfect ต้องมีอดีตอ้างอิง"], "for + ยังทำอยู่ → have V3", "solve"),
    T("IN4", "future_plans", 5, "B1", "\"Where do you see yourself in five years?\" Which answer is best?",
      ["I hope to grow into a team-leader role in this department.", "I don't really plan that far ahead.",
       "Probably working at a different company.", "I'd like to have your job, actually."],
      "แสดงเป้าหมายที่เติบโตไปกับบริษัท", ["ไม่มีเป้าหมาย", "บอกว่าจะลาออก", "ฟังดูท้าทายผู้สัมภาษณ์"], "อนาคต = โตในบริษัทนี้"),
    T("IN4", "leaving_job", 5, "B1", "\"Why did you leave your last job?\" Which answer is best?",
      ["I wanted more chances to use my English and grow.", "My boss was impossible to work with.",
       "They didn't pay me enough, so I left.", "I got bored there after a few months."],
      "เหตุผลเชิงบวก มองไปข้างหน้า", ["ว่าร้ายหัวหน้าเก่า", "เน้นเงินอย่างเดียว", "แสดงว่าเบื่อง่าย"], "ไม่พูดร้ายงานเก่า → เหตุผลเพื่อเติบโต"),
    T("IN4", "collocation", 5, "B1", "I work well under ______, for example when deadlines are tight.", ["pressure", "weight", "force", "push"],
      "work well under pressure = ทำงานภายใต้ความกดดันได้ดี", ["ไม่ใช้ collocation นี้", "ไม่ใช้ collocation นี้", "ไม่ใช้ collocation นี้"], "under pressure", "meaning"),
    T("IN4", "word_form", 4, "B1", "I'm a fast ______; I learned the new booking system in two days.", ["learner", "learning", "learned", "learn"],
      "a fast + คำนาม (คน) → learner", ["เป็น V-ing", "เป็น V3", "เป็นกริยา"], "a + adj + ___ → คำนาม", "solve"),
    T("IN4", "why_hire", 5, "B1", "\"Why should we hire you?\" Which answer is best?",
      ["My sales experience and English skills match what this role needs.", "Because I really need a job right now.",
       "Because I live very close to your office.", "Because I'm better than all the other candidates."],
      "เชื่อมทักษะกับความต้องการของตำแหน่ง", ["เหตุผลส่วนตัว", "ไม่เกี่ยวกับความสามารถ", "อวดโดยไม่มีหลักฐาน"], "ทักษะของฉัน = สิ่งที่งานต้องการ"),
    T("IN4", "preposition", 4, "B1", "I'm good ______ explaining complex information clearly.", ["at", "in", "on", "with"],
      "good at + V-ing", ["ไม่ใช้ good in ในความหมายนี้", "ไม่ใช้", "good with ใช้กับคน/เครื่องมือ"], "good at", "solve"),
]
J02_M = [
    T("IN3", "star", 4, "B1", "In STAR, the \"S\" describes ______.", ["the background of the story", "the skills you are proud of", "the salary you expect", "the final result of your work"],
      "Situation = พื้นหลังของเรื่อง", ["ไม่ใช่ส่วน S", "ไม่เกี่ยวข้อง", "เป็นส่วน R"], "S = Situation", "solve"),
    T("IN3", "star", 5, "B1", "Which sentence belongs to the \"Task\" part of STAR?",
      ["My job was to reduce waiting times at the front desk.", "As a result, waiting times fell by half.", "Last March, our hotel was extremely busy.", "I created a new online check-in system."],
      "Task = หน้าที่/เป้าหมายที่ได้รับ (My job was to...)", ["เป็น Result", "เป็น Situation", "เป็น Action"], "My job was to → Task", "solve"),
    T("IN5", "present_perfect", 5, "B1", "Since 2022, I ______ the company's social media accounts.", ["have managed", "managed", "manage", "was managing"],
      "since + ยังทำอยู่ → present perfect", ["V2 ใช้กับ since ไม่ได้", "present simple ไม่ใช้กับ since", "past continuous ไม่ใช้กับ since"], "since → have V3", "solve"),
    T("IN4", "weakness", 5, "B1", "Which weakness answer is the most effective?",
      ["I used to avoid public speaking, so I joined a club to practise.", "I'm a perfectionist, which is really a strength.", "I have no weaknesses that affect my work.", "I get angry easily when people make mistakes."],
      "จุดอ่อนจริง + กำลังแก้", ["คำตอบสำเร็จรูปที่ผู้สัมภาษณ์ไม่เชื่อ", "ไม่ตอบคำถาม", "จุดอ่อนร้ายแรงไม่มีการแก้"], "used to ... so I ... (กำลังแก้)"),
    T("IN2", "word_meaning", 4, "B1", "I'm ______ to start next month if I'm offered the job.", ["available", "valuable", "suitable", "capable"],
      "available to start = พร้อมเริ่มงาน", ["มีค่า", "เหมาะสม (ไม่ตามด้วย to start)", "capable ตามด้วย of"], "start date → available", "meaning"),
    T("IN4", "company_research", 5, "B1", "\"What do you know about our company?\" Which answer is best?",
      ["You opened three new branches this year and focus on eco-friendly products.", "Not much, but I'm sure it's a good company to work for.",
       "I once saw your logo on a bus when I was visiting Bangkok.", "I know that you pay your staff well and give big bonuses."],
      "แสดงว่าค้นข้อมูลบริษัทมาแล้ว", ["ไม่เตรียมตัว", "ข้อมูลผิวเผิน", "เน้นเงิน"], "ตอบด้วยข้อเท็จจริงเฉพาะของบริษัท"),
    T("IN2", "verb_choice", 4, "B1", "My previous manager often asked me to ______ new staff.", ["train", "teach to", "learn", "study"],
      "ask someone to + V1, train staff = ฝึกพนักงาน", ["teach ไม่ตามด้วย to + คน ในรูปนี้", "learn = เรียน (ตัวเอง)", "study = ศึกษา"], "ฝึกคนอื่น → train", "meaning"),
    T("IN2", "word_form", 4, "B1", "I'm a ______ person; I always finish what I start.", ["reliable", "reliance", "rely", "relying"],
      "a + ___ + person → คุณศัพท์", ["คำนาม", "กริยา", "V-ing"], "a ___ person → adj", "solve"),
]
J02_SHEET = """
# J02 เอกสารสรุป: คำถามสัมภาษณ์ยอดฮิต + STAR

## 1. STAR สำหรับคำถาม "Tell me about a time when..." (IN3)

| ส่วน | ตอบอะไร | ตัวอย่าง |
|---|---|---|
| **S**ituation | เกิดอะไร ที่ไหน | Last March, our hotel was very busy. |
| **T**ask | หน้าที่ของฉัน | My job was to reduce waiting times. |
| **A**ction | ฉันทำอะไร (ใช้ I ไม่ใช่ we) | I created an online check-in system. |
| **R**esult | ผล + ตัวเลข | Waiting times fell by half. |

## 2. 6 คำถามที่ต้องเตรียม (IN4)

| คำถาม | ตอบอย่างไร |
|---|---|
| What are your strengths? | คุณสมบัติ + ตัวอย่างจริง |
| What is your greatest weakness? | จุดอ่อนจริง (ไม่ร้ายแรง) + so now I... |
| Why did you leave your last job? | เหตุผลเชิงบวก ไม่ว่าร้ายที่เก่า |
| Where do you see yourself in five years? | โตในบริษัทนี้ |
| Why should we hire you? | ทักษะของฉัน = สิ่งที่งานต้องการ |
| What do you know about us? | ข้อเท็จจริงเฉพาะของบริษัท 1–2 ข้อ |

## 3. Tense ในการเล่าเรื่อง (IN5)

- เรื่องที่จบแล้ว (last year, in 2023) → **V2**: I **led** a team.
- ประสบการณ์ถึงตอนนี้ (since, for + ยังทำอยู่) → **have + V3**: I **have worked** here since 2022.

## 4. เช็กลิสต์

- [ ] เตรียมเรื่อง STAR 3 เรื่องจากงานจริง
- [ ] ตอบ 6 คำถามในตาราง คำถามละไม่เกิน 1 นาที
"""
J02_VIDEO = video("J02", "STAR และ 6 คำถามสัมภาษณ์ที่ต้องเตรียม", 9, [
    ("0:00–0:40", "Hook", "\"คำถาม Tell me about a time... ตอบยาวแค่ไหนก็ได้ แต่ถ้าไม่มีโครง ผู้สัมภาษณ์จะจำไม่ได้\"", "STAR 4 ตัว"),
    ("0:40–3:00", "STAR (IN3)", "สร้างคำตอบ 1 เรื่องทีละส่วน", "การ์ด S T A R"),
    ("3:00–6:00", "6 คำถามยอดฮิต (IN4)", "ตัวอย่างคำตอบดี/ไม่ดีทีละคำถาม", "ตาราง"),
    ("6:00–7:00", "Tense ในการเล่าเรื่อง (IN5)", "V2 vs have V3", "ไทม์ไลน์"),
    ("7:00–8:30", "สาธิต 3 ข้อ", "ดูด้านล่าง", "ตัวจับเวลา"),
    ("8:30–9:00", "สรุป + งานต่อไป", "\"เตรียม STAR 3 เรื่อง แล้วทำแบบฝึก 12 ข้อ\"", "ปุ่ม \"เริ่มแบบฝึก\""),
], "**จุดอ่อน:** \"ตอบว่าไม่มีจุดอ่อนหรือ I'm a perfectionist ผู้สัมภาษณ์ได้ยินทุกวัน ตอบจุดอ่อนจริงที่ไม่ร้ายแรง แล้วตามด้วย **so now I set time limits**\"\n\n**ส่วนของ STAR:** \"*As a result, complaints fell by 30 percent* มีคำว่า As a result และตัวเลข = **Result**\"\n\n**Tense:** \"*I ___ in hotels for three years, and I still enjoy it.* มี still = ยังทำอยู่ → **have worked**\"")

# ======================================================================= J03
J03_RULES = {"IN6": "ถามกลับ 2–3 คำถามเรื่องงาน ทีม การพัฒนา ขั้นตอนต่อไป (ไม่ถามวันหยุด/เลิกงานก่อน)",
             "IN7": "คำถามอ้อมสุภาพ: Could you tell me / Do you know + wh- + ประธาน + กริยา (ไม่สลับ)",
             "IN8": "เงินเดือน/วันเริ่มงาน: อ้างอิงประสบการณ์และตลาด, บอก notice period ที่ต้องแจ้งที่เดิม",
             "IN9": "ปิดและติดตาม: Thank you for your time · I look forward to hearing from you · อีเมลขอบคุณภายใน 24 ชม."}
J03_P = [
    T("IN6", "questions_to_ask", 5, "B1", "Which is the best question to ask at the end of an interview?",
      ["What would a typical day in this role look like?", "How many holidays can I take in my first month?", "Do I really have to work every single day?", "Can I leave early on Fridays?"],
      "ถามเรื่องตัวงาน แสดงความสนใจ", ["ถามสิทธิประโยชน์เร็วเกินไป", "แสดงว่าไม่อยากทำงาน", "ถามเรื่องเลิกงานเร็วเกินไป"], "ถามเรื่องงาน ทีม การพัฒนา"),
    T("IN7", "indirect_question", 5, "B1", "Could you tell me ______?",
      ["when I can expect to hear from you", "when can I expect to hear from you", "when will I hear from you?", "I can expect when to hear"],
      "คำถามอ้อม: wh- + ประธาน + กริยา (ไม่สลับ)", ["สลับเหมือนคำถามตรง", "ลำดับคำถามตรงและมีเครื่องหมายคำถาม", "ลำดับคำผิด"], "Could you tell me + wh- + S + V", "solve"),
    T("IN7", "indirect_question", 5, "B1", "Do you know ______ the training programme lasts?",
      ["how long", "how long does", "how long is it", "long how"], "Do you know how long + ประธาน + กริยา", ["ไม่ใช้ does ในคำถามอ้อม", "ซ้อนประธาน", "ลำดับคำผิด"], "คำถามอ้อม → ตัด do/does", "solve"),
    T("IN8", "salary", 6, "B2", "\"What are your salary expectations?\" Which answer is best?",
      ["Based on my experience and market rates, I'm looking for around 25,000 baht.", "As much as possible, please.", "I don't care about money at all.", "Whatever you paid the last person, plus 50 percent."],
      "ให้ตัวเลขพร้อมเหตุผล (ประสบการณ์ + ตลาด)", ["ไม่ให้ข้อมูล", "ไม่น่าเชื่อ", "ไม่สุภาพ"], "Based on ... + ตัวเลข"),
    T("IN9", "look_forward_to", 5, "B1", "Thank you for your time. I look forward to ______ from you.", ["hearing", "hear", "heard", "be hearing"],
      "look forward to + V-ing (to เป็นบุพบท)", ["ต้องเป็น V-ing", "V3 ไม่เข้าโครงสร้าง", "ผิดโครงสร้าง"], "look forward to → V-ing", "solve"),
    T("IN8", "start_date", 5, "B1", "\"When can you start?\" Which answer is best?",
      ["I need to give my employer two weeks' notice, so from 1 July.", "Whenever I feel ready, I suppose.", "I'm not sure; maybe sometime next year.", "Today, if you pay me in advance."],
      "บอกวันที่ชัดพร้อมเหตุผล (notice period)", ["ไม่ชัดเจน", "ไม่ชัดเจน", "ไม่เป็นมืออาชีพ"], "วันที่ชัด + notice"),
    T("IN6", "word_form", 5, "B1", "I'd like to know more about opportunities for career ______.", ["development", "developer", "develop", "developed"],
      "career development = การพัฒนาสายอาชีพ (คำนาม)", ["คนที่พัฒนา", "กริยา", "V3"], "career ___ → คำนาม", "solve"),
    T("IN9", "closing", 4, "B1", "Which closing is the most professional?",
      ["Thank you for meeting me today. I'm very interested in this position.", "OK, bye now. Call me later and tell me the result, all right?",
       "Well, that's it, I think. I have to go to another interview now.", "Thanks a lot. I hope I get it, because I really need this job."],
      "ขอบคุณ + ย้ำความสนใจ", ["ไม่เป็นทางการ", "ห้วนเกินไป", "ฟังดูขอร้อง"], "Thank you + interested"),
    T("IN6", "verb_choice", 5, "B1", "I would ______ the chance to work with your international team.", ["welcome", "welcomed", "be welcome", "welcoming"],
      "would + V1: welcome the chance = ยินดีรับโอกาส", ["would ตามด้วย V1", "เปลี่ยนความหมาย", "would ตามด้วย V1"], "would + V1", "solve"),
    T("IN9", "subject_line", 4, "B1", "Which is the best subject line for a thank-you email after an interview?",
      ["Thank you – Marketing Assistant interview, 28 November", "Hi!!! Just checking in after yesterday", "Me again, writing one more time", "About the job thing we talked about"],
      "หัวเรื่องบอกจุดประสงค์ ตำแหน่ง และวันที่", ["ไม่บอกอะไร", "ไม่บอกอะไร", "คลุมเครือ"], "subject = เรื่อง + ตำแหน่ง + วันที่"),
    T("IN6", "next_steps", 4, "B1", "\"Is there anything else you'd like to ask us?\" Which reply is best?",
      ["Yes. What are the next steps in the process?", "No. Can I go now?", "Yes. Did I pass the interview?", "No, nothing at all, really."],
      "ถามขั้นตอนต่อไปแสดงความสนใจ", ["ไม่สุภาพ", "ถามผลตรง ๆ ไม่เหมาะ", "พลาดโอกาสแสดงความสนใจ"], "ไม่มีคำถาม = เสียโอกาส"),
    T("IN8", "preposition", 5, "B1", "I'm flexible ______ working hours, including some weekends.", ["about", "at", "of", "to"],
      "flexible about = ยืดหยุ่นเรื่อง ...", ["ไม่ใช้", "ไม่ใช้", "ไม่ใช้"], "flexible about / with", "solve"),
]
J03_M = [
    T("IN7", "indirect_question", 5, "B1", "Could you explain ______ in this role?",
      ["what the main responsibilities are", "what are the main responsibilities", "what the main responsibilities", "the main responsibilities are what"],
      "คำถามอ้อม: what + ประธาน + กริยา", ["สลับแบบคำถามตรง", "ขาดกริยา", "ลำดับผิด"], "S + V ในคำถามอ้อม", "solve"),
    T("IN6", "questions_to_ask", 5, "B1", "Which question gives the best impression?",
      ["How do you measure success in this position?", "Is it OK if I'm late sometimes?", "How soon can I get a promotion?", "Will I have to work very hard?"],
      "ถามเรื่องการวัดผลงาน แสดงความตั้งใจ", ["แสดงความไม่รับผิดชอบ", "เร็วเกินไป", "แสดงว่าไม่อยากทำงานหนัก"], "ถามเรื่องผลงาน/ทีม"),
    T("IN9", "look_forward", 4, "B1", "I'm ______ forward to your reply.", ["looking", "waiting", "hoping", "expecting"],
      "look forward to = ตั้งตารอ", ["wait for", "hope for", "expect ไม่ใช้กับ forward"], "look forward to", "solve"),
    T("IN8", "salary_negotiation", 6, "B2", "Which is the most polite way to ask for a higher salary?",
      ["Is there any flexibility on the starting salary?", "Give me more money or I won't take the job.", "The salary is too low; your company is cheap.", "I want double this amount, at least."],
      "ถามความยืดหยุ่นอย่างสุภาพ", ["ข่มขู่", "ดูถูก", "เรียกร้องเกินจริง"], "Is there any flexibility...?"),
    T("IN7", "past_continuous_polite", 5, "B1", "\"Do you have any questions for us?\" \"Yes, I was ______ what training new staff receive.\"",
      ["wondering", "wonder", "wondered", "to wonder"], "I was wondering + wh- = ถามอย่างสุภาพ", ["ต้องเป็น V-ing หลัง was", "ไม่ใช่ passive", "ผิดโครงสร้าง"], "I was wondering...", "solve"),
    T("IN8", "notice", 5, "B1", "I need to give one month's ______ to my current employer.", ["notice", "note", "notion", "notification"],
      "give notice = แจ้งลาออกล่วงหน้า", ["บันทึก", "ความคิด", "การแจ้งเตือนทั่วไป ไม่ใช้ใน collocation นี้"], "give ... notice", "meaning"),
    T("IN9", "preposition", 4, "B1", "When will you let me know ______ the decision?", ["about", "for", "with", "at"],
      "let someone know about", ["ไม่ใช้", "ไม่ใช้", "ไม่ใช้"], "let me know about", "solve"),
    T("IN9", "thank_you_email", 5, "B1", "You are writing to thank an interviewer. Which opening sentence is best?",
      ["Thank you again for the opportunity to discuss the role yesterday.", "Thanks for the interview, so did I get the job?", "Please reply quickly; I'm waiting for your answer.", "Hello, it's me from yesterday, remember?"],
      "ขอบคุณและอ้างถึงการสัมภาษณ์", ["เร่งผล", "เร่งและไม่สุภาพ", "ไม่เป็นทางการ"], "ขอบคุณ + อ้างการสัมภาษณ์"),
]
J03_SHEET = """
# J03 เอกสารสรุป: ถามกลับ เงินเดือน และปิดการสัมภาษณ์

## 1. คำถามที่ควรถามกลับ (IN6)

- What would a typical day in this role look like?
- How do you measure success in this position?
- What training do new staff receive?
- What are the next steps in the process?

**ไม่ควรถามตอนแรก:** วันหยุด เลิกงานก่อน เลื่อนตำแหน่งเร็วแค่ไหน

## 2. คำถามอ้อมสุภาพ (IN7)

| คำถามตรง | คำถามอ้อม (ประธานก่อนกริยา) |
|---|---|
| When **will I** hear from you? | Could you tell me when **I will** hear from you? |
| How long **does** the training last? | Do you know how long the training **lasts**? |
| | I was wondering what training new staff receive. |

## 3. เงินเดือนและวันเริ่มงาน (IN8)

- *Based on my experience and market rates, I'm looking for around 25,000 baht.*
- *Is there any flexibility on the starting salary?*
- *I need to give two weeks' **notice**, so I can start on 1 July.*

## 4. ปิดและติดตาม (IN9)

- *Thank you for meeting me today. I'm very interested in this position.*
- *I look forward to **hearing** from you.* (to + V-ing)
- ส่งอีเมลขอบคุณภายใน 24 ชั่วโมง หัวเรื่อง: *Thank you – [ตำแหน่ง] interview, [วันที่]*

## 5. เช็กลิสต์

- [ ] เตรียมคำถามถามกลับ 3 ข้อ
- [ ] รู้ตัวเลขเงินเดือนที่ต้องการและเหตุผล
"""
J03_VIDEO = video("J03", "5 นาทีสุดท้ายของการสัมภาษณ์", 8, [
    ("0:00–0:40", "Hook", "\"Do you have any questions for us? ถ้าตอบว่าไม่มี คุณเพิ่งเสียโอกาสสุดท้าย\"", "คำถามบนจอ"),
    ("0:40–2:20", "คำถามที่ควรถาม (IN6)", "4 คำถามดี และ 3 คำถามที่ควรเลี่ยง", "การ์ดเขียว/แดง"),
    ("2:20–3:50", "คำถามอ้อม (IN7)", "ประธานก่อนกริยา", "ลูกศรสลับคำ"),
    ("3:50–5:30", "เงินเดือนและวันเริ่มงาน (IN8)", "ประโยคพร้อมใช้", "ตัวอย่างบทพูด"),
    ("5:30–7:20", "ปิดและอีเมลขอบคุณ (IN9) + สาธิต", "ดูด้านล่าง", "ตัวอย่างอีเมล"),
    ("7:20–8:00", "สรุป + งานต่อไป", "\"เตรียมคำถาม 3 ข้อ แล้วทำแบบฝึก 12 ข้อ\"", "ปุ่ม \"เริ่มแบบฝึก\""),
], "**คำถามอ้อม:** \"*Could you tell me when can I expect...* ผิด เพราะคำถามอ้อมต้องเป็น **when I can expect**\"\n\n**เงินเดือน:** \"ตอบตัวเลขพร้อมเหตุผล **Based on my experience and market rates...** ไม่ตอบ as much as possible\"\n\n**look forward to:** \"to ตรงนี้เป็นบุพบท ต้องตามด้วย V-ing → **hearing**\"")

# ======================================================================= J04
J04_RULES = {"EM1": "ขึ้นต้น/ลงท้าย: รู้ชื่อ → Dear Ms. Lee … Yours sincerely / Kind regards · ไม่รู้ชื่อ → Dear Hiring Manager / Dear Sir or Madam … Yours faithfully",
             "EM2": "ระดับภาษา: อีเมลงานใช้ภาษาทางการ ไม่ใช้คำย่อ อีโมจิ สแลง (I would be grateful if... / Could you please...)",
             "EM3": "บอกจุดประสงค์ในบรรทัดแรก: I am writing to + V1 / in response to + คำนาม / regarding",
             "EM4": "ไฟล์แนบและการอ้างอิง: Please find attached... · As discussed... · Further to our conversation..."}
J04_P = [
    T("EM1", "greeting", 4, "B1", "If you don't know the reader's name, the best greeting is ______.", ["Dear Hiring Manager,", "Hey there,", "Dear Friend,", "Hi boss,"],
      "ไม่รู้ชื่อ → ระบุตำแหน่งผู้รับ", ["ไม่เป็นทางการ", "ไม่เหมาะกับอีเมลงาน", "ไม่เป็นทางการ"], "ไม่รู้ชื่อ → Dear + ตำแหน่ง", "solve"),
    T("EM1", "closing_faithfully", 6, "B2", "In British formal letters, \"Dear Sir or Madam\" is usually followed by ______ at the end.",
      ["Yours faithfully", "Yours sincerely", "Cheers", "Love"], "ไม่รู้ชื่อ (Sir or Madam) → Yours faithfully", ["ใช้เมื่อรู้ชื่อ", "ไม่เป็นทางการ", "ใช้กับคนสนิท"], "Sir/Madam → faithfully · ชื่อ → sincerely", "solve"),
    T("EM3", "purpose_to", 4, "B1", "I am writing ______ apply for the position of Sales Coordinator.", ["to", "for", "in order", "so"],
      "I am writing to + V1 (บอกจุดประสงค์)", ["for ตามด้วยคำนาม", "in order ต้องมี to", "so ไม่ใช้ในโครงสร้างนี้"], "I am writing to + V1", "solve"),
    T("EM4", "attached", 4, "B1", "Please find ______ my CV and cover letter.", ["attached", "attach", "attaching", "attachment"],
      "Please find attached = กรุณาดูไฟล์แนบ", ["กริยารูปเดิม", "V-ing", "คำนาม"], "Please find attached", "solve"),
    T("EM2", "register", 4, "B1", "Which sentence is the most formal?",
      ["I would be grateful if you could send me the details.", "Send me the details about the job today.", "Can u send me the details about the job?", "Gimme the details about the job, thanks."],
      "I would be grateful if you could... ทางการที่สุด", ["คำสั่ง", "ใช้คำย่อ u", "สแลง"], "formal = would / could / grateful"),
    T("EM3", "in_response_to", 5, "B1", "I am writing ______ your advertisement on JobsDB.", ["in response to", "in respond of", "responding for", "for response"],
      "in response to + คำนาม = เพื่อตอบ ...", ["ผิดรูปคำ", "ผิดบุพบท", "ผิดโครงสร้าง"], "in response to", "solve"),
    T("EM4", "as_discussed", 5, "B1", "As ______ on the phone, I attach the signed form.", ["discussed", "discussing", "discuss", "to discuss"],
      "As discussed = ตามที่คุยกัน (ลดรูป passive)", ["ผิดรูป", "ผิดรูป", "ผิดรูป"], "As discussed / As requested", "solve"),
    T("EM1", "closing_line", 4, "B1", "Which is the best closing line for a formal email?",
      ["I look forward to hearing from you.", "Hope to hear from you soon OK?", "Write back to me fast.", "Waiting for your answer now."],
      "ประโยคปิดมาตรฐานของอีเมลทางการ", ["ไม่เป็นทางการ", "เป็นคำสั่ง", "ฟังดูเร่ง"], "I look forward to hearing from you."),
    T("EM3", "subject_line", 4, "B1", "Which is the clearest subject line for a job application?",
      ["Application – Accounting Assistant (Ref. AC-102)", "Hello, I hope you are having a great day", "Job (please check my documents)", "Please read this email as soon as you can"],
      "บอกเรื่อง ตำแหน่ง และรหัสอ้างอิง", ["ไม่บอกเรื่อง", "คลุมเครือ", "ไม่บอกเรื่อง"], "subject = เรื่อง + ตำแหน่ง + Ref."),
    T("EM2", "collocation", 5, "B1", "Thank you for ______ the time to read my application.", ["taking", "making", "giving", "doing"],
      "take the time = สละเวลา", ["make time = จัดเวลา (ไม่มี the)", "ไม่ใช้", "ไม่ใช้"], "take the time", "meaning"),
    T("EM1", "kind_regards", 4, "B1", "\"Kind regards\" is used ______.", ["to close a semi-formal email", "to open an email", "only in text messages", "only in emails to close friends"],
      "Kind regards = คำลงท้ายกึ่งทางการ", ["ใช้ลงท้าย ไม่ใช่ขึ้นต้น", "ใช้ในอีเมลงานทั่วไป", "ใช้กับคนที่ไม่สนิทได้"], "regards = ลงท้าย", "solve"),
    T("EM2", "word_choice", 5, "B1", "Could you please ______ receipt of this email?", ["confirm", "conform", "confide", "confine"],
      "confirm receipt = ยืนยันว่าได้รับ", ["ทำตาม", "ไว้ใจบอกความลับ", "จำกัด"], "confirm receipt", "meaning"),
]
J04_M = [
    T("EM1", "closing_sincerely", 5, "B1", "An email that begins \"Dear Ms. Wong\" usually ends with ______.", ["Yours sincerely", "Yours faithfully", "Best wishes, mate", "See ya"],
      "รู้ชื่อ → Yours sincerely", ["ใช้เมื่อไม่รู้ชื่อ", "ไม่เป็นทางการ", "สแลง"], "ชื่อ → sincerely", "solve"),
    T("EM3", "purpose", 4, "B1", "Which is the best first line of a formal email?",
      ["I am writing to enquire about the internship programme.", "Hi, how are you? Long time no see.", "I just wanted to say something.", "So, about that thing we talked about."],
      "บอกจุดประสงค์ทันที", ["ทักทายแบบเพื่อน", "ไม่บอกจุดประสงค์", "คลุมเครือ"], "บรรทัดแรก = จุดประสงค์"),
    T("EM2", "would_appreciate", 5, "B1", "I ______ appreciate it if you could reply by Friday.", ["would", "will be", "am", "should be"],
      "I would appreciate it if you could... = สุภาพ", ["ผิดโครงสร้าง", "ผิดโครงสร้าง", "ผิดโครงสร้าง"], "would appreciate it if", "solve"),
    T("EM2", "register_informal", 5, "B1", "Which sentence is informal?",
      ["Thanks a lot for getting back to me so fast!", "I appreciate your prompt reply.", "Thank you for your timely response.", "I am grateful for your quick response."],
      "Thanks a lot / getting back so fast = ไม่เป็นทางการ", ["ทางการ", "ทางการ", "ทางการ"], "thanks a lot / get back → informal"),
    T("EM4", "preposition", 4, "B1", "I have attached my portfolio ______ your reference.", ["for", "to", "at", "by"],
      "for your reference = เพื่อใช้อ้างอิง", ["ไม่ใช้", "ไม่ใช้", "ไม่ใช้"], "for your reference", "solve"),
    T("EM2", "hesitate", 5, "B1", "Please do not ______ to contact me if you need more information.", ["hesitate", "hesitating", "hesitant", "hesitation"],
      "do not + V1: do not hesitate to = อย่าลังเลที่จะ", ["V-ing", "คุณศัพท์", "คำนาม"], "do not hesitate to", "solve"),
    T("EM4", "further_to", 6, "B2", "Further ______ our conversation yesterday, here is the price list.", ["to", "for", "with", "on"],
      "Further to = ต่อจาก (ใช้ในอีเมลทางการ)", ["ไม่ใช้", "ไม่ใช้", "ไม่ใช้"], "Further to", "solve"),
    T("EM2", "unprofessional", 4, "B1", "Which should NOT appear in a professional email?",
      ["emojis and slang", "a clear subject line", "a polite greeting", "a short signature"],
      "อีโมจิและสแลงไม่เหมาะกับอีเมลงาน", ["ควรมี", "ควรมี", "ควรมี"], "NOT → หาสิ่งที่ไม่เป็นทางการ"),
]
J04_SHEET = """
# J04 เอกสารสรุป: อีเมลงาน 1 โครงสร้างและความสุภาพ

## 1. โครงสร้าง 5 ส่วน

| ส่วน | ตัวอย่าง |
|---|---|
| Subject | Application – Accounting Assistant (Ref. AC-102) |
| Greeting | Dear Ms. Lee, / Dear Hiring Manager, |
| จุดประสงค์ (EM3) | I am writing **to apply for** ... / **in response to** your advertisement |
| รายละเอียด + ไฟล์แนบ (EM4) | **Please find attached** my CV. **As discussed**, ... |
| ปิด | I look forward to hearing from you. Kind regards, [ชื่อ] |

## 2. ขึ้นต้น ↔ ลงท้าย (EM1)

| ขึ้นต้น | ลงท้าย |
|---|---|
| Dear Ms. Lee (รู้ชื่อ) | Yours sincerely / Kind regards |
| Dear Sir or Madam (ไม่รู้ชื่อ) | Yours faithfully |
| Dear Hiring Manager | Kind regards |

## 3. ระดับภาษา (EM2)

| ทางการ | ไม่ทางการ (เลี่ยง) |
|---|---|
| I would be grateful if you could... | Send me... / Can u... |
| I appreciate your prompt reply. | Thanks a lot for getting back so fast! |
| Please do not hesitate to contact me. | Just call me. |

## 4. เช็กลิสต์

- [ ] หัวเรื่องบอกเรื่องชัด
- [ ] ขึ้นต้นและลงท้ายเข้าคู่กัน
- [ ] ไม่มีอีโมจิ คำย่อ สแลง
"""
J04_VIDEO = video("J04", "อีเมลงานที่ HR อ่านจบ", 8, [
    ("0:00–0:40", "Hook", "\"HR อ่านหัวเรื่องและบรรทัดแรกก่อนตัดสินใจว่าจะอ่านต่อไหม\"", "กล่องอีเมล 50 ฉบับ"),
    ("0:40–2:40", "โครงสร้าง 5 ส่วน (EM3, EM4)", "แยกอีเมลตัวอย่างทีละส่วน", "อีเมลไฮไลต์สี"),
    ("2:40–4:00", "ขึ้นต้น ↔ ลงท้าย (EM1)", "sincerely vs faithfully", "ตารางคู่"),
    ("4:00–5:30", "ระดับภาษา (EM2)", "แปลงประโยคไม่ทางการเป็นทางการ", "ก่อน/หลัง"),
    ("5:30–7:20", "สาธิต 3 ข้อ", "ดูด้านล่าง", "ตัวจับเวลา"),
    ("7:20–8:00", "สรุป + งานต่อไป", "\"ทำแบบฝึก 12 ข้อ\"", "ปุ่ม \"เริ่มแบบฝึก\""),
], "**faithfully:** \"ขึ้นต้น **Dear Sir or Madam** = ไม่รู้ชื่อ → ลงท้าย **Yours faithfully**\"\n\n**Please find attached:** \"วลีตายตัว ใช้ **attached** ไม่ใช่ attachment\"\n\n**ทางการ:** \"*Send me the details* เป็นคำสั่ง เปลี่ยนเป็น **I would be grateful if you could send me the details**\"")

# ======================================================================= J05
J05_RULES = {"EM5": "ขอร้องสุภาพ: Would it be possible to...? · Would you mind + V-ing? · Could you please...?",
             "EM6": "ติดตามงาน: I am writing to follow up on... · I wanted to check whether... (รอ 5–7 วันทำการ)",
             "EM7": "ขอโทษ + ทางแก้: Please accept my apologies for... · We apologise for... · Due to + คำนาม",
             "EM8": "cover letter: ย่อหน้า 1 ตำแหน่ง+ที่มา · ย่อหน้า 2 ทำไมฉันเหมาะ · ย่อหน้า 3 ขอสัมภาษณ์"}
J05_P = [
    T("EM6", "follow_up", 4, "B1", "I am ______ to follow up on my application submitted on 3 May.", ["writing", "wrote", "write", "written"],
      "I am writing to... (present continuous)", ["V2", "V1", "V3"], "I am writing to", "solve"),
    T("EM5", "polite_request", 5, "B1", "Which is the most polite request?",
      ["Would it be possible to move the interview to Thursday?", "Change the interview to Thursday.", "I want Thursday, not Wednesday.", "Thursday is better for me, so do it."],
      "Would it be possible to...? สุภาพที่สุด", ["คำสั่ง", "เรียกร้อง", "คำสั่ง"], "Would it be possible...?"),
    T("EM7", "apologies", 5, "B1", "Please accept my ______ for the delay in replying.", ["apologies", "sorry", "apologise", "apologising"],
      "accept my apologies = ขอโทษ (คำนาม)", ["sorry เป็นคุณศัพท์", "กริยา", "V-ing"], "accept my apologies", "solve"),
    T("EM7", "attend", 5, "B1", "Unfortunately, I will be unable to ______ the meeting on Monday.", ["attend", "attend to", "join to", "participate"],
      "attend + สถานที่/งาน (ไม่มี to)", ["attend to = ดูแล", "join ไม่มี to", "participate ต้องมี in"], "attend the meeting", "solve"),
    T("EM8", "cover_letter", 5, "B1", "The first paragraph of a cover letter should ______.",
      ["state the job you are applying for and where you saw it", "list all of your hobbies and interests", "ask about the salary and holidays", "describe your family background"],
      "ย่อหน้าแรก: ตำแหน่ง + ที่มาของประกาศ", ["ไม่เกี่ยว", "ไม่เหมาะ", "ไม่เกี่ยว"], "ย่อหน้า 1 = อะไร + จากไหน"),
    T("EM8", "word_form", 5, "B1", "I believe my retail experience makes me a strong ______ for this position.", ["candidate", "candid", "candidacy", "candle"],
      "a strong candidate = ผู้สมัครที่เหมาะสม", ["คุณศัพท์ = ตรงไปตรงมา", "การเป็นผู้สมัคร (ไม่ใช้กับ a strong ... for)", "เทียน"], "a strong ___ → คน", "solve"),
    T("EM6", "check_whether", 5, "B1", "I have not received a reply yet, so I wanted to ______ whether you received my documents.", ["check", "checking", "checked", "to check"],
      "wanted to + V1", ["V-ing", "V2", "ซ้อน to"], "wanted to + V1", "solve"),
    T("EM7", "asap", 4, "B1", "Thank you for your patience. We will send the documents ______.", ["as soon as possible", "as possible soon", "soon as possible", "as soon possible"],
      "วลีตายตัว as soon as possible", ["ลำดับผิด", "ขาด as", "ขาด as"], "as soon as possible", "solve"),
    T("EM5", "discuss", 5, "B1", "I would like to ______ the possibility of working remotely two days a week.", ["discuss", "discuss about", "talk", "say"],
      "discuss + กรรม (ไม่มี about)", ["discuss ไม่ต้องมี about", "talk ต้องมี about", "say ไม่ใช้กับ possibility"], "discuss something", "solve"),
    T("EM8", "cover_letter_closing", 5, "B1", "Which is the best final sentence for a cover letter?",
      ["I would welcome the opportunity to discuss my application in an interview.", "Please call me now on my mobile so we can talk about the job.",
       "That's all I want to say in my letter, so bye for now.", "I hope you choose me, because I really need money this month."],
      "ปิดด้วยการขอสัมภาษณ์อย่างสุภาพ", ["คำสั่ง", "ไม่เป็นทางการ", "เหตุผลส่วนตัว"], "ย่อหน้าสุดท้าย = ขอสัมภาษณ์"),
    T("EM7", "due_to", 5, "B1", "Due ______ a technical problem, the file was not attached.", ["to", "of", "for", "by"],
      "due to + คำนาม = เนื่องจาก", ["ไม่ใช้", "ไม่ใช้", "ไม่ใช้"], "due to", "solve"),
    T("EM7", "be_able_to", 5, "B1", "I'm afraid I ______ meet the deadline; could we extend it to Friday?", ["won't be able to", "can't be able to", "am not able", "won't can"],
      "won't be able to = จะทำไม่ได้ (อนาคต)", ["can กับ be able to ซ้อนกัน", "ขาด to", "will กับ can ซ้อนกันไม่ได้"], "อนาคตของ can → will be able to", "solve"),
]
J05_M = [
    T("EM6", "confirm", 4, "B1", "I am writing to ______ that I have received the contract.", ["confirm", "confirming", "confirmed", "confirmation"],
      "writing to + V1", ["V-ing", "V2", "คำนาม"], "to + V1", "solve"),
    T("EM5", "would_you_mind", 5, "B1", "Would you mind ______ me the updated schedule?", ["sending", "to send", "send", "sent"],
      "Would you mind + V-ing", ["ไม่ตามด้วย to V", "ต้องเป็น V-ing", "V2"], "mind → V-ing", "solve"),
    T("EM7", "apologise_for", 4, "B1", "We apologise ______ any inconvenience this may cause.", ["for", "of", "with", "to"],
      "apologise for + สิ่งที่ผิด", ["ไม่ใช้", "ไม่ใช้", "apologise to + คน"], "apologise for", "solve"),
    T("EM6", "follow_up_timing", 5, "B1", "Which follow-up is the most appropriate?",
      ["It has been a week since my interview, so I am following up politely.", "It has been one hour since my interview; any news?", "I haven't heard from you, so I'm quite angry.", "Why haven't you replied to me yet?"],
      "ติดตามหลัง 5–7 วันอย่างสุภาพ", ["เร็วเกินไป", "แสดงอารมณ์", "กล่าวหา"], "follow-up = รอพอสมควร + สุภาพ"),
    T("EM8", "because", 5, "B1", "I am particularly interested in this role ______ it combines marketing and design.", ["because", "because of", "due to", "despite"],
      "because + ประโยค (มีประธาน+กริยา)", ["ตามด้วยคำนาม", "ตามด้วยคำนาม", "ความหมายตรงข้าม"], "+ ประโยค → because", "solve"),
    T("EM5", "if", 4, "B1", "Please let me know ______ you need any further information.", ["if", "unless", "whether or", "that"],
      "let me know if = แจ้งหากต้องการ", ["ความหมายตรงข้าม", "ไม่ครบโครงสร้าง", "ไม่เข้าความหมาย"], "let me know if", "solve"),
    T("EM7", "sorry_to_hear", 4, "B1", "I am ______ to hear that the order arrived damaged.", ["sorry", "sorrow", "apologise", "regret"],
      "be sorry to hear = เสียใจที่ทราบ", ["คำนาม", "กริยา (ไม่ใช้หลัง am)", "กริยา (ไม่ใช้หลัง am)"], "am + adj → sorry", "solve"),
    T("EM4", "attached_are", 6, "B2", "Attached ______ the documents you requested.", ["are", "is", "be", "being"],
      "ประโยคกลับ ประธานจริง = the documents (พหูพจน์) → are", ["ผันผิดพจน์", "ไม่ผัน", "ไม่ใช่กริยาแท้"], "Attached + be + ประธานจริง", "solve"),
]
J05_SHEET = """
# J05 เอกสารสรุป: อีเมลงาน 2 ขอร้อง ติดตาม ขอโทษ และ cover letter

## 1. ขอร้อง (EM5)

- *Would it be possible to move the interview to Thursday?*
- *Would you mind **sending** me the schedule?* (mind + V-ing)
- *I would like to **discuss** the possibility of...* (ไม่มี about)

## 2. ติดตาม (EM6)

- *I am writing to follow up on my application submitted on 3 May.*
- *I wanted to check whether you received my documents.*
- รอ 5–7 วันทำการก่อนติดตาม

## 3. ขอโทษ + ทางแก้ (EM7)

- *Please accept my apologies for the delay.* · *We apologise **for** any inconvenience.*
- *Due **to** a technical problem, ...* · *I won't be able to meet the deadline; could we extend it to Friday?*

## 4. Cover letter 3 ย่อหน้า (EM8)

| ย่อหน้า | เขียนอะไร |
|---|---|
| 1 | ตำแหน่งที่สมัคร + เห็นประกาศที่ไหน |
| 2 | ทำไมฉันเหมาะ: ทักษะ 2–3 ข้อ + ตัวอย่าง |
| 3 | I would welcome the opportunity to discuss my application in an interview. |

## 5. เช็กลิสต์

- [ ] ขอร้องด้วย Would / Could ทุกครั้ง
- [ ] ขอโทษแล้วบอกทางแก้
- [ ] cover letter ไม่เกิน 1 หน้า
"""
J05_VIDEO = video("J05", "อีเมลขอร้อง ติดตาม ขอโทษ และ Cover Letter", 9, [
    ("0:00–0:40", "Hook", "\"ส่งใบสมัครไปแล้วเงียบ ส่งอีเมลติดตามอย่างไรไม่ให้ดูเร่ง\"", "กล่องอีเมล"),
    ("0:40–2:20", "ขอร้อง (EM5)", "Would it be possible / Would you mind", "ก่อน/หลัง"),
    ("2:20–3:40", "ติดตาม (EM6)", "จังหวะและประโยคพร้อมใช้", "ปฏิทิน 7 วัน"),
    ("3:40–5:00", "ขอโทษ + ทางแก้ (EM7)", "apologies for, due to, won't be able to", "ตัวอย่างอีเมล"),
    ("5:00–7:00", "Cover letter 3 ย่อหน้า (EM8)", "เขียนจากประกาศงานจริง (สมมติ)", "จดหมายตัวอย่าง"),
    ("7:00–8:30", "สาธิต 3 ข้อ", "ดูด้านล่าง", "ตัวจับเวลา"),
    ("8:30–9:00", "สรุป + งานต่อไป", "\"ทำแบบฝึก 12 ข้อ\"", "ปุ่ม \"เริ่มแบบฝึก\""),
], "**discuss:** \"*discuss about* ผิดบ่อยที่สุด discuss มีกรรมได้เลย → **discuss the possibility**\"\n\n**apologies:** \"accept my ___ ต้องเป็นคำนาม → **apologies**\"\n\n**be able to:** \"will กับ can อยู่ด้วยกันไม่ได้ อนาคตใช้ **won't be able to**\"")

# ======================================================================= J06
J06_RULES = {"CV1": "ขึ้นต้น bullet ด้วยคำกริยาเชิงรุก ไม่ใช้ I (Led, Managed, Increased, Reduced)",
             "CV2": "bullet ในรายการเดียวกันใช้รูปเดียวกัน (parallel): answering, processing, updating",
             "CV3": "งานปัจจุบัน → V1 (Manage) · งานเก่า → V2 (Managed)",
             "CV4": "ใส่ตัวเลข: ร้อยละ จำนวนคน เวลา (Increased sales by 20% in six months)",
             "CV5": "ศัพท์ CV: profile · education · proficient in · fluent in · internship · references available upon request"}
J06_P = [
    T("CV4", "strong_bullet", 4, "B1", "Which is the strongest CV bullet point?",
      ["Increased online sales by 20% in six months.", "I was responsible for some sales things.", "Sales were done by me sometimes.", "Doing sales and other stuff."],
      "กริยาเชิงรุก + ตัวเลข + ระยะเวลา", ["คลุมเครือ ใช้ I", "passive และคลุมเครือ", "ไม่เป็นทางการ"], "action verb + ตัวเลข"),
    T("CV2", "parallel", 5, "B1", "Responsibilities: answering customer emails, ______ orders and updating the database.", ["processing", "process", "processed", "to process"],
      "รายการเดียวกันต้องเป็นรูปเดียวกัน (V-ing)", ["ไม่ขนาน", "ไม่ขนาน", "ไม่ขนาน"], "ดูรูปของรายการอื่น", "solve"),
    T("CV3", "past_role", 5, "B1", "2021–2023, Hotel ABC: ______ guest complaints at the front desk.", ["Handled", "Handle", "Handling", "Have handled"],
      "งานที่จบแล้ว → V2", ["V1 ใช้กับงานปัจจุบัน", "ไม่ใช่รูปที่ใช้กับงานเก่า", "ไม่ใช้ have ใน CV"], "งานเก่า → V2", "solve"),
    T("CV3", "current_role", 5, "B1", "2023–present, Bright Co.: ______ a team of four sales staff.", ["Manage", "Managed", "Had managed", "Was managed"],
      "งานปัจจุบัน (present) → V1", ["V2 ใช้กับงานเก่า", "ผิดกาล", "passive ผิดความหมาย"], "present → V1", "solve"),
    T("CV1", "action_verb", 4, "B1", "Which is the strongest action verb for a CV?", ["Led", "Helped with", "Was part of", "Tried"],
      "Led แสดงบทบาทนำ", ["อ่อนกว่า", "ไม่แสดงบทบาท", "แสดงว่าไม่สำเร็จ"], "เลือกกริยาที่แสดงบทบาทชัด", "meaning"),
    T("CV5", "preposition", 4, "B1", "Proficient ______ Microsoft Excel and Google Sheets.", ["in", "at", "on", "of"],
      "proficient in = ชำนาญ", ["ไม่ใช้", "ไม่ใช้", "ไม่ใช้"], "proficient in", "solve"),
    T("CV5", "word_form", 4, "B1", "Languages: Thai (native), English (______)", ["fluent", "fluency", "fluently", "flow"],
      "คุณศัพท์บอกระดับภาษา", ["คำนาม", "กริยาวิเศษณ์", "คำนามอื่น"], "native / fluent / intermediate", "solve"),
    T("CV5", "what_to_omit", 4, "B1", "Which should NOT usually appear on a CV for an international company?",
      ["your blood type", "your work experience", "your education", "your contact details"],
      "ข้อมูลส่วนตัวที่ไม่เกี่ยวกับงานไม่ควรใส่", ["ควรใส่", "ควรใส่", "ควรใส่"], "NOT → ข้อมูลส่วนตัวที่ไม่เกี่ยว"),
    T("CV5", "profile", 5, "B1", "A short summary at the top of a CV describing your skills and goals is a ______.",
      ["professional profile", "job advertisement", "cover page", "reference letter"], "profile = สรุปตัวเองด้านบน CV",
      ["ประกาศของบริษัท", "ไม่ใช่ส่วนของ CV", "จดหมายจากผู้อื่น"], "top summary → profile", "meaning"),
    T("CV4", "quantify", 4, "B1", "Which bullet point is the most specific?",
      ["Trained 15 new staff in customer service.", "Trained many people over the years.", "Did a lot of training for the team.", "Was good at training new people."],
      "มีตัวเลขและเรื่องที่ชัด", ["ไม่มีตัวเลข", "คลุมเครือ", "ไม่มีหลักฐาน"], "หา bullet ที่มีตัวเลข"),
    T("CV5", "upon_request", 5, "B1", "References available ______ request.", ["upon", "in", "at", "by"],
      "available upon request = มีให้เมื่อร้องขอ", ["ไม่ใช้", "ไม่ใช้", "ไม่ใช้"], "upon request", "solve"),
    T("CV5", "spelling", 4, "B1", "Which word is spelled correctly?", ["responsible", "responsable", "resposible", "responsibel"],
      "responsible สะกดด้วย -ible", ["-able ผิด", "ขาด n", "สลับ le"], "-sible", "solve"),
]
J06_M = [
    T("CV4", "strong_bullet", 4, "B1", "Which is the strongest CV bullet point?",
      ["Reduced delivery time from five days to two.", "Delivery time was something I worked on.", "I think I made delivery faster.", "Responsible for delivery and other tasks."],
      "กริยาเชิงรุก + ผลที่วัดได้", ["passive คลุมเครือ", "ไม่มั่นใจ", "บอกแค่หน้าที่ ไม่บอกผล"], "action verb + ผล"),
    T("CV2", "parallel", 5, "B1", "Skills: planning events, managing budgets and ______ with suppliers.", ["negotiating", "negotiate", "negotiated", "to negotiate"],
      "ขนานกับ planning, managing → V-ing", ["ไม่ขนาน", "ไม่ขนาน", "ไม่ขนาน"], "ดูรูปของรายการอื่น", "solve"),
    T("CV3", "past_role", 5, "B1", "2019–2022, Siam Foods: ______ monthly reports for the finance director.", ["Prepared", "Prepare", "Preparing", "Have prepared"],
      "งานที่จบแล้ว → V2", ["ใช้กับงานปัจจุบัน", "ไม่ใช่รูปที่ใช้", "ไม่ใช้ใน CV"], "งานเก่า → V2", "solve"),
    T("CV5", "section_heading", 4, "B1", "Which CV section lists your degrees?", ["Education", "Experience", "Interests", "References"],
      "Education = การศึกษา", ["ประสบการณ์ทำงาน", "งานอดิเรก", "บุคคลอ้างอิง"], "degree → Education", "solve"),
    T("CV5", "word_form", 4, "B1", "Excellent ______ skills in English and Thai.", ["communication", "communicate", "communicative", "communicator"],
      "communication skills (คำนามขยายคำนาม)", ["กริยา", "คุณศัพท์ (ไม่ใช้ใน collocation นี้)", "ผู้สื่อสาร"], "___ skills → communication", "solve"),
    T("CV5", "internship", 4, "B1", "A short position for students to gain work experience is an ______.", ["internship", "intern", "interview", "interval"],
      "internship = การฝึกงาน", ["intern = ตัวผู้ฝึกงาน", "การสัมภาษณ์", "ช่วงพัก"], "position → internship", "meaning"),
    T("CV1", "action_verb", 5, "B1", "Which verb best replaces \"was in charge of\" in a CV bullet?", ["Supervised", "Looked", "Did", "Got"],
      "Supervised = ควบคุมดูแล แสดงบทบาทชัด", ["ไม่ได้ความหมาย", "อ่อน", "อ่อน"], "in charge of → supervised / managed", "meaning"),
    T("CV5", "preposition", 4, "B1", "Achieved a TOEIC score ______ 850 in 2025.", ["of", "at", "with", "for"],
      "a score of + ตัวเลข", ["ไม่ใช้", "ไม่ใช้", "ไม่ใช้"], "a score of", "solve"),
]
J06_SHEET = """
# J06 เอกสารสรุป: ภาษาใน CV

## 1. Bullet ที่ดี = กริยาเชิงรุก + งาน + ตัวเลข (CV1, CV4)

| อ่อน | แข็ง |
|---|---|
| I was responsible for sales. | **Increased** online sales **by 20%** in six months. |
| Did a lot of training. | **Trained 15** new staff in customer service. |
| Was in charge of the team. | **Supervised** a team of four. |

**กริยาเชิงรุก:** led, managed, supervised, increased, reduced, launched, trained, organised, negotiated, prepared

## 2. รูปให้ขนานกัน (CV2)

*Responsibilities: answer**ing** emails, process**ing** orders, updat**ing** the database*

## 3. Tense (CV3)

| งาน | รูป |
|---|---|
| ปัจจุบัน (2023–present) | **Manage** a team of four. |
| ที่เก่า (2019–2022) | **Prepared** monthly reports. |

## 4. ศัพท์และส่วนต่าง ๆ (CV5)

Profile · Experience · Education · Skills (proficient **in** Excel, fluent English) · Internship · References available **upon** request

**ไม่ใส่:** กรุ๊ปเลือด ศาสนา น้ำหนัก ส่วนสูง (สำหรับบริษัทต่างชาติ)

## 5. เช็กลิสต์

- [ ] ทุก bullet ขึ้นต้นด้วยกริยา ไม่มี I
- [ ] อย่างน้อยครึ่งหนึ่งมีตัวเลข
- [ ] งานปัจจุบัน V1 งานเก่า V2
"""
J06_VIDEO = video("J06", "แปลง CV ภาษาอังกฤษให้ดูมืออาชีพ", 8, [
    ("0:00–0:40", "Hook", "\"HR ใช้เวลาอ่าน CV ประมาณ 7 วินาที bullet แรกต้องแรง\"", "CV + นาฬิกา"),
    ("0:40–2:40", "กริยาเชิงรุก + ตัวเลข (CV1, CV4)", "แปลง bullet อ่อนเป็นแข็ง 3 ตัวอย่าง", "ก่อน/หลัง"),
    ("2:40–3:50", "Parallel (CV2)", "รายการต้องรูปเดียวกัน", "ไฮไลต์ -ing"),
    ("3:50–5:00", "Tense (CV3)", "ปัจจุบัน V1 ที่เก่า V2", "ไทม์ไลน์งาน"),
    ("5:00–6:20", "ส่วนต่าง ๆ และสิ่งที่ไม่ใส่ (CV5)", "profile, proficient in, upon request", "CV ตัวอย่าง"),
    ("6:20–7:30", "สาธิต 3 ข้อ", "ดูด้านล่าง", "ตัวจับเวลา"),
    ("7:30–8:00", "สรุป + งานต่อไป", "\"แก้ CV ของคุณ 3 bullet แล้วทำแบบฝึก 12 ข้อ\"", "ปุ่ม \"เริ่มแบบฝึก\""),
], "**bullet ที่ดี:** \"หา bullet ที่มีตัวเลข **Increased online sales by 20%** ชนะทุกตัวเลือก\"\n\n**parallel:** \"answering ..., ___ orders and updating → ต้องเป็น **processing**\"\n\n**tense:** \"2021–2023 จบแล้ว → **Handled**\"")

# ======================================================================= J07
J07_RULES = {"WP1": "โทรศัพท์: This is [ชื่อ] from... · Could I speak to...? · I'll put you through · Can I take a message? · Who's calling?",
             "WP2": "ประชุม: Could you clarify...? · I'd like to add... · Let's move on to... · To sum up...",
             "WP3": "small talk: ตอบ + ถามกลับ (How about you?) · ต้อนรับเพื่อนร่วมงาน (Welcome to the team!)",
             "WP4": "ขอความช่วยเหลือ/ไม่เห็นด้วยอย่างสุภาพ: Sorry to bother you, but... · I see what you mean, but..."}
J07_P = [
    T("WP1", "phone_opening", 4, "B1", "\"Good morning, ABC Company. How can I help you?\" Which reply is best?",
      ["Hello, this is Nok from XYZ. Could I speak to Mr. Chen, please?", "Hello, I am Nok. Give me Mr. Chen on the phone now.",
       "Who are you? I want to talk to Mr. Chen right now.", "Mr. Chen, please. It's urgent, so hurry up."],
      "แนะนำตัว (This is ... from ...) + ขอสายอย่างสุภาพ", ["คำสั่ง", "ไม่สุภาพ", "ห้วนเกินไป"], "โทรศัพท์: This is + Could I speak to"),
    T("WP1", "take_message", 4, "B1", "I'm sorry, he's in a meeting. Can I ______ a message?", ["take", "make", "get", "do"],
      "take a message = รับฝากข้อความ", ["ไม่ใช้", "ไม่ใช้", "ไม่ใช้"], "take / leave a message", "solve"),
    T("WP1", "put_through", 5, "B1", "Please hold on. I'll put you ______.", ["through", "across", "over", "up"],
      "put someone through = โอนสาย", ["ไม่ใช้", "ไม่ใช้", "put up = ให้พัก"], "put you through", "meaning"),
    T("WP1", "spell", 4, "B1", "Could you ______ that, please? I didn't catch your name.", ["spell", "spelling", "to spell", "spelled"],
      "Could you + V1", ["V-ing", "ซ้อน to", "V2"], "Could you + V1", "solve"),
    T("WP2", "clarify", 5, "B1", "Sorry to interrupt, but could you ______ what you mean by \"Q3 targets\"?", ["clarify", "clear", "clearly", "clarity"],
      "clarify = อธิบายให้ชัด (กริยา)", ["clear ใช้ในความหมายนี้ไม่ได้", "กริยาวิเศษณ์", "คำนาม"], "could you + กริยา → clarify", "solve"),
    T("WP2", "move_on", 4, "B1", "I think we've covered this point. Let's ______ on to the budget.", ["move", "run", "take", "put"],
      "move on to = ไปหัวข้อถัดไป", ["ไม่ใช้", "ไม่ใช้", "ไม่ใช้"], "move on to", "meaning"),
    T("WP3", "small_talk", 4, "A2", "\"How was your weekend?\" Which reply is best?",
      ["Great, thanks. I went hiking with friends. How about yours?", "Weekend. Nothing special happened, really.", "Why do you ask me about my weekend?", "That's not your business, to be honest."],
      "ตอบ + เล่าสั้น ๆ + ถามกลับ", ["ห้วนเกินไป", "ไม่เป็นมิตร", "ไม่สุภาพ"], "small talk = ตอบ + ถามกลับ"),
    T("WP4", "ask_help", 4, "B1", "You're new at work. Which is the best way to ask for help?",
      ["Sorry to bother you, but could you show me how to use the printer?", "Printer. It doesn't work. Help me with it now.",
       "You must show me how this printer works right now.", "Why is this printer so stupid? Nobody fixes anything."],
      "ขอโทษที่รบกวน + ขอร้องสุภาพ", ["ห้วน", "คำสั่ง", "บ่น"], "Sorry to bother you, but could you...?"),
    T("WP1", "get_back", 4, "B1", "I'll get ______ to you by the end of the day.", ["back", "again", "return", "over"],
      "get back to someone = ติดต่อกลับ", ["ไม่ใช้", "ไม่ใช้", "ไม่ใช้"], "get back to", "meaning"),
    T("WP2", "schedule", 4, "B1", "Let's ______ a meeting for next Tuesday at 10.", ["schedule", "take place", "put out", "give up"],
      "schedule a meeting = นัดประชุม", ["take place ไม่มีกรรม", "ดับ/เผยแพร่", "เลิก"], "schedule a meeting", "meaning"),
    T("WP2", "agree", 4, "B1", "I completely ______ with you on this point.", ["agree", "agreed", "agreement", "agreeing"],
      "I agree with = เห็นด้วย (ไม่ใช่ I am agree)", ["V2 ผิดกาล", "คำนาม", "V-ing"], "I agree (ไม่มี am)", "solve"),
    T("WP2", "postpone", 5, "B1", "Could we ______ the meeting until Thursday?", ["postpone", "prevent", "pretend", "protect"],
      "postpone = เลื่อนออกไป", ["ป้องกัน", "แกล้งทำ", "ปกป้อง"], "until + วัน → postpone", "meaning"),
]
J07_M = [
    T("WP1", "phone_from", 4, "B1", "Hello, this is Mai ______ the HR department.", ["from", "by", "to", "for"],
      "This is [ชื่อ] from [หน่วยงาน]", ["ไม่ใช้", "ไม่ใช้", "ไม่ใช้"], "this is ... from", "solve"),
    T("WP1", "whos_calling", 4, "B1", "Can I ask who's ______, please?", ["calling", "call", "called", "to call"],
      "who's calling = ใครโทรมา (is + V-ing)", ["ต้องเป็น V-ing", "ไม่ใช่ passive", "ผิดโครงสร้าง"], "who's calling", "solve"),
    T("WP1", "leave_message", 3, "A2", "He's not at his desk at the moment. Would you like to leave a ______?", ["message", "massage", "messenger", "mess"],
      "leave a message = ฝากข้อความ", ["นวด", "ผู้ส่งสาร", "ความรก"], "leave a message", "meaning"),
    T("WP2", "sum_up", 4, "B1", "To sum ______, we agree to launch the campaign in March.", ["up", "down", "out", "off"],
      "to sum up = สรุป", ["ไม่ใช้", "ไม่ใช้", "ไม่ใช้"], "to sum up", "meaning"),
    T("WP3", "welcome", 3, "A2", "\"Nice to meet you. I'm the new accountant.\" Which reply is best?",
      ["Nice to meet you too. Welcome to the team!", "Me too. I'm the new accountant too.", "Yes, I am too. Nice, nice.", "OK. Bye for now, see you later."],
      "ตอบรับ + ต้อนรับ", ["ไม่ได้ความหมาย", "ไม่ได้ความหมาย", "ไม่เป็นมิตร"], "Nice to meet you → too + welcome", "solve"),
    T("WP2", "follow", 5, "B1", "I'm not sure I ______. Could you explain it again?", ["follow", "follows", "following", "followed"],
      "I'm not sure I follow = ไม่แน่ใจว่าเข้าใจ (I + V1)", ["ผิดพจน์", "ขาด am", "ผิดกาล"], "I follow = I understand", "solve"),
    T("WP2", "break", 3, "A2", "Let's take a short ______ and come back at 3:15.", ["break", "brake", "broke", "breaking"],
      "take a break = พัก", ["เบรกรถ", "V2", "V-ing"], "take a break", "solve"),
    T("WP4", "disagree_politely", 4, "B1", "Your manager suggests a plan that you think won't work. What is the best reply?",
      ["I see what you mean, but I have a different idea.", "No, that's just wrong and it won't work.", "You don't understand anything about this.", "That's a terrible plan; let's forget it."],
      "ยอมรับก่อน + but + ความเห็นของตน", ["ตรงเกินไป", "ดูถูก", "หยาบ"], "I see what you mean, but..."),
]
J07_SHEET = """
# J07 เอกสารสรุป: โทรศัพท์ ประชุม และ small talk

## 1. โทรศัพท์ (WP1)

| สถานการณ์ | ประโยค |
|---|---|
| แนะนำตัว | Hello, this is Nok **from** XYZ. |
| ขอสาย | Could I speak to Mr. Chen, please? |
| โอนสาย | Please hold on. I'll put you **through**. |
| ไม่อยู่ | He's in a meeting. Can I **take** a message? / Would you like to **leave** a message? |
| ถามชื่อ | Can I ask who's calling? · Could you spell that, please? |
| โทรกลับ | I'll get **back** to you by the end of the day. |

## 2. ประชุม (WP2)

Could you clarify...? · I'd like to add... · Let's move on to... · Could we postpone the meeting until...? · To sum up, ...

## 3. Small talk (WP3)

ตอบ + เล่าสั้น ๆ + ถามกลับ: *Great, thanks. I went hiking. How about yours?*

## 4. ขอความช่วยเหลือ / ไม่เห็นด้วย (WP4)

*Sorry to bother you, but could you...?* · *I see what you mean, but I have a different idea.*

## 5. เช็กลิสต์

- [ ] ฝึกบทโทรศัพท์ 1 รอบกับเพื่อน
- [ ] จำประโยคประชุม 5 ประโยค
"""
J07_VIDEO = video("J07", "ภาษาอังกฤษในที่ทำงานวันแรก", 8, [
    ("0:00–0:40", "Hook", "\"วันแรกที่ทำงาน โทรศัพท์ดัง ประชุมเริ่ม เพื่อนร่วมงานทักทาย พร้อมหรือยัง\"", "ฉากออฟฟิศ"),
    ("0:40–2:40", "โทรศัพท์ (WP1)", "บทสนทนารับสาย โอนสาย ฝากข้อความ", "บทพูด"),
    ("2:40–4:20", "ประชุม (WP2)", "5 ประโยค", "การ์ด"),
    ("4:20–5:40", "Small talk และขอความช่วยเหลือ (WP3, WP4)", "ตอบ + ถามกลับ, Sorry to bother you", "ฉากจำลอง"),
    ("5:40–7:20", "สาธิต 3 ข้อ", "ดูด้านล่าง", "ตัวจับเวลา"),
    ("7:20–8:00", "สรุป + งานต่อไป", "\"ทำแบบฝึก 12 ข้อ\"", "ปุ่ม \"เริ่มแบบฝึก\""),
], "**put through:** \"โอนสาย = **put you through** จำเป็นวลี\"\n\n**take a message:** \"คนรับสาย **take** a message คนโทร **leave** a message\"\n\n**agree:** \"*I am agree* ผิดบ่อยมาก agree เป็นกริยา → **I agree**\"")

# ======================================================================= J08 + JR-001
JR = {
    "in": [
        T("IN1", "self_intro", 4, "B1", "An interviewer says, \"So, tell us a bit about your background.\" Which reply is best?",
          ["I'm an accountant with three years' experience in tax, and I'd like to grow in a bigger firm.", "I'm 26 years old, I'm single, and I live with my parents in Lampang.",
           "To be honest, I don't really know where to start, so I'll just talk.", "I love K-dramas, cats and cooking, and I travel abroad every holiday."],
          "ปัจจุบัน → อดีต → อนาคต เกี่ยวกับงาน", ["ข้อมูลส่วนตัว", "ไม่มั่นใจ", "งานอดิเรก"], "Present → Past → Future"),
        T("IN3", "star", 4, "B1", "In STAR, which part explains what you did yourself?", ["Action", "Situation", "Task", "Result"],
          "Action = สิ่งที่ฉันทำ", ["พื้นหลัง", "หน้าที่ที่ได้รับ", "ผล"], "A = Action", "solve"),
        T("IN5", "present_perfect", 5, "B1", "I ______ as a tour guide since 2020.", ["have worked", "worked", "work", "am working"],
          "since → present perfect", ["V2 ใช้กับ since ไม่ได้", "ไม่ใช้กับ since", "ไม่ใช้กับ since"], "since → have V3", "solve"),
        T("IN4", "weakness", 5, "B1", "\"Tell us about an area you are working to improve.\" Which reply is best?",
          ["I find delegating hard, so I now give small tasks to junior staff each week.", "I never make any mistakes at work, so I don't really have one.",
           "I'm simply too nice to everyone, and people take advantage of it.", "I don't really like working hard, but I always finish eventually."],
          "จุดอ่อนจริง + กำลังแก้", ["ไม่น่าเชื่อ", "ไม่จริงใจ", "ร้ายแรง"], "จุดอ่อน + so now I..."),
        T("IN7", "indirect_question", 5, "B1", "Could you tell me ______?",
          ["how many people are in the team", "how many people are there in the team?", "how many people the team is in", "how many are people in the team"],
          "คำถามอ้อม: ประธาน + กริยา", ["ลำดับคำถามตรง", "ผิดความหมาย", "ลำดับผิด"], "S + V", "solve"),
        T("IN8", "willing", 5, "B1", "I'm ______ to relocate to Bangkok if necessary.", ["willing", "wanting", "wishing", "will"],
          "be willing to = ยินดีที่จะ", ["ไม่ใช้ am wanting to", "ไม่ใช้ในความหมายนี้", "will ไม่ตามหลัง am"], "be willing to", "meaning"),
        T("IN4", "company_motivation", 5, "B1", "\"What attracted you to this company?\" Which answer is best?",
          ["Your focus on staff training and your growth in Southeast Asia.", "It's very near my house.", "My friend works here and says it's easy.", "I applied to every company I could find."],
          "เหตุผลเฉพาะของบริษัท", ["เหตุผลส่วนตัว", "ไม่จริงจัง", "แสดงว่าไม่ได้เลือก"], "เหตุผลเฉพาะบริษัท"),
        T("IN9", "enjoy_ing", 4, "B1", "I really enjoyed ______ more about the role today.", ["learning", "to learn", "learn", "learned"],
          "enjoy + V-ing", ["ไม่ตามด้วย to V", "ต้องเป็น V-ing", "V2"], "enjoy → V-ing", "solve"),
        T("IN2", "background", 4, "B1", "I have a strong ______ in customer service.", ["background", "backyard", "backward", "backbone"],
          "background in = พื้นฐาน/ประสบการณ์ด้าน", ["สนามหลังบ้าน", "ถอยหลัง", "กระดูกสันหลัง"], "background in", "meaning"),
        T("IN8", "salary", 6, "B2", "\"What salary are you expecting?\" Which answer is best?",
          ["Something in line with the market for this level, around 30,000 baht.", "100,000 baht, because I won't work for less than that.",
           "Money isn't important to me at all; I just want to keep busy.", "Just pay me whatever you like; any amount you choose is fine."],
          "ตัวเลข + เหตุผล", ["ข่มขู่", "ไม่น่าเชื่อ", "ไม่ให้ข้อมูล"], "ตัวเลข + อ้างตลาด"),
    ],
    "em": [
        T("EM1", "closing_sincerely", 4, "B1", "An email to \"Dear Mr. Tanaka\" should end with ______.", ["Yours sincerely,", "Yours faithfully,", "Cheers mate,", "Love,"],
          "รู้ชื่อ → sincerely", ["ไม่รู้ชื่อ", "สแลง", "ไม่เหมาะ"], "ชื่อ → sincerely", "solve"),
        T("EM3", "regarding", 5, "B1", "I am writing ______ the Customer Service Officer position advertised on your website.", ["regarding", "regard", "regards", "regarded"],
          "regarding = เกี่ยวกับ", ["กริยา", "คำลงท้าย/คำนาม", "V3"], "I am writing regarding", "solve"),
        T("EM4", "article", 4, "B1", "Please find attached ______ copy of my certificate.", ["a", "an", "much", "some"],
          "a copy (นามนับได้ เสียงพยัญชนะ)", ["copy ขึ้นต้นเสียงพยัญชนะ", "much ใช้กับนามนับไม่ได้", "some ไม่ใช้กับเอกพจน์นับได้"], "a + พยัญชนะ", "solve"),
        T("EM2", "register", 4, "B1", "Which sentence is the most formal?",
          ["I would appreciate a response at your earliest convenience.", "Please reply to me as soon as you possibly can!!!",
           "Answer me quickly, because I am waiting for this.", "Write back to me now pls, it's really urgent ok."],
          "at your earliest convenience = ทางการ", ["ตัวย่อและอัศเจรีย์", "คำสั่ง", "คำย่อ"], "formal = appreciate / convenience"),
        T("EM7", "letting", 5, "B1", "Thank you for ______ me know about the change.", ["letting", "let", "to let", "allowing"],
          "Thank you for + V-ing; let me know", ["ต้องเป็น V-ing", "ไม่ใช้ to", "allow me know ผิด (ต้อง allow me to know)"], "for + V-ing", "solve"),
        T("EM7", "apologise_for", 4, "B1", "I apologise ______ not replying sooner.", ["for", "of", "with", "to"],
          "apologise for + V-ing", ["ไม่ใช้", "ไม่ใช้", "apologise to + คน"], "apologise for", "solve"),
        T("EM5", "whether", 5, "B1", "Could you please confirm ______ the meeting is still on for Monday?", ["whether", "what", "which", "who"],
          "confirm whether = ยืนยันว่า ... หรือไม่", ["ไม่ใช้กับ yes/no", "ไม่ใช้กับ yes/no", "ไม่ใช้กับ yes/no"], "yes/no → whether / if", "solve"),
        T("EM3", "subject_line", 4, "B1", "Which is the best subject line for a leave request?",
          ["Request for annual leave – 12–14 June", "Hi, just a quick question for you", "About my leave and other things", "I need some days off next month!!!"],
          "บอกเรื่องและวันที่ชัด", ["ไม่บอกเรื่อง", "คลุมเครือ", "ไม่เป็นทางการ"], "subject = เรื่อง + วันที่"),
    ],
    "cv": [
        T("CV4", "strong_bullet", 4, "B1", "Which is the strongest CV bullet point?",
          ["Cut printing costs by 15% by moving reports online.", "Did some cost cutting in the office.", "Costs were cut while I was there.", "I think costs went down a bit."],
          "กริยาเชิงรุก + ตัวเลข + วิธี", ["คลุมเครือ", "passive", "ไม่มั่นใจ"], "action verb + ตัวเลข"),
        T("CV2", "parallel", 5, "B1", "Skills: data analysis, report writing and ______.", ["project planning", "to plan projects", "plan projects", "planned projects"],
          "รายการเป็นคำนาม → project planning", ["ไม่ขนาน", "ไม่ขนาน", "ไม่ขนาน"], "ดูรูปของรายการอื่น", "solve"),
        T("CV3", "past_role", 5, "B1", "2018–2021, Lanna Travel: ______ the company website and social media.", ["Updated", "Update", "Updating", "Have updated"],
          "งานเก่า → V2", ["งานปัจจุบัน", "ไม่ใช่รูปที่ใช้", "ไม่ใช้ใน CV"], "งานเก่า → V2", "solve"),
        T("CV5", "fluent_in", 4, "B1", "Fluent ______ English and Japanese.", ["in", "at", "on", "with"],
          "fluent in + ภาษา", ["ไม่ใช้", "ไม่ใช้", "ไม่ใช้"], "fluent in", "solve"),
        T("CV5", "what_to_omit", 4, "B1", "Which is NOT normally included on an international CV?", ["your religion", "your skills", "your education", "your email address"],
          "ข้อมูลส่วนตัวที่ไม่เกี่ยวกับงาน", ["ควรมี", "ควรมี", "ควรมี"], "NOT → ข้อมูลส่วนตัว"),
        T("CV5", "section_heading", 3, "A2", "\"Bachelor of Business Administration, Khon Kaen University, 2022\" belongs under ______.", ["Education", "Experience", "Hobbies", "Objective"],
          "ปริญญา → Education", ["งาน", "งานอดิเรก", "เป้าหมาย"], "degree → Education", "solve"),
    ],
    "wp": [
        T("WP1", "put_through", 4, "B1", "\"Could I speak to the sales manager, please?\" \"One moment, please. I'll ______ you through.\"", ["put", "take", "get", "give"],
          "put you through = โอนสาย", ["ไม่ใช้", "ไม่ใช้", "ไม่ใช้"], "put through", "meaning"),
        T("WP2", "catch", 4, "B1", "Sorry, I didn't ______ that. Could you repeat it?", ["catch", "take", "hold", "keep"],
          "didn't catch = ฟังไม่ทัน", ["ไม่ใช้", "ไม่ใช้", "ไม่ใช้"], "didn't catch that", "meaning"),
        T("WP2", "add", 4, "B1", "Before we finish, does anyone have anything to ______?", ["add", "plus", "join", "put"],
          "anything to add = มีอะไรเพิ่มเติม", ["plus ไม่ใช่กริยา", "ไม่ได้ความหมาย", "ไม่ได้ความหมาย"], "anything to add", "meaning"),
        T("WP2", "wrap_up", 5, "B1", "Let's ______ up the meeting there. Thanks, everyone.", ["wrap", "roll", "fold", "pack"],
          "wrap up = ปิด/จบ", ["ไม่ใช้", "ไม่ใช้", "pack up = เก็บของ"], "wrap up", "meaning"),
        T("WP3", "small_talk", 3, "A2", "\"Have you been working here long?\" Which reply is best?",
          ["About two years now. How about you?", "Yes, I have been.", "Long.", "Why do you want to know?"],
          "ตอบ + ถามกลับ", ["ไม่ครบ", "ห้วน", "ไม่เป็นมิตร"], "ตอบ + How about you?"),
        T("WP4", "ask_help", 4, "B1", "Which is the best way to ask a colleague for advice?",
          ["Do you have a minute? I'd like your advice on this report.", "Read my report now and tell me what is wrong with it.",
           "You have to help me with this report before lunch.", "Why didn't you help me with the report last week?"],
          "ถามเวลาก่อน + ขออย่างสุภาพ", ["คำสั่ง", "บังคับ", "กล่าวหา"], "Do you have a minute?"),
    ],
}
J08_SHEET = """
# J08 เอกสารสรุป: แบบทดสอบท้ายคอร์ส + เช็กลิสต์ก่อนสมัครงาน

## 1. แบบทดสอบท้ายคอร์ส JR-001 (ขั้นถัดไปในบทนี้)

30 ข้อ 35 นาที ผ่าน 21 ข้อ: สัมภาษณ์ 10 · อีเมล 8 · CV 6 · ที่ทำงาน 6

## 2. เช็กลิสต์ก่อนส่งใบสมัคร

- [ ] CV 1–2 หน้า ทุก bullet ขึ้นต้นด้วยกริยา ครึ่งหนึ่งมีตัวเลข (J06)
- [ ] Cover letter 3 ย่อหน้า ตรงกับประกาศงาน (J05)
- [ ] อีเมลสมัคร: หัวเรื่องชัด ขึ้นต้น/ลงท้ายเข้าคู่ แนบไฟล์ PDF (J04)
- [ ] ชื่อไฟล์: Firstname_Lastname_CV.pdf

## 3. เช็กลิสต์ก่อนวันสัมภาษณ์

- [ ] Tell me about yourself 60 วินาที (J01)
- [ ] เรื่อง STAR 3 เรื่อง + คำตอบ 6 คำถามยอดฮิต (J02)
- [ ] คำถามถามกลับ 3 ข้อ + ตัวเลขเงินเดือน + วันเริ่มงาน (J03)
- [ ] ข้อมูลบริษัท 2 ข้อ

## 4. หลังสัมภาษณ์

- [ ] อีเมลขอบคุณภายใน 24 ชั่วโมง (J03)
- [ ] ติดตามหลัง 5–7 วันทำการถ้ายังเงียบ (J05)
"""
J08_VIDEO = video("J08", "เช็กลิสต์ก่อนสมัครงานและแบบทดสอบท้ายคอร์ส", 6, [
    ("0:00–0:40", "Hook", "\"ทวนทั้งคอร์สใน 6 นาที แล้วลองแบบทดสอบ 30 ข้อ\"", "ภาพรวม 8 บท"),
    ("0:40–2:30", "เช็กลิสต์เอกสาร", "CV, cover letter, อีเมลสมัคร", "เช็กลิสต์"),
    ("2:30–4:30", "เช็กลิสต์สัมภาษณ์", "ก่อน ระหว่าง หลัง", "เช็กลิสต์"),
    ("4:30–5:30", "อ่านผลแบบทดสอบ", "หมวดที่ต่ำสุด → กลับไปบทที่ลิงก์ไว้", "ตารางผล"),
    ("5:30–6:00", "สรุป", "\"เริ่มแบบทดสอบได้เลย\"", "ปุ่ม \"เริ่มแบบทดสอบ\""),
], "\"ถ้าได้ 18 ข้อ ดูตารางรายหมวด สมมติอีเมลได้ 50% กลับไปทำแบบฝึก J04 และ J05 อีกรอบ แล้วทำแบบทดสอบใหม่\"")


def build_jr001():
    secs = [["in", "สัมภาษณ์งาน"], ["em", "อีเมลงาน"], ["cv", "CV และเรซูเม่"], ["wp", "ภาษาในที่ทำงาน"]]
    total = sum(len(v) for v in JR.values())
    assert total == 30, total
    ks = key_plan(total, 3001)
    items, n = [], 0
    for sid, _ in secs:
        for t in JR[sid]:
            d = item(f"JR-001-{n + 1:02d}", sid, t, ks[n], pool="job_exit")
            d["n"] = n + 1
            items.append(d)
            n += 1
    s = {"set_id": "JR-001", "exam": "job_ready_exit", "version": 1, "created": "2026-11-28",
         "note": "EZPZ Job Ready English exit test (J08). New items, not used in any lesson.",
         "minutes": 35, "pass_items": 21, "sections": secs,
         "meta": {"mode": "pass", "title": "แบบทดสอบท้ายคอร์ส Job Ready", "src": "jr-exit", "goal": "สมัครงาน",
                  "bar": "Job Ready English · แบบทดสอบท้ายคอร์ส 30 ข้อ 35 นาที · ผ่าน 21 ข้อ",
                  "note": "ข้อสอบชุดนี้ EZPZ แต่งขึ้นใหม่ ไม่ซ้ำกับแบบฝึกในบท ชื่อคนและบริษัทเป็นชื่อสมมติ",
                  "pass_head": "พร้อมสมัครงานแล้ว", "pass_advice": "ใช้เช็กลิสต์ในเอกสารสรุป J08 เตรียม CV และคำตอบสัมภาษณ์ของคุณเองได้เลย",
                  "near_head": "เกือบพร้อมแล้ว", "near_advice": "ทวนบทของหมวดที่ได้ % ต่ำสุดในตาราง แล้วทำแบบทดสอบใหม่",
                  "low_head": "ควรทวนอีกรอบ", "low_advice": "ทำแบบฝึกของบทในหมวดที่อ่อนอีกรอบ (ตารางลิงก์ไปที่บท) แล้วค่อยทำใหม่",
                  "near_from": 16, "error_note": "ข้อสอบ 30 ข้อคลาดเคลื่อนได้ประมาณ ±3 ข้อ",
                  "lessons": {"in": "J01, J02, J03", "em": "J04, J05", "cv": "J06", "wp": "J07"}},
         "items": items}
    keys = [i["key"] for i in items]
    print("JR-001 keys", {k: keys.count(k) for k in "ABCD"})
    out = ROOT / "items" / "job" / "JR-001.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    write_lesson("J01", J01_RULES, J01_SHEET, J01_VIDEO, sentence_set("JOB-J01-P", "J01", IN, J01_P, PRAC, 301))
    for code, rules, sheet, vid, p, m, sec, seed in (
            ("J02", J02_RULES, J02_SHEET, J02_VIDEO, J02_P, J02_M, IN, 302), ("J03", J03_RULES, J03_SHEET, J03_VIDEO, J03_P, J03_M, IN, 303),
            ("J04", J04_RULES, J04_SHEET, J04_VIDEO, J04_P, J04_M, EM, 304), ("J05", J05_RULES, J05_SHEET, J05_VIDEO, J05_P, J05_M, EM, 305),
            ("J06", J06_RULES, J06_SHEET, J06_VIDEO, J06_P, J06_M, CV, 306), ("J07", J07_RULES, J07_SHEET, J07_VIDEO, J07_P, J07_M, WP, 307)):
        write_lesson(code, rules, sheet, vid, sentence_set(f"JOB-{code}-P", code, sec, p, PRAC, seed), sentence_set(f"JOB-{code}-M", code, sec, m, MINI, seed + 100))
    write_lesson("J08", None, J08_SHEET, J08_VIDEO)
    build_jr001()


if __name__ == "__main__":
    main()
