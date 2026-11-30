"""Apply option patches (items/patches/*.json: {item_id: {letter: new text}}) to every item file.
A patch may also hold "@field": value (replace a top-level field such as "@stem" or "@rationale_th")
and "#key_ok": true (allow rewording the key option itself).
A patch keyed by a passage group_id ({"KP-001-R1": {"@body": "..."}}) replaces fields of that group's first passage.

Usage: python -X utf8 tools/apply_patches.py
Re-run after regenerating any set with a scratchpad generator, because generators overwrite the item files.
Touches item sets in items/** and course/*/lessons/*.json; options for Part 1 live in "statements", Part 2 in "responses".
Prints the sets it changed (rebuild their audio when they are Part 1 / Part 2).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    patch = {}
    for f in sorted((ROOT / "items" / "patches").glob("*.json")):
        patch.update({k: v for k, v in json.loads(f.read_text(encoding="utf-8")).items() if not k.startswith("_")})
    files = [f for f in sorted((ROOT / "items").rglob("*.json")) if "patches" not in f.parts]
    files += sorted((ROOT / "course").rglob("lessons/*/*.json"))
    done, changed = set(), {}
    for f in files:
        try:
            s = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(s, dict):
            continue
        groups = s.get("conversations") or s.get("talks") or s.get("texts") or s.get("sets") or []
        its = list(s.get("items", [])) + [it for g in groups for it in g.get("items", [])]
        hit = False
        for g in groups:                    # passage patch: {group_id: {"@body": text}} replaces the first passage body
            p = patch.get(g.get("group_id"))
            if p and g.get("passages"):
                for k, v in p.items():
                    assert k.startswith("@") and k[1:] in g["passages"][0], (g["group_id"], k)
                    if g["passages"][0][k[1:]] != v:
                        g["passages"][0][k[1:]] = v; hit = True
                done.add(g["group_id"])
        for it in its:
            p = patch.get(it.get("item_id"))
            if not p:
                continue
            field = "statements" if "statements" in it else "responses" if "responses" in it else "options"
            for k, v in p.items():
                if k == "#key_ok":          # flag: this patch may reword the key option
                    continue
                if k.startswith("@"):       # "@stem": replace a top-level item field
                    assert k[1:] in it or k == "@trick_th", (it["item_id"], k)  # a hand trick may replace the generated one
                    if it.get(k[1:]) != v:
                        it[k[1:]] = v; hit = True
                    continue
                    if it[k[1:]] != v:
                        it[k[1:]] = v; hit = True
                    continue
                assert k in it[field] and (k != it["key"] or p.get("#key_ok")), (it["item_id"], k)
                if it[field][k] != v:
                    it[field][k] = v; hit = True
            done.add(it["item_id"])
        if hit:
            f.write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            changed[str(f.relative_to(ROOT))] = s.get("part")
    missing = sorted(set(patch) - done)
    for f, part in changed.items():
        print(f"changed  part {part}  {f}")
    print(f"{len(done)} / {len(patch)} patched items found" + (f"; missing {missing}" if missing else ""))


if __name__ == "__main__":
    main()
