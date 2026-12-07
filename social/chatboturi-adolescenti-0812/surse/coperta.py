"""Carusel „Chatboturi și adolescenți” (8 dec 2026) — coperta 1080x1350, v3.
Stânga: titlul. Dreapta: captura reală ChatGPT, întreagă, în telefon, pe arcada plină a logo-ului.
FB: margini laterale 130 px, fără „glisează”. IG: margini 80 px, cu „glisează”."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1350
BG = "#FCFAF7"; TXT = "#3A302B"; GREY = "#6F615A"; GREEN = "#AAC221"
ACC = "#1F7A8C"; ACC_TXT = "#155E6B"; CARD = "#DDEFF2"
INB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
INS = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
INR = "/usr/share/fonts/opentype/inter/Inter-Regular.otf"
LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
PHOTO, LOGO, OUT, SHOT = sys.argv[1:5]


def lora(size, wght=600):
    f = ImageFont.truetype(LORA, size); f.set_variation_by_axes([wght]); return f


def F(p, s):
    return ImageFont.truetype(p, s)


def avatar(d_px):
    im = Image.open(PHOTO).convert("RGB").crop((540, 230, 860, 550)).resize((d_px, d_px), Image.LANCZOS)
    m = Image.new("L", (d_px * 4, d_px * 4), 0)
    ImageDraw.Draw(m).ellipse((0, 0, d_px * 4, d_px * 4), fill=255)
    m = m.resize((d_px, d_px), Image.LANCZOS)
    out = Image.new("RGBA", (d_px + 16, d_px + 16), (0, 0, 0, 0))
    ImageDraw.Draw(out).ellipse((0, 0, d_px + 15, d_px + 15), fill=GREEN)
    out.paste(im, (8, 8), m)
    return out


def signature(img, y, mx):
    d = ImageDraw.Draw(img)
    av = avatar(104); img.paste(av, (mx, y), av)
    d.text((mx + 136, y + 28), "dr. Alina Rîcean", font=F(INB, 31), fill=TXT)
    d.text((mx + 136, y + 70), "medic primar psihiatrie pediatrică", font=F(INR, 24), fill=GREY)
    lg = Image.open(LOGO).convert("RGBA"); lg.thumbnail((160, 160), Image.LANCZOS)
    img.paste(lg, (W - mx - lg.width, y + (120 - lg.height) // 2), lg)


def phone(img, x0, y0, h):
    sh = Image.open(SHOT).convert("RGB")
    bez = 12
    sh_h = h - 2 * bez
    sw = round(sh.width * sh_h / sh.height)
    sh = sh.resize((sw, sh_h), Image.LANCZOS)
    pw = sw + 2 * bez
    # umbră moale
    shadow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(shadow).rounded_rectangle((x0 + 10, y0 + 24, x0 + pw + 10, y0 + h + 24), 52, fill=90)
    shadow = shadow.filter(ImageFilter.GaussianBlur(26))
    img.paste(Image.new("RGB", (W, H), "#2B3A3E"), (0, 0), shadow)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((x0, y0, x0 + pw, y0 + h), 52, fill="#141212")
    m = Image.new("L", (sw, sh_h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, sw, sh_h), 42, fill=255)
    img.paste(sh, (x0 + bez, y0 + bez), m)
    return pw


def frame(platform):
    mx = 130 if platform == "fb" else 80
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 14), fill=GREEN)

    # dreapta: arcada plină + telefonul
    ph_h = 840
    ph_w = round((ph_h - 24) * 852 / 1846) + 24
    ax1 = W - mx; ax0 = ax1 - ph_w - 70
    at, ab = 170, 1080
    aw = ax1 - ax0
    d.rounded_rectangle((ax0, at + aw // 2, ax1, ab), 0, fill=CARD)
    d.pieslice((ax0, at, ax1, at + aw), 180, 360, fill=CARD)
    phone(img, ax0 + (aw - ph_w) // 2, 215, ph_h)
    d = ImageDraw.Draw(img)

    # stânga: eticheta, titlul, subtitlul
    d.text((mx, 64), "CHATBOTURI · ADOLESCENȚI" if platform == "li" else "ECRANE · ADOLESCENȚI", font=F(INS, 26), fill=ACC_TXT)
    y = 210
    lines = ("„Nu pot", "să dorm.", "M-au lăsat", "pe dinafară.”") if platform != "li" else ("Întrebăm", "despre somn", "și ecrane.", "Și despre", "chatboturi?")
    avail = ax0 - mx - 36
    sz = 72
    while max(d.textlength(l, font=lora(sz, 700)) for l in lines) > avail:
        sz -= 1
    tf = lora(sz, 700)
    for line in lines:
        d.text((mx, y), line, font=tf, fill=TXT); y += int(tf.size * 1.2)
    y += 36
    d.rectangle((mx, y, mx + 70, y + 6), fill=ACC); y += 36
    sf = lora(min(42, sz - 12), 600)
    for line in (("I-a scris", "unui chatbot.") if platform != "li" else ("Dvir, Moore & Kelly", "JAACAP, 2026")):
        d.text((mx, y), line, font=sf, fill=ACC_TXT); y += 56

    if platform == "ig":
        lab = "Glisează  →"; f = F(INS, 26)
        lw = d.textlength(lab, font=f) + 48
        d.rounded_rectangle((mx, 1010, mx + lw, 1062), 26, fill=ACC)
        d.text((mx + lw / 2, 1036), lab, font=f, fill="white", anchor="mm")

    d.text((W - 40, 40), "1/5", font=F(INS, 24), fill=GREY, anchor="ra") if False else None
    if platform == "li":
        d.text((W - mx, 64), "1/4", font=F(INS, 26), fill=GREY, anchor="ra")
    signature(img, 1170, mx)
    return img


for p in (sys.argv[5:] or ("fb", "ig")):
    frame(p).save(f"{OUT}/coperta_{p}.jpg", quality=94)
