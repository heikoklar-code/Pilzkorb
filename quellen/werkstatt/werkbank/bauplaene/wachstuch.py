#!/usr/bin/env python3
"""Bauplan Bienenwachstuch."""
from bauplan import *
rng=np.random.default_rng(2)
def tuch(step,x0,x1,z=2,kind='stoff'): add(step,box(x0,x1,-150,150,0,z),kind)
tuch(1,-150,150); add(1,box(-200,200,-200,200,-12,0),'stoff' if False else 'holz2')
for i in range(260):
    cx,cy=rng.uniform(-140,140),rng.uniform(-140,140)
    add(2,prism('z',[(cx+5*math.cos(a),cy+4*math.sin(a)) for a in (0,1.6,3.1,4.7)],2,7),'korn')
add(3,box(-150,150,-150,150,2,3),'glas')
ALLE=('holz2','stoff','korn','glas')
def schnitt():
    g=Svg(700,260,1.0,350,150)
    g.rect(-230,-30,230,0,fill='#8a9096'); g.rect(-200,0,200,5,fill='#f3efe3'); g.rect(-150,5,150,10,fill='#e8dec4')
    for x in range(-135,140,18): g.circ(x,15,5,'#e0b040')
    g.text(0,-60,'Backblech · Backpapier · Tuch · geraspeltes Wachs','middle',14)
    g.text(0,60,'Backofen 80 bis 90 °C, nur 3 bis 5 Minuten','middle',14)
    return g.out()
def schritte_bild(text,draw):
    g=Svg(700,280,1.0,100,220); draw(g); g.text(250,-40,text,'middle',14); return g.out()
def waschen(g):
    g.poly([(0,0),(500,0),(540,110),(-40,110)],fill='#c6dde3'); g.rect(80,30,420,80,fill='#f3efe3')
def zuschneiden(g):
    g.rect(125,-10,375,212,fill='#f3efe3'); g.rect(150,0,350,200,fill='none',dash=True)
    g.mass((150,0),(350,0),10,'300'); g.mass((350,0),(350,200),-46,'300')
def haengen(g):
    g.rect(-20,190,520,196,fill='#8a5a32')
    for x in (60,270):
        g.rect(x,40,x+170,190,fill='#f2dc9a'); g.rect(x+20,185,x+34,205,fill='#b4875a'); g.rect(x+136,185,x+150,205,fill='#b4875a')
def schritt(titel,teil,text,**k): return dict(titel=titel,teile=teil,text=text,neu=(),**k)
baue(dict(
 titel='Bienenwachstuch',
 einleitung='Ein gewachstes Baumwolltuch, das Folie ersetzt: für Brot, Käse, Obst und Schüsseln. Hier 30 × 30 cm.',
 hinweise=['Nur reines, sauberes Bienenwachs ohne Rückstände. Nur Baumwolle oder Leinen, keine Kunstfaser.',
  'Wachs kann brennen: nie über offener Flamme schmelzen, Ofen nicht über 100 °C, dabeibleiben. Brennt es doch, Ofentür zu und Strom aus, nie mit Wasser löschen.',
  'Nicht für rohes Fleisch oder Fisch.'],
 titelbild=dict(upto=3,az=-20,el=40), ohne_passung=ALLE, matkopf='Material',
 holz=[['Stoff','1','300 × 300, Baumwolle oder Leinen, dünn','Stoffrest, Bettlaken'],['Bienenwachs','etwa 20 g','Block oder Perlen','Imker']],
 werkzeug='Zackenschere oder Stoffschere · Lineal · Reibe (nur für Wachs) · Backblech · Backpapier · alter Pinsel · 2 Wäscheklammern · Topflappen',
 handgriffe=['Wachs verteilen','Auffrischen'],
 eigene={'Wachs verteilen':'Gleich nach dem Herausnehmen mit dem Pinsel zur Seite streichen, bis der Stoff überall dunkel durchtränkt ist. Trockene Stellen: noch ein paar Raspel darauf und kurz zurück in den Ofen.',
  'Auffrischen':'Wird das Tuch spröde oder brüchig, auf Backpapier legen und bei 80 °C kurz erwärmen, das Wachs verteilt sich neu. Gereinigt wird mit kaltem Wasser und wenig milder Seife, nie heiß.'},
 zeichnungen=[[('Aufbau auf dem Blech',schnitt(),'100%')]],
 schritte=[
  schritt('Stoff waschen und trocknen','Baumwolle oder Leinen.',['Den Stoff ohne Weichspüler waschen und ganz trocknen lassen. Er nimmt das Wachs sonst nicht an.','Glatt bügeln.'],svg=schritte_bild('waschen, trocknen, bügeln',waschen)),
  schritt('Zuschneiden','Zackenschere.',['300 × 300 mm anzeichnen und zuschneiden. Die Zackenschere verhindert, dass die Ränder ausfransen.'],svg=schritte_bild('',zuschneiden)),
  schritt('Auf das Blech legen','Backpapier.',['Backblech mit Backpapier auslegen, das Tuch glatt darauf. Ofen auf 80 bis 90 °C vorheizen.'],blick=dict(az=-20,el=40),nur=(1,)),
  schritt('Wachs darüber raspeln','Etwa 20 g.',['Das Wachs fein raspeln und gleichmäßig verteilen, auch an den Rändern. Lieber etwas weniger, man kann nachlegen.'],blick=dict(az=-20,el=40),nur=(1,2)),
  schritt('Im Ofen schmelzen und verstreichen','Pinsel.',['3 bis 5 Minuten in den Ofen, bis das Wachs ganz durchsichtig geschmolzen ist.','Herausnehmen und sofort mit dem Pinsel verstreichen.'],blick=dict(az=-20,el=40),nur=(1,3)),
  schritt('Aufhängen und fest werden lassen','2 Klammern.',['Das heiße Tuch mit Topflappen an zwei Ecken nehmen und kurz schwenken, dann aufhängen. Nach wenigen Minuten ist es fest.','Kühl und flach oder gerollt aufbewahren, nicht in der Sonne.'],svg=schritte_bild('',haengen))],
))
