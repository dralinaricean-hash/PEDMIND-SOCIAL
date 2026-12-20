import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from cover import lora, inter, wrap, logo, W, H
def page(src, label, title, body, out, blur_box=None):
    im=Image.open(src).convert('RGB').resize((W,H),Image.LANCZOS)
    if blur_box:
        reg=im.crop(blur_box).filter(ImageFilter.GaussianBlur(3)); im.paste(reg,blur_box[:2])
    im=im.convert('RGBA')
    veil=Image.new('RGBA',(W,H),(0,0,0,0));vd=ImageDraw.Draw(veil)
    for y in range(470):
        a=150 if y<340 else int(150*(1-(y-340)/130)**1.6)
        vd.line([(0,y),(W,y)],fill=(252,250,247,a))
    im=Image.alpha_composite(im,veil); d=ImageDraw.Draw(im); m=80
    d.rectangle([0,0,W,14],fill=(170,194,33))
    lw=150;lg=logo.resize((lw,int(logo.height*lw/logo.width)),Image.LANCZOS)
    im.alpha_composite(lg,(W-m-lw,34))
    f=inter(24,'SemiBold');tw=d.textlength(label,font=f);y=56
    d.rounded_rectangle([m,y,m+tw+36,y+46],radius=23,fill=(93,82,184))
    d.text((m+18,y+9),label,font=f,fill='white')
    y=184;ft=lora(68)
    for l in wrap(d,title,ft,W-2*m): d.text((m,y),l,font=ft,fill=(45,37,110));y+=82
    y+=8;fs=inter(32,'Regular')
    for l in wrap(d,body,fs,W-2*m): d.text((m,y),l,font=fs,fill=(58,48,43));y+=44
    print(out,'bottom',y)
    im.convert('RGB').save(out,quality=92)
if __name__=='__main__':
    page('/mnt/user-data/uploads/c0d89835-image.jpg','1 · POEZIA','O spune dacă vrea.',
     'Îl întrebi înainte să vină musafirii, nu în fața lor. Dacă spune nu, o poate spune doar pentru voi sau deloc.',
     'out/2.jpg')
