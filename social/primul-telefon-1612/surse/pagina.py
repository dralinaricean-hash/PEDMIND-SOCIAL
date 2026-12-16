"""Imaginile 2–5 · „Primul smartphone sub brad?” · 16 dec 2026.
Fotografia pe toată suprafața, voal crem sus, sigla sus-dreapta fără cartonaș, numărul paginii lângă ea.
Folosire: python3 pagina.py <nr> <foto> <logo> <out>"""
import sys
from PIL import Image, ImageDraw, ImageFont

NR, FOTO, LOGO, OUT = sys.argv[1:5]
W, H, m = 1080, 1350, 80
GREEN = "#AAC221"; TXT = "#3A302B"; ACC = "#1F7A8C"; ACC_T = "#155E6B"; GREY = "#6F615A"

def lora(size, w=600):
    f = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf", size)
    f.set_variation_by_axes([w]); return f
def inter(size, style="Regular"):
    return ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{style}.otf", size)
def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

PAGES = {
    "2": dict(label="ÎNTREBĂRILE 1–2", items=[
        ("1", "De ce vrea telefonul?", ["„Toți colegii au” e un motiv firesc.", "Aflați ce ar face cu el."]),
        ("2", "Cum se descurcă singur?", ["Se poate opri când i se cere?", "Ia decizii bune fără un adult lângă el?"]),
    ]),
    "3": dict(label="ÎNTREBĂRILE 3–4", items=[
        ("3", ["Cum veți ști că îl folosește", "în siguranță?"], ["Și că se poartă frumos cu ceilalți online?"]),
        ("4", ["Aveți un moment al zilei", "în care vorbiți?"], ["În mașină sau la masă, despre viața lui,", "inclusiv despre ce face online."]),
    ]),
    "4": dict(label="ÎNAINTE DE CUMPĂRARE", title="Stabiliți regulile împreună", bullets=[
        ["Când nu se folosește telefonul:", "la masă, la teme, înainte de culcare."],
        ["Cine aprobă aplicațiile noi."],
        ["Unde stă telefonul noaptea."],
    ], note=["Dacă nu le puteți discuta calm,", "poate că nu e încă momentul."]),
    "5": dict(label="NU VĂ GRĂBIȚI", final=True),
}
P = PAGES[NR]

img = Image.open(FOTO).convert("RGB").resize((W, H), Image.LANCZOS)
veil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
vd = ImageDraw.Draw(veil)
for y in range(0, 660):
    a = 110 if y < 500 else int(110 * (660 - y) / 160)
    vd.line([(0, y), (W, y)], fill=(252, 250, 247, a))
img = Image.alpha_composite(img.convert("RGBA"), veil).convert("RGB")
d = ImageDraw.Draw(img)
d.rectangle([0, 0, W, 14], fill=GREEN)

logo = Image.open(LOGO).convert("RGBA")
logo.thumbnail((150, 150), Image.LANCZOS)
lx = W - m - logo.width
img.paste(logo, (lx, 34), logo)
d.text((lx - 20, 96), f"{NR}/5", font=inter(24, "Medium"), fill=GREY, anchor="rm")

fl = inter(24, "SemiBold"); lw = d.textlength(P["label"], font=fl)
d.rounded_rectangle([m, 71, m + lw + 44, 121], radius=25, fill=ACC)
d.text((m + 22, 96), P["label"], font=fl, fill="white", anchor="lm")

if P.get("final"):
    y = 176
    d.text((m, y), "Puteți amâna liniștit", font=lora(56), fill=TXT); y += 84
    for line in ["Nu vă lăsați presați de copil sau de colegii lui.", "Amânarea nu are efecte negative cunoscute."]:
        d.text((m, y), line, font=inter(31, "SemiBold"), fill=ACC_T); y += 42
    y += 14
    for line in ["Smartphone-ul în clasele primare e legat", "de mai mult bullying, inclusiv online."]:
        d.text((m, y), line, font=inter(31), fill=TXT); y += 42
    y += 14
    for line in ["Până atunci: un telefon simplu, doar pentru", "apeluri și mesaje, sau un ceas cu care poate suna."]:
        d.text((m, y), line, font=inter(31), fill=TXT); y += 42
    y += 24
    x = m; fp = inter(28, "SemiBold")
    for t in ["Trimite-o celuilalt părinte", "Salvează postarea"]:
        tw = d.textlength(t, font=fp)
        d.rounded_rectangle([x, y, x + tw + 48, y + 58], radius=29, fill=ACC)
        d.text((x + 24, y + 29), t, font=fp, fill="white", anchor="lm")
        x += tw + 48 + 16
    end = y + 58
    # banda de jos: sursele și mențiunea IA
    band = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(band).rectangle([0, H - 118, W, H], fill=(252, 250, 247, 215))
    img = Image.alpha_composite(img.convert("RGBA"), band).convert("RGB"); d = ImageDraw.Draw(img)
    fsrc = inter(21)
    d.text((m, H - 98), "Surse: AAP, HealthyChildren.org (2026); AACAP, Facts for Families nr. 140 (2023).", font=fsrc, fill=GREY)
    d.text((m, H - 64), "Postare realizată cu ajutorul AI.", font=inter(21, "Medium"), fill=GREY)
    img.save(OUT, quality=95); print("ultimul y text:", end); sys.exit()

if "bullets" in P:
    y = 186
    for line in wrap(d, P["title"], lora(56), W - 2*m):
        d.text((m, y), line, font=lora(56), fill=TXT); y += 68
    y += 22; fb = inter(32)
    for b in P["bullets"]:
        d.ellipse([m + 4, y + 14, m + 20, y + 30], fill=ACC)
        for line in b:
            d.text((m + 40, y), line, font=fb, fill=TXT); y += 44
        y += 14
    y += 12
    d.rectangle([m, y, m + 6, y + 88], fill=ACC)
    for line in P["note"]:
        d.text((m + 26, y), line, font=inter(32, "SemiBold"), fill=ACC_T); y += 44
    img.save(OUT, quality=95); print("ultimul y text:", y); sys.exit()

y = 196; tx = m + 84; maxw = W - m - tx
fq = lora(48); fs = inter(32)
for n, q, sub in P["items"]:
    br = 30
    d.ellipse([m, y + 4, m + 2*br, y + 4 + 2*br], fill=ACC)
    d.text((m + br, y + 4 + br + 1), n, font=lora(34, 700), fill="white", anchor="mm")
    for line in (q if isinstance(q, list) else wrap(d, q, fq, maxw)):
        d.text((tx, y), line, font=fq, fill=TXT); y += 60
    y += 6
    for line in (sub if isinstance(sub, list) else wrap(d, sub, fs, maxw)):
        d.text((tx, y), line, font=fs, fill=ACC_T); y += 44
    y += 34
img.save(OUT, quality=95)
print("ultimul y text:", y)
