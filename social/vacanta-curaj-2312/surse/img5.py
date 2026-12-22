from common import *
import qrcode
m=80
im=veil(fit('foto/5-stele.png'),760,220);d=header(im,m)
pill(d,m,184,'GRUP TERAPEUTIC · COPII 8–12 ANI CU ANXIETATE')
y=246
d.text((m,y),'Echipa Curaj',font=lora(84),fill=TITLE);y+=130
fl=inter(30,'Bold');f=inter(30)
for k,ls in [('Când',['7 întâlniri, miercurea la 17:00','13 ianuarie – 24 februarie']),('Preț',['1.100 lei pentru tot programul']),('Primul pas',['o întâlnire cu psihologul (250 lei)']),('Pornește',['dacă se înscriu cel puțin 4 copii'])]:
    d.text((m,y),k,font=fl,fill=PILL)
    for l in ls: d.text((m+190,y),l,font=f,fill=TXT);y+=42
    y+=16
y+=12;bh=250
d.rounded_rectangle([m,y,W-m,y+bh],radius=24,fill=BOX,outline=ACC,width=3)
d.text((m+34,y+44),'Preînscriere',font=inter(32,'Bold'),fill=PILL)
d.text((m+34,y+86),'până pe 6 ianuarie',font=inter(32,'Bold'),fill=PILL)
d.text((m+34,y+150),'bit.ly/pedmind-echipa-curaj',font=lora(38,700),fill=TXT)
q=qrcode.QRCode(border=3,box_size=10,error_correction=qrcode.constants.ERROR_CORRECT_M);q.add_data('https://bit.ly/pedmind-echipa-curaj');q.make(fit=True)
qs=210;im.paste(q.make_image(fill_color='#3A302B',back_color='white').convert('RGB').resize((qs,qs),Image.LANCZOS),(W-m-20-qs,y+20))
print('box',y,y+bh)
for p in('facebook','instagram'): im.convert('RGB').save(f'../{p}/5.jpg',quality=94)
