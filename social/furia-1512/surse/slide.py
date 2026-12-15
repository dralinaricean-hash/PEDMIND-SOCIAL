"""Inner slides 2-5 (same on Facebook and Instagram)."""
import sys
from PIL import Image, ImageDraw
from common import *

logo = Image.open("logo.png").convert("RGBA")
M = 80
SRC = "Sursa: American Academy of Child and Adolescent Psychiatry (2025). Temper tantrums."


def rows_block(d, y, rows, maxw):
    """rows: list of (label, text). Label in Lora accent, text Inter."""
    for label, text in rows:
        d.text((M, y), label, font=lora(44, 700), fill=ACC_T)
        y += 58
        y = text_block(d, (M, y), text, inter(32, "r"), TXT, maxw, 44) + 22
    return y


def slide(n, photo, kicker, title, rows=None, note=None, sig_cx=540, sig_bottom=40,
          veil_kw=None, src=SRC, shift=0, age=None):
    img = veil((load_photo_shift(photo, shift) if shift else load_photo(photo)), **(veil_kw or dict(top_alpha=0.9, solid_to=0.42, fade_to=0.56)))
    d = ImageDraw.Draw(img)
    band(d)
    lw = logo_top(img, logo, M)
    d.text((W - M - lw - 24, 44), f"{n}/5", font=inter(24, "m"), fill=GREY, anchor="ra")
    maxw = W - 2 * M
    y = 62
    if age:
        f = inter(40, "b")
        tw = d.textlength(age, font=f)
        d.rounded_rectangle((M, y, M + tw + 52, y + 68), radius=34, fill=ACC)
        d.text((M + 26, y + 34), age, font=f, fill=WHITE, anchor="lm")
        y += 92
    else:
        d.text((M, y), kicker, font=inter(25, "s"), fill=GREEN_T)
        y += 56
    y = text_block(d, (M, y), title, lora(64, 600), TXT, maxw - (0 if age else 160), 76) + 26
    if rows:
        y = rows_block(d, y, rows, maxw)
    if note:
        y = text_block(d, (M, y), note, inter(30, "s"), ACC_T, maxw, 42) + 10
    if src:
        y = text_block(d, (M, y + 4), src, inter(20, "r"), GREY, maxw, 28)
    signature_magenta(img, sig_cx, bottom=sig_bottom)
    for p in ("facebook", "instagram"):
        save(img, f"../out/{p}/{n}.jpg")
    return y


if __name__ == "__main__":
    which = sys.argv[1]
    if which == "2":
        y = slide(2, "p2.png", "", "Crizele fac parte din creștere", age="Până la 5 ani", shift=110, sig_cx=800, sig_bottom=30,
                  src="Surse: AACAP (2025). Temper tantrums · Van den Akker et al. (2022).",
                  veil_kw=dict(top_alpha=0.9, solid_to=0.44, fade_to=0.54),
                  rows=[("1½–3 ani", "Țipă, plânge, se aruncă pe jos, uneori lovește sau mușcă. "
                                      "Cam 1 din 10 copii de 1–2 ani are crize aproape zilnic."),
                        ("3–5 ani", "Crizele se răresc și rareori durează mai mult de 15 minute.")])
        print("text ends at", y)
    if which == "3":
        y = slide(3, "p3.jpg", "", "Crizele devin mult mai rare", age="6–13 ani",
                  rows=[("De obicei", "Copilul care are din când în când o criză nu e furios "
                                      "sau trist între ele."),
                        ("De urmărit", "Crizele care revin des sau sunt foarte puternice "
                                       "sunt un motiv să ceri sfatul unui specialist.")],
                  sig_cx=255, sig_bottom=30, shift=240,
                  veil_kw=dict(top_alpha=0.9, solid_to=0.46, fade_to=0.56))
        print("text ends at", y)
    if which == "4":
        y = slide(4, "p4.jpg", "", "Schimbările de dispoziție pot fi normale", age="13–16 ani",
                  rows=[("De urmărit", "Ieșirile cu agresivitate fizică și schimbările foarte "
                                       "bruște de dispoziție trebuie evaluate."),
                        ("Bine de știut", "La această vârstă, anxietatea și depresia devin mai "
                                          "frecvente și pot arăta ca niște crize de furie.")],
                  sig_cx=222, sig_bottom=40, shift=30,
                  veil_kw=dict(top_alpha=0.9, solid_to=0.52, fade_to=0.62))
        print("text ends at", y)
    if which == "5":
        steps = ["Rămâi calm. Copilul învață de la tine.",
                 "Ajută-l să o spună în cuvinte, nu în lovituri.",
                 "Spune-i calm ce nu e voie (de exemplu, să lovească) și ce urmează dacă nu se oprește.",
                 "Nu răspunde niciodată cu forța."]
        img = veil(load_photo_shift("p5.png", 50), top_alpha=0.9, solid_to=0.46, fade_to=0.56)
        d = ImageDraw.Draw(img)
        band(d)
        lw = logo_top(img, logo, M)
        d.text((W - M - lw - 24, 44), "5/5", font=inter(24, "m"), fill=GREY, anchor="ra")
        y = 62
        f = inter(40, "b"); age = "La orice vârstă"
        tw = d.textlength(age, font=f)
        d.rounded_rectangle((M, y, M + tw + 52, y + 68), radius=34, fill=ACC)
        d.text((M + 26, y + 34), age, font=f, fill=WHITE, anchor="lm")
        y += 92
        y = text_block(d, (M, y), "Ce calmează furia", lora(64, 600), TXT, W - 2 * M, 76) + 24
        for i, s in enumerate(steps, 1):
            d.ellipse((M, y + 2, M + 44, y + 46), fill=ACC)
            d.text((M + 22, y + 24), str(i), font=inter(24, "b"), fill=WHITE, anchor="mm")
            y = text_block(d, (M + 66, y + 3), s, inter(32, "r"), TXT, W - 2 * M - 66, 44) + 14
        text_block(d, (M, y + 6), SRC, inter(20, "r"), GREY, W - 2 * M, 28)
        signature_magenta(img, 560, bottom=40)
        for p in ("facebook", "instagram"):
            save(img, f"../out/{p}/5.jpg")
        print("text ends at", y + 34)
