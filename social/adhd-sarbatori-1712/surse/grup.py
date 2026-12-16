"""Imaginea 5 · detaliile grupului + semnătura Teodorei · ADHD sărbători, 17→18 dec 2026."""
import sys
from PIL import Image, ImageDraw, ImageFont
import qrcode

FOTO, TEO, LOGO, OUT = sys.argv[1:5]
W, H, m = 1080, 1350, 80
GREEN = "#AAC221"; TXT = "#3A302B"; ACC = "#E8892B"; ACC_T = "#B85A12"; GREY = "#6F615A"

def lora(size, w=600):
    f = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf", size)
    f.set_variation_by_axes([w]); return f
def inter(size, style="Regular"):
    return ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{style}.otf", size)

img = Image.open(FOTO).convert("RGB").resize((W, H), Image.LANCZOS)
veil = Image.new("RGBA", (W, H), (0, 0, 0, 0)); vd = ImageDraw.Draw(veil)
for y in range(0, 680):
    a = 110 if y < 520 else int(110 * (680 - y) / 160)
    vd.line([(0, y), (W, y)], fill=(252, 250, 247, a))
vd.rectangle([0, H - 250, W, H], fill=(252, 250, 247, 225))
img = Image.alpha_composite(img.convert("RGBA"), veil).convert("RGB")
d = ImageDraw.Draw(img)
d.rectangle([0, 0, W, 14], fill=GREEN)

logo = Image.open(LOGO).convert("RGBA"); logo.thumbnail((150, 150), Image.LANCZOS)
lx = W - m - logo.width; img.paste(logo, (lx, 34), logo)
d.text((lx - 20, 96), "5/5", font=inter(24, "Medium"), fill=GREY, anchor="rm")
lab = "GRUP PENTRU PĂRINȚI"; fl = inter(24, "SemiBold"); lw = d.textlength(lab, font=fl)
d.rounded_rectangle([m, 71, m + lw + 44, 121], radius=25, fill=ACC_T)
d.text((m + 22, 96), lab, font=fl, fill="white", anchor="lm")

y = 182
for line in ["Grupul pentru părinții", "copiilor cu ADHD (6–11 ani)"]:
    d.text((m, y), line, font=lora(52), fill=TXT); y += 64
y += 16; fb = inter(29)
for t in ["7 întâlniri, lunea la 18:00, 11 ian. – 22 feb. · maximum 8 părinți",
          "1.100 lei pentru un părinte · 2.000 lei pentru ambii părinți"]:
    d.ellipse([m + 4, y + 12, m + 20, y + 28], fill=ACC)
    d.text((m + 40, y), t, font=fb, fill=TXT); y += 50
# caseta de preînscriere, ca în postările ADHD din 8–9 dec
BOX = "#FCEBDB"
def wrap(text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines
by = y + 18; qs = 200; qx = W - m - 34 - qs; tx = m + 34; maxw = qx - 30 - tx
ft = inter(25); fbd = inter(25, "Bold")
body = wrap("Participarea începe cu o întâlnire preliminară cu psihologul (250 lei), în care vorbim despre copilul tău și vedem împreună dacă grupul e potrivit pentru familia ta.", ft, maxw)
bold = wrap("După întâlnire, primești modalitățile de plată pentru grup.", fbd, maxw)
bh = 34 + 44 + 56 + 34 * (len(body) + len(bold)) + 24
d.rounded_rectangle([m, by, W - m, by + bh], radius=22, fill=BOX)
yy = by + 28
d.text((tx, yy), "Preînscriere până în 6 ianuarie", font=inter(30, "Bold"), fill=ACC_T); yy += 46
d.text((tx, yy), "bit.ly/pedmind-adhd", font=lora(40, 700), fill=TXT); yy += 62
for t in body: d.text((tx, yy), t, font=ft, fill=TXT); yy += 34
for t in bold: d.text((tx, yy), t, font=fbd, fill=TXT); yy += 34
qr = qrcode.QRCode(border=2, box_size=10, error_correction=qrcode.constants.ERROR_CORRECT_M)
qr.add_data("https://bit.ly/pedmind-adhd"); qr.make(fit=True)
q = qr.make_image(fill_color="#3A302B", back_color="white").convert("RGB").resize((qs, qs), Image.NEAREST)
qy = by + (bh - qs - 44) // 2
d.rounded_rectangle([qx - 12, qy - 12, qx + qs + 12, qy + qs + 48], radius=16, fill="white", outline=ACC, width=3)
img.paste(q, (qx, qy))
d.text((qx + qs // 2, qy + qs + 22), "Scanează", font=inter(24, "SemiBold"), fill=ACC_T, anchor="mm")
y = by + bh
print("ultimul y text:", y)

# semnătura Teodorei: fotografie reală, oval larg (mâini și curea), inel verde
src = Image.open(TEO).convert("RGB").crop((390, 470, 1130, 1395))
oh = 150; ow = round(oh * src.width / src.height)
ph = src.resize((ow * 3, oh * 3), Image.LANCZOS)
mask = Image.new("L", ph.size, 0); ImageDraw.Draw(mask).ellipse((0, 0, ph.width - 1, ph.height - 1), fill=255)
ring = Image.new("RGBA", (ph.width + 24, ph.height + 24), (0, 0, 0, 0))
ImageDraw.Draw(ring).ellipse((0, 0, ring.width - 1, ring.height - 1), fill=GREEN)
ring.paste(ph, (12, 12), mask)
ov = ring.resize((ring.width // 3, ring.height // 3), Image.LANCZOS)
sy = H - 232
img.paste(ov, (m, sy), ov)
tx = m + ov.width + 22
d.text((tx, sy + 22), "Teodora Stoinel", font=inter(30, "Bold"), fill=TXT)
d.text((tx, sy + 64), "Psihologie clinică", font=inter(24), fill=GREY)
d.text((tx, sy + 96), "Psihoterapie cognitiv-comportamentală", font=inter(24), fill=GREY)
d.text((m, H - 52), "Surse: Patterson & Maltin, Attention/CHADD (2015); Consensul WFADHD 2026.   Postare realizată cu ajutorul AI.",
       font=inter(18), fill=GREY)
img.save(OUT, quality=95)
