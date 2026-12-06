from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H = 1080, 1350
BG = (251, 250, 246)
TXT = "#3A302B"; GREY = "#6F615A"
DARK = "#2D256E"; ACC = "#6F65C8"; PILL = "#5D52B8"; LINE = "#9E93E1"
INB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
INS = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
INR = "/usr/share/fonts/opentype/inter/Inter-Regular.otf"
LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
SRC = "/home/claude/pedmind-social/social/echipa-curaj-2911/instagram/1.jpg"


def lora(size, wght=600):
    f = ImageFont.truetype(LORA, size)
    f.set_variation_by_axes([wght])
    return f


def F(p, s):
    return ImageFont.truetype(p, s)


ref = Image.open(SRC).convert("RGB")
sig = ref.crop((70, 1140, 640, 1320))      # Teodora oval + name (approved)
logo = ref.crop((840, 1170, 1010, 1315))     # logo (approved)


def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines


def cover(side, swipe):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    ph = Image.open("foto_cover.png").convert("RGB")
    img.paste(ph, (0, 0))
    d.rectangle((0, 700, W, 710), fill=LINE)
    # pill
    pf = F(INB, 30); label = "Prima întâlnire"
    pw = d.textlength(label, font=pf) + 56
    d.rounded_rectangle((side, 628, side + pw, 680), 26, fill=PILL)
    d.text((side + pw / 2, 654), label, font=pf, fill="white", anchor="mm")
    maxw = W - 2 * side
    d.text((side, 748), "ECHIPA CURAJ · COPII 8–12 ANI CU ANXIETATE" if side == 80 else "ECHIPA CURAJ · COPII 8–12 ANI",
           font=F(INS, 26), fill=PILL)
    if swipe:
        d.text((W - side, 748), "1/5", font=F(INS, 26), fill=GREY, anchor="ra")
    y = 796
    tf = lora(80)
    for ln in wrap(d, "Cum arată prima întâlnire?", tf, maxw):
        d.text((side, y), ln, font=tf, fill=DARK); y += 92
    y += 14
    af = lora(44, 600)
    for ln in wrap(d, "Nu începe cu frica.", af, maxw):
        d.text((side, y), ln, font=af, fill=ACC); y += 56
    for ln in wrap(d, "Începe cu preadolescenții.", af, maxw):
        d.text((side, y), ln, font=af, fill=ACC); y += 56
    # signature + logo
    img.paste(sig, (side - 10, 1140))
    img.paste(logo, (W - side - 170 + 10, 1170))
    if swipe:
        d.text((W - side, 1142), "glisează →", font=F(INB, 30), fill=PILL, anchor="ra")
    return img


cover(80, True).save("ig_1.jpg", quality=93)
cover(130, False).save("fb_1.jpg", quality=93)
