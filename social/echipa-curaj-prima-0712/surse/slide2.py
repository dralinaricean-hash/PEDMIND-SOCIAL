from PIL import Image, ImageDraw, ImageOps
import sys
sys.path.insert(0, "/home/claude/work")
from coperta import F, lora, INB, INS, INR, BG, TXT, GREY, DARK, ACC, PILL, LINE, sig, logo, W, H

CARD = "#FFFFFF"; NUMBG = "#ECEBF8"; BOX = "#ECEBF8"
M = 80


def photo(path, h, yfrac, xfrac=0.5):
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    return ImageOps.fit(im, (W, h), Image.LANCZOS, centering=(xfrac, yfrac))


def footer(img, d, page, total):
    img.paste(sig, (M - 10, 1140))
    img.paste(logo, (W - M - 170 + 10, 1170))
    d.text((W - M, 470), f"{page}/{total}", font=F(INS, 26), fill=GREY, anchor="ra")


def slide2():
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    img.paste(Image.open("/home/claude/work/s2photo.png"), (0, 0))
    d.rectangle((0, 620, W, 628), fill=LINE)
    d.text((M, 652), "PRIMA ÎNTÂLNIRE · PASUL 1", font=F(INS, 26), fill=PILL)
    d.text((W - M, 652), "2/5", font=F(INS, 26), fill=GREY, anchor="ra")
    t1 = "Se cunosc "
    d.text((M, 690), t1, font=lora(66), fill=DARK)
    d.text((M + d.textlength(t1, font=lora(66)), 690), "prin joc", font=lora(66), fill=ACC)
    d.text((M, 780), "Nu prin prezentări în fața tuturor.", font=F(INR, 32), fill=GREY)
    d.text((M, 842), "Apoi stabilesc împreună regulile:", font=F(INB, 30), fill=TXT)
    rules = ["Ne ascultăm", "Vorbim pe rând", "Ce se spune aici, rămâne aici"]
    y = 894
    for i, t in enumerate(rules, 1):
        d.rounded_rectangle((M, y, W - M, y + 70), 20, fill=CARD)
        d.ellipse((M + 18, y + 12, M + 64, y + 58), fill=NUMBG)
        d.text((M + 41, y + 35), str(i), font=F(INB, 26), fill=PILL, anchor="mm")
        d.text((M + 88, y + 35), t, font=F(INB, 30), fill=TXT, anchor="lm")
        y += 80
    img.paste(sig, (M - 10, 1150))
    img.paste(logo, (W - M - 170 + 10, 1180))
    return img


if __name__ == "__main__":
    slide2().save("/home/claude/work/s2.jpg", quality=93)
