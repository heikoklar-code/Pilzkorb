#!/usr/bin/env python3
"""Bauplan Schwarmkiste."""
from bauplan import *
# innen 350 x 300 x 300, Wände 18 mm
S=(-1,1)
add(2,box(-193,193,-18,0,0,300)); add(2,box(-193,193,300,318,0,300))
for s in S: add(2,box(*sorted((s*175,s*193)),0,300,0,300),'holz2')
add(3,box(-193,193,-18,318,-18,0))
# Deckel mit Öffnung 200 x 150 (Mitte)
add(4,box(-193,193,-18,318,300,318))
add(4,box(-100,100,75,225,318,318.3),'metall'); add(4,box(-115,115,60,240,299.7,300),'metall')
for x in (-120,120): add(5,box(x-20,x+20,318,320.5,282,316),'metall')
add(5,box(-12,12,-23,-18,278,316),'metall')
P2=[((s*184,y,z),(0,f,0)) for s in S for z in (30,150,270) for y,f in ((-18,-1),(318,1))]
P3=[((s*184,y,-18),(0,0,-1)) for s in S for y in (30,150,270)]+[((x,y,-18),(0,0,-1)) for x in (-80,80) for y in (-9,309)]
P5=[((x+d,320.5,z),(0,1,0)) for x in (-120,120) for d in (-10,10) for z in (290,308)]
def oben():
    g=Svg(700,440,1.1,350,400)
    g.rect(-193,-18,193,318); g.rect(-175,0,175,300,fill='#faf0da',dash=True)
    g.rect(-100,75,100,225,fill='#c6c9cc'); g.text(0,150,'Öffnung 200 × 150 mit Lochgitter','middle',12)
    g.mass((-193,318),(193,318),14,'386'); g.mass((193,-18),(193,318),-24,'336'); g.mass((-175,30),(175,30),0,'350 innen'); g.mass((-175,0),(-175,300),34,'300 innen')
    g.mass((-100,225),(100,225),12,'200'); g.mass((100,75),(100,225),-14,'150')
    for x in (-120,120): g.rect(x-20,314,x+20,324,fill='#8a9096')
    g.text(0,338,'hinten: 2 Scharniere','middle',12); g.text(0,-40,'vorn: Verschlusshaken','middle',12)
    return g.out()
def seite():
    g=Svg(700,420,1.1,350,370)
    g.rect(-18,0,0,300,fill='#e4c795'); g.rect(300,0,318,300,fill='#e4c795'); g.rect(0,0,300,300,fill='#f1ddb8'); g.rect(-18,-18,318,0,fill='#d9b77f'); g.rect(-18,300,318,318,fill='#d9b77f')
    g.mass((-18,318),(318,318),12,'336'); g.mass((-18,-18),(-18,318),22,'336'); g.mass((0,0),(0,300),-16,'300 innen')
    return g.out()
def teile():
    return zuschnitt([brett('Vorder- und Rückwand, 2 Stück (18 dick)',386,300,.5),brett('Seitenwand, 2 Stück',300,300,.5),brett('Boden, 1 Stück',386,336,.5),brett('Deckel, 1 Stück',386,336,.5),brett('Lochgitter (rostfrei, 2,5 mm Maschen)',230,180,.7)])
def schritt(titel,teil,text,**k): return dict(titel=titel,teile=teil,text=text,**k)
baue(dict(
 titel='Schwarmkiste',
 einleitung='Eine leichte Holzkiste mit Deckel und Lüftungsgitter, um einen Bienenschwarm heimzubringen. Innen 35 × 30 × 30 cm. Alle Maße in Millimetern.',
 hinweise=['Ein Schwarm braucht Luft und Kühle: Die Kiste steht nie in der Sonne und nie im geschlossenen Auto.',
  'Innen roh lassen: kein Holzschutzmittel, keine Farbe, keine Plastiktüte.',
  'Fremde Schwärme einfangen nur, wenn man weiß, wem sie gehören, und nur mit Imkererfahrung. Bienenhaltung muss beim Veterinäramt angemeldet werden.'],
 titelbild=dict(upto=5,az=-30,el=30),
 holz=[['Vorder-, Rückwand','2','386 × 300 × 18','Fichtenbrett oder Leimholz 18'],['Seitenwände','2','300 × 300 × 18','ebenso'],['Boden, Deckel','2','386 × 336 × 18','ebenso'],['Lochgitter','1','230 × 180, Maschen 2,5 mm','rostfreies Drahtgitter'],['Scharniere','2','etwa 40 breit','rostfrei'],['Verschlusshaken','1','Kistenverschluss','Baumarkt']],
 schrauben=[['4 × 45','22','30','Wände und Boden'],['3 × 16','8','12','Scharniere']],
 ausserdem='Tacker mit rostfreien Klammern · Schleifpapier 80.',
 werkzeug='Zollstock, Bleistift, Winkel · Fuchsschwanz, Stichsäge oder Laubsäge · Akkuschrauber · Holzbohrer 3, 4 und 10 mm · Senker · Handtacker · Zwingen',
 handgriffe=['Anreißen','Sägen','Öffnung aussägen','Vorbohren und ansenken','Schrauben','Tackern','Schleifen'],
 eigene={'Öffnung aussägen':'Die Öffnung mittig auf dem Deckel anzeichnen. In jede Ecke ein 10-mm-Loch bohren und von Loch zu Loch mit Stich- oder Laubsäge aussägen. Die Kanten schleifen.',
  'Tackern':'Das Gitter auf der Innenseite des Deckels straff auflegen und alle 3 cm eine Klammer setzen. Kein Spalt darf offen bleiben, die Ränder ganz bedecken.'},
 zeichnungen=[[('Kiste von oben',oben(),'90%'),('Von der Seite (Schnitt)',seite(),'80%')]],
 zuschnitt=teile(),
 schritte=[
  schritt('Zusägen','Alle Teile.',['Die Teile nach der Zuschnittseite anreißen und sägen. Alle Kanten brechen.','Die Wände müssen rechtwinklig sein, sonst bleiben Spalten.'],svg=teile(),breite='75%'),
  schritt('Die vier Wände verschrauben','4 Wände, 12 Schrauben 4 × 45.',['Die Seitenwände zwischen Vorder- und Rückwand stellen. Je Ecke 3 Schrauben (30, 150, 270 mm hoch) durch Vorder- und Rückwand in die Seiten.','Mit 3 mm vorbohren und ansenken. Diagonalen messen.'],schrauben=P2,blick=dict(az=-30,el=26)),
  schritt('Den Boden anschrauben','Boden, 10 Schrauben 4 × 45.',['Die Kiste umdrehen und den Boden bündig auflegen. 10 Schrauben in die Kanten der Wände.'],schrauben=P3,blick=dict(az=-30,el=-35)),
  schritt('Lüftung im Deckel','Deckel, Lochgitter.',['Die Öffnung 200 × 150 aussägen und das Gitter von innen festtackern.'],nur=(4,),blick=dict(az=-20,el=-55)),
  schritt('Deckel zum Zuklappen befestigen','2 Scharniere, Haken.',['Den Deckel bündig aufsetzen. Die Scharniere hinten anschrauben, vorn den Verschluss so setzen, dass der Deckel fest anliegt.'],schrauben=P5,blick=dict(az=145,el=35)),
  schritt('Auf Spalten prüfen','Alles zusammen.',['Die Kiste gegen das Licht halten: Keine Ritze darf größer als 4 mm sein, sonst entkommen die Bienen.','Kleine Spalten mit Leistchen oder Bienenwachs schließen.'],blick=dict(az=-30,el=30))],
))
