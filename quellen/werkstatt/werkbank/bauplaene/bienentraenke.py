#!/usr/bin/env python3
"""Bauplan Bienentränke."""
from bauplan import *
rng=np.random.default_rng(12)
def scheibe(step,R,z0,z1,kind,n=36): add(step,prism('z',[(R*math.cos(t),R*math.sin(t)) for t in np.linspace(0,2*math.pi,n+1)[:-1]],z0,z1),kind)
def schale(step):
    scheibe(step,150,0,8,'keil')
    for i in range(36):
        a,b=2*math.pi*i/36,2*math.pi*(i+1)/36
        add(step,prism('z',[(150*math.cos(a),150*math.sin(a)),(165*math.cos(a),165*math.sin(a)),(165*math.cos(b),165*math.sin(b)),(150*math.cos(b),150*math.sin(b))],0,45),'keil')
def steine(step):
    r=np.random.default_rng(3)
    for k,(x,y,s) in enumerate(((-60,-30,42),(35,55,36),(70,-50,30),(-30,75,26),(0,-5,48),(-95,35,24),(20,-95,26))):
        pts=[(x+s*r.uniform(.7,1.1)*math.cos(t),y+s*r.uniform(.7,1.1)*math.sin(t)) for t in np.linspace(0,2*math.pi,8)[:-1]]
        add(step,prism('z',pts,8,34+s*r.uniform(.2,.6)),'stein')
def moos(step):
    r=np.random.default_rng(5)
    for i in range(240):
        t=r.uniform(2.2,4.2); R=r.uniform(105,150); x,y=R*math.cos(t),R*math.sin(t)
        add(step,prism('z',[(x+7*math.cos(a),y+7*math.sin(a)) for a in (0,1.6,3.1,4.7)],30,38+r.uniform(0,10)),'blatt')
    for (p,q) in (((60,120,52),(170,-20,50)),((90,90,52),(120,-110,50))): add(step,stab(p,q,7,8),'stamm')
def wasser(step): scheibe(step,149,8,28,'glas')
add(1,box(-260,260,-260,260,-20,0),'erde'); schale(1); steine(2); moos(3); wasser(4)
ALLE=('holz','keil','stein','blatt','stamm','glas','erde')
def schnitt():
    g=Svg(700,260,1.8,350,170)
    g.rect(-190,-20,190,0,fill='#8a6a44'); g.rect(-165,0,165,8,fill='#c9a06c'); g.rect(-165,8,-150,45,fill='#c9a06c'); g.rect(150,8,165,45,fill='#c9a06c')
    g.rect(-150,8,150,28,fill='#c6dde3')
    for x,w,h in ((-80,35,45),(0,48,58),(75,30,42)): g.poly([(x-w,8),(x+w,8),(x+w*.7,h),(x-w*.6,h+3)],fill='#b9b4a8')
    g.mass((-165,45),(165,45),30,'Schale 330'); g.mass((-150,8),(-150,28),-12,'Wasser 20'); g.mass((165,0),(165,45),-24,'45'); g.mass((0,28),(0,58),0,'30')
    g.text(0,-40,'Steine und Moos ragen aus dem Wasser','middle',13)
    return g.out()
def schritt(titel,teile,text,**k): return dict(titel=titel,teile=teile,text=text,neu=(),**k)
b=dict(az=-25,el=38)
def b_(n): return dict(blick=b,nur=n)
baue(dict(
 titel='Bienentränke',
 einleitung='Eine flache Wasserschale mit Landeplätzen für Bienen und andere Insekten. Alle Maße in Millimetern, sie dürfen abweichen.',
 hinweise=['Ohne Landeplatz ertrinken die Bienen. Deshalb ragen Steine, Moos und Zweige aus dem Wasser.',
  'Ist die Tränke einmal leer, suchen sich die Bienen eine andere Stelle, zum Beispiel beim Nachbarn. Kein Spülmittel, kein Zucker, keine tiefen Eimer.'],
 titelbild=dict(upto=4,**b), ohne_passung=ALLE, matkopf='Material',
 holz=[['Schale','1','30 bis 40 cm, Rand 4 bis 5 cm hoch','Blumenuntersetzer aus Ton oder Keramik'],['Steine','7','faustgroß, rau','Garten'],['Moos','1 Handvoll','','Garten, nicht aus dem Wald reißen'],['Zweige','2','daumendick, 20 cm','Garten']],
 werkzeug='Gießkanne · Bürste zum Säubern',
 handgriffe=['Waagrecht stellen','Sauber halten'],
 eigene={'Waagrecht stellen':'Die Schale auf den Boden oder einen Stein stellen und mit einer Wasserwaage prüfen. Schief läuft das Wasser an einer Seite zu tief und auf der anderen ist es trocken.',
  'Sauber halten':'Alle paar Tage das alte Wasser ausleeren, mit der Bürste und klarem Wasser reinigen, frisch füllen. An heißen Tagen jeden Tag nachfüllen.'},
 zeichnungen=[[('Die Tränke im Schnitt',schnitt(),'100%')]],
 schritte=[
  schritt('Den Platz suchen','Sonnig, windstill.',['Bei den Blumen, sonnig und windgeschützt, aber nicht in der Flugbahn vor dem Flugloch und nicht am Sitzplatz.','Nah genug, dass Bienen sie finden, aber nicht direkt neben den Beuten.'],**b_((1,))),
  schritt('Die Steine hineinlegen','7 Steine.',['Die Schale waagrecht hinstellen. Die Steine so legen, dass sie deutlich aus dem Wasser ragen.'],**b_((1,2))),
  schritt('Moos und Zweige','Moos, 2 Zweige.',['Moos an den Rand legen und die Zweige quer darüber, als Landeplätze.'],**b_((1,2,3))),
  schritt('Mit Wasser füllen','Frisches Wasser.',['Regenwasser oder Leitungswasser etwa 2 cm hoch einfüllen. Jeden Tag nachsehen und nachfüllen.'],**b_((1,2,3,4)))],
))
