"""Carusel „Organizarea se învață” (11 dec 2026) — imaginea 3/5: scrie pe loc, împarte în pași mici.
Sus: ușa frigiderului cu două post-it-uri (tema notată pe loc; camera împărțită în pași). Jos: titlu + text.
Folosește desenele din coperta.py și wrap() din pagina2. Aceeași imagine pentru FB și IG (margini 80 px).
Utilizare: python3 pagina3.py LOGO OUT_DIR"""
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


def page():
    c.FRIDGE_B = 540
    img = Image.new("RGB", (W, H), c.BG)
    c.fridge(img)
    for lines, paper, cx, cy, rot, seed in (
        (["Tema:", "pag. 42,", "ex. 3 și 4"], "#8FD07A", 530, 280, 3, 21),
        (["Camera:", "1. patul", "2. hainele"], "#EE7682", 840, 300, -3, 22),
    ):
        n = c.note(lines, paper, None, rot, seed=seed)
        img.paste(n, (cx - n.width // 2, cy - n.height // 2), n)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 14), fill=c.GREEN)
    d.text((W - M, 44), "3/5", font=c.F(c.INS, 26), fill=c.GREY, anchor="ra")

    d.text((M, 610), "PASUL 2 · SCRIE ȘI ÎMPARTE", font=c.F(c.INS, 28), fill=c.ACC_TXT)
    tf = c.lora(66, 600)
    d.text((M, 655), "Se scrie pe loc.", font=tf, fill=c.TXT)
    d.text((M, 735), "Se face pas cu pas.", font=tf, fill=c.ACC_TXT)
    bf = c.F(c.INR, 34)
    y = 860
    for para in ("Ce se poate uita se notează imediat, într-un loc de încredere: agenda sau notițele "
                 "din telefon, nu palma sau un bilețel rătăcit.",
                 "O sarcină care pare imposibilă se împarte în pași mici. "
                 "Primul pas e cel care schimbă cel mai mult."):
        for line in wrap(d, para, bf, W - 2 * M):
            d.text((M, y), line, font=bf, fill=c.TXT); y += 50
        y += 22

    lg = Image.open(c.LOGO).convert("RGBA"); lg.thumbnail((150, 150), Image.LANCZOS)
    img.paste(lg, (W - M - lg.width, H - 36 - lg.height), lg)
    return img


page().save(f"{OUT}/pagina3.jpg", quality=94)
