from page import header
from common import *
im=veil(fit('foto/5-cartonas.jpg',0.0),150,90,a0=200); m=80
d=chrome(im,m); header(im,d,m)
cx0,cx1=219,860
x=cx0+46; y=400
d.text((x,y),'DE PUS PE FRIGIDER',font=inter(21,'SemiBold'),fill=GTXT); y+=52
fn=lora(36,700); fp=lora(33,600)
items=[('1','Calmul meu este cel pe care\nîl împrumută.'),('2','Laudă ce a făcut,\nnu cât de cuminte e.'),
 ('3','O singură instrucțiune,\nspusă de aproape.'),('4','Ignoră scâncetul,\nnu copilul.'),('5','Regula de ieri e\nși regula de azi.')]
for n,t in items:
    d.text((x,y-3),n,font=fn,fill=GTXT)
    for l in t.split('\n'): d.text((x+44,y),l,font=fp,fill=TXT); y+=42
    y+=26
print('card text bottom',y)
d.line([(x,1056),(cx1-46,1056)],fill=(227,220,214),width=2)
d.text((x,1076),'Fă o poză și pune-o pe frigider.',font=inter(24,'SemiBold'),fill=GTXT)
d.text((x,1110),'Sau trimite-o celui care stă cu tine la masă.',font=inter(21,'Regular'),fill=GREY)
im.convert('RGB').save('../facebook/5.jpg',quality=92)
