"""Build IELTS-style Listening audio for a course mock (items/abroad/AB-003.json) with neural TTS.

Usage: python tools/build_audio_ielts.py items/abroad/AB-003.json [--force]

Unlike TOEIC Parts 3-4 the questions are printed only (never read aloud). Each Section track runs:
  announcement + time to read questions (first half) -> recording 1 -> time to read the next questions
  -> recording 2 -> time to check answers.

Output (audio/ielts/<set_id>/):
  clips/                 raw TTS clips (cached, re-used unless --force)
  groups/<group_id>.mp3  one recording, replayable (review page)
  <set_id>_S<n>.mp3      continuous Section track for the mock (played once)
  manifest.json          durations + timeline per Section
"""
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audio_common import RATE, ROOT, VOICES, Track, tts_all  # noqa: E402

NARRATOR = "en-GB-ThomasNeural"
# 30 s to read questions and 30 s to check, as in the real test
PAUSE = {"read_first": 30, "read_second": 30, "check": 30, "between_turns": 0.35, "after_announcement": 1.0}
END = "That is the end of {label}. You now have some time to check your answers."


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    force = "--force" in sys.argv
    data = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    sid = data["set_id"]
    groups = {g["conv_id"]: g for g in data.get("conversations", [])} | {g["talk_id"]: g for g in data.get("talks", [])}
    out = ROOT / "audio" / "ielts" / sid
    clips, gdir, tmp = out / "clips", out / "groups", out / "_tmp"
    for d in (clips, gdir, tmp):
        d.mkdir(parents=True, exist_ok=True)

    def lines(gid):
        g = groups[gid]
        if "speakers" in g:
            voice = {s["label"]: VOICES[(s["accent"], s["gender"])] for s in g["speakers"]}
            return [(t["text"], voice[t["speaker"]], t["speaker"]) for t in g["script"]]
        v = VOICES[(g["speaker"]["accent"], g["speaker"]["gender"])]
        return [(t, v, "speaker") for t in g["script"]]

    jobs = []
    for sec in data["ielts"]["listening"]:
        n = sec["part"]
        for k, txt in enumerate(sec["intro"]):
            jobs.append((txt, NARRATOR, clips / f"S{n}_intro{k}.mp3"))
        jobs.append((END.format(label=sec["label"]), NARRATOR, clips / f"S{n}_end.mp3"))
        for gid in sec["groups"]:
            for k, (txt, v, _) in enumerate(lines(gid)):
                jobs.append((txt, v, clips / f"{gid}_t{k:02d}.mp3"))
    print(f"Synthesizing {len(jobs)} clips (cached clips are skipped)...")
    tts_all(jobs, force)
    empty = [p for _, _, p in jobs if p.stat().st_size == 0]
    if empty:
        for p in empty:
            p.unlink()
        raise RuntimeError(f"{len(empty)} empty clips (TTS hiccup), deleted: run again")

    def add_recording(track, gid):
        for k, (_, _, spk) in enumerate(lines(gid)):
            if k:
                track.silence(PAUSE["between_turns"])
            track.clip(clips / f"{gid}_t{k:02d}.mp3", f"{gid}:line{k}", speaker=spk)

    man = {"set_id": sid, "engine": "edge-tts (prototype)", "rate": RATE, "pauses_sec": PAUSE, "sections": [], "groups": {}}
    for gid in groups:
        t = Track(tmp)
        add_recording(t, gid)
        t.render(gdir / f"{gid}.mp3")
        man["groups"][gid] = {"file": f"groups/{gid}.mp3", "duration_sec": round(t.t, 1)}
    for sec in data["ielts"]["listening"]:
        n = sec["part"]
        t = Track(tmp)
        for k, gid in enumerate(sec["groups"]):
            t.clip(clips / f"S{n}_intro{k}.mp3", f"S{n}:intro{k}")
            t.silence(PAUSE["read_first"] if k == 0 else PAUSE["read_second"])
            add_recording(t, gid)
            t.silence(1.5)
        t.clip(clips / f"S{n}_end.mp3", f"S{n}:end")
        t.silence(PAUSE["check"])
        f = out / f"{sid}_S{n}.mp3"
        timeline = t.render(f)
        man["sections"].append({"part": n, "label": sec["label"], "file": f.name, "duration_sec": round(t.t, 1), "timeline": timeline})
        print(f"{sec['label']}: {t.t / 60:.1f} min")
    (out / "manifest.json").write_text(json.dumps(man, indent=1, ensure_ascii=False), encoding="utf-8")
    shutil.rmtree(tmp)
    print("Done:", out)


if __name__ == "__main__":
    main()
