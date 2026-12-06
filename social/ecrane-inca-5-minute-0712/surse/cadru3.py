import sys
sys.argv = sys.argv[:3]
exec(open('cadru2.py').read().split('def frame2')[0])

def ic_clock(d, cx, cy):
    d.ellipse((cx - 38, cy - 38, cx + 38, cy + 38), outline=ACC, width=8)
    d.line((cx, cy, cx, cy - 22), fill=ACC, width=8); d.line((cx, cy, cx + 18, cy + 10), fill=ACC, width=8)

def ic_end(d, cx, cy):
    d.rounded_rectangle((cx - 40, cy - 28, cx + 40, cy + 28), 10, outline=ACC, width=8)
    d.line((cx - 22, cy + 2, cx - 6, cy + 16, cx + 22, cy - 14), fill=ACC, width=8, joint="curve")

def frame3(platform):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 14), fill=GREEN)
    if platform == "fb":
        signature(img, 70); y = 320
    else:
        y = 240
    d.text((80, y), "CE A OBSERVAT UN STUDIU", font=F(INS, 30), fill=ACC_TXT); y += 64
    tf = lora(80, 600)
    for ln in ["„Încă 2 minute”,", "spus singur, nu ajută."]:
        d.text((80, y), ln, font=tf, fill=TXT); y += 98
    y += 14
    bf = F(INR, 34)
    for ln in ["Copiii care primiseră avertismentul", "erau mai supărați la oprire."]:
        d.text((80, y), ln, font=bf, fill=GREY); y += 46
    y += 36
    d.text((80, y), "Mai ușor a fost cu:", font=lora(50, 600), fill=ACC_TXT); y += 80
    card(img, d, 80, y, 920, 170, ic_clock, "Rutina zilei", "oprirea face parte din program."); y += 190
    card(img, d, 80, y, 920, 170, ic_end, "Un final firesc", "sfârșitul unui episod."); y += 196
    sf = F(INR, 24)
    d.text((80, y), "Studiu mic: 28 de familii, copii de 1–5 ani.", font=sf, fill=GREY); y += 32
    d.text((80, y), "Hiniker et al. (2016), CHI '16.", font=sf, fill=GREY)
    if platform == "ig":
        signature(img, 1225)
    return img

for p in ("fb", "ig"):
    frame3(p).save(f"cadru3_{p}.jpg", quality=94)
