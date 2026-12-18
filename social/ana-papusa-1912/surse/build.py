from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys
W,H=1080,1350
LORA="/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"; INTER="/usr/share/fonts/opentype/inter/"
TXT=(0x3A,0x30,0x2B); GREEN=(0xAA,0xC2,0x21); GREY=(0x6F,0x61,0x5A); CREAM=(0xFC,0xFA,0xF7)
def lora(s,wt="SemiBold"):
    f=ImageFont.truetype(LORA,s); f.set_variation_by_name(wt); return f
def inter(s,st="Regular"): return ImageFont.truetype(INTER+f"Inter-{st}.otf",s)
LOGO=Image.open("logo.png").convert("RGBA")
exec(open("sig.py").read())
U="/mnt/user-data/uploads/"; N=5
def base(src,seam=None,veil=380):
    im=Image.open(src).convert("RGB").resize((W,H),Image.LANCZOS)
    if seam:
        y=int(seam*H/1402); b=60
        reg=im.crop((0,y-b,W,y+b)).filter(ImageFilter.GaussianBlur(18))
        m=Image.new("L",(W,2*b)); md=ImageDraw.Draw(m)
        for i in range(2*b): md.line([(0,i),(W,i)],fill=int(255*(1-abs(i-b)/b)))
        im.paste(reg,(0,y-b),m)
    if veil:
        m=Image.new("L",(W,veil)); md=ImageDraw.Draw(m)
        for i in range(veil): md.line([(0,i),(W,i)],fill=int(110*(1-i/veil)**1.5))
        im.paste(Image.new("RGB",(W,veil),CREAM),(0,0),m)
    return im
def chrome(im,page):
    d=ImageDraw.Draw(im); d.rectangle([0,0,W,14],fill=GREEN)
    lw=150; lh=round(LOGO.height*lw/LOGO.width); lg=LOGO.resize((lw,lh),Image.LANCZOS)
    im.paste(lg,(W-40-lw,34),lg)                       # logo top-right, no card
    if page: d.text((80,34),f"{page}/{N}",font=inter(24,"Medium"),fill=GREY)
def lines(d,ls,f,y,gap,x=None,color=TXT,cx=W/2):
    for ln in ls:
        if ln=="": y+=gap//2; continue
        w=d.textlength(ln,font=f); d.text((cx-w/2 if x is None else x,y),ln,font=f,fill=color); y+=gap
    return y
def s1(im,d): lines(d,["Ana avea 5 ani","și își dorea o păpușă balerină."],lora(62),100,80)
def s2(im,d): lines(d,["A cerut-o o dată. Apoi încă o dată.","A plâns luni la rând.","","Nimeni n-a venit să o întrebe","de ce își dorea atât de mult."],inter(38),80,54,cx=W/2-40)
def s3(im,d): lines(d,["Cu timpul, Ana","a încetat să mai plângă.","","Nu pentru că dorința","trecuse, ci pentru că","învățase că nu are","rost să ceară."],inter(38),210,54,x=560)
def s4(im,d):
    y=lines(d,["Ana nu avea nevoie neapărat de păpușă.","Avea nevoie ca cineva să se aplece","spre ea și să-i spună:"],inter(38),100,54,cx=470)
    lines(d,["„Văd cât de mult îți dorești asta.”"],lora(48),y+14,64,cx=470)
    lines(d,["Nu orice dorință trebuie împlinită,","dar orice dorință merită","să fie auzită."],inter(36,"Italic"),H-200,50,x=80)
SRC5="/mnt/user-data/uploads/320e7d03-image.png"
BOX=[(47,242,185,366),(576,806,178,347),(37,254,595,797),(589,777,549,841),(38,251,1019,1205),(573,756,983,1230)]
ITEMS=[("Siguranță","Un adult stabil, care nu dispare."),("Să fie văzut","Iubit așa cum e, nu doar când e cuminte."),
 ("Voie să simtă și să ceară","Fără să fie certat, ridiculizat sau ignorat."),("Joacă","Timp de dans, de prostii, de bucurie."),
 ("Autonomie","Să încerce singur și să fie încurajat."),("Limite blânde","Un „nu” spus calm, fără rușine și fără frică.")]
def s5(im,d):
    src=Image.open(SRC5).convert("RGB")
    y=lines(d,["De ce are nevoie","un copil de 5 ani?"],lora(64),90,80)+40
    for (x0,x1,y0,y1),(t,s) in zip(BOX,ITEMS):
        c=src.crop((x0-6,y0-6,x1+6,y1+6)); c.thumbnail((110,110),Image.LANCZOS)
        im.paste(c,(80+(110-c.width)//2,y+(110-c.height)//2))
        d.text((226,y+14),t,font=lora(38),fill=TXT); d.text((226,y+64),s,font=inter(31),fill=GREY); y+=148
    signature(im,0,H-40,lora,inter,TXT,GREY,d_circ=100,n=30,t=21,lines2=False,left=40)
SL=[("Slide 1 - Vitrina",lambda:base(U+"e8317f8f-image.png"),s1),
    ("Slide 2 - Nevazuta",lambda:base(U+"6ff2a78a-image.png",seam=375),s2),
    ("Slide 3 - A incetat sa ceara",lambda:base(U+"21adb32d-image.png",veil=0),s3),
    ("Slide 4 - Te vad",None,s4),
    ("Slide 5 - Nevoile",lambda:Image.new("RGB",(W,H),(253,246,233)),s5)]
def base4():
    im=base(U+"09f79309-image.png")
    g=Image.new("L",(W,300)); gd=ImageDraw.Draw(g)
    for i in range(300): gd.line([(0,i),(W,i)],fill=int(235*min(1,i/200)**1.4))
    im.paste(Image.new("RGB",(W,300),(250,238,215)),(0,H-300),g); return im
for i,(name,mk,fn) in enumerate(SL,1):
    mk=mk or base4
    im=mk(); chrome(im,i); fn(im,ImageDraw.Draw(im)); im.save(f"slides/{name}.png")
    bg=mk(); chrome(bg,None); bg.save(f"reel/bg{i}.png")
    fu=mk(); chrome(fu,None); fn(fu,ImageDraw.Draw(fu)); fu.save(f"reel/full{i}.png")
print("ok")
