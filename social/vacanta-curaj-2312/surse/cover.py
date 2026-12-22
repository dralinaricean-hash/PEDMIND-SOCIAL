from common import *
def make(m,ig,out):
    im=veil(fit('foto/1-telefon.png'),260,370);d=header(im,m)
    pill(d,m,186,'ECHIPA CURAJ · COPII 8–12 ANI');y=254
    f=lora(84)
    d.text((m,y),'Vacanța, loc de',font=f,fill=TITLE);y+=98
    d.text((m,y),'exersat curajul',font=f,fill=ACC);y+=124
    d.text((m,y),'Trei pași mici, începând cu un telefon la bunica.',font=inter(32),fill=TXT)
    if ig: swipe(d,m)
    im.convert('RGB').save(out,quality=93)
make(130,False,'../facebook/1.jpg');make(80,True,'../instagram/1.jpg')
