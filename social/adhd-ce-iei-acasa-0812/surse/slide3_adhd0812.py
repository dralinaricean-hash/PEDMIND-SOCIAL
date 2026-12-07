import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

LOGO, OUT = sys.argv[1:3]
W, H, M, S = 1080, 1350, 80, 2
BG, TXT, GREY = "#FCFAF7", "#3A302B", "#6F615A"
ACC, ACC_T, BOX, LINE = "#E8892B", "#B85A12", "#FCEBDB", "#E3DCD6"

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
d.text((P(W - M - 50), P(44)), "3/4", font=inter(26, "SemiBold"), fill=GREY)

y = 110
d.text((P(M), P(y)), "DE ȘTIUT", font=inter(26, "SemiBold"), fill=ACC_T)
y += 58
d.text((P(M), P(y)), "Nu în locul tratamentului.", font=lora(68), fill=TXT)
y += 86
d.text((P(M), P(y)), "Alături de el.", font=lora(68), fill=ACC_T)

def card(x, y, w, h, fill, outline, head, body, ang, magnet):
    c = Image.new("RGBA", (P(w + 60), P(h + 60)), (0, 0, 0, 0))
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([P(30), P(36), P(30 + w), P(36 + h)], fill=(58, 48, 43, 45))
    c = Image.alpha_composite(c, sh.filter(ImageFilter.GaussianBlur(P(8))))
    cd = ImageDraw.Draw(c)
    cd.rectangle([P(30), P(30), P(30 + w), P(30 + h)], fill=fill, outline=outline, width=P(3) if outline else 0)
    cd.ellipse([P(30 + w / 2 - 18), P(12), P(30 + w / 2 + 18), P(48)], fill=magnet)
    yy = 30 + 70
    for line in head:
        cd.text((P(60), P(yy)), line, font=inter(36, "Bold"), fill=TXT)
        yy += 46
    yy += 18
    for line in body:
        cd.text((P(60), P(yy)), line, font=inter(30, "SemiBold"), fill=ACC_T)
        yy += 40
    c = c.rotate(ang, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(c, (P(x) - P(30), P(y) - P(30)))

cw, ch = 400, 300
card(M, 440, cw, ch, "#FFFFFF", LINE, ["Tratamentul", "recomandat", "de medic"], ["rămâne de bază"], 1.5, "#7D6E66")
card(W - M - cw, 440, cw, ch, BOX, None, ["Ce exersezi", "în grup", "și acasă"], ["îl completează"], -1.5, ACC)
# plus sign between
pf = lora(110, 700)
tw = d.textlength("+", font=pf)
d.text(((P(W) - tw) / 2, P(520)), "+", font=pf, fill=ACC)

# highlight box
by = 830
d.rounded_rectangle([P(M), P(by), P(W - M), P(by + 170)], radius=P(22), fill="#FFFFFF", outline=LINE, width=P(2))
d.rectangle([P(M), P(by), P(M + 10), P(by + 170)], fill=ACC)
d.text((P(M + 50), P(by + 40)), "Acolo unde e cel mai greu:", font=inter(36), fill=TXT)
d.text((P(M + 50), P(by + 92)), "acasă.", font=lora(46), fill=ACC_T)

# source
d.text((P(M), P(1215)), "Sursa: Daley et al. (2014), Journal of the American",
       font=inter(22), fill=GREY)
d.text((P(M), P(1245)), "Academy of Child and Adolescent Psychiatry, 53(8).",
       font=inter(22), fill=GREY)

logo = Image.open(LOGO).convert("RGBA")
lw = 170
lh = round(logo.height * lw / logo.width)
logo = logo.resize((P(lw), P(lh)), Image.LANCZOS)
img.alpha_composite(logo, (P(W - M - lw), P(H - 30 - lh)))

img.resize((W, H), Image.LANCZOS).convert("RGB").save(OUT, quality=93)
