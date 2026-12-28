#!/usr/bin/env python3
"""Zehn Baupläne für Garten/Obstwiese und Küche/Vorrat. Aufruf: NODE_PATH=$(npm root -g) python3 garten_kueche.py ZIELORDNER [Name ...]"""
import sys
import bauplan as B
from bauplan import *
from nurbild import titelbild
ORIG=B.render
ZIEL=sys.argv[1]; NUR=sys.argv[2:]
HG=['Anreißen','Sägen','Vorbohren und ansenken','Schrauben','Schleifen']
def plan(name,bau):
    if NUR and name not in NUR: return
    PARTS.clear(); B.render=ORIG
    P=bau(); sys.argv=['x',f'{ZIEL}/Bauplan_{name}.pdf']; print('==',name); baue(P)
def S(titel,teile,*text,**k): return dict(titel=titel,teile=teile,text=list(text),**k)
def M(titel,einl,hinweise,holz,schritte,werkzeug,**k):
    d=dict(titel=titel,einleitung=einl,hinweise=hinweise,holz=holz,schritte=schritte,werkzeug=werkzeug,handgriffe=HG); d.update(k); return d
# ---------- Komposter
def komposter():
    for x in(24,916):
        for y in(24,916): add(2,box(x,x+60,y,y+60,-150,780),'dunkel')
    for i in range(6):
        z=30+130*i; add(3,box(0,1000,976,1000,z,z+100))
        for x in(0,976): add(3,box(x,x+24,0,976,z,z+100),'holz2')
        add(5,box(25,975,0,23,z,z+100),'keil')
    for x0 in(0,936): add(4,box(x0,x0+64,-20,0,0,780),'dunkel')
    P3=[((x,1000,30+130*i+50),(0,1,0)) for i in range(6) for x in(54,946)]+[((x,y,30+130*i+50),(s,0,0)) for i in range(6) for y in(54,946) for x,s in((0,-1),(1000,1))]
    P4=[((x,-20,z),(0,-1,0)) for x in(12,988) for z in(80,400,700)]
    return M('Komposter aus Latten','Ein offener Holzkasten mit Luftspalten, 1 × 1 m. Die Vorderbretter lassen sich einzeln nach oben herausziehen.',
     ['Direkt auf die Erde stellen, nicht auf Platten: So kommen Regenwürmer hinein.','Holz unbehandelt, am besten Lärche.'],
     [['Pfosten','4','60 × 60 × 930','Lärche'],['Bretter Rückwand','6','1000 × 100 × 24','Lärche, sägerau'],['Bretter Seiten','12','976 × 100 × 24','ebenso'],['Bretter vorn, lose','6','950 × 100 × 23','ebenso'],['Führungsleisten','2','780 × 64 × 20','ebenso']],
     [S('Sägen','Alle Teile.','Bretter und Pfosten auf Länge sägen. Die Pfosten unten anspitzen.',svg=zuschnitt([brett('Rückwand, 6 Stück',1000,100,.5),brett('Seite, 12 Stück',976,100,.5),brett('Front, 6 Stück',950,100,.5)])),
      S('Pfosten setzen','4 Pfosten.','Ein Quadrat abstecken: die Pfosten stehen außen 952 mm auseinander.','150 mm tief einschlagen und mit der Wasserwaage gerade richten.',blick=dict(el=28)),
      S('Rück- und Seitenwände','18 Bretter, 36 Schrauben 4 × 50.','Von außen an die Pfosten schrauben. Unterstes Brett 30 mm über dem Boden, dazwischen immer 30 mm Luft (ein Restholz als Abstandhalter).','Die Seitenbretter stoßen hinten an das Rückbrett.',schrauben=P3),
      S('Führungsleisten','2 Leisten, 6 Schrauben 4 × 60.','Vorn außen auf die Stirnseiten der Seitenbretter schrauben. So entsteht ein Schlitz vor den Pfosten.',schrauben=P4,blick=dict(az=-30)),
      S('Vorderbretter einschieben','6 lose Bretter.','Bretter von oben in den Schlitz stellen. Zum Entnehmen wieder hochziehen. Wenn sie klemmen, etwas abschleifen.'),
      S('Befüllen','Der fertige Komposter.','Unten grobe Äste, dann Küchen- und Gartenabfälle gemischt mit Holzigem.','Kein Fleisch, keine gekochten Speisen, keine kranken Pflanzen. Feucht wie ein ausgedrückter Schwamm halten.')],
     'Säge · Akkuschrauber · Holzbohrer 3 und 5 mm · Senker · Wasserwaage · Fäustel',
     schrauben=[['4 × 50','36','40','Wände'],['4 × 60','6','10','Führungsleisten']])
plan('Komposter',komposter)
# ---------- Hochbeet
def hochbeet():
    for x in(27,965,1903):
        for y in(27,903): add(2,box(x,x+70,y,y+70,0,780),'dunkel')
    for i in range(4):
        z=i*195
        for y in(0,973): add(3,box(0,2000,y,y+27,z,z+194))
        for x in(0,1973): add(3,box(x,x+27,27,973,z,z+194),'holz2')
    P3=[((x,y,i*195+h),(0,s,0)) for i in range(4) for h in(50,145) for x in(62,1000,1938) for y,s in((0,-1),(1000,1))]+[((x,y,i*195+h),(s,0,0)) for i in range(4) for h in(95,) for y in(62,938) for x,s in((0,-1),(2000,1))]
    def schicht():
        g=Svg(700,420,.3,50,340)
        g.rect(0,0,1000,780,fill='#f1ddb8')
        for a,b,t,f in((0,250,'Äste und Zweige','#a07a54'),(250,420,'Laub, Häcksel, Grasnarbe','#c9b06a'),(420,580,'grober Kompost','#8a6a48'),(580,760,'gute Erde mit Kompost','#6a4a30')):
            g.rect(30,a,970,b,fill=f); g.text(1040,(a+b)/2,t,'start',12)
        g.rect(27,-8,973,0,fill='#888'); g.text(500,-40,'Wühlmausgitter am Boden','middle',12)
        g.mass((0,0),(1000,0),-34,'1000'); g.mass((0,0),(0,780),24,'780')
        return g.out()
    return M('Hochbeet','Beet in Arbeitshöhe, 2 × 1 m und 78 cm hoch. Die Schichten darin verrotten und wärmen.',
     ['Lärche oder Douglasie, unbehandelt.','Folie nur innen an die Wände, nicht auf den Boden: Das Wasser muss ablaufen.'],
     [['Eckpfosten und Mittelpfosten','6','70 × 70 × 780','Lärche'],['Bretter lang','8','2000 × 195 × 27','Lärche'],['Bretter kurz','8','946 × 195 × 27','ebenso'],['Wühlmausgitter (6 mm Maschen)','1','2,2 × 1,2 m','Gartenmarkt'],['Noppenfolie','1','6 m × 0,8 m','Gartenmarkt']],
     [S('Sägen','Alle Teile.','Bretter und Pfosten sägen.',svg=zuschnitt([brett('lang, 8 Stück',2000,195,.25),brett('kurz, 8 Stück',946,195,.5)])),
      S('Platz und Gitter','Boden, Gitter.','Platz sonnig, eben und von beiden Seiten erreichbar. Rasen abheben.','Wühlmausgitter auslegen, Rand später an der Innenwand hochziehen.',svg=schicht()),
      S('Wände bauen','16 Bretter, 6 Pfosten, 4 × 60.','Zuerst die langen Seiten liegend an die Pfosten schrauben, dann aufstellen und mit den kurzen Brettern verbinden.','Die Mittelpfosten verhindern, dass die Erde die Wände ausbeult.',schrauben=P3,blick=dict(el=30)),
      S('Auskleiden','Folie, Gitter.','Gitterrand und Noppenfolie innen antackern, Noppen zum Holz hin.',svg=schicht()),
      S('Schichten einfüllen','Äste, Laub, Kompost, Erde.','Von grob nach fein füllen und jede Schicht leicht festtreten.','Das Beet sackt im ersten Jahr zusammen: im Frühjahr Erde nachfüllen.',svg=schicht()),
      S('Bepflanzen und gießen','Das fertige Beet.','Im ersten Jahr stark zehrende Pflanzen wie Tomaten oder Zucchini.','Hochbeete trocknen schnell aus: regelmäßig gießen.')],
     'Säge · Akkuschrauber · Holzbohrer 4 und 6 mm · Senker · Tacker · Wasserwaage · zweite Person',
     schrauben=[['6 × 60','108','120','Bretter an Pfosten']],zeichnungen=[[('Schnitt: die Schichten',schicht(),'96%')]])
plan('Hochbeet',hochbeet)
# ---------- Regentonne
def regentonne():
    add(1,box(-60,660,-60,660,-40,0),'schotter')
    for z in(0,100,200):
        for x in(0,360):
            add(3,box(x,x+240,0,600,z,z+100),'stein')
    add(3,box(-10,610,-10,610,300,350),'stein')
    add(4,rund('z',300,300,290,350,1250,24),'dunkel')
    add(6,rund('z',300,300,310,1250,1280,24),'holz')
    return M('Regentonne mit Sockel','Eine Tonne mit 200 Litern auf einem Steinsockel, so hoch, dass die Gießkanne darunter passt.',
     ['Voll wiegt die Tonne über 200 kg: nur auf festem, waagrechtem Untergrund und auf Stein, nicht auf Holz.','Deckel fest und kindersicher. Kleine Kinder können darin ertrinken.','Vor dem Frost leeren.'],
     [['Regentonne mit Hahn','1','200 Liter','Baumarkt'],['Schalsteine oder Pflastersteine','6 bis 12','je 600 × 240 × 100','Baustoffhandel'],['Gehwegplatte','1','620 × 620 × 50','ebenso'],['Schotter','1 Sack','25 kg','ebenso'],['Regensammler fürs Fallrohr','1','passend zum Rohr','Baumarkt'],['Deckel','1','passend','mit der Tonne']],
     [S('Platz festlegen','Am Fallrohr.','Direkt neben dem Fallrohr, mit Platz für die Gießkanne.',blick=dict(el=30)),
      S('Untergrund','Schotter.','10 cm ausheben, Schotter einfüllen, feststampfen und waagrecht abziehen.'),
      S('Sockel mauern','Steine und Platte.','Steine zu zwei festen Reihen stapeln, etwa 30 cm hoch, Platte obenauf. Mit der Wasserwaage prüfen: nichts darf wackeln.'),
      S('Tonne aufsetzen','Tonne.','Zu zweit leer aufsetzen, Hahn nach vorn.'),
      S('Anschließen','Regensammler.','Den Sammler nach Anleitung in das Fallrohr setzen, etwas über dem Tonnenrand. Ist die Tonne voll, läuft das Wasser im Rohr weiter.'),
      S('Deckel','Deckel.','Deckel schließen und sichern.')],
     'Spaten · Stampfer · Wasserwaage · Säge für das Fallrohr · zweite Person')
plan('Regentonne',regentonne)
# ---------- Obstpflücker
def pfluecker():
    def z(stufe):
        g=Svg(700,520,1.0,330,470)
        g.poly([(-12,0),(12,0),(12,300),(-12,300)],fill='#c9a06a')
        if stufe>=2:
            g.poly([(-90,330),(90,330),(90,338),(-90,338)],fill='#888'); g.poly([(-5,300),(5,300),(5,332),(-5,332)],fill='#888')
        if stufe>=3:
            for x in(-80,-40,0,40,80): g.poly([(x-4,338),(x+4,338),(x+8,385),(x,385)],fill='#888')
        if stufe>=4: g.poly([(-88,330),(88,330),(70,210),(30,180),(-30,180),(-70,210)],fill='#e8dcc0')
        g.text(110,334,'Drahtring 18 cm','start',13); g.text(110,375,'5 Zinken, 5 cm','start',13); g.text(110,220,'Stoffbeutel, 25 cm tief','start',13); g.text(30,60,'Stiel 2 bis 3 m','start',13)
        return g.out()
    titelbild(z(4))
    return M('Obstpflücker','Eine lange Stange mit Drahtkorb und Beutel. So fällt reifes Obst nicht herunter und bekommt keine Druckstellen.',
     ['Nie unter Stromleitungen arbeiten.','Obst, das noch fest am Zweig sitzt, ist meist nicht reif.'],
     [['Stiel','1','2 bis 3 m, 28 mm','Besenstiel oder Teleskopstange'],['Draht, verzinkt, 4 mm','1','etwa 1,2 m','Baumarkt'],['Stoff (Leinen)','1','600 × 300','Rest'],['Rohrschelle oder Bindedraht','1','passend','Baumarkt']],
     [S('Ring biegen','Draht.','Um einen Eimer einen Ring mit 18 cm biegen, ein 10 cm langes Ende stehen lassen.',svg=z(2)),
      S('Zinken biegen','Draht.','An der Vorderseite 5 Zinken 5 cm hoch nach oben biegen. Spitzen rund feilen.',svg=z(3)),
      S('Beutel nähen','Stoff.','Den Stoff zum Schlauch nähen, unten zunähen, oben umschlagen und um den Ring nähen.',svg=z(4)),
      S('Befestigen','Stiel, Schelle.','Das Drahtende in ein Loch im Stiel stecken und mit der Schelle oder Bindedraht fest umwickeln.','Am Ring rütteln: Er darf sich nicht drehen.',svg=z(4))],
     'Kombizange · Feile · Bohrer 4 mm · Nadel und Faden',handgriffe=['Draht biegen'],
     eigene={'Draht biegen':'Den Draht mit der Zange dicht an der Biegestelle halten und das freie Ende in kleinen Schritten um ein Rundholz oder einen Eimer führen.'})
plan('Obstpfluecker',pfluecker)
# ---------- Obstregal
def obstregal():
    for x in(0,656):
        for y in(0,406): add(2,box(x,x+44,y,y+44,0,1400),'dunkel')
    Z=(150,450,750,1050)
    for z in Z:
        for x0 in(44,636): add(3,box(x0,x0+20,0,450,z,z+30),'holz2')
    for y in(0,406): add(4,box(44,656,y,y+24,1350,1400),'holz2')
    for z in Z:
        for x0 in(48,637): add(5,box(x0,x0+15,0,400,z+30,z+90))
        for k in range(9): add(6,box(63,637,k*45,k*45+35,z+30,z+40),'keil')
    P3=[((x+10 if x==44 else x+10,y,z+15),(0,0,1)) for z in () for x in() for y in()]
    P3=[((x,y,z+15),(s,0,0)) for z in Z for y in(22,428) for x,s in((64,1),(636,-1))]
    return M('Obstregal mit Horden','Vier flache Schubladen mit Lattenboden. Die Äpfel liegen in einer Lage mit Luft von allen Seiten.',
     ['Lagern bei 4 bis 8 °C, dunkel und eher feucht, mäusesicher.','Nur heile Äpfel, mit dem Stiel nach unten, sortenweise. Faule sofort heraus.'],
     [['Pfosten','4','44 × 44 × 1400','Fichte'],['Auflageleisten','8','450 × 30 × 20','ebenso'],['Querleisten oben','2','612 × 50 × 24','ebenso'],['Horden-Seiten','8','400 × 60 × 15','ebenso'],['Horden-Latten','36','574 × 35 × 10','ebenso']],
     [S('Sägen','Alle Teile.','Alle Leisten sägen und die Kanten schleifen, damit kein Apfel Druckstellen bekommt.',svg=zuschnitt([brett('Auflageleiste, 8 Stück',450,30,1),brett('Horden-Seite, 8 Stück',400,60,1),brett('Latte, 36 Stück',574,35,.8)])),
      S('Pfosten anreißen','4 Pfosten.','Alle vier nebeneinander legen und die Höhen 150, 450, 750 und 1050 mm zugleich anzeichnen.'),
      S('Auflageleisten','8 Leisten, 16 Schrauben 4 × 50.','Je zwei Pfosten liegend mit vier Leisten verbinden. Die Leisten sitzen innen, ihre Unterkante auf der Markierung.',schrauben=P3),
      S('Verbinden','2 Querleisten, Winkel.','Die beiden Seitenteile aufstellen und oben mit den Querleisten und kleinen Metallwinkeln verbinden. An die Wand schrauben, damit nichts kippt.'),
      S('Horden-Rahmen','8 Seiten.','Für jede Horde zwei Seitenleisten hinlegen.'),
      S('Latten aufnageln','36 Latten, Nägel.','9 Latten je Horde mit 10 mm Abstand auf die Unterseite der Seitenleisten nageln (vorbohren). Horden einschieben.')],
     'Säge · Akkuschrauber · Hammer · Holzbohrer 2 und 4 mm · Schleifpapier',
     schrauben=[['4 × 50','16','20','Auflageleisten']],ausserdem='Nägel 2 × 30 (80 Stück) · 4 Metallwinkel · 2 Schrauben für die Wandbefestigung.')
plan('Obstregal',obstregal)
# ---------- Räucherofen
def raeucher():
    def z(stufe):
        g=Svg(700,560,.55,350,500)
        for x in(-230,130): g.rect(x,-100,x+100,0,fill='#b5663c')
        g.poly([(-300,850),(-300,0),(300,0),(300,850),(290,850),(290,10),(-290,10),(-290,850)],fill='#888')
        if stufe>=2: g.poly([(-200,110),(200,110),(160,40),(-160,40)],fill='#555'); g.rect(-150,100,150,130,fill='#d9822b'); g.text(330,80,'Glutschale mit Buchenglut','start',12)
        if stufe>=3: g.rect(-250,300,250,320,fill='#aaa'); g.text(330,310,'Tropfschale','start',12)
        if stufe>=4:
            g.rect(-330,800,330,815,fill='#666')
            for x in(-170,0,170): g.poly([(x,800),(x+40,720),(x+25,620),(x,590),(x-25,620),(x-40,720)],fill='#d8c9a3')
            g.text(350,800,'Stange mit Fischen','start',12)
        if stufe>=5: g.rect(-320,855,320,880,fill='#c9a06a'); g.rect(120,880,135,1000,fill='#ddd'); g.text(350,870,'Deckel mit Abzug und Thermometer','start',12)
        (g.mass((-300,130),(-300,590),50,'mindestens 50 cm') if stufe>=4 else None); g.mass((-300,0),(300,0),-70,'60 cm')
        return g.out()
    titelbild(z(5))
    return M('Räucherofen (Tonne)','Ein Ofen zum Heißräuchern aus einer Stahltonne: Unten glüht Buchenholz, oben hängen die Fische.',
     ['Nur im Freien, mindestens 3 m Abstand zu Haus, Hecke und Holz. Rauch enthält Kohlenmonoxid. Kein flüssiger Grillanzünder.','Nur eine saubere Tonne aus Lebensmittelbetrieben nehmen, nie ein Fass mit Öl oder Chemie.','Fisch erst essen, wenn er innen mindestens 63 °C hatte. Für Schwangere, Kranke, Alte und Kleinkinder 70 °C.'],
     [['Stahltonne ohne Boden-Loch','1','etwa 60 cm, 85 cm hoch','Lebensmittelbetrieb'],['Deckel aus Holz oder Blech','1','etwas größer als die Tonne','selbst'],['Edelstahlstangen 10 mm','2','700 lang','Baumarkt'],['Tropfschale','1','Blech 500','Küche'],['Glutschale','1','Blechschale 400','Küche'],['Ziegel','4','—','Baustoffhandel'],['Ofenthermometer und Kernthermometer','je 1','—','Haushaltsladen']],
     [S('Tonne vorbereiten','Tonne, Ziegel.','Mit Feuer im Freien leer ausbrennen und ausbürsten.','Auf die Ziegel stellen. 5 cm unter dem Rand 4 Löcher mit 11 mm für die Stangen bohren.',svg=z(1)),
      S('Glutschale','Schale, Buchenholz.','Die Schale unten in die Tonne stellen. Darin brennt nur trockenes Buchen- oder Erlenholz bis zur Glut.',svg=z(2)),
      S('Tropfschale','Schale.','Auf drei Schrauben etwa 30 cm über dem Boden auflegen, damit kein Fett in die Glut tropft.',svg=z(3)),
      S('Fische vorbereiten','Forellen, Salz.','Ausnehmen und waschen. 12 Stunden in Lake legen: 50 bis 60 g Salz auf 1 Liter Wasser, im Kühlschrank.','Abspülen und trocknen, bis die Haut ledrig ist.',svg=z(4)),
      S('Garen und räuchern','Stangen, Deckel.','Fische einhängen. Erst 10 bis 30 Minuten bei 100 bis 110 °C garen.','Dann bei 60 bis 90 °C 45 bis 120 Minuten räuchern: eine Handvoll Buchenmehl auf die Glut, Deckel drauf, Abzug einen Spalt offen.','Kerntemperatur am Rückgrat messen.',svg=z(5)),
      S('Löschen und reinigen','Glutschale.','Glut in der Schale mit Sand ersticken und 24 Stunden draußen stehen lassen.',svg=z(5))],
     'Bohrmaschine · Metallbohrer 11 mm · Drahtbürste · feuerfeste Handschuhe · Eimer Sand oder Löschdecke',handgriffe=['Metall bohren'],
     eigene={'Metall bohren':'Die Stelle mit einem Körner anschlagen, die Tonne gegen Rollen sichern, langsam bohren und die Grate feilen. Schutzbrille tragen.'})
plan('Raeucherofen',raeucher)
# ---------- Apfelpresse
def presse():
    for y in(0,320):
        add(2,box(0,600,y,y+80,0,80),'dunkel')
    for x in(0,520): add(3,box(x,x+80,0,80,80,780),'holz2'); add(3,box(x,x+80,320,400,80,780),'holz2')
    for y in(0,320): add(4,box(-20,620,y,y+80,780,880),'dunkel')
    add(5,box(80,520,-10,410,80,120))
    add(6,box(140,460,40,360,120,260),'stoff')
    add(7,box(130,470,30,370,260,300),'keil')
    add(7,box(250,350,160,240,300,540),'metall')
    add(7,box(80,520,100,300,540,610),'holz2'); add(7,box(80,520,100,300,610,780),'keil')
    P3=[((x,y,40),(0,0,-1)) for x in(40,560) for y in(40,360)]
    P4=[((x,y,880),(0,0,1)) for x in(40,560) for y in(40,360)]
    return M('Apfelpresse (Packpresse mit Wagenheber)','Gemahlene Äpfel werden in ein Tuch geschlagen und in einem kräftigen Rahmen mit einem Wagenheber ausgepresst.',
     ['Der Rahmen hält nur, wenn die Gewindestangen durchgehen. Schrauben allein reichen nicht.','Äpfel vorher mahlen oder fein reiben: ganze Äpfel geben kaum Saft.','Faule und schimmlige Äpfel aussortieren (Schimmelgift).'],
     [['Fußbalken','2','600 × 80 × 80','Buche oder Eiche'],['Ständer','4','700 × 80 × 80','ebenso'],['Kopfbalken','2','640 × 80 × 100','ebenso'],['Presstisch mit Saftrinne','1','440 × 420 × 40','Buche, unbehandelt'],['Pressplatte','1','340 × 340 × 40','ebenso'],['Gegenlager','1','440 × 200 × 170 (Klötze)','Buche'],['Gewindestangen M12','4','1000','Edelstahl'],['Wagenheber (Scheren- oder Stempelheber)','1','1 bis 2 Tonnen','Kfz-Handel'],['Presstücher','3','700 × 700','Leinen']],
     [S('Sägen und ölen','Alle Holzteile.','Balken sägen. Tisch und Platte nur mit Speiseöl einlassen.',svg=zuschnitt([brett('Fußbalken 80 dick, 2 Stück',600,80,.8),brett('Ständer, 4 Stück',700,80,.7),brett('Kopfbalken, 2 Stück',640,100,.8),brett('Presstisch',440,420,.4)])),
      S('Füße','2 Fußbalken.','Die Löcher für die Gewindestangen (13 mm) 40 mm von den Enden mitten durchbohren, unten eine Mulde für Mutter und Scheibe.',schrauben=P3[:0]),
      S('Ständer','4 Ständer.','Ebenfalls der Länge nach mit 13 mm bohren (mit langem Bohrer von beiden Seiten) oder außen mit Flacheisen führen.'),
      S('Kopfbalken und Stangen','2 Kopfbalken, 4 Stangen.','Stangen durch Fuß, Ständer und Kopf stecken, mit großen Scheiben und Muttern fest anziehen.',blick=dict(el=18)),
      S('Presstisch','Tisch.','Ringsum eine Rinne fräsen oder Leisten aufleimen, an einer Stelle ein Auslauf. Leicht schräg zum Auslauf einlegen und darunter ein sauberes Gefäß stellen.'),
      S('Packen','Tuch, Maische.','Ein Tuch ausbreiten, Apfelmus etwa 5 cm hoch hineingeben, Tuch zum Paket falten. Bis zu drei Pakete mit Latten dazwischen stapeln.'),
      S('Pressen','Platte, Heber, Klötze.','Platte auflegen, Heber mittig, Klötze bis unter den Kopf. Langsam pumpen und immer wieder warten, bis der Saft abläuft.','Den Saft sofort trinken oder auf 78 bis 80 °C erhitzen und heiß in saubere Flaschen füllen.')],
     'Säge · Bohrmaschine · Holzbohrer 13 mm lang und 30 mm · Maulschlüssel 19 · Raspel',handgriffe=['Anreißen','Sägen','Lang bohren'],
     eigene={'Lang bohren':'Die Lochmitte auf beiden Stirnseiten ankreuzen, von beiden Enden senkrecht bohren und die Richtung mit einem Winkel prüfen. Wer keinen Ständer hat, lässt das beim Schreiner machen.'})
plan('Apfelpresse',presse)
# ---------- Butterfass
def butterfass():
    profil_=lambda:None
    add(2,rund('z',0,0,125,0,360,20),'stein')
    add(3,rund('z',0,0,135,360,385,20),'holz'); add(3,rund('z',0,0,19,385,386,12),'loch')
    add(4,rund('z',0,0,15,60,780,10),'holz2')
    add(4,rund('z',0,0,70,40,60,16),'keil')
    def schnitt():
        g=Svg(700,480,.55,350,450)
        g.poly([(-140,360),(-140,0),(140,0),(140,360),(125,360),(125,15),(-125,15),(-125,360)],fill='#b0aa9e')
        g.rect(-123,15,123,160,fill='#fbf3d6'); g.rect(-135,360,-20,385,fill='#c9a06a'); g.rect(20,360,135,385,fill='#c9a06a')
        g.rect(-15,60,15,780,fill='#a07a54'); g.rect(-70,40,70,60,fill='#e3c48a')
        g.text(170,90,'Rahm, höchstens halb voll','start',12); g.text(170,45,'Stößelscheibe mit 6 Löchern','start',12); g.text(170,375,'Deckel mit Loch 40 mm','start',12)
        g.mass((-140,0),(-140,360),30,'etwa 360'); g.mass((-70,0),(70,0),-20,'Scheibe 140')
        return g.out()
    return M('Butterfass (Stoßfass)','Ein hoher Steinguttopf mit Holzdeckel und Stößel. Durch das Stoßen wird aus Rahm Butter und Buttermilch.',
     ['Nur unbehandeltes, geschmacksneutrales Holz (Buche, Ahorn), kein Leim an der Scheibe.','Rahm kühl verarbeiten, aber nicht eiskalt.','Alles vor und nach dem Buttern heiß ausbrühen.'],
     [['Steinguttopf, hoch','1','etwa 8 Liter, 25 cm weit','Haushaltsladen'],['Deckel','1','270 Durchmesser, 25 dick','Buche'],['Stößelstiel','1','720 lang, 30 dick','Buche-Rundstab'],['Stößelscheibe','1','140 Durchmesser, 20 dick','Buche'],['Edelstahlschraube','1','5 × 50','Baumarkt']],
     [S('Sägen','Deckel, Scheibe.','Deckel und Scheibe mit der Stichsäge rund sägen und glatt schleifen.',svg=schnitt()),
      S('Topf prüfen','Topf.','Der Topf darf keine Risse haben und muss innen glasiert sein.'),
      S('Deckel bohren','Deckel.','In die Mitte ein Loch mit 40 mm: Der Stiel muss frei gleiten.'),
      S('Stößel bauen','Stiel, Scheibe, Schraube.','In die Scheibe 6 Löcher mit 25 mm bohren. Stiel mittig von unten mit der Schraube befestigen, Kopf versenken.',svg=schnitt()),
      S('Buttern','Rahm.','Rahm höchstens bis zur halben Höhe einfüllen, Deckel auf, gleichmäßig stoßen. Erst wird er steif, dann trennen sich gelbe Körner und Buttermilch.',svg=schnitt()),
      S('Waschen und salzen','Butter, kaltes Wasser.','Buttermilch abgießen, die Butter in eiskaltem Wasser kneten, bis das Wasser klar bleibt. Nach Geschmack salzen, kühl aufbewahren und bald essen.')],
     'Stichsäge · Bohrmaschine · Forstnerbohrer 25 und 40 mm · Schleifpapier · Schraubzwinge',handgriffe=['Sägen','Vorbohren und ansenken','Schleifen'],
     ohne_passung=('loch','stein','holz2','keil'),
     zeichnungen=[[('Schnitt durch das Butterfass',schnitt(),'96%')]])
plan('Butterfass',butterfass)
# ---------- Käsepresse
def kaesepresse():
    add(2,box(0,700,0,300,0,40))
    add(3,box(20,80,40,110,40,500),'dunkel'); add(3,box(20,80,190,260,40,500),'dunkel')
    add(4,box(0,900,115,185,330,370),'holz2')
    add(4,rund('y',50,350,6,30,270,10),'metall')
    add(5,rund('z',250,150,80,40,60,20),'keil'); add(5,rund('z',250,150,70,60,200,20),'metall')
    add(5,rund('z',250,150,65,200,230,20),'holz'); add(5,rund('z',250,150,20,230,330,10),'holz2')
    add(6,box(820,880,120,180,200,290),'stein'); add(6,rund('z',850,150,4,290,330,8),'schnur')
    return M('Käsepresse mit Hebel','Ein langer Hebel drückt den Deckel auf den jungen Käse. Je weiter außen das Gewicht hängt, desto stärker der Druck.',
     ['Die Form steht 20 cm vom Drehpunkt, das Gewicht 80 cm: Der Druck ist etwa viermal so groß wie das Gewicht.','Molke ablaufen lassen, alles heiß ausbrühen. Milch nur sauber und frisch verarbeiten; Rohmilchkäse ist nichts für Schwangere, Kleinkinder und Kranke.'],
     [['Grundbrett','1','700 × 300 × 40','Buche'],['Ständer','2','460 × 60 × 70','Buche'],['Hebel','1','900 × 70 × 40','Buche'],['Bolzen M12 mit Mutter','1','260 lang','Baumarkt'],['Käseform mit Deckel (Folger)','1','140 Durchmesser','Käserei-Bedarf'],['Abtropfbrett','1','160 Durchmesser','Buche'],['Druckklotz','1','100 lang, 40 dick','Rundholz'],['Gewichte','nach Rezept','1 bis 5 kg','Steine, gewogen']],
     [S('Sägen','Holzteile.','Alle Teile sägen und schleifen.',svg=zuschnitt([brett('Grundbrett',700,300,.55),brett('Hebel 40 dick',900,70,.6),brett('Ständer, 2 Stück',460,70,1)])),
      S('Grundbrett','Brett.','An einer Ecke eine flache Rinne für die Molke, ein Ende ragt über die Spüle.'),
      S('Ständer','2 Ständer.','Von unten mit je 2 Schrauben 6 × 90 (vorbohren, versenken) so befestigen, dass der Hebel dazwischenpasst. Loch 13 mm in 350 mm Höhe durch beide bohren.'),
      S('Hebel','Hebel, Bolzen.','Loch 13 mm, 50 mm vom Ende. Bolzen durch Ständer und Hebel stecken, Mutter nur so fest, dass der Hebel frei schwingt.'),
      S('Form aufstellen','Form, Tuch, Deckel, Klotz.','Den Käsebruch im Tuch in die Form füllen, Deckel darauf, Klotz genau unter den Hebel. Der Hebel soll waagrecht liegen.'),
      S('Pressen','Gewicht.','Leicht beginnen: etwa 1 kg am Haken (rund 4 bis 5 kg Druck), nach einer Viertelstunde wenden. Dann nach Rezept steigern und nochmals wenden.')],
     'Säge · Bohrmaschine · Holzbohrer 6 und 13 mm · Senker · Schraubenschlüssel 19 · Schleifpapier',ausserdem='4 Edelstahlschrauben 6 × 90 · 1 Schraubhaken · Käsetuch.',ohne_passung=('loch','metall','schnur'))
plan('Kaesepresse',kaesepresse)
# ---------- Lehmbackofen
def ofen():
    def z(stufe):
        g=Svg(700,520,3.6,350,400)
        g.rect(-60,-40,60,0,fill='#b0aa9e'); g.text(0,-24,'Sockel aus Steinen, 120 × 120 cm','middle',12)
        if stufe>=2: g.rect(-48,0,48,6,fill='#d9b77f'); g.text(66,2,'Schamotte-Boden','start',12)
        import math
        bogen=lambda rx,ry:[(rx*math.cos(math.pi*i/24),6+ry*math.sin(math.pi*i/24)) for i in range(25)]
        if stufe>=4: g.poly(bogen(42,52),fill='#a9743f'); g.text(46,45,'Lehm, 12 cm','start',12)
        if stufe in(3,4): g.poly(bogen(30,40),fill='#e8d3a0'); g.text(0,22,'Sandform','middle',12)
        if stufe>=5:
            if stufe>=5: g.poly(bogen(30,40),fill='#4a2f16')
            g.rect(-42,6,-30,31,fill='#222'); g.text(-64,18,'Tür 25 hoch','middle',12)
        if stufe>=3: g.mass((-30,6),(30,6),-14,'innen 60'); g.mass((30,6),(30,46),-6,'40')
        return g.out()
    titelbild(z(5))
    return M('Lehmbackofen','Eine Kuppel aus Lehm und Sand, die man mit Holz heiß macht. Nach dem Ausräumen der Glut backt Brot in der gespeicherten Wärme.',
     ['Nur auf nicht brennbarem Untergrund, mindestens 2 m zu Haus, Holz und Nachbargrenze; örtliche Regeln für offenes Feuer beachten.','Nicht unter 5 °C und nicht bei Regen bauen. Ein Dach schützt den Ofen.','Trocknen dauert 4 bis 6 Wochen. Wer zu früh stark heizt, sprengt ihn.'],
     [['Steine für den Sockel','30 bis 50','—','Ziegel oder Feldsteine'],['Kies','50 kg','Drainage','Baustoffhandel'],['Schamotteplatten','nach Größe','Fläche 96 × 96 cm','Ofenbau'],['Lehm','etwa 150 kg','—','Lehmgrube, Baustoffhandel'],['Sand','etwa 200 kg','—','ebenso'],['Stroh, gehäckselt','1 Eimer','für die Außenschicht','Hof'],['Zeitungspapier','—','Trennschicht','—']],
     [S('Sockel','Steine, Kies.','Standfesten Sockel in Arbeitshöhe mauern, innen mit Kies und Sand füllen, oben waagrecht.',svg=z(1)),
      S('Backboden','Schamotte.','Platten dicht und eben in ein dünnes Sandbett legen.',svg=z(2)),
      S('Sandform','Feuchter Sand.','Aus feuchtem Sand eine Kuppel formen: 60 cm breit, 40 cm hoch. Mit nassem Zeitungspapier abdecken.',svg=z(3)),
      S('Lehm aufbauen','Lehm, Sand.','1 Teil Lehm mit 1 bis 2 Teilen Sand mischen. Probe: Eine Kugel hält, ohne zu kleben oder zu bröseln.','Erste Schicht etwa 5 cm von unten nach oben andrücken, nach 24 Stunden die zweite, zusammen 12 cm. Außen Lehm mit Stroh.',svg=z(4)),
      S('Tür ausschneiden','Messer.','Nach ein paar Tagen die Öffnung ausschneiden: 25 cm hoch (etwa 60 % der Kuppel), 30 cm breit. Sand vorsichtig ausräumen. Eine Tür aus Hartholz zurechtsägen.',svg=z(5)),
      S('Trocknen und anheizen','Holz.','Eine Woche nur lufttrocknen. Woche 2 und 3 täglich ein kleines Feuer von 30 Minuten, danach langsam größer. Risse mit Lehm-Sand füllen.','Zum Backen 1 bis 2 Stunden heizen, Glut ausräumen, Boden feucht auswischen. Brot bei etwa 220 bis 250 °C.',svg=z(5))],
     'Schaufel · Schubkarre · Mischplane · Maurerkelle · langes Messer · Ofenthermometer · Brotschieber',handgriffe=['Lehm mischen'],
     eigene={'Lehm mischen':'Lehm einweichen, auf der Plane mit Sand bestreuen und mit den Füßen treten, dabei die Plane immer wieder umschlagen.'},
     zeichnungen=[[('Schnitt durch den fertigen Ofen',z(5),'96%')]])
plan('Lehmbackofen',ofen)
