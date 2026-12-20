from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350
PILL=(21,94,107);TITLE=(58,48,43);TXT=(58,48,43);ACC=(31,122,140)
logo=Image.open('logo.png').convert('RGBA')
def lora(s,w=600):
    f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf',s);f.set_variation_by_axes([w]);return f
def inter(s,st='Regular'): return ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{st}.otf',s)
def wrap(d,t,f,mw):
    o=[];c=''
    for w in t.split():
        s=(c+' '+w).strip()
        if d.textlength(s,font=f)<=mw:c=s
        else:o.append(c);c=w
    o.append(c);return o
def render(src,m,label,title,sub,out,ig=False,tsize=76,veil_end=620):
    im=Image.open(src).convert('RGB').resize((W,H),Image.LANCZOS).convert('RGBA')
    v=Image.new('RGBA',(W,H),(0,0,0,0));vd=ImageDraw.Draw(v)
    for y in range(veil_end):
        a=int(110*min(1,(veil_end-y)/300))
        vd.line([(0,y),(W,y)],fill=(252,250,247,a))
    im=Image.alpha_composite(im,v);d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,14],fill=(170,194,33))
    lw=150;lg=logo.resize((lw,int(logo.height*lw/logo.width)),Image.LANCZOS);im.alpha_composite(lg,(W-m-lw,34))
    f=inter(24,'SemiBold');tw=d.textlength(label,font=f)
    d.rounded_rectangle([m,56,m+tw+36,102],radius=23,fill=PILL);d.text((m+18,65),label,font=f,fill='white')
    y=184
    for l in (title if isinstance(title,list) else wrap(d,title,lora(tsize),W-2*m)): d.text((m,y),l,font=lora(tsize),fill=TITLE);y+=int(tsize*1.2)
    y+=8
    for l in (sub if isinstance(sub,list) else wrap(d,sub,inter(32),W-2*m)): d.text((m,y),l,font=inter(32),fill=TXT);y+=44
    if ig:
        fg=inter(26,'SemiBold');g='Glisează →';gw=d.textlength(g,font=fg)
        d.rounded_rectangle([W-m-gw-36,H-90,W-m,H-40],radius=25,fill=(252,250,247));d.text((W-m-gw-18,H-80),g,font=fg,fill=PILL)
    print(out,y);im.convert('RGB').save(out,quality=92)
if __name__=='__main__':
    for m,ig,o in [(130,False,'../facebook/1.jpg'),(80,True,'../instagram/1.jpg')]:
        render('foto/1-masa.jpg',m,'ECRANE · VACANȚA DE IARNĂ',['Planul de vacanță','pentru ecrane.'],['Trei hotărâri, luate împreună','în prima zi.'],o,ig)
