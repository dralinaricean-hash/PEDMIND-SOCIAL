import sys
sys.argv = sys.argv[:3]
exec(open('cadru2.py').read().split('def frame2')[0])

def step(d, x, y, n, t1, t2):
    d.ellipse((x, y, x + 96, y + 96), fill=ACC)
    d.text((x + 48, y + 50), str(n), font=lora(56, 700), fill="white", anchor="mm")
    d.text((x + 130, y + 4), t1, font=F(INB, 40), fill=TXT)
    d.text((x + 130, y + 56), t2, font=F(INR, 33), fill=GREY)

def frame4(platform):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 14), fill=GREEN)
    if platform == "fb":
        signature(img, 70); y = 320
    else:
        y = 250
    d.text((80, y), "DE SALVAT", font=F(INS, 30), fill=ACC_TXT); y += 64
    tf = lora(80, 600)
    for ln in ["Pregătește oprirea", "înainte de „play”."]:
        d.text((80, y), ln, font=tf, fill=TXT); y += 98
    y += 50
    box_top = y
    d.rounded_rectangle((80, y, 1000, y + 520), 32, fill="white", outline="#E6E0DB", width=3)
    y += 50
    step(d, 120, y, 1, "Unde ne oprim?", "Un episod, un nivel. Stabiliți împreună."); y += 150
    step(d, 120, y, 2, "Fără redare automată", "Opriți-o din setări."); y += 150
    step(d, 120, y, 3, "Ce urmează după?", "Cina, baia, povestea.")
    if platform == "ig":
        signature(img, 1225)
    return img

for p in ("fb", "ig"):
    frame4(p).save(f"cadru4_{p}.jpg", quality=94)
