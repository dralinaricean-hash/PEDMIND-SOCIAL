"""Carusel „Organizarea se învață” (11 dec 2026) — stratul de text al copertei (PNG transparent 1080x1350).
Se pune peste fotografia cu ghiozdanul (Canva, design DAHdLeYzTII), pe pagini de 1080x1350.
Fotografia e generată cu IA (straturi Canva) -> eticheta vizibilă „Imagine generată cu IA” (AI Act art. 50).
FB: margini laterale 130 px, fără „glisează”. IG: margini 80 px, cu „glisează”.
Utilizare: python3 coperta_overlay.py LOGO OUT_DIR [fb ig]"""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
TXT = "#3A302B"; GREY = "#6F615A"; GREEN = "#AAC221"
ACC = "#E8892B"; ACC_TXT = "#B85A12"
INS = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
INR = "/usr/share/fonts/opentype/inter/Inter-Regular.otf"
LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
LOGO, OUT = sys.argv[1:3]


def lora(size, wght=600):
    f = ImageFont.truetype(LORA, size); f.set_variation_by_axes([wght]); return f


def F(p, s):
    return ImageFont.truetype(p, s)


def frame(platform):
    mx = 130 if platform == "fb" else 80
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # voal crem, care se îndesește spre jos, ca textul să se citească pe parchet
    fade = Image.new("RGBA", (W, H), (0, 0, 0, 0)); fd = ImageDraw.Draw(fade)
    y0, y1 = 600, 860
    for y in range(y0, H):
        a = 235 if y >= y1 else int(235 * ((y - y0) / (y1 - y0)) ** 1.4)
        fd.line((0, y, W, y), fill=(252, 250, 247, a))
    img = Image.alpha_composite(img, fade)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 14), fill=GREEN)

    d.text((mx, 790), "ORGANIZARE · FUNCȚII EXECUTIVE", font=F(INS, 28), fill=ACC_TXT)
    tf = lora(80, 600)
    d.text((mx, 840), "Nu e lene.", font=tf, fill=TXT)
    d.text((mx, 938), "Organizarea", font=tf, fill=ACC_TXT)
    d.text((mx, 1036), "se învață.", font=tf, fill=ACC_TXT)
    d.text((mx, 1150), "Cum îl ajuți pe copil, un pas pe rând.", font=F(INR, 34), fill=GREY)

    if platform == "ig":
        lab = "Glisează  →"; f = F(INS, 26)
        lw = d.textlength(lab, font=f) + 48
        d.rounded_rectangle((mx, 1218, mx + lw, 1270), 26, fill=ACC)
        d.text((mx + lw / 2, 1244), lab, font=f, fill="white", anchor="mm")
    d.text((mx, 1300), "Imagine generată cu IA", font=F(INR, 20), fill=GREY)

    lg = Image.open(LOGO).convert("RGBA"); lg.thumbnail((170, 170), Image.LANCZOS)
    img.paste(lg, (W - mx - lg.width, H - 40 - lg.height), lg)
    return img


for p in (sys.argv[3:] or ("fb", "ig")):
    frame(p).save(f"{OUT}/coperta_strat_{p}.png")
