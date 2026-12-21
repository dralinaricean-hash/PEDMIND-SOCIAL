from common import *
base=fit('foto/1-frigider.jpg',anchor_y=0.0)
def make(m,ig,name):
    im=veil(base,390,140)
    d=chrome(im,m)
    f=inter(24,'SemiBold');lab='SĂRBĂTORI · PĂRINȚI';tw0=d.textlength(lab,font=f)
    d.rounded_rectangle([m,170,m+tw0+36,216],radius=23,fill=GREEN); d.text((m+18,179),lab,font=f,fill=TXT)
    ft=lora(80); y=236
    d.text((m,y),'5 fraze de pus',font=ft,fill=TXT); y+=96
    d.text((m,y),'pe frigider',font=ft,fill=GTXT); y+=108
    d.text((m,y),'înainte să vină musafirii.',font=inter(34,'Regular'),fill=TXT)
    fn=inter(24,'SemiBold'); ft=inter(21,'Regular'); sz=62
    lgh=int(logo.height*150/logo.width); cy=34+lgh//2
    im.alpha_composite(ana_avatar(sz),(m-6,cy-(sz+12)//2))
    tx=m-6+sz+12+16
    d.text((tx,cy-32),'Psih. Ana Constantinescu',font=fn,fill=TXT)
    d.text((tx,cy+2),'Psihologie clinică',font=ft,fill=GREY)
    if ig: swipe(im,m)
    im.convert('RGB').save(name,quality=92)
make(130,False,'../facebook/1.jpg'); make(80,True,'../instagram/1.jpg')
