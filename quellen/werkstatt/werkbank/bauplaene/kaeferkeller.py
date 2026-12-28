#!/usr/bin/env python3
"""Bauplan Käferkeller (nach BUND Naturschutz und Naturgarten e.V.)."""
from bauplan import *
from nurbild import titelbild
def schnitt(holz=True):
    g=Svg(700,420,2.2,240,250)
    g.poly([(-100,0),(-50,0),(-50,-60),(50,-60),(50,0),(100,0),(100,-80),(-100,-80)],fill='#b99a72')
    g.rect(-50,-60,50,-50,fill='#b0aa9e')
    for i,x in enumerate(range(-42,43,17) if holz else []):
        g.rect(x-7,-50,x+7,45+(i%3)*12,fill=('#8a6a48','#a07a54','#785840')[i%3])
    for x,y in(() if not holz else ((-34,-30),(-8,-10),(18,-35),(34,5),(-20,25),(8,30))): g.circ(x,y,4,'#c79c6c')
    g.mass((-50,0),(50,0),74*2.2,'etwa 100 cm'); g.mass((-50,-60),(-50,0),34,'50 bis 60'); g.mass((50,0),(50,69),-90,'50 bis 100')
    g.text(62,-55,'Schotter, nur bei Lehmboden','start',12)
    return g.out()
def stecken():
    g=Svg(700,420,2.6,350,370)
    g.circ(0,60,62,'#a9845c')
    for x,y,r in((-28,75,18),(8,85,20),(34,62,16),(-36,40,14),(-4,52,22),(22,30,17),(-18,24,13),(2,108,12),(-44,62,9),(44,86,9),(8,14,10)):
        g.circ(x,y,r,'#c79c6c'); g.circ(x,y,r*.55,'#d9b77f')
    g.text(0,130,'Von oben: dicke Stämme dicht an dicht, Lücken mit Ästen, Rinde und Häcksel','middle',13)
    return g.out()
titelbild(schnitt())
baue(dict(titel='Käferkeller aus Totholz',
 einleitung='Eine Grube voll eingegrabenem Holz. Das Holz wird langsam morsch und ernährt Käferlarven, zum Beispiel Balkenschröter und mit Glück den Hirschkäfer.',
 hinweise=['Hirschkäfer brauchen Jahre: Die Larven leben bis zu 8 Jahre im Holz. Er kommt nur, wenn er in der Gegend schon lebt.','Nur Holz aus dem eigenen Garten oder mit Erlaubnis. Totholz im Wald liegen lassen. Keine Hirschkäfer fangen oder umsetzen, sie sind geschützt.'],
 matkopf='Material',holz=[['Stammstücke, am besten Eiche','8 bis 12','etwa 100 cm lang, 15 bis 30 cm dick','Baumschnitt, Förster'],['Äste, Zweige, Rinde','1 Schubkarre','Laubholz','Garten'],['Holzhäcksel und Laub','2 Eimer','unbehandelt','Garten'],['Schotter (nur bei Lehm)','1 Eimer','grob','Baustoffhandel']],
 werkzeug='Spaten, Schaufel, Spitzhacke · Säge · feste Handschuhe · zweite Person',
 handgriffe=['Schwere Stämme tragen'],
 eigene={'Schwere Stämme tragen':'Zu zweit, aus den Knien heben, den Rücken gerade halten. Dicke Stämme rollen statt tragen.'},
 zeichnungen=[[('Schnitt durch die Grube',schnitt(),'96%')],[('Blick von oben',stecken(),'96%')]],
 schritte=[
  dict(titel='Platz wählen',teile='Spaten.',svg=stecken(),text=['Halbschattig, ungestört, keine Senke, in der Wasser steht.','Etwa 1 × 1 m abstecken.']),
  dict(titel='Ausheben',teile='Grube.',svg=schnitt(False),text=['50 bis 60 cm tief graben (etwa knietief).','Bei Lehm unten einen Eimer Schotter einfüllen. Steht das Wasser hoch, das Holz nicht eingraben, sondern als Haufen aufstapeln.']),
  dict(titel='Holz einstellen',teile='Stammstücke.',svg=schnitt(),text=['Stämme senkrecht dicht an dicht hineinstellen. Sie ragen 50 bis 100 cm heraus, unterschiedlich hoch.','Auf Standfestigkeit prüfen.']),
  dict(titel='Lücken füllen',teile='Äste, Rinde, Häcksel, Laub.',svg=stecken(),text=['Alle Hohlräume fest ausstopfen und etwas Aushub dazwischen rieseln lassen.','Den übrigen Aushub an der Sonnenseite anschütten und bepflanzen.']),
  dict(titel='Pflegen',teile='Der fertige Käferkeller.',svg=schnitt(),text=['In Ruhe lassen, nicht umgraben.','Wenn das Holz zusammensackt, alle paar Jahre neue Stücke nachlegen.'])]))
