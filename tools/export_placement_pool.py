"""Build the item pool + audio for the homepage placement test (mockup/).

Usage: python tools/export_placement_pool.py
Writes:
  mockup/placement-items.json   one record per item (grammar, vocab, listening)
  mockup/audio/<item_id>.mp3    listening audio without the "Number N" call-out
Sources: items/part5/P5-001.json, items/part2/P2-001.json, items/part1/P1-00*.json and their TTS clips.
"""
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audio_common import ROOT, Track  # noqa: E402

OUT = ROOT / "mockup"


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def main():
    pool = []
    for it in load("items/part5/P5-001.json")["items"]:
        letters = list(it["options"])
        pool.append({"id": it["item_id"], "skill": "vocab" if it["question_type"] == "vocabulary_collocation" else "grammar",
                     "kind": "sentence", "level": it["difficulty_level"], "cefr": it["cefr"],
                     "stem": it["stem"], "options": [it["options"][l] for l in letters],
                     "key": letters.index(it["key"]), "why": it["rationale_th"]})

    tmp = OUT / "_tmp"
    (OUT / "audio").mkdir(parents=True, exist_ok=True)
    tmp.mkdir(parents=True, exist_ok=True)

    def build(clips, parts, out):
        t = Track(tmp)
        for k, name in enumerate(parts):
            if k:
                t.silence(1.0 if k == 1 and parts[0] == "prompt" else 0.8)
            t.clip(clips / f"{name}.mp3", name)
        t.render(out)

    p2 = load("items/part2/P2-001.json")
    clips2 = ROOT / "audio" / "part2" / p2["set_id"] / "clips"
    for it in p2["items"]:
        iid = it["item_id"]
        letters = list(it["responses"])
        build(clips2, [f"{iid}_prompt"] + [f"{iid}_{l}" for l in letters], OUT / "audio" / f"{iid}.mp3")
        pool.append({"id": iid, "skill": "listening", "kind": "response", "level": it["difficulty_level"], "cefr": it["cefr"],
                     "audio": f"audio/{iid}.mp3", "options": letters, "key": letters.index(it["key"]),
                     "transcript": {"prompt": it["prompt_text"], "responses": [it["responses"][l] for l in letters]},
                     "why": it["rationale_th"]})

    for name in ("P1-001", "P1-002"):
        p1 = load(f"items/part1/{name}.json")
        clips1 = ROOT / "audio" / "part1" / p1["set_id"] / "clips"
        for it in p1["items"]:
            if not it.get("photo"):
                continue
            iid = it["item_id"]
            letters = list(it["statements"])
            build(clips1, [f"{iid}_{l}" for l in letters], OUT / "audio" / f"{iid}.mp3")
            pool.append({"id": iid, "skill": "listening", "kind": "photo", "level": it["difficulty_level"], "cefr": it["cefr"],
                         "audio": f"audio/{iid}.mp3", "photo": it["photo"], "options": letters,
                         "key": letters.index(it["key"]),
                         "transcript": {"responses": [it["statements"][l] for l in letters]}, "why": it["rationale_th"]})

    shutil.rmtree(tmp)
    # Free test: ship no explanations or transcripts (anything in this public JSON is readable by anyone).
    for r in pool:
        r.pop("why", None)
        r.pop("transcript", None)
    (OUT / "placement-items.json").write_text(
        "[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in pool) + "\n]\n", encoding="utf-8")
    by = {}
    for r in pool:
        by.setdefault(r["skill"], []).append(r["level"])
    for s, lv in by.items():
        print(f"{s:10} {len(lv):3} items  levels {sorted(set(lv))}")
    print(f"{len(pool)} items -> {OUT / 'placement-items.json'}")


if __name__ == "__main__":
    main()
