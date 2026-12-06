import sys
sys.argv = sys.argv[:3]
exec(open('coperta.py').read().split('for p in ("fb", "ig"):')[0])

def card(img, d, x, y, w, h, icon, line1, line2):
    d.rounded_rectangle((x, y, x + w, y + h), 28, fill="white", outline="#E6E0DB", width=3)
    cx, cy = x + 95, y + h // 2
    d.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), fill=CARD)
    icon(d, cx, cy)
    d.text((x + 190, y + 46), line1, font=F(INB, 38), fill=TXT)
    d.text((x + 190, y + 100), line2, font=F(INR, 32), fill=GREY)

def ic_autoplay(d, cx, cy):
    d.arc((cx - 36, cy - 36, cx + 36, cy + 36), 30, 330, fill=ACC, width=8)
    d.polygon([(cx + 22, cy - 34), (cx + 44, cy - 14), (cx + 16, cy - 8)], fill=ACC)
    d.polygon([(cx - 8, cy - 14), (cx - 8, cy + 14), (cx + 14, cy)], fill=ACC)

def ic_level(d, cx, cy):
    pts = [(cx - 40, cy + 30), (cx - 40, cy + 8), (cx - 14, cy + 8), (cx - 14, cy - 14),
           (cx + 12, cy - 14), (cx + 12, cy - 36), (cx + 40, cy - 36)]
    d.line(pts, fill=ACC, width=8, joint="curve")
    d.polygon([(cx + 30, cy - 48), (cx + 46, cy - 36), (cx + 30, cy - 24)], fill=ACC)

def frame2(platform):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 14), fill=GREEN)
    if platform == "fb":
        signature(img, 70); y = 330
    else:
        y = 250
    d.text((80, y), "DE CE E ATÂT DE GREU", font=F(INS, 30), fill=ACC_TXT); y += 66
    tf = lora(84, 600)
    for ln in ["Jocurile sunt făcute", "să nu se termine."]:
        d.text((80, y), ln, font=tf, fill=TXT); y += 104
    y += 40 if platform == 'ig' else 50
    card(img, d, 80, y, 920, 180, ic_autoplay, "Episodul următor", "pornește singur."); y += 210
    card(img, d, 80, y, 920, 180, ic_level, "Nivelul următor", "e deja acolo."); y += 230
    d.text((80, y), "Nu e un copil rău.", font=lora(52, 600), fill=ACC_TXT); y += 66
    d.text((80, y), "Nu e un părinte slab.", font=lora(52, 600), fill=ACC_TXT)
    if platform == "ig":
        signature(img, 1225)
    return img

for p in ("fb", "ig"):
    frame2(p).save(f"cadru2_{p}.jpg", quality=94)
