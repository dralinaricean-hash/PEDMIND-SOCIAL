"""Carusel „Organizarea se învață” (11 dec 2026) — coperta 1080x1350, varianta cu bilețele pe frigider.
Totul desenat din cod (Pillow): ușa frigiderului, post-it-uri liniate pe inox, scris caligrafic (Allura, OFL).
Fără fotografii, fără Canva, fără imagini generate cu IA.
FB: margini laterale 130 px, fără „glisează”. IG: margini 80 px, cu „glisează”.
Utilizare: python3 coperta.py LOGO OUT_DIR FOTO_GABRIELA [fb ig]
Semnătura jos-stânga: Gabriela Borș (fotografie reală, ovală, cadru strâns fără mâini, contur verde), nume și titlu („Psihologie clinică” / „Consiliere psihologică”)."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1350
BG = "#FCFAF7"; TXT = "#3A302B"; GREY = "#6F615A"; GREEN = "#AAC221"
ACC = "#E8892B"; ACC_TXT = "#B85A12"
INS = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
INR = "/usr/share/fonts/opentype/inter/Inter-Regular.otf"
LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
HERE = os.path.dirname(os.path.abspath(__file__))
HAND = os.path.join(HERE, "Allura-Regular.ttf")   # scris de mână elegant, caligrafic (OFL)
INK = (34, 38, 58)  # cerneală albastru-negru
LOGO = OUT = GABI = None  # setate în __main__ sau de paginile care importă modulul
FRIDGE_B = 720  # marginea de jos a ușii frigiderului

NOTES = [  # (text, culoare hârtie, culoare magnet, centru x, centru y, rotație)
    (["Cheile:", "mereu în bolul", "de lângă ușă"], "#F4CB2C", None, 500, 230, 4),
    (["Tema:", "o scriu imediat", "în agendă"], "#7FC6B8", None, 800, 200, -2),
    (["Camera:", "întâi patul.", "Doar atât."], "#EE7682", None, 700, 520, 3),
]


def lora(size, wght=600):
    f = ImageFont.truetype(LORA, size); f.set_variation_by_axes([wght]); return f


def F(p, s):
    return ImageFont.truetype(p, s)


def fridge(img):
    """Frigider inox cu două uși: metal periat vertical, rostul ușilor și două mânere curbate."""
    rng = np.random.default_rng(7)
    xx = np.linspace(0, 1, W)[None, :]
    yy = np.linspace(0, 1, FRIDGE_B)[:, None]
    lum = 205 + 28 * np.exp(-((xx - 0.62) / 0.33) ** 2) - 18 * yy      # reflexie largă, mai închis jos
    lum = lum + rng.normal(0, 3.0, (1, W)) + rng.normal(0, 1.4, (FRIDGE_B, W))
    arr = np.stack([lum, lum + 1, lum + 3], axis=2)
    door = Image.fromarray(arr.clip(0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(0.6))
    img.paste(door, (0, 0))
    d = ImageDraw.Draw(img)
    seam = 250
    d.line((seam, 0, seam, FRIDGE_B), fill="#6E6A66", width=4)      # rostul dintre uși
    d.line((seam + 3, 0, seam + 3, FRIDGE_B), fill="#E9E7E4", width=2)
    # mânerele: bare curbate, închise, cu luciu
    S = 3
    hl = Image.new("RGBA", (W * S, FRIDGE_B * S), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hl)
    for cx, sign in ((seam - 70, 1), (seam + 70, -1)):
        pts_out, pts_in = [], []
        for i in range(61):
            t = i / 60
            y = (40 + t * 640) * S
            bow = sign * 38 * np.sin(np.pi * t)
            pts_out.append(((cx + bow - 15) * S, y)); pts_in.append(((cx + bow + 15) * S, y))
        # umbra mânerului pe ușă
        hd.polygon([(x + 22 * S, y + 10 * S) for x, y in pts_out] + [(x + 22 * S, y + 10 * S) for x, y in pts_in[::-1]], fill=(40, 36, 34, 70))
        hd.polygon(pts_out + pts_in[::-1], fill=(88, 86, 84, 255))
        hd.line([((x + xx2) / 2 - 4 * S, y) for (x, y), (xx2, _) in zip(pts_out, pts_in)], fill=(196, 194, 190, 255), width=5 * S)
        hd.line([(x + 6 * S, y) for x, y in pts_out], fill=(60, 58, 56, 255), width=3 * S)
    hl = hl.filter(ImageFilter.GaussianBlur(1.2 * S)).resize((W, FRIDGE_B), Image.LANCZOS)
    img.paste(hl, (0, 0), hl)
    sh = Image.new("L", (W, 60), 0)                           # umbra de sub uși
    sd = ImageDraw.Draw(sh)
    for y in range(60):
        sd.line((0, y, W, y), fill=int(80 * (1 - y / 59) ** 2))
    img.paste(Image.new("RGB", (W, 60), "#6F655E"), (0, FRIDGE_B), sh)


def handwrite(canvas, lines, x, y, step, S, rng):
    """Scris caligrafic (Allura): rând cu rând, literele legate; rândurile ușor înclinate, ca scrise de mână."""
    for li, line in enumerate(lines):
        size = int(50 * S)
        f = ImageFont.truetype(HAND, size)
        tw = int(f.getlength(line)) + size
        g = Image.new("RGBA", (tw, int(size * 1.7)), (0, 0, 0, 0))
        ImageDraw.Draw(g).text((size * 0.3, size * 0.2), line, font=f, fill=INK + (240,))
        g = g.rotate(rng.uniform(-2.0, 2.0), resample=Image.BICUBIC, expand=True)
        canvas.alpha_composite(g, (int(x + rng.uniform(-3, 5) * S - size * 0.3), int(y + li * step - size * 0.35)))


def note(lines, paper, magnet, rot, seed=0):
    """Post-it liniat, culori vii, lipit sus; colțul de jos se ridică, umbră mai tare în dreapta-jos."""
    S = 3; w, h = 290, 270
    pad = 50
    rng = np.random.default_rng(seed)
    CW, CH = (w + 2 * pad) * S, (h + 2 * pad) * S
    x0, y0 = pad * S, pad * S
    # umbra: lumină de sus-stânga; aproape lipită sus, mai departe jos-dreapta
    sh = Image.new("L", (CW, CH), 0)
    ImageDraw.Draw(sh).polygon([(x0 + 3 * S, y0 + 2 * S), (x0 + (w + 2) * S, y0 + 2 * S),
                                (x0 + (w + 12) * S, y0 + (h + 12) * S), (x0 + 8 * S, y0 + (h + 9) * S)], fill=255)
    sh = sh.filter(ImageFilter.GaussianBlur(4 * S))
    grad = np.linspace(0.35, 0.8, CH)[:, None] * np.ones((1, CW))
    sh = Image.fromarray((np.asarray(sh) * grad).astype("uint8"))
    out = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    out.paste(Image.new("RGBA", (CW, CH), (35, 32, 30, 255)), (0, 0), sh)
    # hârtia
    base = np.array(Image.new("RGB", (w * S, h * S), paper), dtype=np.float32)
    base += rng.normal(0, 2.5, (h * S, w * S, 1))
    yy = np.linspace(0, 1, h * S)[:, None, None]
    xx = np.linspace(0, 1, w * S)[None, :, None]
    base *= 1 - 0.05 * xx - 0.04 * yy
    bend = np.clip((yy - 0.7) / 0.3, 0, 1) * np.clip((xx - 0.4) / 0.6, 0, 1)
    base *= 1 + 0.07 * np.sin(bend * np.pi) - 0.08 * bend ** 3
    pim = Image.fromarray(base.clip(0, 255).astype("uint8")).convert("RGBA")
    pd = ImageDraw.Draw(pim)
    r, g, b = Image.new("RGB", (1, 1), paper).getpixel((0, 0))
    rule = (int(r * 0.82), int(g * 0.82), int(b * 0.82), 150)
    for ly in range(70, h - 10, 29):                           # liniatura fină
        pd.line((0, ly * S, w * S, ly * S), fill=rule, width=2)
    m = Image.new("L", (w * S, h * S), 0)
    pts = [(0, 0), (w * S, 0), (w * S, (h - 9) * S)]
    for i in range(1, 21):                                     # colțul din dreapta-jos, ridicat
        t = i / 20
        pts.append(((w - 9 * (1 - t) - (w - 9) * t) * S, (h - 9 + 9 * t ** 0.6) * S))
    pts.append((0, h * S))
    ImageDraw.Draw(m).polygon(pts, fill=255)
    pim.putalpha(m)
    out.alpha_composite(pim, (x0, y0))
    handwrite(out, lines, x0 + 20 * S, y0 + 30 * S, 58 * S, S, rng)
    out = out.rotate(rot, resample=Image.BICUBIC, expand=True)
    return out.resize((out.width // S, out.height // S), Image.LANCZOS)


def signature(img, mx, y):
    """Fotografia Gabrielei în oval (cadru strâns, cap și umeri, fără mâini), contur verde, apoi numele și titlul."""
    ow, oh = 128, 160
    ph = Image.open(GABI).convert("RGB").crop((717, 132, 1141, 662)).resize((ow * 3, oh * 3), Image.LANCZOS)
    m = Image.new("L", (ow * 3, oh * 3), 0)
    ImageDraw.Draw(m).ellipse((0, 0, ow * 3 - 1, oh * 3 - 1), fill=255)
    ring = Image.new("RGBA", ((ow + 12) * 3, (oh + 12) * 3), (0, 0, 0, 0))
    ImageDraw.Draw(ring).ellipse((0, 0, (ow + 12) * 3 - 1, (oh + 12) * 3 - 1), fill=GREEN)
    ring.paste(ph, (18, 18), m)
    ring = ring.resize((ow + 12, oh + 12), Image.LANCZOS)
    img.paste(ring, (mx, y), ring)
    d = ImageDraw.Draw(img)
    tx = mx + ow + 36
    d.text((tx, y + 30), "Gabriela Borș", font=F("/usr/share/fonts/opentype/inter/Inter-Bold.otf", 32), fill=TXT)
    d.text((tx, y + 74), "Psihologie clinică", font=F(INR, 26), fill=GREY)
    d.text((tx, y + 108), "Consiliere psihologică", font=F(INR, 26), fill=GREY)


def frame(platform):
    mx = 130 if platform == "fb" else 80
    img = Image.new("RGB", (W, H), BG)
    fridge(img)
    for k, (lines, paper, mag, cx, cy, rot) in enumerate(NOTES):
        n = note(lines, paper, mag, rot, seed=k)
        img.paste(n, (cx - n.width // 2, cy - n.height // 2), n)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 14), fill=GREEN)

    d.text((mx, 768), "ORGANIZARE · FUNCȚII EXECUTIVE", font=F(INS, 28), fill=ACC_TXT)
    tf = lora(74, 600)
    d.text((mx, 812), "Nu e lene.", font=tf, fill=TXT)
    d.text((mx, 900), "Organizarea", font=tf, fill=ACC_TXT)
    d.text((mx, 988), "se învață.", font=tf, fill=ACC_TXT)
    d.text((mx, 1094), "Cum îl ajuți pe copil, un pas pe rând.", font=F(INR, 32), fill=GREY)

    if platform == "ig":  # în dreapta titlului, ca să lase jos locul semnăturii
        lab = "Glisează  →"; f = F(INS, 26)
        lw = d.textlength(lab, font=f) + 48
        d.rounded_rectangle((W - mx - lw, 840, W - mx, 892), 26, fill=ACC)
        d.text((W - mx - lw / 2, 866), lab, font=f, fill="white", anchor="mm")

    signature(img, mx, 1160)
    lg = Image.open(LOGO).convert("RGBA"); lg.thumbnail((170, 170), Image.LANCZOS)
    img.paste(lg, (W - mx - lg.width, H - 40 - lg.height), lg)
    return img


if __name__ == "__main__":
    LOGO, OUT, GABI = sys.argv[1:4]
    for p in (sys.argv[4:] or ("fb", "ig")):
        frame(p).save(f"{OUT}/coperta_{p}.jpg", quality=94)
