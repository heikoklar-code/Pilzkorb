#!/usr/bin/env python3
"""Bauplan Kochlöffel aus frischem Holz."""
from bauplan import *
E=[(258+42*math.cos(a),29*math.sin(a)) for a in np.linspace(0,2*math.pi,41)[:-1]]
M=[(260+31*math.cos(a),20*math.sin(a)) for a in np.linspace(0,2*math.pi,33)[:-1]]
STIEL=[[(0,-9),(6,-13),(30,-11),(30,11),(6,13),(0,9)],[(30,-11),(190,-10),(190,10),(30,11)],[(190,-10),(220,-9),(220,9),(190,10)]]
UMRISS=[(0,9),(6,13),(30,11),(190,10),(216,9)]+[p for p in [(258+42*math.cos(a),29*math.sin(a)) for a in np.linspace(math.radians(160),math.radians(-160),40)]]+[(216,-9),(190,-10),(30,-11),(6,-13),(0,-9)]
def extr(poly,z0,z1,step,kind='holz'): add(step,prism('z',poly,z0,z1),kind)
# 1 Rundling halbiert, 3 Rohling grob, 5 fertig
def halb(x0,x1,r,step,kind='holz'): add(step,prism('x',[(r*math.cos(a),r*math.sin(a)) for a in np.linspace(math.pi,2*math.pi,17)],x0,x1),kind)
halb(-20,340,62,1,'holz2')
extr([(-20,-62),(340,-62),(340,62),(-20,62)],-34,0,2)
for poly in ([(-5,-17),(195,-16),(195,16),(-5,17)],[(195,-16),(215,-36),(215,36),(195,16)],[(215,-36),(305,-36),(305,36),(215,36)]): extr(poly,-28,0,3)
for s,k in ((4,'holz'),(5,'holz')):
    for p in STIEL: extr(p,-13,0,s,k)
    extr(E,-20,0,s,k); extr(M,0,.4,s,'dunkel')
def oben():
    g=Svg(700,220,2.1,30,110)
    g.poly(UMRISS); g.poly(M,fill='#c79c6c')
    g.mass((0,29),(300,29),14,'300'); g.mass((216,-29),(300,-29),-12,'Laffe 84'); g.mass((100,-10.5),(100,10.5),0,'21'); g.mass((300,-29),(300,29),-22,'58')
    g.mass((229,-20),(291,-20),-4,'Mulde 62'); g.mass((260,-20),(260,20),0,'40')
    return g.out()
def seitlich():
    g=Svg(700,160,2.1,30,60)
    pts=[(0,0),(216,0),(300,0),(296,-12),(280,-20),(240,-20),(218,-13),(0,-13)]
    g.poly(pts)
    g.poly([(229,0),(245,-11),(275,-11),(291,0)],fill='#fff',dash=True)
    g.mass((0,-13),(0,0),24,'13'); g.mass((258,-20),(258,0),0,'20'); g.mass((280,-11),(280,0),-16,'11 tief'); g.mass((250,-20),(250,-11),18,'9')
    return g.out()
def stamm():
    g=Svg(700,330,2.0,120,160)
    r=62
    g.circ(0,0,r,'#e9d0a3')
    for i in range(12,62,12):
        x,y=g.p(0,0); g.e.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{i*2}" fill="none" stroke="#a5754a"/>')
    g.circ(0,0,4,'#4a2f16'); g.text(0,-78,'1. durch das Mark spalten','middle',13,bold=True)
    (a,b),(c,d)=g.p(-72,0),g.p(72,0); g.e.append(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#b00" stroke-width="3"/>')
    g.ox=480; g.poly([(r*math.cos(a),r*math.sin(a)) for a in np.linspace(math.pi,2*math.pi,33)],fill='#e9d0a3')
    g.rect(-r,-12,r,0,fill='#e6b0a0'); g.text(0,-78,'2. das Mark ganz weghauen','middle',13,bold=True); g.text(0,-34,'rote Schicht: Abfall','middle',12)
    g.mass((-r,0),(r,0),34,'mindestens 120')
    return g.out()
def schnitte():
    g=Svg(700,260,2.1,30,130)
    g.poly(UMRISS); g.poly(M,fill='#c79c6c')
    pfeile(g,[(260,19,260,3,'',0,0),(260,-19,260,-3,'',0,0),(120,30,185,14,'',0,0),(290,48,230,36,'',0,0)])
    g.text(150,44,'Stiel: vom Ende zum Hals','middle',12); g.text(252,-44,'Mulde: quer zur Faser, von beiden Rändern zur Mitte','middle',12)
    return fertig(g)
ALLE=('holz','holz2','dunkel','keil')
def schritt(titel,teile,text,**k): return dict(titel=titel,teile=teile,text=text,neu=(),**k)
blick=dict(az=-18,el=48,H=700)
baue(dict(
 titel='Kochlöffel schnitzen',
 einleitung='Ein Löffel aus frisch geschlagenem Holz, 30 cm lang. Frisches Holz schneidet sich leicht, erst danach trocknet er. Alle Maße in Millimetern.',
 hinweise=['Gut geeignet: Birke, Ahorn, Kirsche, Buche, Linde. Nie Eibe (giftig), auch nicht Goldregen oder andere giftige Gehölze.',
  'Holz nur mit Erlaubnis schneiden, zum Beispiel aus dem eigenen Garten oder vom Förster.',
  'Beil und Messer sind scharf: Haltehand nie vor die Schneide. Ein Schnittschutzhandschuh ist sinnvoll. Kinder nur mit einem Erwachsenen.'],
 titelbild=dict(upto=5,nur=(5,),**blick), ohne_passung=ALLE,
 holz=[['Frisches Holz','1','Stammstück 12 bis 15 cm dick, 36 cm lang, ohne große Äste','Garten, Baumschnitt, Förster']],
 ausserdem='Schleifpapier 100, 150, 220 · lebensmittelechtes Leinöl oder Walnussöl · eine Papiertüte.',
 werkzeug='Säge · Beil (am besten ein kleines Handbeil) · Holzklotz als Unterlage · Schnitzmesser · Löffelmesser (gebogene Klinge) · Bleistift · Pappe für die Schablone',
 handgriffe=['Spalten','Sicher schnitzen','Mit dem Löffelmesser arbeiten','Schleifen'],
 eigene={'Spalten':'Das Holzstück auf den Klotz stellen, das Beil auf die Mitte (durch das Mark) setzen und mit einem Holzstück darauf schlagen. Nie das Holz mit der Hand festhalten, während das Beil darauf trifft.',
  'Sicher schnitzen':'Messer mit der Messerhand führen und mit dem Daumen der anderen Hand schieben, immer vom Körper weg. Beim Hauen mit dem Beil zeigt die Faust nach oben, die Haltehand bleibt über der Schlagstelle.',
  'Mit dem Löffelmesser arbeiten':'Den Löffel fest in der Haltehand, die Mulde nach oben. Quer zur Faser vom Rand zur Mitte schneiden und dabei das Handgelenk drehen. Dünne Späne, lieber viele kleine Schnitte.'},
 zeichnungen=[[('Löffel von oben',oben(),'100%'),('Löffel von der Seite (Längsschnitt)',seitlich(),'100%','Die Mulde ist 11 mm tief. Darunter bleiben 9 mm Holz, der Rand ist etwa 5 mm breit.')]],
 schritte=[
  schritt('Das Holz spalten und das Mark entfernen','Stammstück.',['Auf 36 cm sägen und der Länge nach genau durch das Mark spalten.','Auf der Spaltseite die Mitte mit dem Beil glatt abhauen, bis vom Mark nichts mehr zu sehen ist. Bliebe es drin, würde der Löffel reißen.'],svg=stamm(),breite='95%'),
  schritt('Glatte Fläche und Umriss','Halbholz mit glatter Kernseite.',['Die Kernseite ganz eben hauen. Sie wird die Oberseite des Löffels.','Aus Pappe eine Schablone nach Zeichnung 1 schneiden, auflegen (Stiel in Faserrichtung!) und mit Bleistift umfahren.'],blick=blick,nur=(2,)),
  schritt('Grob aushauen','Rohling.',['Rundherum außerhalb der Linie weghauen, 3 bis 5 mm stehen lassen. Am Hals Sägeschnitte bis kurz vor die Linie, dann reißt nichts aus.','Die Unterseite auf etwa 28 mm herunterhauen.'],blick=blick,nur=(3,)),
  schritt('Die Mulde ausheben','Löffelmesser.',['Zuerst die Mulde, solange der Rohling noch dick ist und gut in der Hand liegt.','Quer zur Faser von den Rändern zur Mitte, bis sie etwa 11 mm tief ist. Mit dem Finger die Wandstärke prüfen.'],svg=schnitte(),breite='95%'),
  schritt('Stiel und Unterseite fertig schnitzen','Fertige Form.',['Mit dem Schnitzmesser den Umriss bis zur Linie schneiden, den Stiel auf 13 mm dick und 21 mm breit bringen, die Kanten rund.','Die Unterseite der Laffe rund formen, bis Rand und Boden gleichmäßig dick sind.','Immer in Richtung der Faser: reißt sie ein, von der anderen Seite schneiden.'],blick=blick,nur=(5,)),
  schritt('Langsam trocknen, schleifen, ölen','Zehn Tage.',['Den Löffel in eine Papiertüte mit ein paar Spänen legen, etwa 10 Tage kühl und schattig. Jeden Tag kurz öffnen. Nicht auf die Heizung, sonst reißt er.','Trocken schleifen (100, 150, 220), dann mit Wasser anfeuchten, trocknen lassen und noch einmal fein schleifen.','Dünn einölen, eine Stunde einziehen lassen, Rest abwischen. Ölige Lappen ausgebreitet trocknen, sie können sich selbst entzünden.','Spülen mit heißem Wasser, nie in der Spülmaschine, ab und zu nachölen.'],blick=dict(az=25,el=40,H=700),nur=(5,))],
))
