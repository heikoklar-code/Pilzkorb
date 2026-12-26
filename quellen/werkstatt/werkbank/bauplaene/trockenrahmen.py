#!/usr/bin/env python3
"""Bauplan Trockenrahmen für Kräuter."""
from bauplan import *
# x = Länge, y = Breite, z = Höhe (Füße unten = 0)
S=(-1,1)
for s in S:
    add(2,box(-350,350,*sorted((s*230,s*250)),150,190))
    add(2,box(*sorted((s*330,s*350)),-230,230,150,190))
for sx in S:
    for sy in S: add(3,box(*sorted((sx*290,sx*330)),*sorted((sy*190,sy*230)),0,190),'holz2')
add(4,box(-350,350,-250,250,190,191.5),'stoff')
for s in S:
    add(4,box(-350,350,*sorted((s*250,s*251.5)),160,190),'stoff'); add(4,box(*sorted((s*350,s*351.5)),-250,250,160,190),'stoff')
    for x in range(-300,301,50): add(4,box(x-6,x+6,*sorted((s*251.5,s*252.5)),166,169),'metall')
    for y in range(-200,201,50): add(4,box(*sorted((s*351.5,s*352.5)),y-6,y+6,166,169),'metall')
rng=np.random.default_rng(2)
for i in range(130):
    cx,cy,a=rng.uniform(-310,310),rng.uniform(-215,215),rng.uniform(0,3.14)
    l,b=rng.uniform(16,30),rng.uniform(6,11); c,s_=math.cos(a),math.sin(a)
    add(5,prism('z',[(cx+c*l,cy+s_*l),(cx-s_*b,cy+c*b),(cx-c*l,cy-s_*l),(cx+s_*b,cy-c*b)],192,194+rng.uniform(0,3)),'blatt')
P2=[((sx*340,sy*250,z),(0,sy,0)) for sx in S for sy in S for z in (160,180)]
P3=[((sx*310,sy*250,162),(0,sy,0)) for sx in S for sy in S]+[((sx*350,sy*210,178),(sx,0,0)) for sx in S for sy in S]
def oben():
    g=Svg(700,520,.82,350,260)
    for s in S:
        g.rect(-350,min(s*230,s*250),350,max(s*230,s*250),fill='#e4c795'); g.rect(min(s*330,s*350),-230,max(s*330,s*350),230,fill='#e9d0a3')
    for sx in S:
        for sy in S: g.rect(min(sx*290,sx*330),min(sy*190,sy*230),max(sx*290,sx*330),max(sy*190,sy*230),fill='#c79c6c')
    g.mass((-350,250),(350,250),18,'700'); g.mass((350,-250),(350,250),-24,'500'); g.mass((-330,-60),(330,-60),0,'660 innen'); g.mass((0,-230),(0,230),0,'460')
    g.mass((-350,-250),(-330,-250),-18,'20'); g.mass((-330,190),(-290,190),-8,'40')
    g.text(0,100,'Füße innen in den Ecken')
    return g.out()
def seite():
    g=Svg(700,330,.82,350,260)
    for s in S: g.rect(min(s*290,s*330),0,max(s*290,s*330),190,fill='#c79c6c',dash=True)
    g.rect(-350,150,350,190,fill='#e4c795'); g.rect(-350,190,350,192,fill='#e8dec4')
    for s in S: g.rect(min(s*290,s*330),0,max(s*290,s*330),150,fill='#c79c6c')
    for s in S:
        g.circ(s*340,160,3,'#888'); g.circ(s*340,180,3,'#888'); g.circ(s*310,162,3,'#888')
    g.mass((-350,190),(350,190),18,'700'); g.mass((350,150),(350,190),-22,'40'); g.mass((-330,0),(-330,150),34,'150 Luft darunter'); g.mass((330,0),(330,190),-70,'Fuß 190')
    return g.out()
def stoff():
    g=Svg(700,520,.72,350,260)
    g.rect(-390,-290,390,290,fill='#efe7d0'); g.rect(-350,-250,350,250,fill='none',dash=True)
    g.mass((-390,290),(390,290),14,'Leinen 780'); g.mass((390,-290),(390,290),-18,'580'); g.mass((-390,0),(-350,0),12,'40')
    for x,y,t in ((0,250,'1'),(0,-250,'2'),(-350,0,'3'),(350,0,'4')): g.circ(x,y,24,'#fff'); g.text(x,y,t,'middle',15,dy=5,bold=True)
    for x in S:
        for y in S: g.circ(x*350,y*250,24,'#fff'); g.text(x*350,y*250,'5','middle',15,dy=5,bold=True)
    g.text(0,0,'Gestrichelt: der Rahmen')
    return g.out()
baue(dict(
 titel='Trockenrahmen für Kräuter',
 einleitung='Ein Holzrahmen mit straff gespanntem Leinen auf vier Füßen: 70 × 50 cm, 19 cm hoch. Die Luft kommt von oben und unten an die Kräuter. Alle Maße in Millimetern.',
 hinweise=['Holz unbehandelt (Fichte oder Kiefer genügt), Leinen ungebleicht. Kein Lack, keine Plastikfolie: darunter wird nichts trocken.',
  'Getrocknet wird im Schatten und luftig, im Haus, auf dem Dachboden oder unter einem Dach. Pralle Sonne nimmt Farbe und Duft.'],
 holz=[['Lange Seiten','2','700, Querschnitt 20 × 40','Leiste, 2 × 2 m genügen'],['Kurze Seiten','2','460, Querschnitt 20 × 40','ebenso'],['Füße','4','190, Querschnitt 40 × 40','Kantholz 1 m'],['Leinen','1','780 × 580','Leinenstoff, ungebleicht']],
 schrauben=[['4 × 50','16','20','Ecken und Füße']],
 ausserdem='Tacker mit rostfreien Klammern 8 mm (etwa 50 Stück) · Schleifpapier 80 und 120.',
 werkzeug='Zollstock, Bleistift, Anschlagwinkel · Feinsäge oder Fuchsschwanz · Akkuschrauber oder Handbohrer · Holzbohrer 3 und 4 mm · Senker · 2 Schraubzwingen · Stoffschere · Handtacker',
 handgriffe=['Anreißen','Sägen','Vorbohren und ansenken','Schrauben','Tackern','Schleifen'],
 eigene={'Tackern':'Den Tacker fest und gerade aufsetzen und mit der anderen Hand darauf drücken, dann sitzt die Klammer bündig. Steht eine heraus, mit dem Hammer nachklopfen. Immer erst die Mitte, dann nach außen, so entstehen keine Falten.'},
 titelbild=dict(upto=4,el=28),
 zeichnungen=[[('Rahmen von oben (ohne Leinen)',oben(),'90%'),('Ansicht von der Seite',seite(),'90%')]],
 zuschnitt=zuschnitt([brett('Lange Seite, 2 Stück (20 dick × 40 hoch)',700,40,.75),brett('Kurze Seite, 2 Stück',460,40,.75),brett('Fuß, 4 Stück (40 × 40)',190,40,1.0),brett('Leinen',780,580,.4)]),
 schritte=[
  dict(titel='Zusägen und schleifen',teile='Leisten, Kantholz.',svg=zuschnitt([brett('2 × 700',700,40,.7),brett('2 × 460',460,40,.7),brett('4 × 190',190,40,1.0)]),breite='80%',text=[
   'Alle Längen anreißen und gerade absägen. Die beiden langen und die beiden kurzen Leisten müssen genau gleich sein, sonst wird der Rahmen schief.',
   'Alle Kanten gut schleifen, besonders oben: scharfe Kanten scheuern das Leinen durch.',
   'Das Leinen waschen (ohne Weichspüler), trocknen und bügeln, dann auf 780 × 580 schneiden.']),
  dict(titel='Den Rahmen verschrauben',teile='4 Leisten. 8 Schrauben 4 × 50.',schrauben=P2,blick=dict(el=34),text=[
   'Die vier Leisten hochkant auf den Tisch stellen. Die kurzen stehen zwischen den langen.',
   'Je Ecke durch die lange Leiste 2 Löcher (4 mm), in das Ende der kurzen 3 mm vorbohren, ansenken und 2 Schrauben eindrehen.',
   'Beide Diagonalen messen. Sind sie gleich, ist der Rahmen rechtwinklig.']),
  dict(titel='Die Füße anschrauben',teile='4 Füße. 8 Schrauben 4 × 50.',schrauben=P3,blick=dict(el=16),text=[
   'Den Rahmen umgedreht auf den Tisch legen (Oberkante unten). Einen Fuß innen in eine Ecke stellen, so dass er auf dem Tisch steht.',
   'Von außen 40 mm neben der Ecke 1 Schraube durch die lange und 1 durch die kurze Leiste in den Fuß drehen: an der langen 12 mm, an der kurzen 28 mm über der Unterkante des Rahmens. So treffen sie sich nicht.',
   'Genauso die anderen drei Füße. Dann den Rahmen umdrehen: er darf nicht wackeln.']),
  dict(titel='Das Leinen spannen',teile='Leinen, etwa 50 Klammern.',svg=stoff(),breite='80%',text=[
   'Das Leinen glatt ausbreiten, den Rahmen mit der Oberseite mittig darauf legen (Füße nach oben). Die Zahlen im Bild unten zeigen die Reihenfolge.',
   'Lange Seite in der Mitte (1) umschlagen und außen festtackern, dann gegenüber (2) straff ziehen. Ebenso die kurzen Seiten (3 und 4).',
   'Von der Mitte zu den Ecken weiter, alle 5 cm eine Klammer. Die Ecken wie beim Bettlaken falten (5) und festtackern.']),
  dict(titel='Kräuter auflegen',teile='Kräuter in einer Lage.',blick=dict(el=34),text=[
   'Die Kräuter am späten Vormittag ernten, wenn der Tau weg ist. Nicht waschen oder sehr gut abtrocknen.',
   'Locker in einer Lage auflegen, nichts übereinander. Alle paar Tage wenden.',
   'Fertig, wenn die Blätter rascheln und die Stängel knacken. Dann dunkel in ein Glas mit Deckel, mit Name und Datum.'])],
))
