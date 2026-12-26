#!/usr/bin/env python3
"""Bauplan Frühbeet mit altem Fenster als Deckel."""
from bauplan import *
# x = Breite, y = Tiefe (vorn/Süden = 0), z = Höhe (Unterkante = 0)
S=(-1,1); A=math.atan(100/756); n_=(0,-math.sin(A),math.cos(A))
for sx in S:
    add(2,box(*sorted((sx*406,sx*466)),24,84,0,200),'holz2')
    add(2,box(*sorted((sx*406,sx*466)),696,756,0,285),'holz2')
add(2,box(-490,490,0,24,0,200)); add(2,box(-490,490,756,780,0,200))
add(3,box(-490,490,756,780,200,300))
for x in (-150,150): add(3,box(x-20,x+20,736,756,130,270),'dunkel')
for s in S:
    add(4,box(*sorted((s*466,s*490)),24,756,0,200))
    add(5,prism('x',[(24,200),(756,200),(756,297),(24,203)],*sorted((s*466,s*490))))
    add(5,box(*sorted((s*446,s*466)),240,280,130,228),'dunkel'); add(5,box(*sorted((s*446,s*466)),520,560,160,262),'dunkel')
add(6,box(-490,490,-20,0,175,215),'holz2')
add(7,box(-466,466,24,756,0,70),'erde')
def fz(y,o): return (y-math.sin(A)*o, 200+100*y/756+math.cos(A)*o)   # Fenster liegt schräg
def fen(y0,y1,x0,x1,o0,o1,kind):
    add(8,prism('x',[fz(y0,o0),fz(y1,o0),fz(y1,o1),fz(y0,o1)],x0,x1),kind)
fen(1,61,-500,500,0,32,'holz'); fen(734,794,-500,500,0,32,'holz')
for x0,x1 in ((-500,-440),(440,500),(-20,20)): fen(61,734,x0,x1,0,32,'holz')
fen(61,734,-440,-20,12,18,'glas'); fen(61,734,20,440,12,18,'glas')
P2=[((sx*436,0,z),(0,-1,0)) for sx in S for z in (50,150)]+[((sx*436,780,z),(0,1,0)) for sx in S for z in (50,150)]
P3=[((sx*436,780,z),(0,1,0)) for sx in S for z in (230,270)]+[((x,736,z),(0,-1,0)) for x in (-150,150) for z in (160,245)]
P4=[((sx*490,y,z),(sx,0,0)) for sx in S for y in (54,726) for z in (50,150)]
P5=[((s*446,260,z),(-s,0,0)) for s in S for z in (160,212)]+[((s*446,540,z),(-s,0,0)) for s in S for z in (180,240)]+[((s*490,726,250),(s,0,0)) for s in S]
P6=[((x,-20,188),(0,-1,0)) for x in (-400,0,400)]
def oben():
    g=Svg(700,560,.62,350,500)
    g.rect(-490,0,490,24,fill='#e4c795'); g.rect(-490,756,490,780,fill='#e4c795'); g.rect(-490,-20,490,0,fill='#d9b77f')
    for s in S:
        g.rect(min(s*466,s*490),24,max(s*466,s*490),756,fill='#e9d0a3')
        for y in (24,696): g.rect(min(s*406,s*466),y,max(s*406,s*466),y+60,fill='#c79c6c')
        for y in (240,520): g.rect(min(s*446,s*466),y,max(s*446,s*466),y+40,fill='#a07a54')
    for x in (-150,150): g.rect(x-20,736,x+20,756,fill='#a07a54')
    g.mass((-490,780),(490,780),18,'980'); g.mass((490,0),(490,780),-24,'780'); g.mass((-466,400),(466,400),0,'932 innen'); g.mass((0,24),(0,756),0,'732')
    g.mass((-406,24),(-466,24),10,'60')
    g.text(0,-70,'vorn (Süden)','middle',13,bold=True)
    return g.out()
def seite():
    g=Svg(700,380,.75,70,310)
    g.rect(0,0,24,200,fill='#e4c795'); g.rect(756,0,780,200,fill='#e4c795'); g.rect(756,200,780,300,fill='#e4c795')
    g.rect(24,0,756,200,fill='#f1ddb8'); g.poly([(24,200),(756,200),(756,297),(24,203)],fill='#e4c795'); g.rect(-20,175,0,215,fill='#d9b77f')
    g.poly([fz(1,0),fz(794,0),fz(794,32),fz(1,32)],fill='#cfe0e4')
    g.text(400,100,'Seitenbrett 200'); g.text(520,225,'Keil','middle',12)
    g.mass((0,0),(780,0),-20,'780'); g.mass((0,0),(0,200),46,'vorn 200'); g.mass((780,0),(780,300),-30,'hinten 300'); g.mass((756,200),(756,297),12,'97')
    g.text(330,305,'Fenster liegt mit etwa 7,5° schräg')
    return g.out()
def zu():
    return zuschnitt([brett('Vorn und hinten unten, 2 Stück (24 × 200)',980,200,.5),brett('Seite, 2 Stück (24 × 200)',732,200,.5),brett('Hinten oben, 1 Stück (24 × 100)',980,100,.5),
        ('Keile: 1 Brett 732 × 100 schräg durchsägen',[(0,0),(732,0),(732,100),(0,100)],[((0,100),(732,100),10,'732'),((0,0),(0,100),22,'100')],.6),
        brett('Eckpfosten, 2 × 200 und 2 × 285 (60 × 60)',285,60,1.0),brett('Anschlagleiste (20 × 40)',980,40,.5),brett('Laschen, zusammen 6 Stück (20 × 40), 100 bis 140 lang',140,40,1.0)])
def keil():
    g=Svg(700,240,.75,70,160)
    g.rect(0,0,732,100,fill='#f1ddb8'); g.poly([(0,3),(732,97),(732,100),(0,6)],fill='#b00')
    g.text(500,30,'Keil 1'); g.text(200,75,'Keil 2 (gedreht)')
    g.mass((0,0),(732,0),-18,'732'); g.mass((0,0),(0,3),30,'3'); g.mass((732,0),(732,97),-18,'97')
    return g.out()
baue(dict(
 titel='Frühbeet mit altem Fenster',
 einleitung='Ein Holzkasten ohne Boden, hinten höher als vorn, mit einem alten Fenster als Deckel. Außen 98 × 78 cm, vorn 20, hinten 30 cm hoch. Passt zu einem Fenster von etwa 100 × 80 cm. Alle Maße in Millimetern.',
 hinweise=['Zuerst das Fenster besorgen und messen. Hat es andere Maße: Kasten 2 cm kleiner als das Fenster bauen, die Höhen bleiben.',
  'Holz unbehandelt: Lärche oder Douglasie, 24 mm sägerau. Keine Spanplatte, keine Teerpappe.',
  'Alte Fenster: Kitt und Farbe aus der Zeit vor den 1990er Jahren können Asbest oder Blei enthalten. Nicht schleifen, nicht abkratzen. Glas nur zu zweit tragen.'],
 titelbild=dict(el=28),
 holz=[['Bretter 24 × 200','4','2 × 980 und 2 × 732','2 Bretter je 2 m'],['Brett 24 × 100','2','980 und 732 (für 2 Keile)','1 Brett 2 m'],['Eckpfosten 60 × 60','4','2 × 200, 2 × 285','Kantholz 1 m'],['Leiste 20 × 40','7','980 (1×), 100 (4×), 140 (2×)','Leiste 2 m'],['Fenster','1','etwa 1000 × 800','Trödel, Wertstoffhof'],['Lüftungsklotz','1','Holzrest 100 × 60 × 40','aus Resten']],
 schrauben=[['5 × 60','22','30','Bretter an die Pfosten'],['4 × 40','15','20','Laschen und Anschlagleiste']],
 ausserdem='Nach Wunsch: Wühlmausgitter (Maschen 13 mm) 1 × 1 m · Thermometer · für das warme Beet: frischer Pferdemist mit Stroh, etwa 2 Schubkarren.',
 werkzeug='Zollstock, Bleistift, Anschlagwinkel · Fuchsschwanz · Akkuschrauber · Holzbohrer 3, 4, 5 mm · Senker · 2 Schraubzwingen · Wasserwaage · Spaten',
 handgriffe=['Anreißen','Sägen','Schräg durchsägen','Vorbohren und ansenken','Schrauben','Schleifen'],
 eigene={'Schräg durchsägen':'Auf dem schmalen Brett links 3 mm, rechts 97 mm über der Unterkante anzeichnen und beide Punkte mit einer langen geraden Leiste verbinden. Das Brett fest einspannen und flach an der Linie entlang sägen, lange ruhige Züge. So entstehen aus einem Stück zwei gleiche Keile.'},
 zeichnungen=[[('Kasten von oben (ohne Fenster)',oben(),'90%'),('Ansicht von der Seite mit Fenster',seite(),'90%','Die Anschlagleiste vorn hält das Fenster fest, damit es nicht abrutscht.')]],
 zuschnitt=zu(),
 schritte=[
  dict(titel='Zusägen und die Keile schneiden',teile='Alle Bretter und Pfosten.',svg=keil(),text=[
   'Alle Teile nach der Zuschnittseite anreißen und gerade absägen.',
   'Aus dem 732 mm langen Stück des schmalen Bretts die zwei Keile sägen (rote Linie).',
   'Alle Kanten leicht schleifen.']),
  dict(titel='Vorder- und Rückwand an die Pfosten',teile='2 Bretter 980, 4 Pfosten. 8 Schrauben 5 × 60.',schrauben=P2,blick=dict(el=28),text=[
   'Zwei kurze Pfosten (200) auf den Tisch legen, das Brett darauf. Die Pfosten liegen 24 mm vom Brettende entfernt, dort kommt später das Seitenbrett hin.',
   'Je Ende 2 Schrauben 5 × 60 durch das Brett in den Pfosten (50 und 150 mm hoch), mit 3,5 mm vorbohren.',
   'Die Rückwand genauso mit den zwei langen Pfosten (285), unten bündig.']),
  dict(titel='Die Rückwand erhöhen',teile='Brett 980 × 100, 2 Laschen 140. 8 Schrauben.',schrauben=P3,blick=dict(az=-20,el=28),text=[
   'Das schmale Brett oben auf die Rückwand stellen und mit 5 × 60 an die Pfosten schrauben (230 und 270 mm hoch).',
   'Innen zwei Laschen über die Fuge setzen (je 150 mm links und rechts der Mitte) und mit je 2 Schrauben 4 × 40 verschrauben.']),
  dict(titel='Die Seitenbretter anschrauben',teile='2 Bretter 732. 8 Schrauben 5 × 60.',schrauben=P4,text=[
   'Vorder- und Rückwand aufstellen, ein zweiter hält sie. Das Seitenbrett dazwischen an die Pfosten legen.',
   'Je Ende 2 Schrauben 5 × 60 (30 mm neben dem Brettende, 50 und 150 mm hoch). Die zweite Seite genauso, dann die Diagonalen messen.']),
  dict(titel='Die Keile aufsetzen',teile='2 Keile, 4 Laschen 100. 8 Schrauben 4 × 40, 2 Schrauben 5 × 60.',schrauben=P5,blick=dict(el=36),text=[
   'Jeden Keil auf ein Seitenbrett stellen, die hohe Seite hinten.',
   'Innen zwei Laschen über die Fuge halten und mit je 2 Schrauben 4 × 40 verschrauben (eine ins Brett, eine in den Keil).',
   'Hinten 1 Schraube 5 × 60 von außen durch den Keil in den langen Pfosten.']),
  dict(titel='Die Anschlagleiste',teile='Leiste 980. 3 Schrauben 4 × 40.',schrauben=P6,text=[
   'Die Leiste vorn außen so anschrauben, dass sie 15 mm über die Vorderwand hinaussteht.',
   'Vorbohren, je eine Schraube in der Mitte und 400 mm links und rechts davon.']),
  dict(titel='Aufstellen und füllen',teile='Kasten, Erde.',blick=dict(el=42),text=[
   'Ein sonniger, windgeschützter Platz. Die niedrige Seite zeigt nach Süden. Boden lockern und ebnen, Kasten mit der Wasserwaage quer ausrichten.',
   'Gegen Wühlmäuse das Gitter unterlegen und am Kasten hochbiegen.',
   'Einfach: 15 bis 20 cm lockere, gute Erde einfüllen.',
   'Warm, wie früher: 40 cm tief ausgraben, 20 cm frischen Pferdemist mit Stroh einfüllen und festtreten, darauf 20 cm Erde. Erst säen, wenn die erste große Hitze vorbei ist (unter 25 Grad in der Erde).']),
  dict(titel='Das Fenster auflegen und lüften',teile='Fenster, Lüftungsklotz.',blick=dict(el=28),text=[
   'Das Fenster mit dem Rahmen auf die Ränder legen, vorn gegen die Anschlagleiste.',
   'Scheint die Sonne, den Klotz hinten unterlegen, auch bei kühler Luft: unter Glas wird es schnell zu heiß. Am Abend wieder schließen.',
   'In kalten Nächten eine alte Decke oder Strohmatte darüber.'])],
))
