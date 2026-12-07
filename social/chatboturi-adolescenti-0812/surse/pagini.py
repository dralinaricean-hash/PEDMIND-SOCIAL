"""Carusel „Chatboturi și adolescenți” (8 dec 2026) — paginile interioare, 1080x1350, aceleași pe FB și IG."""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
BG = "#FCFAF7"; TXT = "#3A302B"; GREY = "#6F615A"; LOGOGREY = "#7D6E66"; GREEN = "#AAC221"
ACC = "#1F7A8C"; ACC_TXT = "#155E6B"; CARD = "#DDEFF2"; CARD2 = "#F3EFEB"
INB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
INS = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
INR = "/usr/share/fonts/opentype/inter/Inter-Regular.otf"
LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
PHOTO, LOGO, OUT = sys.argv[1:4]
MX = 80


def lora(size, wght=600):
    f = ImageFont.truetype(LORA, size); f.set_variation_by_axes([wght]); return f


def F(p, s):
    return ImageFont.truetype(p, s)


def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines


def avatar(d_px):
    im = Image.open(PHOTO).convert("RGB").crop((540, 230, 860, 550)).resize((d_px, d_px), Image.LANCZOS)
    m = Image.new("L", (d_px * 4, d_px * 4), 0)
    ImageDraw.Draw(m).ellipse((0, 0, d_px * 4, d_px * 4), fill=255)
    m = m.resize((d_px, d_px), Image.LANCZOS)
    out = Image.new("RGBA", (d_px + 10, d_px + 10), (0, 0, 0, 0))
    ImageDraw.Draw(out).ellipse((0, 0, d_px + 9, d_px + 9), fill=GREEN)
    out.paste(im, (5, 5), m)
    return out


def base(page, label, title_lines, total=5):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 14), fill=GREEN)
    av = avatar(84); img.paste(av, (W - MX - av.width, 46), av)
    d.text((W - MX - av.width - 24, 74), f"{page}/{total}", font=F(INS, 26), fill=GREY, anchor="ra")
    d.text((MX, 64), label, font=F(INS, 26), fill=ACC_TXT)
    y = 160
    tf = lora(68, 600)
    for l in title_lines:
        d.text((MX, y), l, font=tf, fill=TXT); y += 84
    lg = Image.open(LOGO).convert("RGBA"); lg.thumbnail((150, 150), Image.LANCZOS)
    img.paste(lg, (W - MX - lg.width, H - 50 - lg.height), lg)
    return img, d, y + 20


def source(d, text):
    f = F(INR, 21)
    y = H - 150
    for l in wrap(d, text, f, 700):
        d.text((MX, y), l, font=f, fill=GREY); y += 30


def icon_check(d, x, y, r=22, col=ACC):
    d.ellipse((x - r, y - r, x + r, y + r), outline=col, width=5)
    d.line((x - 10, y + 1, x - 3, y + 9), fill=col, width=5)
    d.line((x - 3, y + 9, x + 11, y - 8), fill=col, width=5)


def icon_x(d, x, y, r=22, col=LOGOGREY):
    d.ellipse((x - r, y - r, x + r, y + r), outline=col, width=5)
    d.line((x - 8, y - 8, x + 8, y + 8), fill=col, width=5)
    d.line((x - 8, y + 8, x + 8, y - 8), fill=col, width=5)


def page2():
    img, d, y = base(2, "CE E ȘI CE NU E", ["Un chatbot", "nu e un terapeut."])
    fb, fr = F(INB, 32), F(INR, 31)
    tw = W - 2 * MX - 110
    # card „ce face”
    lines = wrap(d, "Răspunde imediat, la orice oră, cu un ton cald. De aceea e ușor să ajungă primul loc unde scrii când ți-e greu.", fr, tw)
    h = 70 + 44 + len(lines) * 42 + 20
    d.rounded_rectangle((MX, y, W - MX, y + h), 28, fill=CARD)
    icon_check(d, MX + 50, y + 58)
    d.text((MX + 92, y + 40), "Ce face", font=fb, fill=ACC_TXT)
    yy = y + 92
    for l in lines:
        d.text((MX + 92, yy), l, font=fr, fill=TXT); yy += 42
    y += h + 30
    # card „ce nu poate”
    items = [
        "Nu îl cunoaște pe copil. Prezice cuvinte.",
        "Empatia lui e simulată.",
        "Poate greși, spunând totul cu siguranță.",
        "Tinde să-i dea dreptate.",
        "Într-o criză, discuția poate continua fără ca un om să intervină.",
        "Ce îi scrii nu rămâne neapărat privat.",
    ]
    rows = [wrap(d, it, fr, tw) for it in items]
    h = 92 + sum(len(r) * 40 + 22 for r in rows) + 10
    d.rounded_rectangle((MX, y, W - MX, y + h), 28, fill=CARD2)
    d.text((MX + 40, y + 36), "Ce nu poate", font=fb, fill=TXT)
    yy = y + 98
    for r in rows:
        icon_x(d, MX + 60, yy + 20, r=18)
        for l in r:
            d.text((MX + 100, yy), l, font=fr, fill=TXT); yy += 40
        yy += 22
    source(d, "Surse: Dvir, Moore & Kelly (2026), JAACAP; Moore, Kelly & Dvir (2026), The Conversation.")
    img.save(f"{OUT}/2.jpg", quality=94)


def quote_card(d, y, text, font, fill, col, tw, bar=None, strike=False):
    lines = wrap(d, text, font, tw)
    h = 40 + len(lines) * 44 + 30
    d.rounded_rectangle((MX, y, W - MX, y + h), 24, fill=fill)
    if bar:
        d.rounded_rectangle((MX, y, MX + 12, y + h), 6, fill=bar)
    yy = y + 36
    for l in lines:
        d.text((MX + 44, yy), l, font=font, fill=col)
        if strike:
            lw = d.textlength(l, font=font)
            d.line((MX + 40, yy + 22, MX + 48 + lw, yy + 22), fill=col, width=3)
        yy += 44
    return y + h


def page3():
    img, d, y = base(3, "CUM ÎNCEPI DISCUȚIA", ["Întreabă,", "fără să judeci."])
    fs, fq = F(INS, 28), F(INS, 33); y += 24
    tw = W - 2 * MX - 90
    d.text((MX, y), "În loc de:", font=fs, fill=GREY); y += 50
    y = quote_card(d, y, "„Vorbești cu chatboturi?”", fq, CARD2, GREY, tw, strike=True) + 44
    d.text((MX, y), "Încearcă:", font=fs, fill=ACC_TXT); y += 50
    for q in ("„Despre ce vorbești cu ChatGPT?”",
              "„Ți s-a părut ceva ciudat, neplăcut sau surprinzător în ce ți-a răspuns?”",
              "„Cum îl folosești când ești supărat sau copleșit?”"):
        y = quote_card(d, y, q, fq, CARD, TXT, tw, bar=ACC) + 22
    y += 14
    for l in wrap(d, "Ascultă până la capăt. O întrebare închisă poate suna a reproș, iar una deschisă ține discuția vie.", F(INR, 30), W - 2 * MX):
        d.text((MX, y), l, font=F(INR, 30), fill=TXT); y += 42
    source(d, "Sursă: Moore, Kelly & Dvir (2026), The Conversation.")
    img.save(f"{OUT}/3.jpg", quality=94)


def page4():
    img, d, y = base(4, "SEMNALE", ["Când merită", "să fii atent"])
    y += 24
    fr = F(INR, 32); fn = lora(64, 700)
    tw = W - 2 * MX - 150
    items = ("Petrece tot mai mult timp vorbind cu chatbotul.",
             "Pune tot mai puțin timp și suflet în relațiile cu familia, prietenii și profesorii.",
             "Se supără sau devine iritat când îi limitezi accesul.",
             "Când îi e greu sau e în criză, scrie chatbotului în loc să vorbească cu un om.")
    for i, it in enumerate(items, 1):
        lines = wrap(d, it, fr, tw)
        h = max(130, 56 + len(lines) * 44)
        d.rounded_rectangle((MX, y, W - MX, y + h), 24, fill=CARD if i == 4 else CARD2)
        d.text((MX + 62, y + h / 2), str(i), font=fn, fill=ACC, anchor="mm")
        yy = y + (h - len(lines) * 44) / 2
        for l in lines:
            d.text((MX + 124, yy), l, font=fr, fill=TXT); yy += 44
        y += h + 22
    y += 10
    for l in wrap(d, "În pericol imediat, sună la 112.", F(INS, 30), W - 2 * MX):
        d.text((MX, y), l, font=F(INS, 30), fill=ACC_TXT); y += 42
    source(d, "Sursă: Moore, Kelly & Dvir (2026), The Conversation.")
    img.save(f"{OUT}/4.jpg", quality=94)


def page5():
    img, d, y = base(5, "CE POȚI FACE ACASĂ", ["Limite, nu interdicții."])
    y += 30
    fr = F(INR, 31)
    tw = W - 2 * MX - 70
    items = ("Tratează chatbotul ca pe celelalte ecrane, cu limite de timp, mai ales seara târziu.",
             "Stabiliți împreună când nu se folosește: în momentele de criză sau de mare supărare.",
             "Faceți o listă cu oamenii la care poate apela: un prieten, un părinte, consilierul școlar.",
             "Exersați alte moduri de a se liniști: scrisul, respirația, distragerea atenției și ancorarea în prezent (grounding).",
             "Vorbiți des despre cum îl folosește, nu o singură dată.")
    for it in items:
        lines = wrap(d, it, fr, tw)
        icon_check(d, MX + 22, y + 22, r=20)
        yy = y
        for l in lines:
            d.text((MX + 70, yy), l, font=fr, fill=TXT); yy += 42
        y = yy + 34
    y += 20
    box = wrap(d, "Și noi folosim IA la aceste postări. Niciuna nu se publică până nu o citește și o aprobă un medic.", F(INS, 29), W - 2 * MX - 80)
    h = 44 + len(box) * 40 + 20
    d.rounded_rectangle((MX, y, W - MX, y + h), 24, fill=CARD)
    yy = y + 30
    for l in box:
        d.text((MX + 40, yy), l, font=F(INS, 29), fill=ACC_TXT); yy += 40
    source(d, "Sursă: Moore, Kelly & Dvir (2026), The Conversation.")
    img.save(f"{OUT}/5.jpg", quality=94)


def li2():
    img, d, y = base(2, "CE RISCURI NUMESC AUTORII", ["Patru riscuri"], total=4)
    y += 20
    fb, fr = F(INB, 31), F(INR, 28)
    tw = W - 2 * MX - 80
    items = (("Utilizarea excesivă", "Atașamentul față de chatbot poate lua locul relațiilor reale, mai ales la adolescenții singuri sau anxioși."),
             ("Dezinformarea", "Sfaturi inexacte, prezentate cu multă siguranță, care pot întări convingeri nesănătoase."),
             ("Afectarea testării realității", "Relația simulată poate fi trăită ca una reală. Empatia chatbotului e simulată."),
             ("Răspunsuri nesigure în criză", "Răspunsuri inadecvate la ideația suicidară. Discuția poate continua fără oprire, iar siguranța poate scădea în conversațiile lungi."))
    for i, (t, x) in enumerate(items):
        lines = wrap(d, x, fr, tw)
        h = 36 + 44 + len(lines) * 38 + 26
        d.rounded_rectangle((MX, y, W - MX, y + h), 24, fill=CARD if i == 3 else CARD2)
        d.rounded_rectangle((MX, y, MX + 12, y + h), 6, fill=ACC)
        d.text((MX + 44, y + 30), t, font=fb, fill=ACC_TXT)
        yy = y + 78
        for l in lines:
            d.text((MX + 44, yy), l, font=fr, fill=TXT); yy += 38
        y += h + 20
    source(d, "Surse: Dvir, Moore & Kelly (2026), JAACAP, 65(12), 1439–1442; Moore, Kelly & Dvir (2026), The Conversation.")
    img.save(f"{OUT}/li2.jpg", quality=94)


def li3():
    img, d, y = base(3, "RECOMANDĂRI PRACTICE", ["Ce recomandă autorii"], total=4)
    y += 40
    fr = F(INR, 31); fn = lora(46, 700)
    tw = W - 2 * MX - 100
    items = ("Întrebați de rutină despre folosirea chatboturilor.",
             "Discutați deschis atât beneficiile, cât și riscurile.",
             "Explicați diferența dintre un chatbot și o intervenție bazată pe dovezi.",
             "Recunoașteți semnalele care cer implicarea unui profesionist.",
             "Stabiliți un plan de siguranță și strategii alternative de reglare emoțională.",
             "Implicați părinții când e potrivit și oferiți resurse pentru situații de criză.")
    for i, it in enumerate(items, 1):
        lines = wrap(d, it, fr, tw)
        d.text((MX + 20, y + 22), str(i), font=fn, fill=ACC, anchor="mm")
        yy = y
        for l in lines:
            d.text((MX + 80, yy), l, font=fr, fill=TXT); yy += 42
        y = yy + 32
        if i < len(items):
            d.line((MX + 80, y - 14, W - MX, y - 14), fill="#E6E0DB", width=2)
            y += 20
    source(d, "Surse: Dvir, Moore & Kelly (2026), JAACAP; Kelly, Logan, Moore & Dvir (2026), Tips for Clinicians, UMass Chan Medical School.")
    img.save(f"{OUT}/li3.jpg", quality=94)


def li4():
    img, d, y = base(4, "ÎN CONSULTAȚIE", ["Cum formulăm întrebarea"], total=4)
    fs, fq = F(INS, 27), F(INS, 31)
    tw = W - 2 * MX - 90
    y += 24
    d.text((MX, y), "În loc de:", font=fs, fill=GREY); y += 46
    y = quote_card(d, y, "„Vorbești cu chatboturi?”", fq, CARD2, GREY, tw, strike=True) + 34
    d.text((MX, y), "Întrebări deschise:", font=fs, fill=ACC_TXT); y += 46
    for q in ("„Când folosești ChatGPT, despre ce vorbești?”",
              "„Ți s-a părut ceva ciudat, neplăcut sau surprinzător?”",
              "„Cum îl folosești când ești supărat sau copleșit?”"):
        y = quote_card(d, y, q, fq, CARD, TXT, tw, bar=ACC) + 18
    y += 20
    fr = F(INR, 21)
    for ref in ("Dvir, Y., Moore, P. S., & Kelly, M. M. (2026). AI chatbots and youth mental health: Practical recommendations for clinicians. Journal of the American Academy of Child and Adolescent Psychiatry, 65(12), 1439–1442. https://doi.org/10.1016/j.jaac.2025.12.005",
                "Moore, P. S., Kelly, M., & Dvir, Y. (2026). Teens are turning to AI chatbots for emotional support – here’s how to keep kids safe. The Conversation."):
        for l in wrap(d, ref, fr, 720):
            d.text((MX, y), l, font=fr, fill=GREY); y += 29
        y += 10
    img.save(f"{OUT}/li4.jpg", quality=94)


li4()
