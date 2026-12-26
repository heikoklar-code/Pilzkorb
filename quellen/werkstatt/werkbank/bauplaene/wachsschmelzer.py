#!/usr/bin/env python3
"""Bauplan Sonnenwachsschmelzer."""
from bauplan import *
# x = Breite, y = Tiefe (vorn/Süden = 0), z = Höhe (Oberseite Boden = 0); innen 600 x 450
S=(-1,1); A=math.atan(70/498); n_=(0,-math.sin(A),math.cos(A))
def zd(y): return 150+70*(y+24)/498
add(2,box(-324,324,-24,474,-24,0),'holz2')
add(3,box(-324,324,-24,0,0,150)); add(3,box(-324,324,450,474,0,215))
for s in S: add(3,prism('x',[(0,0),(450,0),(450,zd(450)),(0,zd(0))],*sorted((s*300,s*324))))
for s in S:   # Auflageleisten für das Blech, schräg
    add(4,prism('x',[(130,62),(430,128),(430,148),(130,82)],*sorted((s*280,s*300))),'dunkel')
add(5,prism('x',[(110,78),(430,148),(430,149.5),(110,79.5)],-299,299),'metall')
add(6,box(-160,160,20,140,0,60),'metall'); add(6,box(-150,150,30,130,58,60.3),'glas')
def fz(y,o): return (y-math.sin(A)*o, zd(y)+math.cos(A)*o)
def fen(y0,y1,x0,x1,o0,o1,k): add(7,prism('x',[fz(y0,o0),fz(y1,o0),fz(y1,o1),fz(y0,o1)],x0,x1),k)
fen(-19,22,-330,330,0,30,'holz'); fen(430,480,-330,330,0,30,'holz')
for x0,x1 in ((-330,-280),(280,330)): fen(22,430,x0,x1,0,30,'holz')
fen(22,430,-280,280,12,18,'glas')
add(8,box(-324,324,-44,-24,120,170),'holz2')
P3=[((s*312,y,z),(0,f,0)) for s in S for y,f in ((-24,-1),(474,1)) for z in (40,110)]
P2=[((x,y,-24),(0,0,-1)) for x in (-250,0,250) for y in (-12,462)]+[((s*312,y,-24),(0,0,-1)) for s in S for y in (60,230,400)]
P4=[((s*280,y,z),(-s,0,0)) for s in S for y,z in ((160,79),(280,104),(400,130))]
P8=[((x,-44,135),(0,-1,0)) for x in (-250,0,250)]
def schnitt():
    g=Svg(700,460,1.0,130,340)
    g.rect(-24,-24,474,0,fill='#d9b77f'); g.rect(-24,0,0,150,fill='#e4c795'); g.rect(450,0,474,215,fill='#e4c795')
    g.poly([(0,0),(450,0),(450,zd(450)),(0,zd(0))],fill='#faf0da',dash=True)
    g.poly([(130,62),(430,128),(430,148),(130,82)],fill='#c79c6c',dash=True)
    g.poly([(110,78),(430,148),(430,151),(110,81)],fill='#8a9096'); g.rect(20,0,140,60,fill='#9aa0a6'); g.rect(24,4,136,20,fill='#c6dde3')
    g.poly([fz(-23,0),fz(480,0),fz(480,30),fz(-23,30)],fill='#cfe0e4'); g.rect(-44,120,-24,170,fill='#d9b77f')
    g.text(80,35,'Schale, 1/3 Wasser','middle',11); g.text(300,135,'Blech: Wachs schmilzt und läuft nach vorn','middle',11); g.text(230,245,'Fenster als Deckel','middle',12)
    g.mass((-24,-24),(474,-24),-16,'498'); g.mass((-24,0),(-24,150),30,'vorn 150'); g.mass((474,0),(474,215),-24,'hinten 215'); g.mass((110,78),(110,60),0,'18')
    return g.out()
def teile():
    return zuschnitt([brett('Boden, 24 dick (648 × 498)',648,498,.5),brett('Vorderwand (24 × 150)',648,150,.5),brett('Rückwand (24 × 215)',648,215,.5),
      ('Seitenwand, 2 Stück (Schräge oben)',[(0,0),(450,0),(450,zd(450)),(0,zd(0))],[((0,0),(450,0),-14,'450'),((0,0),(0,zd(0)),24,str(round(zd(0)))),((450,0),(450,zd(450)),-24,str(round(zd(450))))],.6),
      brett('Edelstahlblech (etwa 1 dick), 598 × 330',598,330,.5)],['Auflageleisten: 2 Stück 320 × 20 × 20','Anschlagleiste: 648 × 50 × 20'])
def schritt(titel,teil,text,**k): return dict(titel=titel,teile=teil,text=text,**k)
baue(dict(
 titel='Sonnenwachsschmelzer',
 einleitung='Ein flacher, dichter Holzkasten mit einem alten Fenster als Deckel. Die Sonne schmilzt das Wachs auf einem schrägen Blech, es läuft in eine Schale. Innen 60 × 45 cm. Alle Maße in Millimetern.',
 hinweise=['Kein blankes Eisen: es macht das Wachs grau. Blech und Schale aus Edelstahl (Schale auch Email).',
  'Den Kasten geschlossen halten und nicht neben den Bienenstand stellen: der Duft lockt Räuberbienen. Nur Wachs aus gesunden Völkern; die Amerikanische Faulbrut ist anzeigepflichtig.',
  'Unter dem Glas wird es sehr heiß: beim Öffnen Handschuhe. Alter Fensterkitt kann Asbest enthalten, nicht schleifen.'],
 titelbild=dict(upto=8,az=-30,el=30), ohne_passung=('glas','loch'),
 holz=[['Boden','1','648 × 498 × 24','Leimholz Fichte'],['Vorderwand','1','648 × 150 × 24','ebenso'],['Rückwand','1','648 × 215 × 24','ebenso'],['Seitenwände','2','450, vorn 153, hinten 217, 24 dick','ebenso'],['Auflageleisten','2','320 × 20 × 20','Leiste'],['Anschlagleiste','1','648 × 50 × 20','Leiste'],['Edelstahlblech','1','598 × 330 × 1','Blechzuschnitt'],['Schale','1','etwa 320 × 120 × 60, Edelstahl','Küchenbehälter'],['Fenster','1','etwa 660 × 500','Trödel']],
 schrauben=[['4 × 45','12','15','Boden'],['5 × 60','8','10','Wände'],['4 × 35','9','12','Leisten']],
 ausserdem='Schwarze Leinölfarbe für außen (dunkel heizt besser) · Dichtband für den Deckelrand.',
 werkzeug='Zollstock, Bleistift, Winkel · Fuchsschwanz · Akkuschrauber · Holzbohrer 3, 3,5, 4 mm · Senker · Zwingen · Blechschere (oder Blech zuschneiden lassen) · Feile · Handschuhe',
 handgriffe=['Anreißen','Sägen','Blech entgraten','Vorbohren und ansenken','Schrauben','Schleifen'],
 eigene={'Blech entgraten':'Blechkanten sind scharf. Mit Handschuhen arbeiten und alle Kanten mit der Feile rund feilen.'},
 zeichnungen=[[('Schnitt von der Seite',schnitt(),'90%','Das Blech steigt nach hinten an, die Schale steht unter dem unteren Blechrand.')]],
 zuschnitt=teile(),
 schritte=[
  schritt('Zusägen','Alle Teile.',['Die Teile anreißen und sägen. Die Schräge der Seitenwände: vorn 153, hinten 217.'],svg=teile(),breite='75%'),
  schritt('Den Boden vorbereiten','Boden.',['Den Boden auf zwei Kanthölzer legen: auf der Oberseite den Rand der Wände anzeichnen (24 mm). Die 12 Löcher für die Bodenschrauben vorbohren.'],nur=(2,),blick=dict(az=-25,el=40)),
  schritt('Die Wände aufschrauben','4 Wände, 8 Schrauben 5 × 60, 12 Schrauben 4 × 45.',['Vorder- und Rückwand mit den Seiten dazwischen verschrauben, je Ecke 2 Schrauben 5 × 60 (40 und 110 mm hoch) mit 3,5 mm vorbohren.','Den Kasten auf den Kopf stellen und den Boden mit 12 Schrauben 4 × 45 aufschrauben.','Er muss dicht sein: kein Spalt für Bienen.'],schrauben=P3+P2,blick=dict(az=-30,el=-20)),
  schritt('Auflageleisten für das Blech','2 Leisten, 6 Schrauben 4 × 35.',['An jede Seitenwand innen eine Leiste schräg schrauben: vorn (130 mm von der Vorderkante) Oberkante 82 mm über dem Boden, hinten (430 mm) 148 mm.'],schrauben=P4,blick=dict(az=-20,el=45)),
  schritt('Blech einlegen','Edelstahlblech.',['Das Blech auf die Leisten legen, die niedrige Kante vorn. Es steht vorn etwa 20 mm über die Leisten und endet über der Schale.'],blick=dict(az=-20,el=45)),
  schritt('Schale einstellen','Edelstahlschale.',['Die Schale vorn unter die Blechkante stellen und zu einem Drittel mit Wasser füllen. Im Wasser setzt sich der Schmutz ab, darüber erstarrt das saubere Wachs.'],blick=dict(az=-20,el=45)),
  schritt('Fenster auflegen','Altes Fenster.',['Das Fenster auf die Kanten legen. Dichtband am Rand hält Wärme und Bienen drinnen.'],blick=dict(az=-30,el=30)),
  schritt('Anschlagleiste und Aufstellen','Leiste, 3 Schrauben 4 × 35.',['Die Anschlagleiste vorn außen anschrauben, 20 mm über der Vorderwand. Sie hält das Fenster.','Den Kasten zur Sonne kippen (hinten ein Holzklotz darunter oder auf eine Schräge stellen) und über den Tag nachdrehen.','Wachs schmilzt bei rund 63 °C. Die Waben nicht zu hoch stapeln; abends abkühlen lassen und das Wachs herausnehmen.'],schrauben=P8,blick=dict(az=-30,el=30))],
))
