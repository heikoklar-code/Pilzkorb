#!/usr/bin/env python3
"""Bauplan Naturteich (Zonen und Folie nach NABU)."""
from bauplan import *
from nurbild import titelbild
def schnitt(stufe=5):
    g=Svg(700,400,1.0,40,120)
    P=[(0,0),(80,-32),(160,-32),(200,-80),(260,-80),(300,-160),(380,-160),(440,-80),(500,-60),(620,0)]
    g.poly([(-20,0)]+P+[(640,0),(640,-200),(-20,-200)],fill='#b99a72')
    if stufe>=5:
        g.poly([(32,-13)]+P[1:9]+[(563,-13)],fill='#9ccbe0')
        for x in(90,115,140): g.poly([(x,-32),(x+4,-32),(x+9,25),(x+5,25)],fill='#6a9a3c',sw=.6)
    if stufe>=3:
        for (a,b),(c,d) in zip(P,P[1:]): g.poly([(a,b),(c,d),(c,d+5),(a,b+5)],fill='#222')
    if stufe>=4:
        for u,v,w in((85,-27,70),(205,-75,50),(305,-155,70),(445,-77,50)): g.rect(u,v,u+w,v+7,fill='#d8c9a3')
    if stufe>=6:
        g.rect(-10,5,30,14,fill='#999'); g.rect(590,5,630,14,fill='#999')
    g.text(120,45,'Sumpfzone, 20 cm tief, 50 cm breit','middle',12); g.text(230,-102,'flach, 50 cm','middle',12); g.text(340,-182,'tief, mindestens 100 cm','middle',12); g.text(540,-90,'flacher Ausstieg','middle',12)
    return g.out()
def oben():
    g=Svg(700,430,1.0,60,390)
    from math import cos,sin,pi
    def ei(rx,ry,cx,cy): return [(cx+rx*cos(t*pi/18),cy+ry*sin(t*pi/18)) for t in range(36)]
    g.poly(ei(270,180,290,180),fill='#c9e3b0'); g.poly(ei(215,140,300,180),fill='#b4d8ea'); g.poly(ei(110,75,320,180),fill='#6fa9c8')
    g.text(70,180,'Sumpf','middle',12); g.text(145,180,'flach','middle',12); g.text(320,180,'tief','middle',13,bold=True)
    g.mass((20,0),(560,0),-16,'etwa 4 m'); g.mass((0,0),(0,360),24,'etwa 3 m')
    return g.out()
titelbild(oben())
baue(dict(titel='Naturteich',
 einleitung='Ein Teich mit etwa 10 Quadratmetern Wasser, ohne Pumpe und ohne Fische. Er hat drei Stufen: Sumpfzone, flaches Wasser und eine tiefe Stelle.',
 hinweise=['Sicherheit: Kleine Kinder können schon in flachem Wasser ertrinken. Grundstück oder Teich absperren; als Besitzer haftest du.','Keine Fische einsetzen: Sie fressen Laich und Larven. Keine Tiere aus der Natur holen, sie kommen von selbst.','Vor dem Graben nach Leitungen fragen.'],
 matkopf='Material (Beispiel für etwa 4 × 3 m)',holz=[['Teichfolie EPDM, mindestens 1 mm','1','etwa 6 × 5 m (selbst nachmessen)','Teichbau-Handel'],['Sand oder Teichvlies als Schutz','1','etwa 1 m³ Sand oder 30 m² Vlies','Baustoffhandel'],['Sand-Kies ohne Kalk','nach Bedarf','etwa 1 m³','Baustoffhandel'],['Randsteine','nach Bedarf','flache Steine','keine Kalksteine'],['Sumpf- und Wasserpflanzen','15 bis 20','einheimisch','Gärtnerei']],
 werkzeug='Schnur oder Gartenschlauch · Spaten, Schaufel, Schubkarre · Wasserwaage mit langer Latte · Maßband · scharfes Messer · zweite Person',
 handgriffe=['Waagrecht messen','Die Folie messen'],
 eigene={'Waagrecht messen':'Pflöcke rund um den Rand einschlagen und mit Latte und Wasserwaage auf gleiche Höhe bringen. Sonst steht später auf einer Seite Folie frei.','Die Folie messen':'Ein Maßband längs durch die Grube legen, bis auf den Grund, an der längsten Stelle. 1 m dazugeben (50 cm Rand je Seite). Genauso quer an der breitesten Stelle.'},
 zeichnungen=[[('Ansicht von oben',oben(),'96%')],[('Schnitt durch den Teich',schnitt(6),'96%','Die Tiefe ist zur Deutlichkeit überhöht gezeichnet.')]],
 schritte=[
  dict(titel='Platz wählen und abstecken',teile='Schnur.',svg=oben(),text=['Sonnig, aber höchstens 6 bis 7 Stunden Sonne, nicht direkt unter Laubbäumen.','Die Form mit Schlauch oder Schnur auslegen.']),
  dict(titel='Ausheben',teile='Spaten, Wasserwaage.',svg=schnitt(2),text=['Von außen nach innen in Stufen graben: Sumpfzone 20 cm, dann 50 cm, in der Mitte mindestens 100 cm.','Überall noch 10 cm für die Schutzschicht tiefer graben.','Die unterste, magere Erde aus der Tiefe beiseitelegen, sie kommt später in den Teich. Den Rand waagrecht richten.']),
  dict(titel='Folie einlegen',teile='Sand oder Vlies, Folie.',svg=schnitt(3),text=['Steine und Wurzeln entfernen, Sand oder Vlies auslegen.','Folie messen und bestellen. Mit zwei Personen locker hineinlegen, Falten flach streichen, nicht straff ziehen.']),
  dict(titel='Substrat und Steine',teile='Magere Erde oder Sand-Kies.',svg=schnitt(4),text=['Keine Gartenerde und keinen Kompost: Sonst wuchern Algen.','Auf die Stufen Sand-Kies geben, an einer Seite ein flaches Ufer aus Kies als Ausstieg für Tiere.']),
  dict(titel='Füllen und bepflanzen',teile='Regenwasser, Pflanzen.',svg=schnitt(5),text=['Am besten mit Regenwasser langsam füllen.','Pflanzen nach Tiefe setzen: Sumpfdotterblume 5 bis 10 cm, Wasserminze 10 bis 20 cm, Tannenwedel 20 bis 50 cm.']),
  dict(titel='Rand fertigstellen und pflegen',teile='Randsteine.',svg=schnitt(6),text=['Folie erst abschneiden, wenn das Wasser voll ist und sich alles gesetzt hat. Den Folienrand senkrecht nach oben führen und unter Steinen verstecken, damit keine Erde das Wasser heraussaugt.','Im Herbst Laub abfischen. Bei Frost nicht auf das Eis schlagen.','Frösche und Molche kommen von allein, manchmal erst nach ein, zwei Jahren.'])]))
