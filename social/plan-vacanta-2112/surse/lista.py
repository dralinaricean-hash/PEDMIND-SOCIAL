import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
im=cv2.imread('foto/4-frigider.jpg'); H,W=im.shape[:2]
boxes=[(512,1330,850,1480),(760,1800,818,1858),(532,1500,885,1620),(548,1680,795,1790),(580,1848,910,2010)]
mask=np.zeros((H,W),np.uint8)
for x0,y0,x1,y1 in boxes: cv2.rectangle(mask,(x0,y0),(x1,y1),255,-1)
cv2.circle(mask,(854,1718),62,0,-1)
out=cv2.inpaint(im,mask,15,cv2.INPAINT_TELEA)
# gentle blur inside mask + grain to match paper
bl=cv2.GaussianBlur(out,(0,0),6)
m3=(cv2.GaussianBlur(mask,(0,0),3)/255.0)[...,None]
out=(out*(1-m3)+bl*m3)
rng=np.random.default_rng(1); out=out+rng.normal(0,2.2,out.shape)*m3
out=np.clip(out,0,255).astype(np.uint8)
pil=Image.fromarray(cv2.cvtColor(out,cv2.COLOR_BGR2RGB))
# draw handwriting, per-char font fallback for ă
fl=ImageFont.truetype('ph-latin.ttf',100); fe=ImageFont.truetype('ph-latin-ext.ttf',100)
cols=[(50,110,200),(230,120,40),(200,60,140),(70,150,70),(220,170,30),(120,80,190)]
layer=Image.new('RGBA',pil.size,(0,0,0,0)); d=ImageDraw.Draw(layer)
lines=[('Om de zăpadă',(520,1345),82),('Citim',(560,1515),100),('Puzzle',(560,1690),92),('Sanieeee',(592,1868),96)]
k=0
for t,(x,y),sz in lines:
    fl=ImageFont.truetype('ph-latin.ttf',sz); fe=ImageFont.truetype('ph-latin-ext.ttf',sz)
    for ch in t:
        f=fe if ch in 'ăâîșțĂÂÎȘȚ' else fl
        c=cols[k%len(cols)]; k+=1
        d.text((x,y+((k*7)%9)-4),ch,font=f,fill=c+(215,))
        x+=d.textlength(ch,font=f)+2
    print(t,'ends at',x)
layer=layer.filter(ImageFilter.GaussianBlur(0.6))
pil=Image.alpha_composite(pil.convert('RGBA'),layer).convert('RGB')
pil.save('foto/4-frigider-text.jpg',quality=95)
pil.crop((300,1150,1150,2100)).save('/tmp/crop.jpg')
