"""Build Part 4 audio (single-speaker talks) from an item set with neural TTS.

Usage: python tools/build_audio_part4.py items/part4/P4-001.json [--force]

Output (audio/part4/<set_id>/):
  clips/               raw TTS clips (cached, re-used unless --force)
  talks/<talk_id>.mp3  practice-mode track: the talk only (replayable)
  <set_id>_exam.mp3    exam-mode track: directions, then per talk:
                       intro → talk → each question read aloud + answer gap
  manifest.json        voice per talk + start/end of every script chunk (for transcript sync)
"""
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audio_common import NARRATOR, RATE, ROOT, VOICES, Track, tts_all  # noqa: E402

PAUSE = {"after_directions": 2.0, "after_intro": 1.0, "between_chunks": 0.25, "after_talk": 1.5}
DIRECTIONS = ("Part Four. You will hear some talks given by a single speaker. "
              "After each talk, you will hear three questions about what the speaker said. "
              "The questions and answer choices are printed in your test book. "
              "You will hear each talk only once. Choose the best answer to each question.")
TALK_NAMES = {"telephone_message": "telephone message", "announcement": "announcement",
              "broadcast_news": "broadcast", "advertisement": "advertisement", "tour_guide": "talk",
              "meeting_excerpt": "excerpt from a meeting", "speaker_introduction": "introduction"}
GRAPHIC_NAMES = {"schedule": "schedule", "table": "list", "price_list": "price list",
                 "floor_plan": "floor plan", "chart": "chart"}


def intro_text(first, last, talk):
    kind = TALK_NAMES.get(talk["talk_type"], "talk")
    if talk.get("graphic"):
        kind += " and " + GRAPHIC_NAMES.get(talk["graphic"]["type"], "graphic")
    return f"Questions {first} through {last} refer to the following {kind}."


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    force = "--force" in sys.argv
    if not args:
        print(__doc__)
        sys.exit(2)
    data = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    set_id, talks = data["set_id"], data["talks"]
    cfg = data.get("audio", {})
    number = cfg.get("start_number", 71)
    gap_q, gap_graphic = cfg.get("gap_after_question_sec", 8), cfg.get("gap_after_graphic_question_sec", 12)

    out = ROOT / "audio" / "part4" / set_id
    clips, talk_dir, tmp = out / "clips", out / "talks", out / "_tmp"
    for d in (clips, talk_dir, tmp):
        d.mkdir(parents=True, exist_ok=True)

    jobs, plan = [(DIRECTIONS, NARRATOR, clips / "directions.mp3")], []
    for t in talks:
        tid = t["talk_id"]
        voice = VOICES[(t["speaker"]["accent"], t["speaker"]["gender"])]
        first, last = number, number + len(t["items"]) - 1
        jobs.append((intro_text(first, last, t), NARRATOR, clips / f"{tid}_intro.mp3"))
        for k, chunk in enumerate(t["script"]):
            jobs.append((chunk, voice, clips / f"{tid}_s{k:02d}.mp3"))
        questions = []
        for it in t["items"]:
            jobs.append((f"Number {number}. {it['question']}", NARRATOR, clips / f"{it['item_id']}_q.mp3"))
            questions.append({"item": it, "number": number})
            number += 1
        plan.append({"talk": t, "voice": voice, "questions": questions})

    print(f"Synthesizing {len(jobs)} clips (cached clips are skipped)...")
    tts_all(jobs, force)

    def add_talk(track, p):
        t = p["talk"]
        for k in range(len(t["script"])):
            if k:
                track.silence(PAUSE["between_chunks"])
            track.clip(clips / f"{t['talk_id']}_s{k:02d}.mp3", f"{t['talk_id']}:chunk{k}")

    manifest_talks = []
    for p in plan:
        tid = p["talk"]["talk_id"]
        tr = Track(tmp)
        add_talk(tr, p)
        timeline = tr.render(talk_dir / f"{tid}.mp3")
        manifest_talks.append({"talk_id": tid, "talk_type": p["talk"]["talk_type"],
                               "practice_file": f"talks/{tid}.mp3", "voice": p["voice"],
                               "numbers": [q["number"] for q in p["questions"]],
                               "practice_timeline": timeline})

    exam = Track(tmp)
    exam.clip(clips / "directions.mp3", "directions")
    exam.silence(PAUSE["after_directions"])
    for p in plan:
        tid = p["talk"]["talk_id"]
        exam.clip(clips / f"{tid}_intro.mp3", f"{tid}:intro")
        exam.silence(PAUSE["after_intro"])
        add_talk(exam, p)
        exam.silence(PAUSE["after_talk"])
        for q in p["questions"]:
            it = q["item"]
            exam.clip(clips / f"{it['item_id']}_q.mp3", f"{it['item_id']}:question", number=q["number"])
            exam.silence(gap_graphic if it["question_type"] == "graphic" else gap_q)
    exam_file = out / f"{set_id}_exam.mp3"
    exam_timeline = exam.render(exam_file)

    manifest = {"set_id": set_id, "engine": "edge-tts (prototype)", "rate": RATE,
                "pauses_sec": {**PAUSE, "after_question": gap_q, "after_graphic_question": gap_graphic},
                "exam_file": exam_file.name, "exam_duration_sec": round(exam.t, 1),
                "exam_timeline": exam_timeline, "talks": manifest_talks}
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    shutil.rmtree(tmp)
    print(f"Done: {exam_file}  ({exam.t / 60:.1f} min), {len(plan)} talk tracks, manifest.json")


if __name__ == "__main__":
    main()
