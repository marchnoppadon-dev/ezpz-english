"""Build Part 2 audio from an item set with neural TTS.

Usage: python tools/build_audio_part2.py items/part2/P2-001.json [--force]

Output (audio/part2/<set_id>/):
  clips/          raw TTS clips (cached, re-used unless --force)
  items/<id>.mp3  practice-mode track per item (number, prompt, A-C)
  <set_id>_exam.mp3   exam-mode track: directions + all items with timed gaps
  manifest.json   voices used + start/end offsets of every segment (for transcript sync)
"""
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audio_common import NARRATOR, RATE, ROOT, VOICES, Track, tts_all  # noqa: E402

PAUSE = {"after_number": 0.5, "after_prompt": 1.0, "between_responses": 0.8, "after_directions": 2.0}
DIRECTIONS = ("Part Two. You will hear a question or a statement, followed by three responses. "
              "You will hear them only once, and they are not printed. "
              "Select the response that best fits, and mark A, B, or C on your answer sheet.")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    force = "--force" in sys.argv
    if not args:
        print(__doc__)
        sys.exit(2)
    data = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    set_id, items = data["set_id"], data["items"]
    gap = data.get("audio", {}).get("gap_after_item_sec", 5)
    start = data.get("audio", {}).get("start_number", 1)  # spoken "Number N." (a full test's Part 2 starts at 7)

    out = ROOT / "audio" / "part2" / set_id
    clips, item_dir, tmp = out / "clips", out / "items", out / "_tmp"
    for d in (clips, item_dir, tmp):
        d.mkdir(parents=True, exist_ok=True)

    # 1. Plan voices and TTS jobs. Prompt and response alternate gender so two different people are heard.
    jobs, plan = [(DIRECTIONS, NARRATOR, clips / "directions.mp3")], []
    for i, it in enumerate(items, start=1):
        g_prompt = "F" if i % 2 else "M"
        g_resp = "M" if g_prompt == "F" else "F"
        v_prompt = VOICES[(it["accent_prompt"], g_prompt)]
        v_resp = VOICES[(it["accent_response"], g_resp)]
        iid = it["item_id"]
        num = i + start - 1
        # The clip name carries the number so a changed start_number never reuses a cached clip
        jobs.append((f"Number {num}.", NARRATOR, clips / f"{iid}_number{num}.mp3"))
        jobs.append((it["prompt_text"], v_prompt, clips / f"{iid}_prompt.mp3"))
        for letter, text in it["responses"].items():
            jobs.append((f"{letter}. {text}", v_resp, clips / f"{iid}_{letter}.mp3"))
        plan.append({"item": it, "number": num, "voice_prompt": v_prompt, "voice_response": v_resp})

    print(f"Synthesizing {len(jobs)} clips (cached clips are skipped)...")
    tts_all(jobs, force)

    def add_item(track, p):
        iid = p["item"]["item_id"]
        track.clip(clips / f"{iid}_number{p['number']}.mp3", f"{iid}:number")
        track.silence(PAUSE["after_number"])
        track.clip(clips / f"{iid}_prompt.mp3", f"{iid}:prompt")
        track.silence(PAUSE["after_prompt"])
        letters = list(p["item"]["responses"])
        for k, letter in enumerate(letters):
            track.clip(clips / f"{iid}_{letter}.mp3", f"{iid}:{letter}")
            if k < len(letters) - 1:
                track.silence(PAUSE["between_responses"])

    # 2. Practice tracks, one per item
    manifest_items = []
    for p in plan:
        iid = p["item"]["item_id"]
        t = Track(tmp)
        add_item(t, p)
        timeline = t.render(item_dir / f"{iid}.mp3")
        manifest_items.append({"item_id": iid, "number": p["number"],
                               "practice_file": f"items/{iid}.mp3",
                               "voice_prompt": p["voice_prompt"], "voice_response": p["voice_response"],
                               "practice_timeline": timeline})

    # 3. Exam track: directions, then every item followed by the answer gap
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
