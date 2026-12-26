#!/usr/bin/env python3
"""Bauplan Bienenbeute nach Zander (Holz, 10 Rähmchen): Boden, Zarge, Deckel."""
from bauplan import *
# x = Breite (innen 380), y = Längsrichtung der Rähmchen, z = Höhe (Unterkante Zarge = 0)
S=(-1,1)
def sy(a,b,s): return sorted((s*a,s*b))
for s in S: add(2,box(*sy(190,214,s),-265,265,0,228))
for s in S: add(2,box(-190,190,*sy(219,243,s),0,216),'holz2')
for s in S: add(3,box(-190,190,*sy(243,263,s),188,228),'dunkel')
# Boden
add(4,box(-214,214,-305,265,-35,-15))
for s in S: add(4,box(*sy(190,214,s),-265,265,-15,0),'holz2')
add(4,box(-190,190,219,243,-15,0),'holz2')
for s in S: add(4,box(*sy(100,190,s),-243,-219,-15,0),'holz2')
# Rähmchen und Schied
for k in range(10):
    x=-172.5+35*k
    add(5,box(x-11,x+11,-238.5,238.5,216,226))
    for s in S: add(5,box(x-11,x+11,*sy(200,210,s),16,216),'holz2')
    add(5,box(x-11,x+11,-210,210,6,16))
add(5,box(167,179,-238.5,238.5,216,226),'dunkel'); add(5,box(167,179,-214,214,6,216),'dunkel')
# Deckel
add(6,box(-239,239,-290,290,229,247))
for s in S: add(6,box(*sy(219,239,s),-290,290,199,229),'holz2')
for s in S: add(6,box(-219,219,*sy(270,290,s),199,229),'holz2')
P2=[((s*214,y,z),(s,0,0)) for s in S for y in (-231,231) for z in (35,105,175)]
P3=[((s*214,y,218),(s,0,0)) for s in S for y in (-253,253)]+[((x,s*263,198),(0,s,0)) for s in S for x in (-140,0,140)]
P4=[((s*202,y,-35),(0,0,-1)) for s in S for y in (-240,-80,80,240)]+[((x,231,-35),(0,0,-1)) for x in (-110,0,110)]+[((s*145,-231,-35),(0,0,-1)) for s in S]
P6=[((s*229,y,247),(0,0,1)) for s in S for y in (-250,-85,85,250)]+[((x,s*280,247),(0,0,1)) for s in S for x in (-130,0,130)]
def laengs():
    g=Svg(700,750,2.6,-270,640)
    g.rect(150,0,265,228,fill='#f3e2bd')
    g.rect(219,0,243,216,fill='#d9b77f'); g.rect(243,188,263,228,fill='#b4875a')
    g.rect(150,216,238.5,226,fill='#e4c795'); g.rect(200,16,210,216,fill='#e4c795'); g.rect(150,6,210,16,fill='#e4c795')
    g.rect(150,-35,265,-15,fill='#d9b77f'); g.rect(219,-15,243,0,fill='#b4875a')
    g.mass((219,110),(243,110),0,'24'); g.mass((210,60),(219,60),0,'9'); g.mass((265,0),(265,228),-20,'228'); g.mass((219,0),(219,216),28,'216')
    g.mass((150,6),(150,0),6,'6'); g.mass((150,228),(150,226),6,'2')
    g.text(178,235,'Oberträger mit Ohr','middle',12); g.text(253,238,'Griffleiste','middle',12); g.text(231,150,'Stirn-','middle',11); g.text(231,138,'wand','middle',11)
    g.text(180,-28,'Boden','middle',12)
    return g.out()
def quer():
    g=Svg(700,420,1.25,350,310)
    g.rect(-214,-35,214,-15,fill='#d9b77f')
    for s in S: g.rect(min(s*190,s*214),0,max(s*190,s*214),228,fill='#e4c795'); g.rect(min(s*190,s*214),-15,max(s*190,s*214),0,fill='#b4875a')
    for k in range(10):
        x=-172.5+35*k; g.rect(x-11,6,x+11,226,fill='#f3e2bd')
    g.rect(167,6,179,226,fill='#a9713a')
    g.mass((-214,228),(214,228),16,'außen 428'); g.mass((-190,120),(190,120),0,'innen 380'); g.mass((-172.5,226),(-137.5,226),6,'35')
    g.text(0,-58,'10 Rähmchen im Abstand 35 mm (Mitte zu Mitte), rechts das Schied','middle',13)
    return g.out()
def teile():
    return zuschnitt([brett('2 Seitenwände (24 dick)',530,228,.6),brett('2 Stirnwände (24 dick)',380,216,.6),brett('2 Griffleisten (20 dick)',380,40,.6),
        brett('1 Bodenbrett (20 dick)',570,428,.5),brett('1 Deckelplatte (18 dick)',580,478,.5)],
        ['Bodenleisten 24 × 15: 2 × 530, 1 × 380, 2 × 90','Deckelränder 20 × 30: 2 × 580, 2 × 438','Fluglochkeil 20 × 15 × 199'])
def schritt(titel,teil,text,**k): return dict(titel=titel,teile=teil,text=text,**k)
def b(n,el=30,az=-35,**k): return dict(nur=n,blick=dict(az=az,el=el,H=800),**k)
baue(dict(
 titel='Bienenbeute nach Zander',
 einleitung='Eine einfache Holzbeute für 10 Zander-Rähmchen: Boden, eine Zarge (ein Stockwerk) und Deckel. Außen 428 × 530 mm (ohne Griffleisten), Zarge 228 mm hoch. Für ein Volk baut man meist zwei bis drei gleiche Zargen. Alle Maße in Millimetern.',
 hinweise=['Nach dem Merkblatt der Bayerischen Landesanstalt (LWG): 22 bis 28 mm Massivholz, 10 Zanderrähmchen im Kaltbau, 35 mm Abstand, Griffleisten. Das Merkblatt nennt keine Zargenmaße; die sind aus dem Rähmchen berechnet.',
  'Die amtliche Beute hat zwischen den Stockwerken einen Innenfalz (eine Stufe, die sie festhält). Hier ist er weggelassen: die Zargen liegen flach auf, beim Tragen kommt ein Spanngurt darum. Zu gekauften Zargen passt diese Beute nicht ohne Weiteres.',
  'Innen bleibt das Holz roh. Außen nur mit Farbe streichen, die für Bienen unbedenklich ist (zum Beispiel Leinölfarbe), gut auslüften lassen.',
  'Bienen müssen beim Veterinäramt angemeldet werden, am besten schon vor dem ersten Volk.'],
 titelbild=dict(upto=6,nur=(2,3,4,6),az=-35,el=22,H=800), ohne_passung=(),
 holz=[['Seitenwände','2','530 × 228 × 24','Leimholz Fichte oder Weymouthkiefer'],['Stirnwände','2','380 × 216 × 24','ebenso'],['Griffleisten','2','380 × 40 × 20','Leiste'],['Bodenbrett','1','570 × 428 × 20','Leimholz'],['Bodenleisten','5','24 × 15: zweimal 530, einmal 380, zweimal 90','Leiste'],['Fluglochkeil','1','199 × 20 × 15','Leiste'],['Deckelplatte','1','580 × 478 × 18','Leimholz oder Sperrholz wasserfest'],['Deckelränder','4','20 × 30: zweimal 580, zweimal 438','Leiste'],['Blech','1','640 × 540, Zink oder Alu','Baumarkt'],['Folie','1','530 × 430, lebensmittelecht','Imkereibedarf']],
 schrauben=[['4 × 60','16','20','Zarge'],['4 × 35','19','25','Griffleisten, Boden'],['4 × 40','14','20','Deckel']],
 ausserdem='Wasserfester Holzleim (D3) · Farbe für außen · 10 Rähmchen (eigener Bauplan) mit 13-mm-Abstandhaltern aus dem Imkereibedarf · 1 Schied (Trennbrett) · 6 kleine Blechschrauben oder Dachpappnägel.',
 werkzeug='Zollstock, Bleistift, Winkel · Fuchsschwanz oder Zuschnitt im Baumarkt · Akkuschrauber · Holzbohrer 3 und 4 mm · Senker · 2 lange Zwingen oder Spanngurt · Pinsel · Blechschere · Handschuhe',
 handgriffe=['Anreißen','Sägen','Vorbohren und ansenken','Schrauben','Rechtwinklig verleimen','Schleifen'],
 eigene={'Rechtwinklig verleimen':'Leim dünn auf beide Flächen, zusammenspannen und beide Diagonalen messen. Sind sie gleich lang, steht alles im Winkel. Erst dann schrauben.'},
 zeichnungen=[[('Schnitt durch ein Ende: so liegt das Rähmchen auf',laengs(),'85%','Das Ohr liegt auf der Stirnwand. Die Griffleiste außen schließt die Tasche bündig nach oben.')],[('Blick von der Stirnseite (ohne Stirnwand)',quer(),'95%')]],
 zuschnitt=teile(),
 schritte=[
  schritt('Zusägen','Alle Teile.',['Alle Teile anreißen und sägen, am genauesten geht es mit dem Zuschnitt im Baumarkt. Die Stirnwände sind 12 mm niedriger als die Seitenwände: dort liegen später die Rähmchen auf.'],svg=teile(),breite='75%'),
  schritt('Zarge: vier Wände','2 Seiten, 2 Stirnwände, 12 Schrauben 4 × 60, Leim.',['Die Stirnwände zwischen die Seiten setzen: unten bündig, Außenseite 22 mm vom Seitenende, innen 438 mm Abstand.','Diagonalen messen, dann je Ecke 3 Schrauben durch die Seitenwand in die Stirnwand (35, 105, 175 mm hoch), mit 3 mm vorbohren.'],schrauben=P2,**b((2,))),
  schritt('Griffleisten','2 Leisten, 4 Schrauben 4 × 60, 6 Schrauben 4 × 35.',['Außen auf jede Stirnwand eine Leiste leimen, oben bündig mit den Seitenwänden.','Durch die Leiste in die Stirnwand schrauben (3 Stück 4 × 35, 198 mm hoch) und durch die Seiten in die Leistenenden (4 × 60).'],schrauben=P3,**b((2,3),el=35)),
  schritt('Boden','Bodenbrett, 5 Leisten, 13 Schrauben 4 × 35.',['Die Leisten so auf das Brett leimen, dass die Zarge ringsum aufsitzt: zwei lange an den Seiten, hinten eine quer, vorn zwei kurze. Vorn bleibt eine 200 mm breite Lücke, das Flugloch.','Von unten verschrauben. Das Brett steht vorn 40 mm vor: das Anflugbrett.','Der Fluglochkeil (in eine Längskante eine flache Kerbe sägen) verkleinert bei Bedarf das Flugloch.'],schrauben=P4,**b((4,),el=38)),
  schritt('Rähmchen einhängen','10 Rähmchen, 1 Schied.',['Die Zarge auf den Boden stellen. Die Rähmchen mit den Ohren auf die Stirnwände legen, Abstandhalter halten 35 mm von Mitte zu Mitte. Daneben das Schied.','Prüfen: Kein Rähmchen klemmt, an den Enden sind etwa 9 mm Luft.'],**b((2,3,4,5),el=50)),
  schritt('Deckel','Platte, 4 Randleisten, 14 Schrauben 4 × 40, Blech.',['Die Randleisten unter die Platte leimen und von oben verschrauben. Innen bleiben 438 × 540 mm, der Deckel passt mit etwas Spiel über die Zarge.','Das Blech auflegen, die Ränder 25 mm nach unten biegen und seitlich festschrauben oder nageln.'],schrauben=P6,**b((6,),el=35)),
  schritt('Streichen und aufstellen','Farbe, Folie.',['Außen streichen und mindestens zwei Wochen auslüften lassen.','Auf einen festen Stand etwa 40 cm hoch stellen, leicht nach vorn geneigt, damit kein Wasser hineinläuft.','Folie auf die Zarge, Deckel darauf, mit einem Stein oder Gurt sichern. Im Winter ein Mäusegitter ans Flugloch.'],neu=(),nur=(2,3,4,6),blick=dict(az=-35,el=22,H=800))],
))
