"""Build Part 3 audio (multi-speaker conversations) from an item set with neural TTS.

Usage: python tools/build_audio_part3.py items/part3/P3-001.json [--force]

Output (audio/part3/<set_id>/):
  clips/               raw TTS clips (cached, re-used unless --force)
  conversations/<conv_id>.mp3   practice-mode track: the conversation only (replayable)
  <set_id>_exam.mp3    exam-mode track: directions, then per conversation:
                       intro → conversation → each question read aloud + answer gap
  manifest.json        voices per speaker + start/end of every line (for transcript sync)
"""
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audio_common import NARRATOR, RATE, ROOT, VOICES, Track, tts_all  # noqa: E402

PAUSE = {"after_directions": 2.0, "after_intro": 1.0, "between_turns": 0.3,
         "after_conversation": 1.5, "after_number": 0.3}
DIRECTIONS = ("Part Three. You will hear some conversations between two or more people. "
              "After each conversation, you will hear three questions about what the speakers said. "
              "The questions and answer choices are printed in your test book. "
              "You will hear each conversation only once. Choose the best answer to each question.")
GRAPHIC_NAMES = {"schedule": "schedule", "table": "list", "price_list": "price list",
                 "floor_plan": "floor plan", "chart": "chart"}


def intro_text(first, last, conv):
    if len(conv["speakers"]) == 3:
        kind = "conversation with three speakers"
    else:
        kind = "conversation"
    if conv.get("graphic"):
        kind += " and " + GRAPHIC_NAMES.get(conv["graphic"]["type"], "graphic")
    return f"Questions {first} through {last} refer to the following {kind}."


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    force = "--force" in sys.argv
    if not args:
        print(__doc__)
        sys.exit(2)
    data = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    set_id, convs = data["set_id"], data["conversations"]
    cfg = data.get("audio", {})
    number = cfg.get("start_number", 32)
    gap_q, gap_graphic = cfg.get("gap_after_question_sec", 8), cfg.get("gap_after_graphic_question_sec", 12)

    out = ROOT / "audio" / "part3" / set_id
    clips, conv_dir, tmp = out / "clips", out / "conversations", out / "_tmp"
    for d in (clips, conv_dir, tmp):
        d.mkdir(parents=True, exist_ok=True)

    # 1. Plan TTS jobs: each speaker gets the voice for its accent + gender
    jobs, plan = [(DIRECTIONS, NARRATOR, clips / "directions.mp3")], []
    for c in convs:
        cid = c["conv_id"]
        voice_of = {s["label"]: VOICES[(s["accent"], s["gender"])] for s in c["speakers"]}
        first, last = number, number + len(c["items"]) - 1
        jobs.append((intro_text(first, last, c), NARRATOR, clips / f"{cid}_intro.mp3"))
        for k, turn in enumerate(c["script"]):
            jobs.append((turn["text"], voice_of[turn["speaker"]], clips / f"{cid}_t{k:02d}.mp3"))
        questions = []
        for it in c["items"]:
            jobs.append((f"Number {number}. {it['question']}", NARRATOR, clips / f"{it['item_id']}_q.mp3"))
            questions.append({"item": it, "number": number})
            number += 1
        plan.append({"conv": c, "voices": voice_of, "questions": questions})

    print(f"Synthesizing {len(jobs)} clips (cached clips are skipped)...")
    tts_all(jobs, force)

    def add_conversation(track, p):
        c = p["conv"]
        for k, turn in enumerate(c["script"]):
            if k:
                track.silence(PAUSE["between_turns"])
            track.clip(clips / f"{c['conv_id']}_t{k:02d}.mp3", f"{c['conv_id']}:line{k}",
                       speaker=turn["speaker"])

    # 2. Practice tracks: conversation only
    manifest_convs = []
    for p in plan:
        cid = p["conv"]["conv_id"]
        t = Track(tmp)
        add_conversation(t, p)
        timeline = t.render(conv_dir / f"{cid}.mp3")
        manifest_convs.append({"conv_id": cid, "practice_file": f"conversations/{cid}.mp3",
                               "voices": p["voices"],
                               "numbers": [q["number"] for q in p["questions"]],
                               "practice_timeline": timeline})

    # 3. Exam track
    exam = Track(tmp)
    exam.clip(clips / "directions.mp3", "directions")
    exam.silence(PAUSE["after_directions"])
    for p in plan:
        cid = p["conv"]["conv_id"]
        exam.clip(clips / f"{cid}_intro.mp3", f"{cid}:intro")
        exam.silence(PAUSE["after_intro"])
        add_conversation(exam, p)
        exam.silence(PAUSE["after_conversation"])
        for q in p["questions"]:
            it = q["item"]
            exam.clip(clips / f"{it['item_id']}_q.mp3", f"{it['item_id']}:question", number=q["number"])
            exam.silence(gap_graphic if it["question_type"] == "graphic" else gap_q)
    exam_file = out / f"{set_id}_exam.mp3"
    exam_timeline = exam.render(exam_file)

    manifest = {"set_id": set_id, "engine": "edge-tts (prototype)", "rate": RATE,
                "pauses_sec": {**PAUSE, "after_question": gap_q, "after_graphic_question": gap_graphic},
                "exam_file": exam_file.name, "exam_duration_sec": round(exam.t, 1),
                "exam_timeline": exam_timeline, "conversations": manifest_convs}
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    shutil.rmtree(tmp)
    print(f"Done: {exam_file}  ({exam.t / 60:.1f} min), {len(plan)} conversation tracks, manifest.json")


if __name__ == "__main__":
    main()
