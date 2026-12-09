"""Carusel „Organizarea se învață” (11 dec 2026) — imaginea 2/5: o problemă pe rând, un loc fix.
Sus: holul de la intrare (hol.py), desenat din cod în stilul cerut, cu lumină, umbre și texturi (pereți verzi, ușă deschisă la culoare, consolă închisă,
bolul cu chei pe consolă, breloc mare galben) și post-it-ul „Săptămâna asta: doar cheile.”. Jos: titlu Lora + text Inter.
Folosește desenele din coperta.py. Aceeași imagine pentru FB și IG (margini 80 px).
Utilizare: python3 pagina2.py LOGO OUT_DIR"""
import sys
from PIL import Image, ImageDraw
import coperta as c

c.LOGO, OUT = sys.argv[1:3]
W, H, M = c.W, c.H, 80


def wrap(d, text, font, width):
    out, line = [], ""
    for w in text.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            line = t
        else:
            out.append(line); line = w
    out.append(line)
    return out


import hol

SC_H = 540  # înălțimea scenei

def page():
    img = Image.new("RGB", (W, H), c.BG)
    hol.hallway(img, W, SC_H)
    n = c.note(["Săptămâna", "asta: doar", "cheile."], "#F4CB2C", None, -4, seed=11)
    n = n.resize((int(n.width * 0.56), int(n.height * 0.56)), Image.LANCZOS)
    img.paste(n, (410 - n.width // 2, 165 - n.height // 2), n)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 14), fill=c.GREEN)
    d.text((W - M, 44), "2/5", font=c.F(c.INS, 26), fill="#F4F1EA", anchor="ra")

    d.text((M, 610), "PASUL 1 · UN SINGUR LUCRU", font=c.F(c.INS, 28), fill=c.ACC_TXT)
    tf = c.lora(66, 600)
    d.text((M, 655), "O problemă pe rând,", font=tf, fill=c.TXT)
    d.text((M, 735), "un loc fix pentru ea.", font=tf, fill=c.ACC_TXT)
    body = ("Alegeți împreună lucrul care se pierde cel mai des și găsiți-i un loc fix: "
            "un bol lângă ușă pentru chei sau un anumit buzunar al ghiozdanului, mereu același.")
    bf = c.F(c.INR, 34)
    y = 860
    for line in wrap(d, body, bf, W - 2 * M):
        d.text((M, y), line, font=bf, fill=c.TXT); y += 50
    y += 24
    d.rounded_rectangle((M, y, W - M, y + 120), 22, fill="#FCEBDB")
    tip = c.F(c.INS, 32)
    d.text((M + 36, y + 24), "Obiectele mici primesc un breloc mare,", font=tip, fill=c.ACC_TXT)
    d.text((M + 36, y + 66), "care se vede ușor.", font=tip, fill=c.ACC_TXT)

    lg = Image.open(c.LOGO).convert("RGBA"); lg.thumbnail((150, 150), Image.LANCZOS)
    img.paste(lg, (W - M - lg.width, H - 36 - lg.height), lg)
    return img


page().save(f"{OUT}/pagina2.jpg", quality=94)
