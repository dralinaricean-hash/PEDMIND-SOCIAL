import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

LOGO, PHOTO, OUT = sys.argv[1:4]
W, H, M, S = 1080, 1350, 80, 2
BG, TXT, GREY = "#FCFAF7", "#3A302B", "#6F615A"
ACC, ACC_T, BOX = "#E8892B", "#B85A12", "#FCEBDB"


def lora(sz, w=600):
    f = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf", sz * S)
    f.set_variation_by_axes([w])
    return f


def inter(sz, w="Regular"):
    return ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf", sz * S)


def P(v):
    return int(round(v * S))


img = Image.new("RGBA", (W * S, H * S), BG)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, P(W), P(10)], fill="#AAC221")
d.text((P(W - M - 50), P(44)), "2/4", font=inter(26, "SemiBold"), fill=GREY)

y = 110
d.text((P(M), P(y)), "DE CE PĂRINȚII", font=inter(26, "SemiBold"), fill=ACC_T)
y += 56
d.text((P(M), P(y)), "Cele grele nu se întâmplă", font=lora(66), fill=TXT)
y += 82
d.text((P(M), P(y)), "în cabinet.", font=lora(66), fill=ACC_T)

# fotografia, cu colțuri rotunjite și umbră
ph = Image.open(PHOTO).convert("RGB")
pw, phh = W - 2 * M, 470
sc = max(P(pw) / ph.width, P(phh) / ph.height)
ph = ph.resize((round(ph.width * sc), round(ph.height * sc)), Image.LANCZOS)
ox = (ph.width - P(pw)) // 2
oy = max(0, round((ph.height - P(phh)) * 0.35))
ph = ph.crop((ox, oy, ox + P(pw), oy + P(phh)))
mask = Image.new("L", ph.size, 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, ph.width, ph.height], radius=P(28), fill=255)
top = 372
sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
ImageDraw.Draw(sh).rounded_rectangle([P(M), P(top + 8), P(M + pw), P(top + phh + 8)], radius=P(28), fill=(58, 48, 43, 50))
img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(P(10))))
img.paste(ph, (P(M), P(top)), mask)
d = ImageDraw.Draw(img)

y = top + phh + 50
for line in ("Sunt dimineața, la plecarea spre școală,", "la teme și seara, la culcare."):
    d.text((P(M), P(y)), line, font=inter(34), fill=TXT)
    y += 48
y += 28
box_h = 170
d.rounded_rectangle([P(M), P(y), P(W - M), P(y + box_h)], radius=P(24), fill=BOX)
d.text((P(M + 40), P(y + 34)), "Acolo ești tu, în fiecare zi.", font=inter(34, "Bold"), fill=ACC_T)
d.text((P(M + 40), P(y + 84)), "Ce schimbi tu se simte acasă,", font=inter(31), fill=TXT)
d.text((P(M + 40), P(y + 124)), "unde contează cel mai mult.", font=inter(31), fill=TXT)

logo = Image.open(LOGO).convert("RGBA")
lw = 150
logo = logo.resize((P(lw), P(lw * logo.height / logo.width)), Image.LANCZOS)
img.alpha_composite(logo, (P(W - M) - logo.width, P(H - 30) - logo.height))

img.resize((W, H), Image.LANCZOS).convert("RGB").save(OUT, quality=93)
