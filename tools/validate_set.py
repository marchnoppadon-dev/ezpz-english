"""Validate an EZPZ item set against the blueprint.

Usage: python tools/validate_set.py items/part5/P5-001.json [more files...]
Exit code 1 if any ERROR is found. WARN lines are for the human reviewer.
"""
import json
import sys
from collections import Counter
from pathlib import Path

REQUIRED = ["item_id", "part", "skill", "question_type", "difficulty_level", "cefr",
            "domain", "key", "distractor_types", "rationale_th", "distractor_notes_th",
            "status", "pool"]
DISTRACTOR_CODES = {"sound_alike", "repeated_word", "association", "wrong_q_type",
                    "wrong_speaker", "mentioned_not_answer", "wrong_time", "too_broad",
                    "too_narrow", "word_form", "grammar", "meaning", "collocation",
                    "not_in_stimulus", "contradiction"}
DOMAINS = {"office_meetings", "office_facilities", "hr_recruiting", "finance_budget",
           "purchasing_orders", "manufacturing", "marketing_sales", "travel_hotels",
           "dining_catering", "housing_property", "health_clinic", "technology_it",
           "entertainment_community", "customer_service", "shipping_logistics"}
# Per 30 items (Part 5 blueprint)
PART5_MIX = {"word_form": 9, "tense_voice_agreement": 5, "preposition": 4,
             "conjunction_connector": 4, "pronoun_determiner": 3, "vocabulary_collocation": 5}
# Per 25 items (Part 2 blueprint); all wh_* types are counted together as "wh"
PART2_MIX = {"wh": 11, "yes_no": 4, "choice": 3, "request_offer_suggestion": 3,
             "statement": 2.5, "negative_or_tag": 2}
PART2_WH = {"wh_who", "wh_what", "wh_when", "wh_where", "wh_why", "wh_how"}
PART2_CORE_TRAPS = {"sound_alike", "repeated_word", "wrong_q_type"}
ACCENTS = {"US", "UK", "AU", "CA"}
DIFF_TARGET = {"easy (1-4)": 0.30, "medium (5-6)": 0.45, "hard (7-9)": 0.25}


def collect_items(node):
    """Find every dict that looks like an item, even inside conversations/texts/sets."""
    found = []
    if isinstance(node, dict):
        if "item_id" in node and "key" in node:
            found.append(node)
        for v in node.values():
            found.extend(collect_items(v))
    elif isinstance(node, list):
        for v in node:
            found.extend(collect_items(v))
    return found


def option_letters(item):
    opts = item.get("options") or item.get("statements") or item.get("responses") or {}
    return opts


def band(level):
    return "easy (1-4)" if level <= 4 else "medium (5-6)" if level <= 6 else "hard (7-9)"


def validate(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    set_id, part = data.get("set_id"), data.get("part")
    items = collect_items(data)
    errors, warns = [], []
    print(f"\n== {path}  (set {set_id}, Part {part}, {len(items)} items)")

    seen = set()
    for it in items:
        iid = it.get("item_id", "?")
        for f in REQUIRED:
            if f not in it:
                errors.append(f"{iid}: missing field '{f}'")
        if iid in seen:
            errors.append(f"{iid}: duplicate item_id")
        seen.add(iid)
        if set_id and not str(iid).startswith(set_id):
            errors.append(f"{iid}: item_id does not start with set_id {set_id}")
        if it.get("domain") not in DOMAINS:
            errors.append(f"{iid}: unknown domain '{it.get('domain')}'")
        lvl = it.get("difficulty_level")
        if not isinstance(lvl, int) or not 1 <= lvl <= 9:
            errors.append(f"{iid}: difficulty_level must be 1-9")

        opts = option_letters(it)
        key = it.get("key")
        n_opts = 3 if part == 2 else 4
        if len(opts) != n_opts:
            errors.append(f"{iid}: expected {n_opts} options, found {len(opts)}")
        if key not in opts:
            errors.append(f"{iid}: key '{key}' is not an option")
        texts = [str(v).strip().lower() for v in opts.values()]
        if len(set(texts)) != len(texts):
            errors.append(f"{iid}: duplicate option text")
        wrong = set(opts) - {key}
        dt = it.get("distractor_types", {})
        dn = it.get("distractor_notes_th", {})
        if set(dt) != wrong:
            errors.append(f"{iid}: distractor_types must label exactly {sorted(wrong)}")
        if set(dn) != wrong:
            errors.append(f"{iid}: distractor_notes_th must cover exactly {sorted(wrong)}")
        for letter, code in dt.items():
            if code not in DISTRACTOR_CODES:
                errors.append(f"{iid}: unknown distractor code '{code}' on {letter}")
        if part == 5 and "______" not in it.get("stem", ""):
            errors.append(f"{iid}: Part 5 stem must contain '______'")
        if part == 2:
            if not it.get("prompt_text"):
                errors.append(f"{iid}: Part 2 item needs prompt_text")
            if not 4 <= len(it.get("prompt_text", "").split()) <= 16:
                warns.append(f"{iid}: prompt is {len(it.get('prompt_text', '').split())} words (spec 5-12)")
            ap, ar = it.get("accent_prompt"), it.get("accent_response")
            if ap not in ACCENTS or ar not in ACCENTS:
                errors.append(f"{iid}: accent_prompt/accent_response must be one of {sorted(ACCENTS)}")
            elif ap == ar:
                warns.append(f"{iid}: prompt and response use the same accent (use two speakers)")
            if not PART2_CORE_TRAPS & set(dt.values()):
                errors.append(f"{iid}: needs at least one of {sorted(PART2_CORE_TRAPS)}")
            if not isinstance(it.get("indirect_key"), bool):
                errors.append(f"{iid}: indirect_key must be true/false")
        if part == 5:
            words = len(it.get("stem", "").split())
            if not 10 <= words <= 27:
                warns.append(f"{iid}: stem is {words} words (spec 12-25)")

    if not items:
        errors.append("no items found")
        return errors, warns

    # Key balance and runs
    keys = [it.get("key") for it in items]
    kc = Counter(keys)
    letters = "ABC" if part == 2 else "ABCD"
    expected = len(items) / len(letters)
    print("Keys:      " + "  ".join(f"{l}={kc.get(l, 0)}" for l in letters))
    for l in letters:
        if abs(kc.get(l, 0) - expected) > max(2, expected * 0.25):
            warns.append(f"key {l} used {kc.get(l, 0)}x (expected about {expected:.0f})")
    run, longest = 1, 1
    for a, b in zip(keys, keys[1:]):
        run = run + 1 if a == b else 1
        longest = max(longest, run)
    if longest > 3:
        errors.append(f"same key {longest} times in a row (max 3)")

    # Difficulty mix
    bc = Counter(band(it.get("difficulty_level", 5)) for it in items)
    print("Difficulty: " + "  ".join(f"{b}={bc.get(b, 0)} ({bc.get(b, 0) / len(items):.0%}, target {t:.0%})"
                                     for b, t in DIFF_TARGET.items()))
    for b, t in DIFF_TARGET.items():
        if abs(bc.get(b, 0) / len(items) - t) > 0.10:
            warns.append(f"difficulty band {b} is off target by more than 10 points")
    levels = [it.get("difficulty_level", 5) for it in items]
    third = max(1, len(levels) // 3)
    if sum(levels[:third]) / third > sum(levels[-third:]) / third:
        warns.append("difficulty does not rise through the set")

    # Question-type mix
    tc = Counter(it.get("question_type") for it in items)
    print("Types:     " + "  ".join(f"{t}={n}" for t, n in tc.most_common()))
    if part == 5:
        scale = len(items) / 30
        for t, n in PART5_MIX.items():
            if abs(tc.get(t, 0) - n * scale) > max(1, n * scale * 0.2):
                warns.append(f"type {t}: {tc.get(t, 0)} (expected about {n * scale:.0f})")
        unknown = set(tc) - set(PART5_MIX)
        for t in unknown:
            errors.append(f"unknown Part 5 question_type '{t}'")

    if part == 2:
        scale = len(items) / 25
        grouped = Counter("wh" if t in PART2_WH else t for t in tc.elements())
        for t, n in PART2_MIX.items():
            if abs(grouped.get(t, 0) - n * scale) > max(1, n * scale * 0.2):
                warns.append(f"type {t}: {grouped.get(t, 0)} (expected about {n * scale:.0f})")
        for t in set(grouped) - set(PART2_MIX):
            errors.append(f"unknown Part 2 question_type '{t}'")
        indirect = sum(1 for it in items if it.get("indirect_key")) / len(items)
        print(f"Indirect:  {indirect:.0%} of keys (target about 35%)")
        if not 0.25 <= indirect <= 0.45:
            warns.append(f"indirect keys at {indirect:.0%} (target 25-45%)")
        ac = Counter()
        for it in items:
            ac.update([it.get("accent_prompt"), it.get("accent_response")])
        print("Accents:   " + "  ".join(f"{a}={ac.get(a, 0)}" for a in sorted(ACCENTS)))
        for a in ACCENTS:
            if abs(ac.get(a, 0) / (2 * len(items)) - 0.25) > 0.08:
                warns.append(f"accent {a} share is {ac.get(a, 0) / (2 * len(items)):.0%} (target about 25%)")

    if part == 1:
        check_part1(data, tc, errors, warns)
    if part == 3:
        check_part3(data, tc, errors, warns)
    if part == 4:
        check_part4(data, tc, errors, warns)
    if part == 6:
        check_part6(data, tc, errors, warns)
    if part == 7:
        check_part7(data, tc, errors, warns)

    # Adjacency checks (grouped Parts check domain adjacency per group instead)
    if part in (1, 2, 5):
        for a, b in zip(items, items[1:]):
            if a.get("domain") == b.get("domain"):
                warns.append(f"{a['item_id']} and {b['item_id']} share domain '{a['domain']}'")
    for a, b, c in zip(items, items[1:], items[2:]):
        if a.get("question_type") == b.get("question_type") == c.get("question_type"):
            warns.append(f"3 '{a['question_type']}' items in a row ending at {c['item_id']}")

    dc = Counter(it.get("domain") for it in items)
    print(f"Domains:   {len(dc)} used; most common: {dc.most_common(3)}")
    return errors, warns


PART1_TYPES = {"person_action": 2, "people_action": 2, "object_state": 1, "object_position": 1}


def check_part1(data, tc, errors, warns):
    items = data.get("items", [])
    for it in items:
        iid = it.get("item_id")
        if len(it.get("photo_brief", "").split()) < 20:
            errors.append(f"{iid}: photo_brief must describe people, action, 2-3 objects and positions (20+ words)")
        if it.get("accent") not in ACCENTS:
            errors.append(f"{iid}: accent must be one of {sorted(ACCENTS)}")
        for letter, s in it.get("statements", {}).items():
            if not 4 <= len(s.split()) <= 13:
                warns.append(f"{iid}: statement {letter} is {len(s.split())} words (spec 6-12)")
    people = tc.get("person_action", 0) + tc.get("people_action", 0)
    objects = tc.get("object_state", 0) + tc.get("object_position", 0)
    print(f"Photos:    with people={people}  objects/scenes={objects}  (spec 4 / 2 per 6)")
    for t in set(tc) - set(PART1_TYPES):
        errors.append(f"unknown Part 1 question_type '{t}'")
    if len(items) == 6 and (people != 4 or objects != 2):
        warns.append("photo mix should be 4 with people, 2 objects or scenes")


PART6_TYPES = {"word_form", "tense_voice_agreement", "preposition", "conjunction_connector",
               "pronoun_determiner", "vocabulary_collocation", "sentence_insertion"}


def check_part6(data, tc, errors, warns):
    texts = data.get("texts", [])
    print(f"Texts:     {len(texts)} (spec 4)  types: {', '.join(t.get('text_type', '?') for t in texts)}")
    if len(texts) != 4:
        warns.append(f"{len(texts)} texts (a full Part 6 has 4)")
    if len({t.get('text_type') for t in texts}) != len(texts):
        warns.append("use a different text_type for each text")
    for t in texts:
        tid = t.get("text_id", "?")
        body = t.get("body", "")
        its = t.get("items", [])
        if len(its) != 4:
            errors.append(f"{tid}: needs exactly 4 blanks")
        blanks = sorted(it.get("blank") for it in its)
        if blanks != [1, 2, 3, 4]:
            errors.append(f"{tid}: blanks must be numbered 1-4, got {blanks}")
        for n in range(1, 5):
            if body.count(f"[{n}]") != 1:
                errors.append(f"{tid}: body must contain marker [{n}] exactly once")
        ins = sum(1 for it in its if it.get("question_type") == "sentence_insertion")
        if ins != 1:
            errors.append(f"{tid}: needs exactly 1 sentence_insertion blank (has {ins})")
        words = len(body.split())
        if not 90 <= words <= 175:
            warns.append(f"{tid}: {words} words (spec 100-150)")
        for it in its:
            if it.get("domain") != t.get("domain"):
                warns.append(f"{it['item_id']}: domain differs from its text")
    for k in set(tc) - PART6_TYPES:
        errors.append(f"unknown Part 6 question_type '{k}'")
    for a, b in zip(texts, texts[1:]):
        if a.get("domain") == b.get("domain"):
            warns.append(f"{a['text_id']} and {b['text_id']} share domain '{a['domain']}'")


# Per 54 items (Part 7 blueprint)
PART7_MIX = {"detail": 19, "main_idea_purpose": 6.5, "inference": 10, "not_true": 4.5,
             "vocabulary_in_context": 4, "writer_intent": 3, "sentence_position": 3, "cross_reference": 5.5}
PART7_LAYOUT = {"single": (10, 29), "double": (2, 10), "triple": (3, 15)}
PART7_NPASS = {"single": 1, "double": 2, "triple": 3}


def check_part7(data, tc, errors, warns):
    sets = data.get("sets", [])
    kinds = Counter(s.get("passage_kind") for s in sets)
    qcount = Counter()
    ptypes = Counter()
    for s in sets:
        gid = s.get("group_id", "?")
        kind = s.get("passage_kind")
        passages = s.get("passages", [])
        its = s.get("items", [])
        qcount[kind] += len(its)
        if kind not in PART7_NPASS:
            errors.append(f"{gid}: passage_kind must be single, double or triple")
            continue
        if len(passages) != PART7_NPASS[kind]:
            errors.append(f"{gid}: a {kind} set needs {PART7_NPASS[kind]} passage(s)")
        lo, hi = (2, 4) if kind == "single" else (5, 5)
        if not lo <= len(its) <= hi:
            errors.append(f"{gid}: {len(its)} questions ({kind} sets take {lo}-{hi})")
        for p in passages:
            ptypes[p.get("passage_type")] += 1
            w = len(p.get("body", "").split())
            if kind == "single" and not 40 <= w <= 300:
                warns.append(f"{gid}: passage is {w} words (single spec 60-300)")
            if kind != "single" and not 40 <= w <= 250:
                warns.append(f"{gid}: passage is {w} words (multi spec 80-250)")
        texts = [p.get("body", "") + " " + p.get("title", "") for p in passages]
        alltext = " ".join(texts)
        for it in its:
            iid, qt, q = it.get("item_id"), it.get("question_type"), it.get("question", "")
            needs = it.get("needs_passages", [])
            if not needs or any(not 1 <= n <= len(passages) for n in needs):
                errors.append(f"{iid}: needs_passages must list passage numbers 1-{len(passages)}")
            if it.get("domain") != s.get("domain"):
                warns.append(f"{iid}: domain differs from its set")
            if qt == "cross_reference" and len(needs) < 2:
                errors.append(f"{iid}: cross_reference must need 2+ passages")
            if qt == "cross_reference" and kind == "single":
                errors.append(f"{iid}: cross_reference only belongs in double/triple sets")
            if qt in ("vocabulary_in_context", "writer_intent"):
                if '"' not in q:
                    errors.append(f"{iid}: {qt} question must quote the word or line")
                else:
                    quoted = q.split('"')[1]
                    if quoted.lower() not in alltext.lower():
                        errors.append(f"{iid}: quoted text not found in passages: \"{quoted}\"")
            if qt == "sentence_position":
                if it.get("options") != {"A": "[1]", "B": "[2]", "C": "[3]", "D": "[4]"}:
                    errors.append(f"{iid}: sentence_position options must be [1]-[4] in order")
                if not any(all(f"[{n}]" in t for n in range(1, 5)) for t in texts):
                    errors.append(f"{iid}: no passage carries the markers [1]-[4]")
    print("Layout:    " + "  ".join(f"{k}={kinds.get(k, 0)} sets/{qcount.get(k, 0)} q" for k in PART7_LAYOUT))
    if sum(qcount.values()) == 54:
        for k, (ns, nq) in PART7_LAYOUT.items():
            if kinds.get(k, 0) != ns or qcount.get(k, 0) != nq:
                warns.append(f"{k}: {kinds.get(k, 0)} sets/{qcount.get(k, 0)} questions (spec {ns}/{nq})")
    for req in ("text_message_chain", "online_chat"):
        if not ptypes.get(req):
            warns.append(f"no {req} passage (required in a full Part 7)")
    scale = sum(tc.values()) / 54
    for k, n in PART7_MIX.items():
        if abs(tc.get(k, 0) - n * scale) > max(2, n * scale * 0.4):
            warns.append(f"type {k}: {tc.get(k, 0)} (expected about {n * scale:.0f})")
    for k in set(tc) - set(PART7_MIX):
        errors.append(f"unknown Part 7 question_type '{k}'")
    for a, b in zip(sets, sets[1:]):
        if a.get("domain") == b.get("domain"):
            warns.append(f"{a['group_id']} and {b['group_id']} share domain '{a['domain']}'")


def check_group_items(its, group, spoken, errors, warns):
    """Graphic and implied-meaning rules shared by Part 3 conversations and Part 4 talks."""
    gid = group.get("conv_id") or group.get("talk_id") or "?"
    graphic = group.get("graphic")
    for it in its:
        q = it.get("question", "")
        if it.get("domain") != group.get("domain"):
            warns.append(f"{it['item_id']}: domain differs from its group")
        if it.get("question_type") == "graphic":
            if not graphic:
                errors.append(f"{it['item_id']}: graphic question but {gid} has no graphic")
            if not q.startswith("Look at the graphic."):
                errors.append(f"{it['item_id']}: graphic question must start with 'Look at the graphic.'")
            cells = {str(cell) for row in graphic.get("rows", []) for cell in row} if graphic else set()
            if not set(it.get("options", {}).values()) <= cells:
                errors.append(f"{it['item_id']}: graphic options must be entries from the graphic")
            if it.get("options", {}).get(it.get("key"), "\0") in spoken:
                errors.append(f"{it['item_id']}: the graphic answer is said aloud, so the graphic isn't needed")
        if it.get("question_type") == "implied_meaning":
            if '"' not in q:
                errors.append(f"{it['item_id']}: implied-meaning question must quote the line")
            else:
                quoted = q.split('"')[1].rstrip(".,?!")
                if quoted.lower() not in spoken.lower():
                    errors.append(f"{it['item_id']}: quoted line is not in the script: \"{quoted}\"")
    if graphic and not any(i.get("question_type") == "graphic" for i in its):
        warns.append(f"{gid}: has a graphic but no graphic question")


# Per 10 talks / 30 items (Part 4 blueprint)
PART4_MIX = {"speaker_or_audience+purpose": 7, "detail": 10, "next_action_request": 7,
             "implied_meaning": 2.5, "graphic": 2.5}
PART4_TALK_TYPES = {"telephone_message": (2, 2), "announcement": (2, 2), "broadcast_news": (1, 2),
                    "advertisement": (1, 1), "tour_guide": (1, 1), "meeting_excerpt": (1, 2),
                    "speaker_introduction": (1, 1)}


def check_part4(data, tc, errors, warns):
    talks = data.get("talks", [])
    print(f"Talks:     {len(talks)} (spec 10)")
    if len(talks) != 10:
        warns.append(f"{len(talks)} talks (a full Part 4 has 10)")
    graphic_sets, accents, genders = 0, Counter(), Counter()
    ttc = Counter(t.get("talk_type") for t in talks)
    for t in talks:
        tid = t.get("talk_id", "?")
        sp = t.get("speaker", {})
        if sp.get("accent") not in ACCENTS or sp.get("gender") not in ("M", "F"):
            errors.append(f"{tid}: speaker needs accent {sorted(ACCENTS)} and gender M/F")
        accents[sp.get("accent")] += 1
        genders[sp.get("gender")] += 1
        if t.get("talk_type") not in PART4_TALK_TYPES:
            errors.append(f"{tid}: unknown talk_type '{t.get('talk_type')}'")
        script = t.get("script", [])
        if not all(isinstance(s, str) for s in script):
            errors.append(f"{tid}: script must be a list of strings")
            continue
        spoken = " ".join(script)
        words = len(spoken.split())
        if not 90 <= words <= 170:
            warns.append(f"{tid}: {words} words (spec 100-160)")
        its = t.get("items", [])
        if len(its) != 3:
            errors.append(f"{tid}: needs exactly 3 questions")
        graphic_sets += bool(t.get("graphic"))
        check_group_items(its, t, spoken, errors, warns)
    print("TalkTypes: " + "  ".join(f"{k}={v}" for k, v in ttc.most_common()))
    if len(talks) == 10:
        for k, (lo, hi) in PART4_TALK_TYPES.items():
            if not lo <= ttc.get(k, 0) <= hi:
                warns.append(f"talk_type {k}: {ttc.get(k, 0)} (spec {lo}-{hi})")
    print(f"Specials:  graphic={graphic_sets} (spec 2-3)  implied={tc.get('implied_meaning', 0)} (spec 2-3)")
    if not 2 <= graphic_sets <= 3:
        warns.append(f"{graphic_sets} graphic talks (spec 2-3)")
    if not 2 <= tc.get("implied_meaning", 0) <= 3:
        warns.append(f"{tc.get('implied_meaning', 0)} implied-meaning questions (spec 2-3)")
    grouped = Counter()
    for k, n in tc.items():
        grouped["speaker_or_audience+purpose" if k in ("speaker_or_audience", "purpose") else k] += n
    scale = sum(tc.values()) / 30
    for k, n in PART4_MIX.items():
        if abs(grouped.get(k, 0) - n * scale) > max(1.5, n * scale * 0.25):
            warns.append(f"type {k}: {grouped.get(k, 0)} (expected about {n * scale:.0f})")
    for k in set(grouped) - set(PART4_MIX):
        errors.append(f"unknown Part 4 question_type '{k}'")
    print("Accents:   " + "  ".join(f"{a}={accents.get(a, 0)}" for a in sorted(ACCENTS))
          + f"   Gender: M={genders.get('M', 0)} F={genders.get('F', 0)}")
    if abs(genders.get("M", 0) - genders.get("F", 0)) > 2:
        warns.append("speaker genders are unbalanced")
    for a, b in zip(talks, talks[1:]):
        if a.get("domain") == b.get("domain"):
            warns.append(f"{a['talk_id']} and {b['talk_id']} share domain '{a['domain']}'")


# Per 13 conversations / 39 items (Part 3 blueprint)
PART3_MIX = {"gist": 10, "detail+reason_problem": 13, "next_action+suggestion_request": 10,
             "implied_meaning": 3, "graphic": 3}
PART3_GROUP = {"detail": "detail+reason_problem", "reason_problem": "detail+reason_problem",
               "next_action": "next_action+suggestion_request",
               "suggestion_request": "next_action+suggestion_request"}


def check_part3(data, tc, errors, warns):
    convs = data.get("conversations", [])
    print(f"Convs:     {len(convs)} (spec 13)")
    if len(convs) != 13:
        warns.append(f"{len(convs)} conversations (a full Part 3 has 13)")
    three, graphic_sets, accents = 0, 0, Counter()
    for c in convs:
        cid = c.get("conv_id", "?")
        labels = {s["label"] for s in c.get("speakers", [])}
        if not 2 <= len(labels) <= 3:
            errors.append(f"{cid}: needs 2-3 speakers")
        three += len(labels) == 3
        for s in c.get("speakers", []):
            if s.get("accent") not in ACCENTS or s.get("gender") not in ("M", "F"):
                errors.append(f"{cid}: speaker {s.get('label')} needs accent {sorted(ACCENTS)} and gender M/F")
            accents[s.get("accent")] += 1
        voices = [(s.get("accent"), s.get("gender")) for s in c.get("speakers", [])]
        if len(set(voices)) != len(voices):
            errors.append(f"{cid}: two speakers share accent+gender, so they would sound identical")
        script = c.get("script", [])
        used = {t.get("speaker") for t in script}
        if used - labels:
            errors.append(f"{cid}: script uses unknown speakers {sorted(used - labels)}")
        if used != labels:
            warns.append(f"{cid}: a listed speaker never talks")
        words = sum(len(t.get("text", "").split()) for t in script)
        if not 4 <= len(script) <= 8:
            warns.append(f"{cid}: {len(script)} turns (spec 4-8)")
        if not 70 <= words <= 150:
            warns.append(f"{cid}: {words} words (spec 80-130)")
        its = c.get("items", [])
        if len(its) != 3:
            errors.append(f"{cid}: needs exactly 3 questions")
        has_graphic = bool(c.get("graphic"))
        graphic_sets += has_graphic
        check_group_items(its, c, " ".join(t.get("text", "") for t in script), errors, warns)
    print(f"Specials:  3-speaker={three} (spec 2)  graphic={graphic_sets} (spec 3)  "
          f"implied={tc.get('implied_meaning', 0)} (spec 2-3)")
    if three != 2:
        warns.append(f"{three} three-speaker conversations (spec 2)")
    if graphic_sets != 3:
        warns.append(f"{graphic_sets} graphic conversations (spec 3)")
    if not 2 <= tc.get("implied_meaning", 0) <= 3:
        warns.append(f"{tc.get('implied_meaning', 0)} implied-meaning questions (spec 2-3)")
    grouped = Counter()
    for t, n in tc.items():
        grouped[PART3_GROUP.get(t, t)] += n
    scale = sum(tc.values()) / 39
    for t, n in PART3_MIX.items():
        if abs(grouped.get(t, 0) - n * scale) > max(1, n * scale * 0.25):
            warns.append(f"type {t}: {grouped.get(t, 0)} (expected about {n * scale:.0f})")
    for t in set(grouped) - set(PART3_MIX):
        errors.append(f"unknown Part 3 question_type '{t}'")
    total = sum(accents.values())
    print("Accents:   " + "  ".join(f"{a}={accents.get(a, 0)}" for a in sorted(ACCENTS)))
    for a in ACCENTS:
        if abs(accents.get(a, 0) / total - 0.25) > 0.08:
            warns.append(f"accent {a} share is {accents.get(a, 0) / total:.0%} (target about 25%)")
    for a, b in zip(convs, convs[1:]):
        if a.get("domain") == b.get("domain"):
            warns.append(f"{a['conv_id']} and {b['conv_id']} share domain '{a['domain']}'")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    total_err = 0
    for p in sys.argv[1:]:
        errors, warns = validate(p)
        for e in errors:
            print("ERROR  " + e)
        for w in warns:
            print("WARN   " + w)
        print(f"Result: {'FAIL' if errors else 'PASS'}  ({len(errors)} errors, {len(warns)} warnings)")
        total_err += len(errors)
    sys.exit(1 if total_err else 0)


if __name__ == "__main__":
    main()
