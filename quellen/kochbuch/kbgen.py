# Erzeugt das Pilzkorb-Waldkochbuch als HTML (danach mit Playwright zu PDF)
import html,os
R=[]
def r(**k): R.append(k)

# ---------------- Ohne Stufe ----------------
r(key='suppe',grp=0,n='Brennnesselsuppe',img=['nessel'],por='4 Portionen',zeit='30 Minuten',
 zut=['150 g junge Brennnesselspitzen (2 große Handvoll, nur die obersten 4 Blattpaare)','1 Zwiebel','250 g mehligkochende Kartoffeln','1 EL Butter','800 ml Gemüsebrühe','100 ml Sahne','Salz, Pfeffer, etwas Muskatnuss'],
 sch=['Brennnesseln mit Handschuhen pflücken. Waschen und dicke Stiele entfernen.','Zwiebel fein würfeln und in der Butter glasig dünsten.','Kartoffeln schälen, würfeln und kurz mitdünsten. Mit der Brühe aufgießen und 15 Minuten köcheln lassen.','Brennnesseln dazugeben und 3 bis 5 Minuten mitkochen.','Alles fein pürieren, Sahne einrühren und mit Salz, Pfeffer und Muskat abschmecken.'],
 tipp='Beim Kochen und Pürieren verlieren die Brennhaare ihre Wirkung. Nicht an Straßen, Hundewegen oder gedüngten Feldrändern sammeln.')
r(key='tee',grp=0,n='Hagebuttentee',img=['hage'],por='1 Liter',zeit='15 Minuten (plus Trocknen)',
 zut=['2 EL getrocknete Hagebuttenschalen (ca. 20 g)','1 l Wasser','Honig nach Geschmack'],
 sch=['Frische Hagebutten halbieren. Kerne und Härchen mit einem kleinen Löffel herauskratzen, am besten mit Handschuhen, denn die Härchen jucken.','Die Schalen auf einem Blech bei 50 °C im Backofen (Tür einen Spalt offen) oder an einem luftigen Ort trocknen, bis sie hart sind.','2 EL Schalen mit 1 l kochendem Wasser übergießen und zugedeckt 10 bis 15 Minuten ziehen lassen.','Abseihen. Honig erst einrühren, wenn der Tee trinkwarm ist.'],
 tipp='Nach dem ersten Frost sind Hagebutten weicher und süßer. Nur an Wildrosen sammeln, die nicht gespritzt wurden.')
r(key='maronen',grp=0,n='Heiße Maronen',img=['kast'],por='4 Portionen',zeit='30 Minuten',
 zut=['500 g Esskastanien','1 ofenfeste Schale mit Wasser','nach Wunsch etwas Salz oder Butter'],
 sch=['Backofen auf 200 °C Ober- und Unterhitze vorheizen.','Kastanien waschen. Jede auf der gewölbten Seite mit einem spitzen Messer kreuzweise einritzen. Das ist wichtig, sonst platzen sie im Ofen.','Kastanien auf ein Blech legen, die Schale mit Wasser auf den Boden des Ofens stellen.','20 bis 25 Minuten rösten, bis die Schalen aufspringen.','Kurz in ein feuchtes Küchentuch wickeln, dann Schale und braune Innenhaut abziehen. Warm essen.'],
 warn='Nur Esskastanien verwenden: Sie haben eine kleine Spitze und eine sehr stachelige Hülle. Rosskastanien sind ungenießbar und machen Bauchweh.')
r(key='bucheck',grp=0,n='Geröstete Bucheckern',img=['bueckr'],por='1 Schälchen',zeit='20 Minuten',
 zut=['100 g Bucheckern','1 Prise Salz'],
 sch=['Bucheckern aus der stacheligen Hülle lösen. Die dreikantigen Nüsschen mit einem kleinen Messer an der Kante aufschneiden und schälen.','In einer Pfanne ohne Fett bei mittlerer Hitze 5 bis 8 Minuten rösten, bis sie duften. Dabei oft schwenken.','Die dünne Haut zwischen den Fingern oder in einem Tuch abreiben. Leicht salzen.','Schmecken pur oder über einem Salat.'],
 warn='Roh enthalten Bucheckern Stoffe, die Übelkeit machen können. Darum immer rösten und auch dann nur eine Handvoll essen.')
# ---------------- Kochkunst I ----------------
r(key='kompott',grp=1,n='Waldbeeren-Kompott',img=['heidel','himb','brom'],por='4 Portionen',zeit='15 Minuten',
 zut=['150 g Heidelbeeren','150 g Himbeeren','150 g Brombeeren','2 bis 3 EL Zucker','100 ml Wasser oder Apfelsaft','1 TL Speisestärke','etwas Zitronensaft'],
 sch=['Beeren verlesen und waschen, Himbeeren nur ganz kurz.','Wasser und Zucker in einem Topf aufkochen. Heidelbeeren und Brombeeren hineingeben und 2 Minuten köcheln lassen.','Speisestärke in 2 EL kaltem Wasser glatt rühren, einrühren und einmal aufkochen lassen.','Topf vom Herd nehmen, die Himbeeren unterheben und mit Zitronensaft abschmecken.','Warm oder kalt zu Pfannkuchen, Grießbrei oder Joghurt.'],
 tipp='Wildbeeren gründlich waschen. Durch das Kochen sind sie besonders sicher.')
r(key='saft',grp=1,n='Holundersaft',img=['holu'],por='ca. 1 Liter',zeit='45 Minuten',
 zut=['1 kg reife schwarze Holunderbeeren (ohne Stiele)','500 ml Wasser','100 bis 200 g Zucker','Saft von 1 Zitrone','saubere Glasflaschen mit Deckel'],
 sch=['Nur vollreife, schwarze Beeren verwenden. Mit einer Gabel von den Dolden streifen, grüne Beeren und Stiele aussortieren. Waschen.','Beeren mit dem Wasser aufkochen und 15 Minuten köcheln lassen, bis sie platzen.','Durch ein Sieb mit einem sauberen Küchentuch abgießen und gut ausdrücken.','Den Saft mit Zucker und Zitronensaft noch einmal aufkochen.','Kochend heiß in heiß ausgespülte Flaschen füllen und sofort verschließen. Kühl und dunkel lagern.'],
 warn='Roher Holunder ist giftig und macht Übelkeit und Erbrechen. Beeren immer kochen. Nicht verwechseln mit dem giftigen Zwergholunder (Dolden stehen aufrecht) und dem Roten Holunder (rote Beeren).')
r(key='kuchen',grp=1,n='Haselnusskuchen',img=['hasel'],por='1 Kastenform (ca. 12 Stücke)',zeit='1 Stunde 15 Minuten',
 zut=['200 g Haselnusskerne','200 g weiche Butter','180 g Zucker','1 Päckchen Vanillezucker','4 Eier','200 g Mehl','2 TL Backpulver','1 Prise Salz','100 ml Milch','Butter und Mehl für die Form'],
 sch=['Nüsse knacken. Die Kerne in einer Pfanne ohne Fett rösten, bis sie duften. In einem Tuch die braunen Häutchen abreiben, abkühlen lassen und fein mahlen.','Backofen auf 175 °C Ober- und Unterhitze vorheizen. Die Form fetten und mit Mehl ausstäuben.','Butter, Zucker und Vanillezucker cremig rühren. Die Eier einzeln unterrühren.','Mehl, Backpulver, Salz und Nüsse mischen und abwechselnd mit der Milch unterrühren.','Teig in die Form füllen und 50 bis 60 Minuten backen. Mit einem Holzstäbchen prüfen: Bleibt kein Teig daran kleben, ist der Kuchen fertig.'],
 tipp='Achtung bei Nussallergie.')
r(key='marmelade',grp=1,n='Schlehenmarmelade',img=['schlehe'],por='ca. 3 Gläser',zeit='1 Stunde',
 zut=['1 kg Schlehen (nach dem ersten Frost oder eine Nacht eingefroren)','250 ml Wasser','Gelierzucker 2:1 (250 g je 500 g Fruchtmark)','Saft von ½ Zitrone','saubere Schraubgläser'],
 sch=['Schlehen waschen, Stiele und Blätter entfernen.','Mit dem Wasser aufkochen und 15 bis 20 Minuten weich kochen.','Durch eine Flotte Lotte oder ein grobes Sieb streichen. Die Kerne bleiben zurück. Kerne nicht zerdrücken oder mitpürieren.','Das Fruchtmark abwiegen, mit der passenden Menge Gelierzucker und dem Zitronensaft mischen.','Unter Rühren aufkochen und 4 Minuten sprudelnd kochen lassen. Gelierprobe: Ein Klecks auf einem kalten Teller muss fest werden.','Heiß in die Gläser füllen und sofort verschließen.'],
 warn='Die Kerne enthalten Stoffe, aus denen giftige Blausäure entstehen kann. Darum die Kerne immer heraussieben.')
r(key='pesto',grp=1,n='Giersch-Pesto',img=['giersch'],por='1 Glas (ca. 200 ml)',zeit='15 Minuten',
 zut=['100 g junge, hellgrüne Gierschblätter','40 g Haselnüsse oder Pinienkerne','40 g Parmesan','1 Knoblauchzehe','100 ml Olivenöl','Salz, etwas Zitronensaft'],
 sch=['Nur junge Blätter vor der Blüte pflücken. Waschen und gut trocken tupfen.','Nüsse in einer Pfanne ohne Fett kurz rösten.','Giersch, Nüsse, Parmesan, Knoblauch und Öl fein pürieren. Mit Salz und Zitronensaft abschmecken.','In ein sauberes Glas füllen und mit etwas Öl bedecken. Im Kühlschrank etwa eine Woche haltbar.'],
 warn='Giersch nur sammeln, wenn du ihn sicher erkennst: dreikantiger Stiel, Blätter dreimal in drei Teile geteilt, riecht nach Möhre und Petersilie. Er kann mit dem tödlich giftigen Gefleckten Schierling verwechselt werden.')
r(key='gelee',grp=1,n='Vogelbeergelee',img=['vogelb'],por='ca. 3 Gläser',zeit='1 Stunde (plus 1 Nacht)',
 zut=['1 kg Vogelbeeren (Eberesche)','750 ml Wasser','Gelierzucker 2:1 (250 g je 500 ml Saft)','Saft von 1 Zitrone','1 säuerlicher Apfel (nach Wunsch, mildert die Herbe)'],
 sch=['Beeren nach dem ersten Frost ernten oder eine Nacht einfrieren. Von den Dolden zupfen und waschen.','Mit dem Wasser (und dem Apfel in Stücken) aufkochen und 15 Minuten köcheln lassen.','In ein Sieb mit Küchentuch geben und den Saft abtropfen lassen.','Saft abmessen, mit Gelierzucker und Zitronensaft aufkochen und 4 Minuten sprudelnd kochen.','Heiß in saubere Gläser füllen und verschließen.'],
 warn='Rohe Vogelbeeren sind bitter und machen Bauchweh. Beim Kochen wird der Bitterstoff abgebaut. Darum Vogelbeeren nur gekocht essen.')
r(key='wegsirup',grp=1,n='Spitzwegerich-Honig',img=['spitzwegerich'],por='1 kleines Glas',zeit='15 Minuten (plus 4 Wochen Ziehen)',
 zut=['2 Handvoll junge Spitzwegerichblätter','ca. 250 g flüssiger Honig','1 sauberes Schraubglas'],
 sch=['Nur junge, saubere Blätter abseits von Wegen und Hundewiesen pflücken. Kurz waschen und gut trocken tupfen.','Die Blätter in feine Streifen schneiden.','Abwechselnd eine Schicht Blätter und eine Schicht Honig ins Glas füllen, bis es voll ist. Zum Schluss alles mit Honig bedecken.','Das Glas verschließen und an einem kühlen, dunklen Ort etwa 4 Wochen ziehen lassen.','Durch ein Sieb abgießen. Bei Halskratzen einen Teelöffel pur nehmen oder in warmen (nicht heißen) Tee rühren.'],
 warn='Honig nie an Babys unter einem Jahr geben. Spitzwegerich sicher erkennen: lange, schmale Blätter mit Längsrippen, aus denen beim Abreißen Fäden kommen.')
r(key='loewenhonig',grp=1,n='Löwenzahn-Honig',img=['loewenzahn'],por='ca. 2 Gläser',zeit='1 Stunde (plus 1 Nacht Ziehen)',
 zut=['ca. 4 Handvoll Löwenzahnblüten (etwa 200 Stück)','1 l Wasser','1 Bio-Zitrone in Scheiben','750 g Zucker','saubere Schraubgläser'],
 sch=['Die Blüten mittags bei Sonne pflücken, wenn sie ganz offen sind. Abseits von Straßen und Hundewiesen sammeln.','Blüten kurz ausschütteln, damit kleine Tiere herausfallen. Die grünen Kelchblätter so gut es geht abzupfen, sie machen den Honig bitter.','Blüten und Zitrone mit dem Wasser aufkochen, 15 Minuten leise köcheln lassen und über Nacht zugedeckt ziehen lassen.','Durch ein feines Tuch abseihen und gut ausdrücken. Den Zucker dazugeben und offen etwa 45 Minuten bei kleiner Hitze einkochen, bis es zähflüssig wird wie Honig.','Heiß in saubere Gläser füllen und sofort verschließen. Schmeckt aufs Brot und in Tee.'],
 warn='Es ist kein echter Honig, sondern ein Blütensirup. Darum auch für Menschen geeignet, die keinen Honig essen.')
r(key='wildsalat',grp=1,n='Wildkräuter-Salat',img=['vogelmiere','loewenzahn','knoblauchsrauke'],por='2 Portionen',zeit='15 Minuten',
 zut=['2 Handvoll Vogelmiere','1 Handvoll junge Löwenzahnblätter','einige Blätter Knoblauchsrauke','nach Wunsch ein paar Blüten von Löwenzahn oder Wiesen-Schaumkraut','3 EL Öl, 1 EL Apfelessig','1 TL Honig oder Senf','Salz, Pfeffer'],
 sch=['Nur junge, zarte Blätter abseits von Wegen und Hundewiesen sammeln.','Alles gründlich waschen, trocken schleudern und grobe Stiele entfernen.','Löwenzahn und Knoblauchsrauke in feine Streifen schneiden, die Vogelmiere nur grob zupfen.','Öl, Essig, Honig oder Senf, Salz und Pfeffer zu einer Soße verrühren und kurz vor dem Essen untermischen.','Mit den Blüten bestreuen. Dazu passen gekochte Eier oder Bratkartoffeln.'],
 warn='Löwenzahn schmeckt etwas bitter. Wer das nicht mag, legt die Blätter vorher 15 Minuten in kaltes Wasser. Die Vogelmiere nicht mit dem giftigen Acker-Gauchheil verwechseln: Er hat orangerote Blüten und keinen Haarstreifen am Stängel.')
r(key='johtee',grp=1,n='Johanniskraut-Tee',img=['johanniskraut'],por='1 große Tasse',zeit='10 Minuten (plus Trocknen)',
 zut=['2 Teelöffel getrocknetes Johanniskraut (Blüten und Blätter)','250 ml kochendes Wasser','nach Wunsch 1 Teelöffel Honig'],
 sch=['Im Sommer an einem sonnigen Tag die blühenden Triebspitzen abschneiden. Nur so viel nehmen, dass die Pflanze weiterwachsen kann.','Die Stängel locker gebündelt kopfüber an einem luftigen, schattigen Ort etwa eine Woche trocknen lassen.','Blüten und Blätter abzupfen und in einem dunklen Schraubglas aufbewahren.','Für eine Tasse 2 Teelöffel mit kochendem Wasser übergießen und zugedeckt 7 bis 10 Minuten ziehen lassen.','Abseihen und nach Wunsch mit etwas Honig süßen.'],
 warn='Wer viel Johanniskraut-Tee trinkt, wird empfindlicher gegen Sonne. Er kann außerdem die Wirkung von Medikamenten verändern, zum Beispiel der Pille. Vorher Eltern oder Arzt fragen. Echtes Johanniskraut erkennst du an den winzigen hellen Punkten in den Blättern, wenn du sie gegen das Licht hältst.')
# ---------------- Kochkunst II ----------------
r(key='pfanne',grp=2,n='Pilzpfanne mit Bärlauch',img=['stein','pfiff','baer'],por='4 Portionen',zeit='30 Minuten',
 zut=['500 g gemischte Waldpilze (z. B. Steinpilze, Maronenröhrlinge, Pfifferlinge)','1 Zwiebel oder 2 Schalotten','1 EL Öl und 2 EL Butter','1 Handvoll Bärlauch (ca. 30 g)','Salz, Pfeffer','dazu Brot, Knödel oder Nudeln'],
 sch=['Pilze mit Pinsel und Messer trocken putzen. Nur stark verschmutzte kurz abbrausen. In Scheiben schneiden.','Öl in einer großen Pfanne heiß werden lassen. Die Pilze portionsweise anbraten, damit sie braten und nicht kochen.','Hitze etwas herunterschalten, Zwiebel und Butter dazugeben. Die Pilze sollen insgesamt etwa 15 Minuten garen.','Bärlauch in feine Streifen schneiden und erst ganz am Ende unterheben. Mit Salz und Pfeffer würzen.'],
 warn='Bärlauch riecht beim Zerreiben nach Knoblauch. Seine Blätter können mit giftigem Maiglöckchen, Herbstzeitlose oder Aronstab verwechselt werden. Im Zweifel stehen lassen.')
r(key='pilzsuppe',grp=2,n='Waldpilzsuppe mit Sauerklee',img=['stein','maron','sauer'],por='4 Portionen',zeit='40 Minuten',
 zut=['400 g Waldpilze','1 Zwiebel','1 Kartoffel','3 EL Butter','1 EL Mehl','1 l Gemüsebrühe','150 ml Sahne','Salz, Pfeffer, 1 EL Petersilie','einige Blättchen Sauerklee'],
 sch=['Pilze putzen. Ein Drittel der schönsten Pilze in Scheiben schneiden und beiseitelegen, den Rest grob hacken.','Zwiebel würfeln und in 2 EL Butter glasig dünsten. Die gehackten Pilze 5 Minuten mitbraten.','Mehl darüberstäuben, mit Brühe aufgießen, die Kartoffel gewürfelt dazugeben und 20 Minuten köcheln lassen.','Suppe pürieren und die Sahne einrühren.','Die Pilzscheiben in 1 EL Butter 5 Minuten braten, in die Suppe geben und noch 5 Minuten ziehen lassen. Abschmecken.','Mit Petersilie und ein paar frischen Sauerklee-Blättchen servieren.'],
 tipp='Sauerklee enthält Oxalsäure. Nur ein paar Blättchen als Würze nehmen. Menschen mit Nierensteinen verzichten besser darauf.')
r(key='erdbeer',grp=2,n='Walderdbeeren mit Waldmeister',img=['erdb','waldm'],por='4 Portionen',zeit='15 Minuten (plus 2 Stunden Welken)',
 zut=['250 g Walderdbeeren (oder gemischt mit Gartenerdbeeren)','3 bis 4 Stängel Waldmeister (ca. 3 g)','2 EL Zucker und 3 EL Wasser','200 g Sahne oder Joghurt'],
 sch=['Waldmeister vor der Blüte pflücken und 2 bis 3 Stunden welken lassen. Erst dann entsteht der Duft.','Zucker mit dem Wasser aufkochen und abkühlen lassen. Den Waldmeister 30 Minuten hineinlegen, dann herausnehmen.','Erdbeeren verlesen, kurz waschen und mit dem Waldmeister-Sirup mischen.','Mit geschlagener Sahne oder Joghurt servieren.'],
 warn='Waldmeister enthält Cumarin. Zu viel macht Kopfschmerzen. Höchstens 3 g frisches Kraut pro Liter Flüssigkeit nehmen und den Waldmeister nach dem Ziehen herausnehmen.')
r(key='sirup',grp=2,n='Waldmeistersirup',img=['waldm'],por='ca. 1 Liter Sirup',zeit='30 Minuten (plus 1 Tag Ziehen)',
 zut=['15 g frischer Waldmeister (ca. 8 Stängel, vor der Blüte)','1 l Wasser','800 g Zucker','1 unbehandelte Zitrone in Scheiben','saubere Glasflaschen'],
 sch=['Waldmeister einen Tag welken lassen.','Wasser, Zucker und Zitronenscheiben aufkochen, bis der Zucker gelöst ist. Abkühlen lassen.','Den Waldmeister hineinlegen, zudecken und 24 Stunden ziehen lassen.','Waldmeister und Zitronen herausnehmen. Den Sirup durch ein Sieb gießen, noch einmal aufkochen und heiß in Flaschen füllen.','Zum Trinken 1 Teil Sirup mit 7 bis 8 Teilen Wasser mischen.'],
 warn='Nicht mehr Waldmeister nehmen und den Sirup immer verdünnen. Zu viel Cumarin macht Kopfschmerzen.')
r(key='preiselpf',grp=2,n='Pilzpfanne mit Preiselbeeren',img=['maron','preisel'],por='4 Portionen',zeit='35 Minuten',
 zut=['150 g Preiselbeeren und 50 g Zucker','500 g Waldpilze','1 Zwiebel','1 EL Öl und 2 EL Butter','2 Zweige Thymian','Salz, Pfeffer'],
 sch=['Preiselbeeren mit dem Zucker und 2 EL Wasser 5 Minuten köcheln lassen und abkühlen lassen.','Pilze putzen und in Scheiben schneiden. In heißem Öl portionsweise anbraten.','Zwiebel, Butter und Thymian dazugeben. Die Pilze insgesamt etwa 15 Minuten garen. Würzen.','Mit einem Löffel Preiselbeeren servieren. Passt gut zu Knödeln.'],
 tipp='Rohe Preiselbeeren sind sehr herb, gekocht schmecken sie fruchtig. Nicht verwechseln mit der giftigen Roten Heckenkirsche (Beeren immer zu zweit).')
r(key='gruetze',grp=2,n='Rote Waldgrütze',img=['vkirsch','johb','korn'],por='4 Portionen',zeit='30 Minuten (plus Kühlen)',
 zut=['200 g Vogelkirschen (oder Süßkirschen)','150 g Schwarze Johannisbeeren','150 g Kornelkirschen','300 ml Kirsch- oder Johannisbeersaft','50 bis 80 g Zucker','30 g Speisestärke'],
 sch=['Kornelkirschen mit wenig Wasser 10 Minuten weich kochen und durch ein Sieb streichen. Die Kerne bleiben zurück.','Vogelkirschen entsteinen, Johannisbeeren von den Rispen zupfen.','Saft und Zucker aufkochen. Kirschen und Johannisbeeren 3 Minuten darin köcheln lassen, das Kornelkirschen-Mark einrühren.','Stärke in etwas kaltem Saft glatt rühren, einrühren und 1 Minute kochen lassen.','In Schälchen füllen, kalt werden lassen. Dazu Vanillesoße.'],
 warn='Kirschkerne nicht zerbeißen. Nicht verwechseln: Liguster (Beeren stehen aufrecht) und Seidelbast (Beeren direkt am Zweig) sind giftig.')
r(key='kraeuterquark',grp=2,n='Wildkräuter-Quark',img=['gundermann','spitzwegerich','sauer'],por='4 Portionen',zeit='15 Minuten',
 zut=['250 g Quark','3 EL Naturjoghurt oder Milch','1 kleine Handvoll junge Spitzwegerichblätter','einige Blättchen Sauerklee','5 bis 6 Blättchen Gundermann','1 kleine Zwiebel oder etwas Schnittlauch','Salz, Pfeffer'],
 sch=['Kräuter waschen und trocken tupfen.','Spitzwegerich und Gundermann sehr fein hacken, Sauerklee grob zupfen. Zwiebel fein würfeln.','Quark mit Joghurt glatt rühren. Kräuter und Zwiebel unterheben.','Mit Salz und Pfeffer abschmecken und 15 Minuten ziehen lassen.','Dazu passen Pellkartoffeln oder frisches Brot.'],
 warn='Gundermann schmeckt sehr kräftig, darum nur wenige Blätter nehmen. Sauerklee enthält Oxalsäure und wird nur in kleinen Mengen gegessen.')
r(key='maedesirup',grp=2,n='Mädesüß-Sirup',img=['maedesuess'],por='ca. 1 Liter',zeit='20 Minuten (plus 1 Nacht Ziehen)',
 zut=['ca. 15 frische Blütendolden vom Mädesüß','1 l Wasser','1 kg Zucker','1 Bio-Zitrone in Scheiben','saubere Flaschen mit Schraubverschluss'],
 sch=['Die Blüten an einem trockenen, sonnigen Vormittag abschneiden. Nicht waschen, nur kurz ausschütteln, damit kleine Tiere herausfallen.','Die Blüten von den groben Stielen zupfen und mit den Zitronenscheiben in einen großen Topf geben.','Wasser aufkochen, über die Blüten gießen, zudecken und über Nacht an einem kühlen Ort ziehen lassen.','Am nächsten Tag durch ein feines Tuch abseihen. Den Zucker dazugeben und alles unter Rühren 5 Minuten sprudelnd kochen.','Heiß in saubere Flaschen füllen und sofort verschließen. Mit Wasser verdünnt ergibt er eine duftende Limonade.'],
 warn='Mädesüß enthält ähnliche Stoffe wie Aspirin. Wer Aspirin nicht verträgt, Kinder unter 12 Jahren und Schwangere trinken ihn besser nicht. Nur in kleinen Mengen genießen.')
# ---------------- Kochkunst III ----------------
r(key='risotto',grp=3,n='Steinpilzrisotto',img=['stein'],por='4 Portionen',zeit='45 Minuten',
 zut=['300 g frische Steinpilze (oder 30 g getrocknete)','300 g Risottoreis (Arborio oder Carnaroli)','1 Zwiebel, 1 Knoblauchzehe','3 EL Butter, 1 EL Olivenöl','100 ml Weißwein oder mehr Brühe','ca. 1,2 l heiße Gemüsebrühe','60 g Parmesan','Salz, Pfeffer, Petersilie'],
 sch=['Steinpilze putzen und würfeln. Die Hälfte in 1 EL Butter und dem Öl etwa 10 Minuten braten und beiseitestellen.','Zwiebel und Knoblauch fein würfeln und in 1 EL Butter glasig dünsten. Die übrigen Pilze und den Reis 2 Minuten mit anschwitzen.','Mit Wein ablöschen. Dann immer eine Kelle heiße Brühe dazugeben und rühren, bis sie aufgesogen ist. Das dauert 18 bis 20 Minuten.','Der Reis soll cremig und noch leicht bissfest sein. Gebratene Pilze, restliche Butter und Parmesan unterziehen.','Zugedeckt 2 Minuten ruhen lassen, abschmecken und mit Petersilie servieren.'],
 tipp='Getrocknete Steinpilze 20 Minuten in warmem Wasser einweichen. Das Einweichwasser durch einen Kaffeefilter gießen und zur Brühe geben.')
r(key='ragout',grp=3,n='Pilzragout mit Wacholder',img=['maron','pfiff','wach'],por='4 Portionen',zeit='40 Minuten',
 zut=['600 g gemischte Waldpilze','1 Zwiebel','2 EL Butter (nach Wunsch 80 g Speckwürfel)','1 EL Mehl','200 ml Gemüsebrühe','150 ml Sahne','3 bis 4 Wacholderbeeren','1 Lorbeerblatt, etwas Thymian','Salz, Pfeffer','dazu Semmelknödel'],
 sch=['Pilze putzen und in mundgerechte Stücke schneiden. Wacholderbeeren mit dem Messerrücken andrücken.','Zwiebel (und Speck) in der Butter anbraten. Die Pilze dazugeben und 8 Minuten braten.','Mehl darüberstäuben, mit Brühe und Sahne aufgießen. Wacholder, Lorbeer und Thymian dazugeben.','15 Minuten sanft köcheln lassen. Wacholder und Lorbeer herausnehmen, abschmecken.'],
 warn='Wacholder ist ein Gewürz: nur wenige Beeren nehmen. Schwangere und Menschen mit Nierenleiden sollten darauf verzichten. Nicht mit der giftigen Eibe verwechseln (rote Früchte, weiche Nadeln).')
r(key='eichkaffee',grp=3,n='Eichelkaffee',img=['eichl'],por='ca. 15 Tassen',zeit='mehrere Tage (meist Warten)',
 zut=['ca. 300 g Eicheln (ohne Löcher)','viel Wasser zum Wässern'],
 sch=['Eicheln schälen und die dünne braune Haut entfernen. Grob hacken.','In eine Schüssel mit Wasser geben. Das Wasser jeden Tag wechseln, 3 bis 7 Tage lang, bis es klar bleibt und die Eicheln nicht mehr bitter schmecken.','Gut abtropfen und trocknen lassen.','Auf einem Blech bei 180 °C 30 bis 45 Minuten rösten, bis sie dunkelbraun sind. Abkühlen lassen und mahlen.','1 bis 2 Teelöffel pro Tasse mit kochendem Wasser übergießen, 5 Minuten ziehen lassen und abseihen.'],
 warn='Rohe Eicheln enthalten viele Gerbstoffe und machen Bauchweh. Darum gründlich wässern. Eichelkaffee enthält kein Koffein.',
 tipp='Ein Sammler verrät: Wer seinen Eichelkaffee einmal selbst gemacht hat, schmeckt den Wald darin. Früher hieß solcher Ersatzkaffee „Muckefuck“.')

GRP=['Ohne Kochstufe','Kochkunst I','Kochkunst II','Kochkunst III','Vorratskammer: Haltbar machen']
# ---------------- Fischrezepte (Angeln) ----------------
r(key='rotaug',grp=0,n='Gebratene Rotaugen',img=['rotauge'],por='2 Portionen',zeit='40 Minuten',
 zut=['4 Rotaugen (je ca. 20 cm)','1 Zitrone','3 EL Mehl','3 EL Öl oder Butterschmalz','Salz, Pfeffer','etwas Petersilie'],
 sch=['Fische mit dem Messerrücken gegen die Schuppenrichtung schuppen, ausnehmen, gründlich waschen und trocken tupfen.','Rotaugen haben viele feine Gräten. Darum die Fische auf beiden Seiten alle 5 mm quer bis auf die Mittelgräte einschneiden. So werden die feinen Gräten beim Braten knusprig.','Innen und außen salzen, pfeffern und mit etwas Zitronensaft beträufeln. Dann in Mehl wenden.','Öl in einer großen Pfanne erhitzen. Die Fische pro Seite 4 bis 5 Minuten goldbraun braten.','Mit Petersilie und Zitronenspalten servieren.'],
 warn='Süßwasserfisch immer ganz durchgaren: Das Fleisch muss sich leicht von der Gräte lösen.',
 tipp='Angeln darf man nur mit Angelschein und Erlaubnis für das Gewässer. Schonzeiten und Mindestmaße sind je nach Bundesland verschieden.')
r(key='forellek',grp=1,n='Forelle mit Bärlauchbutter',img=['forelle','baer'],por='2 Portionen',zeit='30 Minuten',
 zut=['2 Forellen (je ca. 300 g, küchenfertig)','1 Handvoll Bärlauch (ca. 30 g)','60 g weiche Butter','½ Zitrone','2 EL Mehl','2 EL Öl','Salz, Pfeffer'],
 sch=['Bärlauch waschen, trocken schütteln und fein hacken. Mit der weichen Butter und einer Prise Salz verkneten und kühl stellen.','Forellen innen und außen kalt abspülen, trocken tupfen, salzen und pfeffern. In Mehl wenden.','Öl in einer großen Pfanne erhitzen. Die Forellen bei mittlerer Hitze pro Seite 5 bis 6 Minuten braten.','Garprobe: Die Rückenflosse lässt sich leicht herausziehen.','Forellen auf Teller legen, Scheiben von der Bärlauchbutter darauf schmelzen lassen. Mit Zitrone servieren.'],
 warn='Bärlauch kann mit giftigem Maiglöckchen, Herbstzeitloser und Aronstab verwechselt werden. Nur Blätter nehmen, die stark nach Knoblauch riechen, und jedes Blatt einzeln prüfen.')
r(key='barschpf',grp=2,n='Barsch mit Pfifferlingen',img=['barsch','pfiff'],por='2 Portionen',zeit='30 Minuten',
 zut=['2 Barschfilets mit Haut (je ca. 150 g)','200 g Pfifferlinge','1 Schalotte','2 EL Butter','1 EL Öl','1 EL Mehl','Salz, Pfeffer','etwas Petersilie, Zitrone'],
 sch=['Pfifferlinge trocken mit einem Pinsel putzen, große halbieren. Schalotte fein würfeln.','Die Haut der Filets mehrmals leicht einritzen. Filets salzen und die Hautseite dünn mit Mehl bestäuben.','Öl und 1 EL Butter erhitzen. Filets auf der Hautseite 3 bis 4 Minuten knusprig braten, wenden und noch 1 Minute garen. Warm stellen.','In derselben Pfanne die restliche Butter schmelzen, Schalotte glasig dünsten, Pfifferlinge 4 bis 5 Minuten braten. Salzen, pfeffern, Petersilie dazu.','Filets auf den Pfifferlingen anrichten, mit etwas Zitrone beträufeln.'],
 warn='Die Rückenflosse des Barsches hat spitze Stacheln. Beim Schuppen und Filetieren vorsichtig sein. Pfifferlinge nicht mit dem Falschen Pfifferling verwechseln, der echte Lamellen hat.')
r(key='hechtkl',grp=3,n='Hechtklößchen in Brennnesselsoße',img=['hecht','nessel'],por='4 Portionen',zeit='1 Stunde',
 zut=['400 g Hechtfilet ohne Haut','1 Eiweiß','150 ml kalte Sahne (für die Klößchen)','Salz, Pfeffer, Muskatnuss','1,5 l Gemüsebrühe zum Garen','Für die Soße: 2 Handvoll junge Brennnesselspitzen, 1 Schalotte, 1 EL Butter, 200 ml Fischfond oder Gemüsebrühe, 100 ml Sahne'],
 sch=['Das Hechtfilet sorgfältig entgräten, am besten mit einer Pinzette. Dann in Stücke schneiden und mit Eiweiß und ½ TL Salz im Mixer fein pürieren.','Die kalte Sahne nach und nach unterrühren, mit Pfeffer und Muskat würzen. Die Masse 30 Minuten kalt stellen.','Brühe erhitzen, bis sie leicht siedet, aber nicht sprudelt. Mit zwei nassen Esslöffeln Klößchen formen und 8 bis 10 Minuten darin ziehen lassen.','Für die Soße Brennnesseln mit Handschuhen waschen und die Blätter abzupfen. Schalotte in Butter glasig dünsten, Brennnesseln zusammenfallen lassen, Fond und Sahne dazugeben, 5 Minuten köcheln und pürieren. Salzen und pfeffern.','Klößchen mit einer Schaumkelle aus der Brühe heben und in der Soße servieren.'],
 warn='Der Hecht hat viele feine, gegabelte Gräten. Das Filet darum sehr gründlich entgräten.',
 tipp='Alles muss gut gekühlt sein, dann werden die Klößchen schön locker.')

# ---------------- Vorratskammer und neue Rezepte ----------------
r(key='baerpesto',grp=1,n='Bärlauch-Pesto',img=['baer'],por='1 Glas (ca. 250 ml)',zeit='15 Minuten',
 zut=['100 g frische Bärlauchblätter','50 g Haselnüsse oder Pinienkerne','50 g Parmesan oder Bergkäse','150 ml Olivenöl','½ TL Salz','ein paar Spritzer Zitronensaft'],
 sch=['Bärlauch Blatt für Blatt prüfen, waschen und gut trocken tupfen.','Nüsse in einer Pfanne ohne Fett goldbraun rösten und abkühlen lassen.','Käse reiben. Bärlauch grob schneiden.','Alles mit dem Öl im Mixer oder mit dem Stabmixer fein zerkleinern. Mit Salz und Zitrone abschmecken.','In ein sauberes Glas füllen und mit etwas Öl bedecken. Im Kühlschrank hält es etwa eine Woche.'],
 warn='Bärlauch kann mit giftigem Maiglöckchen, Herbstzeitloser und Aronstab verwechselt werden. Jedes Blatt einzeln prüfen: Nur Blätter nehmen, die beim Zerreiben stark nach Knoblauch riechen. Vorsicht, der Geruch bleibt an den Fingern hängen.',
 tipp='Pflücke immer nur einzelne Blätter pro Pflanze. So wächst der Bärlauch im nächsten Frühling wieder.')
r(key='holgelee',grp=1,n='Holundergelee',img=['holu'],por='ca. 4 Gläser',zeit='1 Stunde',
 zut=['ca. 1,5 kg reife, schwarze Holunderdolden','etwas Wasser','750 ml Holundersaft (aus den Beeren)','Saft von 1 Zitrone','375 g Gelierzucker 2:1'],
 sch=['Nur ganz schwarze Beeren verwenden. Mit einer Gabel von den Dolden streifen, grüne Beeren und Stiele aussortieren.','Beeren mit wenig Wasser aufkochen und 10 Minuten köcheln lassen, bis sie platzen.','Durch ein Sieb mit einem Tuch abseihen und gut abtropfen lassen. Du brauchst 750 ml Saft.','Saft, Zitronensaft und Gelierzucker verrühren, aufkochen und 4 Minuten sprudelnd kochen lassen.','Gelierprobe: Einen Klecks auf einen kalten Teller geben. Wird er fest, sofort in heiß ausgespülte Gläser füllen und verschließen.'],
 warn='Holunderbeeren nie roh essen. Erst durch das Kochen werden die Stoffe zerstört, die Übelkeit machen. Nicht mit dem giftigen Zwergholunder verwechseln: Seine Dolden stehen aufrecht.')
r(key='pilzbutter',grp=1,n='Pilzbutter',img=['stein'],por='1 Schälchen',zeit='10 Minuten',
 zut=['125 g weiche Butter','1 bis 2 TL Pilzpulver (siehe Vorratskammer)','1 Prise Salz','etwas gehackte Petersilie','nach Wunsch 1 kleine Knoblauchzehe'],
 sch=['Butter eine Stunde vorher aus dem Kühlschrank nehmen.','Pilzpulver, Salz und Petersilie mit einer Gabel unter die weiche Butter rühren. Nach Wunsch Knoblauch fein reiben und dazugeben.','Auf Frischhaltefolie zu einer Rolle formen und kalt stellen.','In Scheiben auf warmes Brot, gebratenes Fleisch, Fisch oder Kartoffeln legen.'],
 tipp='Ein Sammler verrät: Mit Pulver aus dem Knoblauchschwindling schmeckt die Butter nach Pilz und Knoblauch zugleich.')
r(key='trsuppe',grp=2,n='Suppe aus Trockenpilzen',img=['stein','maron'],por='4 Portionen',zeit='45 Minuten (plus Einweichen)',
 zut=['30 g getrocknete Pilze','400 ml warmes Wasser zum Einweichen','1 Zwiebel','2 mittelgroße Kartoffeln','1 EL Butter','600 ml Gemüsebrühe','100 ml Sahne','Salz, Pfeffer, etwas Petersilie'],
 sch=['Die Pilze 30 Minuten im warmen Wasser einweichen.','Pilze herausnehmen und klein schneiden. Das Einweichwasser durch ein Sieb mit Küchenpapier gießen, so bleibt Sand zurück. Das Wasser aufheben, es hat viel Geschmack.','Zwiebel und Kartoffeln würfeln und in der Butter andünsten. Pilze kurz mitbraten.','Mit Brühe und Einweichwasser aufgießen und 20 Minuten köcheln lassen.','Sahne dazugeben, nach Wunsch halb pürieren. Mit Salz, Pfeffer und Petersilie abschmecken.'],
 tipp='Eine Handvoll getrocknete Pilze ersetzt etwa ein Pfund frische. Darum reicht so wenig.')
r(key='buchsalat',grp=0,n='Frühlingssalat mit Buchenblättern',img=['buchbl'],por='2 Portionen',zeit='15 Minuten',
 zut=['2 Handvoll ganz junge Buchenblätter (hellgrün und weich)','1 Handvoll Feldsalat oder Blattsalat','2 EL Rapsöl oder Walnussöl','1 EL milder Essig oder Zitronensaft','1 TL Honig','Salz, Pfeffer','nach Wunsch eine Handvoll geröstete Nüsse'],
 sch=['Nur ganz junge Blätter nehmen, die noch weich sind und am Rand feine Härchen haben. Ältere Blätter sind zäh.','Blätter waschen, trocken schleudern und harte Stiele abzupfen.','Öl, Essig, Honig, Salz und Pfeffer zu einer Soße verrühren.','Buchenblätter und Salat mischen, kurz vor dem Essen mit der Soße anmachen und mit Nüssen bestreuen.'],
 warn='Buchenblätter nur in kleinen Mengen als Teil des Salats essen.',
 tipp='Die Blätter schmecken nur wenige Tage nach dem Austrieb im Frühling gut, danach werden sie schnell hart.')
r(key='fsirup',grp=1,n='Fichtenspitzen-Sirup',img=['fspitz'],por='ca. 2 Flaschen (je 250 ml)',zeit='30 Minuten (plus 1 Tag Ziehen)',
 zut=['200 g junge, hellgrüne Fichtenspitzen','500 ml Wasser','400 g Zucker','1 EL Zitronensaft'],
 sch=['Fichtenspitzen im Mai sammeln, solange sie weich und hellgrün sind. Von jedem Baum nur wenige nehmen, nie den obersten Trieb.','Spitzen kurz waschen und mit dem Wasser aufkochen. Topf vom Herd nehmen und abgedeckt einen Tag ziehen lassen.','Durch ein Tuch abseihen und die Spitzen gut ausdrücken.','Den Sud mit Zucker und Zitronensaft aufkochen und etwa 15 Minuten leicht köcheln, bis er etwas dicker wird.','Heiß in saubere, ausgekochte Flaschen füllen und gut verschließen.'],
 warn='Nicht mit der giftigen Eibe verwechseln: Sie hat flache, weiche Nadeln und keine Spitzentriebe wie die Fichte.',
 tipp='Ein Sammler verrät: Ein Löffel Sirup im Tee schmeckt nach Wald. In Bayern und Österreich heißen die Spitzen Maiwipferl.')
r(key='trocknen',grp=4,n='Pilze trocknen',img=['stein','judas'],por='ca. 100 g aus 1 kg frischen Pilzen',zeit='4 bis 8 Stunden',
 zut=['frische, feste und madenfreie Pilze, zum Beispiel Steinpilze, Maronen, Birkenpilze, Totentrompeten oder Judasohren','ein Backofen oder ein Dörrgerät','Backpapier','saubere, gut schließende Gläser'],
 sch=['Pilze nur trocken putzen, nicht waschen. Mit Pinsel und Messer Erde entfernen.','In 3 bis 5 mm dünne Scheiben schneiden.','Nebeneinander auf Backpapier legen. Im Ofen bei 40 bis 50 °C trocknen. Einen Kochlöffel in die Ofentür klemmen, damit die Feuchtigkeit entweicht.','Fertig sind sie, wenn sie rascheln und brechen statt sich zu biegen.','Ganz abkühlen lassen und in Gläser füllen. Dunkel und trocken lagern, so halten sie viele Monate.','Vor dem Kochen 20 bis 30 Minuten in warmem Wasser einweichen und das Einweichwasser mitverwenden.'],
 warn='Trocknen macht giftige Pilze nicht essbar. Morcheln müssen auch getrocknet immer gut gegart werden. Pfifferlinge eignen sich nicht, sie werden zäh.')
r(key='pulver',grp=4,n='Pilzpulver zum Würzen',img=['toten'],por='1 kleines Glas',zeit='10 Minuten',
 zut=['ca. 50 g ganz trockene Pilze, zum Beispiel Steinpilze, Totentrompeten oder Knoblauchschwindlinge','eine Gewürzmühle oder ein kleiner Mixer'],
 sch=['Die getrockneten Pilze noch einmal 15 Minuten bei 50 °C in den Ofen legen. Sie müssen knusprig trocken sein.','Kurz abkühlen lassen und in der Gewürzmühle oder im Mixer fein mahlen.','Durch ein feines Sieb streichen, grobe Reste noch einmal mahlen.','In ein dunkles, gut schließendes Glas füllen.','Zum Würzen: 1 TL in Suppen, Soßen, Risotto, Bratkartoffeln oder Kräuterbutter.'],
 tipp='Ein Sammler verrät: Besonders gut wird das Pulver mit dem Knoblauchschwindling. Er riecht stark nach Knoblauch, und dieser Duft bleibt beim Trocknen erhalten. So würzt ein einziger Löffel nach Pilz und Knoblauch zugleich.')
r(key='einwecken',grp=4,n='Pilze einwecken',img=['pfiff','maron'],por='ca. 4 Gläser à 250 ml',zeit='2 Tage (2× etwa 1 bis 1½ Stunden)',
 zut=['1 kg feste, frische Pilze','1 l Wasser','1 TL Salz','2 EL Essig oder Saft von 1 Zitrone','Einmachgläser mit Gummiring und Klammern oder Twist-off-Gläser','ein großer Topf oder Einkochtopf'],
 sch=['Pilze putzen, große in Stücke schneiden. In Salzwasser mit Essig 5 Minuten kochen.','Pilze in saubere, heiß ausgespülte Gläser füllen. Mit dem Kochwasser bedecken, bis 2 cm unter den Rand.','Gläser verschließen, in den Topf stellen und mit Wasser umgeben. Bei 100 °C etwa 90 Minuten einkochen.','Abkühlen lassen und 1 bis 2 Tage stehen lassen.','Dann ein zweites Mal etwa 60 Minuten bei 100 °C einkochen.','Kühl und dunkel lagern und innerhalb eines Jahres aufbrauchen.'],
 warn='Warum zweimal? Pilze und Gemüse enthalten wenig Säure. Manche Bakterien, zum Beispiel die Erreger von Botulismus, bilden Sporen, die das erste Erhitzen überleben. Bis zum nächsten Tag keimen sie aus und werden beim zweiten Erhitzen abgetötet. Gläser mit gewölbtem Deckel, trüber oder blubbernder Flüssigkeit oder seltsamem Geruch nicht probieren, sondern wegwerfen. Einfacher und sicherer sind Trocknen oder Einfrieren.')

def card(x):
    imgs=''.join(f'<img src="m/{k}.webp" alt="">' for k in x['img'])
    neu=''
    box=(f'<div class="box warn"><b class="t">Wichtig:</b> {x["warn"]}</div>' if x.get('warn') else '')+(f'<div class="box tip"><b class="t">Tipp:</b> {x["tipp"]}</div>' if x.get('tipp') else '')
    return f'''<article class="rez" id="{x["key"]}">
<div class="rh"><div><h3>{x["n"]}{neu}</h3><div class="meta"><span>👥 {x["por"]}</span><span>⏱ {x["zeit"]}</span><span>🎮 {GRP[x["grp"]]}</span></div></div><div class="ri">{imgs}</div></div>
<div class="rb"><div class="zut"><b class="t">Zutaten</b><ul>{''.join(f"<li>{z}</li>" for z in x["zut"])}</ul></div>
<div class="sch"><b class="t">So geht es</b><ol>{''.join(f"<li>{z}</li>" for z in x["sch"])}</ol></div></div>{box}</article>'''

toc=''.join(f'<div class="tg"><b>{g}</b>'+''.join(f'<div>{x["n"]}{" <small>(bald im Spiel)</small>" if x.get("neu") else ""}</div>' for x in R if x['grp']==i)+'</div>' for i,g in enumerate(GRP))
body=''
for i,g in enumerate(GRP):
    body+=f'<section class="grp"><h2>{g}</h2>'+''.join(card(x) for x in R if x['grp']==i)+'</section>'

H=f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Wissenshof – Das Waldkochbuch</title>
<link href="https://fonts.googleapis.com/css2?family=Grandstander:wght@600;800&family=Nunito:wght@400;700;800&display=swap" rel="stylesheet">
<style>
@page{{size:A4;margin:13mm 14mm 14mm 14mm}}
:root{{--ink:#2b2014;--brown:#7a3b12;--orange:#c8642a;--green:#3f7a2a;--cream:#fbf3e2}}
*{{box-sizing:border-box}}body{{margin:0;font:10.4pt/1.42 Nunito,system-ui,sans-serif;color:var(--ink)}}
h1,h2,h3{{font-family:Grandstander,sans-serif;color:var(--brown);line-height:1.15}}
h2{{font-size:20pt;margin:0 0 3mm;padding-bottom:2mm;border-bottom:3px solid var(--orange);break-after:avoid}}
section{{break-before:page}}
.cover{{height:252mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;background:radial-gradient(ellipse at 50% 40%,#fbf3e2,#efe0bd);border-radius:8mm}}
.cover h1{{font-size:50pt;margin:4mm 0 0}}.cover .sub{{font:800 18pt Grandstander,sans-serif;color:var(--orange);margin:2mm 0 8mm}}
.cover .pics img{{height:55mm}}.cover .pics img+img{{height:42mm}}.cover .line{{max-width:125mm;font-size:12.5pt}}
.cover .icons{{display:flex;gap:3mm;margin:8mm 0 0}}.cover .icons img{{height:17mm}}
.box{{background:var(--cream);border-radius:3mm;padding:2.5mm 4mm;margin:2mm 0;break-inside:avoid;font-size:9.8pt}}
.box.warn{{background:#fde9df;border-left:1.8mm solid #c0392b}}.box.tip{{background:#e9f3df;border-left:1.8mm solid var(--green)}}
b.t{{font-family:Grandstander,sans-serif;color:var(--brown)}}
ul,ol{{margin:1mm 0 0;padding-left:5mm}}li{{margin:.7mm 0}}
.rez{{break-inside:avoid;border:1px solid #e6d8bb;border-radius:4mm;padding:3.5mm 4.5mm;margin:0 0 4.5mm;background:#fff}}
.rh{{display:flex;justify-content:space-between;align-items:center;gap:4mm}}
.rh h3{{font-size:15pt;margin:0 0 1mm}}.neu{{font:800 8.5pt Nunito,sans-serif;color:#fff;background:var(--green);border-radius:3mm;padding:.4mm 2.2mm;margin-left:2.5mm;vertical-align:middle}}
.meta span{{display:inline-block;font-size:9pt;color:#6b5a44;margin-right:4mm}}
.ri img{{height:15mm;margin-left:1mm}}
.rb{{display:grid;grid-template-columns:38% 1fr;gap:5mm;margin-top:2mm}}
.zut{{background:var(--cream);border-radius:3mm;padding:2.5mm 3.5mm;font-size:9.8pt}}
.toc{{columns:2;column-gap:10mm;font-size:11.5pt}}.tg{{break-inside:avoid;margin:0 0 4mm}}.tg b{{font-family:Grandstander,sans-serif;color:var(--green);font-size:13pt}}.tg div{{margin:.8mm 0}}
.rules li{{margin:1.6mm 0}}
</style></head><body>
<div class="cover">
 <div class="pics"><img src="m/huette.webp" alt=""><img src="m/lady.webp" alt=""></div>
 <h1>Das Waldkochbuch</h1><div class="sub">Alle Rezepte aus dem Wissenshof (Teil 1: Der Pilzkorb), zum echten Nachkochen</div>
 <p class="line">{len(R)} Rezepte mit Pilzen, Kräutern, Beeren, Nüssen und Fischen. Mit genauen Mengen, einfachen Schritten und den wichtigsten Sicherheitsregeln.</p>
 <div class="icons"><img src="m/stein.webp"><img src="m/baer.webp"><img src="m/heidel.webp"><img src="m/hasel.webp"><img src="m/holu.webp"><img src="m/kast.webp"></div>
</div>
<section><h2>Bevor du kochst: Die wichtigsten Regeln</h2>
<div class="box warn" style="font-size:10.6pt"><b class="t">Die goldene Regel:</b> Iss nur, was du <b>ganz sicher</b> kennst. Im Spiel sind die Merkmale vereinfacht. Lass deine Pilze im Zweifel immer von einer <b>Pilzberatungsstelle</b> prüfen (Pilzsachverständige der Deutschen Gesellschaft für Mykologie).</div>
<ul class="rules">
<li><b>Wildpilze immer gut garen</b>, insgesamt mindestens 15 Minuten. Nie roh essen. Nur junge, feste Pilze nehmen, alte und madige aussortieren.</li>
<li><b>Pilze im Korb</b> transportieren, nicht in der Plastiktüte. Noch am selben Tag putzen und verarbeiten.</li>
<li><b>Reste</b> schnell abkühlen, in den Kühlschrank stellen und innerhalb eines Tages nur einmal gut durcherhitzen.</li>
<li><b>Sauber sammeln:</b> nicht an Straßen, Hundewegen oder gedüngten Feldrändern. Beeren und Kräuter gründlich waschen, Kochen macht sie zusätzlich sicher.</li>
<li><b>Nur kleine Mengen</b> für den eigenen Bedarf sammeln. Steinpilz, Pfifferling, Rotkappe und Morcheln sind geschützt und dürfen nur in kleinen Mengen für die eigene Küche gesammelt werden. In Naturschutzgebieten ist Sammeln verboten.</li>
<li><b>Geschützte Pflanzen</b> wie Schlüsselblume oder Seidelbast bleiben stehen.</li>
<li><b>Kinder</b> sammeln und kochen nur zusammen mit Erwachsenen. Vorsicht an heißen Herdplatten und scharfen Messern.</li>
<li><b>Allergien</b> beachten, zum Beispiel bei Nüssen.</li>
</ul>
<div class="box"><b class="t">Wenn doch etwas passiert:</b> Bei Übelkeit, Erbrechen oder Durchfall nach einem Pilz- oder Pflanzengericht sofort den <b>Giftnotruf</b> anrufen (z. B. Berlin 030 19240) oder im Notfall die <b>112</b>. Reste und Putzabfälle aufheben, sie helfen beim Bestimmen.</div>
<h2 style="margin-top:7mm">Inhalt</h2>
<p>Die Rezepte sind so sortiert wie im Spiel: Neue Rezepte schaltest du im Haus im Wald unter <b>Lernen → Kochkunst</b> frei.</p>
<div class="toc">{toc}</div>
</section>
{body}
</body></html>'''
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kochbuch.html'),'w').write(H)
print(len(R),'Rezepte')
