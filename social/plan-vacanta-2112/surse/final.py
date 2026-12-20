from PIL import Image, ImageDraw
from cover import lora, inter, logo, W, H, PILL, TITLE, TXT, ACC
m=80
im=Image.open('foto/5-masa-seara.jpg').convert('RGB').resize((W,H),Image.LANCZOS).convert('RGBA')
v=Image.new('RGBA',(W,H),(0,0,0,0));vd=ImageDraw.Draw(v)
for y in range(720): vd.line([(0,y),(W,y)],fill=(252,250,247,int(110*min(1,(720-y)/250))))
vd.rectangle([0,H-120,W,H],fill=(252,250,247,230))
im=Image.alpha_composite(im,v);d=ImageDraw.Draw(im)
d.rectangle([0,0,W,14],fill=(170,194,33))
lw=150;lg=logo.resize((lw,int(logo.height*lw/logo.width)),Image.LANCZOS);im.alpha_composite(lg,(W-m-lw,34))
f=inter(24,'SemiBold');lab='ȘI NOI';tw=d.textlength(lab,font=f)
d.rounded_rectangle([m,56,m+tw+36,102],radius=23,fill=PILL);d.text((m+18,65),lab,font=f,fill='white')
y=184
for l in ['Planul e pentru','toată familia.']: d.text((m,y),l,font=lora(68),fill=TITLE);y+=82
y+=8
for l in ['La masă nu stă niciun telefon,','nici al copilului, nici al nostru.']: d.text((m,y),l,font=inter(32),fill=TXT);y+=44
by=y+26;bh=230
d.rounded_rectangle([m,by,W-m,by+bh],radius=22,fill=(221,239,242))
d.text((m+32,by+24),'Voi cu ce începeți? Scrieți litera în comentarii.',font=inter(27,'Bold'),fill=(21,94,107))
yy=by+76
for L,t in [('A','telefoanele departe de masă'),('B','telefoanele dorm afară din dormitor'),('C','lista de pe frigider')]:
    d.ellipse([m+32,yy,m+72,yy+40],fill=ACC);d.text((m+52,yy+20),L,font=inter(24,'Bold'),fill='white',anchor='mm')
    d.text((m+90,yy+3),t,font=inter(28),fill=TXT);yy+=48
print('box bottom',by+bh)
d.text((m,H-104),'Salvează postarea · Trimite-o celuilalt părinte',font=inter(26,'SemiBold'),fill=PILL)
d.text((m,H-58),'Surse: AAP (2026), policy statement; AAP, Family Media Plan, HealthyChildren.org.   Postare realizată cu ajutorul AI.',font=inter(17),fill=(111,97,90))
im.convert('RGB').save('../instagram/5.jpg',quality=95);im.convert('RGB').save('../facebook/5.jpg',quality=95)
