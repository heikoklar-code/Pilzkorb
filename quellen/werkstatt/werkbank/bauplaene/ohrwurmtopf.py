#!/usr/bin/env python3
"""Bauplan Ohrwurmtopf (nach LBV München)."""
from bauplan import *
from nurbild import titelbild
def topf(haengt=True):
    g=Svg(700,520,2.0,350,460)
    if haengt:
        g.rect(-132,0,-62,220,fill='#8a6a48'); g.rect(-140,170,60,190,fill='#8a6a48')
    g.poly([(-40,150),(40,150),(62,50),(-62,50)],fill='#c9774a')
    g.rect(-66,42,66,54,fill='#b5663c')
    for i in range(-50,51,9): g.poly([(i,62),(i+3,62),(i+8,36),(i+5,36)],fill='#dcb65e',sw=.6)
    g.poly([(-3,188),(3,188),(3,150),(-3,150)],fill='#999')
    g.circ(0,188,3,'#999')
    g.mass((-66,24),(66,24),-10,'10 bis 15 cm'); g.text(70,110,'Tontopf','start',13); g.text(70,30,'Holzwolle oder Stroh','start',13); g.text(10,200,'Draht um den Ast','start',13)
    return g.out()
def innen(stufe):
    g=Svg(700,420,2.0,350,360)
    def stroh(x0,y0,y1):
        for i in range(-30,31,6): g.poly([(x0+i,y0),(x0+i+2.5,y0),(x0+i+4,y1),(x0+i+1.5,y1)],fill='#dcb65e',sw=.6)
    def stock(x0): g.rect(x0-44,94,x0+44,103,fill='#a07a54')
    if stufe==1:
        g.poly([(-150,150),(-70,150),(-48,50),(-172,50)],fill='#c9774a'); g.text(-110,30,'Tontopf','middle',13)
        stroh(0,60,135); g.text(0,30,'Holzwolle','middle',13)
        g.rect(75,94,163,103,fill='#a07a54'); g.text(119,30,'Stöckchen und Draht','middle',13); g.poly([(80,120),(165,135),(164,137),(79,122)],fill='#999')
    else:
        if stufe==3: g.poly([(-44,160),(44,160),(66,50),(-66,50)],fill='none',dash=True)
        stroh(0,60,135); stock(0); g.poly([(-1.5,103),(1.5,103),(1.5,182),(-1.5,182)],fill='#999')
        g.text(60,97,'Stöckchen quer, Draht doppelt verdreht' if stufe==2 else 'Stöckchen klemmt im Topf','start',12)
        if stufe==3: g.text(10,166,'Draht durch das Abzugsloch','start',12)
    return g.out()
titelbild(topf())
baue(dict(titel='Ohrwurmtopf',
 einleitung='Ein umgedrehter Tontopf mit Holzwolle. Ohrwürmer verstecken sich tagsüber darin und fressen nachts Blattläuse.',
 hinweise=['Kein Plastiktopf, er wird zu heiß.','Ohrwürmer fressen auch weiche Früchte. Den Topf dorthin hängen, wo Blattläuse sind.'],
 matkopf='Material',holz=[['Tontopf','1','10 bis 15 cm Durchmesser','mit Loch im Boden'],['Holzwolle, Stroh oder Heu','1 Handvoll','füllt den Topf','trocken'],['Stöckchen','1','so lang wie der Topf innen weit ist','Ast'],['Gartendraht','1','etwa 1 m','dick genug zum Halten'],['Drahtgitter (wenn Vögel zupfen)','1','etwas größer als die Öffnung','Rest']],
 werkzeug='Gartenschere oder Seitenschneider · Zollstock',handgriffe=['Das Bündel binden'],
 eigene={'Das Bündel binden':'Die Holzwolle zu einem Bündel formen, das gerade noch in den Topf passt. Das Stöckchen in die Mitte legen, den Draht darum führen und doppelt verdrehen.'},
 schritte=[
  dict(titel='Material herrichten',teile='Topf, Füllung, Stöckchen, Draht.',svg=innen(1),text=['Stöckchen auf die Innenweite des Topfes zuschneiden.','1 m Draht abschneiden.']),
  dict(titel='Bündel binden',teile='Füllung, Stöckchen, Draht.',svg=innen(2),text=['Holzwolle zum Bündel formen.','Bündel in der Mitte mit dem Draht am Stöckchen festbinden, Draht doppelt verdrehen.']),
  dict(titel='In den Topf setzen',teile='Topf.',svg=innen(3),text=['Draht von innen durch das Loch im Boden fädeln.','Stöckchen und Füllung in den Topf drücken, bis sie klemmen.','Wenn Vögel zupfen: Gitter über die Öffnung biegen.']),
  dict(titel='Aufhängen',teile='Der fertige Topf.',svg=topf(),text=['Zuerst ein paar Tage auf den Boden bei Kräutern oder ins Beet stellen, bis Ohrwürmer eingezogen sind.','Dann mit der Öffnung nach unten in den Baum hängen, schattig, höchstens 10 m hoch.','Der Topf muss Stamm oder Ast berühren, sonst kommen die Ohrwürmer nicht hinein. Die Rinde nicht einschneiden.'])]))
