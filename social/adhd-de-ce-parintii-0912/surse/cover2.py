import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

LOGO, PHOTO, OUT, PLATFORM = sys.argv[1:5]
W, H, S = 1080, 1350, 2
M = 130 if PLATFORM == "fb" else 80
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

# fotografia cu ceasul, sus, cu trecere lină spre fundal
PH = 560
ph = Image.open(PHOTO).convert("RGB")
sc = W * S / ph.width
ph = ph.resize((W * S, round(ph.height * sc)), Image.LANCZOS)
ph = ph.crop((0, 0, W * S, P(PH))).convert("RGBA")
fade = Image.new("L", (W * S, P(PH)), 255)
fd = ImageDraw.Draw(fade)
for i in range(P(130)):
    fd.line([0, P(PH) - 1 - i, W * S, P(PH) - 1 - i], fill=int(255 * i / P(130)))
img.paste(ph, (0, 0), fade)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, P(W), P(10)], fill="#AAC221")

# momentele zilei marcate pe cadranul ceasului
CX, CY, RD = 540, 328, 166
def onclock(hours, r):
    a = math.radians(hours % 12 * 30)
    return CX + r * math.sin(a), CY - r * math.cos(a)
for hrs, lab in ((7.5, "7:30"), (17, "17:00"), (21, "21:00")):
    x1, y1 = onclock(hrs, RD)
    x2, y2 = onclock(hrs, 246)
    d.line([P(x1), P(y1), P(x2), P(y2)], fill=ACC, width=P(3))
    d.ellipse([P(x1 - 11), P(y1 - 11), P(x1 + 11), P(y1 + 11)], fill=ACC, outline="#FFFFFF", width=P(3))
    f = inter(30, "Bold")
    tw = d.textlength(lab, font=f) / S
    d.rounded_rectangle([P(x2 - tw / 2 - 20), P(y2 - 26), P(x2 + tw / 2 + 20), P(y2 + 26)], radius=P(26), fill=ACC)
    d.text((P(x2), P(y2)), lab, font=f, fill="#FFFFFF", anchor="mm")

y = 578
d.text((P(M), P(y)), "ADHD • GRUP PENTRU PĂRINȚI", font=inter(26, "SemiBold"), fill=ACC_T)
y += 46
d.text((P(M), P(y)), "De ce vin părinții,", font=lora(70), fill=TXT)
y += 86
d.text((P(M), P(y)), "nu copilul?", font=lora(70), fill=ACC_T)


# ---------- iconițe cu linie: „dezordinea” fiecărui moment
def icon_layer(draw_fn, size=150, angle=0):
    lay = Image.new("RGBA", (P(size), P(size)), (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(lay), size)
    return lay.rotate(angle, resample=Image.BICUBIC)


def lw():
    return P(4.5)


def shoes(dd, s):
    # pantof 1
    dd.line([P(18), P(70), P(18), P(98), P(112), P(98), P(112), P(86), P(80), P(76), P(58), P(52), P(40), P(52), P(36), P(66), P(18), P(70)],
            fill=LINE, width=lw(), joint="curve")
    dd.line([P(50), P(62), P(60), P(70)], fill=LINE, width=lw())
    dd.line([P(56), P(56), P(66), P(64)], fill=LINE, width=lw())
    # pantof 2, căzut
    dd.arc([P(70), P(104), P(140), P(140)], 200, 340, fill=ACC, width=lw())
    dd.line([P(76), P(128), P(134), P(128)], fill=ACC, width=lw())


def homework(dd, s):
    dd.rounded_rectangle([P(22), P(38), P(102), P(128)], radius=P(6), outline=LINE, width=lw())
    for yy in (62, 82, 102):
        dd.line([P(36), P(yy), P(88), P(yy)], fill=LINE, width=P(3))
    # creion pe diagonală
    dd.line([P(84), P(124), P(136), P(28)], fill=ACC, width=P(10))
    dd.polygon([P(80), P(132), P(84), P(116), P(94), P(122)], fill=ACC_T)
    # foaie mototolită
    dd.ellipse([P(104), P(104), P(138), P(136)], outline=LINE, width=lw())
    dd.line([P(112), P(114), P(128), P(126)], fill=LINE, width=P(3))


def bedtime(dd, s):
    # lună
    dd.ellipse([P(70), P(14), P(126), P(70)], fill=ACC)
    dd.ellipse([P(88), P(6), P(140), P(58)], fill=BOX)
    # cuburi de jucărie împrăștiate
    cube = Image.new("RGBA", (P(60), P(60)), (0, 0, 0, 0))
    ImageDraw.Draw(cube).rounded_rectangle([P(4), P(4), P(52), P(52)], radius=P(6), outline=LINE, width=lw())
    ImageDraw.Draw(cube).text((P(28), P(28)), "A", font=inter(26, "Bold"), fill=LINE, anchor="mm")
    base = dd._image
    base.alpha_composite(cube.rotate(14, resample=Image.BICUBIC, expand=True), (P(14), P(64)))
    c2 = Image.new("RGBA", (P(52), P(52)), (0, 0, 0, 0))
    ImageDraw.Draw(c2).rounded_rectangle([P(4), P(4), P(44), P(44)], radius=P(6), outline=LINE, width=lw())
    ImageDraw.Draw(c2).ellipse([P(18), P(18), P(30), P(30)], fill=ACC)
    base.alpha_composite(c2.rotate(-22, resample=Image.BICUBIC, expand=True), (P(84), P(84)))


cards = [("7:30", "plecarea", shoes, -3), ("17:00", "temele", homework, 2), ("21:00", "culcarea", bedtime, -2)]
gap = 24
cw = (W - 2 * M - 2 * gap) / 3
ctop, ch = 838, 320
for i, (t, lab, fn, ang) in enumerate(cards):
    x0 = M + i * (cw + gap)
    card = Image.new("RGBA", (P(cw + 40), P(ch + 40)), (0, 0, 0, 0))
    sh = Image.new("RGBA", card.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([P(20), P(26), P(20 + cw), P(26 + ch)], radius=P(26), fill=(58, 48, 43, 40))
    card = Image.alpha_composite(card, sh.filter(ImageFilter.GaussianBlur(P(8))))
    cd = ImageDraw.Draw(card)
    cd.rounded_rectangle([P(20), P(20), P(20 + cw), P(20 + ch)], radius=P(26), fill=BOX)
    ic = icon_layer(fn)
    card.alpha_composite(ic, (P(20 + cw / 2) - ic.width // 2, P(42)))
    cd.text((P(20 + cw / 2), P(20 + 212)), t, font=lora(46, 700), fill=ACC, anchor="mm")
    cd.text((P(20 + cw / 2), P(20 + 268)), lab, font=inter(30, "SemiBold"), fill=TXT, anchor="mm")
    card = card.rotate(ang, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(card, (P(x0 + cw / 2) - card.width // 2, P(ctop + ch / 2) - card.height // 2))

d = ImageDraw.Draw(img)
d.text((P(M), P(1218)), "Acolo ești tu.", font=lora(52), fill=ACC_T)

logo = Image.open(LOGO).convert("RGBA")
lwid = 160
logo = logo.resize((P(lwid), P(lwid * logo.height / logo.width)), Image.LANCZOS)
img.alpha_composite(logo, (P(W - M) - logo.width, P(H - 34) - logo.height))

if PLATFORM == "ig":
    f = inter(26, "SemiBold")
    d.rounded_rectangle([P(W - 80 - 80), P(34), P(W - 80), P(80)], radius=P(23), fill=(255, 255, 255, 230))
    d.text((P(W - 80 - 40), P(57)), "1/4", font=f, fill=GREY, anchor="mm")
    d.text((P(M), P(1300)), "glisează →", font=f, fill=ACC_T, anchor="lm")

img.resize((W, H), Image.LANCZOS).convert("RGB").save(OUT, quality=93)
