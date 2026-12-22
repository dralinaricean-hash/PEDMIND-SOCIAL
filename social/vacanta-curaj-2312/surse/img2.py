from common import *
m=80
im=veil(fit('foto/2-hol.png'),260,380);d=header(im,m)
f=lora(72);y=196
d.text((m,y),'Când vorbești tu',font=f,fill=TITLE);y+=86
d.text((m,y),'în locul lui',font=f,fill=ACC);y+=118
f=inter(34)
for t in ['Pe moment, se liniștește.','Data viitoare îi e la fel de greu.']:
    d.text((m,y),t,font=f,fill=TXT);y+=52
y+=10
d.text((m,y),'N-a apucat să vadă că poate.',font=inter(34,'SemiBold'),fill=PILL)
for p in('facebook','instagram'): im.convert('RGB').save(f'../{p}/2.jpg',quality=93)
