#!/usr/bin/env python3
"""Bauplan Kellerregal für Vorräte."""
from bauplan import *
# x = Breite, y = Tiefe (vorn = 0), z = Höhe
S=(-1,1); U=(80,512,944,1376)
for s in S:
    add(2,box(*sorted((s*376,s*400)),0,300,0,1400))
    for u in U: add(2,box(*sorted((s*356,s*376)),10,290,u-40,u),'dunkel')
for u in U: add(3,box(-376,376,0,300,u,u+24),'holz2')
add(4,prism('y',[(-400,0),(-331,0),(400,1400),(331,1400)],300,320),'keil')
for s in S:
    add(5,box(s*300-15,s*300+15,230,300,1400,1403),'metall'); add(5,box(s*300-15,s*300+15,297,300,1403,1460),'metall')
rng=np.random.default_rng(5)
for u in U[:-1]:
    x=-330
    while x<300:
        r=rng.uniform(42,62); h=rng.uniform(150,240)
        if x+2*r>340: break
        add(6,rund('z',x+r,150,r,u+24,u+24+h),'glas'); add(6,rund('z',x+r,150,r*.9,u+24+h,u+24+h+18),'metall'); x+=2*r+14
def bx(z): return -365.5+731*z/1400
P2=[((s*356,y,u-20),(-s,0,0)) for s in S for u in U for y in (40,150,260)]
P3=[((s*400,y,u+12),(s,0,0)) for s in S for u in U for y in (75,225)]
P4=[((x,320,z),(0,1,0)) for x,z in ((-388,15),(388,1385))]+[((bx(u+12),320,u+12),(0,1,0)) for u in U]
P5=[((s*300,255,1403),(0,0,1)) for s in S]
def vorn():
    g=Svg(700,760,.46,330,700)
    for s in S:
        g.rect(min(s*376,s*400),0,max(s*376,s*400),1400)
        for u in U: g.rect(min(s*356,s*376),u-40,max(s*356,s*376),u,fill='#c79c6c')
    for u in U: g.rect(-376,u,376,u+24,fill='#e4c795')
    g.mass((-400,1400),(400,1400),18,'800'); g.mass((-376,200),(376,200),0,'752'); g.mass((-400,0),(-400,1400),22,'1400')
    for a,b,t in ((0,80,'80'),(104,512,'408'),(536,944,'408'),(968,1376,'408')): g.mass((400,a),(400,b),-22,t)
    g.mass((-300,1376),(-300,1400),-10,'24')
    return g.out()
def seite():
    g=Svg(700,760,.46,280,700)
    g.rect(0,0,300,1400); g.rect(300,0,320,1400,fill='#c4a06e')
    for u in U:
        g.rect(10,u-40,290,u,fill='#c79c6c',dash=True); g.rect(0,u,300,u+24,fill='none',dash=True)
        for y in (75,225): g.circ(y,u+12,6,'#888')
    g.mass((0,0),(300,0),-20,'300'); g.mass((0,1376),(75,1376),30,'75'); g.mass((0,1376),(225,1376),58,'225'); g.mass((300,0),(320,0),-48,'20')
    for u in U: g.mass((320,0),(320,u),-(34+U.index(u)*26),str(u))
    g.text(150,700,'Seitenwand von außen','middle',12)
    return g.out()
def hinten():
    g=Svg(700,760,.46,350,700)
    for s in S: g.rect(min(s*376,s*400),0,max(s*376,s*400),1400)
    for u in U: g.rect(-376,u,376,u+24,fill='#e4c795')
    g.poly([(400,0),(331,0),(-400,1400),(-331,1400)],fill='#c4a06e')
    for x,z in [(-388,15),(388,1385)]+[(bx(u+12),u+12) for u in U]: g.circ(-x,z,9,'#555')
    g.mass((331,0),(400,0),-20,'69'); g.text(60,760,'Leiste 1612 lang, 60 breit','start',12)
    return g.out()
def anreissen():
    g=Svg(700,720,.42,240,660)
    for ox,t in ((0,'links'),(560,'rechts')):
        g.rect(ox,0,ox+300,1400)
        for u in U:
            g.rect(ox+10,u-40,ox+290,u,fill='#c79c6c')
            for y in (40,150,260): g.circ(ox+y,u-20,8,'#555')
        g.text(ox+150,1430,'Seite '+t+', Innenseite','middle',13,bold=True)
    for i,u in enumerate(U): g.mass((0,0),(0,u),22+i*28,str(u))
    g.mass((10,-20),(290,-20),-6,'280')
    return g.out()
def plan():
    g=Svg(700,420,.3,30,380)
    g.text(0,1240,'4 Bretter je 2000 × 300 × 24, dazu 2 Leisten','start',13,bold=True)
    rows=[('Brett 1',[(1400,'Seite'),]),('Brett 2',[(1400,'Seite')]),('Brett 3',[(752,'Boden'),(752,'Boden')]),('Brett 4',[(752,'Boden'),(752,'Boden')])]
    for i,(n,teile) in enumerate(rows):
        v=(3-i)*310; g.rect(0,v,2000,v+260,fill='#f6ead0',dash=True); x=0
        for l,t in teile:
            g.rect(x,v,x+l,v+260); g.text(x+l/2,v+110,f'{t} {l}','middle',12); x+=l+10
    return g.out()
baue(dict(
 titel='Kellerregal für Vorräte',
 einleitung='Ein standfestes Holzregal mit vier Böden: 80 cm breit, 140 cm hoch, 30 cm tief. Unten bleibt Luft, hinten hält eine schräge Leiste alles gerade, oben wird es an die Wand geschraubt. Alle Maße in Millimetern.',
 hinweise=['Fichte oder Kiefer, unbehandelt, 24 mm dick. Keine Spanplatte: sie quillt im feuchten Keller auf.',
  'Ein Regal mit vollen Gläsern wird schwer. Es wird immer an der Wand befestigt, damit es nicht kippt. Schwere Töpfe stehen unten.'],
 titelbild=dict(el=14),
 holz=[['Seitenwände','2','1400 × 300 × 24','Leimholz oder Brett, je 2 m'],['Böden','4','752 × 300 × 24','2 Bretter je 2 m'],['Tragleisten','8','280, Querschnitt 20 × 40','Leiste 2 × 2 m'],['Schräge Leiste','1','1612 (erst 1650 lassen), 20 × 60','Leiste 2 m'],['Winkel','2','Stahlwinkel etwa 70 × 70','Baumarkt']],
 schrauben=[['4 × 20','4','8','Winkel an den obersten Boden'],['4 × 40','24','30','Tragleisten'],['4 × 45','6','10','Schräge Leiste'],['5 × 60','16','20','Böden']],
 ausserdem='Für die Wand: 2 passende Dübel und Schrauben (je nach Wand, im Baumarkt fragen) · Schleifpapier 80 und 120 · dünne Holzkeile zum Ausrichten.',
 werkzeug='Zollstock, Bleistift, Anschlagwinkel · Fuchsschwanz · Akkuschrauber oder Bohrmaschine · Holzbohrer 3, 3,5, 4, 5 mm, Steinbohrer für die Wand · Senker · 2 Schraubzwingen · Wasserwaage',
 handgriffe=['Anreißen','Sägen','Vorbohren und ansenken','Schrauben','Dübel setzen','Schleifen'],
 eigene={'Dübel setzen':'Vorher sicher sein, dass an der Stelle keine Leitung liegt (nicht über Schaltern und Steckdosen senkrecht bohren, Leitungssucher benutzen). Loch mit dem Steinbohrer in der Stärke des Dübels bohren, Bohrmehl ausblasen, Dübel bündig einschlagen, Schraube eindrehen.'},
 zeichnungen=[[('Ansicht von vorn',vorn(),'80%')],[('Seitenwand von außen',seite(),'80%','Die schwarzen Punkte sind die Schrauben in die Böden. Rechts die Höhe der Unterkante jedes Bodens.')],[('Rückseite mit der schrägen Leiste',hinten(),'80%')]],
 zuschnitt=zuschnitt([brett('Seitenwand, 2 Stück (24 dick)',1400,300,.38),brett('Boden, 4 Stück (24 dick)',752,300,.38),brett('Tragleiste, 8 Stück (20 × 40)',280,40,1.0),brett('Schräge Leiste (20 × 60)',1612,60,.33)]),
 schritte=[
  dict(titel='Zusägen',teile='Alle Bretter und Leisten.',svg=plan(),text=[
   'Die Teile anreißen und sägen. Alle vier Böden müssen genau gleich lang sein (752), sonst wird das Regal schief. Am besten im Baumarkt zuschneiden lassen.',
   'Die acht Tragleisten auf 280 sägen, die schräge Leiste zunächst länger lassen (1650). Kanten schleifen.']),
  dict(titel='Tragleisten auf die Seitenwände',teile='2 Seiten, 8 Leisten. 24 Schrauben 4 × 40.',svg=anreissen(),text=[
   'Die beiden Seiten nebeneinander auf den Boden legen, Innenseite oben, Unterkanten auf gleicher Höhe.',
   'Bei 80, 512, 944 und 1376 mm Striche quer über beide Bretter ziehen. Die Oberkante jeder Leiste liegt genau auf dem Strich.',
   'Die Leisten 10 mm hinter der Vorderkante anfangen und je mit 3 Schrauben (40, 150, 260 mm) befestigen. In die Leiste 4 mm, in die Seite 3 mm vorbohren.']),
  dict(titel='Die Böden einsetzen',teile='4 Böden. 16 Schrauben 5 × 60.',schrauben=P3,blick=dict(el=16),text=[
   'Zu zweit: die Seiten mit den Leisten nach innen aufstellen, den untersten und den obersten Boden auf die Leisten legen.',
   'Von außen durch die Seite in den Boden je 2 Schrauben 5 × 60 (75 und 225 mm hinter der Vorderkante, 12 mm über dem Strich). Vorbohren: Seite 5 mm, Boden 3,5 mm.',
   'Dann die beiden mittleren Böden. Jeder liegt vorn und hinten bündig.']),
  dict(titel='Die schräge Leiste',teile='Leiste. 6 Schrauben 4 × 45.',schrauben=P4,blick=dict(az=155,el=14),text=[
   'Das Regal auf die Vorderseite legen. Beide Diagonalen messen und zurechtschieben, bis sie gleich lang sind.',
   'Die Leiste so auflegen wie in Zeichnung 3: von hinten gesehen von unten rechts nach oben links. Zuerst unten in die Seitenwand schrauben, dann in jeden Boden und oben in die andere Seite.',
   'Die überstehenden Enden bündig absägen.']),
  dict(titel='Aufstellen und an die Wand schrauben',teile='2 Winkel, 4 Schrauben 4 × 20, Dübel.',schrauben=P5,blick=dict(el=24,az=-24),text=[
   'Aufstellen, mit der Wasserwaage lotrecht richten, dünne Keile unter eine Seite, wenn der Boden uneben ist.',
   'Bei feuchter Außenwand etwa 3 cm Abstand lassen und die Winkel dort mit einem Holzklotz hinterlegen.',
   'Die Winkel mit den kurzen Schrauben 4 × 20 auf den obersten Boden schrauben, die Löcher an der Wand anzeichnen, Regal wegrücken, dübeln, Regal zurück und festschrauben.']),
  dict(titel='Einräumen',teile='Gläser und Töpfe.',blick=dict(el=12),text=[
   'Kühl, dunkel und trocken mögen es Vorräte.',
   'Auf jedes Glas gehören Inhalt und Datum. Neues nach hinten, Älteres nach vorn.',
   'Schweres nach unten, Leichtes nach oben.'])],
))
