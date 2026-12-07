import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

LOGO, OUT = sys.argv[1:3]
W, H, M, S = 1080, 1350, 80, 2
BG, TXT, GREY = "#FCFAF7", "#3A302B", "#6F615A"
ACC, ACC_T, BOX = "#E8892B", "#B85A12", "#FCEBDB"

def lora(sz, w=600):
    f = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf", sz * S)
    f.set_variation_by_axes([w])
    return f

def inter(sz, w="Regular"):
    return ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf", sz * S)

def P(v): return int(v * S)

img = Image.new("RGBA", (W * S, H * S), BG)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, P(W), P(10)], fill="#AAC221")
d.text((P(W - M - 50), P(44)), "2/4", font=inter(26, "SemiBold"), fill=GREY)

y = 110
d.text((P(M), P(y)), "CUM LUCRĂM", font=inter(26, "SemiBold"), fill=ACC_T)
y += 58
d.text((P(M), P(y)), "Un singur lucru.", font=lora(76), fill=TXT)
y += 92
d.text((P(M), P(y)), "Nu zece.", font=lora(76), fill=ACC_T)
y += 112
d.text((P(M), P(y)), "Fiecare întâlnire se termină cu ceva concret", font=inter(32), fill=GREY)
y += 44
d.text((P(M), P(y)), "de încercat acasă în săptămâna care urmează.", font=inter(32), fill=GREY)

notes = [
    ("1", "Luni seara", "îl exersăm împreună, în grup.", -1.5),
    ("2", "În săptămâna care urmează", "îl încerci acasă, cu copilul tău.", 1.2),
    ("3", "La întâlnirea următoare", "vedem ce a mers și ajustăm.", -1.0),
]
ny = 500
nw, nh = 860, 175
for num, head, body, ang in notes:
    card = Image.new("RGBA", (P(nw + 60), P(nh + 60)), (0, 0, 0, 0))
    sh = Image.new("RGBA", card.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([P(30), P(36), P(30 + nw), P(36 + nh)], fill=(58, 48, 43, 45))
    sh = sh.filter(ImageFilter.GaussianBlur(P(8)))
    card = Image.alpha_composite(card, sh)
    cd = ImageDraw.Draw(card)
    cd.rectangle([P(30), P(30), P(30 + nw), P(30 + nh)], fill=BOX)
    # magnet
    cd.ellipse([P(30 + nw / 2 - 18), P(30 - 18), P(30 + nw / 2 + 18), P(30 + 18)], fill=ACC)
    cd.text((P(70), P(30 + 30)), num, font=lora(96, 700), fill=ACC)
    cd.text((P(175), P(30 + 44)), head, font=inter(36, "Bold"), fill=TXT)
    cd.text((P(175), P(30 + 96)), body, font=inter(32), fill=TXT)
    card = card.rotate(ang, resample=Image.BICUBIC, expand=True)
    x = P(W / 2) - card.width // 2
    img.alpha_composite(card, (x, P(ny) - P(30)))
    ny += nh + 38

logo = Image.open(LOGO).convert("RGBA")
lw = 170
lh = round(logo.height * lw / logo.width)
logo = logo.resize((P(lw), P(lh)), Image.LANCZOS)
img.alpha_composite(logo, (P(W - M - lw), P(H - 30 - lh)))

img = img.resize((W, H), Image.LANCZOS).convert("RGB")
img.save(OUT, quality=93)
