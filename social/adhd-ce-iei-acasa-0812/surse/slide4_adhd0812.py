import sys
import qrcode
from PIL import Image, ImageDraw, ImageFont

LOGO, OUT = sys.argv[1:3]
URL = "https://bit.ly/pedmind-adhd"
W, H, M, S = 1080, 1350, 80, 2
BG, TXT, GREY = "#FCFAF7", "#3A302B", "#6F615A"
ACC, ACC_T, BOX, LINE = "#E8892B", "#B85A12", "#FCEBDB", "#E3DCD6"

def lora(sz, w=600):
    f = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf", sz * S)
    f.set_variation_by_axes([w])
    return f

def inter(sz, w="Regular"):
    return ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf", sz * S)

def P(v): return int(v * S)

img = Image.new("RGBA", (W * S, H * S), BG)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, P(W), P(10)], fill="#AAC221")
d.text((P(W - M - 50), P(44)), "4/4", font=inter(26, "SemiBold"), fill=GREY)

y = 100
d.text((P(M), P(y)), "DIN IANUARIE, LA PEDMIND CARE", font=inter(26, "SemiBold"), fill=ACC_T)
y += 54
d.text((P(M), P(y)), "Grupul pentru părinții", font=lora(64), fill=TXT)
y += 78
d.text((P(M), P(y)), "copiilor cu ADHD", font=lora(64), fill=ACC_T)
y += 92
d.text((P(M), P(y)), "copii de 6–11 ani · cu psihologul Teodora Stoinel", font=inter(28), fill=GREY)

# details card
cy = 400
ch = 330
d.rounded_rectangle([P(M), P(cy), P(W - M), P(cy + ch)], radius=P(22), fill="#FFFFFF", outline=LINE, width=P(2))
rows = [
    ("Când", "lunea, la 18:00"),
    ("Date", "11, 18, 25 ian · 1, 8, 15, 22 feb"),
    ("Locuri", "maximum 8 părinți; pot veni ambii părinți"),
    ("Preț", "1.100 lei / părinte · 2.000 lei / ambii părinți"),
    ("", "pentru tot programul de 7 întâlniri"),
]
ry = cy + 36
for lab, val in rows:
    if lab:
        d.text((P(M + 40), P(ry)), lab, font=inter(28, "SemiBold"), fill=ACC_T)
    d.text((P(M + 200), P(ry)), val, font=inter(30, "SemiBold" if lab else "Regular"), fill=TXT if lab else GREY)
    ry += 56

# pre-registration box
by = cy + ch + 30
bh = 400
d.rounded_rectangle([P(M), P(by), P(W - M), P(by + bh)], radius=P(22), fill=BOX)
d.text((P(M + 40), P(by + 36)), "Preînscriere până pe 6 ianuarie", font=inter(34, "Bold"), fill=ACC_T)
d.text((P(M + 40), P(by + 88)), "bit.ly/pedmind-adhd", font=lora(44, 700), fill=TXT)
txt = ["Participarea începe cu o întâlnire", "cu psihologul (250 lei), în care", "vedem împreună dacă grupul se", "potrivește familiei tale."]
ty = by + 168
for t in txt:
    d.text((P(M + 40), P(ty)), t, font=inter(28), fill=TXT)
    ty += 40

# QR
qr = qrcode.QRCode(border=2, box_size=10, error_correction=qrcode.constants.ERROR_CORRECT_M)
qr.add_data(URL)
qr.make(fit=True)
q = qr.make_image(fill_color="#3A302B", back_color="white").convert("RGBA")
qs = 230
q = q.resize((P(qs), P(qs)), Image.NEAREST)
qx, qy = W - M - 40 - qs, by + 96
d.rounded_rectangle([P(qx - 12), P(qy - 12), P(qx + qs + 12), P(qy + qs + 52)], radius=P(16), fill="#FFFFFF", outline=ACC, width=P(3))
img.alpha_composite(q, (P(qx), P(qy)))
sc = inter(24, "SemiBold")
tw = d.textlength("Scanează", font=sc)
d.text((P(qx + qs / 2) - tw / 2, P(qy + qs + 8)), "Scanează", font=sc, fill=ACC_T)

logo = Image.open(LOGO).convert("RGBA")
lw = 170
lh = round(logo.height * lw / logo.width)
logo = logo.resize((P(lw), P(lh)), Image.LANCZOS)
img.alpha_composite(logo, (P(W - M - lw), P(H - 22 - lh)))

img.resize((W, H), Image.LANCZOS).convert("RGB").save(OUT, quality=93)
