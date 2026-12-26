#!/usr/bin/env python3
"""Bauplan Insektenhotel: Nisthilfe für Wildbienen mit Schilf und einem gebohrten Hartholzklotz."""
from bauplan import *
# x = Breite, y = Tiefe (vorn = 0), z = Höhe (Unterkante = 0)
S=30/180; A=math.atan(S); n_=(0,-math.sin(A),math.cos(A))
def zd(y): return 300+S*y
def dach(y,o=18): return (y-math.sin(A)*o, zd(y)+math.cos(A)*o)
add(2,box(-180,180,180,198,0,330))                       # Rückwand
add(2,box(-20,20,198,218,-60,400),'holz2')               # Aufhängeleiste
for s in (-1,1): add(3,prism('x',[(0,0),(180,0),(180,330),(0,300)],*sorted((s*162,s*180))))
add(4,box(-162,162,0,180,0,18),'holz2'); add(4,box(-162,162,0,180,150,168),'holz2')
add(5,box(-155,-15,60,180,168,288),'dunkel')              # Klotz
LOECHER=[]
for r,(z,d) in enumerate([(190,8),(212,6),(233,5),(252,4),(269,3)]):
    for k in range(6-r%2):
        x=-137+k*22+(11 if r%2 else 0); LOECHER.append((x,z,d)); add(5,rund('y',x,z,d/2,59.4,60,10),'loch')
add(6,prism('x',[(-45,zd(-45)),(198,zd(198)),dach(198),dach(-45)],-200,200),'dach0')
HALME=[]; rng=np.random.default_rng(4)
for x0,x1,z0,z1 in ((-162,162,18,150),(-15,162,168,296),(-162,-15,288,298)):
    r=6.0; zz=z0+r; reihe=0
    while zz+r<=z1+.5:
        x=x0+r+(r if reihe%2 else 0)
        while x+r<=x1+.5:
            rr=float(rng.uniform(4.6,6.0)); HALME.append((x,zz,rr)); y0=float(rng.uniform(6,14))
            add(8,rund('y',x,zz,rr,y0,178,8),'halm'); add(8,rund('y',x,zz,rr*.55,y0-.5,y0,8),'loch'); x+=2*r
        zz+=1.76*r; reihe+=1
X=lambda s:(s,0,0); Y=(0,1,0)
P2=[((0,180,z),(0,-1,0)) for z in (60,270)]
P3=[((s*171,198,z),Y) for s in (-1,1) for z in (40,170,290)]
P4=[((s*180,y,z),X(s)) for s in (-1,1) for y in (40,140) for z in (9,159)]+[((x,198,z),Y) for x in (-100,100) for z in (9,159)]
P5=[((x,198,228),Y) for x in (-120,-50)]
P6=[((s*171,*dach(y)),n_) for s in (-1,1) for y in (30,140)]+[((x,*dach(189)),n_) for x in (-100,100)]
P7=[((0,198,z),(0,-1,0)) for z in (-35,375)]
def vorn():
    g=Svg(700,640,1.2,350,520)
    g.rect(-20,-60,20,400,fill='#d9b77f'); g.rect(-180,0,180,300,fill='#f1ddb8'); g.rect(-162,18,162,300,fill='#faf0da')
    g.rect(-162,150,162,168,fill='#e4c795'); g.rect(-155,168,-15,288,fill='#c79c6c')
    for x,z,d in LOECHER: g.circ(x,z,d/2,'#4a2f16')
    for x,z,r in HALME: g.circ(x,z,r,'#e0b86a'); g.circ(x,z,r*.55,'#4a2f16')
    g.rect(-200,zd(-45),200,dach(-45)[1]+3,fill='#b98d5e')
    g.mass((-180,0),(180,0),-40,'360 außen'); g.mass((-162,0),(162,0),-14,'324 innen'); g.mass((-200,320),(200,320),24,'Dach 400')
    g.mass((-180,18),(-180,150),30,'132'); g.mass((-180,168),(-180,300),30,'132'); g.mass((180,0),(180,300),-34,'vorn 300')
    g.mass((-155,240),(-15,240),0,'Klotz 140'); g.mass((-15,168),(-15,288),-14,'120'); g.mass((20,-60),(20,400),-262,'Leiste 460')
    return g.out()
def schnitt():
    g=Svg(700,640,1.2,270,520)
    g.rect(198,-60,218,400,fill='#d9b77f'); g.rect(180,0,198,330,fill='#e9d0a3')
    g.poly([(0,0),(180,0),(180,330),(0,300)],fill='#faf0da',dash=True)
    g.rect(0,0,180,18,fill='#c79c6c'); g.rect(0,150,180,168,fill='#c79c6c'); g.rect(60,168,180,288,fill='#b4875a')
    for z,d in ((190,8),(212,6),(233,5),(252,4),(269,3)): g.rect(60,z-d/2,160,z+d/2,fill='#fff')
    for z in range(26,148,22):
        g.rect(10,z,178,z+10,fill='#e0b86a'); g.rect(166,z,170,z+10,fill='#7a5a35')
    g.poly([(-45,zd(-45)),(198,zd(198)),dach(198),dach(-45)],fill='#b98d5e')
    g.text(100,121+0,'','middle'); g.text(110,276,'Bohrung bis 100 tief, hinten zu','middle',11); g.text(90,-20,'Halme: offene Seite vorn, Knoten hinten','middle',11)
    g.mass((0,0),(180,0),-44,'180 tief'); g.mass((-45,zd(-45)),(0,zd(-45)),-60,'45'); g.mass((0,0),(0,300),22,'vorn 300'); g.mass((198,0),(198,330),-46,'hinten 330')
    g.mass((60,168),(180,168),12,'Klotz 120'); g.mass((0,168),(60,168),12,'60')
    return g.out()
def plan():
    g=Svg(700,420,.41,20,200)
    def platte(y,teile,name):
        g.oy=y; g.text(0,430,name,'start',13,bold=True); g.rect(0,0,800,400,fill='#f6ead0',dash=True)
        for t,pts,tx,ty,ma in teile:
            g.poly(pts); g.text(tx,ty,t,'middle',11); g.text(tx,ty-34,ma,'middle',11)
    g.ox=10; platte(230,[('Rückwand',[(0,0),(330,0),(330,360),(0,360)],165,200,'330 × 360'),
        ('Seite',[(334,0),(634,0),(664,180),(334,180)],490,100,'300/330 × 180'),('Seite',[(334,184),(634,184),(664,364),(334,364)],490,284,'300/330 × 180')],'Platte 1: 800 × 400')
    g.ox=365; platte(230,[('Boden',[(0,0),(324,0),(324,180),(0,180)],162,100,'324 × 180'),('Zwischenboden',[(0,184),(324,184),(324,364),(0,364)],162,284,'324 × 180'),
        ('Dach',[(328,0),(578,0),(578,400),(328,400)],453,220,'250 × 400')],'Platte 2: 800 × 400')
    return g.out()
def klotz():
    g=Svg(700,360,2.6,170,330)
    g.rect(0,0,140,120,fill='#c79c6c')
    for x,z,d in LOECHER: g.circ(x+155,z-168,d/2,'#4a2f16')
    for z,d in ((190,8),(212,6),(233,5),(252,4),(269,3)): g.text(146,z-168,f'{d} mm','start',12,dy=4)
    g.mass((0,0),(140,0),-16,'140'); g.mass((0,0),(0,120),24,'120'); g.mass((18,22),(40,22),-12,'22')
    return g.out()
baue(dict(
 titel='Insektenhotel für Wildbienen',
 einleitung='Ein offener Kasten mit Dach, gefüllt mit Schilfhalmen und einem gebohrten Hartholzklotz. 40 cm breit, 24 cm tief, 36 cm hoch (mit Leiste 46 cm). Alle Maße in Millimetern.',
 hinweise=['Hier nisten Wildbienen, die fast nie stechen. Sie brauchen Röhren, die vorn offen und hinten zu sind, ohne Splitter, und vor Regen geschützt.',
  'Nicht hineingehören: Zapfen, Stroh, Holzwolle, Lochziegel, Glasröhrchen. Darin brütet keine Wildbiene oder die Brut verpilzt. Holz nie mit Schutzmittel oder Farbe behandeln.',
  'Schilf im Röhricht darf vom 1. März bis 30. September nicht geschnitten werden, auch sonst nur abschnittsweise und mit Erlaubnis des Eigentümers. Eine Schilfrohrmatte aus dem Baumarkt geht genauso.'],
 titelbild=dict(az=-24,el=18),
 holz=[['Rückwand','1','330 hoch × 360','Leimholz 18 mm, 2 Platten 800 × 400'],['Seitenwände','2','180 tief, vorn 300, hinten 330','ebenso'],['Boden, Zwischenboden','2','324 × 180','ebenso'],['Dach','1','400 × 250','ebenso'],
   ['Aufhängeleiste','1','460 × 40 × 20','Leiste (Lärche oder Eiche)'],['Klotz','1','140 breit, 120 hoch, 120 tief','abgelagerte Esche, Buche oder Eiche'],['Schilfhalme','etwa 600','170 lang, 6 bis 12 dick','Röhricht im Winter oder Schilfmatte']],
 schrauben=[['4 × 35','2','5','Aufhängeleiste'],['4 × 45','24','30','Wände, Böden, Dach'],['5 × 60','2','4','Klotz']],
 ausserdem='Schleifpapier 80 und 120 · dünner Bindedraht · 2 Schrauben 5 × 60 oder 2 Nägel zum Aufhängen · nach Bedarf Gitter mit 3 cm Maschen.',
 werkzeug='Zollstock, Bleistift, Anschlagwinkel · Fuchsschwanz oder Feinsäge · scharfe Gartenschere · Akkuschrauber oder Handbohrer · Holzbohrer 3, 4, 5, 6, 8 mm, möglichst lang · Senker · 2 Schraubzwingen',
 handgriffe=['Anreißen','Sägen','Schilf schneiden','Hartholz bohren','Vorbohren und ansenken','Schrauben','Schleifen'],
 eigene={'Schilf schneiden':'Jeder Halm hat Knoten, dort ist er innen zu. Kurz hinter einem Knoten schneiden, dann 170 mm abmessen und vorn schneiden: hinten zu, vorn offen. Scharfe Schere, sonst splittert es. Halme mit Rissen oder Fransen aussortieren, sie verletzen die Flügel.',
  'Hartholz bohren':'Immer quer zur Faser bohren, also von der Rindenseite her, nie in die Sägefläche mit den Jahresringen: dort reißt das Holz und die Brut geht ein. Den Klotz einspannen, gerade bohren und den Bohrer mehrmals herausziehen, damit das Mehl mitkommt. Nicht durchbohren. Zwischen zwei Löchern mindestens so viel Holz stehen lassen, dass nichts reißt (hier 22 mm von Mitte zu Mitte).'},
 zeichnungen=[[('Ansicht von vorn',vorn(),'88%')],[('Der Klotz von vorn (Rindenseite)',klotz(),'88%','Lochmitten je 22 mm auseinander, jede zweite Reihe um 11 mm versetzt. Reihenhöhen über der Unterkante: 22, 44, 65, 84 und 101 mm.')],[('Schnitt von der Seite',schnitt(),'90%','Die linke Seitenwand ist weggedacht. Das Dach steht vorn 45 mm über und fällt nach vorn ab. Der Klotz sitzt 60 mm zurück, die Halme 6 bis 14 mm.')]],
 zuschnitt=zuschnitt([('Seitenwand, 2 Stück (Schräge oben)',[(0,0),(180,0),(180,330),(0,300)],[((0,0),(180,0),-14,'180'),((0,0),(0,300),24,'vorn 300'),((180,0),(180,330),-24,'hinten 330')],.55),
   brett('Rückwand',360,330,.55),brett('Boden und Zwischenboden, 2 Stück',324,180,.55),brett('Dach',400,250,.55),brett('Aufhängeleiste, 20 dick',460,40,1.0)]),
 schritte=[
  dict(titel='Anzeichnen und sägen',teile='Alle Teile aus zwei Platten.',svg=plan(),text=[
   'Die Teile wie im Bild anzeichnen, zwischen zwei Teilen 4 mm für den Sägeschnitt. Passt es knapp nicht, im Baumarkt zuschneiden lassen.',
   'Bei den Seitenwänden an einer Kante 300, an der anderen 330 mm abtragen und die Punkte verbinden: die Dachschräge.',
   'Sägen, Kanten schleifen. Die Aufhängeleiste auf 460 mm sägen.']),
  dict(titel='Aufhängeleiste an die Rückwand',teile='Rückwand, Leiste. 2 Schrauben 4 × 35.',schrauben=P2,blick=dict(az=-30),text=[
   'Die Leiste mitten auf die Außenseite der Rückwand legen, unten 60 mm und oben 70 mm Überstand.',
   'Von der Innenseite der Rückwand 2 Schrauben in die Leiste drehen, 60 und 270 mm über der Unterkante. Vorbohren und ansenken.']),
  dict(titel='Seitenwände anschrauben',teile='2 Seitenwände. 6 Schrauben 4 × 45.',schrauben=P3,blick=dict(az=145),text=[
   'Die Seitenwände hochkant stellen, die hohe Kante nach hinten, die Rückwand bündig anlegen.',
   'Von hinten je Seite 3 Schrauben (9 mm vom Rand; 40, 170 und 290 mm hoch) mit 3 mm vorbohren und eindrehen. Mit dem Winkel prüfen.']),
  dict(titel='Boden und Zwischenboden einsetzen',teile='2 Böden. 12 Schrauben 4 × 45.',schrauben=P4,blick=dict(az=-35,el=30),text=[
   'Den Boden unten bündig zwischen die Seiten schieben, von jeder Seite 2 Schrauben (40 und 140 mm hinter der Vorderkante), von hinten 2.',
   'Zwei Reststücke von 132 mm Länge auf den Boden stellen und den Zwischenboden darauflegen. So sitzt er gerade. Genauso festschrauben (Schraubenmitte 159 mm hoch).']),
  dict(titel='Klotz bohren und einsetzen',teile='Klotz. 2 Schrauben 5 × 60 von hinten.',schrauben=P5,blick=dict(az=-24,el=16),text=[
   'Die Löcher auf der Rindenseite (vorn) nach Zeichnung 2 anreißen und bohren: unten 8 mm, darüber 6, 5, 4 und 3 mm. So tief, wie der Bohrer reicht, höchstens 100 mm.',
   'Bohrmehl ausklopfen, den Bohrer noch einmal hin und her führen und die Vorderseite schleifen, bis kein Span mehr absteht.',
   'Den Klotz links auf den Zwischenboden an die Rückwand stellen und von hinten mit 2 Schrauben 5 × 60 festschrauben (Rückwand 5 mm, Klotz 3,5 mm vorbohren).'],
   ),
  dict(titel='Das Dach aufschrauben',teile='Dach. 6 Schrauben 4 × 45.',schrauben=P6,blick=dict(el=30),text=[
   'Das Dach auflegen: hinten bündig mit der Rückwand, vorn 45 mm Überstand, links und rechts je 20 mm.',
   'Je Seite 2 Schrauben in die Seitenwände (30 und 140 mm hinter der Vorderkante) und 2 in die Rückwand. Vorbohren und ansenken.']),
  dict(titel='Fest anbringen',teile='2 Schrauben 5 × 60 oder Nägel.',schrauben=P7,blick=dict(az=-20,el=14),text=[
   'Ein sonniger, regengeschützter Platz, die offene Seite nach Süden oder Südosten. Kräuterwiese oder blühender Garten in der Nähe.',
   'Die Leiste oben und unten fest an Wand oder Pfosten schrauben. Es darf nicht baumeln und soll nicht bodennah hängen.']),
  dict(titel='Mit Schilf füllen',teile='Etwa 600 Halme.',blick=dict(az=-24,el=16),text=[
   'Die Halme schneiden, siehe Handgriff. Je eine Handvoll mit Draht locker zusammenbinden, Knoten hinten.',
   'Die Bündel unten und rechts oben liegend einschieben und mit einzelnen Halmen nachstopfen, bis nichts mehr herausrutscht. Die offenen Enden zeigen nach vorn und bleiben unter dem Dach.',
   'Picken Vögel die Halme heraus: ein Gitter mit 3 cm Maschen etwa 20 cm davor spannen.',
   'Der Kasten bleibt das ganze Jahr draußen und wird nicht geputzt. In den verschlossenen Röhren wächst der Nachwuchs für das nächste Jahr.'])],
))
