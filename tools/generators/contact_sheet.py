"""2x2 contact sheet per folder, numbered 1-4 in file-name order. Usage: python -I contact_sheet.py <root>"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw

root = Path(sys.argv[1])
for d in sorted(p for p in root.iterdir() if p.is_dir()):
    files = sorted(d.glob("*.jpg"))
    W, H = 640, 480
    sheet = Image.new("RGB", (W * 2, H * 2), "white")
    for i, f in enumerate(files[:4]):
        im = Image.open(f).convert("RGB").resize((W, H))
        ImageDraw.Draw(im).rectangle([0, 0, 44, 44], fill="black")
        ImageDraw.Draw(im).text((14, 10), str(i + 1), fill="white", font_size=28)
        sheet.paste(im, ((i % 2) * W, (i // 2) * H))
    out = root / f"sheet_{d.name}.jpg"
    sheet.save(out, quality=80)
    print(out, [f.name for f in files])
