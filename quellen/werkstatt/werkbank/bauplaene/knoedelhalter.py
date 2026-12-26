#!/usr/bin/env python3
"""Bauplan Halter für Meisenknödel: Drahtspirale unter einem kleinen Dach."""
from bauplan import *
R=39; H=150; OBEN=-95   # Spirale: Radius (Drahtmitte), Höhe, Beginn unter dem Dach
def draht(step,pts,r=1.6):
    for p,q in zip(pts,pts[1:]): add(step,stab(p,q,r,6),'metall')
def kreis(cx,cz,r,ebene='xz'):
    return [(cx+r*math.cos(t),0,cz+r*math.sin(t)) if ebene=='xz' else (0,cx+r*math.cos(t),cz+r*math.sin(t)) for t in np.linspace(0,2*math.pi,17)]
add(1,box(-80,80,-80,80,0,18))
add(1,prism('z',[(3*math.cos(t),3*math.sin(t)) for t in np.linspace(0,2*math.pi,13)[:-1]],18,18.3),'loch')
add(2,prism('z',[(11*math.cos(t),11*math.sin(t)) for t in np.linspace(0,2*math.pi,19)[:-1]],-2,0),'metall')
def schnur(pts): 
    for p,q in zip(pts,pts[1:]): add(2,stab(p,q,2.2,6),'schnur')
schnur([(0,0,-10),(0,0,0)]); schnur([(0,0,18),(0,0,75)])
add(2,rund('y',0,-8,5,-5,5),'schnur')
schnur([(7*math.sin(t),0,-23-13*math.cos(t)) for t in np.linspace(0,2*math.pi,17)])
spirale=[(R*math.cos(t),R*math.sin(t),OBEN-30*t/(2*math.pi)) for t in np.linspace(0,5*2*math.pi,181)]
z0=OBEN-H
boden=[((R-(R-6)*u)*math.cos(2*math.pi*u),(R-(R-6)*u)*math.sin(2*math.pi*u),z0-6*u) for u in np.linspace(0,1,37)]
arm=[(R,0,OBEN),(0,0,OBEN+22),(0,0,OBEN+28)]
draht(3,spirale)
draht(4,boden); draht(4,arm); draht(4,kreis(0,OBEN+34,6))
draht(5,[(0,y,z) for y,z in [(5*math.cos(t),-43+13*math.sin(t)) for t in np.linspace(0,2*math.pi,17)]],1.8)
def knoedel(zm,r=31):
    for i in range(10):
        a,b=-r+2*r*i/10,-r+2*r*(i+1)/10; rr=math.sqrt(max(r*r-((a+b)/2)**2,1))
        add(5,prism('z',[(rr*math.cos(t),rr*math.sin(t)) for t in np.linspace(0,2*math.pi,15)[:-1]],zm+a,zm+b),'korn')
knoedel(z0+33); knoedel(z0+97)
ALLE=('holz','metall','korn','schnur','loch')
def knoten():
    g=Svg(700,300,1.0,0,300)
    def strang(pts,halo=False):
        # doppelte Schnur: dick braun, darin ein heller Spalt
        d=' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)
        for c,w in ((('#ffffff',28),) if halo else ())+(('#8a5a2b',18),('#f3e6cf',5)):
            g.e.append(f'<polyline points="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="butt"/>')
    def kreuzen(weg,z):
        # ganzer Weg in einem Zug, dann an jeder Kreuzung das obere Stück darüber
        strang(weg)
        P=np.array(weg)
        for i in range(len(P)-1):
            for j in range(i+12,len(P)-1):
                r=P[i+1]-P[i]; q=P[j+1]-P[j]; n=r[0]*q[1]-r[1]*q[0]
                if abs(n)<1e-9: continue
                w=P[j]-P[i]; u=(w[0]*q[1]-w[1]*q[0])/n; v=(w[0]*r[1]-w[1]*r[0])/n
                if 0<=u<1 and 0<=v<1:
                    k=i if z[i]>z[j] else j
                    strang(weg[max(k-9,0):k+11],halo=True)
    def schrift(x,y,t): g.e.append(f'<text x="{x}" y="{y}" font-size="17" text-anchor="middle">{t}</text>')
    def kappe(x,y): g.e.append(f'<circle cx="{x}" cy="{y}" r="6.5" fill="none" stroke="#8a5a2b" stroke-width="5"/>')
    # 1: doppelt legen
    strang([(40,70),(190,70)]); g.e.append('<path d="M190 61 Q215 70 190 79" fill="none" stroke="#8a5a2b" stroke-width="5"/>')
    schrift(120,130,'1 · Ende 15 cm doppelt legen')
    # 2: einfacher Knoten (Kleeblatt, oben und unten nach der Höhe gemalt)
    def p(t): return (350+30*(math.sin(t)+2*math.sin(2*t)), 100-30*(math.cos(t)-2*math.cos(2*t)))
    ts=np.linspace(math.pi+.42,3*math.pi-.42,241)
    a,b=p(ts[0]),p(ts[-1])
    def gerade(u,v,n=60): return [(u[0]+(v[0]-u[0])*i/n,u[1]+(v[1]-u[1])*i/n) for i in range(n)]
    vor=gerade((a[0]-95,a[1]+22),a); nach=gerade(b,(b[0]+95,b[1]+22))[1:]
    weg=vor+[p(t) for t in ts]+nach
    z=[0]*len(vor)+[-math.sin(3*t) for t in ts]+[0]*len(nach)
    kreuzen(weg,z)
    kappe(b[0]+100,b[1]+23)
    schrift(350,230,'2 · mit beiden Schnüren zusammen'); schrift(350,252,'einen einfachen Knoten machen')
    # 3: festziehen
    strang([(520,70),(590,70)]); strang([(605,70),(640,70)])
    g.e.append('<ellipse cx="598" cy="70" rx="17" ry="19" fill="#8a5a2b"/><path d="M588 58 Q606 70 590 84 M600 55 Q618 70 603 86" fill="none" stroke="#f3e6cf" stroke-width="3"/>')
    g.e.append('<ellipse cx="660" cy="70" rx="22" ry="13" fill="none" stroke="#8a5a2b" stroke-width="7"/>')
    schrift(600,130,'3 · festziehen:'); schrift(600,152,'vorn bleibt eine Öse')
    return g.out()
def seite():
    g=Svg(700,760,2.1,320,130)
    g.rect(-80,0,80,18,fill='#e4c795'); g.rect(-11,-2,11,0,fill='#8a9096')
    def linie(pts,w=3,c='#555'):
        for (a,b),(e,d) in zip(pts,pts[1:]):
            (x1,y1),(x2,y2)=g.p(a,b),g.p(e,d); g.e.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"/>')
    def ring(cz,rx,rz,c='#555'): linie([(rx*math.cos(t),cz+rz*math.sin(t)) for t in np.linspace(0,6.3,30)],3,c)
    linie([(0,-10),(0,55)],4,'#a9713a'); g.circ(0,-8,5,'#a9713a'); ring(-23,7,13,'#a9713a'); ring(-43,6,13); ring(OBEN+34,6,6)
    for zm in (z0+33,z0+97): g.circ(0,zm,31,'#d9a94f')
    linie([(p[0],p[2]) for p in spirale]); linie([(p[0],p[2]) for p in boden]); linie([(R,OBEN),(0,OBEN+22),(0,OBEN+28)])
    g.mass((-80,18),(80,18),46,'Dach 160'); g.mass((-R,z0-6),(R,z0-6),-20,'innen 76'); g.mass((R,OBEN),(R,z0),95,'150')
    g.mass((-R,OBEN),(-R,OBEN-30),-70,'30')
    for z,t in ((45,'Schnur'),(-2,'Unterlegscheibe'),(-23,'Schlaufe'),(-45,'Karabiner')): g.text(40,z-6 if z<0 else z,t,'start',13)
    g.text(0,z0-44,'unten eng zugedreht: nichts fällt durch','middle',13)
    return g.out()
def biegen():
    g=Svg(700,330,1.6,120,250)
    g.rect(0,0,260,75,fill='#c9c9c9'); g.text(130,-18,'Rohr 75 mm (Abflussrohr) als Form','middle',13)
    for i in range(5):
        x=40+i*30
        (x1,y1),(x2,y2)=g.p(x,-2),g.p(x+15,77); g.e.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#444" stroke-width="3"/>')
    g.mass((40,75),(70,75),14,'30'); g.mass((0,0),(0,75),18,'75')
    g.text(130,100,'5 Windungen, Abstand 30 mm','middle',13)
    return g.out()
def schritt(titel,teil,text,**k): return dict(titel=titel,teile=teil,text=text,**k)
def b(n,**k): return dict(nur=n,blick=dict(az=-30,el=k.pop('el',22),H=700),**k)
baue(dict(
 titel='Halter für Meisenknödel',
 einleitung='Eine Drahtspirale für zwei Meisenknödel unter einem kleinen Holzdach. Die Vögel picken zwischen den Windungen hindurch, ein Netz ist nicht nötig. Alle Maße in Millimetern.',
 hinweise=['Knödel ohne Netz kaufen oder das Netz vorher ganz abnehmen: darin verheddern sich Vögel mit den Füßen.',
  'Frei und mindestens 1,5 m hoch aufhängen, damit keine Katze herankommt. Ein Strauch in ein paar Metern Abstand gibt den Vögeln Deckung.',
  'Näher als 1 m oder weiter als 3 m vom Fenster, sonst fliegen erschreckte Vögel leicht gegen die Scheibe.'],
 titelbild=dict(upto=5,az=-30,el=14,H=800), ohne_passung=ALLE,
 holz=[['Dachbrett','1','160 × 160 × 18','Restbrett Lärche, Eiche oder Fichte'],['Draht','1','verzinkter Stahldraht 2 mm, etwa 2 m','Baumarkt'],['Unterlegscheibe','1','6 mm Loch, etwa 20 bis 25 breit','Baumarkt'],['Karabinerhaken','1','klein, 40 lang','Baumarkt'],['Schnur','1','etwa 80 cm, 4 bis 5 mm dick, wetterfest','Baumarkt']],
 ausserdem='Leinöl für das Dach · 2 Meisenknödel ohne Netz (etwa 6 cm dick).',
 werkzeug='Zollstock, Bleistift · Fuchsschwanz · Schleifpapier · Bohrer 6 mm · Kombizange mit Seitenschneider · Spitzzange · Stück Rohr 75 mm oder eine Flasche mit etwa 75 mm · Handschuhe',
 handgriffe=['Anreißen','Sägen','Schlaufe knoten','Draht biegen','Schleifen'],
 eigene={'Schlaufe knoten':'Das Schnurende 15 cm doppelt legen. Mit den zwei Schnüren zusammen einen ganz einfachen Knoten machen (wie den ersten beim Schuhebinden, nur einfach durchstecken) und fest anziehen. Vorn bleibt eine kleine Öse, etwa 3 cm. Bilder dazu bei Schritt 2.','Draht biegen':'Ein Drahtende mit der Hand fest an die Form drücken und Windung neben Windung stramm herumlegen. Der Draht federt etwas auf, das ist eingerechnet. Enden mit der Spitzzange zu kleinen Ösen biegen, damit nichts Spitzes absteht.'},
 zeichnungen=[[('Der Halter von der Seite',seite(),'80%')],[('So entsteht die Spirale',biegen(),'90%')]],
 schritte=[
  schritt('Das Dach','Brett 160 × 160.',['Brett anreißen und sägen, alle Kanten rund schleifen.','Mitte anzeichnen (zwei Linien von Ecke zu Ecke). In der Mitte 6 mm durchbohren, ein Restholz darunter, damit nichts ausreißt. Einölen und trocknen lassen.'],**b((1,),el=35)),
  schritt('Schnur einziehen','Schnur, Unterlegscheibe.',['An einem Ende eine Öse knoten (Bilder unten).','Das lange Ende von unten durch die Unterlegscheibe und das Loch im Brett ziehen. Das Dach liegt nun auf dem Knoten.'],svg=knoten(),breite='100%'),
  schritt('Spirale wickeln','2 m Draht, Rohr.',['15 cm Draht als Ende stehen lassen, dann 5 Windungen um das Rohr legen. Vom Rohr ziehen und so auseinanderziehen, dass zwischen den Windungen 30 mm Abstand sind: die Spirale ist 150 mm hoch.'],svg=biegen(),breite='90%'),
  schritt('Boden und Aufhängung biegen','Zange.',['Unten eine weitere Windung nach innen immer enger drehen, bis nur ein kleines Loch bleibt. Den Rest abschneiden, das Ende umbiegen.','Oben das stehengelassene Ende schräg zur Mitte führen, 3 cm über der ersten Windung zu einer geschlossenen Öse biegen.'],**b((3,4))),
  schritt('Füllen und aufhängen','Karabiner, 2 Knödel.',['Die Windungen mit zwei Fingern auseinanderdrücken und die Knödel nacheinander hineinschieben, dann wieder zurechtdrücken.','Die Öse der Spirale mit dem Karabiner in die Schlaufe unter dem Dach hängen. Das lange Schnurende an einen Ast binden.','Zum Nachfüllen nur den Karabiner öffnen. Alte oder schimmlige Reste vorher entfernen.'],**b((1,2,3,4,5),el=12))],
))
