import sys
from pathlib import Path
from PIL import Image
root, out = Path(sys.argv[1]), Path(sys.argv[2])
pick = {'01': 1, '02': 4, '03': 1, '04': 1, '05': 2, '06': 3}
for d, n in pick.items():
    f = sorted((root / d).glob('*.jpg'))[n - 1]
    im = Image.open(f).convert('RGB')
    w, h = im.size
    th = round(w * 896 / 1200)
    top = (h - th) // 2
    im = im.crop((0, max(0, top), w, max(0, top) + min(h, th))).resize((1200, 896), Image.LANCZOS)
    dst = out / f'P1-005-{d}.jpg'
    im.save(dst, quality=88)
    print(dst.name, f.name, (w, h))
