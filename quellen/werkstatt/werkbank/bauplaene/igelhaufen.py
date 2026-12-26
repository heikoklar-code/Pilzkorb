#!/usr/bin/env python3
"""Bauplan Reisighaufen für den Igel."""
from bauplan import *
# x = Breite, y = Tiefe (Eingang vorn = -y), z = Höhe
rng=np.random.default_rng(11)
def ast(step,p,q,r,kind='stamm'): add(step,stab(p,q,r,9),kind)
add(1,box(-800,800,-700,800,-30,0),'erde')
# 2: Höhle aus dicken Ästen, innen 450 x 450, Eingang 120 breit
for lage,z in enumerate((50,145)):
    for x in (-275,275): ast(2,(x,-275,z),(x,320,z),48)
    ast(2,(-225,275,z),(225,275,z),46)
    if lage==0: ast(2,(-320,-240,z),(-50,-240,z),46); ast(2,(50,-240,z),(320,-240,z),46)
    else: ast(2,(-320,-240,z),(320,-240,z),46)
for i in range(8): x=-280+i*80; ast(2,(x,-330,222),(x+rng.uniform(-15,15),340,222),36,'stock')
for i in range(150):
    a,b=rng.uniform(-190,190),rng.uniform(-170,210); w=rng.uniform(0,6.28)
    ast(3,(a,b,rng.uniform(5,60)),(a+90*math.cos(w),b+90*math.sin(w),rng.uniform(5,80)),2.2,'halm')
def kuppel(step,n,R,H,r,kind,l):
    for i in range(n):
        u,v=rng.uniform(0,6.28),rng.uniform(0,1)**.7
        s=math.sin(v*1.45); c=math.cos(v*1.45)
        p=np.array([R*s*math.cos(u),R*.92*s*math.sin(u),H*c])
        t=np.array([-math.sin(u),math.cos(u),rng.uniform(-.6,.6)]); t/=np.linalg.norm(t)
        a,b=p-t*l/2,p+t*l/2
        if a[1]<-200 and abs(a[0])<170 and a[2]<230: continue
        if b[1]<-200 and abs(b[0])<170 and b[2]<230: continue
        if a[2]<15 or b[2]<15: continue
        ast(step,tuple(a),tuple(b),r,kind)
kuppel(4,260,520,480,7,'weide',450)
for i in range(1500):
    u,v=rng.uniform(0,6.28),rng.uniform(0,1)**.6; s=math.sin(v*1.5)
    p=np.array([600*s*math.cos(u),560*s*math.sin(u),600*math.cos(v*1.5)])
    if p[1]<-230 and abs(p[0])<200 and p[2]<260: continue
    if p[2]<10: continue
    w=rng.uniform(0,6.28); d=np.array([math.cos(w)*45,math.sin(w)*45,rng.uniform(-20,20)])
    q=np.array([-d[1],d[0],0])*.55
    add(5,[[tuple(p-d),tuple(p+q),tuple(p+d),tuple(p-q)],[tuple(p-d-(0,0,2)),tuple(p+q-(0,0,2)),tuple(p+d-(0,0,2)),tuple(p-q-(0,0,2))]],'laub')
for i in range(10):
    u=rng.uniform(0,6.28); t=np.array([-math.sin(u),math.cos(u),0]); p=np.array([200*math.cos(u),190*math.sin(u),630-rng.uniform(0,40)])
    ast(6,tuple(p-t*260-(0,0,90)),tuple(p+t*260),9,'stock')
ALLE=('holz','weide','metall','stamm','stock','erde','laub','halm')
def grundriss():
    g=Svg(700,620,.5,350,330)
    for x in (-275,275): g.rect(x-48,-275,x+48,320,fill='#8a6a44')
    g.rect(-225,229,225,321,fill='#8a6a44'); g.rect(-320,-286,-50,-194,fill='#8a6a44'); g.rect(50,-286,320,-194,fill='#8a6a44')
    g.rect(-227,-194,227,229,fill='#efe0b8')
    g.text(0,20,'Schlafplatz mit Stroh','middle',13,bold=True); g.text(0,-360,'Eingang, nach Süden oder Osten','middle',13)
    g.mass((-227,100),(227,100),0,'innen 450'); g.mass((-50,-286),(50,-286),-14,'Eingang 100'); g.mass((-323,-286),(-323,321),20,'600'); g.mass((-323,321),(323,321),24,'650')
    return g.out()
def schnitt():
    g=Svg(700,420,.5,350,340)
    g.rect(-700,-30,700,0,fill='#8a6a44')
    for x in (-275,275):
        for z in (50,145): g.circ(x,z,48,'#8a6a44')
    for i in range(8): g.circ(-280+i*80,222,36,'#b98d5e')
    pts=lambda R,H:[(R*math.sin(a),H*math.cos(a)) for a in np.linspace(-1.5,1.5,40)]
    for R,H in ((520,480),(600,600)):
        s=[g.p(*p) for p in pts(R,H)]; g.e.append('<polyline fill="none" stroke="#7a5a35" stroke-width="3" points="'+' '.join('%.1f,%.1f'%p for p in s)+'"/>')
    g.text(0,100,'Stroh, Laub','middle',12); g.text(0,370,'Äste und Reisig','middle',12); g.text(0,520,'Laub, 100 bis 150 dick','middle',12)
    g.mass((600,0),(600,600),-18,'etwa 600'); g.mass((-600,-30),(600,-30),-16,'etwa 1200'); g.mass((-227,0),(-227,186),-14,'innen 190')
    return g.out()
def schritt(titel,teile,text,**k): return dict(titel=titel,teile=teile,text=text,**k)
b=dict(az=-30,el=30)
baue(dict(
 titel='Reisighaufen für den Igel',
 einleitung='Ein Haufen aus Ästen, Reisig und Laub mit einer Höhle darin: etwa 1,20 m breit und 60 cm hoch. Alle Maße in Millimetern, sie dürfen abweichen.',
 hinweise=['Bis zum Herbst (spätestens Anfang November) muss der Haufen stehen. Von November bis April wird nicht nachgesehen und nichts umgesetzt: ein geweckter Igel verliert lebenswichtiges Fett.',
  'Keinen Draht, keine Netze, kein Holzschutzmittel. Einen alten Laub- oder Reisighaufen vor dem Umsetzen vorsichtig prüfen, dort kann schon jemand wohnen.',
  'Igel stehen unter Naturschutz: Man fängt sie nicht und bringt sie nicht in den Haufen.'],
 titelbild=dict(upto=6,**b,W=1400,H=900), ohne_passung=ALLE,
 holz=[['Dicke Äste','9','9 bis 10 cm dick: 4 × 60 cm, 2 × 45 cm, 2 × 27 cm, 1 × 65 cm','Baumschnitt'],['Dachknüppel','8','6 bis 8 cm dick, 65 cm lang','Baumschnitt'],['Reisig','1 Schubkarre','dünne Zweige','Heckenschnitt'],['Stroh','1 Ballenteil','trocken','Bauer, Baumarkt'],['Laub','3 bis 4 Säcke','trocken','Garten']],
 werkzeug='Säge · Gartenschere · Arbeitshandschuhe · Rechen · nach Bedarf ein altes Brett als zusätzlichen Regenschutz unter dem Laub',
 handgriffe=['Stapeln','Sicher sägen'],
 eigene={'Stapeln':'Jeder Ast muss satt aufliegen, wackelt nichts, sonst kann er auf den Igel rutschen. Krumme Stücke so drehen, dass sie liegen bleiben.',
  'Sicher sägen':'Den Ast auf eine Unterlage legen und nah an der Auflage sägen, Handschuhe an, Haltehand weit genug vom Blatt.'},
 zeichnungen=[[('Die Höhle von oben (untere Lage)',grundriss(),'85%')],[('Der ganze Haufen im Schnitt',schnitt(),'100%')]],
 schritte=[
  schritt('Den Platz aussuchen','Ein ruhiger Ort.',['Schattig und ruhig, am besten an einer Hecke, weit weg von Straße, Rasenmäher und Hund.','Der Boden darf nicht nass werden (keine Senke). Laub dort grob wegrechen.','Am Zaun eine Lücke von 13 × 13 cm lassen: Igel wandern jede Nacht durch viele Gärten.'],blick=b,nur=(1,),neu=()),
  schritt('Die Höhle bauen','9 dicke Äste, 8 Knüppel.',['Zwei lange Äste links und rechts legen, hinten einen quer, vorn zwei kurze mit 10 cm Lücke: der Eingang.','Darauf die zweite Lage, vorn aber mit einem durchgehenden Ast über der Lücke. So ist der Eingang etwa 10 × 10 cm groß und die Höhle innen etwa 19 cm hoch.','Die Knüppel dicht nebeneinander als Dach darüberlegen.'],blick=dict(az=-30,el=42),nur=(1,2)),
  schritt('Weiches Nestmaterial','Stroh und Laub.',['Durch den Eingang eine gute Handvoll trockenes Stroh und Laub locker hineingeben, nicht stopfen. Den Rest baut der Igel selbst.'],blick=dict(az=0,el=72),nur=(1,2,3),weg=('stock',)),
  schritt('Reisig darüber schichten','1 Schubkarre Reisig.',['Dünne Zweige dachziegelartig über die Höhle legen, bis etwa 50 cm Höhe. Sie halten Hunde ab und halten die Blätter fest.','Den Eingang frei lassen.'],blick=b,nur=(1,2,4)),
  schritt('Mit Laub abdecken','3 bis 4 Säcke Laub.',['10 bis 15 cm Laub rundum verteilen. Es isoliert wie eine Decke und leitet Regen ab.','Vor dem Eingang einen kleinen Gang offen lassen.'],blick=b,nur=(1,2,4,5)),
  schritt('Gegen den Wind sichern','Einige Zweige.',['Ein paar schwerere Zweige obenauf legen.','Danach in Ruhe lassen. Im Frühjahr (ab Mai) darf man Laub nachlegen, ohne in die Höhle zu greifen.'],blick=b,nur=(1,2,4,5,6))],
))
