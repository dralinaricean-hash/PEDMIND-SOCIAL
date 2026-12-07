import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SRC, LOGO, OUT, PLATFORM = sys.argv[1:5]
W, H = 1080, 1350
im = Image.open(SRC).convert("RGB")
s = W / im.width
im = im.resize((W, round(im.height * s)), Image.LANCZOS)
top = 60
im = im.crop((0, top, W, top + H))

M = 130 if PLATFORM == "fb" else 80
# logo on white rounded card, bottom right
logo = Image.open(LOGO).convert("RGBA")
lw = 170
lh = round(logo.height * lw / logo.width)
logo = logo.resize((lw, lh), Image.LANCZOS)
pad = 16
cw, ch = lw + 2 * pad, lh + 2 * pad
cx = W - M - cw + (0 if PLATFORM == "fb" else 0)
cy = H - 40 - ch
shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(shadow)
sd.rounded_rectangle([cx, cy + 6, cx + cw, cy + ch + 6], radius=22, fill=(58, 48, 43, 60))
shadow = shadow.filter(ImageFilter.GaussianBlur(10))
base = im.convert("RGBA")
base = Image.alpha_composite(base, shadow)
d = ImageDraw.Draw(base)
d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=22, fill=(255, 255, 255, 255))
base.paste(logo, (cx + pad, cy + pad), logo)

if PLATFORM == "ig":
    f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 26)
    d.text((W - 80 - 50, 44), "1/4", font=f, fill="#6F615A")
    # glisează pill bottom-left
    t = "glisează →"
    tw = d.textlength(t, font=f)
    d.rounded_rectangle([80, H - 40 - 56, 80 + tw + 40, H - 40], radius=28, fill=(255, 255, 255, 235))
    d.text((100, H - 40 - 56 + 13), t, font=f, fill="#B85A12")

base.convert("RGB").save(OUT, quality=93)
