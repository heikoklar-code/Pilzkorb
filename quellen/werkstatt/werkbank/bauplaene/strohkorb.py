#!/usr/bin/env python3
"""Bauplan Strohkorb für Bienen (Stülper)."""
from bauplan import *
R=175; W=35; H0=260   # Wulstmitte unten: Radius, Dicke, gerade Wand bis H0
def spur(n):
    '''Mittellinie der Schnecke: unten anfangen, nach oben zur Kuppel'''
    pts=[]; z=W/2; t=0.0
    step=2*math.pi/36
    while True:
        if z<=H0: r=R
        else:
            u=min((z-H0)/170,1.0); r=R*math.cos(u*math.pi/2*.93)
        if r<28: break
        pts.append((r*math.cos(t),r*math.sin(t),z)); t+=step
        z+=W*.9/36*(1.0 if z<=H0 else max(.35,1-(z-H0)/250))
    return pts
PTS=spur(0)
def flug(p): return p[2]<W*1.6 and p[1]<0 and abs(p[0])<35
def bis(step,zmax):
    seg=[(p,q) for p,q in zip(PTS,PTS[1:]) if q[2]<=zmax and not (flug(p) or flug(q))]
    for i,(p,q) in enumerate(seg):
        add(step,stab(p,q,W/2,8),'stroh')
        if i%3==0:
            c=np.array(p); d=np.array(q)-c; d/=np.linalg.norm(d); o=np.array([c[0],c[1],0]); o/=np.linalg.norm(o)
            add(step,stab(tuple(c+o*(W/2+1.5)-np.array([0,0,W*.55])),tuple(c+o*(W/2+1.5)+np.array([0,0,W*.55])),3,5),'weide')
add(1,stab((-300,0,0),(300,0,0),W/2,10),'stroh')
for i in range(60):
    r=np.random.default_rng(i); y,z=r.uniform(-18,18),r.uniform(-18,18)
    add(1,stab((-330+r.uniform(-20,20),y,z),(330+r.uniform(-20,20),y*1.4,z*1.4),1.6,4),'halm')
for i in (-150,0,150):
    pts=[(i,21*math.cos(t),21*math.sin(t)) for t in np.linspace(0,6.3,12)]
    for p,q in zip(pts,pts[1:]): add(1,stab(p,q,3,5),'weide')
bis(2,W*2.2); bis(3,W*4.4); bis(4,H0); bis(5,1000)
ALLE=('stroh','weide','halm')
def schnitt():
    g=Svg(700,560,1.0,350,500)
    seen=[]
    for p in PTS:
        if abs(p[1])<12 and p[0]>0: g.circ(p[0],p[2],W/2,'#e0c070'); g.circ(-p[0],p[2],W/2,'#e0c070'); seen.append(p)
    top=max(p[2] for p in PTS)
    g.mass((-R-W/2,0),(R+W/2,0),-18,str(int(2*R+W))); g.mass((-R+W/2,100),(R-W/2,100),0,f'innen {int(2*R-W)}'); g.mass((R+W/2,0),(R+W/2,top+W/2),-28,f'etwa {round((top+W)/10)*10}')
    g.text(0,H0+190,'Loch oben mit Holzpflock schließen','middle',12); g.text(0,-50,'Schnitt durch die Mitte: jeder Kreis ist ein Strohwulst, Dicke 35','middle',13)
    return g.out()
def naht():
    g=Svg(700,420,3.0,120,340)
    for k in range(3): g.rect(-10,k*35,170,k*35+32,fill='#e0c070')
    for x in (20,70,120):
        for k in (1,2):
            g.poly([(x,k*35-14),(x+6,k*35-14),(x+6,k*35+32),(x,k*35+32)],fill='#a9713a')
    g.text(80,-22,'jede Naht fasst den neuen Wulst und geht durch den oberen Teil des alten','middle',13); g.mass((20,112),(70,112),8,'50')
    return g.out()
def schritt(titel,teil,text,**k): return dict(titel=titel,teile=teil,text=text,neu=(),**k)
def b(n,**k): return dict(nur=n,blick=dict(az=-20,el=26,H=800),**k)
baue(dict(
 titel='Strohkorb für Bienen (Stülper)',
 einleitung='Ein runder Korb aus Roggenstroh, wie ihn Imker früher nutzten: etwa 39 cm außen, rund 46 cm hoch, mit kleinem Flugloch unten. Alle Maße in Millimetern, Richtwerte.',
 hinweise=['Heute taugt er als Schwarmfangkorb oder als Schmuck vor dem Stand. Wer Bienen dauerhaft darin halten will, fragt vorher das Veterinäramt: Seuchenkontrollen brauchen bewegliche Waben.',
  'Lange, ungedroschene oder sauber gedroschene Roggenhalme (mindestens 1 m). Keine Kunststoffbänder, kein Draht.'],
 titelbild=dict(upto=5,nur=(5,),az=-20,el=28,H=900,W=1400), ohne_passung=ALLE, matkopf='Material',
 holz=[['Roggenstroh','etwa 4 kg','Halme 1000 bis 1500 lang','Bauer, Handwerkerbedarf'],['Weidenschienen oder Peddigrohr','etwa 60 m','5 bis 8 breit, 1 dick','Korbflechtbedarf'],['Wulstring','1','Rohrstück oder Lederring, innen 35','aus Resten'],['Pflock','1','Holz, 50 dick','selbst gemacht']],
 werkzeug='Ahle (gebogen) · Messer · Schere · Eimer oder Wanne · Wäscheklammern · Maßband',
 handgriffe=['Gleich dick wickeln','Stroh anfeuchten','Stiche setzen'],
 eigene={'Gleich dick wickeln':'Ein Bund Halme durch den Ring ziehen, er hält den Wulst 35 mm dick. Sobald er dünner wird, neue Halme in die Mitte schieben, immer versetzt.',
  'Stroh anfeuchten':'Die Halme in Wasser tauchen und in ein Tuch schlagen. Feuchtes Stroh biegt sich ohne zu brechen. Danach lässt man den fertigen Korb gut trocknen.',
  'Stiche setzen':'Mit der Ahle ein Loch durch die obere Hälfte des vorigen Wulstes stechen, die Weidenschiene durchschieben, um den neuen Wulst führen, fest anziehen. Abstand etwa 5 cm.'},
 zeichnungen=[[('Der Korb im Schnitt',schnitt(),'80%'),('So wird genäht (Ausschnitt von außen)',naht(),'90%')]],
 schritte=[
  schritt('Stroh anfeuchten und Wulst drehen','Stroh, Ring.',['Die Halme feucht machen, ein Bund durch den Ring schieben und zu einem gleich dicken Wulst leicht verdrehen.'],**b((1,))),
  schritt('Die ersten Runden','Weidenschiene.',['Den Anfang zu einem Ring mit 35 cm Durchmesser (Mitte) legen und das Ende schräg anschneiden, so liegt die erste Runde eben. Mit Stichen fest verbinden.','Die Lücke unten freilassen: das Flugloch, etwa 7 cm breit und 3 bis 4 cm hoch.'],**b((2,))),
  schritt('Flugloch überbrücken','Weitere Runden.',['Die nächsten Runden gehen über das Flugloch hinweg. Jede Runde an die vorige nähen.'],**b((3,))),
  schritt('Die gerade Wand','Bis 26 cm Höhe.',['Runde auf Runde senkrecht übereinander, alle 5 cm ein Stich. Regelmäßig den Durchmesser messen.'],**b((4,))),
  schritt('Die Kuppel und der Abschluss','Oben zu.',['Jetzt jede Runde etwas weiter nach innen setzen, so entsteht die Kuppel. Oben bleibt ein Loch von etwa 6 cm.','Die letzten Halme dünn auslaufen lassen, vernähen und das Loch mit dem Pflock schließen.','Gut trocknen lassen. Früher dichtete man den Korb außen mit Lehm oder Moos ab.'],**b((5,)))],
))
