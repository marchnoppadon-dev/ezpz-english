"""Shared TTS + audio assembly helpers for the Listening Parts.

Engine: edge-tts, for prototyping only. The voice names are the same as Azure Neural TTS voices,
so a production build can switch to the licensed Azure Speech API without changing how anything sounds.
Requires ffmpeg/ffprobe on PATH.
"""
import asyncio
import subprocess
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parent.parent
VOICES = {
    ("US", "M"): "en-US-AndrewNeural", ("US", "F"): "en-US-EmmaNeural",
    ("UK", "M"): "en-GB-RyanNeural", ("UK", "F"): "en-GB-SoniaNeural",
    ("AU", "M"): "en-AU-WilliamMultilingualNeural", ("AU", "F"): "en-AU-NatashaNeural",
    ("CA", "M"): "en-CA-LiamNeural", ("CA", "F"): "en-CA-ClaraNeural",
}
NARRATOR = "en-US-ChristopherNeural"
RATE = "-5%"          # slightly slower than default, close to TOEIC pace (approved on P2-001)
SAMPLE_RATE = 24000


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "default=nw=1:nk=1", str(path)], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


async def _tts_all(jobs, force):
    sem = asyncio.Semaphore(4)

    async def one(text, voice, path):
        if path.exists() and not force:
            return
        async with sem:
            for attempt in range(3):
                try:
                    await edge_tts.Communicate(text, voice, rate=RATE).save(str(path))
                    return
                except Exception as exc:  # network hiccups: retry
                    if attempt == 2:
                        raise RuntimeError(f"TTS failed for {path.name}: {exc}") from exc
                    await asyncio.sleep(2)

    await asyncio.gather(*(one(t, v, p) for t, v, p in jobs))


def tts_all(jobs, force=False):
    """jobs: list of (text, voice, output_path). Existing files are skipped unless force."""
    asyncio.run(_tts_all(jobs, force))


class Track:
    """Collects clips and silences, then renders one mp3 and the segment timeline."""

    def __init__(self, tmp):
        self.tmp, self.parts, self.timeline, self.t = tmp, [], [], 0.0

    def silence(self, sec):
        path = self.tmp / f"sil_{sec:.2f}.wav"
        if not path.exists():
            run(["ffmpeg", "-y", "-f", "lavfi", "-i", f"anullsrc=r={SAMPLE_RATE}:cl=mono",
                 "-t", f"{sec}", str(path)])
        self.parts.append(path)
        self.t += sec

    def clip(self, mp3, label, **extra):
        wav = self.tmp / (mp3.stem + ".wav")
        if not wav.exists():
            run(["ffmpeg", "-y", "-i", str(mp3), "-ar", str(SAMPLE_RATE), "-ac", "1", str(wav)])
        d = duration(wav)
        self.timeline.append({"segment": label, "start": round(self.t, 2), "end": round(self.t + d, 2), **extra})
        self.parts.append(wav)
        self.t += d

    def render(self, out_mp3):
        lst = self.tmp / f"{out_mp3.stem}_list.txt"
        lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in self.parts), encoding="utf-8")
        run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
             "-c:a", "libmp3lame", "-b:a", "64k", str(out_mp3)])
        return self.timeline
