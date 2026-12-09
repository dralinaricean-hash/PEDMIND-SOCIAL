"""Holul de la intrare pentru imaginea 2/5, desenat din cod (Pillow + numpy), cât mai realist:
lumină din ușa întredeschisă, umbre moi, texturi (perete vopsit, lemn, plăci), reflexii pe metal și ceramică.
Fără fotografii, fără imagini generate cu IA. Funcția publică: hallway(img, W, SC_H)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

S = 2
RNG = np.random.default_rng(42)


def lin(w, h, c0, c1, vertical=True, gamma=1.0):
    t = np.linspace(0, 1, h if vertical else w) ** gamma
    t = t[:, None] if vertical else t[None, :]
    c0, c1 = np.array(c0, np.float32), np.array(c1, np.float32)
    arr = c0 + (c1 - c0) * t[..., None]
    return Image.fromarray(np.broadcast_to(arr, (h, w, 3)).clip(0, 255).astype("uint8"))


def poly_paste(dst, pts, src, blur=0):
    m = Image.new("L", dst.size, 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    if blur:
        m = m.filter(ImageFilter.GaussianBlur(blur))
    if isinstance(src, tuple):
        src = Image.new("RGB", dst.size, src)
    dst.paste(src, (0, 0), m)


def rect_grad(dst, box, c0, c1, vertical=True, gamma=1.0, radius=0):
    x0, y0, x1, y1 = [int(v) for v in box]
    g = lin(x1 - x0, y1 - y0, c0, c1, vertical, gamma)
    m = Image.new("L", g.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, g.width - 1, g.height - 1), radius, fill=255)
    dst.paste(g, (x0, y0), m)


def shadow(dst, shape_fn, color, alpha, blur):
    m = Image.new("L", dst.size, 0)
    shape_fn(ImageDraw.Draw(m))
    m = m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * alpha))
    dst.paste(Image.new("RGB", dst.size, color), (0, 0), m)


def glow(dst, cx, cy, rx, ry, color, alpha):
    w, h = dst.size
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    g = np.exp(-(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2))
    m = Image.fromarray((g * 255 * alpha).clip(0, 255).astype("uint8"))
    dst.paste(Image.new("RGB", dst.size, color), (0, 0), m)


def bevel(d, box, light, dark, wdt):
    x0, y0, x1, y1 = box
    d.line((x0, y0, x1, y0), fill=light, width=wdt); d.line((x0, y0, x0, y1), fill=light, width=wdt)
    d.line((x0, y1, x1, y1), fill=dark, width=wdt); d.line((x1, y0, x1, y1), fill=dark, width=wdt)


def hallway(img, W, SC_H):
    w, h = W * S, SC_H * S
    floor_y = 440 * S
    # ---------- peretele: verde vopsit mat, mai luminos lângă ușă, umbrit spre margini
    yy = np.linspace(0, 1, h)[:, None]
    xx = np.linspace(0, 1, w)[None, :]
    light = 0.80 + 0.30 * np.exp(-((xx - 0.66) / 0.33) ** 2) * np.exp(-((yy - 0.6) / 0.7) ** 2)
    light *= 1 - 0.18 * (np.abs(xx - 0.55) ** 2) - 0.10 * yy
    base = np.array([70, 98, 84], np.float32)
    wall = base * light[..., None]
    paint = Image.fromarray(RNG.normal(128, 30, (h, w)).clip(0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.5))
    wall += (np.asarray(paint, np.float32)[..., None] - 128) * 0.05
    sc = Image.fromarray(wall.clip(0, 255).astype("uint8"))
    d = ImageDraw.Draw(sc)

    # ---------- lambriu: brâu cu relief + două panouri cu baghetă
    rail = 300 * S
    rect_grad(sc, (0, rail - 6 * S, w, rail + 10 * S), (104, 132, 116), (54, 76, 64))
    for x0 in (24, 262):
        bx = (x0 * S, 330 * S, (x0 + 210) * S, 425 * S)
        bevel(d, bx, (96, 124, 108), (46, 66, 56), 3 * S)
        bevel(d, (bx[0] + 8 * S, bx[1] + 8 * S, bx[2] - 8 * S, bx[3] - 8 * S), (46, 66, 56), (92, 120, 104), 2 * S)
    rect_grad(sc, (0, floor_y - 26 * S, w, floor_y), (190, 204, 194), (150, 166, 156))  # plinta

    # ---------- ușa: tocul, canatul întredeschis, lumina de afară
    dx0, dx1, dy0 = 560 * S, 836 * S, 58 * S
    rect_grad(sc, (dx0 - 26 * S, dy0 - 26 * S, dx1 + 26 * S, floor_y), (196, 212, 202), (160, 178, 168), vertical=False)
    bevel(d, (dx0 - 26 * S, dy0 - 26 * S, dx1 + 26 * S, floor_y), (222, 232, 226), (120, 138, 128), 3 * S)
    rect_grad(sc, (dx0, dy0, dx1, floor_y), (255, 252, 242), (246, 240, 222))
    # canatul (puțin rotit spre interior): trapez
    lx = dx1 - 46 * S
    door_pts = [(dx0, dy0), (lx, dy0 + 8 * S), (lx, floor_y - 6 * S), (dx0, floor_y)]
    poly_paste(sc, door_pts, lin(w, h, (182, 202, 190), (150, 172, 160), vertical=False))
    d = ImageDraw.Draw(sc)
    # muchia canatului luminată
    d.polygon([(lx, dy0 + 8 * S), (lx + 8 * S, dy0 + 10 * S), (lx + 8 * S, floor_y - 8 * S), (lx, floor_y - 6 * S)], fill=(226, 234, 226))
    # geamurile mate, cu lumină
    for gx0, gx1 in ((dx0 + 30 * S, dx0 + 104 * S), (dx0 + 140 * S, dx0 + 212 * S)):
        rect_grad(sc, (gx0, dy0 + 32 * S, gx1, dy0 + 196 * S), (244, 246, 240), (214, 222, 214))
        bevel(d, (gx0, dy0 + 32 * S, gx1, dy0 + 196 * S), (128, 150, 138), (220, 230, 224), 3 * S)
    # panoul de jos, în relief
    pb = (dx0 + 30 * S, dy0 + 232 * S, dx0 + 212 * S, floor_y - 34 * S)
    bevel(d, pb, (206, 222, 212), (122, 144, 132), 4 * S)
    bevel(d, (pb[0] + 10 * S, pb[1] + 10 * S, pb[2] - 10 * S, pb[3] - 10 * S), (128, 150, 138), (204, 220, 210), 3 * S)
    # clanța și fanta din alamă
    for r, col in ((11, (120, 86, 36)), (9, (176, 134, 62)), (4, (238, 214, 150))):
        cx, cy = dx0 + 18 * S - (2 * S if r == 4 else 0), 270 * S - (3 * S if r == 4 else 0)
        d.ellipse((cx - r * S, cy - r * S, cx + r * S, cy + r * S), fill=col)
    rect_grad(sc, (dx0 + 92 * S, 262 * S, dx0 + 152 * S, 276 * S), (214, 176, 98), (128, 92, 40))
    # strălucirea luminii de afară
    glow(sc, dx1 - 10 * S, 250 * S, 90 * S, 260 * S, (255, 250, 232), 0.35)

    # ---------- podeaua: plăci în perspectivă, punct de fugă în ușă
    vx, vy = 700 * S, 180 * S
    fl = lin(w, h - floor_y, (176, 178, 174), (206, 208, 204))
    sc.paste(fl, (0, floor_y))
    d = ImageDraw.Draw(sc)
    for k in range(-30, 31):  # linii spre punctul de fugă
        xb = vx + k * 70 * S
        t = (floor_y - vy) / (h - vy)
        xa = vx + (xb - vx) * t
        d.line((xa, floor_y, xb, h), fill=(150, 152, 148), width=S)
    for j in range(1, 7):  # rosturi orizontale, tot mai rare spre privitor
        yj = floor_y + (h - floor_y) * (j / 7) ** 1.5
        d.line((0, yj, w, yj), fill=(156, 158, 154), width=S)
    # lumina din ușă pe podea
    m = Image.new("L", sc.size, 0)
    ImageDraw.Draw(m).polygon([(dx0, floor_y), (lx, floor_y), (lx + 200 * S, h), (dx0 - 80 * S, h)], fill=150)
    m = m.filter(ImageFilter.GaussianBlur(22 * S))
    sc.paste(Image.new("RGB", sc.size, (255, 250, 236)), (0, 0), m)

    # ---------- consola din lemn închis
    cx0, cx1, ctop = 70 * S, 470 * S, 340 * S
    shadow(sc, lambda dd: dd.rectangle((cx0 + 10 * S, ctop + 6 * S, cx1 + 30 * S, floor_y + 4 * S)), (24, 34, 28), 0.55, 14 * S)
    shadow(sc, lambda dd: dd.ellipse((cx0 - 10 * S, floor_y - 6 * S, cx1 + 40 * S, floor_y + 18 * S)), (20, 20, 18), 0.6, 8 * S)
    body = np.full((h, w, 3), (52, 43, 37), np.float32)
    streak = RNG.normal(0, 5, (h, 1)) + np.sin(np.linspace(0, 40, w))[None, :] * 2
    body += streak[..., None]
    wood = Image.fromarray(body.clip(0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur((6 * S, 0.5)))
    m = Image.new("L", sc.size, 0)
    ImageDraw.Draw(m).rectangle((cx0 + 8 * S, ctop + 16 * S, cx1 - 8 * S, ctop + 92 * S), fill=255)
    sc.paste(wood, (0, 0), m)
    d = ImageDraw.Draw(sc)
    rect_grad(sc, (cx0, ctop, cx1, ctop + 16 * S), (96, 82, 70), (42, 35, 30))  # blatul, cu muchie luminată
    mid = (cx0 + cx1) // 2
    for x0_, x1_ in ((cx0 + 8 * S, mid), (mid, cx1 - 8 * S)):  # sertarele
        bevel(d, (x0_ + 6 * S, ctop + 22 * S, x1_ - 6 * S, ctop + 86 * S), (78, 66, 57), (28, 23, 20), 2 * S)
        hx = (x0_ + x1_) // 2
        rect_grad(sc, (hx - 18 * S, ctop + 50 * S, hx + 18 * S, ctop + 56 * S), (226, 190, 110), (130, 96, 46))
    for lx_ in (cx0 + 18 * S, cx1 - 30 * S):  # picioarele
        rect_grad(sc, (lx_, ctop + 92 * S, lx_ + 12 * S, floor_y + 2 * S), (70, 58, 50), (30, 25, 22), vertical=False)

    # ---------- veioza aprinsă: halou cald pe perete
    lcx = cx0 + 74 * S
    glow(sc, lcx, ctop - 150 * S, 120 * S, 90 * S, (255, 226, 170), 0.35)
    d = ImageDraw.Draw(sc)
    base_pts = [(lcx - 34 * S, ctop), (lcx - 14 * S, ctop - 46 * S), (lcx - 30 * S, ctop - 82 * S), (lcx + 30 * S, ctop - 82 * S), (lcx + 14 * S, ctop - 46 * S), (lcx + 34 * S, ctop)]
    poly_paste(sc, base_pts, lin(w, h, (214, 150, 96), (120, 70, 36), vertical=False))
    glow(sc, lcx - 12 * S, ctop - 60 * S, 10 * S, 26 * S, (255, 236, 210), 0.5)
    shade = [(lcx - 62 * S, ctop - 92 * S), (lcx + 62 * S, ctop - 92 * S), (lcx + 44 * S, ctop - 176 * S), (lcx - 44 * S, ctop - 176 * S)]
    poly_paste(sc, shade, lin(w, h, (246, 238, 220), (255, 248, 230)))
    poly_paste(sc, [(lcx - 62 * S, ctop - 92 * S), (lcx + 62 * S, ctop - 92 * S), (lcx + 58 * S, ctop - 100 * S), (lcx - 58 * S, ctop - 100 * S)], (255, 250, 236))

    # ---------- planta într-un ghiveci alb
    px, py = cx1 - 38 * S, ctop
    rect_grad(sc, (px - 26 * S, py - 44 * S, px + 26 * S, py), (246, 242, 234), (190, 184, 174), vertical=False, radius=6 * S)
    d = ImageDraw.Draw(sc)
    for k in range(26):
        a = RNG.uniform(-3.0, -0.1)
        r = RNG.uniform(20, 70) * S
        lx_, ly_ = px + np.cos(a) * r, py - 40 * S + np.sin(a) * r * 0.8
        g = int(RNG.uniform(80, 140))
        col = (int(g * 0.45), g, int(g * 0.5))
        d.ellipse((lx_ - 13 * S, ly_ - 8 * S, lx_ + 13 * S, ly_ + 8 * S), fill=col)
        d.line((px, py - 40 * S, lx_, ly_), fill=(52, 90, 50), width=S)
    for k in range(5):  # frunze care atârnă peste consolă
        lx_ = px + 14 * S + int(np.sin(k * 0.7) * 8 * S); ly_ = py + 6 * S + k * 13 * S
        d.ellipse((lx_ - 10 * S, ly_ - 7 * S, lx_ + 10 * S, ly_ + 7 * S), fill=(70, 128, 66))

    # ---------- bolul de ceramică pentru chei
    bx, by, br = 262 * S, ctop, 80 * S
    shadow(sc, lambda dd: dd.ellipse((bx - br + 6 * S, by - 10 * S, bx + br + 16 * S, by + 6 * S)), (20, 16, 14), 0.7, 5 * S)
    bowl = [(bx - br + t * 2 * br, by - 40 * S + (np.sin(np.pi * t) ** 0.8) * 40 * S) for t in np.linspace(0, 1, 50)]
    poly_paste(sc, [(bx - br, by - 40 * S)] + bowl, lin(w, h, (246, 238, 224), (170, 156, 136), vertical=False))
    d = ImageDraw.Draw(sc)
    d.ellipse((bx - br, by - 52 * S, bx + br, by - 28 * S), fill=(232, 222, 206))
    m = Image.new("L", sc.size, 0)
    ImageDraw.Draw(m).ellipse((bx - br + 8 * S, by - 49 * S, bx + br - 8 * S, by - 31 * S), fill=255)
    sc.paste(lin(w, h, (120, 106, 92), (176, 162, 146)), (0, 0), m)
    glow(sc, bx - 40 * S, by - 20 * S, 16 * S, 7 * S, (255, 255, 250), 0.45)
    d = ImageDraw.Draw(sc)
    # cheile din bol
    d.ellipse((bx - 20 * S, by - 56 * S, bx + 14 * S, by - 36 * S), outline=(226, 226, 230), width=4 * S)
    for (x0_, y0_, x1_, y1_, c0, c1) in ((bx + 6 * S, by - 44 * S, bx + 52 * S, by - 56 * S, (236, 206, 120), (150, 112, 40)),
                                          (bx - 14 * S, by - 42 * S, bx - 54 * S, by - 54 * S, (232, 234, 240), (136, 140, 150))):
        d.line((x0_, y0_, x1_, y1_), fill=c1, width=9 * S)
        d.line((x0_, y0_ - 2 * S, x1_, y1_ - 2 * S), fill=c0, width=4 * S)
    # brelocul mare, galben, atârnă peste margine
    d.line((bx - 2 * S, by - 38 * S, bx - 2 * S, by - 18 * S), fill=(206, 206, 212), width=3 * S)
    shadow(sc, lambda dd: dd.rounded_rectangle((bx - 22 * S, by - 14 * S, bx + 30 * S, by + 44 * S), 12 * S), (20, 16, 14), 0.5, 5 * S)
    rect_grad(sc, (bx - 28 * S, by - 20 * S, bx + 24 * S, by + 38 * S), (255, 222, 96), (222, 166, 20), vertical=False, radius=13 * S)
    d = ImageDraw.Draw(sc)
    d.ellipse((bx - 8 * S, by - 16 * S, bx + 4 * S, by - 4 * S), fill=(90, 70, 30))
    glow(sc, bx - 16 * S, by + 4 * S, 6 * S, 14 * S, (255, 246, 210), 0.55)

    # ---------- finisaj: vignetă ușoară și granulație
    arr = np.asarray(sc, np.float32)
    vig = 1 - 0.22 * (((xx - 0.6) / 0.75) ** 2 + ((yy - 0.45) / 0.9) ** 2)
    arr = arr * vig[..., None] + RNG.normal(0, 2.0, (h, w, 1))
    sc = Image.fromarray(arr.clip(0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(0.5))
    img.paste(sc.resize((W, SC_H), Image.LANCZOS), (0, 0))
