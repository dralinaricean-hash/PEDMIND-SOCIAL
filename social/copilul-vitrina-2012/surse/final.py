"""Imaginea 5 · pentru bunici + Echipa Curaj + semnătura Teodorei · Copilul nu e o vitrină, 20 dec 2026."""
from PIL import Image, ImageDraw, ImageFont
import qrcode
W,H,m=1080,1350,80
GREEN="#AAC221";TXT="#3A302B";GREY="#6F615A"
TITLE="#2D256E";ACC="#6F65C8";PILL="#5D52B8";BOX="#ECE9F8"
def lora(s,w=600):
    f=ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf",s);f.set_variation_by_axes([w]);return f
def inter(s,st="Regular"): return ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{st}.otf",s)
img=Image.open("foto/5-bunici.png").convert("RGB").resize((W,H),Image.LANCZOS)
veil=Image.new("RGBA",(W,H),(0,0,0,0));vd=ImageDraw.Draw(veil)
vd.rectangle([0,H-250,W,H],fill=(252,250,247,225))
img=Image.alpha_composite(img.convert("RGBA"),veil).convert("RGB");d=ImageDraw.Draw(img)
d.rectangle([0,0,W,14],fill=GREEN)
logo=Image.open("logo.png").convert("RGBA");lw=150;logo=logo.resize((lw,int(logo.height*lw/logo.width)),Image.LANCZOS)
img.paste(logo,(W-m-lw,34),logo)
lab="PENTRU BUNICI";fl=inter(24,"SemiBold");tw=d.textlength(lab,font=fl)
d.rounded_rectangle([m,56,m+tw+36,102],radius=23,fill=PILL);d.text((m+18,65),lab,font=fl,fill="white")
y=180
for l in ["„Îl învățăm că are voie","să aleagă. Vă iubește","la fel.”"]:
    d.text((m,y),l,font=lora(60),fill=TITLE);y+=76
y+=10
d.text((m,y),"O frază scurtă, spusă dinainte, ajută mai mult",font=inter(29),fill=TXT);y+=40
d.text((m,y),"decât o explicație în fața copilului.",font=inter(29),fill=TXT);y+=40
def wrap(t,f,mw):
    o=[];c=""
    for w in t.split():
        s=(c+" "+w).strip()
        if d.textlength(s,font=f)<=mw:c=s
        else:o.append(c);c=w
    o.append(c);return o
by=y+34;qs=190;qx=W-m-34-qs;tx=m+34;mw=qx-30-tx;ft=inter(25)
body=wrap("Dacă frica îl oprește și în restul anului, Echipa Curaj e un grup în care copiii de 8–12 ani cu anxietate exersează pas cu pas să-i facă față. Miercurea la 17:00, din 13 ianuarie.",ft,mw)
bh=28+42+58+34*len(body)+30
d.rounded_rectangle([m,by,W-m,by+bh],radius=22,fill=BOX)
yy=by+28
d.text((tx,yy),"Preînscriere până în 6 ianuarie",font=inter(29,"Bold"),fill=PILL);yy+=42
d.text((tx,yy),"bit.ly/pedmind-echipa-curaj",font=lora(36,700),fill=TXT);yy+=58
for t in body:d.text((tx,yy),t,font=ft,fill=TXT);yy+=34
qr=qrcode.QRCode(border=2,box_size=10,error_correction=qrcode.constants.ERROR_CORRECT_M)
qr.add_data("https://bit.ly/pedmind-echipa-curaj");qr.make(fit=True)
q=qr.make_image(fill_color="#3A302B",back_color="white").convert("RGB").resize((qs,qs),Image.NEAREST)
qy=by+(bh-qs-44)//2
d.rounded_rectangle([qx-12,qy-12,qx+qs+12,qy+qs+48],radius=16,fill="white",outline=ACC,width=3)
img.paste(q,(qx,qy));d.text((qx+qs//2,qy+qs+22),"Scanează",font=inter(24,"SemiBold"),fill=PILL,anchor="mm")
print("box bottom",by+bh)
src=Image.open("foto/teodora-receptie.png").convert("RGB").crop((390,470,1130,1395))
oh=150;ow=round(oh*src.width/src.height);ph=src.resize((ow*3,oh*3),Image.LANCZOS)
mask=Image.new("L",ph.size,0);ImageDraw.Draw(mask).ellipse((0,0,ph.width-1,ph.height-1),fill=255)
ring=Image.new("RGBA",(ph.width+24,ph.height+24),(0,0,0,0));ImageDraw.Draw(ring).ellipse((0,0,ring.width-1,ring.height-1),fill=GREEN)
ring.paste(ph,(12,12),mask);ov=ring.resize((ring.width//3,ring.height//3),Image.LANCZOS)
sy=H-232;img.paste(ov,(m,sy),ov);tx=m+ov.width+22
d.text((tx,sy+10),"Teodora Stoinel",font=inter(30,"Bold"),fill=TXT)
d.text((tx,sy+50),"Psihologie clinică",font=inter(24),fill=GREY)
d.text((tx,sy+80),"Psihoterapie cognitiv-comportamentală",font=inter(24),fill=GREY)
d.text((tx,sy+122),"Salvează postarea · Trimite-o bunicilor",font=inter(24,"SemiBold"),fill=PILL)
d.text((m,H-52),"Surse: APA (2026), sharenting; dr. J. Levine, AAP (WBUR, 2026).   Postare realizată cu ajutorul AI.",font=inter(18),fill=GREY)
img.save("../instagram/5.jpg",quality=95);img.save("../facebook/5.jpg",quality=95)
