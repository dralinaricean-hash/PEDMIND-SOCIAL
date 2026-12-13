"""Coperta cu fotografie · „Nu doar minutele contează” · 14 dec 2026."""
import sys
from PIL import Image, ImageDraw, ImageFont

FOTO, LOGO, OUT, PLATFORM = sys.argv[1:5]
W, H = 1080, 1350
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

m = 130 if PLATFORM == "facebook" else 80
img = Image.open(FOTO).convert("RGB").resize((W, H), Image.LANCZOS)

# voal crem discret pe zona de sus, care se stinge spre masă
veil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
vd = ImageDraw.Draw(veil)
for y in range(0, 640):
    a = 120 if y < 480 else int(120 * (640 - y) / 160)
    vd.line([(0, y), (W, y)], fill=(252, 250, 247, a))
img = Image.alpha_composite(img.convert("RGBA"), veil).convert("RGB")
d = ImageDraw.Draw(img)

d.rectangle([0, 0, W, 14], fill=GREEN)
lab = "ECRANE · RECOMANDĂRI AAP 2026"
fl = inter(24, "SemiBold")
lw = d.textlength(lab, font=fl)
d.rounded_rectangle([m, 96, m + lw + 44, 146], radius=25, fill=ACC)
d.text((m + 22, 121), lab, font=fl, fill="white", anchor="lm")
if PLATFORM == "instagram":
    d.text((W - m, 121), "Glisează →", font=inter(26, "SemiBold"), fill=ACC_T, anchor="rm")

ft = lora(80); y = 196
for line in wrap(d, "Nu doar minutele contează.", ft, W - 2*m):
    d.text((m, y), line, font=ft, fill=TXT); y += 98
y += 22
fs = inter(36, "Medium")
for line in wrap(d, "5 întrebări mai utile decât „Cât stă pe telefon?”", fs, W - 2*m):
    d.text((m, y), line, font=fs, fill=ACC_T); y += 50

logo = Image.open(LOGO).convert("RGBA")
lw2 = 170; lh2 = int(logo.height * lw2 / logo.width)
logo = logo.resize((lw2, lh2), Image.LANCZOS)
cx, cy = W - m - lw2 - 24, H - 70 - lh2 - 24
d.rounded_rectangle([cx, cy, W - m, H - 70], radius=18, fill="white")
img.paste(logo, (cx + 12, cy + 12), logo)
img.save(OUT, quality=95)
