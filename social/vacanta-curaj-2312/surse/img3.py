from common import *
m=80
im=veil(fit('foto/3-trepte.png'),500,300);d=header(im,m)
y=190
d.text((m,y),'Trei pași mici',font=lora(76),fill=TITLE);y+=124
for n,ls in [('1',['Spune doar „Bună, buni!”, cu tine alături.']),('2',['Îi povestește un lucru din ziua lui.']),('3',['O sună chiar el.'])]:
    d.text((m,y-16),n,font=lora(60,700),fill=ACC)
    for l in ls: d.text((m+64,y),l,font=inter(35),fill=TXT);y+=48
    y+=34
y+=8
for t in ['Rămâneți la un pas până îi vine mai ușor.','Dacă e prea greu, faceți-l mai mic.']:
    d.text((m,y),t,font=inter(31,'SemiBold'),fill=PILL);y+=44
print('bottom',y)
for n,x,yy in [('1',382,1224),('2',566,1192),('3',742,1156)]:
    d.text((x,yy),n,font=lora(64,700),fill=TITLE,anchor='mm')
for p in('facebook','instagram'): im.convert('RGB').save(f'../{p}/3.jpg',quality=93)
