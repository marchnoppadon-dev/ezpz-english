"""ABR-ENG part 1: A01 (intro) + diagnostic AB-001, A02-A04 reading, A05 academic vocabulary."""
from abr_common import T, TF, video, kp_set, PRAC, MINI8
from kr_common import write_lesson, sentence_set, reading_set

RMINI = "timed: 1 passage, 8 items, 12 min 0 s total (IELTS pace: about 20 min per 13-item passage); pass 6/8"

# =================================================================== AB-001 diagnostic
GARDEN = ("Urban gardens are spaces in cities where residents grow vegetables, fruit and flowers. They can be found on rooftops, "
          "in empty lots and even inside old factories. In New York, there are now more than 550 community gardens.\n\n"
          "Supporters say urban gardens provide fresh food in areas where supermarkets are rare, and that they bring neighbours "
          "together. A study in Philadelphia found that cleaning and greening empty lots was linked to a 29 percent fall in gun "
          "violence nearby.\n\n"
          "Urban gardens also face problems. Land in cities is expensive, so gardens are often removed when developers want to build. "
          "In addition, soil in former industrial areas may contain lead or other harmful substances, so it must be tested before "
          "food is grown.")
DIAG_RD = [
    TF("TF1", 4, "B1", "New York has more than 550 community gardens.", 0, "ย่อหน้า 1: more than 550 community gardens", ["ข้อความตรงกับบทความ", "บทความระบุไว้ชัด"], "ตัวเลขตรงกัน → True"),
    TF("TF2", 5, "B1", "Urban gardens are only found on rooftops.", 1, "บทความบอกว่ามีทั้ง rooftops, empty lots, old factories", ["only ขัดกับบทความ", "บทความพูดถึงเรื่องนี้"], "only / all → ระวัง False"),
    TF("TF1", 5, "B1", "Most urban gardeners are retired people.", 2, "บทความไม่ได้พูดถึงอายุของผู้ปลูก", ["ไม่มีข้อมูลยืนยัน", "ไม่มีข้อมูลขัดแย้ง"], "หาไม่เจอทั้งยืนยันและขัดแย้ง → Not Given"),
    T("SC3", "detail", 5, "B1", "The Philadelphia study linked greening empty lots to ______.",
      ["a fall in violence nearby", "higher house prices nearby", "more supermarkets in the area", "better local school results"],
      "29 percent fall in gun violence nearby", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "Philadelphia → ย่อหน้า 2"),
    T("SC3", "detail", 5, "B1", "Why are urban gardens often removed?",
      ["Developers want to build on the land.", "The gardens produce too little food.", "Residents complain about the noise.", "The soil is usually too dry."],
      "gardens are often removed when developers want to build", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "removed → ย่อหน้า 3"),
    T("SC3", "detail", 5, "B1", "Before food is grown in former industrial areas, ______.",
      ["the soil must be tested", "the land must be bought", "a supermarket must agree", "the garden must be fenced"],
      "it must be tested before food is grown", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "before food is grown → ประโยคสุดท้าย"),
    T("RD3", "heading", 5, "B1", "Which heading best fits the second paragraph?",
      ["Benefits of urban gardens", "Problems facing urban gardens", "Where urban gardens are found", "The history of gardening"],
      "ย่อหน้า 2 พูดถึงข้อดี: fresh food, bring neighbours together, less violence", ["เป็นย่อหน้า 3", "เป็นย่อหน้า 1", "ไม่ได้กล่าวถึง"], "heading = ใจความทั้งย่อหน้า"),
    TF("TF1", 4, "B1", "Soil in former industrial areas may be harmful.", 0, "may contain lead or other harmful substances", ["ข้อความตรงกับบทความ", "บทความระบุไว้ชัด"], "may contain harmful → may be harmful = True"),
]
DIAG_VC = [
    T("AV1", "awl_verb", 5, "B1", "The study ______ the effects of social media on teenagers.", ["examined", "exemplified", "exceeded", "excluded"],
      "examine = ศึกษา/ตรวจสอบ", ["ยกตัวอย่าง", "เกิน", "ไม่รวม"], "study + ___ the effects → examined", "meaning"),
    T("AV4", "word_form", 5, "B1", "There was a ______ increase in the number of international students.", ["substantial", "substance", "substantially", "substantiate"],
      "a + adj + noun", ["คำนาม", "กริยาวิเศษณ์", "กริยา"], "a ___ increase → adj", "solve"),
    T("AV1", "awl_verb", 4, "B1", "The researchers ______ data from 300 schools.", ["collected", "collective", "collection", "collectively"],
      "ช่องเป็นกริยาของประโยค (V2)", ["คุณศัพท์", "คำนาม", "กริยาวิเศษณ์"], "ประธาน + ___ + กรรม → กริยา", "solve"),
    T("AV2", "awl_noun", 4, "B1", "Many ______ influence a student's choice of university.", ["factors", "facts", "factories", "factions"],
      "factor = ปัจจัย", ["ข้อเท็จจริง", "โรงงาน", "กลุ่มย่อย"], "influence → factors", "meaning"),
    T("AV4", "word_form", 4, "B1", "The two methods produced ______ results.", ["similar", "similarly", "similarity", "similarities"],
      "adj + noun (results)", ["กริยาวิเศษณ์", "คำนาม", "คำนามพหูพจน์"], "___ results → adj", "solve"),
    T("AV1", "affect_effect", 5, "B1", "The new rules will ______ all first-year students.", ["affect", "effect", "effective", "affection"],
      "affect (กริยา) = ส่งผลต่อ · effect (คำนาม) = ผล", ["effect เป็นคำนาม", "คุณศัพท์", "ความรักใคร่"], "will + กริยา → affect", "solve"),
    T("AV1", "awl_verb", 6, "B2", "This chapter ______ the main theories of motivation.", ["outlines", "outlets", "outcomes", "outbreaks"],
      "outline = สรุปโครงร่าง", ["ช่องทาง/ร้าน", "ผลลัพธ์", "การระบาด"], "chapter + ___ theories → outlines", "meaning"),
    T("WT1", "adverb", 4, "B1", "Prices rose ______ between 2019 and 2023.", ["sharply", "sharp", "sharpen", "sharpness"],
      "ขยายกริยา rose → adverb", ["adj", "กริยา", "คำนาม"], "กริยา + ___ → -ly", "solve"),
]
DIAG_WR = [
    T("WT1", "graph_verb", 4, "B1", "The graph ______ the number of visitors to three museums between 2010 and 2020.", ["shows", "show", "showing", "is show"],
      "ประธานเอกพจน์ + present simple", ["ไม่เติม s", "ไม่ใช่กริยาแท้", "is + V1 ผิด"], "The graph shows...", "solve"),
    T("WT1", "from_to", 4, "B1", "The number of students rose ______ 5,000 to 8,000.", ["from", "at", "in", "on"],
      "rose from X to Y", ["ไม่ใช้", "ไม่ใช้", "ไม่ใช้"], "from ... to", "solve"),
    T("WT2", "conclusion", 5, "B1", "Which is the best way to begin the conclusion of an opinion essay?",
      ["In conclusion, I believe the benefits outweigh the drawbacks.", "Finally, here is the end of my essay about it.",
       "That's all I want to say about this topic.", "So, as you can see, that's basically it."],
      "สรุปด้วยจุดยืนชัดเจน", ["ไม่บอกจุดยืน", "ไม่เป็นวิชาการ", "ไม่เป็นวิชาการ"], "conclusion = ย้ำจุดยืน"),
    T("WT2", "contrast", 5, "B1", "______ some people believe that exams are unfair, others argue that they are necessary.", ["While", "Because", "Despite", "Unless"],
      "While = ในขณะที่ (เปรียบเทียบสองความเห็น)", ["เหตุผล ไม่ใช่ขัดแย้ง", "ต้องตามด้วยคำนาม", "เงื่อนไข"], "some ... others → While / Although", "solve"),
    T("WT1", "peak", 5, "B1", "Sales reached a ______ of 2 million units in 2018.", ["peak", "pick", "pack", "peek"],
      "reach a peak = ขึ้นถึงจุดสูงสุด", ["เลือก", "ห่อ", "แอบดู"], "reach a peak", "meaning"),
    T("WT2", "academic_style", 5, "B1", "Which sentence uses a formal academic style?",
      ["It is widely believed that technology improves education.", "Lots of people think tech is great for school.",
       "Technology is like super useful for students.", "I reckon gadgets make school way better."],
      "It is widely believed that... = รูปแบบวิชาการ", ["ภาษาพูด", "ภาษาพูด", "สแลง"], "formal = It is ... that / no slang"),
    T("WT1", "adjective", 4, "B1", "There was a ______ decline in car sales in 2020.", ["dramatic", "dramatically", "drama", "dramatise"],
      "a + adj + noun (decline)", ["adverb", "คำนาม", "กริยา"], "a ___ decline → adj", "solve"),
    T("WT2", "support", 5, "B1", "To support an argument in an essay, you should ______.",
      ["give a reason and an example", "repeat the question several times", "use as many idioms as possible", "write only very short sentences"],
      "ย่อหน้าสนับสนุน = เหตุผล + ตัวอย่าง", ["ไม่ช่วยให้คะแนน", "สำนวนมากเกินไปไม่เหมาะกับงานวิชาการ", "ประโยคหลากหลายได้คะแนนดีกว่า"], "argument = reason + example"),
]

# =================================================================== A02 reading 1
HEAT = ("A. Cities are often several degrees warmer than the surrounding countryside, a phenomenon known as the urban heat island "
        "effect. In large cities, the difference can reach 7°C on summer nights.\n\n"
        "B. The main cause is the materials used in construction. Concrete, asphalt and brick absorb heat during the day and release "
        "it slowly after sunset. In addition, tall buildings trap warm air and reduce wind flow at street level.\n\n"
        "C. The effect is not just uncomfortable. Higher temperatures increase the demand for air conditioning, which raises energy "
        "use and pollution. Hospitals in several Asian cities report more heat-related illness during long hot periods.\n\n"
        "D. Planners are now testing a range of solutions. Singapore has added gardens to the roofs and walls of many buildings, while "
        "Paris is replacing asphalt in school playgrounds with plants and water-permeable surfaces. Early results suggest these "
        "changes can lower local temperatures by up to 2°C.")
SLEEP = ("A. Scientists have long suspected that sleep helps us remember. Recent studies using brain scans show that during deep sleep, "
         "the brain replays information learned during the day, strengthening the connections between nerve cells.\n\n"
         "B. In one experiment at a university in Germany, students learned pairs of words in the evening. Half of them slept for eight "
         "hours, while the other half stayed awake. The next morning, the students who had slept remembered about 20 percent more "
         "word pairs.\n\n"
         "C. Naps can also help. Researchers found that a nap of 60 to 90 minutes, long enough to include deep sleep, improved memory "
         "almost as much as a full night's sleep. Shorter naps made people feel more alert but did little for memory.\n\n"
         "D. These findings have practical implications for students. Staying up all night before an exam may give more time to "
         "study, but it is likely to reduce how much of that material is remembered.")
BIKE = ("A. The first bicycle-like machine, built in Germany in 1817, had no pedals. Riders sat on a wooden frame and pushed themselves "
        "along with their feet. It was called a \"running machine\" and was mainly a toy for wealthy young men.\n\n"
        "B. Pedals were added in the 1860s, but they were attached directly to the front wheel. To go faster, makers increased the size "
        "of this wheel, producing the famous \"penny-farthing\", whose front wheel could be 1.5 metres high. Falls were common and "
        "often serious.\n\n"
        "C. The modern design arrived in the 1880s with the \"safety bicycle\". It had two wheels of equal size and a chain that drove "
        "the back wheel. Air-filled rubber tyres, introduced soon after, made riding much more comfortable.\n\n"
        "D. The safety bicycle changed society. It gave ordinary workers a cheap way to travel to jobs further from home, and it gave "
        "many women a new sense of independence. Some historians argue that the bicycle did more for women's freedom in the 1890s "
        "than any law.")
H = lambda rule, lvl, q, opts, rat, notes, trick="heading = ใจความรวมของทั้งย่อหน้า ไม่ใช่รายละเอียดเดียว": T(rule, "heading", lvl, "B2", q, opts, rat, notes, trick, "strategy")
A02_P = [
    ("article", "Urban Heat Islands", HEAT, [
        H("RD3", 5, "Which heading best fits paragraph B?", ["Why cities hold heat", "How hot cities become at night", "Problems caused by higher temperatures", "Ways to cool urban areas"],
          "ย่อหน้า B อธิบายสาเหตุ: วัสดุอมความร้อน ตึกสูงกักอากาศ", ["เป็นรายละเอียดของย่อหน้า A", "เป็นย่อหน้า C", "เป็นย่อหน้า D"]),
        H("RD3", 5, "Which heading best fits paragraph C?", ["The costs of urban heat", "Why cities hold heat", "New building materials", "Temperatures in the countryside"],
          "ย่อหน้า C: ผลเสีย (พลังงาน มลพิษ ความเจ็บป่วย)", ["เป็นย่อหน้า B", "ไม่ได้กล่าวถึง", "แค่คำที่โผล่ในย่อหน้า A"]),
        T("RD2", "scan_number", 4, "B1", "By how much can large cities be warmer than the countryside on summer nights?", ["up to 7°C", "up to 2°C", "about 5°C", "more than 10°C"],
          "ย่อหน้า A: the difference can reach 7°C", ["2°C คือผลของการแก้ไขในย่อหน้า D", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "scan ตัวเลข → หา °C", "solve"),
        T("RD2", "scan_name", 4, "B1", "Which city is replacing asphalt in school playgrounds?", ["Paris", "Singapore", "Bangkok", "London"],
          "ย่อหน้า D: Paris is replacing asphalt in school playgrounds", ["Singapore ทำสวนบนหลังคาและผนัง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "scan ชื่อเมือง → ตัวพิมพ์ใหญ่", "solve"),
        T("RD1", "purpose", 5, "B2", "What is the main purpose of the passage?",
          ["To explain a problem and some possible solutions", "To argue that people should leave big cities", "To compare Singapore and Paris in detail", "To describe new types of air conditioners"],
          "A–C อธิบายปัญหา D เสนอทางแก้", ["ไม่ได้เสนอให้ย้ายออก", "เป็นแค่ตัวอย่างในย่อหน้า D", "air conditioning เป็นผลกระทบ ไม่ใช่หัวข้อ"], "purpose = ดูหน้าที่ของทุกย่อหน้า", "strategy")]),
    ("article", "Sleep and Memory", SLEEP, [
        H("RD3", 5, "Which heading best fits paragraph A?", ["What happens in the brain during sleep", "An experiment with word pairs", "The benefits of short naps", "Advice for students before exams"],
          "ย่อหน้า A: สมองทบทวนข้อมูลระหว่างหลับลึก", ["เป็นย่อหน้า B", "เป็นย่อหน้า C", "เป็นย่อหน้า D"]),
        H("RD3", 5, "Which heading best fits paragraph D?", ["Advice for students before exams", "What happens in the brain during sleep", "Why naps make people alert", "How scientists scan the brain"],
          "ย่อหน้า D: implications for students ไม่ควรอดนอนก่อนสอบ", ["เป็นย่อหน้า A", "รายละเอียดเล็กในย่อหน้า C", "รายละเอียดเล็กในย่อหน้า A"]),
        T("RD2", "scan_number", 4, "B1", "How many more word pairs did the students who slept remember?", ["about 20 percent more", "about 60 percent more", "about 90 percent more", "about 8 percent more"],
          "ย่อหน้า B: about 20 percent more", ["60 เป็นนาทีของการงีบ", "90 เป็นนาทีของการงีบ", "8 เป็นชั่วโมงการนอน"], "scan percent → ตัวเลขที่มี percent", "solve"),
        T("RD2", "detail", 5, "B1", "According to paragraph C, a nap improves memory when it ______.",
          ["is long enough to include deep sleep", "lasts less than twenty minutes", "is taken just before an exam", "happens late in the evening"],
          "long enough to include deep sleep", ["งีบสั้นช่วยให้ตื่นตัวแต่ไม่ช่วยความจำ", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "paraphrase: 60–90 minutes = long enough", "narrow"),
        T("RD2", "scan_place", 4, "B1", "Where did the word-pair experiment take place?", ["at a university in Germany", "at a hospital in Asia", "at a school in Paris", "at a sleep clinic in the US"],
          "ย่อหน้า B: at a university in Germany", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "scan สถานที่", "solve")]),
]
A02_M = [("article", "A Short History of the Bicycle", BIKE, [
    H("RD3", 5, "Which heading best fits paragraph A?", ["An early machine without pedals", "A dangerous design", "The arrival of the modern bicycle", "The bicycle's effect on society"],
      "ย่อหน้า A: เครื่องแรกไม่มีบันได", ["ย่อหน้า B", "ย่อหน้า C", "ย่อหน้า D"]),
    H("RD3", 5, "Which heading best fits paragraph B?", ["A dangerous design", "An early machine without pedals", "Rubber tyres and comfort", "Bicycles for workers"],
      "ย่อหน้า B: penny-farthing ล้อสูง ล้มบ่อยและรุนแรง", ["ย่อหน้า A", "รายละเอียดในย่อหน้า C", "รายละเอียดในย่อหน้า D"]),
    H("RD3", 5, "Which heading best fits paragraph C?", ["The arrival of the modern bicycle", "A dangerous design", "Toys for rich young men", "Women and independence"],
      "ย่อหน้า C: safety bicycle แบบสมัยใหม่", ["ย่อหน้า B", "รายละเอียดในย่อหน้า A", "รายละเอียดในย่อหน้า D"]),
    H("RD3", 5, "Which heading best fits paragraph D?", ["The bicycle's effect on society", "The arrival of the modern bicycle", "How bicycle chains work", "Bicycle prices in the 1890s"],
      "ย่อหน้า D: changed society คนงานและผู้หญิง", ["ย่อหน้า C", "ไม่ได้อธิบาย", "ไม่ได้กล่าวถึงราคา"]),
    T("RD2", "scan_number", 4, "B1", "In which year was the first bicycle-like machine built?", ["1817", "1860", "1880", "1890"],
      "ย่อหน้า A: built in Germany in 1817", ["1860s มีบันได", "1880s safety bicycle", "1890s ผลต่อผู้หญิง"], "scan ปี", "solve"),
    T("RD2", "scan_number", 4, "B1", "How high could the front wheel of a penny-farthing be?", ["1.5 metres", "1 metre", "2 metres", "0.5 metres"],
      "ย่อหน้า B: could be 1.5 metres high", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "scan ตัวเลข + metres", "solve"),
    T("RD2", "detail", 4, "B1", "What drove the back wheel of the safety bicycle?", ["a chain", "the rider's feet on the ground", "the large front wheel", "a small engine"],
      "ย่อหน้า C: a chain that drove the back wheel", ["เป็นแบบ 1817", "pedals ติดล้อหน้าเป็นแบบ 1860s", "ไม่ได้กล่าวถึง"], "drove the back wheel → paraphrase", "solve"),
    T("RD1", "writer_purpose", 6, "B2", "Why does the writer mention historians in paragraph D?",
      ["To show how important the bicycle was for women", "To prove that laws were not useful at all", "To explain who invented the safety bicycle", "To compare bicycles with early cars"],
      "ยกความเห็นนักประวัติศาสตร์เพื่อย้ำความสำคัญต่ออิสรภาพของผู้หญิง", ["เกินจากที่บทความบอก", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "Why mention X → ดูประโยคก่อนหน้า X", "narrow")])]

A02_RULES = {"RD1": "skimming: อ่านประโยคแรก/สุดท้ายของแต่ละย่อหน้า จับใจความและจุดประสงค์ ใช้เวลาไม่เกิน 2 นาทีต่อบทความ",
             "RD2": "scanning: หาข้อมูลเฉพาะ (ตัวเลข ปี ชื่อ สถานที่) โดยมองหารูปร่างคำ ไม่อ่านทุกคำ",
             "RD3": "matching headings: หัวข้อ = ใจความรวมของทั้งย่อหน้า ระวังหัวข้อที่ตรงกับรายละเอียดเดียว"}

# =================================================================== A03 TFNG
COFFEE = ("Coffee is believed to have been first used in Ethiopia, where, according to legend, a goat herder noticed that his animals "
          "became energetic after eating the red berries of a certain plant. By the 15th century, coffee was being grown in Yemen, and "
          "coffee houses had become popular meeting places in cities such as Mecca and Cairo.\n\n"
          "Coffee reached Europe in the 17th century. At first, some religious leaders criticised the drink, but it quickly became "
          "fashionable, and by 1675 London had more than 3,000 coffee houses. Today, Brazil produces about one third of the world's "
          "coffee, while Vietnam is the second-largest producer.")
LANG = ("Many people believe that adults cannot learn a new language well. Research suggests the picture is more complicated. Children "
        "who start young usually achieve better pronunciation, but adults often learn grammar and vocabulary faster in the early "
        "stages, because they can use study strategies and their knowledge of their first language.\n\n"
        "A large online study of nearly 670,000 people found that the ability to learn grammar remains strong until about the age of 17 "
        "and then declines slowly. However, the researchers stressed that adults can still reach a very high level with enough "
        "practice. Motivation and the amount of contact with the language appear to matter more than age alone.")
BEES = ("Honeybees play an important role in agriculture. About one third of the food crops eaten by humans depend on insect "
        "pollination, and bees are the most important pollinators. A single colony can contain up to 60,000 bees, most of which are "
        "female workers.\n\n"
        "Since 2006, beekeepers in North America and Europe have reported large losses of colonies, sometimes more than 30 percent in "
        "a single winter. Scientists believe there is no single cause. Pesticides, parasites, poor nutrition and climate change all "
        "seem to play a part.\n\n"
        "Some governments have restricted the use of certain pesticides, and many cities now encourage residents to plant flowers that "
        "provide food for bees.")
A03_P = [
    ("article", "The Spread of Coffee", COFFEE, [
        TF("TF3", 5, "B1", "Coffee was first grown commercially in Ethiopia.", 2, "บทความบอกแค่ว่าใช้ครั้งแรกที่เอธิโอเปีย ไม่ได้พูดถึงการปลูกเชิงพาณิชย์",
           ["ไม่มีข้อมูลยืนยันเรื่องการปลูกเชิงพาณิชย์", "ไม่มีข้อมูลที่ขัดแย้งโดยตรง"], "first used ≠ first grown commercially → ข้อมูลไม่พอ = NG"),
        TF("TF1", 4, "B1", "Coffee houses were popular in Cairo by the 15th century.", 0, "By the 15th century ... coffee houses had become popular ... Cairo",
           ["บทความยืนยันตรง ๆ", "บทความพูดถึงเรื่องนี้"], "paraphrase ตรงกัน → True"),
        TF("TF2", 5, "B1", "Everyone in Europe welcomed coffee when it first arrived.", 1, "some religious leaders criticised the drink → ไม่ใช่ทุกคน",
           ["everyone ขัดกับ some ... criticised", "บทความพูดถึงเรื่องนี้"], "everyone / all → หาข้อยกเว้น"),
        TF("TF1", 4, "B1", "London had over 3,000 coffee houses by 1675.", 0, "by 1675 London had more than 3,000 coffee houses",
           ["ตัวเลขตรงกัน", "บทความระบุไว้"], "ตัวเลข + ปีตรงกัน → True"),
        TF("TF1", 4, "B1", "Vietnam produces more coffee than Brazil.", 1, "Brazil ผลิตมากที่สุด Vietnam อันดับสอง",
           ["ขัดกับบทความ", "บทความเปรียบเทียบไว้ชัด"], "second-largest → น้อยกว่าอันดับหนึ่ง")]),
    ("article", "Learning a Language as an Adult", LANG, [
        TF("TF2", 5, "B1", "Adults usually learn vocabulary more slowly than children at the beginning.", 1, "adults often learn grammar and vocabulary faster in the early stages",
           ["ขัดกับบทความ (faster)", "บทความพูดถึงเรื่องนี้"], "ตรงข้าม (slowly ↔ faster) → False"),
        TF("TF1", 4, "B1", "Children who start young usually have better pronunciation.", 0, "Children who start young usually achieve better pronunciation",
           ["ข้อความตรงกับบทความ", "บทความระบุไว้"], "achieve better = have better → True"),
        TF("TF1", 4, "B1", "The online study involved almost 670,000 people.", 0, "nearly 670,000 people",
           ["nearly = almost", "บทความระบุไว้"], "nearly ≈ almost → True"),
        TF("TF2", 6, "B2", "The study found that the ability to learn grammar stops completely at 17.", 1, "declines slowly ไม่ใช่ stops completely",
           ["stops completely ขัดกับ declines slowly", "บทความพูดถึงเรื่องนี้"], "คำแรงเกินจริง (completely) → มักเป็น False"),
        TF("TF3", 5, "B1", "Most participants in the online study were university students.", 2, "บทความไม่ได้บอกว่าผู้เข้าร่วมเป็นใคร",
           ["ไม่มีข้อมูลยืนยัน", "ไม่มีข้อมูลขัดแย้ง"], "หาไม่เจอทั้งสองทาง → NG")]),
]
A03_M = [("article", "The Decline of Honeybees", BEES, [
    TF("TF2", 5, "B1", "All food crops depend on insect pollination.", 1, "About one third ไม่ใช่ทั้งหมด", ["all ขัดกับ one third", "บทความระบุสัดส่วน"], "all ↔ one third → False"),
    TF("TF1", 4, "B1", "Most bees in a colony are female.", 0, "most of which are female workers", ["ตรงกับบทความ", "บทความระบุไว้"], "paraphrase → True"),
    TF("TF1", 4, "B1", "A colony can have as many as 60,000 bees.", 0, "up to 60,000 bees", ["up to = as many as", "บทความระบุไว้"], "up to = as many as → True"),
    TF("TF3", 6, "B2", "Colony losses began before 2000.", 2, "บทความบอกเฉพาะ Since 2006 ไม่ได้บอกว่าก่อนหน้านั้นเกิดหรือไม่", ["ไม่มีข้อมูลยืนยัน", "Since 2006 ไม่ได้บอกว่าก่อนหน้าไม่เกิด"], "Since X ไม่ได้ปฏิเสธช่วงก่อน X → NG"),
    TF("TF2", 5, "B1", "Scientists agree that pesticides are the only cause of colony losses.", 1, "there is no single cause", ["only ขัดกับ no single cause", "บทความพูดถึงเรื่องนี้"], "only → หาคำว่า no single / several"),
    TF("TF1", 4, "B1", "Climate change may be one factor in colony losses.", 0, "climate change all seem to play a part", ["ตรงกับบทความ", "บทความระบุไว้"], "seem to play a part = may be a factor → True"),
    TF("TF2", 5, "B1", "All governments have banned pesticides.", 1, "Some governments have restricted certain pesticides", ["all/banned ขัดกับ some/restricted", "บทความพูดถึงเรื่องนี้"], "some ↔ all → False"),
    TF("TF3", 5, "B1", "Bees in cities produce more honey than bees in the countryside.", 2, "บทความไม่ได้เปรียบเทียบน้ำผึ้ง", ["ไม่มีข้อมูลยืนยัน", "ไม่มีข้อมูลขัดแย้ง"], "ไม่มีการเปรียบเทียบนี้ → NG")])]
A03_RULES = {"TF1": "True = บทความพูดความหมายเดียวกัน (อาจใช้คำต่าง: nearly = almost, up to = as many as)",
             "TF2": "False = บทความพูดตรงข้าม ระวังคำบอกปริมาณ all / only / always / completely ↔ some / one third / declines",
             "TF3": "Not Given = บทความไม่มีข้อมูลยืนยันหรือขัดแย้ง ห้ามใช้ความรู้ของตัวเอง"}

# =================================================================== A04 summary + matching
REMOTE = ("Before 2020, only a small share of employees worked from home regularly. The COVID-19 pandemic changed this almost "
          "overnight. Surveys in several countries found that around 40 percent of office workers were working remotely during 2020. "
          "Since then, many companies have adopted a hybrid model, in which staff spend two or three days a week in the office.\n\n"
          "Researchers disagree about the effects. Professor Nicholas Bloom of Stanford University found that hybrid workers were just "
          "as productive as office workers and were less likely to quit. Other studies, however, suggest that new employees learn more "
          "slowly when they rarely meet experienced colleagues face to face. Managers also report that informal conversations, which "
          "often lead to new ideas, are harder to organise online.")
PLASTIC = ("Although plastic is used everywhere, only around 9 percent of all plastic ever produced has been recycled. A further "
           "12 percent has been burned, and the rest has ended up in landfills or the natural environment. One reason for the low "
           "recycling rate is that there are many different types of plastic, and they cannot easily be recycled together. Food "
           "containers are often too dirty to process, and some products combine plastic with paper or metal.\n\n"
           "Several countries are trying new approaches. Norway introduced a deposit system for plastic bottles, in which customers pay "
           "a small extra charge and get it back when they return the bottle. As a result, more than 95 percent of plastic bottles in "
           "Norway are now collected. In contrast, chemical recycling, which breaks plastic down into its basic chemicals, is still "
           "expensive and uses a lot of energy.")
VOLUN = ("Volunteer tourism, or \"voluntourism\", combines travel with unpaid work such as teaching English, building schools or "
         "protecting wildlife. It has grown rapidly, with an estimated 10 million volunteer tourists each year.\n\n"
         "Supporters say it allows young people to learn about other cultures and develop skills such as teamwork and problem-solving. "
         "Dr Kate Simpson, who studied gap-year programmes in the UK, agrees that participants often return more confident, but she "
         "warns that many trips are too short to benefit local communities.\n\n"
         "Critics point out that some projects may even cause harm. Orphanage volunteering, for example, has been criticised by UNICEF "
         "because children can become attached to volunteers who leave after a few weeks. Local workers may also lose jobs when "
         "volunteers do the same tasks for free.\n\n"
         "Experts recommend choosing longer placements, organisations that work closely with local communities, and tasks that match "
         "the volunteer's skills.")
S = lambda rule, qt, lvl, q, opts, rat, notes, trick, tl="narrow": T(rule, qt, lvl, "B2", q, opts, rat, notes, trick, tl)
A04_P = [
    ("article", "The Rise of Remote Work", REMOTE, [
        S("SC1", "summary", 5, "Complete the summary: Before 2020, working from home was ______.", ["uncommon", "compulsory", "illegal", "very popular"],
          "only a small share = ไม่ค่อยพบ (uncommon)", ["ไม่ได้บังคับ", "ไม่ได้กล่าวถึง", "ตรงข้าม"], "summary → หา paraphrase ของ only a small share"),
        S("SC1", "summary", 4, "In the hybrid model, staff work in the office ______.", ["two or three days a week", "every working day", "only once a month", "never"],
          "hybrid = two or three days a week in the office", ["ไม่ใช่ hybrid", "ไม่ได้กล่าวถึง", "ไม่ใช่ hybrid"], "hybrid → in which ...", "solve"),
        S("SC2", "matching", 5, "Who found that hybrid workers were less likely to quit?", ["Professor Nicholas Bloom", "the managers", "new employees", "experienced colleagues"],
          "Nicholas Bloom ... less likely to quit", ["ผู้จัดการพูดเรื่องการคุยนอกรอบ", "เป็นกลุ่มที่ถูกศึกษา", "ไม่ได้เป็นผู้วิจัย"], "matching → หาชื่อแล้วอ่านประโยคเดียวกัน", "solve"),
        S("SC3", "detail", 5, "According to the passage, new employees may ______ when they rarely meet colleagues.", ["learn more slowly", "quit more often", "become more productive", "earn less money"],
          "new employees learn more slowly", ["ไม่ได้กล่าวถึงกับพนักงานใหม่", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "rarely meet → ประโยค Other studies"),
        S("SC3", "detail", 5, "Informal conversations are described as important because they ______.", ["often lead to new ideas", "reduce travel costs", "make meetings much shorter", "help managers check work"],
          "informal conversations, which often lead to new ideas", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "which ... → คำอธิบายของคำนามก่อนหน้า")]),
    ("article", "Why So Little Plastic Is Recycled", PLASTIC, [
        S("SC1", "summary", 4, "Only about ______ of all plastic ever produced has been recycled.", ["9 percent", "12 percent", "79 percent", "95 percent"],
          "only around 9 percent ... recycled", ["12% ถูกเผา", "ส่วนที่เหลือ (ไปบ่อขยะ/ธรรมชาติ)", "95% คือขวดที่เก็บได้ในนอร์เวย์"], "หาคำว่า recycled ข้างตัวเลข", "solve"),
        S("SC3", "not_mentioned", 6, "Which is NOT given as a reason for the low recycling rate?",
          ["Plastic is too expensive to collect.", "Different plastics cannot easily be mixed.", "Food containers are often dirty.", "Some products combine different materials."],
          "บทความไม่ได้พูดถึงค่าเก็บขยะ", ["มีในบทความ", "มีในบทความ", "มีในบทความ"], "NOT → ติ๊กตัวที่เจอในบทความออกทีละตัว"),
        S("SC3", "detail", 5, "In Norway's deposit system, customers ______.",
          ["get the extra charge back when they return bottles", "pay a fine for throwing bottles away", "receive free bottles from shops", "must recycle all plastic at home"],
          "pay a small extra charge and get it back when they return the bottle", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "deposit system → ประโยค in which ..."),
        S("SC2", "matching", 4, "Where are more than 95 percent of plastic bottles collected?", ["in Norway", "in most European countries", "in all countries with recycling", "in Sweden"],
          "more than 95 percent of plastic bottles in Norway", ["เกินจากบทความ", "เกินจากบทความ", "ไม่ได้กล่าวถึง"], "95 percent → ชื่อประเทศในประโยคเดียวกัน", "solve"),
        S("SC3", "description", 5, "Chemical recycling is described as ______.", ["costly and energy-intensive", "cheap but rather slow", "the most popular method", "illegal in Norway"],
          "still expensive and uses a lot of energy", ["ขัดกับ expensive", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "expensive = costly · uses a lot of energy = energy-intensive")]),
]
A04_M = [("article", "Volunteer Tourism", VOLUN, [
    S("SC1", "summary", 4, "Voluntourism combines travel with ______.", ["unpaid work", "paid jobs", "university study", "business meetings"],
      "combines travel with unpaid work", ["ตรงข้าม", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "combines ... with → คำถัดไป", "solve"),
    S("SC1", "summary", 4, "About how many volunteer tourists are there each year?", ["10 million", "1 million", "100,000", "100 million"],
      "an estimated 10 million", ["ไม่ใช่ตัวเลขในบทความ", "ไม่ใช่ตัวเลขในบทความ", "ไม่ใช่ตัวเลขในบทความ"], "scan million", "solve"),
    S("SC2", "matching", 4, "Who studied gap-year programmes in the UK?", ["Dr Kate Simpson", "UNICEF", "local workers", "the experts"],
      "Dr Kate Simpson, who studied gap-year programmes in the UK", ["วิจารณ์การเป็นอาสาในบ้านเด็กกำพร้า", "เป็นผู้ได้รับผลกระทบ", "ให้คำแนะนำในย่อหน้าสุดท้าย"], "who studied → ชื่อหน้า who", "solve"),
    S("SC3", "opinion", 5, "Kate Simpson's main concern is that many trips ______.", ["are too short to help local people", "are far too expensive", "are badly organised by universities", "do not build confidence"],
      "many trips are too short to benefit local communities", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ตรงข้าม เธอบอกว่ามั่นใจขึ้น"], "but she warns → ความกังวล"),
    S("SC2", "matching", 4, "Which organisation criticised orphanage volunteering?", ["UNICEF", "the UK government", "a gap-year company", "a local school"],
      "has been criticised by UNICEF", ["ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง", "ไม่ได้กล่าวถึง"], "criticised by → ชื่อหลัง by", "solve"),
    S("SC3", "detail", 5, "Local workers may lose jobs because volunteers ______.", ["do the same tasks for free", "earn higher salaries", "refuse to work with locals", "stay for many years"],
      "volunteers do the same tasks for free", ["ตรงข้าม (ไม่มีค่าจ้าง)", "ไม่ได้กล่าวถึง", "ขัดกับ leave after a few weeks"], "lose jobs → ประโยคเดียวกัน"),
    S("SC3", "detail", 5, "Experts recommend choosing tasks that ______.", ["match the volunteer's skills", "last only a few days", "involve working with children", "are close to the volunteer's home"],
      "tasks that match the volunteer's skills", ["ขัดกับ longer placements", "ขัดกับคำวิจารณ์เรื่องบ้านเด็กกำพร้า", "ไม่ได้กล่าวถึง"], "recommend → ย่อหน้าสุดท้าย"),
    S("SC3", "attitude", 6, "What is the writer's overall attitude towards volunteer tourism?", ["balanced", "entirely positive", "strongly negative", "uninterested"],
      "เสนอทั้งข้อดี ข้อเสีย และคำแนะนำ = balanced", ["มีย่อหน้าวิจารณ์", "มีข้อดีและคำแนะนำ", "ผู้เขียนให้รายละเอียดมาก"], "ข้อดี + ข้อเสีย + คำแนะนำ → balanced", "strategy")])]
A04_RULES = {"SC1": "summary completion: หาย่อหน้าจากคำสำคัญ แล้วเลือกคำที่เข้าทั้งความหมายและไวยากรณ์ของช่อง",
             "SC2": "matching (คน/องค์กร ↔ ความคิด): หาชื่อด้วย scanning แล้วอ่านประโยคเดียวกันกับชื่อ",
             "SC3": "paraphrase: คำถามแทบไม่ใช้คำเดียวกับบทความ (costly = expensive, energy-intensive = uses a lot of energy)"}

# =================================================================== A05 academic vocabulary
A05_RULES = {"AV1": "กริยาวิชาการ: analyse, assess, indicate, establish, demonstrate, examine, involve",
             "AV2": "คำนามวิชาการ: evidence (นับไม่ได้), approach, factor, trend, hypothesis",
             "AV3": "คำเชื่อมและ hedging: however (ขัดแย้ง), therefore / consequently (ผล), appear to / suggest (ไม่ฟันธง)",
             "AV4": "รูปคำ: significant / significance / significantly, analyse / analysis / analytical"}
V = lambda rule, qt, lvl, stem, opts, rat, notes, trick, tl="solve": T(rule, qt, lvl, "B2", stem, opts, rat, notes, trick, tl)
A05_P = [
    V("AV1", "awl_verb", 5, "The results ______ that regular exercise improves memory.", ["indicate", "indicating", "indication", "indicative"],
      "ประธาน (The results) + กริยา", ["ไม่ใช่กริยาแท้", "คำนาม", "คุณศัพท์"], "ประธาน + ___ + that → กริยา"),
    V("AV2", "awl_noun", 5, "There is strong ______ that sleep affects learning.", ["evidence", "evident", "evidently", "evidences"],
      "strong + คำนาม (นับไม่ได้)", ["คุณศัพท์", "กริยาวิเศษณ์", "evidence นับไม่ได้ ไม่เติม s"], "evidence ไม่เติม s"),
    V("AV2", "awl_noun", 5, "Researchers used a new ______ to measure stress levels.", ["approach", "approve", "approximate", "appropriate"],
      "a new + คำนาม: approach = วิธีการ", ["กริยา", "คุณศัพท์/กริยา", "คุณศัพท์"], "a new ___ → คำนาม", "meaning"),
    V("AV2", "awl_noun", 4, "Diet is an important ______ in children's health.", ["factor", "fact", "faction", "faculty"],
      "factor = ปัจจัย", ["ข้อเท็จจริง", "กลุ่มย่อย", "คณะ"], "important ___ in → factor", "meaning"),
    V("AV2", "awl_noun", 4, "The data show a clear upward ______ in online shopping.", ["trend", "tend", "trendy", "tender"],
      "an upward trend = แนวโน้มขาขึ้น", ["กริยา", "คุณศัพท์ (ทันสมัย)", "นุ่ม/ประมูล"], "upward ___ → trend", "meaning"),
    V("AV3", "linker_contrast", 5, "The study produced useful findings. ______, the sample size was small, so the results should be treated with caution.",
      ["However", "Therefore", "Moreover", "For example"], "ประโยคหลังขัดแย้ง (ข้อดี → ข้อจำกัด)", ["ผลลัพธ์", "เพิ่มเติมไปทางเดียวกัน", "ยกตัวอย่าง"], "ดี → จำกัด = However", "narrow"),
    V("AV3", "linker_result", 5, "The new policy reduced costs; ______, more students could afford to study abroad.", ["consequently", "however", "although", "despite"],
      "ผลที่ตามมา", ["ขัดแย้ง", "ต้องตามด้วยประโยคและไม่ใช้หลัง ;", "ต้องตามด้วยคำนาม"], "; + ผล → consequently / therefore", "narrow"),
    V("AV3", "hedging", 6, "These results ______ to support the original hypothesis.", ["appear", "appearing", "appearance", "apparent"],
      "appear to + V1 = ดูเหมือนจะ (hedging)", ["ไม่ใช่กริยาแท้", "คำนาม", "คุณศัพท์"], "___ to support → appear"),
    V("AV4", "word_form", 5, "The difference between the two groups was statistically ______.", ["significant", "significance", "signify", "significantly"],
      "was + adj (statistically ขยาย adj)", ["คำนาม", "กริยา", "กริยาวิเศษณ์"], "was + adverb + ___ → adj"),
    V("AV4", "word_form", 5, "Before writing the report, we need to ______ the survey results carefully.", ["analyse", "analysis", "analytical", "analyst"],
      "need to + V1", ["คำนาม", "คุณศัพท์", "นักวิเคราะห์"], "to + ___ → กริยา"),
    V("AV2", "awl_noun", 5, "A ______ is an idea that is tested through research.", ["hypothesis", "conclusion", "summary", "reference"],
      "hypothesis = สมมติฐาน", ["ข้อสรุป (หลังวิจัย)", "บทสรุป", "การอ้างอิง"], "idea + tested → hypothesis", "meaning"),
    V("AV1", "awl_verb", 5, "The university aims to ______ a new research centre by 2027.", ["establish", "estimate", "examine", "exclude"],
      "establish = ก่อตั้ง", ["ประมาณการ", "ตรวจสอบ", "ไม่รวม"], "___ a centre → establish", "meaning"),
]
A05_M = [
    V("AV4", "word_form", 5, "The study ______ that students who read more also write better.", ["demonstrates", "demonstration", "demonstrative", "demonstrator"],
      "ประธาน + กริยา", ["คำนาม", "คุณศัพท์", "ผู้สาธิต"], "ประธาน + ___ + that → กริยา"),
    V("AV1", "awl_verb", 5, "Teachers need to ______ students' progress regularly.", ["assess", "access", "assist", "assume"],
      "assess = ประเมิน", ["เข้าถึง", "ช่วย", "สันนิษฐาน"], "progress → assess", "meaning"),
    V("AV2", "awl_noun", 5, "Online learning is one ______ to reducing the cost of education.", ["approach", "appeal", "applause", "apparatus"],
      "approach to + V-ing = วิธีการ", ["การร้องขอ/ดึงดูด", "การปรบมือ", "อุปกรณ์"], "one ___ to → approach", "meaning"),
    V("AV4", "verb_form", 5, "Air pollution levels have ______ significantly since 2010.", ["declined", "declining", "decline", "decliner"],
      "have + V3", ["V-ing", "V1", "ไม่มีคำนี้ในความหมายนี้"], "have + V3"),
    V("AV3", "linker_result", 5, "The evidence is limited; ______, further research is needed.", ["therefore", "however", "otherwise", "instead"],
      "หลักฐานน้อย → จึงต้องวิจัยเพิ่ม (ผล)", ["ขัดแย้ง", "มิฉะนั้น", "แทนที่"], "สาเหตุ ; ___ ผล → therefore", "narrow"),
    V("AV2", "awl_noun", 5, "This ______ suggests that the drug has few side effects.", ["evidence", "evident", "evidently", "evidential"],
      "This + คำนาม", ["คุณศัพท์", "กริยาวิเศษณ์", "คุณศัพท์"], "This ___ suggests → คำนาม"),
    V("AV1", "awl_verb", 5, "The survey ______ 2,000 people from five countries.", ["involved", "involving", "involvement", "to involve"],
      "ประธาน + กริยาแท้ (V2)", ["ไม่ใช่กริยาแท้", "คำนาม", "ไม่ใช่กริยาแท้"], "ประธาน + ___ + กรรม → กริยา"),
    V("AV3", "hedging", 5, "It is ______ that some participants did not answer honestly.", ["possible", "possibility", "possibly", "possibilities"],
      "It is + adj + that", ["คำนาม", "กริยาวิเศษณ์", "คำนามพหูพจน์"], "It is ___ that → adj"),
]

# =================================================================== sheets + videos
A01_SHEET = """
# A01 เอกสารสรุป: เตรียมไปเรียนต่อ + รู้จัก IELTS Academic

**คอร์สนี้สำหรับใคร:** คนที่จะเรียนต่อต่างประเทศหรือหลักสูตรนานาชาติ ระดับ B1+ อยากได้ IELTS 6.0–6.5 และอ่าน/ฟังเลกเชอร์ได้จริง

## 1. IELTS Academic 4 ส่วน

| ส่วน | เวลา | รูปแบบ | ในคอร์สนี้ |
|---|---|---|---|
| Listening | ~30 นาที | 4 ส่วน 40 ข้อ (บทสนทนา + เลกเชอร์) | A06–A08 |
| Reading | 60 นาที | 3 บทความ 40 ข้อ | A02–A04 |
| Writing | 60 นาที | Task 1 บรรยายกราฟ 150 คำ · Task 2 เรียงความ 250 คำ | A09–A10 (ภาษาและโครง) |
| Speaking | 11–14 นาที | 3 ส่วน สัมภาษณ์กับผู้สอบ | A11 (ภาษาและโครง) |

- คะแนนเป็น band 0–9 (ขั้นละ 0.5) หลายมหาวิทยาลัยต้องการ 6.0–6.5 ตรวจเกณฑ์ของที่ที่จะสมัครเสมอ
- คอร์สนี้ฝึกด้วยข้อปรนัย ยังไม่มีการตรวจการพูดและเรียงความ

## 2. แผน 6 สัปดาห์

| สัปดาห์ | บท |
|---|---|
| 1 | A01 แบบวัดพื้นฐาน · A02 skimming, scanning, headings |
| 2 | A03 True / False / Not Given · A04 summary + matching |
| 3 | A05 คำศัพท์วิชาการ · A06 ฟังเลกเชอร์ |
| 4 | A07 ฟังข้อมูลตัวเลขและประกาศ · A08 ฟังการอภิปราย |
| 5 | A09 ภาษาบรรยายกราฟ · A10 เรียงความ Task 2 |
| 6 | A11 ภาษาสำหรับ Speaking · A12 Mock อ่าน + ภาษา |

## 3. เช็กลิสต์

- [ ] ทำแบบวัดพื้นฐาน 24 ข้อ (ขั้นถัดไป)
- [ ] ดูคะแนน IELTS ที่มหาวิทยาลัยเป้าหมายต้องการ
"""
A01_VIDEO = video("A01", "เตรียมไปเรียนต่อ: IELTS Academic ใน 7 นาที", 7, [
    ("0:00–0:40", "Hook", "\"เกรด IELTS 6.5 ไม่พอ ถ้าเข้าห้องเลกเชอร์แล้วฟังไม่ทัน คอร์สนี้ฝึกทั้งสองอย่าง\"", "ภาพห้องเลกเชอร์"),
    ("0:40–3:00", "4 ส่วนของ IELTS", "ตารางเวลาและรูปแบบ", "ตาราง"),
    ("3:00–4:30", "Band score", "6.0 กับ 6.5 ต่างกันอย่างไร", "แถบ band"),
    ("4:30–6:20", "สาธิต 2 ข้อจากแบบวัด", "ดูด้านล่าง", "บทความ"),
    ("6:20–7:00", "สรุป + งานต่อไป", "\"ทำแบบวัดพื้นฐาน 24 ข้อ\"", "ปุ่ม \"เริ่มแบบวัด\""),
], "**Not Given:** \"*Most urban gardeners are retired people.* บทความไม่พูดเรื่องอายุเลย = **Not Given** อย่าใช้ความรู้ของตัวเองเดา\"\n\n**heading:** \"ย่อหน้าสองมีทั้งอาหารสด เพื่อนบ้าน และความรุนแรงลดลง ใจความรวมคือ **Benefits of urban gardens**\"")


def lesson_sheet(code, title, intro, rules, body, checklist):
    rows = "\n".join(f"| {k} | {v} |" for k, v in rules.items())
    cl = "\n".join(f"- [ ] {c}" for c in checklist)
    return f"# {code} เอกสารสรุป: {title}\n\n{intro}\n\n## กฎในบทนี้\n\n| กฎ | ใช้อย่างไร |\n|---|---|\n{rows}\n\n{body}\n\n## เช็กลิสต์\n\n{cl}\n"


A02_SHEET = lesson_sheet("A02", "Skimming, Scanning และ Matching Headings", "**หลักคิด:** IELTS Reading 60 นาที 40 ข้อ อ่านทุกคำไม่ทัน ต้องรู้ว่าข้อไหนต้อง skim ข้อไหนต้อง scan", A02_RULES,
    "## ลำดับทำบทความ 1 บท (ประมาณ 20 นาที)\n\n1. Skim ประโยคแรกของทุกย่อหน้า (2 นาที)\n2. ทำข้อ headings ก่อน เพราะช่วยให้เห็นโครงบทความ\n3. Scan หาตัวเลข ชื่อ ปี สำหรับข้อรายละเอียด\n4. ข้อจุดประสงค์ (purpose) ทำเป็นข้อสุดท้าย\n\n## กับดัก headings\n\n- หัวข้อที่มีคำเดียวกับย่อหน้า แต่เป็นแค่รายละเอียด (เช่น \"Temperatures in the countryside\")\n- หัวข้อที่ตรงกับย่อหน้าถัดไป",
    ["skim 1 บทความภายใน 2 นาที", "ทำข้อ headings ก่อนข้อรายละเอียด"])
A03_SHEET = lesson_sheet("A03", "True / False / Not Given", "**หลักคิด:** ข้อ TFNG เสียคะแนนมากที่สุดเพราะสับสนระหว่าง False กับ Not Given", A03_RULES,
    "## ตัดสิน 3 ขั้น\n\n1. หาประโยคในบทความที่ตรงกับหัวข้อของข้อความ (ข้อ TFNG เรียงตามลำดับบทความ)\n2. เทียบ: ความหมายเดียวกัน → **True** · ตรงข้าม → **False**\n3. หาไม่เจอทั้งสองทาง → **Not Given**\n\n## คำที่ต้องดูเสมอ\n\nall / every / only / always / never / completely / most / some / may\n\n| ข้อความ | บทความ | คำตอบ |\n|---|---|---|\n| All governments banned... | Some governments restricted... | False |\n| Losses began before 2000. | Since 2006, beekeepers reported... | Not Given |",
    ["ไม่ใช้ความรู้ของตัวเองตอบ", "วงคำบอกปริมาณทุกข้อ"])
A04_SHEET = lesson_sheet("A04", "Summary Completion และ Matching", "**หลักคิด:** ข้อเหล่านี้คือการหา paraphrase ถ้าเจอคำเดียวกับบทความเป๊ะ ๆ ระวังเป็นกับดัก", A04_RULES,
    "## Paraphrase ที่พบบ่อย\n\n| บทความ | คำถาม |\n|---|---|\n| only a small share | uncommon |\n| expensive and uses a lot of energy | costly and energy-intensive |\n| nearly | almost |\n| up to | as many as |\n\n## ข้อ NOT\n\nติ๊กตัวเลือกที่เจอในบทความออกทีละตัว ตัวที่เหลือคือคำตอบ",
    ["หา paraphrase แทนคำเดียวกัน", "ข้อ matching scan ชื่อก่อน"])
A05_SHEET = lesson_sheet("A05", "คำศัพท์วิชาการ (Academic Word List)", "**หลักคิด:** คำศัพท์วิชาการราว 570 กลุ่มคำ (AWL) พบบ่อยในบทความทุกสาขา และใช้ในงานเขียนได้คะแนน Lexical Resource", A05_RULES,
    "## 20 คำที่ต้องรู้ก่อน\n\nanalyse · approach · assess · concept · consist · data · define · establish · evidence · factor · indicate · involve · method · occur · percent · period · require · significant · source · trend\n\n## รูปคำ\n\n| กริยา | คำนาม | คุณศัพท์ |\n|---|---|---|\n| analyse | analysis | analytical |\n| signify | significance | significant |\n| demonstrate | demonstration | demonstrative |",
    ["จำ 20 คำแรก", "ดูตำแหน่งในประโยคก่อนเลือกรูปคำ"])


def vid(code, title, topic_rows, demo):
    rows = [("0:00–0:40", "Hook", f"\"{title}\"", "ชื่อบท")] + topic_rows + [("8:30–9:00", "สรุป + งานต่อไป", "\"ทำแบบฝึก แล้ว Mini Test\"", "ปุ่ม \"เริ่มแบบฝึก\"")]
    return video(code, title, 9, rows, demo)


A02_VIDEO = vid("A02", "Skim, Scan และ Headings ให้ทันเวลา", [("0:40–3:30", "Skimming และ headings (RD1, RD3)", "อ่านประโยคแรกของย่อหน้าบทความ Urban Heat Islands", "บทความ + ไฮไลต์"), ("3:30–5:30", "Scanning (RD2)", "หาตัวเลขและชื่อเมือง", "วงตัวเลข"), ("5:30–8:30", "สาธิต 3 ข้อ", "ดูด้านล่าง", "ตัวจับเวลา")],
    "**heading B:** \"ย่อหน้า B พูดถึงวัสดุและตึกสูง = สาเหตุ → **Why cities hold heat** ส่วน 7°C เป็นแค่รายละเอียดในย่อหน้า A\"\n\n**scan:** \"หา °C ในบทความ มี 7°C กับ 2°C อ่านประโยครอบ ๆ ตอบ **up to 7°C**\"\n\n**purpose:** \"A–C ปัญหา D ทางแก้ → **To explain a problem and some possible solutions**\"")
A03_VIDEO = vid("A03", "True, False หรือ Not Given ตัดสินใน 3 ขั้น", [("0:40–3:00", "3 ขั้นตัดสิน (TF1–TF3)", "เทียบประโยคบทความกับข้อความ", "ตารางเทียบ"), ("3:00–5:30", "คำบอกปริมาณ", "all, only, some, may", "วงคำ"), ("5:30–8:30", "สาธิต 3 ข้อ", "ดูด้านล่าง", "ตัวจับเวลา")],
    "**False:** \"*Everyone in Europe welcomed coffee* แต่บทความบอก *some religious leaders criticised* → **False**\"\n\n**Not Given:** \"*Coffee was first grown commercially in Ethiopia* บทความบอกแค่ first used → **Not Given**\"\n\n**True:** \"*almost 670,000* = *nearly 670,000* → **True**\"")
A04_VIDEO = vid("A04", "Summary และ Matching: ล่า Paraphrase", [("0:40–3:00", "Summary completion (SC1)", "หาย่อหน้า เลือกคำที่เข้าทั้งความหมายและไวยากรณ์", "บทสรุปมีช่องว่าง"), ("3:00–5:00", "Matching (SC2)", "scan ชื่อแล้วอ่านประโยคเดียวกัน", "ไฮไลต์ชื่อ"), ("5:00–8:30", "Paraphrase + สาธิต (SC3)", "ดูด้านล่าง", "ตารางคำ")],
    "**summary:** \"*only a small share of employees* → **uncommon**\"\n\n**matching:** \"หาชื่อ Nicholas Bloom อ่านประโยคเดียวกัน → less likely to quit\"\n\n**NOT:** \"ติ๊ก dirty containers, mixed plastics, combined materials ออก เหลือ **too expensive to collect**\"")
A05_VIDEO = vid("A05", "คำศัพท์วิชาการ 20 คำแรก และรูปคำ", [("0:40–3:30", "กริยาและคำนามวิชาการ (AV1, AV2)", "20 คำแรกพร้อมตัวอย่าง", "การ์ดคำ"), ("3:30–5:30", "คำเชื่อมและ hedging (AV3)", "however / therefore / appear to", "ลูกศรความสัมพันธ์"), ("5:30–8:30", "รูปคำ + สาธิต (AV4)", "ดูด้านล่าง", "ตารางรูปคำ")],
    "**evidence:** \"evidence นับไม่ได้ ไม่เติม s → **There is strong evidence**\"\n\n**However:** \"ประโยคแรกบอกข้อดี ประโยคหลังบอกข้อจำกัด → **However**\"\n\n**significant:** \"was + statistically + ___ ต้องเป็นคุณศัพท์ → **significant**\"")


def main():
    kp_set("AB-001", [["rd", "การอ่าน"], ["vc", "คำศัพท์วิชาการ"], ["wr", "ภาษาสำหรับเขียน"]],
           [("vc", DIAG_VC), ("wr", DIAG_WR)], [("rd", "article", "Urban Gardens", GARDEN, DIAG_RD)], 30, 17,
           {"mode": "pass", "title": "แบบวัดพื้นฐาน ไปเรียนต่อ", "src": "abroad-test", "goal": "เรียนต่อต่างประเทศ",
            "bar": "ไปเรียนต่อ · แบบวัดพื้นฐาน 24 ข้อ 30 นาที · พร้อมเริ่ม 17 ข้อ",
            "note": "ข้อสอบชุดนี้ EZPZ แต่งขึ้นใหม่ เป็นแนว IELTS Academic (อ่าน คำศัพท์ ภาษาสำหรับเขียน) ไม่ใช่ข้อสอบจริงของ IELTS และไม่ใช่การประเมิน band score",
            "pass_head": "พร้อมเตรียม IELTS 6.0+ แล้ว", "pass_advice": "เริ่มคอร์สได้เลย เน้นบทของหมวดที่ได้ % ต่ำสุดในตาราง",
            "near_head": "ใกล้พร้อมแล้ว", "near_advice": "เรียนตามลำดับ A02–A05 ก่อน แล้วค่อยต่อส่วนฟังและเขียน",
            "low_head": "ควรปูพื้นก่อน", "low_advice": "แนะนำ TOEIC Booster หรือคอร์สมหาวิทยาลัย (อ่านบทความยาว) ก่อน แล้วค่อยกลับมาคอร์สนี้",
            "near_from": 12, "error_note": "ข้อสอบ 24 ข้อคลาดเคลื่อนได้ประมาณ ±3 ข้อ",
            "lessons": {"rd": "A02, A03, A04", "vc": "A05", "wr": "A09, A10"}}, 4001, "free_abroad")
    write_lesson("A01", None, A01_SHEET, A01_VIDEO)
    for code, rules, sheet, vidx, P, M, seed in (("A02", A02_RULES, A02_SHEET, A02_VIDEO, A02_P, A02_M, 402),
                                                ("A03", A03_RULES, A03_SHEET, A03_VIDEO, A03_P, A03_M, 403),
                                                ("A04", A04_RULES, A04_SHEET, A04_VIDEO, A04_P, A04_M, 404)):
        write_lesson(code, rules, sheet, vidx,
                     reading_set(f"ABR-{code}-P", code, P, "untimed practice: 2 passages, 10 items, explanation after each item", seed),
                     reading_set(f"ABR-{code}-M", code, M, RMINI, seed + 100))
    write_lesson("A05", A05_RULES, A05_SHEET, A05_VIDEO,
                 sentence_set("ABR-A05-P", "A05", "vocabulary", A05_P, PRAC, 405), sentence_set("ABR-A05-M", "A05", "vocabulary", A05_M, MINI8, 505))


if __name__ == "__main__":
    main()
