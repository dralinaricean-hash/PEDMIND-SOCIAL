import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

LOGO, OUT = sys.argv[1:3]
W, H, M, S = 1080, 1350, 80, 2
BG, TXT, GREY, LINE = "#FCFAF7", "#3A302B", "#6F615A", "#7D6E66"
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
d.text((P(W - M - 50), P(44)), "3/4", font=inter(26, "SemiBold"), fill=GREY)

y = 110
d.text((P(M), P(y)), "DE ÎNCERCAT DE AZI", font=inter(26, "SemiBold"), fill=ACC_T)
y += 56
d.text((P(M), P(y)), "Trei reguli", font=lora(72), fill=TXT)
y += 88
d.text((P(M), P(y)), "ale casei.", font=lora(72), fill=ACC_T)
y += 112
d.text((P(M), P(y)), "Scrie ce are de făcut, nu ce nu are voie.", font=inter(32), fill=GREY)

rules = [("Nu mai țipa!", "Vorbim încet în casă."),
         ("Nu mai arunca hainele!", "Hainele merg în coș."),
         ("Nu te mai ridica de la masă!", "La masă stăm pe scaun.")]
ny = 480
nw, nh = 880, 170
for i, (no, yes) in enumerate(rules):
    ang = (-1.2, 1.0, -0.8)[i]
    card = Image.new("RGBA", (P(nw + 60), P(nh + 60)), (0, 0, 0, 0))
    sh = Image.new("RGBA", card.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([P(30), P(36), P(30 + nw), P(36 + nh)], fill=(58, 48, 43, 45))
    card = Image.alpha_composite(card, sh.filter(ImageFilter.GaussianBlur(P(8))))
    cd = ImageDraw.Draw(card)
    cd.rectangle([P(30), P(30), P(30 + nw), P(30 + nh)], fill=BOX)
    cd.ellipse([P(30 + nw / 2 - 18), P(12), P(30 + nw / 2 + 18), P(48)], fill=ACC)
    # varianta „nu”, tăiată
    fno = inter(30)
    cd.text((P(80), P(30 + 40)), no, font=fno, fill="#9C8F88")
    tw = cd.textlength(no, font=fno)
    ty = P(30 + 40) + P(19)
    cd.line([P(76), ty, P(84) + tw, ty], fill="#9C8F88", width=P(3))
    # varianta pozitivă
    cd.text((P(80), P(30 + 92)), "→", font=inter(38, "Bold"), fill=ACC)
    cd.text((P(132), P(30 + 90)), yes, font=inter(38, "Bold"), fill=TXT)
    card = card.rotate(ang, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(card, (P(W / 2) - card.width // 2, P(ny) - P(30)))
    ny += nh + 34

d = ImageDraw.Draw(img)
y = ny + 6
d.text((P(M), P(y)), "Puneți-le unde le vede.", font=inter(33, "Bold"), fill=ACC_T)
d.text((P(M), P(y + 48)), "Spune-i de fiecare dată când respectă una.", font=inter(31), fill=TXT)

logo = Image.open(LOGO).convert("RGBA")
lw = 150
logo = logo.resize((P(lw), P(lw * logo.height / logo.width)), Image.LANCZOS)
img.alpha_composite(logo, (P(W - M) - logo.width, P(H - 30) - logo.height))

img.resize((W, H), Image.LANCZOS).convert("RGB").save(OUT, quality=93)
