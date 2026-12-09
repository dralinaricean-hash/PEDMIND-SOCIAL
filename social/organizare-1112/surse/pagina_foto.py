"""Carusel „Organizarea se învață” (11 dec 2026) — imaginile 2–5: fotografiile trimise de dr. Rîcean (foto/),
pe toată suprafața, cu textul pe peretele crem din partea de sus. Aceeași imagine pentru FB și IG (margini 80 px).
Fără etichetă pe imagine (cerut de dr. Rîcean, 9 dec 2026); informarea despre imaginile generate cu IA se face în textul postării (AI Act art. 50 alin. 4–5).
Imaginea 5 are și semnătura Gabrielei Borș (foto/gabriela.jpg, cadru strâns fără mâini, „Psihologie clinică”).
Utilizare: python3 pagina_foto.py LOGO OUT_DIR"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
import coperta as c

c.GABI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "foto", "gabriela.jpg")

W, H, M = 1080, 1350, 80
TXT = "#3A302B"; GREY = "#6F615A"; GREEN = "#AAC221"; ACC_TXT = "#B85A12"
INS = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
INR = "/usr/share/fonts/opentype/inter/Inter-Regular.otf"
LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
HERE = os.path.dirname(os.path.abspath(__file__))
LOGO, OUT = sys.argv[1:3]

PAGES = [
    (2, "chei.png", "PASUL 1 · UN SINGUR LUCRU", ("O problemă pe rând,", "un loc fix pentru ea."),
     "Un bol lângă ușă pentru chei, mereu același. Obiectele mici primesc un breloc mare, care se vede ușor."),
    (3, "lista.png", "PASUL 2 · SCRIE ȘI ÎMPARTE", ("Se scrie pe loc.", "Se face pas cu pas."),
     "Ce se poate uita se notează imediat, în agendă. O sarcină grea se împarte în pași mici."),
    (4, "telefon.png", "PASUL 3 · SIMPLU, NU PERFECT", ("Sistemul nu trebuie", "să fie frumos."),
     "Un memento pe telefon folosit zilnic ajută mai mult decât o agendă colorată, abandonată după o lună."),
    (5, "maini.png", "DUPĂ O GREȘEALĂ", ("O întrebare ajută mai", "mult decât o morală."),
     "„Se poate repara? Ce facem altfel data viitoare?”"),
]


def lora(size, wght=600):
    f = ImageFont.truetype(LORA, size); f.set_variation_by_axes([wght]); return f


def F(p, s):
    return ImageFont.truetype(p, s)


def wrap(d, text, font, width):
    out, line = [], ""
    for w in text.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            line = t
        else:
            out.append(line); line = w
    return out + [line]


def page(num, photo, label, title, body):
    im = Image.open(os.path.join(HERE, "foto", photo)).convert("RGB")
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x0 = (im.width - W) // 2
    img = im.crop((x0, 0, x0 + W, H)).convert("RGBA")
    d0 = ImageDraw.Draw(img)
    bf = F(INR, 33)
    lines = wrap(d0, body, bf, W - 2 * M)
    text_bottom = 300 + 54 * len(lines)
    sig = num == 5  # semnătura Gabrielei Borș pe ultima imagine
    if sig:
        text_bottom += 200
    # voal crem peste perete, ca textul să se citească; se stinge sub text
    veil = np.zeros((H, W), np.float32)
    yy = np.arange(H)
    a = np.clip((text_bottom + 140 - yy) / 160, 0, 1) * 0.78
    veil[:] = a[:, None]
    vm = Image.fromarray((veil * 255).astype("uint8"))
    img.paste(Image.new("RGBA", (W, H), (252, 250, 247, 255)), (0, 0), vm)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 14), fill=GREEN)
    d.text((W - M, 44), f"{num}/5", font=F(INS, 26), fill=GREY, anchor="ra")
    d.text((M, 70), label, font=F(INS, 28), fill=ACC_TXT)
    tf = lora(64, 600)
    d.text((M, 114), title[0], font=tf, fill=TXT)
    d.text((M, 192), title[1], font=tf, fill=ACC_TXT)
    y = 300
    for line in lines:
        d.text((M, y), line, font=bf, fill=TXT); y += 54
    if sig:
        rgb = img.convert("RGB")
        c.signature(rgb, M, y + 24)
        img = rgb.convert("RGBA")
        d = ImageDraw.Draw(img)

    # sigla pe un cartonaș alb, jos-dreapta
    lg = Image.open(LOGO).convert("RGBA"); lg.thumbnail((140, 140), Image.LANCZOS)
    pad = 14; cw, ch = lg.width + 2 * pad, lg.height + 2 * pad
    cx, cy = W - M - cw, H - 36 - ch
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((cx, cy + 6, cx + cw, cy + ch + 6), 20, fill=(58, 48, 43, 70))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(9)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((cx, cy, cx + cw, cy + ch), 20, fill="white")
    img.paste(lg, (cx + pad, cy + pad), lg)
    return img.convert("RGB")


for num, photo, label, title, body in PAGES:
    page(num, photo, label, title, body).save(f"{OUT}/pagina{num}.jpg", quality=94)
