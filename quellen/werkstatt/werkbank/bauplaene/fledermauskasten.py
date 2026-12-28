#!/usr/bin/env python3
"""Bauplan Fledermaus-Flachkasten (Maße nach BUND Lemgo, Keilform der Seiten selbst festgelegt)."""
from bauplan import *
zr=lambda y:440+y*10/45
add(3,prism('x',[(45,0),(65,0),(65,zr(65)),(45,450)],-125,125))
add(3,box(-20,20,65,85,-60,520),'holz2')
for a,b in((-125,-105),(105,125)): add(4,prism('x',[(25,100),(45,100),(45,450),(0,440)],a,b))
add(5,prism('x',[(5,100),(25,100),(0,440),(-20,zr(-20))],-125,125),'keil')
add(6,prism('x',[(-55,zr(-55)),(65,zr(65)),(65,zr(65)+20),(-55,zr(-55)+20)],-160,160),'dach0')
P3=[((0,85,z),(0,1,0)) for z in(30,420)]
P4=[((s*115,65,z),(0,1,0)) for s in(-1,1) for z in(140,290,420)]
P5=[((s*115,5-(z-100)*25/335.6,z),(0,-1,-.07)) for s in(-1,1) for z in(130,270,405)]
P6=[((s*115,20,zr(20)+20),(0,-.22,.975)) for s in(-1,1)]+[((s*70,54,zr(54)+20),(0,-.22,.975)) for s in(-1,1)]
def seite():
    g=Svg(700,640,1.0,300,570)
    g.rect(65,-60,85,520,fill='#d9b77f'); g.poly([(45,0),(65,0),(65,zr(65)),(45,450)],fill='#e9d0a3')
    g.poly([(25,100),(45,100),(45,450),(0,440)],fill='#faf0da',dash=True)
    g.poly([(5,100),(25,100),(0,440),(-20,zr(-20))],fill='#e4c795')
    g.poly([(-55,zr(-55)),(65,zr(65)),(65,zr(65)+20),(-55,zr(-55)+20)],fill='#b98d5e')
    g.mass((25,100),(45,100),-24,'Spalt 20'); g.mass((45,0),(45,100),-120,'Anflugbrett 100'); g.mass((0,440),(45,440),40,'oben 45'); g.mass((65,0),(65,450),-70,'Rückwand 450'); g.mass((5,100),(-20,440),-40,'Vorderwand 350')
    return g.out()
baue(dict(
 titel='Fledermauskasten (Flachkasten)',
 einleitung='Flacher Kasten für Fledermäuse, die in Spalten schlafen. Unten ein Spalt von 2 cm zum Hineinklettern, darunter ein raues Anflugbrett. Alle Maße in Millimetern.',
 hinweise=['Holz unbehandelt und sägerau, 20 mm (Fichte, Tanne oder Lärche). Innen nie streichen, keine Holzschutzmittel: Fledermäuse sind sehr empfindlich.',
  'Innenflächen rau oder mit Rillen quer, sonst finden die Tiere keinen Halt.','Alle Fledermäuse sind geschützt. Ist der Kasten bewohnt: nicht öffnen, nicht anleuchten.'],
 holz=[['Rückwand','1','250 × 450','Brett 20 × 250, 2 m'],['Vorderwand','1','250 × 350','ebenso'],['Seiten','2','350/340 lang, oben 45, unten 20 breit','ebenso'],['Dach','1','320 × 120','ebenso'],['Aufhängeleiste','1','580 × 40 × 20','Leiste'],['Dachpappe','1','340 × 140','Rest reicht']],
 schrauben=[['4 × 35','2','5','Leiste'],['4 × 40','16','20','Wände und Dach']],
 ausserdem='Dachpappe und kurze Pappnägel · zum Aufhängen 2 Alu-Nägel (Baum) oder 2 Stahlnägel (Wand).',
 werkzeug='Zollstock, Bleistift, Winkel · Fuchsschwanz · Akkuschrauber · Holzbohrer 3 und 4,5 mm · Senker · Raspel · Hammer',
 handgriffe=['Anreißen','Sägen','Rillen für die Krallen','Vorbohren und ansenken','Schrauben'],
 eigene={'Rillen für die Krallen':'Auf den Innenseiten alle 2 cm eine flache Rille quer sägen, 2 bis 3 mm tief. Die Säge flach führen und an einem festgeklemmten Leistchen als Anschlag entlang.'},
 zeichnungen=[[('Schnitt von der Seite',seite(),'80%','Eine Seitenwand ist weggedacht. Oben ist der Kasten 45 mm tief, nach unten wird er enger bis auf 20 mm.')]],
 zuschnitt=zuschnitt([brett('Rückwand',250,450,.5),brett('Vorderwand',250,350,.5),brett('Dach',320,120,.7),('Seite, 2 Stück',[(0,0),(350,0),(340,45),(0,20)],[((0,0),(350,0),-12,'350'),((0,0),(0,20),24,'20'),((350,0),(340,45),-24,'45')],1.0)]),
 schritte=[
  dict(titel='Anzeichnen und sägen',teile='Alle Teile.',svg=zuschnitt([brett('Rückwand',250,450,.5),brett('Vorderwand',250,350,.5),brett('Dach',320,120,.7)]),text=['Teile auf dem Brett anzeichnen, 4 mm für den Sägeschnitt lassen.','Die Seiten schräg zuschneiden: an einem Ende 45 mm breit, am anderen 20 mm.','Kanten nur leicht brechen, die Flächen rau lassen.']),
  dict(titel='Rillen sägen',teile='Rückwand und Vorderwand, Innenseiten.',svg=seite(),text=['Rückwand: die ganze Innenseite bis ganz unten alle 2 cm quer einritzen, auch das Anflugbrett.','Vorderwand: Innenseite genauso.','Sägemehl ausbürsten.']),
  dict(titel='Aufhängeleiste an die Rückwand',teile='Rückwand, Leiste. 2 Schrauben 4 × 35.',schrauben=P3,blick=dict(az=150),text=['Leiste hinten mittig auflegen, oben 70 mm und unten 60 mm Überstand.','Zweimal vorbohren, ansenken, verschrauben.']),
  dict(titel='Seiten an die Rückwand',teile='2 Seiten. 6 Schrauben 4 × 40.',schrauben=P4,blick=dict(az=150),text=['Das schmale Ende (20 mm) kommt nach unten, 100 mm über der Unterkante der Rückwand.','Außen bündig anlegen und von hinten verschrauben.']),
  dict(titel='Vorderwand aufschrauben',teile='Vorderwand. 6 Schrauben 4 × 40.',schrauben=P5,text=['Vorderwand auf die Seiten legen, unten bündig mit den Seiten.','Verschrauben. Unten bleibt ein Spalt von 20 mm: mit dem Zollstock nachmessen. Keine Fuge an den Seiten offen lassen, sonst zieht es.']),
  dict(titel='Dach aufsetzen',teile='Dach. 4 Schrauben 4 × 40, Dachpappe.',schrauben=P6,text=['Dach hinten bis an die Leiste schieben, links und rechts 35 mm Überstand.','Verschrauben, dann die Dachpappe auflegen und an den Rändern festnageln.','Nägel dürfen innen nicht herausschauen.']),
  dict(titel='Aufhängen',teile='Der fertige Kasten.',blick=dict(el=12),text=['Mindestens 3 m hoch, besser 5 m, an Haus oder Baum, sonnig bis halbschattig.','Darunter muss der Anflug frei sein, keine Äste davor, keine Lampe in der Nähe.','Am besten mehrere Kästen in verschiedene Richtungen. Geduld: Es kann ein Jahr oder länger dauern.','Arbeiten auf der Leiter nur zu zweit.'])]))
