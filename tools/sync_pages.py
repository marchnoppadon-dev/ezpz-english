"""Build the standalone course pages from the main lesson page code (run after export_lesson_player.py).

booster-page/  = player/index.html + booster.json + audio/BST-*        (artifact VX2jemmTfvgYBxTba9C3hL)
abroad-page/   = player/index.html + abroad.json + abroad-test.json + abmock.json + audio/ABR-*, ABMOCK-*  (artifact 8xWY5PSyAdnRrey2e3QnTt)
grammar-page/  = player/index.html + grammar.json (Grammar Zero, no audio)
Each copy gets its own <title> and header label; the page code opens that course when course.json is absent.
Usage: python -X utf8 tools/sync_pages.py
"""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAYER = ROOT / "player"
PAGES = {
    "booster-page": {"title": "EZPZ TOEIC Booster", "label": "TOEIC Booster", "home": "#booster",
                     "data": ["booster.json", "bmock.json"], "audio": ("BST-", "BMOCK-"), "photos": "P1-005-*.jpg"},
    "abroad-page": {"title": "EZPZ Study Abroad English", "label": "Study Abroad", "home": "#abroad",
                    "data": ["abroad.json", "abroad-test.json", "abmock.json"], "audio": ("ABR-", "ABMOCK-")},
    "grammar-page": {"title": "EZPZ Grammar Zero", "label": "Grammar Zero", "home": "#grammar",
                     "data": ["grammar.json"], "audio": ()},
}


def main():
    src = (PLAYER / "index.html").read_text(encoding="utf-8")
    for folder, cfg in PAGES.items():
        out = ROOT / folder
        (out / "audio").mkdir(parents=True, exist_ok=True)
        html = (src.replace("<title>EZPZ TOEIC Foundation</title>", f"<title>{cfg['title']}</title>")
                   .replace('<a class="logo" href="#map" aria-label="EZPZ คอร์ส TOEIC Foundation">',
                            f'<a class="logo" href="{cfg["home"]}" aria-label="EZPZ {cfg["label"]}">')
                   .replace("<small>TOEIC Foundation</small>", f"<small>{cfg['label']}</small>"))
        assert cfg["title"] in html and cfg["label"] in html, folder
        (out / "index.html").write_text(html, encoding="utf-8")
        for name in cfg["data"]:
            shutil.copy2(PLAYER / name, out / name)
        n = 0
        prefixes = cfg["audio"] if isinstance(cfg["audio"], tuple) else (cfg["audio"],)
        for f in [f for p in prefixes for f in (PLAYER / "audio").glob(f"{p}*.mp3")]:
            dst = out / "audio" / f.name
            if not dst.exists() or dst.read_bytes() != f.read_bytes():
                shutil.copy2(f, dst)
                n += 1
        if cfg.get("photos"):
            (out / "photos").mkdir(exist_ok=True)
            for f in (PLAYER / "photos").glob(cfg["photos"]):
                shutil.copy2(f, out / "photos" / f.name)
        print(f"{folder}: index.html + {', '.join(cfg['data'])}, {n} audio files updated")


if __name__ == "__main__":
    main()
