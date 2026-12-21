import sys
from common import *
def header(im,d,m):
    fn=inter(24,'SemiBold'); ft=inter(21,'Regular'); sz=62
    lgh=int(logo.height*150/logo.width); cy=34+lgh//2
    im.alpha_composite(ana_avatar(sz),(m-6,cy-(sz+12)//2))
    tx=m-6+sz+12+16
    d.text((tx,cy-32),'Psih. Ana Constantinescu',font=fn,fill=TXT)
    d.text((tx,cy+2),'Psihologie clinică',font=ft,fill=GREY)
def page(src,items,out,solid=560,fade=160,y0=200,m=80,a0=175):
    im=veil(fit(src,0.0),solid,fade,a0=a0)
    d=chrome(im,m); header(im,d,m)
    fnum=lora(64,700); ftt=lora(48,600); fb=inter(30,'Regular')
    y=y0; ind=70
    for n,title,body in items:
        d.text((m,y-6),n,font=fnum,fill=GTXT)
        for l in title.split('\n'): d.text((m+ind,y),l,font=ftt,fill=TXT); y+=60
        y+=8
        for l in [x for p in body.split('\n') for x in wrapw(d,p,fb,W-2*m-ind)]: d.text((m+ind,y),l,font=fb,fill=GREY); y+=42
        y+=36
    print(out,'text bottom',y)
    im.convert('RGB').save(out,quality=92)
if __name__=='__main__':
    page('foto/2-canapea.jpg',[
      ('1','„Calmul meu este cel pe care\nîl împrumută.”','Se liniștește lângă un adult liniștit.'),
      ('2','„Laudă ce a făcut,\nnu cât de cuminte e.”','„Ai dus singur farfuria la chiuvetă.”')],
      '../facebook/2.jpg')
