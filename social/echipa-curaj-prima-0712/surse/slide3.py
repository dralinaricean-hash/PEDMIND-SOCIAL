from PIL import Image, ImageDraw
import sys
sys.path.insert(0, "/home/claude/work")
from coperta import F, lora, INB, INS, INR, BG, TXT, GREY, DARK, ACC, PILL, sig, logo, W, H

M = 80; CARD = "#FFFFFF"; NUMBG = "#ECEBF8"; BOX = "#ECEBF8"


def slide3():
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    d.text((W - M, 52), "3/5", font=F(INS, 26), fill=GREY, anchor="ra")
    d.text((M, 180), "PRIMA ÎNTÂLNIRE · PASUL 2", font=F(INS, 26), fill=PILL)
    d.text((M, 222), "Abia apoi vorbim", font=lora(74), fill=DARK)
    d.text((M, 306), "despre griji", font=lora(74), fill=ACC)
    d.text((M, 412), "Fricile le au toți oamenii, la orice vârstă.", font=F(INR, 32), fill=GREY)
    items = [("Văd că nu sunt singurii", "și alți copii au griji ca ale lor"),
             ("Își aleg un obiectiv", "un lucru care să le fie mai ușor până la final"),
             ("Pleacă acasă cu o activitate", "mică, pentru săptămâna care urmează")]
    y = 490
    for i, (t, s) in enumerate(items, 1):
        d.rounded_rectangle((M, y, W - M, y + 112), 22, fill=CARD)
        d.ellipse((M + 26, y + 28, M + 82, y + 84), fill=NUMBG)
        d.text((M + 54, y + 56), str(i), font=F(INB, 30), fill=PILL, anchor="mm")
        d.text((M + 110, y + 18), t, font=F(INB, 32), fill=TXT)
        d.text((M + 110, y + 62), s, font=F(INR, 28), fill=GREY)
        y += 128
    d.rounded_rectangle((M, 892, W - M, 990), 22, fill=BOX)
    d.text((M + 30, 941), "Pentru mulți, e prima dată când spun ce îi sperie.", font=F(INB, 29), fill=PILL, anchor="lm")
    d.text((M, 1030), "Sursa: Seiler, L. (2008). Cool connections with cognitive behavioural therapy.",
           font=F(INR, 22), fill=GREY)
    d.text((M, 1060), "Jessica Kingsley Publishers.", font=F(INR, 22), fill=GREY)
    img.paste(sig, (M - 10, 1140))
    img.paste(logo, (W - M - 170 + 10, 1170))
    return img


if __name__ == "__main__":
    slide3().save("/home/claude/work/s3.jpg", quality=93)
