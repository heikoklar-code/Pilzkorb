#!/usr/bin/env python3
"""Bauplan Krauthobel mit schräger Klinge, Führungsleisten und Kohlhalter."""
from bauplan import *
# x = Länge (der Kohl läuft in Richtung +x), y = Breite, z = Höhe (Oberseite Brett = 0)
S=(-1,1); T=math.tan(math.radians(20))
def pa(x0,x1,y0,y1,z0,z1,kind,step):   # um 20° schräges Viereck
    add(step,prism('z',[(x0+T*y0,y0),(x1+T*y0,y0),(x1+T*y1,y1),(x0+T*y1,y1)],z0,z1),kind)
add(1,box(0,700,-110,110,-27,0))
pa(335,365,-80,80,0,.4,'loch',2)
pa(357,407,-103,103,.4,2,'metall',3)
for s in S:
    y0,y1=sorted((s*90,s*110))
    add(4,prism('z',[(0,y0),(357+T*y0,y0),(357+T*y1,y1),(0,y1)],.4,30),'holz2')
    add(4,prism('z',[(407+T*y0,y0),(700,y0),(700,y1),(407+T*y1,y1)],.4,30),'holz2')
    pa(357,407,y0,y1,2,30,'holz2',4)
    add(5,box(80,300,*sorted((s*70,s*88)),5,95))
    add(6,box(80,300,*sorted((s*88,s*108)),30,45),'holz2')
for x0 in (80,282): add(5,box(x0,x0+18,-70,70,5,95),'dunkel')
add(7,box(99,281,-69,69,105,132),'holz2')
add(7,rund('z',190,0,18,132,192,16),'dunkel')
P3=[((385+T*y,y,2),(0,0,1)) for y in (-60,0,60)]
P4=[((x,s*100,30),(0,0,1)) for s in S for x in (40,220,520,660)]
P5=[((x,s*88,z),(0,s,0)) for s in S for x in (89,291) for z in (20,75)]
P6=[((x,s*108,38),(0,s,0)) for s in S for x in (120,260)]
P7=[((x,0,105),(0,0,-1)) for x in (182,198)]
def oben():
    g=Svg(700,330,.82,62,165)
    g.rect(0,-110,700,110)
    g.poly([(335+T*-80,-80),(365+T*-80,-80),(365+T*80,80),(335+T*80,80)],fill='#4a2f16')
    g.poly([(357+T*-103,-103),(407+T*-103,-103),(407+T*103,103),(357+T*103,103)],fill='#b9bdc2')
    for y in (-60,0,60): g.circ(385+T*y,y,4,'#444')
    for s in S:
        g.rect(0,min(s*90,s*110),700,max(s*90,s*110),fill='#d9b77f')
        for x in (40,220,520,660): g.circ(x,s*100,4,'#444')
    g.mass((0,110),(700,110),18,'700'); g.mass((0,-110),(0,110),22,'220'); g.mass((0,-90),(0,90),-34,'180 zwischen den Leisten')
    g.mass((0,-110),(40,-110),-12,'40'); g.mass((0,-110),(220,-110),-34,'220'); g.mass((0,-110),(520,-110),-56,'520'); g.mass((0,-110),(660,-110),-78,'660')
    g.text(560,0,'Kohl läuft so →','middle',13)
    return g.out()
def schlitz():
    g=Svg(700,480,2.0,-450,240)
    g.rect(270,-110,430,110)
    pts=[(335+T*-80,-80),(365+T*-80,-80),(365+T*80,80),(335+T*80,80)]
    g.poly(pts,fill='#fff',dash=True)
    for x,y in pts: g.circ(x+(5 if x<365+T*y-1 else -5),y+(5 if y<0 else -5),4,'#4a2f16')
    g.mass((270,-80),(270,80),22,'160'); g.mass((335+T*80,80),(365+T*80,80),12,'30'); g.mass((270,0),(350,0),0,'Mitte 350 vom Ende')
    g.text(405,-95,'20° schräg: auf 160 Breite 58 versetzt','middle',11)
    return g.out()
def schnitt():
    g=Svg(700,260,7,-2100,120)
    g.rect(310,-12,335,0,fill='#e4c795'); g.rect(365,-12,420,0,fill='#e4c795')
    g.poly([(357,2),(359,0),(407,0),(407,2)],fill='#8a9096')
    g.text(338,5,'Kohl läuft →','middle',13); g.text(382,6,'Klinge 2 dick, Schräge (Fase) unten','middle',12)
    g.text(350,-8,'Scheibe fällt durch','middle',12); g.mass((357,0),(357,2),24,'2')
    return g.out()
def leiste():
    g=Svg(700,200,.82,62,110)
    g.rect(0,0,700,30,fill='#d9b77f'); x=357+T*100
    g.rect(x,0,x+53,2.5,fill='#fff'); g.mass((0,0),(x,0),-22,f'{round(x)} (andere Leiste: {round(357-T*100)})'); g.mass((x,30),(x+53,30),14,'53')
    g.text(560,45,'Kerbe 2 tief, schräg mit 20°','middle',12)
    return g.out()
def halter():
    g=Svg(700,420,1.3,200,300)
    g.rect(-108,30,-88,45,fill='#d9b77f'); g.rect(88,30,108,45,fill='#d9b77f')
    g.rect(-88,5,-70,95); g.rect(70,5,88,95); g.rect(-70,5,70,95,fill='#c79c6c')
    for s in S: g.rect(min(s*90,s*110),0,max(s*90,s*110),30,fill='#b4875a')
    g.rect(-110,-27,110,0,fill='#e4c795'); g.rect(-69,105,69,132,fill='#d9b77f'); g.rect(-18,132,18,192,fill='#a07a54')
    g.mass((-88,5),(88,5),-66,'176 außen'); g.mass((-70,70),(70,70),0,'140 innen'); g.mass((88,5),(88,95),-50,'90'); g.mass((-110,0),(-110,30),26,'30'); g.mass((-110,-27),(-110,0),26,'27')
    g.text(150,8,'5 Luft über dem Brett','start',11)
    g.text(0,220,'oben: Stempel mit Knauf','middle',11)
    return g.out()
baue(dict(
 titel='Krauthobel',
 einleitung='Ein Hobelbrett aus Buche mit schräger Klinge, zwei Führungsleisten und einem Halter, der den Kohl führt. 70 × 22 cm. Alle Maße in Millimetern.',
 hinweise=['Gebaut für eine gekaufte Hobelklinge 220 × 50 × 2 mm mit 3 gesenkten Löchern (Krauthobelmesser). Hat deine andere Maße, zuerst den Schlitz und die Lochpunkte daran anpassen.',
  'Die Klinge ist sehr scharf. Beim Bauen die Schneide mit Klebeband abdecken. Gehobelt wird immer mit dem Halter, auch beim letzten Rest.',
  'Hartholz (Buche), kein Lack, keine Spanplatte.'],
 titelbild=dict(az=-30,el=30),
 holz=[['Hobelbrett','1','700 × 220 × 27','Buche-Leimholz'],['Führungsleisten','2','700, Querschnitt 20 × 30','Buche'],['Halter lang','2','220 × 90 × 18','Buche-Leimholz 18'],['Halter kurz','2','140 × 90 × 18','ebenso'],['Laufleisten','2','220, Querschnitt 20 × 15','Buche'],['Stempel','1','182 × 138 × 27','Buche-Leimholz 27'],['Knauf','1','Rundholz 36, 60 lang','Buche'],['Klinge','1','220 × 50 × 2','Krauthobelmesser']],
 schrauben=[['3 × 20','3','5','Klinge (passend zu ihren Löchern)'],['4 × 50','10','14','Führungsleisten, Knauf'],['4 × 45','8','10','Halter'],['4 × 30','4','6','Laufleisten']],
 ausserdem='Schleifpapier 80, 120, 180 · lebensmittelechtes Öl (Leinöl) · Klebeband.',
 werkzeug='Zollstock, Bleistift, Anschlagwinkel, Schmiege oder Geodreieck (20°) · Fuchsschwanz und Laubsäge oder Stichsäge · Stechbeitel und Holzhammer · Akkuschrauber · Holzbohrer 2, 3, 4, 10 mm · Senker · 2 Schraubzwingen · Raspel',
 handgriffe=['Anreißen','Sägen','Einen Schlitz aussägen','Mit dem Stechbeitel arbeiten','Vorbohren und ansenken','Schrauben','Schleifen'],
 eigene={'Einen Schlitz aussägen':'In jede Ecke des angezeichneten Schlitzes innen ein Loch mit 10 mm bohren. Das Sägeblatt der Laubsäge durch ein Loch fädeln (oder die Stichsäge dort ansetzen) und Linie für Linie aussägen. Die Kanten mit Raspel und Schleifpapier glätten. Unten die Kante zur Auslaufseite hin abschrägen, damit nichts hängen bleibt.',
  'Mit dem Stechbeitel arbeiten':'Das Holz fest einspannen. Zuerst die beiden Ränder der Kerbe 2 mm tief einsägen oder einstechen. Dann den Beitel flach mit der Fase nach unten ansetzen und dünne Späne abheben, immer vom Körper weg, beide Hände hinter der Schneide.'},
 zeichnungen=[[('Brett von oben',oben(),'96%'),('Die Klinge im Schnitt (vergrößert)',schnitt(),'90%','Die Klinge liegt flach auf dem Brett und steht 8 mm über den Schlitz. So ist jede Scheibe 2 mm dick. Die Schräge an der Schneide zeigt nach unten.')],[('Halter und Stempel, quer geschnitten',halter(),'88%')]],
 zuschnitt=zuschnitt([brett('Hobelbrett (27 dick)',700,220,.75),brett('Führungsleiste, 2 Stück (20 × 30)',700,30,.75),brett('Halter lang, 2 Stück (18 dick)',220,90,1.0),brett('Halter kurz, 2 Stück',140,90,1.0),brett('Stempel (27 dick)',182,138,1.0)],['Laufleisten: 2 Stück 220 × 20 × 15','Knauf: Rundholz 36 mm, 60 lang']),
 schritte=[
  dict(titel='Zusägen und glatt schleifen',teile='Brett und Leisten.',blick=dict(el=36),text=[
   'Alle Teile zusägen. Die Oberseite des Hobelbretts sehr glatt schleifen (80, 120, 180): darauf gleitet der Kohl.',
   'Alle Kanten brechen.']),
  dict(titel='Den schrägen Schlitz aussägen',teile='Hobelbrett.',svg=schlitz(),breite='88%',text=[
   'In der Mitte (350 mm vom Ende) den Schlitz anzeichnen: 30 mm in Laufrichtung, 160 mm quer, um 20 Grad schräg. So schneidet die Klinge ziehend und leichter.',
   'Schlitz aussägen und glätten.']),
  dict(titel='Die Klinge festschrauben',teile='Klinge, 3 Schrauben 3 × 20.',schrauben=P3,blick=dict(el=45),text=[
   'Die Klinge so auflegen, dass ihre Schneide 8 mm über die Schlitzkante auf der Auslaufseite (rechts) in den Schlitz ragt, parallel zum Schlitz. Die Schräge zeigt nach unten.',
   'Löcher anzeichnen, mit 2 mm vorbohren und festschrauben. Die Schraubenköpfe müssen ganz versenkt sein.',
   'Schneide wieder abkleben.']),
  dict(titel='Kerben stechen und Leisten aufschrauben',teile='2 Leisten, 8 Schrauben 4 × 50.',svg=leiste(),text=[
   'Die Klinge ragt links und rechts unter die Leisten. Jede Leiste dort anhalten, die Klingenkanten auf der Unterseite anzeichnen und eine 2 mm tiefe Kerbe ausstechen (Zeichnung oben, 53 mm lang).',
   'Die Leisten außen bündig aufsetzen, sodass dazwischen 180 mm bleiben. Von oben je 4 Schrauben (40, 220, 520, 660 mm), vorbohren und versenken.',
   'Die Klinge darf sich nicht mehr bewegen.']),
  dict(titel='Den Halter bauen',teile='2 lange und 2 kurze Halterbretter, 8 Schrauben 4 × 45.',schrauben=P5,nur=(5,),blick=dict(el=36),text=[
   'Die kurzen Bretter zwischen die langen stellen, so entsteht ein Kasten ohne Boden: innen 140 breit.',
   'Je Ecke 2 Schrauben durch das lange Brett (20 und 75 mm hoch), mit 3 mm vorbohren. Rechtwinkligkeit prüfen.']),
  dict(titel='Laufleisten an den Halter',teile='2 Laufleisten, 4 Schrauben 4 × 30.',schrauben=P6,nur=(5,6),blick=dict(el=28),text=[
   'Außen an beide Seiten eine Laufleiste schrauben, Unterkante 25 mm über der Unterkante des Halters.',
   'Auf das Brett setzen: die Laufleisten liegen auf den Führungsleisten, der Halter schwebt 5 mm über Brett und Klinge und gleitet ohne zu haken.']),
  dict(titel='Stempel mit Knauf',teile='Stempel, Knauf, 2 Schrauben 4 × 50.',schrauben=P7,nur=(7,),blick=dict(el=-24),text=[
   'Den Knauf mittig auf den Stempel stellen und von unten mit 2 Schrauben 4 × 50 festschrauben (im Knauf 3 mm vorbohren). Köpfe tief versenken.',
   'Kanten rund schleifen. Der Stempel passt mit 1 mm Luft in den Halter.']),
  dict(titel='Ölen und hobeln',teile='Alles zusammen.',nur=(1,2,3,4,5,6,7),blick=dict(el=26),text=[
   'Brett, Leisten und Halter dünn mit Leinöl einreiben, einziehen lassen, Rest abwischen. Die Klinge aussparen. Ölige Lappen ausgebreitet trocknen (sie können sich sonst selbst entzünden).',
   'Den Hobel quer auf eine Schüssel legen. Klebeband abziehen. Kohlviertel in den Halter, Stempel darauf, mit leichtem Druck hin und her schieben. Nie mit der bloßen Hand bis zur Klinge.',
   'Danach feucht abwischen, sofort trocknen, nicht ins Wasser legen. Die Klinge dünn ölen und abgedeckt, außer Reichweite von Kindern, aufbewahren.'])],
))
