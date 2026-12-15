from PIL import Image, ImageDraw
from common import *

logo = Image.open("logo.png").convert("RGBA")


def cover(platform):
    m = 130 if platform == "facebook" else 80
    img = veil(load_photo("p1.png"), top_alpha=0.88, solid_to=0.36, fade_to=0.52)
    d = ImageDraw.Draw(img)
    band(d)
    lw = logo_top(img, logo, m)
    d.text((W - m - lw - 24, 44), "1/5", font=inter(24, "m"), fill=GREY, anchor="ra")
    maxw = W - 2 * m
    y = 62
    for ln in ("SĂ NE ÎMPRIETENIM CU STĂRILE EMOȚIONALE", "ALE COPIILOR NOȘTRI"):
        d.text((m, y), ln, font=inter(25, "s"), fill=GREEN_T)
        y += 36
    y += 40
    d.text((m, y), "Furia,", font=lora(92, 600), fill=ACC_T)
    y += 110
    y = text_block(d, (m, y), "de la copil mic la adolescent", lora(58 if platform == "facebook" else 66, 600), TXT, maxw, 80)
    y += 18
    y = text_block(d, (m, y), "Se schimbă cu vârsta. Copilul învață ani la rând să o stăpânească.",
                   inter(33, "r"), GREY, maxw, 46)
    if platform == "instagram":
        d.text((m, y + 22), "Glisează →", font=inter(30, "s"), fill=ACC_T)
    signature_magenta(img, 690)
    save(img, f"../out/{platform}/1.jpg")


for p in ("facebook", "instagram"):
    cover(p)
