#!/usr/bin/env python3
"""Bauplan Schnur aus Brennnesseln."""
from bauplan import *
def seil(n=260,phase=0,x0=0,l=600):
    return [(x0+l*i/n,6*math.cos(i/n*l/28*math.pi+phase),6*math.sin(i/n*l/28*math.pi+phase)) for i in range(n+1)]
for ph in (0,math.pi):
    pts=seil(phase=ph)
    for p,q in zip(pts,pts[1:]): add(6,stab(p,q,5.6,7),'schnur' if ph else 'stroh')
def linie(g,pts,farbe,w):
    g.e.append(f'<polyline fill="none" stroke="{farbe}" stroke-width="{w}" stroke-linecap="round" points="'+' '.join('%.1f,%.1f'%g.p(*p) for p in pts)+'"/>')
def pf(g,liste):
    pfeile(g,[(*q,'',0,0) for q in liste])
def ernte():
    g=Svg(700,300,1.0,40,260)
    for i,x in enumerate((60,130,200)):
        linie(g,[(x,0),(x+8*(i-1),220)],'#6d8f3e',6)
        for y in range(70,220,32):
            for s in (-1,1): g.poly([(x+8*(i-1)*y/220,y),(x+s*28+8*(i-1)*y/220,y+6),(x+s*16+8*(i-1)*y/220,y-12)],fill='#7fa34a')
    linie(g,[(420,0),(420,230)],'#6d8f3e',7)
    g.rect(395,110,445,150,fill='#d9b77f'); g.text(455,128,'Hand mit Handschuh','start',13)
    pf(g,[(420,225,420,160)]); g.text(455,190,'Blätter nach unten abstreifen','start',13)
    g.text(130,250,'im Spätsommer, lange Stängel','middle',13)
    return fertig(g)
def roesten():
    g=Svg(700,300,1.0,60,260)
    g.rect(0,0,560,150,fill='#d7c9a5'); g.rect(6,6,554,130,fill='#c6dde3')
    for i in range(8):
        linie(g,[(30,35+i*11),(530,33+i*11)],'#7a8f4a',5)
    for x in (100,280,460): g.circ(x,120,22,'#a8a294')
    g.text(280,175,'Stängel ganz unter Wasser, Steine halten sie unten','middle',14)
    g.text(280,200,'2 bis 4 Wochen, ab der ersten Woche alle paar Tage prüfen','middle',13)
    return g.out()
def trocknen():
    g=Svg(700,300,1.0,60,270)
    linie(g,[(0,230),(560,230)],'#6e4a28',9)
    for x in range(30,551,26): linie(g,[(x,225),(x+8,30)],'#8c8a4a',5)
    g.text(280,250,'luftig aufhängen oder an eine Wand lehnen, bis sie knacken','middle',14)
    return g.out()
def klopfen():
    g=Svg(700,320,1.0,60,260)
    g.rect(0,0,560,30,fill='#c79c6c')
    for i in range(5): linie(g,[(20,36+i*5),(540,36+i*5)],'#8c8a4a',4)
    g.poly([(230,85),(330,85),(330,165),(230,165)],fill='#b4875a'); g.rect(330,110,460,135,fill='#d9b77f')
    pf(g,[(280,230,280,172)])
    g.text(280,-30,'auf einem Brett mit einem Rundholz klopfen: kurze Schläge, weiter von Ende zu Ende','middle',13)
    return fertig(g)
def abziehen():
    g=Svg(700,300,1.0,60,200)
    linie(g,[(0,40),(300,40)],'#d8c59a',16); linie(g,[(300,40),(330,40),(380,50)],'#d8c59a',7)
    for d in (0,14,28): linie(g,[(300,40),(380,70+d),(560,90+d)],'#9aa45c',3)
    g.text(150,-5,'holziger Kern (bricht in Stücke)','middle',13); g.text(470,160,'Faserstreifen abziehen','middle',13)
    pf(g,[(420,60,500,70)])
    return fertig(g)
def drehen():
    g=Svg(700,460,1.0,40,420)
    def bild(ox,oy,txt,k):
        g.ox,g.oy=ox,oy
        g.rect(-10,-10,180,130,fill='#f6ead0')
        if k==1:
            linie(g,[(20,50),(60,60),(150,95)],'#a9884e',7); linie(g,[(20,50),(60,40),(150,15)],'#6e5a32',7); g.circ(20,50,12,'#b4875a')
        if k==2:
            linie(g,[(20,50),(60,60),(150,95)],'#a9884e',7); linie(g,[(20,50),(60,40),(150,15)],'#6e5a32',7); g.circ(20,50,12,'#b4875a')
            for x in (95,115,135): linie(g,[(x,78+(x-95)*.4),(x+10,96+(x-95)*.4)],'#b00',2)
            pf(g,[(125,115,155,100)])
        if k==3:
            linie(g,[(20,50),(55,58),(95,30),(150,15)],'#a9884e',7); linie(g,[(20,50),(55,42),(95,72),(150,95)],'#6e5a32',7); g.circ(20,50,12,'#b4875a'); pf(g,[(130,110,130,75),(130,-2,130,28)])
        if k==4:
            a=[(x,50+9*math.sin(x/9)) for x in range(20,151,3)]; b=[(x,50-9*math.sin(x/9)) for x in range(20,151,3)]
            linie(g,a,'#a9884e',8); linie(g,b,'#6e5a32',8); g.circ(20,50,12,'#b4875a')
        g.text(85,-28,txt,'middle',12)
    bild(30,160,'1. Bündel in der Mitte festhalten',1); bild(380,160,'2. oberen Strang von dir weg drehen',2)
    bild(30,390,'3. dann zu dir hin über den anderen legen',3); bild(380,390,'4. so weiter: die Schnur entsteht',4)
    return fertig(g)
def schritt(titel,teile,text,**k): return dict(titel=titel,teile=teile,text=text,**k)
baue(dict(
 titel='Schnur aus Brennnesseln',
 einleitung='Feste Schnur aus dem Stängel der Großen Brennnessel, wie man sie früher machte. Aus etwa 30 langen Stängeln werden einige Meter (grober Richtwert).',
 hinweise=['Schneide nur eine Handvoll: Raupen vieler Schmetterlinge brauchen die Brennnesseln.',
  'Lange Handschuhe und lange Ärmel beim Ernten. Nach dem Trocknen brennen die Stängel nicht mehr.',
  'Ergibt eine Schnur für den Garten, zum Binden und Aufhängen. Nicht als Sicherungsseil verwenden.'],
 titelbild=dict(upto=6,nur=(6,),az=-15,el=30,H=500), ohne_passung=('stroh','schnur'),
 holz=[['Brennnesselstängel','etwa 30','1 m und länger, unverzweigt, im Spätsommer','Wegrand, Garten (mit Erlaubnis)']],
 matkopf='Material',
 werkzeug='Lange Handschuhe · Messer oder Schere · Wanne oder Eimer und Steine · Brett · Rundholz oder Holzhammer · eine Klammer oder ein Nagel zum Festhalten',
 handgriffe=['Rösten prüfen','Gegenläufig drehen','Verlängern'],
 eigene={'Rösten prüfen':'Im Wasser lösen sich die Fasern vom Stängel. Alle paar Tage einen herausnehmen und brechen: Lässt sich die Faser als langes Band abziehen, ist es genug. Zu lange macht die Fasern brüchig. Das Wasser riecht streng, deshalb draußen.',
  'Gegenläufig drehen':'Ein Bündel in der Mitte knicken. Den oberen Strang zwischen Daumen und Finger von dir weg drehen, dann nach unten zu dir hin über den anderen legen. Der neue obere Strang kommt dran. Immer gleich, dann hält sich die Schnur selbst.',
  'Verlängern':'Bevor ein Strang dünn wird, neue Fasern 8 bis 10 cm überlappend anlegen und mitdrehen. Die beiden Stränge nie an derselben Stelle ansetzen.'},
 schritte=[
  schritt('Stängel schneiden und entblättern','Etwa 30 Stängel.',['Im Spätsommer lange, gerade Stängel dicht über dem Boden schneiden.','Die Blätter mit der Handschuhhand von oben nach unten abstreifen.'],svg=ernte(),breite='95%'),
  schritt('Ins Wasser legen (Rösten)','Wanne, Steine.',['Die Stängel ganz unter Wasser legen und beschweren.','Je nach Wärme 2 bis 4 Wochen. Ab der ersten Woche prüfen.'],svg=roesten(),breite='90%'),
  schritt('Abwaschen und trocknen','Draußen.',['Die Stängel mit klarem Wasser abwaschen.','Ganz trocknen lassen, bis sie beim Biegen knacken.'],svg=trocknen(),breite='90%'),
  schritt('Weich klopfen','Brett und Rundholz.',['Die trockenen Stängel klopfen, bis der holzige Kern bricht. Nicht so fest, dass die Faser reißt.'],svg=klopfen(),breite='90%'),
  schritt('Fasern abziehen','Von Hand.',['Die Faserstreifen vom holzigen Kern abziehen und die Holzstückchen herausschütteln.','Die Fasern einige Male durch die Hand ziehen und zwischen den Händen reiben, dann werden sie weich.'],svg=abziehen(),breite='90%'),
  schritt('Zur Schnur verdrehen','Zwei Faserbündel.',['Zwei gleich dicke Bündel nehmen und nach den vier Bildern verdrehen.','Die Schnur dabei an einem Nagel festhalten. Ans Ende einen Knoten.','Zum Prüfen kräftig daran ziehen. Reißt sie, war eine Stelle zu dünn.'],svg=drehen(),breite='95%')],
))
