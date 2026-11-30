"""Exam tricks: which shortcut solves an item, written for that item in Thai.

trick_for(item) -> {"id": "WF-N", "text": "...", "structure": True/False} or None
  structure=True means the item can be answered from sentence structure / answer-type alone,
  without translating the options (the "ไม่ต้องแปล" tricks). False = the trick narrows the search
  but the meaning still decides.

Usage: python tools/tricks.py            -> coverage table per Part / section + 3 samples per trick id
       python tools/tricks.py --md       -> same table as Markdown (pasted into course/exam-tricks.md)
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---------- word lists ----------
DET = {"a", "an", "the", "my", "your", "his", "her", "its", "our", "their", "this", "that", "these", "those",
       "each", "every", "any", "some", "no", "another", "many", "much", "several", "all", "more", "most"}
PREP = {"of", "for", "in", "on", "at", "with", "about", "without", "by", "from", "to", "into", "after", "before",
        "during", "upon", "regarding", "despite", "toward", "towards", "through", "throughout", "under", "over"}
MODAL = {"will", "would", "can", "could", "should", "must", "may", "might", "to", "please", "not", "cannot", "shall", "did", "does", "do"}
BE = {"is", "are", "was", "were", "be", "been", "being", "become", "became", "remain", "remains", "remained",
      "seem", "seems", "seemed", "look", "looks", "stay", "stays", "feel", "appear", "appears", "very", "so", "too", "more", "most", "quite", "extremely"}
SUBORD = {"although", "though", "even though", "because", "since", "while", "whereas", "unless", "if", "once", "until",
          "as soon as", "before", "after", "when", "whenever", "so that", "in case", "provided that", "as long as", "now that", "as if", "even if"}
PREP_CONN = {"despite", "in spite of", "because of", "due to", "owing to", "during", "instead of", "in addition to",
             "regardless of", "prior to", "following", "according to", "thanks to", "except for", "excluding", "including"}
ADV_CONN = {"however", "therefore", "moreover", "furthermore", "otherwise", "nevertheless", "consequently", "instead",
            "in addition", "as a result", "for example", "meanwhile", "besides", "thus", "nonetheless", "in fact", "accordingly"}
PAIRS = [("either", "or"), ("neither", "nor"), ("both", "and"), ("not only", "but also"), ("between", "and"), ("whether", "or")]
PRON = {
    "i": "subj", "you": "subj?", "he": "subj", "she": "subj", "we": "subj", "they": "subj", "it": "subj?",
    "me": "obj", "him": "obj", "us": "obj", "them": "obj",
    "my": "poss", "your": "poss", "his": "poss?", "her": "poss?", "our": "poss", "their": "poss", "its": "poss",
    "mine": "pposs", "yours": "pposs", "hers": "pposs", "ours": "pposs", "theirs": "pposs",
    "myself": "refl", "yourself": "refl", "himself": "refl", "herself": "refl", "ourselves": "refl", "themselves": "refl", "itself": "refl", "yourselves": "refl",
}
REL = {"who", "whom", "whose", "which", "where", "that", "when", "what"}
TIME_WORDS = [
    (r"\b(since \w+|for (the past|the last|over )?\w+ (years|months|weeks|days)|already|so far|recently|over the past)\b", "perfect", "present perfect (has/have + V3)"),
    (r"\bby the time\b|\bby (next|the end of)\b", "perfect_future", "will have + V3 หรือ had + V3 ตามเวลา"),
    (r"\b(yesterday|last (week|month|year|night|tuesday|monday|wednesday|thursday|friday|quarter|spring|summer|fall|winter)|\w+ ago|in (19|20)\d\d)\b", "past", "อดีต (V2 / was-were)"),
    (r"\b(next (week|month|year|monday|tuesday|wednesday|thursday|friday|quarter|spring)|tomorrow|upcoming|soon|later this)\b", "future", "อนาคต (will / be going to)"),
    (r"\b(usually|every (day|week|month|morning|year|monday|tuesday|wednesday|thursday|friday|weekend)|always|often|regularly|each (day|week|month))\b", "habit", "present simple (V1 / V-s)"),
    (r"\b(now|currently|at the moment|right now|at present)\b", "progressive", "present continuous (is/are + V-ing)"),
]
ADV_SUF = ("ly",)
NOUN_SUF = ("tion", "sion", "ment", "ness", "ity", "ance", "ence", "ancy", "ency", "ship", "ism", "ist", "ee", "ees")
ADJ_SUF = ("ive", "ful", "ous", "able", "ible", "less", "ic", "ical", "ary", "ent", "ant", "al")
ADJ_LY = {"friendly", "costly", "likely", "timely", "lively", "early", "daily", "weekly", "monthly", "yearly", "lonely", "orderly"}
NOUN_AL = {"approval", "proposal", "arrival", "renewal", "removal", "rental", "referral", "withdrawal", "survival", "potential", "professional", "individual", "principal", "original", "manual", "official", "criminal"}
NOUN_ANT = {"assistant", "applicant", "consultant", "participant", "accountant", "attendant", "occupant", "resident", "student", "president", "agent", "client", "patient", "component", "document", "department", "management", "payment"}

LETTERS = "ABCDE"
DEGREE = {"very", "so", "too", "more", "most", "quite", "extremely", "highly", "less", "least", "fairly", "rather", "increasingly", "relatively"}
BE_VERB = BE - DEGREE
PREP_TO = {"due", "according", "prior", "owing", "thanks", "addition", "related", "committed", "forward", "devoted", "dedicated", "close", "similar", "access", "contribute", "contributed", "respond", "responded"}


def has_clause(after):
    seg = re.split(r"[,.;]", after, maxsplit=1)[0].lower()
    return bool(re.search(r"\b(is|are|was|were|has|have|had|will|can|could|would|should|must|do|does|did|be)\b|\b\w+ed\b", seg))


def words(s):
    return re.findall(r"[A-Za-z']+", s.lower())


def pos_of(w):
    w = w.lower().strip()
    if " " in w:
        return None
    if w in ADJ_LY:
        return "adj"
    if w.endswith(ADV_SUF):
        return "adv"
    if w in NOUN_AL or w in NOUN_ANT:
        return "noun"
    if w.endswith(NOUN_SUF) or (w.endswith(("er", "or")) and len(w) > 5 and not w.endswith(("ever", "over", "ther"))):
        return "noun"
    if w.endswith(ADJ_SUF):
        return "adj"
    if w.endswith("ing"):
        return "ing"
    if w.endswith("ed") or w.endswith("en"):
        return "ed"
    return None


def word_family(opts):
    """Options look like forms of one word (analyze / analysis / analytical / analyst)."""
    ws = [o.lower() for o in opts]
    if any(" " in w for w in ws) or len(ws) < 3:
        return False
    stem = min(len(w) for w in ws)
    common = 0
    for i in range(stem):
        if len({w[i] for w in ws}) == 1:
            common += 1
        else:
            break
    suffixed = sum(pos_of(w) is not None or w.endswith("s") for w in ws)
    return (common >= 4 or (common >= 3 and stem <= 6)) and common / stem >= 0.5 and suffixed >= 1


BE_FORMS = {"is", "are", "was", "were", "be", "been", "being", "has", "have", "had", "having", "do", "does", "did"}
GER_VERBS = {"enjoy", "avoid", "consider", "recommend", "recommends", "recommended", "suggest", "suggested", "finish", "finished", "keep",
             "mind", "postpone", "delay", "include", "includes", "risk", "practice", "involve", "involves", "spend", "spent"}
QUANT = {"every", "each", "all", "many", "several", "much", "few", "little", "a few", "a little", "both", "some", "any", "most"}


def verb_root(o):
    w = re.sub(r"^((to|will|would|has|have|had|is|are|was|were|be|been|being|not)\s+)+", "", o.lower()).split()
    if not w:
        return ""
    w = w[-1]
    for suf in ("ing", "ied", "ies", "ed", "es", "s", "d", "e"):
        if w.endswith(suf) and len(w) - len(suf) >= 2:
            return w[: len(w) - len(suf)][:4]
    return w[:4]


def verb_family(opts):
    ws = [o.lower() for o in opts]
    if sum(w in BE_FORMS for w in ws) >= 3:
        return True
    roots = Counter(verb_root(o) for o in opts)
    return roots.most_common(1)[0][1] >= 3 and any(" " in w or w.endswith(("ing", "ed", "s")) for w in ws)


def blank_ctx(stem):
    a, _, b = stem.partition("______")
    pw, nw = words(a), words(b)
    return (pw[-1] if pw else ""), (pw[-2] if len(pw) > 1 else ""), (nw[0] if nw else ""), b.strip()[:1], a, b


def others(opts, key, pred):
    """Letters of the wrong options matching pred(option text)."""
    return [LETTERS[i] for i, o in enumerate(opts) if i != key and pred(o)]


def fmt(ls):
    return ", ".join(f"({x})" for x in ls)


# ---------- sentence (Part 5, ก.พ. grammar/vocab) ----------
def sentence_trick(it, opts, key):
    stem = it.get("stem", "")
    k = opts[key]
    kl = k.lower()
    prev, prev2, nxt, punct, before, after = blank_ctx(stem) if "______" in stem else ("", "", "", "", "", "")
    low = stem.lower()

    # paraphrase items: "sentence" = ______
    if stem.startswith('"') and '" =' in stem:
        return {"id": "VOC-PARA", "structure": False,
                "text": "ข้อ paraphrase: อย่าเลือกตัวที่มีคำซ้ำกับประโยคต้นฉบับ ข้อสอบชอบเปลี่ยนคำแต่คงความหมาย อ่านประโยคต้นให้จบแล้วหาตัวที่พูดเรื่องเดียวกันด้วยคำอื่น"}
    if "closest in meaning" in low:
        return {"id": "VOC-SUB", "structure": False,
                "text": f"แทนค่า: เอาแต่ละตัวเลือกใส่แทนคำที่ถาม แล้วอ่านทั้งประโยค ตัวที่ความหมายยังเหมือนเดิมคือคำตอบ ({k})"}
    if "opposite in meaning" in low:
        return {"id": "VOC-ANT", "structure": False,
                "text": "คำตรงข้าม: ตัวลวงที่พบบ่อยคือคำที่ความหมายไปทางเดียวกับคำที่ถาม ตัดตัวที่ 'เหมือน' ก่อน แล้วหาตัวที่ 'กลับด้าน'"}

    # pairs: either...or, neither...nor, both...and, not only...but also, between...and
    for first, second in PAIRS:
        if kl == second and re.search(rf"\b{first}\b", before.lower()):
            return {"id": "PAIR", "structure": True,
                    "text": f"คำคู่: เห็น '{first}' ก่อนช่อง → ต้องตามด้วย '{second}' ไม่ต้องแปลเลย"}
        if kl == first and re.search(rf"\b{second}\b", after.lower()):
            return {"id": "PAIR", "structure": True,
                    "text": f"คำคู่: หลังช่องมี '{second}' → คู่ของมันคือ '{first}' ไม่ต้องแปลเลย"}
    if re.search(r"\b(neither\b.*\bnor|either\b.*\bor)\b", low) and kl in {"is", "are", "was", "were", "has", "have"}:
        return {"id": "SVA-NEAR", "structure": True,
                "text": "neither A nor B / either A or B: กริยาตามคำนามตัวที่อยู่ใกล้ช่องที่สุด ดูแค่คำก่อนกริยาว่าเอกพจน์หรือพหูพจน์"}

    # pronoun case set
    oset = [o.lower() for o in opts]
    if sum(o in PRON for o in oset) >= 3:
        role = PRON.get(kl, "")
        if role.endswith("?") and role.startswith("subj") and (prev in PREP or (prev and prev not in DET and prev not in {"and", "but", "so", "because", "that", "if", "when"} and nxt in DET | {"a", "an"})):
            role = "obj"
        wrong = fmt(others(opts, key, lambda o: True))
        if role.startswith("poss"):
            return {"id": "PRON-POSS", "structure": True,
                    "text": f"ช่องอยู่หน้าคำนาม '{nxt}' → ต้องเป็นคำแสดงความเป็นเจ้าของ (my/his/her/their/its) ตัด {wrong} เหลือ {k}"}
        if role == "obj":
            return {"id": "PRON-OBJ", "structure": True,
                    "text": f"ช่องอยู่หลัง{'บุพบท' if prev in PREP else 'กริยา'} '{prev}' → ต้องเป็นกรรม (me/him/her/us/them) ตัด {wrong} เหลือ {k}"}
        if role.startswith("subj"):
            return {"id": "PRON-SUBJ", "structure": True,
                    "text": f"ช่องอยู่หน้ากริยา '{nxt}' และไม่มีประธาน → ต้องเป็นประธาน (I/he/she/we/they) ตัด {wrong} เหลือ {k}"}
        if role == "refl":
            return {"id": "PRON-REFL", "structure": True,
                    "text": f"{'by + ' if prev == 'by' else ''}-self: {'by oneself = ทำเอง' if prev == 'by' else 'ประธานกับกรรมเป็นคนเดียวกัน หรือประโยคครบแล้วเติมเพื่อเน้น'} → ใช้ {k}"}
        if role == "pposs":
            return {"id": "PRON-PPOSS", "structure": True,
                    "text": f"ช่องไม่มีคำนามตามหลัง ใช้แทน 'ของ...' ทั้งก้อน → mine/yours/hers/theirs ({k})"}

    # relative pronoun set
    if sum(o in REL for o in oset) >= 3 and kl in REL:
        why = {"who": f"ข้างหน้าเป็นคน ('{prev}') และหลังช่องเป็นกริยาทันที → who",
               "which": f"ข้างหน้าเป็นสิ่งของ ('{prev}'){' มีคอมมาคั่น' if prev and before.rstrip().endswith(',') else ''} → which (หลังคอมมาใช้ that ไม่ได้)",
               "whose": "หลังช่องเป็นคำนามทันที (ของใคร) → whose",
               "whom": "หลังช่องมีประธานใหม่ หรืออยู่หลังบุพบท → whom",
               "where": "ข้างหน้าเป็นสถานที่ และหลังช่องเป็นประโยคครบ → where",
               "that": "ไม่มีคอมมาคั่น ใช้แทน who/which ได้",
               "when": "ข้างหน้าเป็นเวลา → when", "what": "ไม่มีคำนามข้างหน้าให้ขยาย → what (= the thing that)"}[kl]
        return {"id": "REL", "structure": True, "text": f"ประพันธสรรพนาม: {why}"}

    # connector: clause vs noun phrase, or ; however,
    kn = kl.rstrip(",")
    if kn in SUBORD or kn in PREP_CONN or kn in ADV_CONN:
        cats = {"sub": [o for o in opts if o.lower() in SUBORD], "prep": [o for o in opts if o.lower() in PREP_CONN],
                "adv": [o for o in opts if o.lower().rstrip(",") in ADV_CONN]}
        if kn in ADV_CONN and (before.rstrip().endswith(";") or before.rstrip().endswith(".") or after.startswith(",")):
            return {"id": "CONN-ADV", "structure": len(cats["adv"]) == 1,
                    "text": f"ช่องอยู่หลัง ; หรือขึ้นประโยคใหม่ และตามด้วยคอมมา → ต้องเป็นคำเชื่อมแบบ however/therefore"
                            + (f" มีตัวนี้ตัวเดียวคือ {k}" if len(cats['adv']) == 1 else " แล้วดูความหมาย: ขัดแย้ง = however, ผลลัพธ์ = therefore, เพิ่มเติม = moreover")}
        if kn in {"until", "since", "before", "after", "once", "following"} and not has_clause(after):
            return {"id": "CONN-MEAN", "structure": False,
                    "text": f"'{k}' ใช้ได้ทั้งหน้าคำนามและหน้าประโยค โครงสร้างช่วยไม่พอ ต้องดูความหมาย: until = จนกว่า/จนถึง, since = ตั้งแต่, by = ภายใน"}
        if kn in SUBORD and cats["prep"]:
            same = len(cats["sub"]) == 1
            return {"id": "CONN-CLAUSE", "structure": same,
                    "text": f"หลังช่องเป็นประโยคที่มีกริยา → ต้องใช้คำเชื่อม (although/because/unless) ตัด {', '.join(cats['prep'])} ที่ตามด้วยคำนามได้อย่างเดียว"
                            + ("" if same else " แล้วเลือกตามความหมาย: ขัดแย้ง/เหตุผล/เงื่อนไข")}
        if kn in PREP_CONN and cats["sub"]:
            same = len(cats["prep"]) == 1
            return {"id": "CONN-NOUN", "structure": same,
                    "text": f"หลังช่องเป็นแค่คำนาม ไม่มีกริยา → ต้องใช้บุพบท (despite/because of/due to) ตัด {', '.join(cats['sub'])} ที่ต้องตามด้วยประโยค"
                            + ("" if same else " แล้วเลือกตามความหมาย")}
        meaning = {"although": "ขัดแย้ง", "though": "ขัดแย้ง", "even though": "ขัดแย้ง", "despite": "ขัดแย้ง", "in spite of": "ขัดแย้ง",
                   "because": "เหตุผล", "since": "เหตุผล/ตั้งแต่", "because of": "เหตุผล", "due to": "เหตุผล",
                   "unless": "ถ้าไม่", "if": "ถ้า", "in case": "เผื่อ", "so that": "เพื่อที่จะ", "until": "จนกว่า", "once": "ทันทีที่"}.get(kn)
        if meaning:
            return {"id": "CONN-MEAN", "structure": False,
                    "text": f"ตัวเลือกเป็นคำเชื่อมชนิดเดียวกันหมด ต้องดูความสัมพันธ์ 2 ส่วนของประโยค: ส่วนนี้คือ '{meaning}' → {k}"}

    # verb forms of one verb (tense / voice / infinitive / agreement)
    # quantifiers: every/each + singular, many/several + plural, much/little + uncountable
    if sum(o in QUANT for o in oset) >= 3 and kl in QUANT:
        rule = {"every": "เอกพจน์", "each": "เอกพจน์", "many": "พหูพจน์", "several": "พหูพจน์", "few": "พหูพจน์", "a few": "พหูพจน์",
                "both": "พหูพจน์ 2 อย่าง", "all": "พหูพจน์/นับไม่ได้", "much": "นามนับไม่ได้", "little": "นามนับไม่ได้", "a little": "นามนับไม่ได้"}.get(kl, "")
        return {"id": "QUANT", "structure": True,
                "text": f"ดูคำนามหลังช่อง '{nxt}': every/each + เอกพจน์, many/several/few + พหูพจน์, much/little + นามนับไม่ได้ → ที่นี่เป็น{rule} → {k}"}
    nonverb = sum(pos_of(o) in ("noun", "adj", "adv") or (o.lower().endswith("s") and pos_of(o[:-1]) == "noun") for o in opts)
    verbish = 3 if verb_family(opts) and pos_of(k) not in ("noun", "adj", "adv") and nonverb <= 1 else 0
    if prev in DET | {"new", "old", "annual", "other", "senior", "current", "local"} or (prev == "to" and prev2 in PREP_TO):
        verbish = 0  # a/the/all/new ___ : a noun or adjective slot, not a verb
    beforms = sum(o in BE_FORMS for o in oset) >= 3
    if verbish >= 3 or it.get("question_type") in ("tense_voice_agreement", "passive", "tense", "conditional", "agreement"):
        if beforms and kl in BE_FORMS and not re.search(r"\b(neither|either)\b", low):
            sing = kl in {"is", "was", "has", "does"}
            hint = " (Each of / One of / The number of → เอกพจน์, A number of → พหูพจน์)" if re.search(r"\b(each|one|number) of\b", low) else ""
            return {"id": "SVA", "structure": True,
                    "text": f"ตัวเลือกเป็น is/are/has/have ปนกัน = ข้อประธาน-กริยา หาประธานตัวจริง (ข้ามวลี of... ที่คั่นกลาง){hint} → {'เอกพจน์ ใช้ is/has' if sing else 'พหูพจน์ ใช้ are/have'} = {k}"}
        if prev in MODAL and " " not in kl and not kl.endswith(("ing", "ed")):
            return {"id": "VERB-BASE", "structure": True,
                    "text": f"หลัง '{prev}' (will/can/should/must/please/to) → กริยาช่อง 1 ไม่เติมอะไร ตัดตัวที่มี -s/-ed/-ing เหลือ {k}"}
        if "would have" in kl:
            return {"id": "VERB-IF3", "structure": True,
                    "text": "if + had V3 (หรือขึ้นต้นด้วย Had ...) = เรื่องที่ไม่ได้เกิดในอดีต → would have + V3"}
        if re.match(r"^(was|were) \w+ing$", kl):
            return {"id": "VERB-PCONT", "structure": True,
                    "text": "มีเหตุการณ์ V2 มาแทรก (when ... went / the phone rang) หรือมี while → เหตุการณ์ที่กำลังเกิดอยู่ใช้ was/were + V-ing"}
        if re.search(r"\b(when|once|after|before|until|as soon as)\s+(\S+\s+){0,3}$", before.lower()) and "will" not in kl and " " not in kl and not kl.endswith("ing") and prev not in {"before", "after"}:
            return {"id": "VERB-TCLAUSE", "structure": True,
                    "text": "ประโยคบอกเวลา (when/once/after/before/as soon as) ใช้ present แม้จะหมายถึงอนาคต ตัดตัวที่มี will ทิ้ง → " + k}
        if kl.endswith(("ed", "ing")) and " " not in kl and prev in BE_VERB | DEGREE and nxt != "to" and not re.search(r"\b(since|last|yesterday|ago|next|tomorrow)\b", low):
            return {"id": "WF-ED", "structure": True,
                    "text": f"หลัง be/very: คน/สิ่งที่ 'รู้สึก' หรือ 'ถูกทำให้' ใช้ -ed (disappointed, impressed), สิ่งที่ 'ทำให้รู้สึก' ใช้ -ing (exciting) → {k}"}
        if kl.endswith("ed") and " " not in kl and prev in BE_VERB and nxt == "to":
            return {"id": "VERB-PASS", "structure": True,
                    "text": f"be + V3 + to: is expected to / is required to / is scheduled to → {k} (passive ตายตัว)"}
        if re.search(r"\bif\b", before.lower()) and not re.search(r"\b(will|would)\b", kl):
            return {"id": "VERB-IF1", "structure": True,
                    "text": "if + present → will: ช่องอยู่ในประโยค if ส่วนอีกฝั่งมี will → ใช้ present (V1/V-s) ตัดตัวที่มี will ทิ้งได้เลย"}
        if re.search(r"\bif\b", low) and "will" in kl:
            return {"id": "VERB-IF1", "structure": True, "text": "ประโยค if ใช้ present แล้ว → อีกฝั่งใช้ will + V1"}
        if re.search(r"\bif\b", low) and "would" in kl:
            return {"id": "VERB-IF2", "structure": True, "text": "if + V2 (อดีต) → would + V1"}
        if kl.startswith("to "):
            return {"id": "VERB-TO", "structure": True,
                    "text": f"หลัง '{prev}' ต้องตามด้วย to + V1 (expect/plan/decide/hire...เพื่อ) ตัดตัวที่ไม่มี to"
                            + (" และประธานเป็นผู้ถูกกระทำ → to be + V3" if kl.startswith("to be ") else "")}
        passive = bool(re.match(r"^(is |are |was |were |be |been |being |has been |have been |will be |had been |is being |are being )\S*(ed|en|wn|ld|ght|id|ne)$", kl)) and nxt not in DET
        voice = " และประธานเป็นผู้ถูกกระทำ (หลังช่องไม่มีกรรม) → รูป passive be + V3" if passive else ""
        for rx, tag, what in TIME_WORDS:
            m = re.search(rx, low)
            if m:
                cue = " ".join(low[m.start():].split()[:3]).strip(",.") if m.group(0).startswith(("since", "for")) else m.group(0)
                return {"id": "VERB-TIME", "structure": True,
                        "text": f"หาคำบอกเวลา: '{cue}' → {what}{voice} ตัดตัวเลือกที่ tense ไม่ตรงได้เลย ไม่ต้องแปลประโยค"}
        if kl.endswith("ing") and " " not in kl and (prev in PREP or any(prev.startswith(g[:5]) for g in GER_VERBS)):
            return {"id": "VERB-ING", "structure": True,
                    "text": f"หลัง '{prev}' ({'บุพบท' if prev in PREP else 'กริยาที่ตามด้วย -ing เช่น enjoy/avoid/consider/recommend'}) → ใช้ V-ing ตัดตัวเลือก to + V1 และ V1/V3 เหลือ {k}"}
        if passive:
            return {"id": "VERB-PASS", "structure": True,
                    "text": f"หลังช่องไม่มีกรรม (คำนาม) ตามมา{' แต่มี by...' if 'by' in after.lower().split()[:2] else ''} และประธานเป็นผู้ถูกกระทำ → passive (be + V3) ตัดตัวเลือก active ทิ้ง เหลือ {k}"}
        if kl in {"is", "are", "was", "were", "has", "have", "does", "do"} or (kl.endswith("s") and not kl.endswith("ss")):
            sing = kl in {"is", "was", "has", "does"} or (kl.endswith("s") and kl not in {"is", "was", "has", "does"})
            return {"id": "SVA", "structure": True,
                    "text": "หาประธานตัวจริง (ข้ามวลี of... / ที่คั่นกลาง) แล้วดูว่าเอกพจน์หรือพหูพจน์ → "
                            + ("เอกพจน์ ใช้ is/has/V-s" if sing else "พหูพจน์ ใช้ are/have/V1") + f" = {k}"}
        if kl in {"are", "have", "were", "do"} or (verb_family(opts) and " " not in kl and not kl.endswith(("ing", "ed")) and any(o.lower() == kl + "s" or o.lower() == kl + "es" for o in opts)):
            return {"id": "SVA", "structure": True,
                    "text": f"หาประธานตัวจริง แล้วดูว่าเอกพจน์หรือพหูพจน์ → พหูพจน์ ใช้ are/have/V1 = {k}"}
        return {"id": "VERB-FORM", "structure": False,
                "text": "ตัวเลือกเป็นกริยาตัวเดียวกันคนละรูป: ดูคำบอกเวลา, ประธานเป็นผู้กระทำหรือถูกกระทำ, และประธานเอกพจน์/พหูพจน์"}

    # word forms
    if word_family(opts):
        p = pos_of(k)
        if p is None and kl.endswith("s") and (pos_of(kl[:-1]) == "noun" or kl.endswith(("ions", "ments", "ances", "ences"))):
            p = "noun"
        wrongs = fmt(others(opts, key, lambda o: True))
        if any(o.lower().endswith("est") for o in opts) and (kl.endswith(("er", "est")) or kl.startswith(("more ", "most "))):
            return {"id": "WF-COMP", "structure": True,
                    "text": f"ตัวเลือกมี -er / -est: เห็น than → ใช้ -er (more), เห็น the ... of/in/ever → ใช้ -est (most) → {k}"}
        if prev == "to" and prev2 in PREP_TO:
            p = p or "noun"
        if prev in MODAL and p not in ("noun", "adj", "adv") and not (prev == "to" and prev2 in PREP_TO):
            return {"id": "WF-V", "structure": True,
                    "text": f"หลัง '{prev}' ต้องเป็นกริยาช่อง 1 → ตัดคำนาม คุณศัพท์ และ -ly ({wrongs}) เหลือ {k}"}
        if p == "adv":
            spot = ("ระหว่าง be กับ V3" if prev in BE and pos_of(nxt) == "ed" else
                    "หน้าคุณศัพท์ '" + nxt + "'" if pos_of(nxt) == "adj" or nxt in {"high", "low", "large", "small", "good", "new", "easy", "fast", "late", "early", "successful", "important"} else
                    "ระหว่าง will กับกริยา" if prev in MODAL else "ขยายกริยา")
            return {"id": "WF-ADV", "structure": True,
                    "text": f"ประโยคครบแล้ว (มีประธาน กริยา) ช่องอยู่{spot} → ต้องเป็นคำวิเศษณ์ลงท้าย -ly ตัด {wrongs} เหลือ {k}"}
        if p == "ing" and nxt and nxt not in PREP and prev in DET:
            return {"id": "WF-ED", "structure": True,
                    "text": f"หน้าคำนาม '{nxt}' ต้องเป็นคำขยาย: สิ่งที่ 'ทำให้รู้สึก' ใช้ -ing, คนที่ 'รู้สึก' ใช้ -ed → {k}"}
        if p == "adj" and prev in DEGREE | BE_VERB:
            pass  # handled by the adjective branch below
        elif p == "noun" or (prev in (DET - {"more", "most"}) | PREP and nxt in PREP | {""} | {"and", "or"}):
            why = f"หลัง '{prev}'" + (f" และก่อน '{nxt}'" if nxt else "")
            return {"id": "WF-N", "structure": True,
                    "text": f"{why} → ต้องเป็นคำนาม (ลงท้าย -tion/-ment/-ance/-ity/-er...) ตัด {wrongs} เหลือ {k}"
                            + (" ถ้ามีคำนาม 2 ตัว คนกับสิ่ง ดู a/an หรือกริยาว่าเข้ากับอะไร" if sum(pos_of(o) == 'noun' for o in opts) > 1 else "")}
        if p == "ed" and prev in BE_VERB and nxt == "to":
            return {"id": "VERB-PASS", "structure": True,
                    "text": f"be + V3 + to: is expected to / is required to / is scheduled to → {k} (passive ตายตัว)"}
        if p is None and pos_of(nxt) == "noun" and prev not in MODAL:
            p = "adj"
        if p == "adj" or (prev in BE and p is None):
            spot = (f"หลัง '{prev}' (be/become/remain/seem)" if prev in BE_VERB else
                    f"หลังคำบอกระดับ '{prev}'" if prev in DEGREE or prev.endswith("ly") else
                    f"หน้าคำนาม '{nxt}'" if nxt and nxt not in PREP and nxt not in {"and", "or"} else "ตำแหน่งขยายคำนาม/หลัง be")
            return {"id": "WF-ADJ", "structure": True,
                    "text": f"ช่องอยู่{spot} → ต้องเป็นคุณศัพท์ (-ive/-ful/-ous/-able/-al) ตัด {wrongs} เหลือ {k}"}
        if p == "ing" and prev in PREP:
            return {"id": "WF-GER", "structure": True, "text": f"หลังบุพบท '{prev}' ถ้าเป็นกริยาต้องเติม -ing → {k}"}
        if p == "ed" and nxt and nxt not in PREP and prev not in BE:
            return {"id": "WF-ED", "structure": True,
                    "text": f"ช่องอยู่หน้าคำนาม '{nxt}' → ใช้ V3 (-ed) เป็นคุณศัพท์ = 'ที่ถูก...แล้ว' (detailed report, increased demand) ตัดคำนาม กริยา และ -ly เหลือ {k}"}
        if p == "ed":
            return {"id": "WF-ED", "structure": True,
                    "text": f"-ed กับ -ing: คน/สิ่งที่ 'ถูกทำให้' ใช้ -ed, ตัวที่ 'ทำให้เกิด' ใช้ -ing → {k}"}
        return {"id": "WF-POS", "structure": True,
                "text": "ตัวเลือกเป็นคำเดียวกันคนละชนิด: ดูคำหน้าและหลังช่อง หน้าคำนาม=คุณศัพท์, หลัง a/the=คำนาม, ประโยคครบแล้ว=-ly, หลัง will/to=กริยา"}

    # prepositions
    if all(len(o.split()) <= 2 for o in opts) and sum(o.lower() in PREP | {"among", "between", "until", "since", "within", "beside", "beyond", "across", "toward"} for o in opts) >= 3:
        if kl == "between" and " and " in after.lower():
            return {"id": "PAIR", "structure": True, "text": "หลังช่องมี A and B → between ... and ไม่ต้องแปล"}
        tm = re.search(r"\b(\d{1,2}(:\d\d)?\s?(a\.m\.|p\.m\.)|monday|tuesday|wednesday|thursday|friday|saturday|sunday|january|february|march|april|may|june|july|august|september|october|november|december|\d{4}|morning|afternoon|evening|weekend)(?!\w)", after.lower())
        if kl in {"at", "on", "in"} and tm:
            return {"id": "PREP-TIME", "structure": True,
                    "text": f"บุพบทบอกเวลา: at + เวลา/นาฬิกา, on + วัน/วันที่, in + เดือน/ปี/ช่วงเช้า-บ่าย หลังช่องคือ '{tm.group(0)}' → {k}"}
        if kl in {"by", "until"}:
            return {"id": "PREP-BY", "structure": False,
                    "text": "by = ก่อนหรือภายในเวลานั้น (ทำครั้งเดียวให้เสร็จ เช่น submit by Friday) / until = ต่อเนื่องไปจนถึง (stay open until 9)"}
        if kl == "during" and "while" in oset:
            return {"id": "CONN-NOUN", "structure": True, "text": "หลังช่องเป็นคำนาม (ช่วงเวลา) → during ตัด while ที่ต้องตามด้วยประโยค"}
        return {"id": "PREP-MEAN", "structure": False,
                "text": f"บุพบท: ดูคำนามหลังช่อง '{nxt}' และคำก่อนช่อง ว่าเป็นคู่คำที่ใช้ด้วยกันบ่อย (collocation) ไหม"}

    # vocabulary: same part of speech, meaning decides; still give the collocation clue
    if nxt in PREP and it.get("question_type") in ("vocabulary_collocation", "context", None):
        return {"id": "VOC-COLL", "structure": False,
                "text": f"ตัวเลือกเป็นชนิดเดียวกัน ต้องรู้ความหมาย แต่ดูบุพบทหลังช่อง '{nxt}' ช่วยได้ คำที่ใช้คู่กับ '{nxt}' คือ {k}"}
    return {"id": "VOC-MEAN", "structure": False,
            "text": "ตัวเลือกเป็นคำชนิดเดียวกัน โครงสร้างช่วยไม่ได้ ต้องรู้ความหมาย: อ่านคำรอบช่อง 3-4 คำ (คำนาม/กริยาที่มาคู่กัน) แล้วเดาจากคู่คำ"}


# ---------- listening and reading groups ----------
WH = {"wh_where": ("Where", "สถานที่ (in/at/on the..., next to...)"), "wh_when": ("When", "เวลา (at 3, next week, after lunch)"),
      "wh_who": ("Who", "คนหรือตำแหน่ง/แผนก (Ms. Lee, the manager, accounting)"), "wh_why": ("Why", "เหตุผล (because..., to + V1)"),
      "wh_what": ("What", "ฟังคำนามหลัง What ให้ทัน เช่น What time → เวลา"), "wh_how": ("How", "How long → ระยะเวลา, How much → ราคา, How did... like → ความเห็น")}
STOP = {"the", "and", "you", "your", "for", "this", "that", "with", "are", "was", "were", "have", "has", "will", "what", "when",
        "where", "who", "why", "how", "did", "does", "don't", "didn't", "can", "could", "would", "should", "about", "there", "they", "from", "it's", "i'm", "yes", "not"}


def echo_traps(prompt, opts, key):
    pw = {w for w in words(prompt) if len(w) >= 4 and w not in STOP}
    out = []
    for i, o in enumerate(opts):
        if i == key:
            continue
        hit = [w for w in words(o) if w in pw]
        if hit:
            out.append((LETTERS[i], hit[0]))
    return out


def response_trick(it, opts, key, prompt):
    qt = it.get("question_type", "")
    traps = echo_traps(prompt, opts, key)
    trap = (" · ตัวลวง: " + ", ".join(f"({L}) ทวนคำ '{w}' จากคำถาม" for L, w in traps) + " คำที่ได้ยินซ้ำมักผิด") if traps else ""
    if qt in WH:
        w, ans = WH[qt]
        return {"id": "P2-WH", "structure": True,
                "text": f"ฟังคำแรกให้ขาด '{w}' → คำตอบต้องเป็น{ans} ตัดคำตอบ Yes/No ทิ้งทันที{trap}"}
    if qt == "choice":
        return {"id": "P2-CHOICE", "structure": True, "text": f"คำถามแบบ A or B: คำตอบมักเลือกอย่างใดอย่างหนึ่ง, เลือกทั้งคู่/ไม่เอาเลย, หรือ 'whichever' ไม่ตอบ Yes/No{trap}"}
    if qt == "request_offer_suggestion":
        return {"id": "P2-REQ", "structure": True, "text": f"ขอร้อง/เสนอ/ชวน (Could you / Why don't we / Would you like): คำตอบคือรับ-ปฏิเสธ (Sure, I'd be happy to / Sorry, I'm busy){trap}"}
    if qt == "statement":
        return {"id": "P2-STATE", "structure": False, "text": f"ประโยคบอกเล่า: ไม่มีคำถามให้จับ คำตอบมักเป็นการตอบสนองหรือเสนอทางแก้ ไม่ใช่ข้อมูลตรง ๆ ตัดตัวที่ทวนคำก่อน{trap}"}
    if qt in ("yes_no", "negative_or_tag"):
        return {"id": "P2-YN", "structure": False, "text": f"Yes/No: คำตอบที่ถูกบ่อยครั้งไม่มี Yes/No แต่ตอบอ้อม (I'll check / It's on your desk) Didn't you...? ตอบเหมือน Did you...?{trap}"}
    if qt == "function":  # ก.พ. conversation
        p = prompt.lower()
        rules = [("would you mind", "Would you mind...? ถามว่า 'รังเกียจไหม' → อนุญาตต้องตอบ No / Not at all ตอบ Yes = ไม่อนุญาต"),
                 ("thank", "ตอบคำขอบคุณ: You're welcome / It was my pleasure / Don't mention it (Never mind ใช้ตอบคำขอโทษ)"),
                 ("how about", "How about / Why don't we = ชวน → ตอบรับ That sounds good / Good idea หรือปฏิเสธสุภาพ"),
                 ("i'm afraid", "I'm afraid = 'เสียใจที่ต้องบอกว่า' (ไม่ใช่กลัว) คนที่ต้องการคุยด้วยไม่ว่าง → ขอฝากข้อความ / โทรกลับ"),
                 ("i'd like to", "ลูกค้าบอกความต้องการ → เจ้าหน้าที่ตอบรับและบอกขั้นตอนต่อไป (กรอกแบบฟอร์ม / ขอเอกสาร)"),
                 ("sorry", "ตอบคำขอโทษ: That's all right / Never mind / No problem")]
        for kw, t in rules:
            if kw in p:
                return {"id": "CONV-SET", "structure": True, "text": t + trap}
        return {"id": "CONV-FIT", "structure": False, "text": "อ่านประโยคถัดจากช่องด้วย คำตอบต้องต่อกับทั้งก่อนและหลัง" + trap}
    return None


def photo_trick(it, opts, key):
    qt = it.get("question_type", "")
    being = [LETTERS[i] for i, o in enumerate(opts) if i != key and re.search(r"\bis being|are being\b", o.lower())]
    if qt.startswith("object") and being:
        return {"id": "P1-BEING", "structure": True,
                "text": f"ภาพไม่มีคน → ตัด {fmt(being)} ที่ใช้ is/are being + V3 (ต้องมีคนกำลังทำอยู่) ใช้ has been / is + V3 (สภาพ) แทน"}
    if qt.startswith("object"):
        return {"id": "P1-OBJ", "structure": False, "text": "ภาพสิ่งของ: ฟังคำบอกตำแหน่ง (on/next to/in a row/stacked) และสภาพ ตัดตัวที่พูดถึงคนหรือการกระทำ"}
    nouns = "ตัดตัวที่พูดถึงของที่ไม่มีในภาพ"
    return {"id": "P1-VERB", "structure": False, "text": f"ภาพคน: ฟังกริยา -ing ให้ตรงกับท่าทาง (holding ≠ putting on) {nouns} และระวังคำที่ฟังคล้ายกัน"}


CONV_TYPE = {
    "gist": ("GROUP-GIST", "ใจความ/ใครพูด/ที่ไหน: คำตอบอยู่ 2-3 ประโยคแรก ฟังศัพท์เฉพาะอาชีพหรือสถานที่"),
    "detail": ("GROUP-DETAIL", "รายละเอียด: ขีดคำสำคัญในคำถามก่อนฟัง/อ่าน คำตอบมักเป็นคำที่ถูกเปลี่ยน (paraphrase) ไม่ใช่คำเดิม"),
    "graphic": ("GROUP-GRAPHIC", "ข้อกราฟิก: ตัวเลือกคือข้อมูลคอลัมน์หนึ่ง ให้ฟัง/หาข้อมูลอีกคอลัมน์ที่ไม่อยู่ในตัวเลือก แล้วเทียบแถว"),
    "implied_meaning": ("GROUP-IMPLY", "ความหมายแฝง: อย่าแปลตรงตัว ดูว่าพูดประโยคนั้นเพื่อทำอะไร (ปฏิเสธ ขอโทษ เสนอ) จากประโยคก่อนหน้า"),
    "next_action": ("GROUP-NEXT", "จะทำอะไรต่อ: คำตอบอยู่ช่วงท้าย ฟัง I'll / Let me / I'm going to"),
    "next_action_request": ("GROUP-NEXT", "ขอให้ทำ/ทำต่อ: คำตอบอยู่ท้ายทอล์ก ฟัง Please / Remember to / Be sure to"),
    "reason_problem": ("GROUP-PROB", "ปัญหา/เหตุผล: ฟังคำว่า but, unfortunately, the problem is, because"),
    "suggestion_request": ("GROUP-SUGG", "ขอ/แนะนำ: ฟัง Could you / Why don't you / You should ของผู้พูดคนที่คำถามระบุ"),
    "purpose": ("GROUP-PURP", "จุดประสงค์: อยู่ต้นทอล์ก/ย่อหน้าแรก ฟัง I'm calling to / I'd like to / This is to inform"),
    "speaker_or_audience": ("GROUP-GIST", "ใคร/ที่ไหน: ฟังศัพท์เฉพาะในช่วงแรก (passengers → สนามบิน, shoppers → ห้าง)"),
    "main_idea_purpose": ("READ-PURP", "จุดประสงค์/ใจความหลัก: อ่านหัวเรื่องและ 2 ประโยคแรก ตัดตัวเลือกที่เป็นแค่รายละเอียดย่อย"),
    "purpose_kp": ("READ-PURP", "จุดประสงค์: อ่านหัวเรื่องและย่อหน้าแรก ตัดตัวเลือกที่เป็นแค่รายละเอียด"),
    "audience": ("READ-WHO", "เขียนถึงใคร: ดู To: / Dear / คำเรียกในบรรทัดแรก"),
    "inference": ("READ-INFER", "อนุมาน (most likely / suggested): คำตอบไม่เขียนตรง ๆ แต่ต้องมีประโยคในบทความรองรับ ตัดตัวที่ 'ฟังดูสมเหตุผล' แต่ไม่มีในบทความ"),
    "not_true": ("READ-NOT", "ข้อ NOT: หา 3 ตัวเลือกที่มีอยู่จริงในบทความแล้วตัดทิ้ง ตัวที่เหลือคือคำตอบ ไม่ต้องหาตัวที่ 'ผิด' ตรง ๆ"),
    "vocabulary_in_context": ("READ-VOCAB", "คำในบริบท: เอาตัวเลือกใส่แทนในประโยค อย่าเลือกความหมายที่พบบ่อยที่สุดของคำ ข้อสอบมักใช้ความหมายรอง"),
    "word_in_context": ("READ-VOCAB", "คำในบริบท: เอาตัวเลือกใส่แทนในประโยคเดิมแล้วอ่าน ตัวที่ความหมายไม่เปลี่ยนคือคำตอบ"),
    "sentence_position": ("READ-POS", "วางประโยค: หาคำโยง this/these/such/also/however/then ในประโยคที่ให้มา แล้วหาตำแหน่งที่มีสิ่งนั้นอยู่ก่อนหน้า"),
    "cross_reference": ("READ-CROSS", "โยง 2 เอกสาร: คำถามมีชื่อคน/รหัส/วันที่ ให้หาในเอกสารหนึ่งแล้วไปเทียบอีกเอกสาร (มักเป็นตาราง/ฟอร์ม)"),
    "writer_intent": ("READ-IMPLY", "ผู้เขียนหมายถึงอะไร (แชต): อ่านข้อความก่อนหน้า 1-2 ข้อความ ประโยคนั้นตอบสนองอะไร"),
    "sentence_insertion": ("P6-INSERT", "เติมประโยคใน Part 6: อ่านประโยคก่อน-หลังช่อง หาสรรพนาม/คำเชื่อมที่โยงกัน ตัดตัวที่พูดเรื่องใหม่ที่ไม่เกี่ยว"),
}


def group_trick(q, opts, key):
    qt = q.get("question_type", "")
    if qt == "purpose" and q.get("section") == "reading":
        qt = "purpose_kp"
    if qt in ("word_form", "pronoun_determiner", "tense_voice_agreement", "conjunction_connector", "preposition", "vocabulary_collocation"):
        t = sentence_trick({"stem": "", "question_type": qt}, opts, key)  # Part 6 blanks: option pattern only
        t["text"] = t["text"].replace("หลัง ''", "ดูคำหน้าช่อง").replace("หน้าคำนาม ''", "หน้าคำนามในบทความ")
        return t
    if qt in CONV_TYPE:
        i, text = CONV_TYPE[qt]
        return {"id": i, "structure": False, "text": text}
    return None


NARROW = {"P1-BEING", "P2-WH", "P2-CHOICE", "P2-REQ"}
MEANING = {"VOC-MEAN", "VOC-COLL", "VOC-PARA", "VOC-SUB", "VOC-ANT", "CONN-MEAN", "PREP-MEAN", "PREP-BY", "VERB-FORM", "CONN-ADV", "CONN-CLAUSE", "CONN-NOUN"}


def trick_for(it, kind=None):
    """it: raw item dict. Adds "level": solve (structure alone answers it), narrow (cuts options without
    translating), meaning (the trick points where to look, the meaning decides), strategy (how to read/listen)."""
    if it.get("trick_th"):  # hand-written trick (GOV-ENG lessons): the author sets the level
        lvl = it.get("trick_level", "solve")
        return {"id": "HAND", "text": it["trick_th"], "structure": lvl == "solve", "level": lvl}
    t = _trick_for(it, kind)
    if t:
        if t["id"] in NARROW:
            t["structure"], t["level"] = False, "narrow"
        else:
            t["level"] = "solve" if t["structure"] else "meaning" if t["id"] in MEANING else "strategy"
    return t


def _trick_for(it, kind=None):
    part = it.get("part")
    if part == 1:
        opts = [it["statements"][k] for k in it["statements"]]
        return photo_trick(it, opts, list(it["statements"]).index(it["key"]))
    if part == 2:
        opts = [it["responses"][k] for k in it["responses"]]
        return response_trick(it, opts, list(it["responses"]).index(it["key"]), it.get("prompt_text", ""))
    opts = [it["options"][k] for k in it["options"]]
    key = list(it["options"]).index(it["key"])
    if it.get("section") == "conversation":
        prompt = it["stem"].split("\n")[0]
        return response_trick(it, opts, key, prompt)
    if "question" in it or kind == "group":
        return group_trick(it, opts, key)
    return sentence_trick(it, opts, key)


# ---------- coverage report ----------
def iter_items():
    files = sorted((ROOT / "items").rglob("*.json")) + sorted((ROOT / "course").rglob("lessons/*/*.json"))
    seen = set()
    for f in files:
        try:
            s = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(s, dict):
            continue
        groups = s.get("conversations") or s.get("talks") or s.get("texts") or s.get("sets") or []
        for it in s.get("items", []):
            if isinstance(it, dict) and "question_type" in it and it["item_id"] not in seen:
                seen.add(it["item_id"]); yield f, it, None
        for g in groups:
            for it in g.get("items", []):
                if "question_type" in it and it["item_id"] not in seen:
                    seen.add(it["item_id"]); yield f, it, "group"


COURSE_OF = [("STR-", "Starter"), ("ST-", "Starter"), ("BST-", "Booster"), ("BT-", "Booster"), ("GOV-", "ก.พ."), ("KP-", "ก.พ."),
             ("UNI-", "มหาวิทยาลัย"), ("UT-", "มหาวิทยาลัย"), ("UA-", "มหาวิทยาลัย"), ("KRU-", "ครูผู้ช่วย"), ("KR-", "ครูผู้ช่วย"), ("JOB-", "Job Ready"), ("JR-", "Job Ready"), ("ABR-", "ไปเรียนต่อ"), ("AB-0", "ไปเรียนต่อ")]
SECTION_TH = {"conversation": "บทสนทนา", "grammar": "ไวยากรณ์", "vocabulary": "คำศัพท์", "reading": "การอ่าน", "qr": "ถาม-ตอบ", "conv": "บทสนทนา",
              "tc": "เติมข้อความ", "rc": "อ่าน", "ls": "ฟัง-พูด", "ra": "อ่าน", "rg": "อ่าน", "rl": "อ่าน", "wt": "เติมข้อความ", "wp": "เรียงประโยค",
              "speaking": "ถาม-ตอบ / บทสนทนา", "linguistics": "สัทศาสตร์/ภาษาศาสตร์", "teaching": "วิธีสอน/การวัดผล",
              "gr": "ไวยากรณ์", "vc": "คำศัพท์", "ph": "สัทศาสตร์/ภาษาศาสตร์", "tm": "วิธีสอน/การวัดผล", "pr": "บทสนทนา", "rd": "การอ่าน", "interview": "สัมภาษณ์", "email": "อีเมล", "cv": "CV", "workplace": "ที่ทำงาน",
              "in": "สัมภาษณ์", "em": "อีเมล", "wp": "ที่ทำงาน", "listening": "การฟัง", "speaking": "การพูด", "wr": "การเขียน", "lconv": "บทสนทนา", "sconv": "บทสนทนา", "writing": "เติมข้อความ", "part5": "Part 5", "part6": "Part 6", "part7": "Part 7"}


def section_of(it):
    """Report row: TOEIC Part n (Foundation and trial / test sets), or course + section / Part for the other courses."""
    course = next((c for p, c in COURSE_OF if it["item_id"].startswith(p)), "TOEIC")
    if course == "TOEIC":
        return f"TOEIC Part {it['part']}"
    if course in ("Starter", "Booster"):
        return f"{course} Part {it['part']}" if it.get("part") else f"{course} {SECTION_TH.get(it.get('section'), it.get('section'))}"
    return f"{course} {SECTION_TH.get(it.get('section'), it.get('section', '?'))}"


def main():
    md = "--md" in sys.argv
    tot, struct, none = Counter(), Counter(), Counter()
    lev = defaultdict(Counter)
    ids = defaultdict(list)
    for f, it, kind in iter_items():
        sec = section_of(it)
        t = trick_for(it, kind)
        tot[sec] += 1
        if not t:
            none[sec] += 1; continue
        struct[sec] += t["structure"]
        lev[sec][t["level"]] += 1
        ids[t["id"]].append((it["item_id"], t["text"]))
    rank = ["TOEIC", "Starter", "Booster", "ก.พ.", "มหาวิทยาลัย"]
    order = sorted(tot, key=lambda s: (next((i for i, c in enumerate(rank) if s.startswith(c)), 9), s))
    if md:
        print("| ส่วน | ข้อ | ตอบได้ไม่ต้องแปล | ตัดตัวเลือกได้ไม่ต้องแปล | ทริคชี้จุด แต่ต้องรู้ความหมาย | ใช้กลยุทธ์อ่าน/ฟัง |")
        print("|---|---|---|---|---|---|")
        pc = lambda s, k: f"{lev[s][k]} ({round(lev[s][k] / tot[s] * 100)}%)" if lev[s][k] else "–"
        for s in order:
            print(f"| {s} | {tot[s]} | {pc(s, 'solve')} | {pc(s, 'narrow')} | {pc(s, 'meaning')} | {pc(s, 'strategy')} |")
        return
    for s in order:
        print(f"{s:22} {tot[s]:4}  structure-only {struct[s]:4} ({round(struct[s] / tot[s] * 100):3}%)  no trick {none[s]}")
    print()
    for i, xs in sorted(ids.items(), key=lambda x: -len(x[1])):
        print(f"== {i} ({len(xs)})")
        for iid, t in xs[:3]:
            print("   ", iid, "|", t[:170])


if __name__ == "__main__":
    main()
