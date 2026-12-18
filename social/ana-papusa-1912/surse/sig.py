from PIL import Image, ImageDraw, ImageFilter
def signature(im, x1, y1, lora, inter, TXT, GREY, d_circ=92, n=26, t=19, lines2=True, left=None):
    face=Image.open("dr.jpg").crop((540,225,880,565)).resize((d_circ*3,d_circ*3),Image.LANCZOS)
    m=Image.new("L",face.size); ImageDraw.Draw(m).ellipse([0,0,face.width-1,face.height-1],fill=255)
    face.putalpha(m); face=face.resize((d_circ,d_circ),Image.LANCZOS)
    tmp=ImageDraw.Draw(im); fn=lora(n); ft=inter(t)
    tl=["medic primar","psihiatrie pediatrică"] if lines2 else ["medic primar psihiatrie pediatrică"]
    tw=max([tmp.textlength("dr. Alina Rîcean",font=fn)]+[tmp.textlength(x,font=ft) for x in tl])
    pad=14; ring=5; cw=int(pad+d_circ+2*ring+14+tw+pad+4); ch=d_circ+2*ring+2*pad
    x0,y0=(x1-cw,y1-ch) if left is None else (left,y1-ch)
    x1=x0+cw
    sh=Image.new("L",im.size); ImageDraw.Draw(sh).rounded_rectangle([x0+3,y0+5,x1+3,y1+5],18,fill=60)
    im.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(8)))
    d=ImageDraw.Draw(im); d.rounded_rectangle([x0,y0,x1,y1],18,fill=(255,255,255))
    cx,cy=x0+pad,y0+pad
    d.ellipse([cx,cy,cx+d_circ+2*ring,cy+d_circ+2*ring],fill=(0xAA,0xC2,0x21))
    im.paste(face,(cx+ring,cy+ring),face)
    tx=cx+d_circ+2*ring+14; total=n+8+len(tl)*(t+6); ty=y0+(ch-total)//2-2
    d.text((tx,ty),"dr. Alina Rîcean",font=fn,fill=TXT); ty+=n+10
    for x in tl: d.text((tx,ty),x,font=ft,fill=GREY); ty+=t+6
    return x0
