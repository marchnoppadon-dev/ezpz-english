"""ABR-ENG part 3: A09 Task 1 language, A10 Task 2 essays, A11 speaking language, A12 mock AB-002."""
from abr_common import T, TF, video, kp_set, PRAC, MINI8
from kr_common import write_lesson, sentence_set

W = lambda rule, qt, lvl, stem, opts, rat, notes, trick, tl="solve": T(rule, qt, lvl, "B2", stem, opts, rat, notes, trick, tl)

# ======================================================================= A09
A09_RULES = {"W1": "overview: ขึ้นต้นด้วย Overall, สรุปแนวโน้มหลัก 1–2 อย่าง ไม่ใส่ตัวเลข ไม่ใส่ความเห็น",
             "W2": "คำบอกแนวโน้ม: rise / increase / fall / decline / fluctuate / remain stable · a sharp rise / a gradual decline",
             "W3": "การเปรียบเทียบ: the highest, twice as high as, whereas, compared to/with",
             "W4": "บุพบทกับตัวเลข: from X to Y · by 10% (ผลต่าง) · peaked at · reached a low of"}
A09_P = [
    W("W1", "overview", 5, "Which sentence is the best overview for a Task 1 line graph?",
      ["Overall, car use rose steadily, while bus use fell over the period.", "In 2005, exactly 25 percent of people used the bus to work.",
       "I think this graph is very interesting and quite useful.", "The graph has two lines in two different colours on it."],
      "overview = แนวโน้มหลัก ไม่มีตัวเลขละเอียด ไม่มีความเห็น", ["เป็นรายละเอียด ไม่ใช่ภาพรวม", "เป็นความเห็น", "บรรยายหน้าตากราฟ ไม่ใช่ข้อมูล"], "Overall + แนวโน้มหลัก", "narrow"),
    W("W2", "trend_verb", 4, "The number of tourists ______ steadily from 2010 to 2015.", ["increased", "increase", "increasing", "was increase"],
      "เหตุการณ์ในอดีต → V2", ["ไม่ผัน", "ไม่ใช่กริยาแท้", "was + V1 ผิด"], "from 2010 to 2015 → V2"),
    W("W2", "trend_noun", 5, "There was a sharp ______ in sales in March.", ["rise", "rose", "risen", "arise"],
      "a sharp + คำนาม → rise", ["V2", "V3", "กริยา (เกิดขึ้น)"], "a + adj + ___ → คำนาม"),
    W("W4", "preposition", 5, "Unemployment fell ______ 3 percent, from 8 percent to 5 percent.", ["by", "at", "to", "from"],
      "by + ผลต่าง (8 → 5 = ลดลง 3)", ["ใช้กับจุดคงที่", "ใช้กับค่าปลายทาง", "ใช้กับค่าเริ่มต้น"], "ผลต่าง → by"),
    W("W2", "peak", 5, "Prices ______ at $50 in 2019 and then began to fall.", ["peaked", "peak", "peaking", "were peak"],
      "peak (กริยา) at = ขึ้นสูงสุดที่", ["ไม่ผันกาล", "ไม่ใช่กริยาแท้", "ผิดโครงสร้าง"], "___ at + ค่าสูงสุด → peaked"),
    W("W3", "comparison", 6, "Coffee sales were ______ as high as tea sales in 2020.", ["twice", "two", "double of", "second"],
      "twice as + adj + as = สองเท่า", ["ตัวเลขใช้ไม่ได้ในโครงสร้างนี้", "double ไม่ตามด้วย of ในโครงสร้างนี้", "ลำดับที่"], "twice as ... as"),
    W("W3", "superlative", 4, "Japan had the ______ number of visitors of all five countries.", ["highest", "high", "higher", "most high"],
      "the + superlative + of all", ["ไม่ใช่ขั้นสูงสุด", "ขั้นกว่า", "ผิดรูป"], "the ___ of all → -est"),
    W("W2", "stable", 5, "Rice production remained ______ at around 2 million tonnes.", ["stable", "stably", "stability", "stabilise"],
      "remain + adj", ["adverb", "คำนาม", "กริยา"], "remain + adj"),
    W("W2", "fluctuate", 5, "The figures ______ between 20 and 30 percent throughout the decade.", ["fluctuated", "fluctuate", "fluctuation", "fluctuating"],
      "ขึ้นลงไม่แน่นอน → fluctuated (V2)", ["ไม่ผันกาล", "คำนาม", "ไม่ใช่กริยาแท้"], "between X and Y + ขึ้นลง → fluctuate"),
    W("W3", "whereas", 5, "Spending on food rose, ______ spending on clothes fell.", ["whereas", "because", "so", "despite"],
      "whereas = ในขณะที่ (เปรียบเทียบตรงข้าม)", ["เหตุผล", "ผลลัพธ์", "ตามด้วยคำนาม"], "rose ↔ fell → whereas", "narrow"),
    W("W3", "compared", 5, "______ to 2010, the number of students in 2020 was much higher.", ["Compared", "Comparing", "Compare", "Comparison"],
      "Compared to/with + ปี", ["ประธานไม่ได้เปรียบเทียบเอง", "กริยาไม่มีประธาน", "คำนาม"], "Compared to + ...", "solve"),
    W("W1", "intro_verb", 4, "The pie chart ______ how a typical household spends its income.", ["illustrates", "illustrate", "illustration", "illustrating"],
      "The chart + V1+s", ["ไม่เติม s", "คำนาม", "ไม่ใช่กริยาแท้"], "The chart shows / illustrates"),
]
A09_M = [
    W("W1", "overview", 4, "\"______, the use of solar energy increased dramatically.\" Which word best starts this overview?", ["Overall", "Firstly", "For example", "In my opinion"],
      "overview ขึ้นต้นด้วย Overall", ["ใช้ลำดับ", "ใช้ยกตัวอย่าง", "Task 1 ไม่ใส่ความเห็น"], "overview → Overall", "narrow"),
    W("W2", "adjective", 4, "There was a ______ decline in newspaper sales.", ["gradual", "gradually", "gradualness", "graduate"],
      "a + adj + คำนาม", ["adverb", "คำนาม", "บัณฑิต"], "a ___ decline → adj"),
    W("W4", "low_of", 5, "Profits reached a low ______ $2 million in 2009.", ["of", "at", "by", "on"],
      "reach a low / a peak of + ตัวเลข", ["ใช้กับกริยา peaked at", "ใช้กับผลต่าง", "ไม่ใช้"], "a low of / a peak of"),
    W("W2", "rise_raise", 5, "The number of cars ______ by 15% between 2000 and 2010.", ["rose", "raised", "rise", "rising"],
      "rise (ไม่มีกรรม) → rose", ["raise ต้องมีกรรม", "ไม่ผันกาล", "ไม่ใช่กริยาแท้"], "ไม่มีกรรม → rise"),
    W("W3", "fraction", 5, "Women made up ______ of the workforce in 1990.", ["a third", "third", "the thirds", "one-three"],
      "เศษส่วน: a third / one third", ["ขาด a", "ผิดรูป", "ผิดรูป"], "1/3 = a third"),
    W("W2", "double", 5, "The proportion of older people is expected to ______ by 2050.", ["double", "doubling", "doubled", "doubles"],
      "is expected to + V1", ["ไม่ใช่ V1", "V3", "เติม s"], "to + V1"),
    W("W3", "remain", 4, "In contrast, the figure for Germany ______ almost unchanged.", ["remained", "remain", "remaining", "was remain"],
      "ประธานเอกพจน์ + อดีต → remained", ["ไม่ผัน", "ไม่ใช่กริยาแท้", "ผิดโครงสร้าง"], "อดีต → V2"),
    W("W3", "comparative", 4, "Electricity use was ______ in winter than in summer.", ["higher", "highest", "high", "more high"],
      "ขั้นกว่า + than", ["ขั้นสูงสุด", "ไม่เปรียบเทียบ", "ผิดรูป"], "___ than → -er"),
]

# ======================================================================= A10
A10_RULES = {"E1": "บทนำ: paraphrase คำถาม + thesis (จุดยืนชัด) ห้ามลอกคำถาม",
             "E2": "ย่อหน้าเนื้อหา: topic sentence → explanation → example (1 ย่อหน้า 1 ความคิดหลัก)",
             "E3": "คำเชื่อม: Furthermore (เพิ่ม) · Nevertheless / However (ขัดแย้ง) · Therefore / As a result (ผล) · For instance (ตัวอย่าง) · Despite + คำนาม",
             "E4": "น้ำเสียงวิชาการ: ไม่ใช้ I think / contractions / สแลง ใช้ hedging (may, could, It could be argued that)"}
A10_P = [
    W("E1", "thesis", 6, "Which sentence is the best thesis statement?",
      ["This essay will argue that online learning should complement, not replace, classroom teaching.", "Online learning is a topic that many people are talking about these days.",
       "I will write about online learning and other things in this essay now.", "There are lots of good things and bad things about online learning."],
      "thesis = จุดยืนชัดเจนที่จะพิสูจน์", ["ไม่มีจุดยืน", "ไม่มีจุดยืนและไม่เป็นวิชาการ", "คลุมเครือ"], "thesis = argue that + จุดยืน", "narrow"),
    W("E2", "topic_sentence", 5, "Which is the best topic sentence for a paragraph about the benefits of public transport?",
      ["The main advantage of public transport is that it reduces traffic congestion.", "Many people take buses and trains every single day of the week.",
       "For example, Bangkok has a skytrain system called the BTS.", "In conclusion, public transport is very important for everyone."],
      "topic sentence บอกความคิดหลักของย่อหน้า", ["ข้อเท็จจริงทั่วไป ไม่มีประเด็น", "เป็นตัวอย่าง ไม่ใช่ประโยคใจความ", "เป็นบทสรุป"], "topic sentence = ความคิดหลัก 1 ข้อ", "narrow"),
    W("E3", "therefore", 5, "Many students cannot afford to study abroad. ______, scholarships are essential.", ["Therefore", "However", "For instance", "In contrast"],
      "เหตุ → ผล", ["ขัดแย้ง", "ตัวอย่าง", "เปรียบเทียบตรงข้าม"], "เหตุ . ___, ผล → Therefore", "narrow"),
    W("E3", "for_instance", 5, "Public libraries are useful. ______, they offer free internet access to people on low incomes.", ["For instance", "However", "Nevertheless", "On the contrary"],
      "ประโยคหลังยกตัวอย่างความมีประโยชน์", ["ขัดแย้ง", "ขัดแย้ง", "ตรงกันข้าม"], "กว้าง → เจาะจง = For instance", "narrow"),
    W("E3", "nevertheless", 5, "Technology has many benefits. ______, it can also reduce face-to-face communication.", ["Nevertheless", "Therefore", "For example", "As a result"],
      "ข้อดี → ข้อเสีย = ขัดแย้ง", ["ผล", "ตัวอย่าง", "ผล"], "ดี → เสีย = Nevertheless / However", "narrow"),
    W("E4", "tone", 5, "Which sentence has the most appropriate academic tone?",
      ["It could be argued that exams place too much pressure on students.", "Exams are totally stupid and stress everyone out completely.",
       "I reckon exams aren't that useful for anyone, to be honest.", "Exams? Nobody really likes them very much, right?"],
      "It could be argued that... = hedging วิชาการ", ["ภาษาพูดและรุนแรง", "ภาษาพูด", "คำถามและภาษาพูด"], "academic = hedging + ไม่มีสแลง", "narrow"),
    W("E1", "opposing_view", 5, "Which phrase is best for introducing the opposite view in an essay?", ["Some people argue that", "Everybody knows that", "It is obvious that", "Of course"],
      "นำเสนอมุมมองอีกฝ่ายอย่างเป็นกลาง", ["เหมารวม", "ฟันธงเกินไป", "ภาษาพูด"], "opposite view → Some people argue that", "narrow"),
    W("E4", "contraction", 5, "Which word should be changed to make this sentence more academic?\n\"Governments shouldn't spend so much money on space research.\"",
      ["shouldn't", "Governments", "money", "research"], "งานเขียนวิชาการไม่ใช้รูปย่อ → should not", ["เหมาะสมแล้ว", "เหมาะสมแล้ว", "เหมาะสมแล้ว"], "contractions → เขียนเต็ม", "solve"),
    W("E2", "development", 5, "After the topic sentence, a body paragraph should give ______.", ["an explanation and an example", "a new unrelated idea", "the conclusion of the essay", "a question to the reader"],
      "TEE: Topic → Explanation → Example", ["ทำให้ย่อหน้าไม่เป็นเอกภาพ", "อยู่ท้ายเรียงความ", "ไม่เหมาะกับเรียงความวิชาการ"], "Topic → Explain → Example", "narrow"),
    W("E1", "paraphrase_question", 6, "Question: \"Some people think that university education should be free.\"\nWhich is the best paraphrase for an introduction?",
      ["It is sometimes argued that higher education should be provided at no cost.", "Some people think that university education should be free for all.",
       "University is a place where students study for their degrees.", "Free things are always very popular with students everywhere."],
      "paraphrase = เปลี่ยนคำ (higher education, at no cost) แต่คงความหมาย", ["ลอกคำถามเกือบทั้งหมด", "ไม่ได้พูดถึงประเด็น", "ไม่ตรงประเด็น"], "เปลี่ยนคำ คงความหมาย", "narrow"),
    W("E3", "despite", 5, "______ the high cost, many families still choose private schools.", ["Despite", "Although", "Because", "However"],
      "Despite + คำนาม (the high cost)", ["ต้องตามด้วยประโยค", "เหตุผล ไม่ใช่ขัดแย้ง", "ไม่ใช้ตรงนี้"], "+ คำนาม → Despite", "solve"),
    W("E1", "conclusion", 5, "Which is the best way to complete a conclusion? \"In conclusion, ______.\"",
      ["the advantages of working from home outweigh the disadvantages", "I have now finished writing about this topic", "there are some other ideas I did not mention", "readers should think about this topic more"],
      "สรุปจุดยืนของเรียงความ", ["ไม่สรุปจุดยืน", "ไม่ควรเปิดประเด็นใหม่", "ไม่สรุปจุดยืน"], "conclusion = ย้ำจุดยืน", "narrow"),
]
A10_M = [
    W("E1", "intro", 5, "Which is the best opening for an essay on \"Should children learn a foreign language at primary school?\"",
      ["Learning a foreign language at an early age is increasingly common.", "Children are small people who go to school every day.", "In this essay I am going to write about many things.", "Foreign languages are languages from other countries."],
      "เริ่มด้วยบริบทที่เกี่ยวกับคำถาม", ["ไม่เกี่ยวกับประเด็น", "ไม่บอกอะไร", "นิยามที่ไม่จำเป็น"], "เปิด = บริบทของประเด็น", "narrow"),
    W("E3", "as_a_result", 5, "Cities are becoming more crowded. ______, housing prices are rising.", ["As a result", "However", "For instance", "Although"],
      "เหตุ → ผล", ["ขัดแย้ง", "ตัวอย่าง", "ต้องตามด้วยประโยคในประโยคเดียวกัน"], "เหตุ → ผล = As a result", "narrow"),
    W("E4", "tone", 5, "Which sentence is the most academic?",
      ["A significant number of young people now rely on social media for news.", "Loads of young people get their news from social media.", "Young people are always on their phones, right?", "I think kids just read news on TikTok."],
      "ภาษาวิชาการ ไม่มีสแลงหรือ I think", ["สแลง (loads of)", "คำถามภาษาพูด", "I think + สแลง"], "academic = significant number / rely on", "narrow"),
    W("E3", "nevertheless_function", 5, "In an essay, \"Nevertheless\" introduces ______.", ["a contrasting point", "an example", "a result", "a summary"],
      "Nevertheless = อย่างไรก็ตาม (ขัดแย้ง)", ["For instance", "Therefore", "In conclusion"], "Nevertheless = However"),
    W("E3", "example", 4, "Which phrase introduces an example?", ["For instance,", "In contrast,", "As a result,", "Nevertheless,"],
      "For instance = ตัวอย่างเช่น", ["เปรียบเทียบตรงข้าม", "ผล", "ขัดแย้ง"], "example → For instance / For example"),
    W("E3", "despite", 5, "______ some benefits, social media can harm young people's mental health.", ["Despite", "Although", "Because of", "Unless"],
      "Despite + คำนาม + ขัดแย้ง", ["ต้องตามด้วยประโยค", "เหตุผล ไม่ใช่ขัดแย้ง", "เงื่อนไข"], "+ คำนาม + ขัดแย้ง → Despite"),
    W("E2", "one_idea", 4, "A body paragraph should usually focus on ______ main idea.", ["one", "three", "five", "no"],
      "1 ย่อหน้า 1 ความคิดหลัก", ["มากเกินไป", "มากเกินไป", "ต้องมีความคิดหลัก"], "one paragraph = one idea", "solve"),
    W("E4", "hedging", 5, "Which sentence uses appropriate hedging?", ["This may lead to higher unemployment.", "This will definitely destroy every job.", "This is 100 percent going to happen.", "Everyone knows this always happens."],
      "may = ไม่ฟันธง เหมาะกับงานวิชาการ", ["ฟันธงเกินไป", "ฟันธงเกินไป", "เหมารวม"], "hedging = may / might / could", "narrow"),
]

# ======================================================================= A11
A11_RULES = {"SP1": "Part 1: ตอบ + เหตุผล + ตัวอย่าง (2–3 ประโยค) ไม่ตอบคำเดียว",
             "SP2": "Part 2 (พูด 2 นาที เตรียม 1 นาที): แนะนำ → รายละเอียด → ทำไมสำคัญ",
             "SP3": "Part 3: ความเห็นและคาดการณ์: I'd say... / It depends on whether... / It's likely that... / On the one hand...",
             "SP4": "เมื่อติด: ซื้อเวลา (That's an interesting question.) · ถามซ้ำ (Could you repeat...?) · อธิบายแทนคำที่ลืม (the thing you use to...)"}
A11_P = [
    W("SP1", "part1", 4, "Examiner: \"Do you enjoy cooking?\" Which answer is best for Part 1?",
      ["Yes, especially Thai curries, because cooking helps me relax after work.", "Yes, I do. I like cooking. I cook. Cooking is good.",
       "No. I never do it, and I don't want to talk about it.", "Cooking is a way of preparing food by using heat."],
      "ตอบ + เจาะจง + เหตุผล", ["ซ้ำคำ ไม่ขยาย", "ปิดบทสนทนา", "นิยาม ไม่ได้ตอบเรื่องตัวเอง"], "Part 1 = ตอบ + เหตุผล", "narrow"),
    W("SP4", "buy_time", 4, "Which phrase gives you time to think politely?", ["That's an interesting question. Let me think.", "Ummm... ummm... ummm... ummm...", "I don't know. Next question, please.", "Why are you asking me that?"],
      "ประโยคซื้อเวลาอย่างเป็นธรรมชาติ", ["เสียงเติมมากเกินไป", "ปฏิเสธการตอบ", "ไม่สุภาพ"], "ซื้อเวลา = That's an interesting question", "narrow"),
    W("SP2", "part2", 5, "In Part 2, after introducing the topic, you should ______.", ["describe details and explain why it matters", "stop and wait for the examiner", "ask the examiner a question", "repeat the cue card word for word"],
      "Part 2 = แนะนำ → รายละเอียด → ความสำคัญ", ["ต้องพูดต่อจนครบ 2 นาที", "ไม่ใช่ส่วนถามผู้สอบ", "ไม่ได้คะแนน"], "พูดให้ครบโครง 3 ส่วน", "narrow"),
    W("SP3", "opinion", 5, "Which is the best way to give an opinion in Part 3?",
      ["I'd say public transport is the best solution, because it is cheaper.", "Public transport. Yes. That's all I can say.",
       "You are completely wrong about transport, I think.", "I have no opinion about anything like that."],
      "I'd say + เหตุผล", ["ไม่ขยาย", "ไม่สุภาพ", "ไม่ตอบ"], "opinion + because", "narrow"),
    W("SP4", "paraphrase", 5, "If you forget a word while speaking, the best strategy is to ______.",
      ["describe it, e.g. 'the thing you use to...'", "stop speaking completely", "switch to speaking Thai", "say 'next question, please'"],
      "อธิบายแทนคำที่ลืม (paraphrase) ทำให้พูดต่อได้", ["เสียคะแนนความคล่อง", "เสียคะแนน", "ไม่ตอบคำถาม"], "ลืมคำ → อธิบายแทน", "narrow"),
    W("SP3", "whether", 5, "\"It depends on ______ you live in a city or in the countryside.\"", ["whether", "if or", "that", "what"],
      "depends on whether ... or ...", ["ผิดโครงสร้าง", "ไม่ใช้ตรงนี้", "ไม่ใช้กับ or"], "whether ... or"),
    W("SP3", "likely", 5, "In the future, it's ______ that more people will work from home.", ["likely", "like", "likelihood", "likes"],
      "It's + adj + that", ["บุพบท/กริยา", "คำนาม", "กริยา"], "It's ___ that → adj"),
    W("SP2", "part2_opening", 4, "Cue card: \"Describe a book you enjoyed.\" Which opening is best?",
      ["I'd like to talk about a novel I read last year.", "The book. It was good, I think, maybe.", "I don't really read books, sorry about that.", "Books are made of paper and many pages."],
      "แนะนำหัวข้อชัดเจน", ["ไม่ชัดเจน", "ไม่ตอบหัวข้อ", "ไม่ตอบหัวข้อ"], "Part 2 เปิด = I'd like to talk about...", "narrow"),
    W("SP1", "past_tense", 4, "\"What did you do last weekend?\" \"I ______ my grandparents in Chiang Mai.\"", ["visited", "visit", "have visited", "was visit"],
      "last weekend → V2", ["ไม่ผันกาล", "ใช้กับ last weekend ไม่ได้", "ผิดโครงสร้าง"], "คำถาม did → ตอบ V2"),
    W("SP4", "clarify", 4, "Which response politely checks that you understood the question?", ["Sorry, do you mean...?", "What?", "Huh?", "Again."],
      "Sorry, do you mean...? = ขอความชัดเจนอย่างสุภาพ", ["ห้วน", "ไม่สุภาพ", "ห้วน"], "clarify = Sorry, do you mean"),
    W("SP3", "used_to", 5, "People ______ write letters, but now they mostly send messages.", ["used to", "use to", "are used to", "were used"],
      "used to + V1 = เคยทำในอดีต", ["ผิดรูป", "= คุ้นเคย + V-ing", "passive"], "อดีต vs ปัจจุบัน → used to"),
    W("SP3", "organise", 5, "Which phrase helps organise a balanced Part 3 answer?", ["On the one hand ... on the other hand ...", "In the cue card it says ...", "Next question, please ...", "Like I said before, you know ..."],
      "แสดงสองมุมมองอย่างเป็นระบบ", ["ไม่ใช่ Part 3", "ไม่ตอบ", "ภาษาพูดซ้ำ"], "balanced → On the one hand", "narrow"),
]
A11_M = [
    W("SP1", "part1", 4, "Examiner: \"Where do you live?\" Which answer is best?",
      ["I live in Khon Kaen, a city in the northeast known for its university.", "Khon Kaen. That's it. Next question?", "Thailand, of course. Where else would I live?", "I live in a house with a door and some windows."],
      "ตอบ + ขยาย", ["ไม่ขยาย", "ไม่สุภาพ", "ไม่ได้ข้อมูล"], "Part 1 = ตอบ + ขยาย", "narrow"),
    W("SP1", "example", 4, "Which phrase introduces a personal example?", ["For example, in my case...", "To conclude everything...", "Next question, please...", "As the examiner said..."],
      "ยกตัวอย่างจากประสบการณ์ตัวเอง", ["ใช้สรุป", "ไม่ตอบ", "ไม่ใช่ตัวอย่าง"], "example → in my case", "narrow"),
    W("SP4", "repeat", 4, "If you didn't hear what the examiner asked, you should say ______.", ["Could you repeat the question, please?", "What did you say just now?", "Speak louder, please!", "I don't care about that."],
      "ขอให้พูดซ้ำอย่างสุภาพ", ["ห้วน", "คำสั่ง", "ไม่สุภาพ"], "Could you repeat...?", "narrow"),
    W("SP2", "prep_time", 4, "In IELTS Speaking Part 2, you have ______ to prepare before speaking.", ["one minute", "five minutes", "ten seconds", "no time"],
      "Part 2 เตรียม 1 นาที พูด 1–2 นาที", ["นานเกินไป", "สั้นเกินไป", "มีเวลาเตรียม"], "Part 2 = 1 นาทีเตรียม", "solve"),
    W("SP3", "would_rather", 5, "I would ______ live in a big city than in a small town.", ["rather", "prefer", "like", "better"],
      "would rather + V1 + than", ["prefer ต้องมี to", "ไม่ใช้กับ than", "ไม่ใช้"], "would rather ... than", "solve"),
    W("SP3", "balanced", 5, "\"Is technology good for children?\" Which answer is the most balanced?",
      ["It helps learning, but too much screen time can harm their health.", "Yes, technology is always good for everyone.", "No, children should never use technology at all.", "I don't know anything about children."],
      "ข้อดี + but + ข้อเสีย", ["ฟันธงด้านเดียว", "ฟันธงด้านเดียว", "ไม่ตอบ"], "balanced = A, but B", "narrow"),
    W("SP3", "hard_to_say", 5, "It's ______ to say whether cities will be cleaner in the future.", ["hard", "hardly", "hardness", "harder than"],
      "It's + adj + to V", ["adverb (แทบไม่)", "คำนาม", "ไม่ใช่ขั้นกว่า"], "It's ___ to say → adj"),
    W("SP1", "vocabulary_range", 5, "Which sentence shows the widest range of vocabulary?",
      ["The festival was breathtaking, with colourful lanterns everywhere.", "The festival was good, very good, and nice.", "The festival was nice and the lights were nice too.", "Festival good, lights many, I very happy."],
      "คำศัพท์หลากหลายและแม่นยำ", ["ซ้ำ good / nice", "ซ้ำ nice", "ไวยากรณ์ผิด"], "Lexical resource = คำหลากหลาย", "narrow"),
]

# ======================================================================= A12 mock AB-002
PROC = ("Almost everyone procrastinates sometimes, but for about 20 percent of adults it is a chronic problem. Psychologists once saw "
        "procrastination as a time-management issue. More recent research, however, suggests it is mainly about managing emotions: "
        "people delay tasks that make them feel anxious, bored or frustrated.\n\n"
        "A study at Carleton University in Canada found that students who forgave themselves for procrastinating before a first exam "
        "were less likely to procrastinate before the second. Self-criticism, it seems, makes the problem worse.\n\n"
        "Experts recommend breaking large tasks into small steps and starting with just five minutes of work. Removing distractions, "
        "such as phones, also helps. Interestingly, rewards work best when they are immediate rather than distant.")
DESAL = ("A. Desalination, the process of removing salt from seawater, now supplies drinking water to around 300 million people "
         "worldwide. Most plants use reverse osmosis, which pushes seawater through very fine membranes at high pressure.\n\n"
         "B. The technology has become much cheaper. Thanks to better membranes and energy-recovery devices, the energy needed to "
         "produce one cubic metre of fresh water has fallen by about 75 percent since the 1970s.\n\n"
         "C. However, desalination still has environmental costs. For every litre of fresh water, plants produce about 1.5 litres of "
         "brine, a very salty liquid that is usually returned to the sea, where it can harm marine life near the outlet.\n\n"
         "D. Researchers are now looking for uses for this brine. Some projects extract valuable minerals such as lithium and magnesium "
         "from it, while others use it to produce chemicals for industry. If these methods become affordable, brine could turn from a "
         "waste product into a resource.")
R = lambda rule, qt, lvl, q, opts, rat, notes, trick, tl="narrow": T(rule, qt, lvl, "B2", q, opts, rat, notes, trick, tl)
MOCK_R1 = [
    TF("TF1", 5, "B2", "Procrastination is a serious problem for about one fifth of adults.", 0, "about 20 percent = one fifth", ["ตรงกับบทความ", "บทความระบุไว้"], "20% = one fifth → True"),
    TF("TF2", 5, "B2", "Psychologists have always believed that procrastination is about emotions.", 1, "once saw it as a time-management issue", ["always ขัดกับ once saw ... as time management", "บทความพูดถึงเรื่องนี้"], "always ↔ once → False"),
    TF("TF3", 6, "B2", "The Carleton study was carried out over several years.", 2, "บทความไม่ได้บอกระยะเวลาการศึกษา", ["ไม่มีข้อมูลยืนยัน", "ไม่มีข้อมูลขัดแย้ง"], "ไม่มีข้อมูลระยะเวลา → NG"),
    R("SC3", "cause", 5, "According to recent research, people delay tasks mainly because ______.",
      ["the tasks cause unpleasant feelings", "they have poor time-management skills", "they are too busy with other work", "the tasks are far too easy"],
      "delay tasks that make them feel anxious, bored or frustrated", ["เป็นความเชื่อเก่า", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "More recent research, however → คำตอบ"),
    R("SC3", "detail", 5, "Students who forgave themselves ______.", ["were less likely to procrastinate later", "got lower grades on the exam", "studied for fewer hours", "felt more anxious afterwards"],
      "were less likely to procrastinate before the second", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "forgave → ประโยคเดียวกัน"),
    TF("TF2", 5, "B2", "Self-criticism helps people stop procrastinating.", 1, "Self-criticism ... makes the problem worse", ["ขัดกับบทความ", "บทความพูดถึงเรื่องนี้"], "helps ↔ makes worse → False"),
    R("SC3", "advice", 5, "Experts suggest starting a large task by ______.", ["working on it for just five minutes", "planning the whole task in detail", "waiting until you feel motivated", "asking someone else to begin it"],
      "starting with just five minutes of work", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "recommend → ย่อหน้าสุดท้าย"),
    TF("TF1", 5, "B2", "Rewards are most effective when they are given immediately.", 0, "rewards work best when they are immediate", ["ตรงกับบทความ", "บทความระบุไว้"], "work best = most effective → True"),
]
MOCK_R2 = [
    R("RD3", "heading", 5, "Which heading best fits paragraph A?", ["What desalination is and how it works", "Falling costs", "Environmental problems", "Turning waste into a resource"],
      "A: นิยามและวิธีการ (reverse osmosis)", ["B", "C", "D"], "heading = ใจความรวม", "strategy"),
    R("RD3", "heading", 5, "Which heading best fits paragraph C?", ["Environmental problems", "Falling costs", "What desalination is", "New uses for brine"],
      "C: brine ทำร้ายสัตว์ทะเล", ["B", "A", "D"], "However → ปัญหา", "strategy"),
    R("RD3", "heading", 5, "Which heading best fits paragraph D?", ["Turning waste into a resource", "Environmental problems", "How membranes work", "The history of desalination"],
      "D: หาประโยชน์จาก brine", ["C", "รายละเอียดใน A/B", "ไม่ได้กล่าวถึง"], "ประโยคสุดท้ายของ D สรุปใจความ", "strategy"),
    R("RD2", "scan_number", 4, "About how many people get drinking water from desalination?", ["300 million", "75 million", "1.5 million", "3 billion"],
      "around 300 million people", ["75 คือเปอร์เซ็นต์พลังงานที่ลด", "1.5 คือลิตรของ brine", "ไม่ได้กล่าวถึง"], "scan million", "solve"),
    R("RD2", "cause", 5, "According to paragraph B, desalination has become cheaper mainly because of ______.",
      ["better membranes and energy-recovery devices", "cheaper supplies of seawater from the coast", "smaller plants built much closer to cities", "large subsidies from national governments"],
      "Thanks to better membranes and energy-recovery devices", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "Thanks to → สาเหตุ"),
    TF("TF1", 5, "B2", "Desalination plants produce more brine than fresh water.", 0, "1 litre fresh water → 1.5 litres brine", ["ตรงกับบทความ", "บทความให้ตัวเลขไว้"], "1.5 > 1 → True"),
    TF("TF2", 5, "B2", "Brine is always safe for marine life.", 1, "it can harm marine life near the outlet", ["always safe ขัดกับ can harm", "บทความพูดถึงเรื่องนี้"], "always → ระวัง False"),
    R("RD2", "detail", 4, "Which minerals can be extracted from brine?", ["lithium and magnesium", "gold and silver", "iron and copper", "salt and sugar"],
      "minerals such as lithium and magnesium", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "such as → ตัวอย่าง", "solve"),
]
MOCK_VC = [
    W("AV1", "awl_verb", 5, "The government plans to ______ new rules on air quality next year.", ["introduce", "induce", "deduce", "reduce"],
      "introduce rules = ออกกฎใหม่", ["ชักนำ", "อนุมาน", "ลด (ไม่ใช้กับ new rules)"], "new rules → introduce", "meaning"),
    W("AV4", "word_form", 5, "The research ______ on the effects of music on concentration.", ["focused", "focus", "focal", "focusing"],
      "ประธาน + กริยาแท้ (V2)", ["ไม่ผันกาล", "คุณศัพท์", "ไม่ใช่กริยาแท้"], "ประธาน + ___ on → กริยา"),
    W("AV2", "awl_noun", 5, "A careful ______ of the data showed no clear pattern.", ["review", "revise", "revue", "reviewer"],
      "A + adj + คำนาม: review = การทบทวน", ["กริยา", "การแสดง", "ผู้ทบทวน (ไม่ใช้กับ of the data)"], "A careful ___ of → คำนาม", "meaning"),
    W("AV1", "awl_verb", 5, "Researchers must ______ the privacy of participants.", ["protect", "project", "prospect", "protest"],
      "protect privacy = ปกป้องความเป็นส่วนตัว", ["ฉาย/โครงการ", "ผู้มีแนวโน้ม", "ประท้วง"], "privacy → protect", "meaning"),
    W("AV4", "word_form", 5, "The results were ______ with earlier studies.", ["consistent", "consisted", "consistency", "consistently"],
      "be consistent with = สอดคล้องกับ", ["V2 ของ consist", "คำนาม", "adverb"], "were + adj + with"),
    W("AV4", "word_form", 5, "The study had several ______, such as a small sample.", ["limitations", "limited", "limitless", "limiting"],
      "several + คำนามพหูพจน์", ["คุณศัพท์", "คุณศัพท์", "V-ing"], "several ___ → คำนาม -s"),
    W("AV4", "word_form", 4, "Climate change is a ______ issue that affects every country.", ["global", "globe", "globally", "globalise"],
      "a + adj + คำนาม", ["คำนาม", "adverb", "กริยา"], "a ___ issue → adj"),
    W("AV1", "awl_verb", 5, "The professor ______ the main points at the end of the lecture.", ["summarised", "summary", "summarily", "summarising"],
      "ประธาน + กริยาแท้ (V2)", ["คำนาม", "adverb", "ไม่ใช่กริยาแท้"], "ประธาน + ___ + กรรม → V2"),
]
MOCK_WR = [
    W("W1", "intro_verb", 4, "The bar chart ______ the average monthly rainfall in four cities.", ["compares", "compare", "comparison", "comparing"],
      "The chart + V1+s", ["ไม่เติม s", "คำนาม", "ไม่ใช่กริยาแท้"], "The chart compares / shows"),
    W("W3", "comparative", 4, "Rainfall in London was ______ than in Madrid in every month.", ["higher", "highest", "high", "more high"],
      "ขั้นกว่า + than", ["ขั้นสูงสุด", "ไม่เปรียบเทียบ", "ผิดรูป"], "___ than → -er"),
    W("W4", "from_to", 4, "The percentage of graduates rose ______ 45% in 2010 ______ 60% in 2020.", ["from ... to", "at ... in", "by ... of", "in ... at"],
      "rose from X to Y", ["ไม่ใช้", "ไม่ใช้", "ไม่ใช้"], "from ... to"),
    W("W1", "overview", 5, "Which is the best overview for a table of coffee prices in five cities?",
      ["Overall, Tokyo was the most expensive city, while Hanoi was the cheapest.", "In 2020, a coffee in Tokyo cost exactly $4.50 per cup.",
       "I was very surprised by the prices shown in this table.", "The table has five rows, three columns and some numbers."],
      "Overall + จุดเด่นสูงสุด/ต่ำสุด ไม่มีตัวเลขละเอียด", ["รายละเอียด", "ความเห็น", "บรรยายหน้าตาตาราง"], "overview = Overall + เด่นที่สุด", "narrow"),
    W("E3", "therefore", 5, "Many young people struggle to find work. ______, governments should invest in job training.", ["Therefore", "However", "For example", "Despite this"],
      "ปัญหา → ข้อเสนอที่เป็นผล", ["ขัดแย้ง", "ตัวอย่าง", "ขัดแย้ง"], "เหตุ → ผล/ข้อเสนอ = Therefore", "narrow"),
    W("E4", "tone", 5, "Which sentence is most appropriate in an academic essay?",
      ["There are several reasons why this policy may be ineffective.", "This policy is a total disaster, in my view, honestly.",
       "Honestly, this policy just doesn't work at all for anyone.", "Everyone hates this policy, so it's obviously bad."],
      "เป็นกลาง + hedging (may)", ["รุนแรงและภาษาพูด", "ภาษาพูด", "เหมารวม"], "academic = may + ไม่ฟันธง", "narrow"),
    W("E3", "despite", 5, "______ the benefits, there are also some serious drawbacks.", ["Despite", "Although", "Because", "Unless"],
      "Despite + คำนาม + ขัดแย้ง", ["ต้องตามด้วยประโยค", "เหตุผล", "เงื่อนไข"], "+ คำนาม → Despite"),
    W("E1", "conclusion", 5, "A conclusion should ______.", ["restate your position and summarise the main points", "introduce a completely new argument", "include several new statistics", "ask the reader many questions"],
      "สรุป = ย้ำจุดยืน + สรุปประเด็น", ["ไม่ควรมีประเด็นใหม่", "ไม่ควรมีข้อมูลใหม่", "ไม่เหมาะกับเรียงความวิชาการ"], "conclusion = restate + summarise", "narrow"),
]


def sheet(code, title, intro, rules, body, checklist):
    rows = "\n".join(f"| {k} | {v} |" for k, v in rules.items())
    cl = "\n".join(f"- [ ] {c}" for c in checklist)
    return f"# {code} เอกสารสรุป: {title}\n\n{intro}\n\n## กฎในบทนี้\n\n| กฎ | ใช้อย่างไร |\n|---|---|\n{rows}\n\n{body}\n\n## เช็กลิสต์\n\n{cl}\n"


A09_SHEET = sheet("A09", "ภาษาสำหรับ Writing Task 1 (บรรยายกราฟ)", "**หลักคิด:** Task 1 ไม่ต้องมีความคิดเห็น คะแนนมาจากการเลือกข้อมูลสำคัญ + ภาษาบอกแนวโน้มและการเปรียบเทียบที่แม่นยำ", A09_RULES,
    "## โครง 4 ย่อหน้า (150 คำขึ้นไป 20 นาที)\n\n1. **Introduction:** paraphrase หัวข้อ (The chart illustrates...)\n2. **Overview:** Overall, + แนวโน้มหลัก 1–2 ข้อ (ไม่มีตัวเลข)\n3. **Details 1** · 4. **Details 2:** ตัวเลขสำคัญ + การเปรียบเทียบ\n\n## คำบอกแนวโน้ม\n\n| ขึ้น | ลง | คงที่ / ขึ้นลง |\n|---|---|---|\n| rise, increase, grow, peak at | fall, decline, drop, reach a low of | remain stable, level off, fluctuate |\n| a sharp / steady / gradual rise | a dramatic / slight fall | |",
    ["มี overview ทุกครั้ง", "ใช้ by กับผลต่าง from ... to กับช่วง"])
A10_SHEET = sheet("A10", "เรียงความ Task 2", "**หลักคิด:** Task 2 ได้คะแนนมากกว่า Task 1 สองเท่า ต้องมีจุดยืนชัด โครงชัด และภาษาวิชาการ", A10_RULES,
    "## โครง 4 ย่อหน้า (250 คำขึ้นไป 40 นาที)\n\n1. **Introduction:** paraphrase คำถาม + thesis\n2. **Body 1:** topic sentence → explanation → example\n3. **Body 2:** topic sentence → explanation → example (หรือมุมมองอีกฝ่าย + ตอบโต้)\n4. **Conclusion:** ย้ำจุดยืน + สรุปประเด็น\n\n## เปลี่ยนภาษาพูดเป็นภาษาวิชาการ\n\n| ภาษาพูด | ภาษาวิชาการ |\n|---|---|\n| I think | It could be argued that |\n| lots of | a significant number of |\n| shouldn't | should not |\n| totally bad | may be ineffective |",
    ["ทุกย่อหน้ามี topic sentence", "ไม่มี contractions และสแลง"])
A11_SHEET = sheet("A11", "ภาษาสำหรับ IELTS Speaking", "**หลักคิด:** ผู้สอบให้คะแนน 4 ด้าน: ความคล่อง คำศัพท์ ไวยากรณ์ การออกเสียง บทนี้ฝึกภาษาและโครงคำตอบ (ยังไม่มีการตรวจเสียงพูด)", A11_RULES,
    "## 3 ส่วนของ Speaking\n\n| ส่วน | เวลา | วิธีตอบ |\n|---|---|---|\n| Part 1 | 4–5 นาที | คำถามเรื่องตัวเอง → ตอบ + เหตุผล + ตัวอย่าง |\n| Part 2 | เตรียม 1 นาที พูด 1–2 นาที | การ์ดหัวข้อ → แนะนำ รายละเอียด ทำไมสำคัญ |\n| Part 3 | 4–5 นาที | ความเห็นเชิงนามธรรม → I'd say / It depends / On the one hand |\n\n## ฝึกเองที่บ้าน\n\nอัดเสียงตัวเองตอบคำถาม Part 1 วันละ 3 ข้อ แล้วฟังว่าตอบเกิน 1 ประโยคหรือไม่",
    ["ทุกคำตอบ Part 1 มีเหตุผล", "จำประโยคซื้อเวลา 2 ประโยค"])
A12_SHEET = """
# A12 เอกสารสรุป: Mock อ่าน + ภาษา และแผนก่อนวันสอบ

## 1. Mock AB-002 (ขั้นถัดไปในบทนี้)

32 ข้อ 40 นาที เป้าหมาย 22 ข้อ: การอ่าน 2 บทความ 16 ข้อ · คำศัพท์วิชาการ 8 · ภาษาสำหรับเขียน 8
(ส่วนฟังฝึกใน A06–A08 แบบจับเวลาแล้ว)

## 2. แผน 4 สัปดาห์ก่อนสอบ IELTS

| สัปดาห์ | ทำ |
|---|---|
| 4 | Mock นี้ + ทวนบทของหมวดที่ต่ำสุด |
| 3 | อ่านบทความวิชาการวันละ 1 บท จับเวลา 20 นาที (A02–A04) |
| 2 | เขียน Task 1 + Task 2 อย่างละ 2 ชิ้น ตรวจด้วยเช็กลิสต์ A09–A10 |
| 1 | ทำ Mini Test ฟัง A06–A08 ซ้ำ ฝึกพูด Part 2 วันละ 2 หัวข้อ |

## 3. วันสอบ

- [ ] พาสปอร์ต/บัตรที่ใช้ลงทะเบียน
- [ ] Reading: ทำ headings ก่อน TFNG ไม่ใช้ความรู้ตัวเอง
- [ ] Listening: อ่านคำถามก่อนทุกส่วน ระวังการแก้ข้อมูล
- [ ] Writing: Task 2 ก่อน (40 นาที) แล้ว Task 1 (20 นาที)
"""
_v = lambda code, title, a, b, demo: video(code, title, 9, [("0:00–0:40", "Hook", a, "ชื่อบท"), ("0:40–4:30", "กฎในบท", b, "ตาราง"), ("4:30–8:30", "สาธิต", "ดูด้านล่าง", "ตัวอย่างงาน"), ("8:30–9:00", "สรุป + งานต่อไป", "\"ทำแบบฝึก แล้ว Mini Test\"", "ปุ่ม \"เริ่มแบบฝึก\"")], demo)
A09_VIDEO = _v("A09", "Task 1: บรรยายกราฟให้ได้ band 6.5", "\"Task 1 ไม่ได้วัดว่าคุณอ่านกราฟเก่ง แต่วัดว่าเลือกข้อมูลและใช้ภาษาแม่นแค่ไหน\"", "overview, คำบอกแนวโน้ม, เปรียบเทียบ, บุพบทกับตัวเลข",
    "**overview:** \"*Overall, car use rose steadily, while bus use fell.* ไม่มีตัวเลข ไม่มีความเห็น = overview ที่ดี\"\n\n**by vs to:** \"*fell by 3 percent* (ลดลง 3) vs *fell to 5 percent* (ลดลงเหลือ 5)\"")
A10_VIDEO = _v("A10", "Task 2: โครงเรียงความ 4 ย่อหน้า", "\"เรียงความที่มีจุดยืนชัดและโครงชัด ได้คะแนนมากกว่าเรียงความที่ใช้คำยาก\"", "thesis, topic sentence, คำเชื่อม, น้ำเสียงวิชาการ",
    "**thesis:** \"*This essay will argue that online learning should complement, not replace, classroom teaching.* มีจุดยืนชัด\"\n\n**คำเชื่อม:** \"ข้อดี → ข้อเสีย ใช้ **Nevertheless** · เหตุ → ผล ใช้ **Therefore**\"")
A11_VIDEO = _v("A11", "Speaking: ตอบให้ยาวพอและเป็นธรรมชาติ", "\"ตอบคำเดียวใน Part 1 คือการเสียคะแนนความคล่องโดยไม่จำเป็น\"", "Part 1–3 และวิธีเอาตัวรอดเมื่อติด",
    "**Part 1:** \"*Do you enjoy cooking?* → *Yes, especially Thai curries, because cooking helps me relax after work.* ตอบ + เจาะจง + เหตุผล\"\n\n**ลืมคำ:** \"ลืมคำว่า whisk? พูดว่า *the thing you use to mix eggs* แล้วพูดต่อ\"")
A12_VIDEO = video("A12", "Mock และแผน 4 สัปดาห์ก่อนสอบ", 6, [("0:00–0:40", "Hook", "\"ทำ Mock ให้เหมือนวันจริง แล้วใช้ผลวางแผน 4 สัปดาห์สุดท้าย\"", "นาฬิกา 40:00"), ("0:40–3:00", "ทำ Mock อย่างไร", "จับเวลา ไม่เปิดเอกสาร", "ตารางหมวด"), ("3:00–5:20", "แผน 4 สัปดาห์", "ไล่ทีละสัปดาห์", "ปฏิทิน"), ("5:20–6:00", "สรุป", "\"เริ่ม Mock ได้เลย\"", "ปุ่ม \"เริ่ม Mock\"")],
    "\"ถ้า Mock ได้ 18 ข้อ และการอ่านได้ 50% ให้ทำ A03 (TFNG) ซ้ำก่อน เพราะเป็นแบบข้อที่เสียคะแนนบ่อยที่สุด\"")


def main():
    for code, rules, sh, vd, P, M, sec, seed in (("A09", A09_RULES, A09_SHEET, A09_VIDEO, A09_P, A09_M, "writing", 409),
                                                ("A10", A10_RULES, A10_SHEET, A10_VIDEO, A10_P, A10_M, "writing", 410),
                                                ("A11", A11_RULES, A11_SHEET, A11_VIDEO, A11_P, A11_M, "speaking", 411)):
        write_lesson(code, rules, sh, vd, sentence_set(f"ABR-{code}-P", code, sec, P, PRAC, seed), sentence_set(f"ABR-{code}-M", code, sec, M, MINI8, seed + 100))
    write_lesson("A12", None, A12_SHEET, A12_VIDEO)
    kp_set("AB-002", [["rd", "การอ่าน"], ["vc", "คำศัพท์วิชาการ"], ["wr", "ภาษาสำหรับเขียน"]],
           [("vc", MOCK_VC), ("wr", MOCK_WR)],
           [("rd", "article", "The Science of Procrastination", PROC, MOCK_R1), ("rd", "article", "Desalination", DESAL, MOCK_R2)], 40, 22,
           {"mode": "pass", "title": "Mock ไปเรียนต่อ อ่าน + ภาษา 32 ข้อ", "src": "abroad-mock", "goal": "เรียนต่อต่างประเทศ",
            "bar": "Mock ไปเรียนต่อ · อ่าน + ภาษา 32 ข้อ 40 นาที · เป้าหมาย 22 ข้อ",
            "note": "ข้อสอบชุดนี้ EZPZ แต่งขึ้นใหม่ ไม่ซ้ำกับแบบฝึกในบท เป็นแนว IELTS Academic ไม่ใช่ข้อสอบจริงและไม่ใช่การประเมิน band score",
            "pass_head": "ถึงเป้าหมายแล้ว", "pass_advice": "ทำตามแผน 4 สัปดาห์ในเอกสารสรุป A12 และฝึกเขียน/พูดจริงเพิ่ม",
            "near_head": "ใกล้ถึงเป้าหมาย", "near_advice": "ทวนบทของหมวดที่ต่ำสุด (ตารางลิงก์ไปที่บท) แล้วทำ Mock ใหม่ใน 1 สัปดาห์",
            "low_head": "ยังห่างจากเป้าหมาย", "low_advice": "กลับไปทำแบบฝึก A02–A05 ให้ถูก 8/10 ก่อน แล้วค่อยทำ Mock ใหม่",
            "near_from": 18, "error_note": "ข้อสอบ 32 ข้อคลาดเคลื่อนได้ประมาณ ±3 ข้อ",
            "lessons": {"rd": "A02, A03, A04", "vc": "A05", "wr": "A09, A10"}}, 4002, "course_mock")


if __name__ == "__main__":
    main()
