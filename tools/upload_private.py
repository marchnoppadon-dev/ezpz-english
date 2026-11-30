"""Upload site-private/ (member lessons + member-only media) to the R2 bucket that functions/ reads (binding CONTENT).

Usage (after tools/build_site_phase2.py and `npx wrangler login` by the owner):
  python -X utf8 tools/upload_private.py            # real bucket (--remote)
  python -X utf8 tools/upload_private.py --local    # wrangler's local R2 for `wrangler pages dev` (instead of DEV_PRIVATE_URL)
  python -X utf8 tools/upload_private.py --only-json  # just the lesson bundles + manifest (media unchanged)
One wrangler call per file (~500 files: slow but simple). Never upload site-private/ to Pages or commit it.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRIVATE = ROOT / "site-private"
BUCKET = "ezpz-private"  # must match bucket_name in wrangler.toml
TYPES = {".json": "application/json; charset=utf-8", ".mp3": "audio/mpeg", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp"}


def main():
    where = "--local" if "--local" in sys.argv else "--remote"
    files = sorted(p for p in PRIVATE.rglob("*") if p.is_file() and (p.suffix == ".json" or "--only-json" not in sys.argv))
    assert files, "run tools/build_site_phase2.py first"
    npx = "npx.cmd" if sys.platform == "win32" else "npx"
    for i, p in enumerate(files, 1):
        key = p.relative_to(PRIVATE).as_posix()
        subprocess.run([npx, "wrangler", "r2", "object", "put", f"{BUCKET}/{key}", "--file", str(p),
                        "--content-type", TYPES.get(p.suffix, "application/octet-stream"), where], cwd=ROOT, check=True)
        print(f"{i}/{len(files)} {key}")


if __name__ == "__main__":
    main()
