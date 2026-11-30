"""Build Part 1 audio (photo statements) from an item set with neural TTS.

Usage: python tools/build_audio_part1.py items/part1/P1-001.json [--force]

Output (audio/part1/<set_id>/):
  clips/          raw TTS clips (cached, re-used unless --force)
  items/<id>.mp3  practice-mode track per item (number, "look at the picture", A-D)
  <set_id>_exam.mp3   exam-mode track: directions + all items with the answer gap
  manifest.json   voices used + start/end offsets of every segment
"""
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audio_common import NARRATOR, RATE, ROOT, VOICES, Track, tts_all  # noqa: E402

PAUSE = {"after_number": 0.5, "after_look": 1.0, "between_statements": 0.8, "after_directions": 2.0}
DIRECTIONS = ("Part One. For each question in this part, you will hear four statements about a picture "
              "in your test book. Choose the statement that best describes what you see in the picture. "
              "The statements are not printed, and you will hear them only once.")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    force = "--force" in sys.argv
    if not args:
        print(__doc__)
        sys.exit(2)
    data = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    set_id, items = data["set_id"], data["items"]
    cfg = data.get("audio", {})
    gap, start = cfg.get("gap_after_item_sec", 5), cfg.get("start_number", 1)

    out = ROOT / "audio" / "part1" / set_id
    clips, item_dir, tmp = out / "clips", out / "items", out / "_tmp"
    for d in (clips, item_dir, tmp):
        d.mkdir(parents=True, exist_ok=True)

    jobs, plan = [(DIRECTIONS, NARRATOR, clips / "directions.mp3")], []
    for k, it in enumerate(items):
        n = start + k
        voice = VOICES[(it["accent"], "F" if k % 2 == 0 else "M")]
        iid = it["item_id"]
        jobs.append((f"Number {n}. Look at the picture marked number {n} in your test book.",
                     NARRATOR, clips / f"{iid}_number.mp3"))
        for letter, text in it["statements"].items():
            jobs.append((f"{letter}. {text}", voice, clips / f"{iid}_{letter}.mp3"))
        plan.append({"item": it, "number": n, "voice": voice})

    print(f"Synthesizing {len(jobs)} clips (cached clips are skipped)...")
    tts_all(jobs, force)

    def add_item(track, p):
        iid = p["item"]["item_id"]
        track.clip(clips / f"{iid}_number.mp3", f"{iid}:number")
        track.silence(PAUSE["after_look"])
        letters = list(p["item"]["statements"])
        for i, letter in enumerate(letters):
            track.clip(clips / f"{iid}_{letter}.mp3", f"{iid}:{letter}")
            if i < len(letters) - 1:
                track.silence(PAUSE["between_statements"])

    manifest_items = []
    for p in plan:
        iid = p["item"]["item_id"]
        t = Track(tmp)
        add_item(t, p)
        timeline = t.render(item_dir / f"{iid}.mp3")
        manifest_items.append({"item_id": iid, "number": p["number"], "practice_file": f"items/{iid}.mp3",
                               "voice": p["voice"], "practice_timeline": timeline})

    exam = Track(tmp)
    exam.clip(clips / "directions.mp3", "directions")
    exam.silence(PAUSE["after_directions"])
    for p in plan:
        add_item(exam, p)
        exam.silence(gap)
    exam_file = out / f"{set_id}_exam.mp3"
    exam_timeline = exam.render(exam_file)

    manifest = {"set_id": set_id, "engine": "edge-tts (prototype)", "rate": RATE,
                "pauses_sec": {**PAUSE, "after_item": gap},
                "exam_file": exam_file.name, "exam_duration_sec": round(exam.t, 1),
                "exam_timeline": exam_timeline, "items": manifest_items}
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    shutil.rmtree(tmp)
    print(f"Done: {exam_file}  ({exam.t / 60:.1f} min), {len(plan)} practice tracks, manifest.json")


if __name__ == "__main__":
    main()
