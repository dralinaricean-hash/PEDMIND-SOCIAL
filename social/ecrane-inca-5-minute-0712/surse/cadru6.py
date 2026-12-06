import sys
sys.argv = sys.argv[:3]
exec(open('cadru2.py').read().split('def frame2')[0])

def ic_bookmark(d, cx, cy):
    d.line([(cx - 24, cy + 36), (cx - 24, cy - 36), (cx + 24, cy - 36), (cx + 24, cy + 36), (cx, cy + 16), (cx - 24, cy + 36)], fill=ACC, width=8, joint="curve")

def ic_send(d, cx, cy):
    d.polygon([(cx - 40, cy - 6), (cx + 40, cy - 36), (cx + 12, cy + 40), (cx, cy + 8)], outline=ACC, width=8)

def frame6(platform):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 14), fill=GREEN)
    y = 300 if platform == "fb" else 240
    lg = Image.open(LOGO).convert("RGBA"); lg.thumbnail((420, 420), Image.LANCZOS)
    img.paste(lg, ((W - lg.width) // 2, y), lg); y += lg.height + 70
    card(img, d, 80, y, 920, 170, ic_bookmark, "Salvează", "ca să ai pașii la îndemână."); y += 190
    card(img, d, 80, y, 920, 170, ic_send, "Trimite", "celuilalt părinte."); y += 220
    sf = F(INR, 24)
    for ln in ["Sursa: American Academy of Pediatrics (2026),",
               "Digital ecosystems, children, and adolescents. Pediatrics.",
               "Postare realizată cu ajutorul AI."]:
        d.text((80, y), ln, font=sf, fill=GREY); y += 34
    return img

for p in ("fb", "ig"):
    frame6(p).save(f"cadru6_{p}.jpg", quality=94)
