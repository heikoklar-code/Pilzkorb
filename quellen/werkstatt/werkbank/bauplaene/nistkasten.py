#!/usr/bin/env python3
"""Bauplan Nistkasten für Höhlenbrüter (Meisen)."""
from bauplan import *
# x = Breite, y = Tiefe (vorn = 0), z = Höhe (Unterkante Seitenwand = 0)
S=30/158; A=math.atan(S); n_=(0,-math.sin(A),math.cos(A))
def zd(y): return 250+S*y                       # Oberkante Seitenwand = Unterseite Dach
def dach(y,o=18): return (y-math.sin(A)*o, zd(y)+math.cos(A)*o)
add(3,box(-88,88,158,176,0,280))                 # Rückwand
add(3,box(-20,20,176,196,-60,340),'holz2')       # Aufhängeleiste
for s in (-1,1): add(4,prism('x',[(0,0),(158,0),(158,280),(0,250)],*sorted((s*70,s*88))))
add(5,box(-70,70,18,158,5,23),'holz2')
for x in (-45,45):
    for y in (45,130): add(5,rund('z',x,y,3,23,23.6),'loch')
add(6,box(-69,69,0,18,5,247),'keil')
add(6,rund('y',0,212,16,-.6,0),'loch')
add(7,prism('x',[(-45,zd(-45)),(176,zd(176)),dach(176),dach(-45)],-100,100),'dach0')
# Schrauben je Schritt: (Punkt am Kopf, Richtung nach außen)
X=lambda s:(s,0,0); Y=(0,1,0)
P3=[((0,158,z),(0,-1,0)) for z in (60,230)]
P4=[((s*79,176,z),Y) for s in (-1,1) for z in (30,140,250)]
P5=[((s*40,176,14),Y) for s in (-1,1)]+[((s*88,y,14),X(s)) for s in (-1,1) for y in (50,125)]
P6=[((s*88,9,232),X(s)) for s in (-1,1)]+[((88,9,40),X(1))]
P7=[((s*79,*dach(y)),n_) for s in (-1,1) for y in (25,125)]+[((s*50,*dach(167)),n_) for s in (-1,1)]
def vorn():
    g=Svg(700,620,1.3,350,520)
    g.rect(-20,-60,20,340,fill='#d9b77f')
    g.rect(-88,0,88,280,fill='#f1ddb8'); g.rect(-70,5,70,23,dash=True,fill='none')
    g.rect(-69,5,69,247,fill='#e4c795')
    g.rect(-100,zd(-45),100,dach(-45)[1]+3,fill='#b98d5e')
    g.circ(0,212,16,'#4a2f16')
    for s in (-1,1): g.circ(s*78,232,3,'#888')
    g.circ(78,40,3,'#888')
    g.mass((-69,70),(69,70),0,'138'); g.mass((-88,0),(88,0),-42,'176 außen'); g.mass((-100,262),(100,262),62,'Dach 200')
    g.mass((-88,5),(-88,247),30,'Vorderwand 242'); g.mass((100,23),(100,212),-12,'189 Boden bis Lochmitte'); g.mass((20,-60),(20,340),-150,'Leiste 400')
    g.text(30,196,'Loch 32','start',12)
    return g.out()
def schnitt():
    g=Svg(700,640,1.3,300,530)
    g.rect(176,-60,196,340,fill='#d9b77f'); g.rect(158,0,176,280,fill='#e9d0a3')
    g.poly([(0,0),(158,0),(158,280),(0,250)],fill='#faf0da',dash=True)
    g.rect(0,5,18,247,fill='#e4c795'); g.rect(18,5,158,23,fill='#c79c6c')
    g.poly([(-45,zd(-45)),(176,zd(176)),dach(176),dach(-45)],fill='#b98d5e')
    g.rect(0,196,18,228,fill='#fff')
    for z in (170,156,142,128): g.rect(15,z,18,z+3,fill='#7a5a35')
    g.circ(9,232,3,'#888'); g.circ(9,40,3,'#888')
    g.text(34,230,'Drehschraube','start',11); g.text(34,38,'Verschlussschraube','start',11); g.text(34,142,'Kletterrillen','start',11)
    g.mass((0,0),(158,0),-52,'Seitenwand 158 tief'); g.mass((18,60),(158,60),0,'140 innen'); g.mass((-45,zd(-45)),(0,zd(-45)),-66,'45')
    g.mass((0,0),(0,250),22,'vorn 250'); g.mass((176,0),(176,280),-58,'hinten 280'); g.mass((100,23),(100,196),0,'173 bis Loch')
    return g.out()
def brettplan():
    g=Svg(700,300,.44,20,220)
    g.text(0,268,'Brett 18 dick, 200 breit (Länge 2 m kaufen)','start',13,bold=True)
    x=0
    teile=[('Rückwand',280,176),('Seite links',280,158),('Seite rechts',280,158),('Vorderwand',242,138),('Dach',225,200),('Boden',140,140)]
    g.rect(0,0,1500,200,fill='#f6ead0',dash=True)
    for name,l,b in teile:
        if name.startswith('Seite'): g.poly([(x,0),(x+250,0),(x+280,158),(x,158)])
        else: g.rect(x,0,x+l,b)
        g.text(x+l/2,b/2+6,name,'middle',11); g.text(x+l/2,b/2-22,f'{l} × {b}','middle',11)
        x+=l+4
    g.mass((0,0),(1451,0),-22,'zusammen etwa 1450')
    return g.out()
def lochplan():
    g=Svg(700,430,1.35,200,370)
    g.rect(-69,0,69,242,fill='#e4c795'); g.circ(0,207,16,'#4a2f16')
    g.mass((-69,0),(-69,207),24,'207'); g.mass((-69,0),(69,0),-18,'138'); g.text(24,207,'32 mm','start',12)
    for z in (165,151,137,123): g.rect(-45,z,45,z+3,fill='#7a5a35')
    g.text(0,96,'Rillen: auf der Innenseite!','middle',11); g.text(0,262,'Vorderwand','middle',13,bold=True)
    g.ox=480; g.oy=300
    g.rect(-70,0,70,140,fill='#c79c6c')
    for x in (-45,45):
        for y in (27,112): g.circ(x,y,3,'#4a2f16')
    g.mass((-70,0),(70,0),-18,'140'); g.mass((-70,27),(-45,27),-8,'25'); g.mass((-70,0),(-70,27),30,'27'); g.mass((-70,0),(-70,112),56,'112')
    g.text(0,152,'Boden, 4 Löcher 6 mm','middle',13,bold=True)
    return g.out()
baue(dict(
 titel='Nistkasten für Meisen',
 einleitung='Kasten mit schrägem Dach und Vorderwand zum Aufklappen. 14 × 14 cm Innenfläche, Flugloch 32 mm, etwa 40 cm hoch mit Aufhängeleiste. Alle Maße in Millimetern.',
 hinweise=['Flugloch 32 mm: Kohlmeise, Feldsperling. 26 bis 28 mm: Blaumeise, Tannenmeise. 32 bis 34 mm: Haussperling, Trauerschnäpper.',
  'Holz unbehandelt und sägerau, 18 mm dick (Lärche, Eiche oder Fichte). Innen nie streichen. Keine Sitzstange: sie hilft nur Nesträubern.',
  'Aufgehängt wird im Herbst. Dann dient der Kasten im Winter schon als Schlafplatz. Kinder sägen und bohren nur zusammen mit einem Erwachsenen.'],
 holz=[['Rückwand','1','176 × 280','aus einem Brett 18 × 200, 2 m'],['Seitenwände','2','158 tief, vorn 250, hinten 280','ebenso'],['Vorderwand','1','138 × 242','ebenso'],['Boden','1','140 × 140','ebenso'],['Dach','1','200 × 225','ebenso'],['Aufhängeleiste','1','400 × 40 × 20','Leiste (Lärche oder Eiche)']],
 schrauben=[['4 × 35','2','5','Aufhängeleiste'],['4 × 40','3','5','Vorderwand (Drehen, Verschließen)'],['4 × 45','18','25','Wände, Boden, Dach']],
 ausserdem='Schleifpapier Körnung 80 · zum Aufhängen: kräftiger Draht und ein Stück alter Gartenschlauch, oder 2 Nägel aus Aluminium.',
 werkzeug='Zollstock, Bleistift, Anschlagwinkel · Fuchsschwanz oder Feinsäge · Akkuschrauber oder Handbohrer mit Schraubendreher · Holzbohrer 3, 4,5 und 6 mm · Forstnerbohrer oder Lochsäge 32 mm · Senker · Holzraspel · 2 Schraubzwingen',
 handgriffe=['Anreißen','Sägen','Das Flugloch bohren','Vorbohren und ansenken','Schrauben','Schleifen'],
 eigene={'Das Flugloch bohren':'Lochmitte ankreuzen und das Brett mit der Zwinge auf ein Restholz spannen. Den Forstnerbohrer (ein breiter Bohrer für runde Löcher) senkrecht ansetzen und langsam bohren, bis seine Spitze unten herauskommt. Dann das Brett umdrehen und von der anderen Seite fertig bohren. So reißt nichts aus. Den Rand rundum glatt raspeln.'},
 zeichnungen=[[('Ansicht von vorn',vorn(),'78%')],[('Schnitt von der Seite',schnitt(),'84%','Die linke Seitenwand ist weggedacht. Das Dach fällt nach vorn ab, so läuft der Regen vom Flugloch weg nach vorn über den Überstand. Die Vorderwand dreht sich oben um zwei Schrauben, unten klappt sie nach außen auf.')]],
 zuschnitt=zuschnitt([brett('Rückwand',280,176,.75),brett('Vorderwand',242,138,.75),brett('Dach',225,200,.75),brett('Boden',140,140,.75),brett('Aufhängeleiste, 20 dick',400,40),('Seitenwand, 2 Stück (Schräge oben)',[(0,0),(158,0),(158,280),(0,250)],[((0,0),(158,0),-14,'158'),((0,0),(0,250),24,'vorn 250'),((158,0),(158,280),-24,'hinten 280')],.75)]),
 schritte=[
  dict(titel='Anzeichnen und sägen',teile='Alle Teile aus dem Brett, die Leiste extra.',svg=brettplan(),text=[
   'Die sechs Teile nacheinander auf dem Brett anzeichnen. Zwischen zwei Teilen 4 mm Platz für den Sägeschnitt lassen.',
   'Bei den Seitenwänden links 250, rechts 280 mm abtragen und die beiden Punkte mit einer geraden Linie verbinden: die Dachschräge. Die zweite Seite ist das Spiegelbild, also gleich sägen und später umdrehen.',
   'Sägen, dann alle Kanten leicht brechen. Die Flächen rau lassen, daran halten sich die Vögel fest.',
   'Die Teile beschriften: Rückwand, links, rechts, vorn, Boden, Dach.']),
  dict(titel='Flugloch, Kletterrillen und Ablauflöcher',teile='Vorderwand und Boden.',svg=lochplan(),text=[
   'Auf der Vorderwand die Lochmitte anzeichnen: in der Breite genau mitten, 207 mm über der Unterkante. Loch mit 32 mm bohren.',
   'Auf die Innenseite unter dem Loch 4 bis 5 flache Rillen quer sägen oder raspeln, etwa 3 mm tief. Daran klettern die Jungen später zum Ausgang.',
   'In den Boden 4 Löcher mit 6 mm bohren, je 25 mm von den Seiten. Dadurch läuft Nässe ab.']),
  dict(titel='Aufhängeleiste an die Rückwand',teile='Rückwand, Leiste. 2 Schrauben 4 × 35.',schrauben=P3,blick=dict(az=-30),text=[
   'Die Leiste hinten mitten auf die Rückwand legen. Sie steht oben 60 mm und unten 60 mm über.',
   'Die Rückwand liegt mit der Innenseite nach oben. 2 Löcher mitten durchbohren (60 und 230 mm über der Unterkante), ansenken und mit 4 × 35 in die Leiste schrauben.']),
  dict(titel='Die Seitenwände an die Rückwand',teile='2 Seitenwände. 6 Schrauben 4 × 45.',schrauben=P4,blick=dict(az=145),text=[
   'Eine Seitenwand hochkant stellen, die hohe Kante nach hinten. Die Rückwand so anlegen, dass die Außenflächen bündig sind und beide unten gleich abschließen.',
   'Von hinten durch die Rückwand 3 Schrauben 4 × 45 in die Seitenwand drehen (9 mm vom Rand, 30, 140 und 250 mm hoch). Vorbohren mit 3 mm.',
   'Die zweite Seitenwand genauso. Innen sind es jetzt 140 mm Breite.']),
  dict(titel='Den Boden einsetzen',teile='Boden. 6 Schrauben 4 × 45.',schrauben=P5,blick=dict(az=-40,el=45),text=[
   'Den Boden zwischen die Seitenwände an die Rückwand schieben, 5 mm über deren Unterkante. So tropft Regen an den Wänden ab, ohne in den Boden zu ziehen. Ein 5 mm dickes Leistchen als Abstand darunterlegen.',
   'Von hinten 2 Schrauben, von jeder Seite 2 Schrauben eindrehen (14 mm über der Unterkante, vorbohren).',
   'Vorn bleibt genau Platz für die Vorderwand: 18 mm.']),
  dict(titel='Die Vorderwand zum Aufklappen einbauen',teile='Vorderwand. 3 Schrauben 4 × 40.',schrauben=P6,blick=dict(az=-55),text=[
   'Die Vorderwand zwischen die Seiten setzen, unten bündig mit dem Boden (5 mm über den Seitenkanten). Oben bleibt Luft bis zum Dach.',
   'Drehschrauben: in jede Seitenwand 232 mm hoch und 9 mm hinter der Vorderkante ein 4,5-mm-Loch bohren, in die Vorderwand nur mit 3 mm. Je 1 Schraube eindrehen. Die Wand muss sich unten nach außen schwenken lassen.',
   'Verschluss: rechts unten (40 mm hoch) genauso vorbohren und eine dritte Schraube eindrehen. Zum Reinigen wird nur diese eine herausgedreht.']),
  dict(titel='Das Dach aufschrauben',teile='Dach. 6 Schrauben 4 × 45.',schrauben=P7,text=[
   'Das Dach auflegen: hinten bündig mit der Rückwand, vorn 45 mm Überstand, links und rechts gleich weit.',
   'Je Seite 2 Schrauben in die Oberkante der Seitenwände (25 und 125 mm hinter der Vorderkante) und 2 in die Oberkante der Rückwand. Mit 3 mm vorbohren, ansenken.',
   'Prüfen, ob die Vorderwand sich noch öffnen lässt.']),
  dict(titel='Aufhängen und pflegen',teile='Der fertige Kasten.',blick=dict(el=16),text=[
   'Im Herbst 2 bis 3 m hoch aufhängen, das Flugloch nach Osten oder Südosten, im Halbschatten. Der Kasten hängt gerade oder leicht nach vorn, nie nach hinten, sonst läuft Regen hinein.',
   'An einem Baum: Draht durch ein Loch in der Leiste, über einen Ast, und unter dem Draht ein Stück Schlauch, damit die Rinde nicht einschneidet. An einer Wand oder einem Pfahl: durch die überstehenden Enden der Leiste festschrauben.',
   'Zwischen zwei Kästen für die gleiche Art etwa 10 m Abstand. Katzen und Marder dürfen nicht herankommen.',
   'Nach der Brutzeit, ab September: Verschlussschraube lösen, altes Nest herausnehmen, mit Bürste und klarem Wasser reinigen. Keine Putzmittel.'])],
))
