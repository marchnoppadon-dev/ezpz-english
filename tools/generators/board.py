from PIL import Image, ImageDraw, ImageFont
B = r"D:\ClaudeCode\ezpz-english\brand"
L, D = (246, 248, 251), (9, 12, 23)
try:
    F = ImageFont.truetype(r"C:\Windows\Fonts\tahoma.ttf", 26); FB = ImageFont.truetype(r"C:\Windows\Fonts\tahomabd.ttf", 30)
except OSError:
    F = FB = ImageFont.load_default()
def fit(im, w, h):
    s = min(w / im.width, h / im.height); return im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
def trim(p):
    im = Image.open(p).convert("RGBA"); return im.crop(im.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox())
rows = [
    ("1  ลูกโป่ง 3D ทั้งคำ (Flow)", trim(B + r"\flow-3d-v2-english\logo-3d-english-3-transparent.png"), trim(B + r"\flow-3d-v2-english\logo-3d-english-3-white-transparent.png")),
    ("2  แนวนอน: ลูกโป่ง + English ตัวหนังสือ", trim(B + r"\lockups\lockup-A-light.png"), trim(B + r"\lockups\lockup-A-dark.png")),
    ("3  ป้ายแท็ก English (สนุก)", trim(B + r"\lockups\lockup-C-light.png"), trim(B + r"\lockups\lockup-C-dark.png")),
    ("4  ไม่มี English (ใช้ที่เล็กๆ)", trim(B + r"\lockups\mark.png"), trim(B + r"\lockups\mark.png")),
]
cw, ch, pad, head = 820, 380, 30, 50
W = 2 * cw + 3 * pad
H = len(rows) * (ch + head + pad) + pad + 340
s = Image.new("RGB", (W, H), (255, 255, 255)); dr = ImageDraw.Draw(s)
y = pad
for title, li, di in rows:
    dr.text((pad, y), title, font=FB, fill=(15, 27, 51)); y += head
    for k, (im, col) in enumerate(((li, L), (di, D))):
        x = pad + k * (cw + pad); cell = Image.new("RGBA", (cw, ch), col + (255,)); f = fit(im, cw - 80, ch - 60)
        cell.paste(f, ((cw - f.width) // 2, (ch - f.height) // 2), f); s.paste(cell.convert("RGB"), (x, y))
    y += ch + pad
dr.text((pad, y), "5  ไอคอนแอป / favicon", font=FB, fill=(15, 27, 51)); y += head
for k, name in enumerate(("lockup-D-dark.png", "lockup-E-dark.png")):
    ic = fit(Image.open(B + r"\lockups\\" + name).convert("RGBA"), 240, 240); s.paste(ic, (pad + k * 270, y), ic)
for sz, x in ((96, 620), (64, 760), (32, 870), (16, 940)):
    ic = Image.open(B + r"\lockups\lockup-E-dark.png").convert("RGBA").resize((sz, sz), Image.LANCZOS); s.paste(ic, (x, y + 120 - sz // 2), ic)
dr.text((620, y + 200), "E icon at 96 / 64 / 32 / 16 px", font=F, fill=(85, 98, 122))
s.save(B + r"\logo-options.png"); print(s.size)
