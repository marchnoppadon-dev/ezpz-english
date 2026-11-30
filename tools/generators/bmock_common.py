"""Helpers for the Booster Full Mock sets (P1-005, P2-004, P3-003, P4-003, P5-004, P6-003, P7-003)."""
import json
import random
from pathlib import Path

ROOT = Path(r"D:\ClaudeCode\ezpz-english")
CREATED = "2026-11-28"
POOL = "booster_mock"
NOTE = "EZPZ Booster Full Mock (B16) set: Booster level (550 -> 750+), new items not used anywhere else."


def cefr(lvl):
    return "A2" if lvl <= 3 else "B1" if lvl <= 6 else "B2" if lvl <= 8 else "C1"


def key_plan(n, letters, seed, fixed=None):
    """Balanced key letters for n items, no run longer than 3; fixed = {index: letter} kept as given."""
    fixed = fixed or {}
    rng = random.Random(seed)
    for _ in range(2000):
        pool = [letters[i % len(letters)] for i in range(n)]
        for l in fixed.values():
            pool.remove(l) if l in pool else None
        pool = pool[: n - len(fixed)]
        rng.shuffle(pool)
        it = iter(pool)
        ks = [fixed[i] if i in fixed else next(it) for i in range(n)]
        if all(not (ks[i] == ks[i + 1] == ks[i + 2] == ks[i + 3]) for i in range(n - 3)):
            return ks
    raise RuntimeError("no key plan")


def place(opts, dts, notes, key_letter, letters, keep_key=None):
    """opts[0] is the key unless keep_key (index) is given, in which case options keep their written order."""
    n = len(letters)
    if keep_key is not None:
        order = list(range(n))
        key_letter = letters[keep_key]
        ki = keep_key
        others = [i for i in range(n) if i != ki]
        o = {letters[i]: opts[i] for i in range(n)}
        dt = {letters[i]: dts[j] for j, i in enumerate(others)}
        dn = {letters[i]: notes[j] for j, i in enumerate(others)}
        return o, key_letter, dt, dn
    ki = letters.index(key_letter)
    o, dt, dn, j = {}, {}, {}, 0
    for i, L in enumerate(letters):
        if i == ki:
            o[L] = opts[0]
        else:
            o[L] = opts[1 + j]
            dt[L] = dts[j]
            dn[L] = notes[j]
            j += 1
    return o, key_letter, dt, dn


def base(iid, part, skill, qt, lvl, domain, key, dt, rat, dn):
    return {"item_id": iid, "part": part, "skill": skill, "question_type": qt, "difficulty_level": lvl, "cefr": cefr(lvl),
            "domain": domain, "key": key, "distractor_types": dt, "rationale_th": rat, "distractor_notes_th": dn,
            "status": "draft", "pool": POOL}


def save(rel, data):
    out = ROOT / "items" / f"{rel}.json"
    out.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("wrote", out)
