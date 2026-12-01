"""Build the PHASE 3 placement-assessment item bank (EZPZ for companies). Member-only: written to site-private/assess/.

Usage: python -X utf8 tools/build_assessment_bank.py   (build_site_phase2.py runs it after building site/)
Input:  review/review-items.json (tools/export_review_data.py) + review/assets.json (audio sources)
Output: site-private/assess/bank.json   items with keys (served only by functions/api/assess/*, never to the page as-is)
        site-private/assess/media/audio/<item>.mp3   Part 2 clips for the listening section

Four skills (REQUIREMENTS §12): listening = TOEIC Part 2 question-response clips; grammar and vocab = single
sentences with one blank / one target word; reading = one-passage sets (all questions of a passage go together).
Left out: anything a visitor can already see with its key (free tests, the public Full Mock 200, the homepage
placement test, free-preview lessons in site/), IELTS gap/matching formats, Part 6 numbered blanks, graphics, photos.
Note: the source repo is public, so a determined person could look items up on GitHub. Random forms, shuffled
options, a server-side timer and attempt limits make that slow; a private bank is a later option (REQUIREMENTS §12).
"""
import json
import re
import shutil
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRIVATE = ROOT / "site-private" / "assess"
SITE = ROOT / "site"

PUBLIC_GROUPS = {"toeic-trial"}  # the public Full Mock 200 (docs/test/mock.json)
GRAMMAR_TYPES = {"grammar", "word_form", "pronoun_determiner", "tense_voice_agreement", "conjunction_connector", "tense",
                 "agreement_passive", "conditional_modal_relative", "preposition", "inverted_conditional"}
VOCAB_TYPES = {"vocabulary_collocation", "vocabulary", "synonym", "word_in_context", "vocab_in_context", "awl_verb", "awl_noun"}
READING_TYPES = {"detail", "inference", "main_idea_purpose", "main_idea", "not_true", "true_statement", "writer_purpose",
                 "reference", "attitude", "detail_number", "word_in_context", "vocab_in_context", "synonym"}


def public_ids():
    """Item ids and question texts that are already public (with keys) in site/ and the homepage placement test."""
    ids, texts = set(), set()
    for p in list(SITE.rglob("*.json")) + [ROOT / "mockup" / "placement-items.json"]:
        t = p.read_text(encoding="utf-8")
        ids |= set(re.findall(r'"id": ?"([A-Za-z0-9-]+)"', t))
        ids |= set(re.findall(r'"item_id": ?"([A-Za-z0-9-]+)"', t))
    return ids, texts


def mc(it):
    o = it.get("options")
    return isinstance(o, dict) and len(o) in (3, 4) and it.get("key") in o and not it.get("format") and not it.get("blank") \
        and not it.get("graphic") and not it.get("photo")


def level(it):
    try:
        return int(it.get("difficulty_level"))
    except (TypeError, ValueError):
        return None


def skill_of(it):
    qt, part = it.get("question_type"), it.get("part")
    if part == 2 and it.get("audio") and len(it["options"]) == 3:
        return "listening"
    if it.get("passages") or it.get("script") or part in (1, 3, 4, 6, 7):
        if part == 7 or (it.get("passage_kind") == "single" and isinstance(it.get("passages"), list) and len(it["passages"]) == 1):
            return "reading" if qt in READING_TYPES and len(it["options"]) == 4 else None
        return None
    q = it.get("question") or ""
    if "______" not in q and "closest in meaning" not in q:
        return None
    if qt in VOCAB_TYPES or it.get("skill") == "vocab":
        return "vocab"
    if qt in GRAMMAR_TYPES or it.get("skill") == "grammar" or part == 5 or (qt or "").startswith("exit_"):
        return "grammar"
    return None


def main():
    assert SITE.exists(), "run tools/build_site_phase2.py (it builds site/ first, then calls this)"
    items = json.loads((ROOT / "review" / "review-items.json").read_text(encoding="utf-8"))
    assets = json.loads((ROOT / "review" / "assets.json").read_text(encoding="utf-8"))
    pub_ids, _ = public_ids()
    bank, passages, media = [], {}, []
    skipped = Counter()
    for it in items:
        if str(it.get("group", "")).endswith("-free") or it.get("group") in PUBLIC_GROUPS:
            skipped["public test"] += 1; continue
        if it["item_id"] in pub_ids or (it.get("group_id") and it["group_id"] in pub_ids):
            skipped["public lesson"] += 1; continue
        if not mc(it) or not level(it):
            skipped["format"] += 1; continue
        sk = skill_of(it)
        if not sk:
            skipped["no skill"] += 1; continue
        letters = sorted(it["options"])
        rec = {"id": it["item_id"], "skill": sk, "level": level(it), "q": it.get("question") or "",
               "options": [it["options"][l] for l in letters], "key": letters.index(it["key"])}
        if sk == "listening":
            src = assets.get(it["audio"])
            if not src or not (ROOT / src).exists():
                skipped["no audio"] += 1; continue
            rec["q"] = ""  # heard, not read: the clip says the question and the three answers
            rec["options"] = ["A", "B", "C"]
            rec["audio"] = f"audio/{it['item_id']}.mp3"
            media.append((ROOT / src, rec["audio"]))
        if sk == "reading":
            gid = it.get("group_id") or it["item_id"]
            p = it["passages"][0] if it.get("passages") else None
            if not p or not p.get("body") or len(p["body"]) > 2600:
                skipped["passage"] += 1; continue
            passages[gid] = {"title": p.get("title") or "", "body": p["body"]}
            rec["passage"] = gid
        bank.append(rec)

    # a passage needs at least 2 questions to be worth its reading time
    per_passage = Counter(r["passage"] for r in bank if r["skill"] == "reading")
    bank = [r for r in bank if r["skill"] != "reading" or per_passage[r["passage"]] >= 2]
    passages = {k: v for k, v in passages.items() if per_passage[k] >= 2}

    if PRIVATE.exists():
        shutil.rmtree(PRIVATE)
    (PRIVATE / "media" / "audio").mkdir(parents=True)
    for src, rel in media:
        if any(r.get("audio") == rel for r in bank):
            shutil.copy2(src, PRIVATE / "media" / rel)
    out = {"version": 1, "items": bank, "passages": passages}
    (PRIVATE / "bank.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")

    dist = Counter((r["skill"], r["level"]) for r in bank)
    for sk in ("listening", "grammar", "vocab", "reading"):
        row = " ".join(f"L{lv}:{dist[(sk, lv)]}" for lv in range(1, 10) if dist[(sk, lv)])
        print(f"assess bank {sk:9} {sum(v for (s, _), v in dist.items() if s == sk):4}  {row}")
    print(f"assess bank: {len(bank)} items, {len(passages)} passages, {len(media)} clips · skipped {dict(skipped)}")
    c1 = {sk: sum(dist[(sk, lv)] for lv in (8, 9)) for sk in ("listening", "grammar", "vocab", "reading")}
    if min(c1.values()) < 5:
        print(f"note: few C1 items (levels 8-9): {c1}; C1 results are less precise until more hard items are written")

if __name__ == "__main__":
    main()
