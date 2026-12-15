"""Helpers for the PedMind Care 'Furia' carousel (15 Dec 2026)."""
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
BG = (252, 250, 247)        # #FCFAF7
TXT = (58, 48, 43)          # #3A302B
GREY = (111, 97, 90)        # #6F615A
GREEN = (170, 194, 33)      # #AAC221 band
GREEN_T = (92, 107, 15)     # #5C6B0F text green
ACC = (179, 67, 155)        # #B3439B accent (book colour)
ACC_T = (126, 42, 114)      # #7E2A72 accent text
ACC_PALE = (246, 227, 241)  # #F6E3F1 card
WHITE = (255, 255, 255)

LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
INTER = {"r": "/usr/share/fonts/opentype/inter/Inter-Regular.otf",
         "m": "/usr/share/fonts/opentype/inter/Inter-Medium.otf",
         "s": "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",
         "b": "/usr/share/fonts/opentype/inter/Inter-Bold.otf"}


def lora(size, weight=600):
    f = ImageFont.truetype(LORA, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def inter(size, w="r"):
    return ImageFont.truetype(INTER[w], size)


def recolor_accent(img, target_hue_deg=313.0):
    """Shift magenta/raspberry objects to the book's hue; leaves skin, wood, plants alone."""
    bgr = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV_FULL).astype(np.float32)  # H 0-255
    h = hsv[..., 0] * 360 / 256
    s = hsv[..., 1] / 255
    # weight: inside 290-358 deg, saturated enough; feathered edges
    wh = np.clip((h - 285) / 10, 0, 1) * np.clip((360 - h) / 8, 0, 1)
    ws = np.clip((s - 0.18) / 0.12, 0, 1)
    wgt = cv2.GaussianBlur(wh * ws, (0, 0), 1.2)
    delta = (target_hue_deg - h + 180) % 360 - 180   # shortest way round the colour wheel
    wgt = wgt * (wh > 0)  # never spill onto non-magenta pixels
    newh = (h + delta * wgt) % 360
    hsv[..., 0] = np.clip(newh * 256 / 360, 0, 255)
    out = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR_FULL)
    return Image.fromarray(cv2.cvtColor(out, cv2.COLOR_BGR2RGB))


def load_photo(path, zoom=1.0, anchor_bottom=False):
    im = Image.open(path).convert("RGB")
    r = max(W / im.width, H / im.height) * zoom
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = (im.width - W) // 2
    y = (im.height - H) if anchor_bottom else (im.height - H) // 2
    return recolor_accent(im.crop((x, y, x + W, y + H)))


def load_photo_shift(path, shift):
    """Move the photo down by `shift` px; the top strip (plain wall) is stretched to fill."""
    base = load_photo(path)
    out = Image.new("RGB", (W, H))
    out.paste(base.crop((0, 0, W, H - shift)), (0, shift))
    strip = base.crop((0, 0, W, 40)).resize((W, shift + 40), Image.BILINEAR)
    out.paste(strip.crop((0, 0, W, shift)), (0, 0))
    return out


def veil(img, top_alpha=0.9, solid_to=0.30, fade_to=0.52):
    """Cream veil over the top of the photo for text."""
    a = np.zeros((H, 1), np.float32)
    ys = np.arange(H) / H
    a[:, 0] = np.where(ys < solid_to, top_alpha,
                       np.clip(top_alpha * (fade_to - ys) / (fade_to - solid_to), 0, 1))
    a = np.repeat(a, W, axis=1)[..., None]
    base = np.array(img).astype(np.float32)
    out = base * (1 - a) + np.array(BG, np.float32) * a
    return Image.fromarray(out.astype(np.uint8))


def band(d):
    d.rectangle((0, 0, W, 14), fill=GREEN)


def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, xy, text, font, fill, maxw, lh):
    x, y = xy
    for ln in wrap(d, text, font, maxw):
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def logo_card(img, logo, w=170, margin=60):
    lg = logo.copy()
    lg.thumbnail((w, w), Image.LANCZOS)
    pad = 16
    cw, ch = lg.width + 2 * pad, lg.height + 2 * pad
    x, y = W - margin - cw, H - margin - ch
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((x, y, x + cw, y + ch), radius=18, fill=WHITE)
    img.paste(lg, (x + pad, y + pad), lg)


def page_no(d, n, total=5):
    d.text((W - 80, 40), f"{n}/{total}", font=inter(24, "m"), fill=GREY, anchor="ra")


def save(img, path):
    img.save(path, "JPEG", quality=100, subsampling=0)


AS_PHOTO = "/home/claude/dralinaricean-hash/pedmind-social/social/echipa-ana-sofia-1411/carusel/1.jpg"


def logo_top(img, logo, m, w=150, y=34):
    lg = logo.copy()
    lg.thumbnail((w, w), Image.LANCZOS)
    img.paste(lg, (W - m - lg.width, y), lg)
    return lg.width


def oval_photo(h=150):
    from PIL import ImageOps
    src = Image.open(AS_PHOTO).convert("RGB").crop((290, 60, 710, 580))
    w = round(h * src.width / src.height)
    ph = src.resize((w * 3, h * 3), Image.LANCZOS)
    mask = Image.new("L", ph.size, 0)
    ImageDraw.Draw(mask).ellipse((0, 0, ph.width - 1, ph.height - 1), fill=255)
    ring = Image.new("RGBA", (ph.width + 24, ph.height + 24), (0, 0, 0, 0))
    ImageDraw.Draw(ring).ellipse((0, 0, ring.width - 1, ring.height - 1), fill=GREEN + (255,))
    ring.paste(ph, (12, 12), mask)
    return ring.resize((ring.width // 3, ring.height // 3), Image.LANCZOS)


def signature(img, x, y):
    """White card: oval photo + name + full title. Returns card box."""
    ov = oval_photo(132)
    d = ImageDraw.Draw(img)
    name_f, t_f = inter(30, "b"), inter(23, "r")
    lines = ["Psiholog, cu formare în psihoterapie", "cognitiv-comportamentală"]
    tw = max(d.textlength(l, font=t_f) for l in lines + []) 
    tw = max(tw, d.textlength("Ana-Sofia Maracuța", font=name_f))
    pad = 20
    cw = pad + ov.width + 22 + tw + pad
    ch = pad + ov.height + pad
    d.rounded_rectangle((x, y, x + cw, y + ch), radius=22, fill=WHITE)
    img.paste(ov, (x + pad, y + pad), ov)
    tx = x + pad + ov.width + 22
    ty = y + ch // 2 - 50
    d.text((tx, ty), "Ana-Sofia Maracuța", font=name_f, fill=TXT)
    for i, l in enumerate(lines):
        d.text((tx, ty + 44 + i * 30), l, font=t_f, fill=GREY)
    return (x, y, x + cw, y + ch)


def signature_top(img, x, y, h=104, name="Sofia Maracuța"):
    """Oval photo + name only, no card (on the cream veil). Returns bottom y."""
    ov = oval_photo(h)
    img.paste(ov, (x, y), ov)
    d = ImageDraw.Draw(img)
    d.text((x + ov.width + 18, y + ov.height // 2), name, font=inter(30, "b"), fill=TXT, anchor="lm")
    return y + ov.height


def signature_small(img, x, y, h=78, name="Sofia Maracuța",
                    role="Psihoterapie cognitiv-comportamentală"):
    ov = oval_photo(h)
    img.paste(ov, (x, y), ov)
    d = ImageDraw.Draw(img)
    tx = x + ov.width + 16
    cy = y + ov.height // 2
    d.text((tx, cy - 4), name, font=inter(27, "b"), fill=TXT, anchor="ls")
    d.text((tx, cy + 6), role, font=inter(23, "r"), fill=GREY, anchor="lt")
    return y + ov.height


def signature_card_right(img, m, bottom=50, h=96, name="Sofia Maracuța",
                         role=("Psihoterapie", "cognitiv-comportamentală"), card=False):
    ov = oval_photo(h)
    d = ImageDraw.Draw(img)
    nf, rf = inter(28, "b"), inter(22, "r")
    tw = max([d.textlength(name, font=nf)] + [d.textlength(r, font=rf) for r in role])
    pad = 18
    cw = pad + ov.width + 16 + tw + pad
    ch = pad + ov.height + pad
    x, y = int(W - m - cw), int(H - bottom - ch)
    if card:
        d.rounded_rectangle((x, y, x + cw, y + ch), radius=20, fill=WHITE)
    img.paste(ov, (x + pad, y + pad), ov)
    tx = x + pad + ov.width + 16
    ty = y + ch // 2 - 44
    d.text((tx, ty), name, font=nf, fill=TXT)
    for i, r in enumerate(role):
        d.text((tx, ty + 40 + i * 27), r, font=inter(22, 'm'), fill=TXT if not card else GREY)


def signature_magenta(img, cx, bottom=48, h=92, alpha=0.80, name="Sofia Maracuța",
                      role=("Psihoterapie", "cognitiv-comportamentală")):
    """Translucent accent card, white text, centred on cx."""
    ov = oval_photo(h)
    d = ImageDraw.Draw(img)
    nf, rf = inter(28, "b"), inter(22, "m")
    tw = max([d.textlength(name, font=nf)] + [d.textlength(r, font=rf) for r in role])
    pad = 16
    cw = int(pad + ov.width + 16 + tw + pad + 6)
    ch = int(pad + ov.height + pad)
    x, y = int(cx - cw / 2), int(H - bottom - ch)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).rounded_rectangle((x, y, x + cw, y + ch), radius=22,
                                           fill=ACC + (round(255 * alpha),))
    img.paste(Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB"))
    img.paste(ov, (x + pad, y + pad), ov)
    d = ImageDraw.Draw(img)
    tx = x + pad + ov.width + 16
    ty = y + ch // 2 - 44
    d.text((tx, ty), name, font=nf, fill=WHITE)
    for i, r in enumerate(role):
        d.text((tx, ty + 40 + i * 27), r, font=rf, fill=WHITE)
