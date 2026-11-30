"""AB-003 version 2: longer recordings (~350 words each, ~700 per Section) and passages (~750-850 words),
closer to real IELTS. Questions, options and keys are unchanged (two distractor notes updated where a
distractor is now mentioned in the audio). Run: python -X utf8 make_abmock_v2.py"""
import json
import make_abmock as m
from make_abmock import Q, NO

m.S1A = [("Agent", "Good afternoon, Greenfield Homestay Services, Sarah speaking. How can I help?"),
         ("Daniel", "Hi. I'm starting a course at Westbridge University next month, and I'd like to find a homestay."),
         ("Agent", "Of course. Let me take some details first. What's your name?"),
         ("Daniel", "It's Daniel Forsythe."),
         ("Agent", "Could you spell the surname for me, please?"),
         ("Daniel", "Sure. F, O, R, S, Y, T, H, E."),
         ("Agent", "Thank you. And what will you be studying?"),
         ("Daniel", "A master's in civil engineering."),
         ("Agent", "Lovely. And when will you arrive in the UK?"),
         ("Daniel", "My flight lands on the twelfth of September. Oh, actually, sorry, I changed it last week. It's the fourteenth now."),
         ("Agent", "The fourteenth of September. I'll put that down. And how long would you like to stay with a family?"),
         ("Daniel", "Well, my course lasts a whole year, but I'd like to start with one term, that's about ten weeks, and then decide whether to move into a flat with some friends."),
         ("Agent", "That's very common. A lot of our students do the same. Now, our homestays range from a hundred and sixty to two hundred and forty pounds a week. Do you have a budget in mind?"),
         ("Daniel", "I was hoping to pay no more than two hundred. My sister stayed with a family in Leeds last year and paid about a hundred and eighty, so I thought that was about right."),
         ("Agent", "That's fine. Most of our families are in that range. Do you have any dietary requirements?"),
         ("Daniel", "I don't eat meat, but I'm happy to eat fish."),
         ("Agent", "So, no meat, but fish is fine. I'll note that down. Do you have any allergies we should know about?"),
         ("Daniel", "Not to food, no. But I'm allergic to cats, so a house without pets would be best."),
         ("Agent", "No pets. OK. And do you smoke?"),
         ("Daniel", "No, I don't."),
         ("Agent", "Good, because none of our families allow smoking in the house.")]
m.S1A_Q[3] = Q("number", 4, "What is the most the student wants to pay per week?", ["£200", "£160", "£240", "£180"],
               "no more than two hundred", ["ราคาต่ำสุดของบริษัท", "ราคาสูงสุดของบริษัท", "เป็นเงินที่พี่สาวจ่าย ไม่ใช่งบของเขา"],
               "no more than = เพดาน ระวังตัวเลขของคนอื่น (my sister ... paid)")
m.S1B = [("Agent", "Right, I have two families near Westbridge that might suit you. The first is the Harper family. They live in Elmwood, which is about twenty-five minutes from the campus by bus."),
         ("Agent", "The second is the Okafor family in Southgate. That's further, around forty minutes, but they have a large garden and two teenage children."),
         ("Daniel", "I think I'd prefer to be closer to the university. I'll have quite a few early lectures."),
         ("Agent", "Then the Harpers would be better. They're a retired couple, and they've hosted students for over ten years. Mr Harper used to be a maths teacher, so he might even help you with your coursework."),
         ("Daniel", "That sounds great. Is there a bus at night? I might be studying late at the library."),
         ("Agent", "Yes, the number nine runs until midnight. A weekly bus pass costs eighteen pounds, and you can buy it on the driver's app."),
         ("Daniel", "And what about meals? Are they included?"),
         ("Agent", "Breakfast and dinner are included from Monday to Friday. At weekends it's breakfast only, but you're welcome to use the kitchen. You can also use the washing machine twice a week."),
         ("Agent", "Now, I should mention our airport pickup service. It isn't included in the weekly price. It's a one-off fee of forty-five pounds."),
         ("Daniel", "Forty-five? That's fine. I'd like to book it, because my flight arrives quite late."),
         ("Agent", "Good. Every room has a desk and Wi-Fi, and bed linen is provided, so you don't need to bring sheets. You will need your own towels, though."),
         ("Daniel", "OK, towels. Got it."),
         ("Agent", "Finally, to confirm the booking, we need a deposit of one week's rent. I'll email you a form this afternoon. Please send it back with a copy of your passport. Then I'll phone the Harpers tomorrow morning to let them know you're coming."),
         ("Daniel", "I will. Thanks very much for your help.")]
m.S1B_Q[4] = Q("next_action", 5, "What will the agent do this afternoon?",
               ["email a booking form", "send a bus timetable", "phone the Harper family", "post a receipt for the deposit"],
               "I'll email you a form this afternoon", [NO, "จะโทรหาครอบครัว Harper พรุ่งนี้เช้า ไม่ใช่บ่ายนี้", NO],
               "this afternoon → ฟังคำกริยาหลัง I'll แล้วเช็กเวลาให้ตรง (tomorrow morning เป็นตัวลวง)")
m.S2A = ["Good morning, everyone, and welcome to Westbridge. My name's Tom, and I'm the student union's welfare officer. I'm going to give you a quick guide to the services you'll use most in your first few weeks.",
         "Let's start with the library. The main library is open twenty-four hours a day during term time, but the help desk is only staffed from nine in the morning until six in the evening. In the exam period, though, the desk stays open until ten at night.",
         "The library has four floors. The ground floor is for group work, so you can talk there, but the third floor is a silent study area, and the staff are quite strict about it. One thing new students often don't realise is that you can borrow laptops from the library for up to four hours at a time. You just need your student card.",
         "Next, the IT centre. You'll get your university email address when you enrol, but you won't be able to log in until you've completed the online safety course. It only takes about twenty minutes, so please do it this week. After that, you can also connect to the campus Wi-Fi network, which covers all the teaching buildings and most of the halls of residence.",
         "Moving on to health. Every student should register with the medical centre, which is next to the sports hall, not in the main building as the old maps show. Registration is free, and you can do it online. There's also a small pharmacy in the same building, which is open until seven on weekdays.",
         "And if you're feeling stressed or homesick, our counselling service is completely confidential. Sessions are free and last about fifty minutes. You can book a session by phone, or simply drop in on Wednesday afternoons, when no appointment is needed."]
m.S2B = ["Now, a few words about getting involved. The sports centre offers a free trial week, so you can try the classes before you buy a membership. A full-year membership costs ninety pounds, but if you join before the end of October, it's only sixty. I'm afraid the swimming pool is closed for repairs until the middle of November, so you won't be able to try that during the trial week.",
         "There are over a hundred and fifty student clubs and societies, from photography to mountain climbing. Joining most of them costs between three and five pounds a year. The Societies Fair takes place next Thursday in the Great Hall, not on Tuesday, as it says in your welcome pack. We had to move it because of a graduation ceremony.",
         "Many of you will want a part-time job. International students on a student visa can usually work up to twenty hours a week during term. The university itself employs a lot of students, in the cafés, the library and the sports centre. The Careers Office runs a jobs board, and I'd strongly recommend going to one of their CV workshops first, because local employers expect a particular style of CV.",
         "Finally, money. If you have unexpected financial problems, the university has a hardship fund. You don't have to pay this money back, but you'll need to show bank statements from the last three months. Applications go through the Student Money Advice team, who are on the ground floor of the union building.",
         "Right, that's all from me. Next, Professor Clarke will talk to you about academic writing."]
m.S3A = [("Tutor", "So, Maya, Leo, how's your project on community gardens going?"),
         ("Maya", "Quite well, I think. We've decided to focus on how gardens affect people's wellbeing, rather than on food production. There's already a lot of research on how much food they produce."),
         ("Tutor", "Good, that's a sensible choice. How are you collecting your data?"),
         ("Leo", "We were going to use an online questionnaire, but then we realised that many of the gardeners are elderly and don't use the internet much. So we're doing face-to-face interviews at three gardens instead."),
         ("Tutor", "That will take longer, but the data will be much richer. Did you get approval from the ethics committee?"),
         ("Maya", "Yes, in October. Everyone we talk to signs a consent form first, and we record the interviews on a phone and type them up afterwards."),
         ("Leo", "The typing takes ages, to be honest. One interview can take two hours to type up."),
         ("Tutor", "It always does. How many people have you interviewed so far?"),
         ("Maya", "Eighteen. We're aiming for thirty in total."),
         ("Tutor", "And what have you found?"),
         ("Leo", "The most surprising thing was that people hardly mentioned the fresh food. What they talked about most was meeting their neighbours, the social side of it. One man told us he'd lived on the same street for twenty years and only got to know the people next door through the garden."),
         ("Maya", "Yes, and several people said gardening had helped them recover after an illness, which we hadn't expected at all."),
         ("Tutor", "Interesting. Have you thought about the limitations of your study?"),
         ("Maya", "Well, the people we interviewed had all chosen to join a garden, so they probably had positive attitudes already."),
         ("Tutor", "Exactly. That's an important point to include in your discussion section. You might also compare your findings with the national survey on wellbeing that came out last spring.")]
m.S3B = [("Tutor", "Now, your presentation is on the twenty-third. How are you dividing up the work?"),
         ("Leo", "I'll present the methods and the results, and Maya will do the introduction and the conclusion."),
         ("Maya", "Actually, Leo, I think it'd be better if I did the results. I did most of the analysis, so I know the numbers better."),
         ("Leo", "Fair point. Then I'll do the introduction and the methods."),
         ("Tutor", "Good. What about visuals?"),
         ("Maya", "We'd like to use photos of the gardens, but some of the people we interviewed didn't want to be photographed."),
         ("Tutor", "Then use photos of the plants and the spaces, without people. You'll also need a chart for your interview results. A bar chart would be clearer than a pie chart here, because you're comparing several themes. And keep the slides simple. I'd say no more than twelve in total."),
         ("Leo", "OK. How long should the presentation be?"),
         ("Tutor", "Fifteen minutes, plus five minutes for questions. Most groups go over time, so practise with a timer at least twice. You can book Room 4B in the library if you want somewhere quiet to rehearse."),
         ("Maya", "Will the other students ask questions, or just you?"),
         ("Tutor", "Both. The audience usually asks about methods, so, Leo, be ready for that."),
         ("Leo", "And in the conclusion, should we make recommendations?"),
         ("Tutor", "Yes, one or two practical ones would be good, for example for the city council, which pays for some of these gardens. Just be careful not to claim more than your data can show."),
         ("Maya", "We were thinking of suggesting that doctors could recommend gardening to patients who live alone."),
         ("Tutor", "That's an interesting idea. Present it as something for future research, though, not as a firm conclusion."),
         ("Maya", "Should we give out a printed summary?"),
         ("Tutor", "There's no need for paper handouts. Just upload your slides to the course website afterwards.")]
m.S4A = ["Today I'd like to talk about bioluminescence, the ability of living things to produce light. On land it's quite rare; fireflies are probably the best-known example. But in the deep ocean, it's the rule rather than the exception.",
         "People have noticed glowing seas for thousands of years. Sailors described waves that seemed to burn with a cold fire, and the Greek philosopher Aristotle wrote about fish that gave off light. But it's only in the last fifty years or so, with deep-sea submarines and better cameras, that we've begun to understand how common it really is.",
         "Below about two hundred metres, very little sunlight reaches the water, and below a thousand metres, there's none at all. Scientists estimate that around seventy-five percent of the animals living between two hundred and a thousand metres below the surface can produce light.",
         "So how does it work? The light comes from a chemical reaction. A substance called luciferin reacts with oxygen, and the reaction is controlled by an enzyme. Interestingly, very little heat is produced, which is why it's sometimes called cold light.",
         "The colour of the light is usually blue or green. The reason is simple: blue-green light travels furthest in seawater, while red light is absorbed within the first few metres. In fact, most deep-sea animals can't see red light at all.",
         "Now, not every animal makes its own light. Some, such as certain squid, keep bacteria in special organs, and it's the bacteria that glow. The squid provides food and shelter, and in return it gets light. It's a classic example of a partnership that benefits both sides."]
m.S4B = ["Let's move on to why animals produce light. There are three main uses. The first is finding food. The anglerfish, for example, has a glowing lure that hangs in front of its mouth and attracts smaller fish. In the darkness, the prey swims towards the light, and by the time it sees the anglerfish, it's too late.",
         "The second is defence. Some shrimp, when they're attacked, release a cloud of glowing liquid, rather like an octopus releasing ink, which confuses the predator while the shrimp escapes.",
         "The third, and perhaps the cleverest, is camouflage. Many fish have lights on their bellies. When a predator looks up from below, the fish's shape would normally show up against the light coming from the surface. By matching that light, the fish becomes almost invisible. This is known as counter-illumination.",
         "I should add that on land, light is often used to attract a partner. Male fireflies, for instance, flash in patterns that are particular to their species. In the sea, though, this use seems to be less common, or perhaps we just haven't observed it yet.",
         "Finally, a word on why this matters to us. Bioluminescent proteins have become important tools in medical research. One of them, taken originally from a jellyfish, led to a Nobel Prize in 2008. Scientists attach these proteins to cells, such as cancer cells, so they can watch how those cells grow and spread.",
         "And looking ahead, some researchers are even experimenting with glowing trees as a form of street lighting, although I have to say that is still a very long way from being practical."]

m.P1 = m.P1.replace(
    "ended its last sleeper trains in 2016, arguing that the service had been losing money for years.",
    "ended its last sleeper trains in 2016, arguing that the service had been losing money for years. It was a sad end for a form of travel that, at its peak in the 1970s, had linked almost every major European capital, with private compartments and dining cars that many passengers still remember fondly. By the 1990s, however, passenger numbers had been falling for some time.").replace(
    "and the company has since ordered new trains.",
    "and the company has since ordered new trains. ÖBB's managers argued that the routes could make money if they were run as a single network across several countries rather than as separate national services, and they kept their early costs low by buying second-hand carriages.").replace(
    "to use the idea in their advertising.",
    "to use the idea in their advertising. Surveys carried out by rail operators suggest that younger travellers in particular are willing to accept a longer journey if it reduces their environmental impact.").replace(
    "can be more valuable than a shorter journey time.",
    "can be more valuable than a shorter journey time. Families with small children also appreciate being able to move around, eat together and sleep during the journey, which is impossible on a plane.").replace(
    "reopened the Paris to Nice route in 2021 after a gap of four years.",
    "reopened the Paris to Nice route in 2021 after a gap of four years. In 2020, Austria, Germany, Switzerland and France had also signed an agreement to develop new international night routes, including connections between Paris, Berlin and Vienna.").replace(
    "need special, more costly locomotives.",
    "need special, more costly locomotives. Some operators also report that it is difficult to find enough trained staff who are willing to work overnight.").replace(
    "night trains will struggle to compete on price.",
    "night trains will struggle to compete on price. Booking can be another obstacle: many international night trains cannot be booked through a single website, and passengers sometimes have to buy separate tickets for different parts of the same journey.")
m.P2 = m.P2.replace(
    "who recorded temperatures in and around London.",
    "who recorded temperatures in and around London. Howard noticed that a thermometer in the centre of the city regularly showed higher readings than one placed a few kilometres away in the fields, and he published his observations in a book in 1818.").replace(
    "add heat of their own.",
    "add heat of their own. Even the shape of streets matters: in narrow streets lined with tall buildings, sometimes called urban canyons, sunlight is reflected back and forth between the walls, so more of its energy is absorbed before it can escape.").replace(
    "happen faster in warm conditions.",
    "happen faster in warm conditions. The effects are not shared equally, either. Poorer neighbourhoods often have fewer trees and more crowded housing, and their residents are less likely to be able to afford air conditioning, so they tend to suffer most during heatwaves.").replace(
    "complained about glare from the brighter roads.",
    "complained about glare from the brighter roads. Similar programmes are now being tested in cities in Japan, India and southern Europe, where white-painted houses have helped to keep buildings cool for centuries.").replace(
    "without structural work.",
    "without structural work. Some cities have nevertheless set ambitious targets. Melbourne, for example, aims to increase tree cover in its public spaces from 22 per cent to 40 per cent by 2040.").replace(
    "block as little breeze as possible.",
    "block as little breeze as possible. Medellín, in Colombia, offers another example: since 2016 the city has planted 'green corridors' of trees and plants along its busiest roads and streams, which officials say have lowered temperatures along these routes by around 2°C.")
m.P3 = m.P3.replace(
    "choose one language and abandon the other.",
    "choose one language and abandon the other. Some educators even warned that children who heard two languages at home would become confused and never speak either of them properly.").replace(
    "particularly those that required mental flexibility.",
    "particularly those that required mental flexibility. Peal and Lambert suggested that having two ways of describing the world might give children a more flexible approach to thinking in general, although they could not yet explain how this might work.").replace(
    "sorting cards by one rule and then switching to another.",
    "sorting cards by one rule and then switching to another. Brain-imaging studies seemed to support the idea, showing that some of the same brain areas are active both when bilinguals switch between languages and when people perform non-verbal tasks that require control.").replace(
    "keep functioning despite damage.",
    "keep functioning despite damage. Later studies in India and Canada reported similar delays, and many newspapers began to present bilingualism as a kind of protection against ageing.").replace(
    "studies that find a positive effect are more likely",
    "studies that find a positive effect are more likely").replace(
    "conditions. Critics",
    "conditions. Supporters of the bilingual advantage have responded that many of the negative studies used tasks that were too easy to reveal any differences between groups. Critics").replace(
    "may therefore hide real differences.",
    "may therefore hide real differences. For this reason, some researchers now argue that the useful question is not whether bilinguals have an advantage, but which kinds of language experience, if any, are linked to which skills.")

m.LISTEN = [("Section 1", "conv", "S1A", m.S1_SPK, m.S1A, m.S1A_Q), ("Section 1", "conv", "S1B", m.S1_SPK, m.S1B, m.S1B_Q),
            ("Section 2", "talk", "S2A", m.S2_SPK, m.S2A, m.S2A_Q), ("Section 2", "talk", "S2B", m.S2_SPK, m.S2B, m.S2B_Q),
            ("Section 3", "conv", "S3A", m.S3_SPK, m.S3A, m.S3A_Q), ("Section 3", "conv", "S3B", m.S3_SPK, m.S3B, m.S3B_Q),
            ("Section 4", "talk", "S4A", m.S4_SPK, m.S4A, m.S4A_Q), ("Section 4", "talk", "S4B", m.S4_SPK, m.S4B, m.S4B_Q)]
m.READ = [("Passage 1", m.P1_TITLE, m.P1, m.P1_Q), ("Passage 2", m.P2_TITLE, m.P2, m.P2_Q), ("Passage 3", m.P3_TITLE, m.P3, m.P3_Q)]

if __name__ == "__main__":
    before = json.loads((m.ROOT / "items" / "abroad" / "AB-003.json").read_text(encoding="utf-8"))
    m.main()
    out = m.ROOT / "items" / "abroad" / "AB-003.json"
    d = json.loads(out.read_text(encoding="utf-8"))
    d["version"] = 2
    d["note"] += " Version 2 (2026-11-29): recordings ~700 words per Section and passages ~750-850 words, closer to real IELTS length."
    qs = lambda x: [(q["item_id"], q["question"], q["options"], q["key"]) for g in x["conversations"] + x["talks"] + x["sets"] for q in g["items"]]
    assert qs(before) == qs(d), "questions/keys changed"
    out.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for g in d["conversations"] + d["talks"]:
        sc = g["script"]
        print(g.get("conv_id") or g.get("talk_id"), sum(len((x["text"] if isinstance(x, dict) else x).split()) for x in sc), "words")
