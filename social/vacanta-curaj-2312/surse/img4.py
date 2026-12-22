from common import *
m=80
im=veil(fit('foto/4-maini.png'),300,320);d=header(im,m)
y=196
d.text((m,y),'Spune-i ce ai văzut',font=inter(36,'SemiBold'),fill=PILL);y+=66
f=lora(66)
d.text((m,y),'„Ți-a fost frică',font=f,fill=TITLE);y+=82
d.text((m,y),'și tot ai vorbit cu ea.”',font=f,fill=ACC);y+=112
d.text((m,y),'Laudă încercarea, chiar dacă a fost scurtă.',font=inter(34),fill=TXT)
for p in('facebook','instagram'): im.convert('RGB').save(f'../{p}/4.jpg',quality=93)
