#!/usr/bin/env python3
"""Bauplan runder Weidenkorb mit Henkel."""
from bauplan import *
R0=110; R1=140; H=180; N=31
def linie(pts,r,step,kind='weide',n=5):
    for p,q in zip(pts,pts[1:]): add(step,stab(p,q,r,n),kind)
def welle(rad,z,phase,step,r=2.6,amp=5,kind='weide',m=124,zweige=N):
    pts=[]
    for i in range(m+1):
        t=2*math.pi*i/m; a=rad+amp*math.sin(zweige/2*t+phase)
        pts.append((a*math.cos(t),a*math.sin(t),z))
    linie(pts,r,step,kind,4)
# 1 Bodenkreuz, 2 Boden rund, 3 Staken, 4 Wand, 5 Rand und Henkel
def speichen(step,l=135):
    for w in (0,math.pi/2,math.pi/4,3*math.pi/4):
        for o in (-5,5):
            d=np.array([math.cos(w),math.sin(w),0]); q=np.array([-math.sin(w),math.cos(w),0])
            add(step,stab(tuple(-l*d+o*q),tuple(l*d+o*q),4,6),'stock' if w in(0,math.pi/2) else 'weide')
for s in (1,): speichen(s)
def boden(step):
    speichen(step,115)
    i=0
    for rad in range(26,112,6): welle(rad,6,i*math.pi,step,3,4,zweige=15); i+=1
boden(2); boden(3); boden(4); boden(5)
def staken(step,oben):
    for i in range(N):
        t=2*math.pi*(i+.5)/N; c,s=math.cos(t),math.sin(t)
        linie([(70*c,70*s,6),(R0*c,R0*s,12),(R0*c,R0*s,40),(R1*c,R1*s,oben)],3.2,step,'stock')
staken(3,330)
def wand(step,bis):
    staken(step,H+60 if step==4 else H+8)
    z=14; i=0
    while z<bis:
        rad=R0+(R1-R0)*max(0,z-40)/(H-40)
        welle(rad,z,i*math.pi,step,3.6,5); z+=8; i+=1
wand(4,110); wand(5,H)
for k in range(3): welle(R1+2,H+4+k*5,k*2.1,5,4.5,4)
linie([(R1*math.cos(t),0,H+R1*math.sin(t)*.95) for t in np.linspace(0,math.pi,25)],7,5,'stamm',8)
linie([(R1*math.cos(t),9*math.sin(12*t),H+R1*math.sin(t)*.95+9*math.cos(12*t)) for t in np.linspace(0,math.pi,97)],2.8,5,'weide',4)
ALLE=('holz','weide','metall','stamm','stock')
def seite():
    g=Svg(700,520,1.05,350,440)
    g.poly([(-R0,0),(R0,0),(R1,H),(-R1,H)],fill='#d9b987')
    for z in range(10,H,10):
        rad=R0+(R1-R0)*max(0,z-40)/(H-40)
        (a,b),(c,d)=g.p(-rad,z),g.p(rad,z); g.e.append(f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="#8a5a32" stroke-dasharray="7 5"/>')
    g.rect(-R1-6,H,R1+6,H+18,fill='#a9824f')
    pts=[g.p(R1*math.cos(t),H+18+R1*.9*math.sin(t)) for t in np.linspace(0,math.pi,40)]
    g.e.append('<polyline fill="none" stroke="#6e4a28" stroke-width="10" points="'+' '.join('%.1f,%.1f'%p for p in pts)+'"/>')
    g.mass((-R0,0),(R0,0),-16,'Boden 220'); g.mass((-R1,H),(R1,H),28,'oben 280'); g.mass((-R1,0),(-R1,H),40,'Wand 180'); g.mass((R1,0),(R1,H+18+R1*.9),-30,'etwa 330')
    return g.out()
def boden_z():
    g=Svg(700,330,1.0,170,165)
    for w in (0,90,45,135):
        d=math.radians(w)
        for o in (-5,5):
            (a,b),(c,e)=g.p(-130*math.cos(d)-o*math.sin(d),-130*math.sin(d)+o*math.cos(d)),g.p(130*math.cos(d)-o*math.sin(d),130*math.sin(d)+o*math.cos(d))
            g.e.append(f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{e:.1f}" stroke="{"#6e4a28" if w in(0,90) else "#b98d5e"}" stroke-width="7"/>')
    g.text(0,150,'8 Bodenstöcke = 16 Enden','middle',13,bold=True)
    g.ox=500
    g.circ(0,0,110,'#d9b987'); g.circ(0,0,4,'#4a2f16')
    for i in range(N):
        t=2*math.pi*(i+.5)/N
        (a,b),(c,d)=g.p(70*math.cos(t),70*math.sin(t)),g.p(145*math.cos(t),145*math.sin(t))
        g.e.append(f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="#6e4a28" stroke-width="3"/>')
    g.text(0,150,'31 Staken, Boden Ø 220','middle',13,bold=True)
    return g.out()
def wanne():
    g=Svg(700,260,1.0,80,220)
    g.poly([(0,0),(540,0),(580,120),(-40,120)],fill='#cfe0e4')
    for i in range(9):
        (a,b),(c,d)=g.p(10+i*6,30+i*7),g.p(500+i*7,28+i*7); g.e.append(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#8a5a32" stroke-width="3"/>')
    for x in (90,260,420): g.circ(x,100,22,'#a8a294')
    g.text(270,150,'Ruten ganz unter Wasser, Steine halten sie unten','middle',14)
    return g.out()
def flechten():
    g=Svg(700,240,1.0,60,200)
    for i in range(9): g.rect(i*70-5,0,i*70+5,160,fill='#8a6a44')
    for k,z in enumerate((20,45,70,95)):
        pts=[g.p(x,z+6*math.sin(math.pi*x/70+(k%2)*math.pi)) for x in np.linspace(-20,580,240)]
        g.e.append('<polyline fill="none" stroke="#c98a45" stroke-width="12" points="'+' '.join('%.1f,%.1f'%p for p in pts)+'"/>')
    g.text(280,180,'Jede Rute läuft abwechselnd vor und hinter den Staken. Bei ungerader Stakenzahl kommt das von selbst.','middle',12)
    return g.out()
def schritt(titel,teile,text,**k): return dict(titel=titel,teile=teile,text=text,neu=(),**k)
def blick(**k): return dict(az=-25,el=30,H=900,**k)
baue(dict(
 titel='Weidenkorb mit Henkel',
 einleitung='Ein runder Korb: Boden 22 cm, oben 28 cm, Wand 18 cm hoch, mit Henkel. Alle Maße in Millimetern, Rutenlängen und Mengen sind Richtwerte.',
 hinweise=['Weiden schneidet man von Oktober bis Februar, wenn der Saft ruht, nur mit Erlaubnis des Eigentümers. Kopfweiden sauber über dem Kopf schneiden, dann treiben sie neu aus.',
  'Trockene Ruten mit Rinde 7 bis 10 Tage ins Wasser legen, bis sie sich ums Handgelenk biegen lassen, ohne zu brechen. Frisch geschnittene Ruten kann man ohne Wässern verarbeiten, der Korb schrumpft dann beim Trocknen etwas.',
  'Der erste Korb wird selten rund. Das ist normal.'],
 titelbild=dict(upto=5,nur=(5,),az=-25,el=30,H=950), ohne_passung=ALLE,
 holz=[['Bodenstöcke','8','250 lang, 8 dick','dicke Weidenruten'],['Staken','31','600 lang, 6 dick','Weide'],['Flechtruten','etwa 100','800 bis 1200 lang, 3 bis 5 dick','dünne Weide, etwas Reserve'],['Randruten','6','1200 lang, 5 dick','Weide'],['Henkel','1','800 lang, 12 bis 15 dick','kräftige Rute'],['Umwicklung','8','1200 lang, dünn','Weide']],
 werkzeug='Gartenschere · scharfes Messer · Ahle (spitzer Dorn zum Platzschaffen) · Eimer oder Wanne zum Wässern · Wäscheklammern · Schnur · ein Holzklotz oder Brett als Unterlage',
 handgriffe=['Bodenstöcke spalten','Flechten','Ruten ansetzen','Sicher schneiden'],
 eigene={'Bodenstöcke spalten':'Die 4 Stöcke, die gespalten werden, in der Mitte der Länge nach etwa 4 cm aufschlitzen: Messer mitten ansetzen, vorsichtig aufhebeln, nicht durchtrennen.',
  'Flechten':'Die Rute hinter eine Stake, vor die nächste, hinter die übernächste führen. Jede Reihe fest nach unten drücken. Mit der Hand die Staken auf Abstand halten, sonst wird der Korb eiförmig.',
  'Ruten ansetzen':'Ist eine Rute aus, die neue mit dem dicken Ende hinter eine Stake stecken, wo die alte endet. Dünn an dünn und dick an dick, so bleibt die Wand gleich hoch.',
  'Sicher schneiden':'Immer vom Körper weg schneiden. Die Schnittstellen schräg und innen im Korb.'},
 zeichnungen=[[('Der Korb von der Seite',seite(),'80%')],[('Boden: die Stöcke und die Staken',boden_z(),'100%'),('So wird geflochten',flechten(),'100%')]],
 schritte=[
  schritt('Weiden einweichen','Alle Ruten.',['Trockene Ruten ganz unter Wasser halten (Steine darauf), 7 bis 10 Tage.','Prüfen: Eine Rute lässt sich ums Handgelenk biegen, ohne zu knacken. Dann abgedeckt feucht halten, bis sie verarbeitet wird.','Die Ruten nach Länge und Dicke sortieren.'],svg=wanne(),breite='90%'),
  schritt('Das Bodenkreuz','8 Stöcke zu 250.',['Vier Stöcke in der Mitte spalten und die anderen vier durchstecken, so dass ein Kreuz aus 4 + 4 entsteht.','Eine dünne Rute zweimal um das Kreuz binden, abwechselnd über und unter jedes Viererbündel.'],blick=dict(az=0,el=75,H=900),nur=(1,)),
  schritt('Den Boden rund flechten','Bis 22 cm Durchmesser.',['Die 16 Enden mit den Fingern sternförmig auseinanderbiegen, so dass sie gleich weit stehen.','Mit zwei Ruten gleichzeitig flechten und sie nach jedem Schritt übereinander drehen (Zwirnen): eine läuft vorn, eine hinten. So geht es auch bei gerader Anzahl auf.','Zuerst 3 Runden um die Viererbündel, dann 3 Runden um je 2 Enden, danach um jedes Ende einzeln. Jede Runde fest nach innen schieben.','Bei 220 mm Durchmesser aufhören, die Stöcke bündig abschneiden.'],blick=dict(az=0,el=75,H=900),nur=(2,)),
  schritt('Die Staken einsetzen','31 Staken.',['Die Staken unten mit dem Messer flach anspitzen und neben jedem Bodenstockende tief in das Geflecht schieben, mit der Ahle Platz machen (neben 15 Enden je 2, neben einem 1, zusammen 31).','Jede Stake am Rand mit dem Daumennagel eindrücken und senkrecht hochbiegen.','Oben alle mit einer Schnur zusammenbinden, damit sie stehen bleiben.'],blick=blick(),nur=(3,)),
  schritt('Die Wand flechten','Reihe um Reihe.',['Am unteren Rand zuerst 3 Reihen mit je drei Ruten gleichzeitig flechten, das hält die Staken fest.','Dann eine Rute nach der anderen, immer abwechselnd vor und hinter die Staken. Von 220 mm unten auf 280 mm oben langsam auseinandergehen.','Nach jedem Ansetzen die Höhe rundum prüfen und gerade klopfen.'],blick=blick(),nur=(4,)),
  schritt('Rand schließen und Henkel einsetzen','Randruten, Henkel.',['Bei 180 mm aufhören. Die Staken nacheinander umlegen: jede hinter die nächste Stake führen und flach nach innen stecken (das ist der Rand). Dazu 3 Randruten mitflechten.','Die Henkelrute unten anspitzen und auf beiden Seiten innen neben einer Stake tief ins Geflecht schieben.','Den Henkel mit dünnen Ruten umwickeln, die Enden in die Wand stecken.','Luftig trocknen lassen, nicht in der prallen Sonne.'],blick=blick(),nur=(5,))],
))
