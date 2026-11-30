"""Build audio for a lesson's listening drill (drill.json).

Usage: python tools/build_audio_drill.py course/toeic-foundation/lessons/L02/drill.json [--force]

Output (audio/course/<set_id>/):
  <item_id>.mp3        normal speed (same TTS rate as the exam audio)
  <item_id>_slow.mp3   0.8x speed (ffmpeg atempo, pitch kept)
  manifest.json        voice + text per item
Voices alternate female/male per item; accent comes from each item.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audio_common import RATE, ROOT, VOICES, duration, run, tts_all  # noqa: E402


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(2)
    force = "--force" in sys.argv
    data = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    out = ROOT / "audio" / "course" / data["set_id"]
    out.mkdir(parents=True, exist_ok=True)

    items = [it for sec in data["sections"] for it in sec["items"]]
    jobs, manifest = [], []
    for k, it in enumerate(items):
        voice = VOICES[(it["accent"], "F" if k % 2 == 0 else "M")]
        jobs.append((it["text"], voice, out / f"{it['id']}.mp3"))
        manifest.append({"id": it["id"], "voice": voice, "text": it["text"],
                         "file": f"{it['id']}.mp3", "slow_file": f"{it['id']}_slow.mp3"})
    print(f"Synthesizing {len(jobs)} clips (cached clips are skipped)...")
    tts_all(jobs, force)

    for m in manifest:
        src, slow = out / m["file"], out / m["slow_file"]
        if force or not slow.exists():
            run(["ffmpeg", "-y", "-i", str(src), "-filter:a", "atempo=0.8", str(slow)])
        m["sec"], m["slow_sec"] = round(duration(src), 2), round(duration(slow), 2)

    (out / "manifest.json").write_text(json.dumps(
        {"set_id": data["set_id"], "engine": "edge-tts (prototype)", "rate": RATE, "items": manifest},
        indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Done: {len(manifest)} items x 2 speeds -> {out}")


if __name__ == "__main__":
    main()
