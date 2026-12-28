#!/usr/bin/env python3
"""Bauplan Hummelkasten (Aufbau nach NABU, Außenmaße selbst festgelegt)."""
from bauplan import *
import math
add(2,box(0,436,0,18,18,268))
add(2,rund('y',218,82,10,-.6,0),'loch')
add(2,prism('x',[(-30,68),(0,68),(0,40)],188,248),'keil')
add(3,box(0,436,0,336,0,18),'holz2')
for x in(40,371): add(3,box(x,x+25,18,318,-25,0),'dunkel')
for x in(0,418):
    add(4,box(x,x+18,18,318,18,268))
add(4,box(0,436,318,336,18,268))
for x,s in((0,-1),(436,1)):
    for y in(100,230): add(4,rund('x',y,200,10,x-.6 if s<0 else x,x if s<0 else x+.6),'loch')
add(6,box(-32,468,-32,368,268,286),'dach0')
for y in(19,297): add(6,box(60,376,y,y+20,248,268),'dunkel')
P2=[((x,18,58),(0,1,0)) for x in(200,236)]
P3=[((x,y,0),(0,0,-1)) for x in(100,336) for y in(9,327)]+[((x,y,0),(0,0,-1)) for x in(9,427) for y in(90,250)]
P4=[((x,y,z),(s,0,0)) for x,s in((0,-1),(436,1)) for y in(9,327) for z in(60,220)]
P6=[((x,y,286),(0,0,1)) for x in(100,336) for y in(29,307)]
def innen():
    g=Svg(700,460,1.25,80,380)
    g.rect(0,0,436,18,fill='#c79c6c'); g.rect(0,18,18,268,fill='#f1ddb8'); g.rect(418,18,436,268,fill='#f1ddb8'); g.rect(-32,268,468,286,fill='#b98d5e')
    for x in(40,371): g.rect(x,-25,x+25,0,fill='#a07a54')
    for x in(92,314): g.rect(x,18,x+30,48,fill='#a07a54')
    g.rect(72,48,364,203,fill='#e6d2b0'); g.rect(74,50,362,120,fill='#efe0ad')
    g.rect(148,80,288,190,fill='#fdfdf7'); g.text(218,160,'Deckkasten mit Polsterwolle','middle',11); g.text(218,68,'Kleintierstreu, halb hoch','middle',11)
    g.rect(18,76,148,94,fill='#c9a06a'); g.circ(9,82,10,'#4a2f16'); g.text(83,104,'Papprohr 2 cm, max. 15 cm','middle',11)
    g.mass((0,-25),(436,-25),-20,'außen 436'); g.mass((0,18),(0,268),30,'Wände 250')
    return g.out()
T=[brett('Vorder- und Rückwand, 2 Stück',436,250,.5),brett('Seiten, 2 Stück',300,250,.5),brett('Boden',436,336,.45),brett('Deckel',500,400,.4)]
baue(dict(
 titel='Hummelkasten',
 einleitung='Holzkasten mit einer Nestkammer aus Karton für eine Hummelkönigin. Alle Maße in Millimetern.',
 hinweise=['Holz 18 mm, möglichst unbehandelt (Lärche, Kiefer, Eiche). Kein Sperrholz, keine Pressplatten.','Außen darf er mit Leinöl gestrichen werden, innen nicht.','Ein Volk zieht nicht immer ein. Das ist normal.'],
 holz=[['Vorder- und Rückwand','2','436 × 250','Brett 18 dick'],['Seiten','2','300 × 250','ebenso'],['Boden','1','436 × 336','Leimholz 18'],['Deckel','1','500 × 400','Leimholz 18'],['Füße','2','300 × 25 × 25','Leiste'],['Anschlagleisten Deckel','2','316 × 20 × 20','Leiste'],['Landekeil','1','60 lang, dreieckig 30 × 28','Restholz']],
 schrauben=[['4 × 40','24','30','Wände, Boden'],['4 × 30','6','10','Deckelleisten, Keil']],
 ausserdem='Pappkarton etwa 290 × 290 × 155 (Nestraum) · kleiner Karton etwa 140 × 140 × 110 (Deckkasten) · 4 Holzklötze 30 × 30 × 30 · Papprohr innen 2 cm, höchstens 15 cm · Polsterwolle (ungebleichte Baumwolle) · Kleintierstreu · feine Gaze · Dachpappe oder Blech.',
 werkzeug='Zollstock, Bleistift, Winkel · Säge · Akkuschrauber · Holzbohrer 3, 4,5 und 20 mm · Raspel · Tacker · Schere',
 handgriffe=['Anreißen','Sägen','Vorbohren und ansenken','Schrauben','Schleifen'],
 zeichnungen=[[('Schnitt durch den fertigen Kasten',innen(),'96%','Die Vorderwand ist weggedacht. Der Nestraum steht auf Klötzen mitten im Holzkasten, rundum bleibt Luft.')]],
 zuschnitt=zuschnitt(T),
 schritte=[
  dict(titel='Sägen',teile='Alle Holzteile.',svg=zuschnitt(T),text=['Anzeichnen, sägen, Außenkanten brechen. Innenflächen rau lassen.']),
  dict(titel='Flugloch und Landekeil',teile='Vorderwand, Keil. 2 Schrauben 4 × 30.',schrauben=P2,nur={2},text=['Loch mit 20 mm mitten in die Breite bohren, Lochmitte 64 mm über der Unterkante der Wand.','Den dreieckigen Keil außen direkt unter das Loch setzen, gerade Seite nach oben, und von innen verschrauben.']),
  dict(titel='Boden auf Füße',teile='Boden, 2 Füße, Vorderwand. 8 Schrauben 4 × 40.',schrauben=P3[:4],blick=dict(el=18),text=['Die zwei Leisten unter den Boden schrauben, so bleibt er trocken.','Die Vorderwand bündig auf die vordere Bodenkante stellen und von unten verschrauben.']),
  dict(titel='Seiten und Rückwand',teile='2 Seiten, Rückwand. Schrauben 4 × 40.',schrauben=P4,text=['Vorher in jede Seite 2 Lüftungslöcher mit 20 mm bohren, oben, und innen Gaze davor tackern.','Seiten zwischen Vorder- und Rückwand setzen, durch Vorder- und Rückwand verschrauben, dann auch von unten durch den Boden.']),
  dict(titel='Die Nestkammer einrichten',teile='Kartons, Klötze, Rohr, Streu, Polsterwolle.',svg=innen(),text=['4 Klötze auf den Boden, den großen Karton mittig daraufstellen und halb hoch mit Kleintierstreu füllen.','Papprohr leicht schräg vom Flugloch in den Karton führen.','Den kleinen Karton (unten offen) mittig in die Streu drücken. Das Rohr durch einen senkrechten Schlitz hineinführen, den Schlitz mit Polsterwolle stopfen.','Deckkasten mit Polsterwolle füllen und schließen. Außen rundum abkleben, damit er hält.']),
  dict(titel='Deckel',teile='Deckel, 2 Leisten. 4 Schrauben 4 × 30.',schrauben=P6,text=['Die Leisten unter den Deckel schrauben, so dass sie innen an Vorder- und Rückwand anliegen. Er bleibt abnehmbar.','Oben Dachpappe oder Blech auflegen, mit Überstand, und bei Wind mit einem Stein beschweren.']),
  dict(titel='Aufstellen',teile='Der fertige Kasten.',blick=dict(el=18),text=['Ab März, bevor die Königinnen suchen: im Halbschatten auf den Boden, leicht erhöht auf zwei Steinen.','Flugloch nach Osten oder Südosten, freier Anflug, kein Platz an dem sich Nässe sammelt.','Nicht öffnen, wenn Hummeln ein- und ausfliegen. Im Spätherbst reinigen.'])]))
