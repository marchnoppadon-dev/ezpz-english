import numpy as np
from PIL import Image
d = r"D:\ClaudeCode\ezpz-english\brand\flow-3d-v2-english"
a = np.array(Image.open(d + r"\logo-3d-english-3-transparent.png")).astype(float)
r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
mx = np.maximum(np.maximum(r, g), b)
h, w = r.shape
yy = np.arange(h)[:, None].repeat(w, 1); xx = np.arange(w)[None, :].repeat(h, 0)
blue = (b > r + 15) & (b > g + 5) & (al > 0)
body = blue & (mx < 150) & (yy > h * 0.74)          # English letter bodies only (the Z never reaches this low)
ys, xs = np.where(body); x0, x1 = xs.min() - 6, xs.max() + 6
inbox = (xx >= x0) & (xx <= x1)
navy = blue & inbox & (yy > h * 0.62) & ((mx < 150) | ((yy > h * 0.685) & (mx < 200)))
grow = navy.copy()
for _ in range(3):
    n = grow.copy(); n[1:] |= grow[:-1]; n[:-1] |= grow[1:]; n[:, 1:] |= grow[:, :-1]; n[:, :-1] |= grow[:, 1:]; grow = n
hl = grow & ~navy & (b >= r) & (yy > h * 0.62)
inner = (yy > h * 0.70) & (al > 0) & (b >= r) & (mx >= 200) & inbox
lum = (0.3 * r + 0.59 * g + 0.11 * b) / 255
new = np.clip(200 + lum * 170, 0, 255)
for c, k in zip(range(3), (0.98, 0.99, 1.0)):
    a[..., c] = np.where(navy, new * k, a[..., c]); a[..., c] = np.where(hl | inner, 252 * k, a[..., c])
Image.fromarray(a.astype("uint8"), "RGBA").save(d + r"\logo-3d-english-3-white-transparent.png")
im = Image.open(d + r"\logo-3d-english-3-white-transparent.png")
s = Image.new("RGBA", (im.width + 40, im.height + 40), (9, 12, 23, 255)); s.paste(im, (20, 20), im)
s.convert("RGB").save(d + r"\dark-white-check.png"); print(x0, x1, w)
