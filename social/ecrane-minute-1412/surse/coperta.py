"""Coperta „Nu doar minutele contează” · ecrane, 14 dec 2026. Facebook (margini 130) și Instagram (margini 80, „Glisează”)."""
import sys
from PIL import Image, ImageDraw, ImageFont

LOGO = sys.argv[1]
OUT = sys.argv[2]
W, H = 1080, 1350
S = 2  # supersampling pentru forme

BG = "#FCFAF7"; GREEN = "#AAC221"; TXT = "#3A302B"; GREY = "#6F615A"
ACC = "#1F7A8C"; ACC_T = "#155E6B"; CARD = "#DDEFF2"; LIGHT = "#9CCAD4"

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

def render(platform):
    m = 130 if platform == "facebook" else 80
    # strat de forme, supersamplat
    big = Image.new("RGBA", (W*S, H*S), BG)
    g = ImageDraw.Draw(big)
    # arcada din logo, petrol deschis
    cx, top, aw = W//2, 570, 540
    lw = 16
    x0, x1 = cx - aw//2, cx + aw//2
    r = aw//2
    g.arc([x0*S, top*S, x1*S, (top+aw)*S], 180, 360, fill=LIGHT, width=lw*S)
    g.line([(x0+lw//2)*S, (top+r)*S, (x0+lw//2)*S, 1095*S], fill=LIGHT, width=lw*S)
    g.line([(x1-lw//2)*S, (top+r)*S, (x1-lw//2)*S, 1095*S], fill=LIGHT, width=lw*S)
    # cronometru cu linie, în arcadă
    sc, sy, sr = cx, 850, 130
    g.ellipse([(sc-sr)*S, (sy-sr)*S, (sc+sr)*S, (sy+sr)*S], fill=CARD, outline=ACC, width=12*S)
    g.rounded_rectangle([(sc-28)*S, (sy-sr-46)*S, (sc+28)*S, (sy-sr-18)*S], radius=8*S, fill=ACC)
    g.line([sc*S, (sy-sr-18)*S, sc*S, (sy-sr)*S], fill=ACC, width=12*S)
    g.line([sc*S, sy*S, sc*S, (sy-80)*S], fill=ACC, width=12*S)
    g.line([sc*S, sy*S, (sc+55)*S, (sy+30)*S], fill=ACC, width=12*S)
    g.ellipse([(sc-14)*S, (sy-14)*S, (sc+14)*S, (sy+14)*S], fill=ACC)
    # cele 5 buline numerotate, pe arcul arcadei
    import math
    nums = []
    for i, ang in enumerate([200, 240, 270, 300, 340]):
        a = math.radians(ang)
        px = cx + (r+0) * math.cos(a); py = top + r + r * math.sin(a)
        if ang in (200, 340):
            py = top + r + 70; px = x0 if ang == 200 else x1
        br = 42
        g.ellipse([(px-br)*S, (py-br)*S, (px+br)*S, (py+br)*S], fill=ACC, outline=BG, width=8*S)
        nums.append((px, py, str(i+1)))
    img = big.resize((W, H), Image.LANCZOS).convert("RGB")
    d = ImageDraw.Draw(img)
    for px, py, n in nums:
        d.text((px, py+2), n, font=lora(44, 700), fill="white", anchor="mm")
    # banda verde sus
    d.rectangle([0, 0, W, 14], fill=GREEN)
    # eticheta
    lab = "ECRANE · RECOMANDĂRI AAP 2026"
    fl = inter(24, "SemiBold")
    lw_ = d.textlength(lab, font=fl)
    d.rounded_rectangle([m, 96, m + lw_ + 44, 146], radius=25, fill=ACC)
    d.text((m + 22, 121), lab, font=fl, fill="white", anchor="lm")
    if platform == "instagram":
        d.text((W - m, 121), "Glisează →", font=inter(26, "Medium"), fill=ACC_T, anchor="rm")
    # titlul
    ft = lora(80)
    y = 196
    for line in wrap(d, "Nu doar minutele contează.", ft, W - 2*m):
        d.text((m, y), line, font=ft, fill=TXT); y += 98
    # subtitlul
    y += 22
    fs = inter(36, "Medium")
    for line in wrap(d, "5 întrebări mai utile decât „Cât stă pe telefon?”", fs, W - 2*m):
        d.text((m, y), line, font=fs, fill=ACC_T); y += 50
    # sigla pe cartonaș alb jos-dreapta
    logo = Image.open(LOGO).convert("RGBA")
    lw2 = 170; lh2 = int(logo.height * lw2 / logo.width)
    logo = logo.resize((lw2, lh2), Image.LANCZOS)
    cardx, cardy = W - m - lw2 - 24, H - 70 - lh2 - 24
    d.rounded_rectangle([cardx, cardy, W - m, H - 70], radius=18, fill="white")
    img.paste(logo, (cardx + 12, cardy + 12), logo)
    # numărul paginii
    d.text((m, H - 70 - (lh2+24)//2), "1/5", font=inter(24, "Medium"), fill=GREY, anchor="lm")
    img.save(OUT, quality=95)

render(sys.argv[3])
