import sys
sys.argv = sys.argv[:3]
exec(open('cadru2.py').read().split('def frame2')[0])

def frame5(platform):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 14), fill=GREEN)
    if platform == "fb":
        signature(img, 70); y = 340
    else:
        y = 280
    d.text((80, y), "PENTRU UNII COPII", font=F(INS, 30), fill=ACC_TXT); y += 64
    tf = lora(80, 600)
    for ln in ["Unora le e", "și mai greu", "să se oprească."]:
        d.text((80, y), ln, font=tf, fill=TXT); y += 98
    y += 16
    d.text((80, y), "De exemplu, copiilor cu ADHD.", font=F(INR, 38), fill=GREY); y += 90
    d.rounded_rectangle((80, y, 1000, y + 150), 32, fill=CARD)
    d.text((540, y + 75), "Nu e încăpățânare.", font=lora(64, 700), fill=ACC_TXT, anchor="mm"); y += 200
    sf = F(INR, 28)
    d.text((80, y), "Despre astfel de momente vorbim și cu părinții", font=sf, fill=GREY); y += 38
    d.text((80, y), "din grupul Împreună cu ADHD.", font=sf, fill=GREY)
    if platform == "ig":
        signature(img, 1225)
    return img

for p in ("fb", "ig"):
    frame5(p).save(f"cadru5_{p}.jpg", quality=94)
