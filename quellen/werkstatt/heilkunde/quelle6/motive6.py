# -*- coding: utf-8 -*-
"""Bildmotive für die fehlenden Bilder von Stufe 6 (noch nichts bestellt).
Gefäße stehen in jeder Zeile voll beschrieben, weil jedes Bild einzeln erzeugt wird."""
FL = 'eine schlanke Glasflasche mit weißem Bügelverschluss'
ST = 'ein dreiteiliger Dampfentsafter aus Edelstahl mit Glasdeckel und rotem Ablaufschlauch mit Klemme'
MO = 'ein heller Steinmörser mit Holzstößel'
TU = 'ein sauberes weißes Leinentuch über einer weißen Porzellanschale'
KL = 'eine kleine Flasche aus klarem Glas mit Schraubdeckel'
ET = ', vorn ein leeres cremefarbenes Papieretikett ohne jede Schrift'
def fertig(farbe, dazu): return f'{FL}, verschlossen, gefüllt mit {farbe} Saft{ET}, daneben {dazu}'
def voll(farbe): return f'{farbe} Saft läuft aus einem roten Schlauch in {FL}, der Bügelverschluss offen zur Seite geklappt, auf einem feuchten Tuch, dahinter {ST}'
def klein(farbe, dazu): return f'{KL}, gefüllt und verschlossen mit {farbe} Saft{ET}, daneben {dazu}'
M = {
 'hk6_auskochen': f'mehrere leere schlanke Glasflaschen mit Bügelverschluss liegen in einem großen Topf mit sprudelnd kochendem Wasser',
 'hk6_abfuellen_heiss': voll('dunkelroter'),
 'hk6_lagern': 'ein Holzregal in einer dunklen Vorratskammer mit verschlossenen schlanken Saftflaschen mit Bügelverschluss und leeren Papieretiketten',
 'hk6_dampf_aufbau': f'{ST}, zerlegt nebeneinander: unterer Wassertopf, in den aus einem Krug Wasser gegossen wird, Saftauffang mit Schlauch, gelochter Fruchtkorb, Deckel',
 'hk6_dampf_herd': f'{ST}, zusammengesetzt auf einem Küchenherd, Dampf steigt auf, Klemme am Schlauch geschlossen',
 'hk6_saftgrund_bereit': f'Küchentisch: {ST}, leere Flaschen mit Bügelverschluss, Metalltrichter, Tuch, eine Schüssel reifer Beeren',
 'hk6_holunder_bereit': f'Küchentisch: reife schwarze Holunderdolden in einer Schüssel, {ST}, {FL}, eine Schale Zucker, Krug Wasser',
 'hk6_holunder_vor': 'zwei Hände schneiden mit einer Küchenschere grüne unreife Beeren aus einer Dolde reifer schwarzer Holunderbeeren',
 'hk6_holunder_waschen': 'Hände in dünnen Handschuhen schwenken schwarze Holunderdolden in einer Schüssel mit klarem Wasser',
 'hk6_holunder_abfuellen': voll('tief dunkelroter'),
 'hk6_holunder_fertig': fertig('tief dunkelrotem', 'eine Dolde schwarzer Holunderbeeren'),
 'hk6_sanddorn_bereit': f'Küchentisch: Sanddornzweige mit orangen Beeren und schmalen silbergrünen Blättern, Gartenschere, Handschuhe, Schüssel, feines Sieb, {FL}',
 'hk6_sanddorn_schneiden': 'eine Hand im Lederhandschuh schneidet mit der Gartenschere einen Sanddornzweig mit orangen Beeren am Strauch ab',
 'hk6_sanddorn_schuetteln': 'zwei Hände schütteln einen gefrorenen, bereiften Sanddornzweig, orange Beeren fallen in eine weiße Schüssel',
 'hk6_sanddorn_passieren': 'ein Holzlöffel streicht orange Sanddornbeeren durch ein feines Metallsieb über einer weißen Schüssel, unten dicker oranger Saft',
 'hk6_sanddorn_fertig': fertig('dickem leuchtend orangem', 'ein Sanddornzweig'),
 'hk6_schlehe_bereit': f'Küchentisch: blau bereifte Schlehen in einer Schüssel, großer Topf mit Deckel, Wasserkessel, Sieb, {FL}, Schale Zucker',
 'hk6_schlehe_sammeln': 'eine Hand im Lederhandschuh pflückt blau bereifte Schlehen von einem dornigen Zweig mit Raureif, kaum Blätter',
 'hk6_schlehe_giessen': 'aus einem Wasserkessel wird dampfendes Wasser über ganze blaue Schlehen in einem weißen Emailletopf gegossen',
 'hk6_schlehe_seihen': 'roter Saft wird aus einem weißen Emailletopf durch ein Metallsieb mit ganzen blauen Schlehen in einen zweiten Topf gegossen',
 'hk6_schlehe_fertig': fertig('rubinrotem', 'ein Schlehenzweig mit blauen Früchten'),
 'hk6_johannis_bereit': f'Küchentisch: schwarze Johannisbeeren mit Rispen in einer Schüssel, {ST}, {FL}, Schale Zucker',
 'hk6_johannis_frucht': 'eine Hand pflückt eine Rispe reifer schwarzer Johannisbeeren vom Strauch mit dreilappigen Blättern',
 'hk6_johannis_vor': 'schwarze Johannisbeeren an Rispen werden in einem Metallsieb unter fließendem Wasser gewaschen',
 'hk6_johannis_abfuellen': voll('fast schwarzer'),
 'hk6_johannis_fertig': fertig('fast schwarzem', 'eine Rispe schwarzer Johannisbeeren'),
 'hk6_heidelsaft_bereit': f'Küchentisch: Waldheidelbeeren in einem Körbchen, {ST}, {FL}, Schale Zucker',
 'hk6_heidelsaft_sammeln': 'eine Hand pflückt einzelne blaue Waldheidelbeeren von niedrigen Sträuchlein im Wald, ohne Gerät',
 'hk6_heidelsaft_vor': 'blaue Waldheidelbeeren werden in einem Metallsieb unter fließendem Wasser gewaschen',
 'hk6_heidelsaft_abfuellen': voll('tiefblauer'),
 'hk6_heidelsaft_fertig': fertig('tiefblauem', 'ein Zweiglein Waldheidelbeeren'),
 'hk6_heidelsaft_trocken': 'ein Häufchen getrockneter, runzliger dunkler Heidelbeeren in einer kleinen Holzschale',
 'hk6_quitte_bereit': f'Küchentisch: gelbe Quitten mit grauem Flaum, Tuch, Messer, Holzbrett, {ST}, {FL}',
 'hk6_quitte_vor': 'zwei Hände reiben mit einem trockenen Tuch den grauen Flaum von einer gelben Quitte, halb blank',
 'hk6_quitte_schneiden': 'eine gelbe Quitte wird auf einem Holzbrett mit einem festen Messer in grobe Würfel geschnitten, Finger weit weg von der Klinge',
 'hk6_quitte_abfuellen': voll('goldgelber'),
 'hk6_quitte_fertig': fertig('goldgelbem', 'eine gelbe Quitte'),
 'hk6_nesselsaft_bereit': f'Küchentisch: junge Brennnesselspitzen, dicke Handschuhe, Holzbrett, Messer, {MO}, {TU}, {KL}',
 'hk6_nesselsaft_ernten': 'eine Hand im dicken Handschuh schneidet die hellgrüne Spitze einer jungen Brennnessel ohne Blüten ab',
 'hk6_nesselsaft_waschen': 'zwei Hände in Handschuhen waschen junge Brennnesselblätter in einer Schüssel Wasser',
 'hk6_nesselsaft_stampfen': f'gehackte Brennnesselblätter werden in {MO} zu grünem Brei gestampft',
 'hk6_nesselsaft_pressen': f'zwei Hände drehen ein Leinentuch mit grünem Brennnesselbrei fest zu, grüner Saft tropft in eine weiße Porzellanschale',
 'hk6_nesselsaft_fertig': klein('dunkelgrünem', 'ein Brennnesseltrieb'),
 'hk6_loewensaft_bereit': f'Küchentisch: junge Löwenzahnpflanzen mit Pfahlwurzel und gezähnten Blättern, ohne Blüten, Bürste, Messer, {MO}, {TU}, {KL}',
 'hk6_loewensaft_stechen': 'eine Hand sticht mit einem Messer eine junge Löwenzahnpflanze samt Wurzel aus einer Wiese, gezähnte Blätter, keine Blüte',
 'hk6_loewensaft_waschen': 'zwei Hände bürsten eine Löwenzahnwurzel mit Blättern in einer Schüssel Wasser sauber',
 'hk6_loewensaft_stampfen': f'gehackte Löwenzahnblätter und Wurzelstücke werden in {MO} zu grünem Brei gestampft',
 'hk6_loewensaft_pressen': 'zwei Hände drehen ein Leinentuch mit grünem Pflanzenbrei fest zu, trüber grüner Saft tropft in eine weiße Porzellanschale',
 'hk6_loewensaft_fertig': klein('trübem olivgrünem', 'ein gezähntes Löwenzahnblatt'),
 'hk6_wegsaft_bereit': f'Küchentisch: lange schmale Spitzwegerichblätter mit parallelen Adern, Holzbrett, Messer, {MO}, {TU}, {KL}',
 'hk6_wegsaft_pflueken': 'eine Hand pflückt ein langes schmales lanzettförmiges Spitzwegerichblatt mit fünf parallelen Adern, daneben braune walzenförmige Ähren auf langen Stielen',
 'hk6_wegsaft_waschen': 'lange schmale Spitzwegerichblätter mit parallelen Adern werden in einer Schüssel Wasser gewaschen',
 'hk6_wegsaft_stampfen': f'geschnittene schmale Spitzwegerichblätter werden in {MO} zu Brei gestampft',
 'hk6_wegsaft_pressen': 'zwei Hände drehen ein Leinentuch mit dunkelgrünem Blätterbrei fest zu, bräunlich grüner Saft tropft in eine weiße Porzellanschale',
 'hk6_wegsaft_fertig': klein('bräunlich grünem', 'ein schmales Spitzwegerichblatt'),
 'hk6_birke_bereit': 'auf einem Holzklotz: Handbohrer mit dünnem Bohrer, kurzes sauberes Röhrchen, leere Glasflasche, kleine Dose Baumwachs',
 'hk6_birke_baum': 'eine gesunde Birke mit dickem weißem Stamm im Vorfrühling, kahle Zweige mit geschlossenen Knospen, eine Hand misst den Stamm',
 'hk6_birke_bohren': 'zwei Hände bohren mit einem Handbohrer leicht schräg nach oben ein kleines Loch in einen dicken weißen Birkenstamm',
 'hk6_birke_tropfen': 'aus einem kleinen Röhrchen in einem weißen Birkenstamm tropft klares Wasser in eine angebundene Glasflasche',
 'hk6_birke_wachs': 'ein Finger verschließt ein kleines Loch in einem weißen Birkenstamm mit gelblichem Baumwachs',
 'hk6_birke_fertig': fertig('wasserklarem', 'ein kahler Birkenzweig mit Kätzchen'),
 'hk6_krautsaft_bereit': 'Küchentisch: ein Weißkohlkopf, Schale Salz, Krauthobel aus Holz, Krautstampfer aus Holz, graublauer Steinguttopf',
 'hk6_krautsaft_hobeln': 'Weißkohl wird auf einem Holz-Krauthobel in feine Streifen gehobelt, die Hand hält den Kohl mit Abstand zur Klinge',
 'hk6_krautsaft_stampfen': 'ein Holzstampfer stampft gesalzenes Weißkraut in einem graublauen Steinguttopf, Saft steht darüber',
 'hk6_krautsaft_topf': 'ein graublauer Steinguttopf, Weißkraut ganz unter Saft, darauf ein Kohlblatt und zwei saubere Flusssteine',
 'hk6_krautsaft_fertig': fertig('trübem hellgelbem', 'ein Schälchen Sauerkraut'),
 'hk6_kartoffel_bereit': f'Küchentisch: frische gelbe Kartoffeln, Schälmesser, Reibe, {TU}, {KL}',
 'hk6_kartoffel_schaelen': 'zwei Hände schälen eine gelbe Kartoffel dick mit einem Küchenmesser, das Fleisch überall hell',
 'hk6_kartoffel_reiben': 'eine geschälte Kartoffel wird auf einer Metallreibe in eine Schüssel gerieben, Finger mit Abstand',
 'hk6_kartoffel_stampfen': f'geriebene Kartoffel wird in {MO} zu feinem nassem Brei gestampft',
 'hk6_kartoffel_pressen': 'zwei Hände drehen ein Leinentuch mit Kartoffelbrei fest zu, trüber heller Saft tropft in eine weiße Porzellanschale',
 'hk6_kartoffel_weg': 'eine Hand gießt braun gewordenen Saft aus einer weißen Porzellanschale in ein Spülbecken',
 'hk6_kartoffel_fertig': klein('trübem hellbeigem', 'eine geschälte Kartoffel'),
}

# Zweiter Versuch für die 15 aussortierten Bilder der Serie386 (noch nicht bestellt, erst nach Heikos Ja)
DT = 'ein Dampfentsafter aus drei gestapelten Edelstahltöpfen mit Edelstahlgriffen, flachem Boden, Glasdeckel mit Metallknopf und rotem Ablaufschlauch mit Klemme'
LEER = 'eine vollkommen leere, saubere schlanke Glasflasche mit weißem Bügelverschluss'
WH = 'wilde Waldheidelbeeren (Vaccinium myrtillus): sehr kleine, einzeln stehende, fast schwarzblaue runde Beeren an niedrigen grünen kantigen Stängeln mit kleinen hellgrünen, spitzen, fein gesägten Blättern'
NEU = {
 'hk6_saftgrund_bereit': f'Küchentisch: {DT}, mehrere leere Flaschen mit Bügelverschluss, Metalltrichter, Tuch, eine Schüssel reifer Beeren',
 'hk6_sanddorn_bereit': f'Küchentisch: Sanddornzweige mit orangen Beeren und schmalen silbergrünen Blättern, Gartenschere, Handschuhe, leere Schüssel, feines Sieb, {LEER}',
 'hk6_johannis_bereit': f'Küchentisch: schwarze Johannisbeeren mit Rispen in einer Schüssel, {DT}, {LEER}, Schale Zucker',
 'hk6_quitte_bereit': f'Küchentisch: ganze gelbe Quitten mit grauem Flaum, trockenes Tuch, Messer, leeres Holzbrett, {DT}, {LEER}',
 'hk6_heidelsaft_bereit': f'Küchentisch: ein Körbchen voll {WH}, {DT}, {LEER}, Schale Zucker',
 'hk6_heidelsaft_sammeln': f'eine Hand pflückt im Wald einzelne Beeren; {WH}',
 'hk6_heidelsaft_vor': 'sehr kleine, fast schwarzblaue wilde Waldheidelbeeren, erbsengroß und kleiner, mit dunklen Saftflecken, werden in einem Metallsieb unter fließendem Wasser gewaschen',
 'hk6_heidelsaft_trocken': 'eine kleine Holzschale mit getrockneten wilden Waldheidelbeeren: winzige, runzlige, schwarze Kügelchen, klein wie Pfefferkörner',
 'hk6_heidelsaft_abfuellen': f'sehr dunkler violettroter Saft läuft aus dem roten Schlauch in eine schlanke Glasflasche mit offen zur Seite geklapptem Bügelverschluss auf einem Tuch, dahinter {DT}',
 'hk6_heidelsaft_fertig': f'eine schlanke Glasflasche mit weißem Bügelverschluss, verschlossen, gefüllt mit sehr dunklem violettrotem Saft, vorn ein leeres cremefarbenes Papieretikett ohne jede Schrift, daneben ein Zweiglein; {WH}',
 'hk6_loewensaft_waschen': 'zwei Hände bürsten in einer Schüssel Wasser eine junge Löwenzahnpflanze mit Wurzel und gezähnten Blättern sauber, nur Blätter und Wurzel, keine Blüten und keine Knospen',
 'hk6_loewensaft_stampfen': 'gehackte grüne Löwenzahnblätter und Wurzelstücke werden in einem hellen Steinmörser mit Holzstößel zu grünem Brei gestampft, nur Blätter und Wurzeln, keine Blüten',
 'hk6_birke_bohren': 'zwei Hände bohren mit einem Handbohrer in einen lebenden, stehenden Birkenstamm etwa kniehoch, leicht schräg nach oben; unten Waldboden mit Moos, der Stamm läuft oben aus dem Bild heraus und ist nirgends abgesägt',
 'hk6_birke_wachs': 'ein Finger verschließt mit gelblichem Baumwachs ein kleines Loch in einem lebenden, stehenden Birkenstamm; unten Waldboden mit Moos, der Stamm läuft oben aus dem Bild heraus und ist nirgends abgesägt',
 'hk6_krautsaft_topf': 'ein graublauer Steinguttopf von schräg oben, fein gehobeltes Weißkraut ganz unter trübem Saft, darauf ein großes glattes blassgrünes Weißkohlblatt mit dicker heller Mittelrippe und zwei saubere graue Flusssteine',
}
