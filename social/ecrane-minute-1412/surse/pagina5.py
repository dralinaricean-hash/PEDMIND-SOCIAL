"""Imaginea 5 · final: sigla, salvează/trimite, surse."""
import sys
from PIL import Image, ImageDraw, ImageFont

LOGO, OUT = sys.argv[1:3]
W, H, m = 1080, 1350, 80
BG = "#FCFAF7"; GREEN = "#AAC221"; TXT = "#3A302B"; ACC = "#1F7A8C"; ACC_T = "#155E6B"; CARD = "#DDEFF2"; GREY = "#6F615A"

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

img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
d.rectangle([0, 0, W, 14], fill=GREEN)
d.text((W - m, 70), "5/5", font=inter(24, "Medium"), fill=GREY, anchor="rm")

logo = Image.open(LOGO).convert("RGBA")
lw = 400; lh = int(logo.height * lw / logo.width)
logo = logo.resize((lw, lh), Image.LANCZOS)
img.paste(logo, ((W - lw) // 2, 130), logo)

y = 130 + lh + 70
ft = lora(56)
for line in wrap(d, "Ți-a fost de folos?", ft, W - 2*m):
    d.text((W // 2, y), line, font=ft, fill=TXT, anchor="mt"); y += 70
y += 30
fp = inter(32, "SemiBold")
for txt in ["Salvează postarea", "Trimite-o celuilalt părinte"]:
    tw = d.textlength(txt, font=fp)
    x0 = (W - tw) // 2 - 40
    d.rounded_rectangle([x0, y, x0 + tw + 80, y + 70], radius=35, fill=CARD, outline=ACC, width=3)
    d.text((W // 2, y + 36), txt, font=fp, fill=ACC_T, anchor="mm")
    y += 92

# sursele, jos
fs = inter(22); fsb = inter(22, "SemiBold")
src = [
    "American Academy of Pediatrics. (2026). Digital ecosystems, children, and adolescents [Policy statement]. Pediatrics.",
    "AAP Center of Excellence on Social Media and Youth Mental Health. (2026). Kids & screen time: How to use the 5 C's of media guidance. HealthyChildren.org.",
]
lines = []
for s in src: lines += wrap(d, s, fs, W - 2*m) + [""]
yb = H - 70 - 32 - len(lines) * 30 - 40
d.text((m, yb), "Surse", font=fsb, fill=GREY); yb += 34
for ln in lines:
    if ln: d.text((m, yb), ln, font=fs, fill=GREY)
    yb += 30 if ln else 10
d.text((m, H - 70 - 28), "Postare realizată cu ajutorul AI.", font=fs, fill=GREY)
img.save(OUT, quality=95)
print(y, yb)
