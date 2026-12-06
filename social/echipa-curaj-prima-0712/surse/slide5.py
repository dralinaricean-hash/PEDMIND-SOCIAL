from PIL import Image, ImageDraw
import sys, qrcode
sys.path.insert(0, "/home/claude/work")
from coperta import F, lora, INB, INS, INR, BG, TXT, GREY, DARK, ACC, PILL, sig, logo, W, H

M = 80; CARD = "#FFFFFF"; BOX = "#ECEBF8"; RULE = "#E3DCD6"
URL = "https://bit.ly/pedmind-echipa-curaj"


def slide5():
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    d.text((W - M, 52), "5/5", font=F(INS, 26), fill=GREY, anchor="ra")
    d.text((M, 180), "PREÎNSCRIERI DESCHISE", font=F(INS, 26), fill=PILL)
    d.text((M, 222), "Echipa Curaj", font=lora(74), fill=DARK)
    d.text((M, 306), "din ianuarie", font=lora(74), fill=ACC)
    rows = [("Pentru", "copii de 8–12 ani cu anxietate"), ("Când", "miercurea, la 17:00"),
            ("Perioada", "13 ian – 24 feb · 7 întâlniri"), ("Locuri", "6–8 copii"),
            ("Preț", "1.100 lei, tot programul")]
    y = 412
    d.rounded_rectangle((M, y, W - M, y + 5 * 56 + 24), 22, fill=CARD)
    yy = y + 14
    for i, (k, v) in enumerate(rows):
        d.text((M + 30, yy + 28), k, font=F(INS, 26), fill=GREY, anchor="lm")
        d.text((M + 190, yy + 28), v, font=F(INB, 30), fill=TXT, anchor="lm")
        if i < 4:
            d.line((M + 30, yy + 56, W - M - 30, yy + 56), fill=RULE, width=2)
        yy += 56
    t = "Totul începe cu o întâlnire cu psihologul (250 lei): vorbim despre copil și"
    d.text((M, 742), t, font=F(INR, 27), fill=GREY)
    d.text((M, 778), "vedem împreună dacă grupul i se potrivește.", font=F(INR, 27), fill=GREY)
    by = 832
    d.rounded_rectangle((M, by, W - M, by + 220), 22, fill=BOX)
    d.text((M + 30, by + 46), "Preînscriere până", font=F(INB, 32), fill=PILL)
    d.text((M + 30, by + 88), "pe 6 ianuarie", font=F(INB, 32), fill=PILL)
    d.text((M + 30, by + 150), "bit.ly/pedmind-echipa-curaj", font=F(INB, 28), fill=TXT)
    q = qrcode.QRCode(border=1, box_size=10, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data(URL); q.make(fit=True)
    qi = q.make_image(fill_color=DARK, back_color="white").convert("RGB").resize((196, 196), Image.NEAREST)
    img.paste(qi, (W - M - 196 - 12, by + 12))
    img.paste(sig, (M - 10, 1140))
    img.paste(logo, (W - M - 170 + 10, 1170))
    return img


if __name__ == "__main__":
    slide5().save("/home/claude/work/s5.jpg", quality=95)
