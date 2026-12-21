from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350
GREEN=(170,194,33); GTXT=(92,107,15); TXT=(58,48,43); GREY=(111,97,90); CREAM=(252,250,247)
logo=Image.open('logo.png').convert('RGBA')
def lora(sz,w=600):
    f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf',sz)
    f.set_variation_by_axes([w]); return f
inter=lambda sz,s='Medium': ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{s}.otf',sz)
def fit(path,anchor_y=0.0):
    im=Image.open(path).convert('RGB'); w,h=im.size
    if h/w>H/W:
        nh=int(w*H/W); top=int((h-nh)*anchor_y); im=im.crop((0,top,w,top+nh))
    else:
        nw=int(h*W/H); left=(w-nw)//2; im=im.crop((left,0,left+nw,h))
    return im.resize((W,H),Image.LANCZOS)
def veil(im,solid,fade,a0=165):
    v=Image.new('RGBA',(W,H),(0,0,0,0));vd=ImageDraw.Draw(v)
    for y in range(solid+fade):
        a=a0 if y<solid else int(a0*(1-(y-solid)/fade)**1.6)
        vd.line([(0,y),(W,y)],fill=CREAM+(a,))
    return Image.alpha_composite(im.convert('RGBA'),v)
def chrome(im,m,label=None,page=None):
    d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,14],fill=GREEN)
    lw=150;lg=logo.resize((lw,int(logo.height*lw/logo.width)),Image.LANCZOS)
    im.alpha_composite(lg,(W-m-lw,34))
    if label:
        f=inter(24,'SemiBold');tw=d.textlength(label,font=f);y=56
        d.rounded_rectangle([m,y,m+tw+36,y+46],radius=23,fill=GREEN)
        d.text((m+18,y+9),label,font=f,fill=TXT)
    return d
def ana_avatar(sz):
    src=Image.open('../../echipa-ana-0212/facebook/1.jpg').convert('RGB')
    cx,cy,r=545,300,250
    a=src.crop((cx-r,cy-r,cx+r,cy+r)).resize((sz,sz),Image.LANCZOS)
    out=Image.new('RGBA',(sz+12,sz+12),(0,0,0,0)); od=ImageDraw.Draw(out)
    od.ellipse([0,0,sz+11,sz+11],fill=GREEN)
    mask=Image.new('L',(sz,sz),0); ImageDraw.Draw(mask).ellipse([0,0,sz-1,sz-1],fill=255)
    out.paste(a,(6,6),mask); return out
def signature(im,x,ybottom,sz=112,card=True):
    d=ImageDraw.Draw(im)
    fn=inter(29,'SemiBold'); ft=inter(22,'Regular')
    lines=['psiholog, cu formare în psihologie clinică','și psihoterapie cognitiv-comportamentală']
    tw=max(d.textlength(l,font=ft) for l in lines)
    w=sz+12+24+tw+28; h=sz+12+28; y=ybottom-h
    if card:
        c=Image.new('RGBA',(W,H),(0,0,0,0))
        ImageDraw.Draw(c).rounded_rectangle([x,y,x+w,y+h],radius=24,fill=CREAM+(235,))
        im.alpha_composite(c); d=ImageDraw.Draw(im)
    av=ana_avatar(sz); im.alpha_composite(av,(x+14,y+14))
    tx=x+14+sz+12+22; ty=y+14+(sz+12)//2-52
    d.text((tx,ty),'Ana Constantinescu',font=fn,fill=TXT)
    d.text((tx,ty+42),lines[0],font=ft,fill=GREY); d.text((tx,ty+72),lines[1],font=ft,fill=GREY)
def swipe(im,m):
    d=ImageDraw.Draw(im); fg=inter(26,'SemiBold');g='Glisează →'; gw=d.textlength(g,font=fg)
    d.rounded_rectangle([W-m-gw-36,H-90,W-m,H-40],radius=25,fill=CREAM)
    d.text((W-m-gw-18,H-80),g,font=fg,fill=GTXT)
def wrapw(d,t,f,maxw):
    out=[];line=''
    for w in t.split():
        c=(line+' '+w).strip()
        if d.textlength(c,font=f)<=maxw: line=c
        else: out.append(line);line=w
    out.append(line);return out
def signature_box(im,x1,ybottom,sz=84,fs=20):
    d=ImageDraw.Draw(im); fn=inter(27,'SemiBold'); ft=inter(fs,'Regular')
    lines0=['psiholog, cu formare în','psihologie clinică și psihoterapie','cognitiv-comportamentală']
    tw=max(max(d.textlength(l,font=ft) for l in lines0),d.textlength('Ana Constantinescu',font=fn))
    x0=int(x1-(14+sz+12+18+tw+22))
    tx=x0+14+sz+12+18
    lines=['psiholog, cu formare în','psihologie clinică și psihoterapie','cognitiv-comportamentală']
    th=38+28*len(lines); h=max(sz+12,th)+28; y=ybottom-h
    c=Image.new('RGBA',(W,H),(0,0,0,0))
    ImageDraw.Draw(c).rounded_rectangle([x0,y,x1,ybottom],radius=24,fill=CREAM+(235,))
    im.alpha_composite(c); d=ImageDraw.Draw(im)
    im.alpha_composite(ana_avatar(sz),(x0+14,y+(h-sz-12)//2))
    ty=y+(h-th)//2
    d.text((tx,ty),'Ana Constantinescu',font=fn,fill=TXT); ty+=38
    for l in lines: d.text((tx,ty),l,font=ft,fill=GREY); ty+=28
