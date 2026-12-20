from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350
src=Image.open('/mnt/user-data/uploads/dbff2ebf-image.jpg').convert('RGB').resize((W,H),Image.LANCZOS)
logo=Image.open('logo.png').convert('RGBA')
def lora(sz,w=600):
    f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf',sz)
    try: f.set_variation_by_axes([w])
    except Exception as e: print(e)
    return f
inter=lambda sz,s='Medium': ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{s}.otf',sz)
def wrap(d,t,f,maxw):
    out=[];line=''
    for w in t.split():
        c=(line+' '+w).strip()
        if d.textlength(c,font=f)<=maxw: line=c
        else: out.append(line);line=w
    out.append(line);return out
def make(m,ig,name):
    im=src.copy()
    # soft cream veil on top
    veil=Image.new('RGBA',(W,H),(0,0,0,0));vd=ImageDraw.Draw(veil)
    for y in range(480):
        a=165 if y<330 else int(165*(1-(y-330)/150)**1.6)
        vd.line([(0,y),(W,y)],fill=(252,250,247,a))
    im=Image.alpha_composite(im.convert('RGBA'),veil)
    d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,14],fill=(170,194,33))
    lw=150;lg=logo.resize((lw,int(logo.height*lw/logo.width)),Image.LANCZOS)
    im.alpha_composite(lg,(W-m-lw,34))
    # label pill
    f=inter(24,'SemiBold');t='SĂRBĂTORI · EMOȚII'
    tw=d.textlength(t,font=f);y=56
    d.rounded_rectangle([m,y,m+tw+36,y+46],radius=23,fill=(93,82,184))
    d.text((m+18,y+9),t,font=f,fill='white')
    y=184
    ft=lora(76)
    for l in wrap(d,'Copilul nu e o vitrină.',ft,W-2*m):
        d.text((m,y),l,font=ft,fill=(45,37,110));y+=92
    y+=10
    fs=inter(32,'Regular')
    for l in ['Poezia, pupatul rudelor, poza pentru Facebook.','Când îl lași să aleagă.']:
        d.text((m,y),l,font=fs,fill=(58,48,43));y+=44
    if ig:
        fg=inter(26,'SemiBold');g='Glisează →'
        gw=d.textlength(g,font=fg)
        d.rounded_rectangle([W-m-gw-36,H-90,W-m,H-40],radius=25,fill=(252,250,247))
        d.text((W-m-gw-18,H-80),g,font=fg,fill=(93,82,184))
    print(name,'text bottom',y)
    im.convert('RGB').save(name,quality=92)
if __name__=="__main__":
  make(130,False,'out/facebook-1.jpg')
  make(80,True,'out/instagram-1.jpg')
