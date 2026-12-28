#!/usr/bin/env python3
"""Bauplan Florfliegen-Quartier (Maße nach LBV München)."""
from bauplan import *
zt=lambda y:300-y*26/300
for x in(0,320): add(2,prism('x',[(0,0),(300,0),(300,274),(0,300)],x,x+20))
add(2,prism('x',[(300,0),(320,0),(320,zt(320)),(300,274)],0,340))
def lamelle(yc,zc):
    u=(.7071*30,.7071*30); n=(-.7071*7.5,.7071*7.5)
    return prism('x',[(yc+a*u[0]+b*n[0],zc+a*u[1]+b*n[1]) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],20,320)
VORN=[(28,30+47*i) for i in range(6)]; UNTEN=[(80+47*i,28) for i in range(5)]
for y,z in VORN: add(3,lamelle(y,z),'holz2')
for y,z in UNTEN: add(4,lamelle(y,z),'holz2')
add(5,prism('x',[(-80,zt(-80)),(320,zt(320)),(320,zt(320)+20),(-80,zt(-80)+20)],0,340),'dach0')
P2=[((x,320,z),(0,1,0)) for x in(10,330) for z in(40,140,240)]
P3=[((x,y,z),(s,0,0)) for y,z in VORN for x,s in((0,-1),(340,1))]
P4=[((x,y,z),(s,0,0)) for y,z in UNTEN for x,s in((0,-1),(340,1))]
P5=[((x,y,zt(y)+20),(0,.086,1)) for x in(10,330) for y in(40,260)]
def seite():
    g=Svg(700,520,1.2,160,450)
    g.poly([(0,0),(300,0),(300,274),(0,300)],fill='#faf0da',dash=True)
    g.poly([(300,0),(320,0),(320,zt(320)),(300,274)],fill='#e9d0a3')
    for y,z in VORN+UNTEN:
        u=21.2; n=5.3
        g.poly([(y-u+n,z-u-n),(y+u+n,z+u-n),(y+u-n,z+u+n),(y-u-n,z-u+n)],fill='#c79c6c')
    g.poly([(-80,zt(-80)),(320,zt(320)),(320,zt(320)+20),(-80,zt(-80)+20)],fill='#b98d5e')
    g.mass((0,0),(300,0),-30,'Seite 300 tief'); g.mass((0,0),(0,300),34,'vorn 300'); g.mass((320,0),(320,274),-30,'hinten 274'); g.mass((-80,zt(-80)+20),(0,zt(0)+20),24,'80')
    return g.out()
T=[brett('Rückwand',340,274,.6),('Seite, 2 Stück',[(0,0),(300,0),(300,274),(0,300)],[((0,0),(300,0),-12,'300'),((0,0),(0,300),24,'300'),((300,0),(300,274),-24,'274')],.55),brett('Dach',340,400,.45),brett('Lamelle, 11 Stück, 15 dick',300,60,1)]
baue(dict(
 titel='Florfliegen-Quartier',
 einleitung='Kasten mit schrägen Lamellen und Stroh, in dem Florfliegen überwintern. Ihre Larven fressen im Sommer Blattläuse. Alle Maße in Millimetern.',
 hinweise=['Außen mit umweltfreundlicher, wetterfester roter Farbe streichen: Rot zieht Florfliegen an.','Innen nur trockenes Stroh oder Naturholzwolle.'],
 holz=[['Rückwand','1','340 × 274','Brett 20 dick'],['Seiten','2','300 tief, vorn 300, hinten 274','ebenso'],['Dach','1','340 × 400','Brett oder wetterfeste Platte, 20'],['Lamellen','11','300 × 60 × 15','Leisten']],
 schrauben=[['4 × 35','6 + 4','12','Rückwand und Dach'],['4 × 35','22','25','Lamellen, je Ende eine']],
 ausserdem='Rote Farbe, Pinsel · Stroh · wenn das Stroh sehr fein ist: Draht mit 1 cm Maschen (300 × 600) und Krampen.',
 werkzeug='Zollstock, Bleistift, Winkel · Säge · Akkuschrauber · Holzbohrer 2 und 4 mm · Senker · Pinsel · 2 Zwingen',
 handgriffe=['Anreißen','Sägen','Vorbohren und ansenken','Schrauben','Schleifen'],
 zeichnungen=[[('Schnitt von der Seite',seite(),'92%','Die Lamellen stehen 45 Grad schräg, vorn (6 Stück) und unten (5 Stück), etwa 47 mm von Mitte zu Mitte. So kommt kein Regen hinein.')]],
 zuschnitt=zuschnitt(T),
 schritte=[
  dict(titel='Sägen und streichen',teile='Alle Teile.',svg=zuschnitt(T),text=['Alle Teile anzeichnen und sägen. Die Seiten sind vorn höher als hinten.','Alle außen sichtbaren Flächen rot streichen und trocknen lassen.']),
  dict(titel='Seiten an die Rückwand',teile='Rückwand, 2 Seiten. 6 Schrauben.',schrauben=P2,blick=dict(az=145),text=['Seiten außen bündig an die Rückwand legen, unten gleich.','Vorbohren und von hinten verschrauben.']),
  dict(titel='Die vorderen Lamellen',teile='6 Lamellen, 12 Schrauben.',schrauben=P3,blick=dict(az=-50),text=['Auf den Seiten innen anzeichnen: Mitte jeder Lamelle 28 mm hinter der Vorderkante, 30 mm über unten, dann alle 47 mm höher.','Jede Lamelle schräg einsetzen (vorn tief, hinten hoch) und von außen mit einer Schraube je Seite zunächst nur leicht anziehen.','Vorbohren mit 2 mm, sonst spaltet die dünne Leiste.']),
  dict(titel='Die Lamellen im Boden',teile='5 Lamellen, 10 Schrauben.',schrauben=P4,blick=dict(az=-50,el=40),text=['Genauso unten: Mitte 28 mm über der Unterkante, die erste 80 mm hinter vorn, dann alle 47 mm.','Wenn alle sitzen und gleich schräg stehen, die Schrauben festziehen. Eine Schraube je Ende hält die Schräge durch die Klemmung; wer sicher gehen will, gibt je Ende einen Tropfen Holzleim dazu.']),
  dict(titel='Füllen und Dach aufsetzen',teile='Stroh, Dach. 4 Schrauben.',schrauben=P5,text=['Den Kasten locker, aber vollständig mit trockenem Stroh füllen.','Dach auflegen: vorn 80 mm Überstand, hinten bündig. Vorbohren und verschrauben.']),
  dict(titel='Aufstellen',teile='Der fertige Kasten.',blick=dict(el=14),text=['Bis spätestens September in 1,5 bis 2 m Höhe an Pfahl oder Wand, bei Obstbäumen und Sträuchern.','Die offene Seite weg von der Hauptwindrichtung (meist also nicht nach Westen).','Im Frühjahr hängen lassen. Das Stroh bei Bedarf im Sommer erneuern, wenn keine Tiere darin sind.'])]))
