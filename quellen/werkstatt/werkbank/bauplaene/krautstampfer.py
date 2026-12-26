#!/usr/bin/env python3
"""Bauplan Krautstampfer aus Buche."""
from bauplan import *
# Länge entlang x, Kopf bei x = 0
FERTIG=[(0,33),(8,40),(125,40),(150,21),(165,20),(325,20),(345,21),(370,26),(390,25),(400,18)]
def kant(x0,x1,a,step,kind='holz'): add(step,box(x0,x1,-a,a,-a,a),kind)
kant(0,420,40,1)
profil([(0,40),(400,40)],8,3)
profil([(0,40),(400,40)],24,4)
profil([(0,40),(130,40),(132,28),(398,28),(400,28)],24,5)
profil(FERTIG,24,6)
ALLE=('holz','holz2','dunkel','keil')
def seite():
    g=Svg(700,300,1.45,60,150)
    g.poly([(x,r) for x,r in FERTIG]+[(x,-r) for x,r in FERTIG[::-1]],fill='#f1ddb8')
    g.mass((0,40),(400,40),34,'400 gesamt'); g.mass((0,40),(125,40),12,'Kopf 125'); g.mass((150,26),(325,26),14,'Griff 175'); g.mass((345,26),(400,26),14,'Knauf 55')
    g.mass((60,-40),(60,40),0,'Ø 80'); g.mass((240,-20),(240,20),0,'Ø 40'); g.mass((375,-26),(375,26),0,'Ø 52')
    g.text(138,-58,'Übergang 25','middle',11)
    return g.out()
def holzwahl():
    g=Svg(700,300,2.0,0,200)
    for ox,gut,t in ((90,True,'gut: ohne Mark'),(260,False,'schlecht: Mark mittendrin, reißt')):
        g.ox=ox*1.45; g.rect(-40,-40,40,40,fill='#e9d0a3')
        cx,cy=(-75,-55) if gut else (0,0)
        for r in range(14,150,14):
            pts=[(cx+r*math.cos(a),cy+r*math.sin(a)) for a in np.linspace(0,2*math.pi,73)]
            for p,q in zip(pts,pts[1:]):
                if abs(p[0])<=40 and abs(p[1])<=40 and abs(q[0])<=40 and abs(q[1])<=40:
                    (a,b),(c,d)=g.p(*p),g.p(*q); g.e.append(f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="#8a5a32"/>')
        if not gut: g.circ(0,0,4,'#4a2f16')
        g.text(0,-58,t,'middle',14,bold=True)
    return g.out()
def anzeichnen():
    g=Svg(700,240,1.45,60,120)
    g.rect(0,-40,400,40)
    for x,t in ((125,'125'),(150,'150'),(325,'325'),(345,'345'),(400,'400')):
        (a,b),(c,d)=g.p(x,-46),g.p(x,46); g.e.append(f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="#b00" stroke-width="1.5"/>')
        g.text(x,60 if t not in('150','345') else 52,t,'middle',11)
    g.text(62,-4,'Kopf'); g.text(237,-4,'Griff'); g.text(372,-4,'Knauf')
    g.text(0,-62,'Maße ab dem Kopfende','start',12)
    return g.out()
def achteck():
    g=Svg(700,300,2.4,0,160)
    for ox,n,t in ((60,4,'1. vierkant 80'),(175,8,'2. achtkant'),(290,32,'3. rund')):
        g.ox=ox*2.0
        g.rect(-40,-40,40,40,fill='none',dash=True)
        if n==4: g.rect(-40,-40,40,40)
        elif n==8:
            k=40*(math.sqrt(2)-1); g.poly([(-k,-40),(k,-40),(40,-k),(40,k),(k,40),(-k,40),(-40,k),(-40,-k)])
            g.mass((-40,40),(-k,40),10,'23')
        else: g.circ(0,0,40,'#f1ddb8')
        g.text(0,-55,t,'middle',14,bold=True)
    return g.out()
def schnitzen():
    g=Svg(700,260,1.45,60,130)
    g.poly([(0,40),(130,40),(132,28),(400,28),(400,-28),(132,-28),(130,-40),(0,-40)])
    g.poly([(x,r) for x,r in FERTIG]+[(x,-r) for x,r in FERTIG[::-1]],fill='none',dash=True)
    pfeile(g,[(115,52,145,28,'',0,0),(200,48,158,30,'',0,0),(290,48,330,30,'',0,0),(385,48,350,30,'',0,0)])
    g.text(200,66,'immer vom Dicken zum Dünnen schneiden','middle',13)
    g.mass((0,40),(130,40),12,'Einschnitt bei 125')
    return fertig(g)
def schritt(titel,teile,text,**k): return dict(titel=titel,teile=teile,text=text,**k)
baue(dict(
 titel='Krautstampfer',
 einleitung='Ein Stampfer aus einem Stück Buche, 40 cm lang: schwerer Kopf (Ø 8 cm), schlanker Griff (Ø 4 cm) und ein runder Knauf, damit er nicht aus der Hand rutscht. Alle Maße in Millimetern.',
 hinweise=['Buche ist hart, dicht und gibt keinen Geschmack ab. Das Holz muss gut trocken sein, sonst reißt der fertige Stampfer.',
  'Kein Lack, kein Leim: der Kopf steht später im Kraut. Messer immer vom Körper weg führen, ein Schnitzhandschuh für die Haltehand schützt. Kinder nur mit einem Erwachsenen.'],
 titelbild=dict(upto=6,nur=(6,),az=-20,el=20,H=600), ohne_passung=ALLE,
 holz=[['Buche','1','80 × 80 × 420 (Kantholz oder gespaltenes, trockenes Stück ohne Mark)','Drechsler, Schreinerei, Holzhandel']],
 ausserdem='Schleifpapier 60, 100, 150, 220.',
 werkzeug='Zollstock, Bleistift · Säge · Schraubstock oder Schraubzwingen · Schnitzmesser · Ziehmesser oder kleines Beil (zum Vorarbeiten) · Raspel und Feile',
 handgriffe=['Anreißen','Sägen','Sicher schnitzen','Raspeln','Schleifen'],
 eigene={'Sicher schnitzen':'Das Werkstück fest einspannen oder gegen die Tischkante stützen. Zwei Griffe: 1. Messer mit beiden Daumen am Messerrücken schieben, vom Körper weg. 2. Für kurze Schnitte: Daumen der Messerhand als Anschlag auf dem Holz. Nie auf den Oberschenkel zu schneiden.',
  'Raspeln':'Die Raspel nimmt nur beim Vorschieben. Schräg und mit langen Zügen über die Rundung führen und das Holz immer ein Stück weiterdrehen, dann gibt es keine flachen Stellen.'},
 zeichnungen=[[('Seitenansicht mit allen Maßen',seite(),'100%','Der Stampfer ist rund. Die Zeichnung zeigt ihn von der Seite.')]],
 schritte=[
  schritt('Holz aussuchen','Ein Stück Buche.',['Das Holzstück muss trocken sein: es klingt beim Klopfen hell und hat keine frischen, feuchten Stellen.','Auf die Stirnseite schauen: Die Mitte des Baumes (das Mark) darf nicht darin liegen, dort reißt es.'],svg=holzwahl(),breite='95%'),
  schritt('Auf Länge sägen','Kantholz 420, fertig 400.',['Das Stück einspannen. Zuerst ein Ende gerade absägen, von dort 400 mm anreißen und das zweite Ende absägen.'],blick=dict(az=-30,el=26,H=600),nur=(1,),neu=()),
  schritt('Zonen anzeichnen und achtkant hauen','Die vier Kanten brechen.',['Die Linien wie im Bild rundum anzeichnen.','Die vier Kanten zuerst so abnehmen, dass ein Achteck entsteht (je 23 mm neben jeder Kante anreißen, siehe Zeichnung beim nächsten Schritt).','Mit Ziehmesser, Beil oder grober Raspel arbeiten.'],svg=anzeichnen(),breite='95%'),
  schritt('Rund machen','Vierkant, Achtkant, rund.',['Aus dem Achteck die acht neuen Kanten brechen, dann noch einmal, bis alles rund ist. Zwischendurch gegen das Licht drehen und prüfen.','Jetzt hat das ganze Stück 80 mm Durchmesser.'],svg=achteck(),breite='95%'),
  schritt('Den Griff vorschnitzen','Kopf bleibt 80 dick.',['Bei 125 mm rundum einen 5 mm tiefen Einschnitt sägen, damit kein Span in den Kopf läuft.','Vom Einschnitt bis zum Ende alles auf etwa 56 mm dünner schneiden.'],svg=schnitzen(),breite='95%'),
  schritt('Griff, Hals und Knauf formen','Fertige Form.',['Den Griff auf 40 mm dünner schnitzen, immer vom Dicken zum Dünnen, so reißt die Faser nicht ein. Zwischendurch mit dem Zollstock messen.','Zwischen Kopf und Griff eine weiche Rundung lassen, hinten den Knauf mit 52 mm stehen lassen und rund abschließen.','Am Kopf die Kante unten leicht runden.'],blick=dict(az=-20,el=20,H=600),nur=(6,),neu=()),
  schritt('Schleifen, spülen, trocknen','Fertiger Stampfer.',['Mit Raspel und Feile glätten, dann mit Schleifpapier 60, 100, 150, 220.','Mit einem nassen Tuch abwischen, so stellen sich kleine Fasern auf, und noch einmal fein schleifen.','Vor dem ersten Stampfen mit kochend heißem Wasser abspülen und luftig, stehend trocknen, nicht auf der Heizung.','Nach jedem Gebrauch heiß abspülen, nicht in die Spülmaschine. Beim Stampfen so lange drücken, bis der Saft über dem Kraut steht.'],blick=dict(az=25,el=22,H=600),nur=(6,),neu=())],
))
