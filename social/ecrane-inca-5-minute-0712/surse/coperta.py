"""Reel „Încă 5 minute” (7 dec 2026) — primul cadru / coperta, 1080x1920.
FB: semnătura sus. IG: semnătura jos, deasupra zonei descrierii."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H = 1080, 1920
BG = "#FCFAF7"; TXT = "#3A302B"; GREY = "#6F615A"; LOGOGREY = "#7D6E66"
GREEN = "#AAC221"
ACC = "#1F7A8C"; ACC_TXT = "#155E6B"; CARD = "#DDEFF2"   # accent propus pentru seria „ecrane”
INB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
INS = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
INR = "/usr/share/fonts/opentype/inter/Inter-Regular.otf"
LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
PHOTO, LOGO = sys.argv[1], sys.argv[2]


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


def signature(img, y):
    d = ImageDraw.Draw(img)
    av = avatar(120); img.paste(av, (80, y), av)
    d.text((232, y + 34), "dr. Alina Rîcean", font=F(INB, 34), fill=TXT)
    d.text((232, y + 80), "medic primar psihiatrie pediatrică", font=F(INR, 27), fill=GREY)
    lg = Image.open(LOGO).convert("RGBA"); lg.thumbnail((190, 190), Image.LANCZOS)
    img.paste(lg, (W - 80 - lg.width, y + (136 - lg.height) // 2), lg)


def tablet(d, cx, cy, k=1.0):
    # arcada din logo, ca motiv
    aw, ah = int(640 * k), int(600 * k)
    x0, x1 = cx - aw // 2, cx + aw // 2
    top = cy - ah // 2
    d.arc((x0, top, x1, top + aw), 180, 360, fill="#9CCAD4", width=10)
    d.line((x0 + 5, top + aw // 2, x0 + 5, cy + ah // 2), fill="#9CCAD4", width=10)
    d.line((x1 - 5, top + aw // 2, x1 - 5, cy + ah // 2), fill="#9CCAD4", width=10)
    # tableta, linie în stilul logo-ului
    tw, th = int(470 * k), int(310 * k)
    tx0, ty0 = cx - tw // 2, cy - th // 2 + int(40 * k)
    d.rounded_rectangle((tx0, ty0, tx0 + tw, ty0 + th), 36, outline=LOGOGREY, width=12, fill="white")
    d.ellipse((tx0 + tw - 34, ty0 + th // 2 - 7, tx0 + tw - 20, ty0 + th // 2 + 7), fill=LOGOGREY)
    # play
    px, py = cx - 10, ty0 + int(120 * k)
    d.polygon([(px - 34, py - 44), (px - 34, py + 44), (px + 46, py)], outline=LOGOGREY, width=10, fill=None)
    # bara de progres aproape plină
    by = ty0 + th - int(66 * k)
    d.rounded_rectangle((tx0 + 50, by, tx0 + tw - 70, by + 12), 6, fill="#E6E0DB")
    d.rounded_rectangle((tx0 + 50, by, tx0 + tw - 120, by + 12), 6, fill=ACC)
    d.ellipse((tx0 + tw - 136, by - 10, tx0 + tw - 104, by + 22), fill=ACC)
    # „următorul episod” care pornește singur
    lab = "Următorul episod pornește în 5…"
    f = F(INS, 26)
    lw = d.textlength(lab, font=f) + 44
    lx = cx - lw / 2; ly = cy + ah // 2 - 54
    d.rounded_rectangle((lx, ly, lx + lw, ly + 54), 27, fill=CARD)
    d.text((cx, ly + 27), lab, font=f, fill=ACC_TXT, anchor="mm")


def frame(platform):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 14), fill=GREEN)
    if platform == "fb":
        signature(img, 70); y = 300
    else:
        y = 280
    d.text((80, y), "ECRANE · COPII 3–11 ANI", font=F(INS, 30), fill=ACC_TXT)
    y += 66
    d.text((80, y), "„Încă 5 minute.”", font=lora(118, 700), fill=TXT)
    y += 158
    sf = lora(60, 600)
    d.text((80, y), "Și știi deja", font=sf, fill=ACC_TXT); y += 74
    d.text((80, y), "cum se termină.", font=sf, fill=ACC_TXT); y += 74
    if platform == "fb":
        tablet(d, W // 2, 1110, 1.0)
    else:
        tablet(d, W // 2, 940, 0.78)
    if platform == "ig":
        signature(img, 1225)
    return img


for p in ("fb", "ig"):
    frame(p).save(f"/home/claude/ecrane0712/coperta_{p}.jpg", quality=94)
