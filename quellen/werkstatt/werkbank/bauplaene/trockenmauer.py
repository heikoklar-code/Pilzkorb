#!/usr/bin/env python3
"""Bauplan niedrige Trockenmauer."""
from bauplan import *
# x = Länge, y = Tiefe (vorn = 0, Hang = +y), z = Höhe (Boden = 0)
rng=np.random.default_rng(9)
L=2000; H=600; ANZUG=0.14
def stein(step,x0,x1,y0,y1,z0,z1,kind='stein'):
    j=lambda: rng.uniform(-9,9)
    p=[(x0+rng.uniform(0,18),z0),(x1-rng.uniform(0,18),z0),(x1,z0+(z1-z0)*rng.uniform(.3,.7)),(x1-rng.uniform(5,30),z1),(x0+rng.uniform(5,30),z1),(x0,z0+(z1-z0)*rng.uniform(.3,.7))]
    add(step,prism('y',p,y0+j(),y1+j()),kind)
add(1,box(-300,0,-250,650,-25,0),'erde'); add(1,box(L,L+300,-250,650,-25,0),'erde')
add(1,box(0,L,-250,0,-25,0),'erde'); add(1,box(0,L,420,650,-25,0),'erde'); add(1,box(0,L,0,420,-225,-200),'erde')
add(2,box(0,L,0,420,-200,-60),'schotter')
def reihe(step,z0,z1,y0,tiefe,breite,versatz):
    x=-versatz
    while x<L:
        w=rng.uniform(*breite); a,b=max(x,0),min(x+w,L)
        if L-b<110: b=L
        if b-a>60: stein(step,a+3,b-3,y0,y0+tiefe*rng.uniform(.8,1.05),z0,z1-4)
        x=b if b==L else x+w
reihe(3,-60,160,0,380,(300,480),0)
z=160; k=0
for h in (130,120,110):
    k+=1; reihe(4 if k<3 else 4,z,z+h,z*ANZUG,330-k*20,(220,400),(k%2)*170); z+=h
reihe(5,z,H,z*ANZUG,330,(380,600),0)
for i in range(520):
    x,zz=rng.uniform(20,L-20),rng.uniform(-40,H-90); y=max(zz,0)*ANZUG+rng.uniform(350,470)
    r=rng.uniform(22,38)
    add(6,prism('z',[(x+r*math.cos(t),y+r*math.sin(t)) for t in (0,1.3,2.5,3.8,5.1)],zz,zz+r),'schotter')
ALLE=('stein','schotter','erde')
def querschnitt():
    g=Svg(700,640,.6,230,440)
    g.poly([(-250,0),(0,0),(0,-200),(440,-200),(440,0),(560,0),(700,620),(900,620),(900,-320),(-250,-320)],fill='#b08d63')
    g.rect(0,-200,420,-60,fill='#b9b4a8')
    g.poly([(360,-60),(560,0),(640,590),(330+590*ANZUG,590)],fill='#b9b4a8')
    z=-60
    for h,t in ((220,380),(130,310),(120,290),(110,270),(80,330)):
        y=max(z,0)*ANZUG; g.poly([(y,z),(y+t,z),(y+t,z+h-4),(y+4+h*ANZUG*.0,z+h-4)],fill='#d5cfc1'); z+=h
    g.mass((0,0),(0,H),30,'600'); g.mass((0,-200),(0,0),30,'200'); g.mass((0,-200),(420,-200),-18,'420'); g.mass((0,-60),(380,-60),0,'Fußstein 380')
    g.mass((0,H),(H*ANZUG,H),18,'84')
    g.text(-300,710,'Anzug: je 100 mm Höhe 14 mm zurück','start',13,bold=True); g.text(620,300,'Erde','middle',13); g.text(520,80,'Schotter','middle',12); g.text(200,-140,'Fundament','middle',12)
    return g.out()
def ansicht():
    g=Svg(700,330,.3,50,220)
    rng2=np.random.default_rng(4); z=0
    for k,(h,w0) in enumerate(((160,400),(130,310),(120,300),(110,290),(80,480))):
        x=-(k%2)*150
        while x<L:
            w=w0*rng2.uniform(.75,1.3); a,b=max(x,0),min(x+w,L)
            if L-b<110: b=L
            if b-a>60: g.poly([(a+8,z),(b-10,z),(b-4,z+h*.6),(b-14,z+h-6),(a+14,z+h-6),(a+4,z+h*.4)],fill='#d5cfc1')
            x=b if b==L else x+w
        z+=h
    g.mass((0,H),(L,H),14,'2000'); g.mass((0,0),(0,H),18,'600'); g.text(1000,-120,'Jeder Stein liegt auf zwei anderen: keine Fuge läuft durch zwei Reihen.','middle',13)
    return g.out()
def schritt(titel,teile,text,**k): return dict(titel=titel,teile=teile,text=text,**k)
def bl(**k): return dict(az=-28,el=28,H=800,**k)
baue(dict(
 titel='Niedrige Trockenmauer',
 einleitung='Eine Mauer ohne Mörtel als kleine Stützmauer am Hang: 2 m lang, 60 cm hoch. In den Fugen leben später Eidechsen, Wildbienen und Mauerpflanzen. Alle Maße in Millimetern.',
 hinweise=['Höher als etwa 70 cm nicht selbst bauen. Für höhere Stützmauern braucht man einen Fachmann und je nach Land eine Genehmigung.',
  'Vor dem Graben fragen, ob dort Leitungen liegen. Steine aus Haufen in der Landschaft bleiben liegen, dort wohnen schon Tiere. Steine kauft man beim Steinbruch oder holt sie beim Abriss.',
  'Feste Schuhe und Handschuhe. Schwere Steine aus den Knien heben, zu zweit tragen.'],
 titelbild=dict(upto=6,**bl(),W=1500), ohne_passung=ALLE, matkopf='Material',
 holz=[['Bruchsteine (z. B. Sandstein, Kalkstein)','etwa 1 Tonne','flache Steine 10 bis 40 cm, davon große Fußsteine und flache Decksteine','Steinbruch, Baustoffhandel'],['Schotter 0/32','etwa 0,3 t','Fundament 140 hoch','Baustoffhandel'],['Schotter 16/32','etwa 0,5 t','Hinterfüllung','Baustoffhandel']],
 werkzeug='Spaten · Schaufel · Schubkarre · Richtschnur mit zwei Pflöcken · Wasserwaage · Handstampfer · Fäustel (Steinhammer) · Schutzbrille · Handschuhe',
 handgriffe=['Schnur spannen','Steine setzen','Steine zurechtschlagen'],
 eigene={'Schnur spannen':'An beiden Enden einen Pflock setzen und die Schnur in Höhe der jeweiligen Steinreihe spannen. Nach jeder Reihe die Schnur höher und etwas weiter zurück setzen (Anzug).',
  'Steine setzen':'Die schönste Seite nach vorn, die längste Seite nach hinten in die Mauer. Jeder Stein liegt satt und kippelt nicht. Wackelt er, mit kleinen Steinkeilen von hinten unterfüttern, nie von vorn.',
  'Steine zurechtschlagen':'Stein auf weichen Boden legen, mit Schutzbrille kurze Schläge an der Kante. Immer in kleinen Stücken abschlagen.'},
 zeichnungen=[[('Querschnitt',querschnitt(),'90%')],[('Ansicht von vorn',ansicht(),'100%')]],
 schritte=[
  schritt('Graben ausheben','Spaten.',['An sonniger Stelle einen Graben 2 m lang, 45 cm breit und 20 cm tief ausheben. Den Boden gerade und fest stampfen.','Die Schnur spannen, die vorn entlang der Mauer läuft.'],blick=bl(),nur=(1,),neu=()),
  schritt('Fundament','Schotter 0/32.',['14 cm Schotter einfüllen, mit dem Stampfer in zwei Lagen fest stampfen. Die Oberfläche leicht nach hinten geneigt (2 cm).'],blick=bl(),nur=(1,2)),
  schritt('Fußsteine setzen','Die größten Steine.',['Die größten Steine ganz unten, so tief, dass etwa 6 cm unter der Erdoberfläche liegen.','Alle fest, ohne zu wackeln, die Oberkante möglichst gleich hoch.'],blick=bl(),nur=(1,2,3)),
  schritt('Reihe um Reihe','Mittlere Steine.',['Jeden Stein auf zwei andere legen. Jede Reihe ein Stück zurück setzen (14 mm je 100 mm Höhe).','Immer wieder lange Steine quer nach hinten in den Hang legen (Binder), etwa jeden vierten.','Nach jeder Reihe dahinter Schotter einfüllen und mit dem Stiel feststopfen.'],blick=bl(),nur=(1,2,3,4)),
  schritt('Decksteine','Flache, große Steine.',['Oben mit den flachsten, schwersten Steinen abschließen. Sie halten die Reihen darunter.','Mit der Wasserwaage quer prüfen und bei Bedarf unterfüttern.'],blick=bl(),nur=(1,2,3,4,5)),
  schritt('Hinterfüllen','Schotter 16/32, Erde.',['Den Raum hinter der Mauer mit grobem Schotter füllen, damit Regenwasser abläuft.','Die obersten 10 cm mit Erde abdecken. Wer mag, setzt Kräuter in die Fugen (Thymian, Hauswurz, Mauerpfeffer).','Nach dem ersten Winter nachsehen und lockere Steine neu setzen.'],blick=dict(az=-40,el=40,H=800),nur=(1,2,3,4,5,6))],
))
