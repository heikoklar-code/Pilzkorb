#!/usr/bin/env python3
"""Bauplan Reisigbesen aus Birkenreisig."""
from bauplan import *
# Besen liegt entlang x: Stiel links (x<0), Borsten rechts
rng=np.random.default_rng(7)
def ring(x,r,step,dicke=3,kind='metall'):
    pts=[(x,r*math.cos(t),r*math.sin(t)) for t in np.linspace(0,2*math.pi,19)]
    for p,q in zip(pts,pts[1:]): add(step,stab(p,q,dicke,5),kind)
def buendel(step,dy,dz,n=22,lang=560,r=18):
    for i in range(n):
        a,b=rng.uniform(0,6.28),r*math.sqrt(rng.uniform(0,1))
        y0,z0=dy+b*math.cos(a),dz+b*math.sin(a)
        ende=lang+rng.uniform(-25,25)
        add(step,stab((0,y0,z0),(ende,y0*1.0+(y0*2.4)*ende/560+rng.uniform(-10,10),z0+(z0*2.4)*ende/560+rng.uniform(-10,10)),rng.uniform(1.6,3.2),5),'weide')
# 2: Reiser geschnitten, 3: ein Bündel, 4: alle Bündel, 5: gekürzt, 6: mit Stiel
for i in range(26): add(2,stab((0,-130+i*10,0),(rng.uniform(540,600),-130+i*10+rng.uniform(-12,12),0),rng.uniform(2,3.5),5),'weide')
buendel(3,0,0); ring(45,22,3); ring(75,23,3)
for k,(dy,dz) in enumerate([(0,0)]+[(34*math.cos(a),34*math.sin(a)) for a in np.linspace(0,2*math.pi,6)[:-1]]):
    buendel(4,dy,dz,18); buendel(5,dy,dz,18,450); buendel(6,dy,dz,18,450)
for s in (4,5,6): ring(45,56,s); ring(52,56,s); ring(160,66,s); ring(167,66,s)
add(6,stab((-950,0,0),(150,0,0),16,12),'stamm'); add(6,stab((150,0,0),(200,0,0),9,10),'holz')
add(1,stab((-950,0,0),(200,0,0),15,12),'stamm'); add(1,stab((200,0,0),(260,0,0),6,10),'holz')
ALLE=('holz','weide','metall','stamm','stock')
def seite():
    g=Svg(700,300,.38,400,150)
    g.poly([(-950,-16),(150,-16),(150,16),(-950,16)],fill='#c79c6c')
    g.poly([(0,-55),(167,-72),(450,-150),(450,150),(167,72),(0,55)],fill='#d9c092')
    for x in range(200,450,28): 
        for k in (-1,-.4,.3,.9):
            (a,b),(c,d)=g.p(40,k*30),g.p(450,k*140); g.e.append(f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="#7a5a35" stroke-width=".8"/>')
        break
    for x in (45,160): g.rect(x,-60-(x>100)*10,x+8,60+(x>100)*10,fill='#8a9096')
    g.mass((-950,150),(0,150),0,'Stiel 950 frei'); g.mass((0,150),(450,150),14,'Borsten 450'); g.mass((0,-160),(45,-160),-6,'45'); g.mass((45,-160),(160,-160),-6,'115')
    g.mass((450,-150),(450,150),-20,'etwa 300'); g.mass((-950,-16),(-950,16),30,'30')
    g.text(-400,60,'Haselstiel, 1100 lang (150 stecken im Kopf)')
    return g.out()
def stiel():
    g=Svg(700,160,.55,30,80)
    g.poly([(0,-15),(1050,-15),(1100,-3),(1100,3),(1050,15),(0,15)],fill='#c79c6c')
    g.mass((0,15),(1100,15),14,'1100'); g.mass((1050,-15),(1100,-15),-16,'Spitze 50'); g.mass((0,-15),(0,15),18,'30')
    g.text(520,-40,'entastet und geschält')
    return g.out()
def draht():
    g=Svg(700,230,1.0,120,110)
    g.circ(0,0,56,'#d9c092')
    for dx,dy in [(0,0)]+[(34*math.cos(a),34*math.sin(a)) for a in np.linspace(0,2*math.pi,6)[:-1]]: g.circ(dx,dy,18,'#b08a55')
    g.text(0,-78,'6 Bündel: eins in der Mitte, 5 rundum','middle',12,bold=True)
    g.ox=400; g.rect(-20,-56,200,56,fill='#d9c092')
    for x in (25,140): 
        g.rect(x,-60,x+7,60,fill='#8a9096'); g.text(x+4,-80,'3 bis 4 Wicklungen, verdrillt','middle',11) if x==25 else None
    g.mass((-20,56),(25,56),10,'45'); g.mass((25,56),(140,56),26,'115')
    return g.out()
def schritt(titel,teile,text,**k): return dict(titel=titel,teile=teile,text=text,neu=(),**k)
def blick(**k): return dict(az=-20,el=28,H=750,**k)
baue(dict(
 titel='Reisigbesen',
 einleitung='Ein Hofbesen aus Birkenreisig an einem Stiel aus Hasel. Zusammen etwa 1,40 m lang. Alle Maße in Millimetern.',
 hinweise=['Birkenzweige und Haselstiel im Herbst oder Winter schneiden, wenn die Blätter weg sind. Nur mit Erlaubnis des Eigentümers, zum Beispiel beim Baumschnitt.',
  'Vom 1. März bis 30. September dürfen Hecken und Gebüsche in der freien Landschaft nicht stark zurückgeschnitten werden (Vogelbrut).',
  'Trockene Reiser vor dem Binden 2 Tage wässern, dann brechen sie nicht.'],
 titelbild=dict(upto=6,nur=(6,),**blick()), ohne_passung=ALLE,
 holz=[['Stiel','1','1100 lang, 30 dick, gerade','Haselstock'],['Reisig (Birke, Besenginster geht auch)','1 Arm voll','etwa 110 Zweige, 550 bis 600 lang','Baumschnitt'],['Draht','1','geglühter Bindedraht 1 mm, etwa 6 m','Baumarkt'],['Holznagel oder Nagel','1','50 lang','aus Hartholz oder Stahl']],
 werkzeug='Gartenschere · Schnitzmesser · Säge · Zange zum Verdrillen und Kneifen · Zurrgurt oder Spanngurt · Handschuhe · Hammer',
 handgriffe=['Sicher schnitzen','Draht verdrillen'],
 eigene={'Sicher schnitzen':'Das Messer immer vom Körper weg führen. Den Stiel dabei gegen die Tischkante stützen.',
  'Draht verdrillen':'Draht eng um das Bündel legen, beide Enden mit der Zange greifen, straff ziehen und dabei verdrehen, bis er ins Holz greift. Überstand kurz abkneifen und das Ende ins Bündel drücken, damit man sich nicht sticht.'},
 zeichnungen=[[('Der fertige Besen von der Seite',seite(),'100%'),('Binden: Bündel und Drähte',draht(),'100%')]],
 schritte=[
  schritt('Den Haselstiel vorbereiten','Haselstock.',['Alle Seitentriebe abschneiden und die Rinde mit dem Messer abziehen.','Das Kopfende auf 50 mm rundum zu einer stumpfen Spitze schnitzen. Ein paar Tage trocknen lassen.'],svg=stiel(),breite='100%'),
  schritt('Das Reisig schneiden','Etwa 110 Zweige.',['Die Zweige auf 550 bis 600 mm schneiden. Dicke, sperrige Äste aussortieren.','Alle mit den dicken Enden nach links legen und bei Bedarf 2 Tage wässern.'],blick=dict(az=0,el=80,H=700),nur=(2,)),
  schritt('Bündel machen','Eine Handvoll Zweige.',['Etwa 18 Zweige nehmen, die dicken Enden bündig aufstoßen. Mit dem Gurt zusammenziehen.','Bei 45 mm vom dicken Ende eng mit Draht umwickeln und verdrillen. So 6 Bündel machen.'],blick=blick(),nur=(3,)),
  schritt('Alle Bündel zusammenbinden','6 Bündel.',['Ein Bündel in die Mitte, fünf rundherum, die dicken Enden bündig. Mit dem Gurt fest zusammenziehen.','Zweimal um den Kopf drahten: bei 45 mm und bei 160 mm vom Ende. Jede Stelle 3 bis 4 Wicklungen, straff verdrillen. Dann den Gurt lösen.'],blick=blick(),nur=(4,)),
  schritt('Die Spitzen kürzen','Kopf mit Draht.',['Die Zweigspitzen gleichmäßig auf 450 mm kürzen (vom dicken Ende aus). Die Borsten sollen ein breiter, flacher Fächer sein.'],blick=blick(),nur=(5,)),
  schritt('Den Stiel hineinstoßen','Stiel, Nagel.',['Die Spitze des Stiels mittig zwischen die dicken Enden setzen und 150 mm tief hineinstoßen: das untere Ende des Stiels mehrmals kräftig auf den Boden stoßen.','Quer durch Kopf und Stiel einen Holznagel oder Nagel schlagen (zwischen den beiden Drähten), damit nichts rutscht.','Den Besen hängend oder auf dem Stiel stehend aufbewahren, nie auf den Borsten.'],blick=dict(az=-15,el=24,H=600),nur=(6,))],
))
