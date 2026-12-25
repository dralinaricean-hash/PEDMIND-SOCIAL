from common import *
from PIL import ImageOps
im=Image.new('RGBA',(W,H),CREAM+(255,))
# fotografia reala a echipei, doar decupata strans
src=ImageOps.exif_transpose(Image.open('/mnt/user-data/uploads/c999b0dd-image.jpg')).convert('RGB')
k=src.width/1080
ph=src.crop(tuple(int(v*k) for v in (0,474,1080,1116)))
ph=ph.resize((W,round(ph.height*W/ph.width)),Image.LANCZOS); PY=408
im.paste(ph,(0,PY)); PB=PY+ph.height
d=ImageDraw.Draw(im); m=130
d.rectangle([0,0,W,14],fill=GREEN)
lw=210; lg=logo.resize((lw,int(logo.height*lw/logo.width)),Image.LANCZOS)
im.alpha_composite(lg,(W-m-lw,116))
f=lora(122)
d.text((m,72),'Crăciun',font=f,fill=TXT)
d.text((m,204),'fericit!',font=f,fill=GTXT)
d.rectangle([0,PY-8,W,PY],fill=GREEN); d.rectangle([0,PB,W,PB+8],fill=GREEN)
f=inter(40,'Medium'); y=PB+66
for t in ('Vă dorim sărbători pline de bucurie,','alături de cei dragi.'):
    d.text((W/2,y),t,font=f,fill=TXT,anchor='ma'); y+=56
d.text((W/2,y+28),'Echipa PedMind Care',font=inter(37,'SemiBold'),fill=GTXT,anchor='ma')
im.convert('RGB').save('../craciun-2512.jpg',quality=95)
