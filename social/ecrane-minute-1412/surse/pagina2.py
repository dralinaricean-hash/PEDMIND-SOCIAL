"""Imaginea 2 · întrebările 1–3, pe fotografia cu copilul în fotoliu."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FOTO, LOGO, OUT = sys.argv[1:4]
W, H, m = 1080, 1350, 80
GREEN = "#AAC221"; TXT = "#3A302B"; ACC = "#1F7A8C"; ACC_T = "#155E6B"; GREY = "#6F615A"

def lora(size, w=600):
    f = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf", size)
    f.set_variation_by_axes([w]); return f
def inter(size, style="Regular"):
    return ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{style}.otf", size)
def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

src = Image.open(FOTO).convert("RGB")
src = src if src.size == (1080, 1350) else src.crop((10, 0, 539, 661))
img = src.resize((W, H), Image.LANCZOS)

veil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
vd = ImageDraw.Draw(veil)
for y in range(0, 640):
    a = 60 if y < 380 else int(60 * (640 - y) / 260)
    vd.line([(0, y), (W, y)], fill=(252, 250, 247, a))
img = Image.alpha_composite(img.convert("RGBA"), veil).convert("RGB")
d = ImageDraw.Draw(img)

d.rectangle([0, 0, W, 14], fill=GREEN)
d.text((W - m, 70), "2/5", font=inter(24, "Medium"), fill=GREY, anchor="rm")
lab = "ÎNTREBĂRILE 1–3"
fl = inter(24, "SemiBold"); lw = d.textlength(lab, font=fl)
d.rounded_rectangle([m, 46, m + lw + 44, 96], radius=25, fill=ACC)
d.text((m + 22, 71), lab, font=fl, fill="white", anchor="lm")

items = [
    ("1", "Cum e copilul tău?", "Același joc poate liniști un copil și poate agita altul."),
    ("2", "Ce anume urmărește sau joacă?", None),
    ("3", "Ecranul e singurul lucru care îl calmează sau îl adoarme?", None),
]
y = 136
tx = m + 84; maxw = W - m - tx
fq = lora(44); fs = inter(30)
for n, q, sub in items:
    br = 30
    d.ellipse([m, y + 2, m + 2*br, y + 2 + 2*br], fill=ACC)
    d.text((m + br, y + 2 + br + 1), n, font=lora(34, 700), fill="white", anchor="mm")
    for line in wrap(d, q, fq, maxw):
        d.text((tx, y), line, font=fq, fill=TXT); y += 56
    if sub:
        y += 4
        for line in wrap(d, sub, fs, maxw):
            d.text((tx, y), line, font=fs, fill=ACC_T); y += 40
    y += 26

logo = Image.open(LOGO).convert("RGBA")
lw2 = 170; lh2 = int(logo.height * lw2 / logo.width)
logo = logo.resize((lw2, lh2), Image.LANCZOS)
cx, cy = W - m - lw2 - 24, H - 70 - lh2 - 24
d.rounded_rectangle([cx, cy, W - m, H - 70], radius=18, fill="white")
img.paste(logo, (cx + 12, cy + 12), logo)
img.save(OUT, quality=95)
print("ultimul y text:", y)
