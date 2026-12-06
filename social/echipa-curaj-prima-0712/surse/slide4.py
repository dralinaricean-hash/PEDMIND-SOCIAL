from PIL import Image, ImageDraw
import sys
sys.path.insert(0, "/home/claude/work")
from coperta import F, lora, INB, INS, INR, BG, TXT, GREY, DARK, ACC, PILL, sig, logo, W, H

M = 80; CARD = "#FFFFFF"; NUMBG = "#ECEBF8"; BOX = "#ECEBF8"


def slide4():
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    d.text((W - M, 52), "4/5", font=F(INS, 26), fill=GREY, anchor="ra")
    d.text((M, 260), "PRIMA ÎNTÂLNIRE · FINALUL", font=F(INS, 26), fill=PILL)
    d.text((M, 302), "La final vin", font=lora(74), fill=DARK)
    d.text((M, 386), "și părinții", font=lora(74), fill=ACC)
    items = [("Află ce au lucrat copiii", "pe scurt, de la psiholog"),
             ("Află cum îi pot sprijini acasă", "până la întâlnirea următoare")]
    y = 540
    for i, (t, s) in enumerate(items, 1):
        d.rounded_rectangle((M, y, W - M, y + 112), 22, fill=CARD)
        d.ellipse((M + 26, y + 28, M + 82, y + 84), fill=NUMBG)
        d.text((M + 54, y + 56), str(i), font=F(INB, 30), fill=PILL, anchor="mm")
        d.text((M + 110, y + 18), t, font=F(INB, 32), fill=TXT)
        d.text((M + 110, y + 62), s, font=F(INR, 28), fill=GREY)
        y += 128
    d.rounded_rectangle((M, 840, W - M, 980), 22, fill=BOX)
    d.text((M + 30, 882), "Copilul exersează în grup.", font=F(INB, 32), fill=PILL, anchor="lm")
    d.text((M + 30, 934), "Părintele îl sprijină acasă.", font=F(INB, 32), fill=PILL, anchor="lm")
    img.paste(sig, (M - 10, 1140))
    img.paste(logo, (W - M - 170 + 10, 1170))
    return img


if __name__ == "__main__":
    slide4().save("/home/claude/work/s4.jpg", quality=93)
