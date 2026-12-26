#!/usr/bin/env python3
"""Bauplan Zander-Rähmchen nageln und drahten."""
from bauplan import *
# Rähmchen in der x-z-Ebene, y = Breite des Holzes
S=(-1,1); DRAHT=(40,80,120,160)
add(3,box(-238.5,238.5,0,22,210,220))
for s in S: add(3,box(*sorted((s*200,s*210)),0,22,10,210),'holz2')
add(3,box(-210,210,0,22,0,10))
for i,z in enumerate(DRAHT):
    add(4,stab((-214,11,10+z),(214,11,10+z),1.1,5),'metall')
    for s in S: add(4,rund('x',11,10+z,2.5,*sorted((s*210,s*210.4))),'loch')
P=[((x,11,220),(0,0,1)) for x in (-205,-200,200,205)]+[((x,11,0),(0,0,-1)) for x in (-205,205)]
def vorn(draht=True):
    g=Svg(700,420,1.15,350,330)
    g.rect(-238.5,210,238.5,220,fill='#e4c795'); g.rect(-210,0,210,10,fill='#e4c795')
    for s in S: g.rect(min(s*200,s*210),10,max(s*200,s*210),210,fill='#d9b77f')
    for z in (DRAHT if draht else ()):
        (a,b),(c,d)=g.p(-210,10+z),g.p(210,10+z); g.e.append(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#666" stroke-width="1.5"/>')
    g.mass((-238.5,220),(238.5,220),14,'Oberträger 477'); g.mass((-210,0),(210,0),-16,'außen 420'); g.mass((-200,60),(200,60),0,'innen 400'); g.mass((-238.5,210),(-210,210),-10,'Ohr 28,5')
    g.mass((210,0),(210,220),-56,'220'); g.mass((200,10),(200,210),-34,'200')
    for a,bb,t in ((0,40,'40'),(40,80,'40'),(80,120,'40'),(120,160,'40')): g.mass((-200,10+a),(-200,10+bb),-22,t)
    return g.out()
def teile():
    return zuschnitt([brett('1 Oberträger (10 dick × 22 breit)',477,22,1.0),brett('2 Seitenteile (10 dick × 22 breit)',200,22,1.0),brett('1 Unterträger (10 dick × 22 breit)',420,22,1.0)])
def nageln():
    g=Svg(700,340,3.0,120,160)
    g.rect(-30,0,40,10,fill='#e4c795'); g.rect(0,-60,10,0,fill='#d9b77f')
    pfeile(g,[(8,45,3,-20,'',0,0),(-2,45,3,-10,'',0,0)])
    g.text(90,18,'zwei Nägel leicht schräg, wie ein V','start',13); g.text(90,4,'Nagel 1,4 × 30 mm','start',12)
    return fertig(g)
def schritt(titel,teil,text,**k): return dict(titel=titel,teile=teil,text=text,**k)
baue(dict(
 titel='Zander-Rähmchen nageln und drahten',
 einleitung='Ein Rähmchen für die Zanderbeute: außen 420 × 220 mm, Oberträger 477 mm. Darin bauen die Bienen ihre Wabe. Alle Maße in Millimetern.',
 hinweise=['Zuerst klären, welches Maß im eigenen Volk oder beim Imkerverein läuft. Rähmchen und Beuten müssen dieselben Maße haben.',
  'Bienenhaltung muss beim Veterinäramt angemeldet werden.'],
 titelbild=dict(upto=4,az=-25,el=14), ohne_passung=('holz','holz2','metall','loch'),
 holz=[['Oberträger','1','477 × 22 × 10','Linde oder Fichte, gehobelt'],['Seitenteile','2','200 × 22 × 10','ebenso'],['Unterträger','1','420 × 22 × 10','ebenso'],['Draht','1','Edelstahldraht 0,4 mm, etwa 2 m','Imkereibedarf']],
 ausserdem='Nägel 1,4 × 30 mm (8 Stück, 2 je Ecke) · wasserfester Holzleim (D3) · 2 kleine Stifte 1 × 15 mm zum Festlegen des Drahts · 4 Abstandhalter 13 mm aus dem Imkereibedarf (je Seite 2, wechselseitig).',
 werkzeug='Zollstock, Bleistift, Winkel · Hammer · Vorstecher (Ahle) oder 1,5-mm-Bohrer · Zange · Seitenschneider',
 handgriffe=['Schräg nageln','Draht spannen'],
 eigene={'Schräg nageln':'Die Nägel etwas schräg gegeneinander einschlagen, dann halten sie viel besser. In dünnes Holz mit der Ahle vorstechen, sonst spaltet es.',
  'Draht spannen':'Den Draht am ersten Stift mehrmals umwickeln und den Stift einschlagen. Zickzack durch die Löcher führen, jeden Zug nacheinander mit der Zange straffen. Er soll beim Zupfen hell klingen. Am zweiten Stift festlegen.'},
 zeichnungen=[[('Das Rähmchen von vorn',vorn(),'100%','Die Drähte liegen in der Mitte der 22 mm breiten Seitenteile.'),('So wird genagelt (vergrößert)',nageln(),'90%')]],
 zuschnitt=teile(),
 schritte=[
  schritt('Teile bereitlegen','4 Teile.',['Oberträger, Unterträger und zwei Seitenteile nebeneinanderlegen. Kanten brechen.','In jedes Seitenteil mittig 4 Löcher für den Draht stechen: 40, 80, 120 und 160 mm vom unteren Ende.'],svg=teile(),breite='82%'),
  schritt('Leimen','Holzleim.',['Die Stirnflächen der Seitenteile dünn mit Leim bestreichen.'],svg=vorn(False),breite='95%'),
  schritt('Nageln','8 Nägel.',['Die Teile rechtwinklig zusammenstellen: Oberträger oben, Seitenteile 400 mm auseinander, Unterträger unten.','Je Ecke 2 Nägel leicht schräg, von oben durch den Oberträger und von unten durch den Unterträger. Winkel prüfen.','Die Abstandhalter oben an die Seitenteile stecken oder nageln: so hängen die Rähmchen später mit 35 mm von Mitte zu Mitte.'],schrauben=P,blick=dict(az=-20,el=18)),
  schritt('Draht durchziehen und spannen','Draht, 2 Stifte.',['Den Draht durch die 8 Löcher hin und her führen und wie oben beschrieben spannen.','Die Enden kurz abschneiden. Dann kann die Mittelwand (eine Wachsplatte) eingelegt und mit dem Draht verschmolzen werden.'],blick=dict(az=0,el=4),nur=(3,4))],
))
