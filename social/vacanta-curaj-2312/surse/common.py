from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350
GREEN=(170,194,33);TXT=(58,48,43);GREY=(111,97,90);CREAM=(252,250,247)
TITLE=(45,37,110);ACC=(111,101,200);PILL=(93,82,184);BOX=(236,233,248)
logo=Image.open('logo.png').convert('RGBA')
def lora(s,w=600):
    f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf',s);f.set_variation_by_axes([w]);return f
def inter(s,st='Regular'): return ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{st}.otf',s)
def fit(p,ay=0.0):
    im=Image.open(p).convert('RGB');w,h=im.size
    if h/w>H/W: nh=int(w*H/W);t=int((h-nh)*ay);im=im.crop((0,t,w,t+nh))
    else: nw=int(h*W/H);l=(w-nw)//2;im=im.crop((l,0,l+nw,h))
    return im.resize((W,H),Image.LANCZOS)
def veil(im,solid,fade,a0=150):
    v=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(v)
    for y in range(solid+fade):
        t=max(0,(y-solid)/fade);a=int(a0*(1-t*t*(3-2*t)))
        d.line([(0,y),(W,y)],fill=CREAM+(a,))
    return Image.alpha_composite(im.convert('RGBA'),v)
def teodora(oh):
    s=Image.open('foto/teodora-receptie.png').convert('RGB').crop((390,470,1130,1395))
    ow=round(oh*s.width/s.height);p=s.resize((ow*3,oh*3),Image.LANCZOS)
    k=Image.new('L',p.size,0);ImageDraw.Draw(k).ellipse((0,0,p.width-1,p.height-1),fill=255)
    r=Image.new('RGBA',(p.width+24,p.height+24),(0,0,0,0));ImageDraw.Draw(r).ellipse((0,0,r.width-1,r.height-1),fill=GREEN)
    r.paste(p,(12,12),k);return r.resize((r.width//3,r.height//3),Image.LANCZOS)
def header(im,m):
    d=ImageDraw.Draw(im);d.rectangle([0,0,W,14],fill=GREEN)
    lh=int(logo.height*150/logo.width);im.alpha_composite(logo.resize((150,lh),Image.LANCZOS),(W-m-150,34))
    o=teodora(112);cy=34+lh//2;im.alpha_composite(o,(m,max(26,cy-o.height//2)))
    x=m+o.width+16
    d.text((x,cy-44),'Teodora Stoinel',font=inter(26,'SemiBold'),fill=TXT)
    d.text((x,cy-8),'Psihologie clinică',font=inter(21),fill=GREY)
    d.text((x,cy+20),'Psihoterapie cognitiv-comportamentală',font=inter(21),fill=GREY)
    return d
def pill(d,x,y,t):
    f=inter(24,'SemiBold');d.rounded_rectangle([x,y,x+d.textlength(t,font=f)+36,y+46],radius=23,fill=PILL)
    d.text((x+18,y+9),t,font=f,fill='white')
def swipe(d,m):
    f=inter(26,'SemiBold');g='Glisează →';w=d.textlength(g,font=f)
    d.rounded_rectangle([W-m-w-36,H-90,W-m,H-40],radius=25,fill=CREAM);d.text((W-m-w-18,H-80),g,font=f,fill=PILL)
