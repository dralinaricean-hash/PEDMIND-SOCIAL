"""Imaginea 4 · „Alegeți una singură săptămâna aceasta.”"""
import sys
from PIL import Image, ImageDraw, ImageFont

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

img = Image.open(FOTO).convert("RGB").resize((W, H), Image.LANCZOS)
veil = Image.new("RGBA", (W, H), (0, 0, 0, 0)); vd = ImageDraw.Draw(veil)
for y in range(0, 820):
    a = 60 if y < 600 else int(60 * (820 - y) / 220)
    vd.line([(0, y), (W, y)], fill=(252, 250, 247, a))
img = Image.alpha_composite(img.convert("RGBA"), veil).convert("RGB")
d = ImageDraw.Draw(img)

d.rectangle([0, 0, W, 14], fill=GREEN)
d.text((W - m, 70), "4/5", font=inter(24, "Medium"), fill=GREY, anchor="rm")
lab = "DE ÎNCERCAT"; fl = inter(24, "SemiBold"); lw = d.textlength(lab, font=fl)
d.rounded_rectangle([m, 46, m + lw + 44, 96], radius=25, fill=ACC)
d.text((m + 22, 71), lab, font=fl, fill="white", anchor="lm")

y = 140; ft = lora(76)
for line in wrap(d, "Alegeți una singură săptămâna aceasta.", ft, W - 2*m):
    d.text((m, y), line, font=ft, fill=TXT); y += 92
y += 24; fb = inter(34)
for line in wrap(d, "Nu trebuie să le rezolvați pe toate deodată. Alegeți întrebarea care vă pune cel mai des pe gânduri și urmăriți-o șapte zile.", fb, W - 2*m):
    d.text((m, y), line, font=fb, fill=TXT); y += 48

# cele 5 buline
y += 50; br = 34; gap = 28
for i in range(5):
    x = m + i * (2*br + gap)
    d.ellipse([x, y, x + 2*br, y + 2*br], fill=ACC)
    d.text((x + br, y + br + 1), str(i+1), font=lora(38, 700), fill="white", anchor="mm")
y += 2*br + 26
fq = inter(32, "SemiBold")
for line in wrap(d, "Care e cea mai grea la voi? Scrieți numărul ei în comentarii.", fq, W - 2*m):
    d.text((m, y), line, font=fq, fill=ACC_T); y += 44

logo = Image.open(LOGO).convert("RGBA")
lw2 = 170; lh2 = int(logo.height * lw2 / logo.width)
logo = logo.resize((lw2, lh2), Image.LANCZOS)
cx, cy = W - m - lw2 - 24, H - 70 - lh2 - 24
d.rounded_rectangle([cx, cy, W - m, H - 70], radius=18, fill="white")
img.paste(logo, (cx + 12, cy + 12), logo)
img.save(OUT, quality=95)
print("ultimul y:", y)
