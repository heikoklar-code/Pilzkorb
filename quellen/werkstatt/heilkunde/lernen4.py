# -*- coding: utf-8 -*-
"""Wissen und Lernkontrolle zu Stufe 4. Je Eintrag 3 Merksätze und 3 Fragen (Frage, richtig, falsch, falsch)."""
LERNEN = {
 'ringeloel': (['Ringelblumenöl ist zum Einreiben bei rauer oder gereizter Haut.', 'Die Blüten müssen ganz trocken sein, und das Öl muss sie bedecken.', 'Wer Korbblütler nicht verträgt, lässt es weg.'], [
   ('Wie kommen die Blüten ins Glas?', 'ganz getrocknet', 'nass vom Regen', 'mit Wurzel und Erde'),
   ('Wofür ist das Öl?', 'zum Einreiben rauer Haut', 'für den Salat', 'gegen Husten'),
   ('Wer sollte es weglassen?', 'wer Korbblütler nicht verträgt', 'wer gern gärtnert', 'wer Linkshänder ist')]),
 'rotoel': (['Echtes Johanniskraut hat helle Pünktchen im Blatt, und die Knospe färbt rot.', 'Das Rotöl wird nach vier bis sechs Wochen im Hellen rot.', 'Nach dem Einreiben nicht in die pralle Sonne.'], [
   ('Woran erkennst du Johanniskraut?', 'an hellen Pünktchen im Blatt', 'an weißen Blüten', 'am Knoblauchgeruch'),
   ('Welche Farbe bekommt das Öl?', 'rot', 'blau', 'grün wie Gras'),
   ('Was meidest du nach dem Einreiben?', 'die pralle Sonne', 'den Schatten', 'das Trinken')]),
 'lavendeloel': (['Lavendelöl ist ein altes Hausmittel zum Ruhigwerden.', 'Die Blüten müssen trocken ins Glas.', 'Erst am Arm probieren und nie in die Augen.'], [
   ('Wie trocknet man Lavendel?', 'als Büschel kopfüber aufgehängt', 'in einer Plastiktüte', 'im Wasserglas'),
   ('Was machst du vor dem ersten Benutzen?', 'einen Tupfer am Arm probieren', 'einen Löffel trinken', 'in die Augen tropfen'),
   ('Ist die Wirkung bewiesen?', 'Nein, es ist ein altes Hausmittel.', 'Ja, sicher.', 'Ja, es ersetzt den Arzt.')]),
 'kamilloel': (['Echte Kamille hat einen hohlen Blütenboden.', 'Im Wasserbad wird das Öl warm, ohne zu verbrennen.', 'Wer Korbblütler nicht verträgt, lässt es weg.'], [
   ('Woran erkennst du echte Kamille?', 'am hohlen Blütenboden', 'an blauen Blüten', 'an stacheligen Blättern'),
   ('Wie wird das Öl warm?', 'im Wasserbad', 'direkt auf der Flamme', 'in der Glut'),
   ('Wohin gehört das Öl nicht?', 'in die Augen', 'auf trockene Ellbogen', 'auf raue Schienbeine')]),
 'gaensoel': (['Gänseblümchenöl ist ein altes Hausmittel bei blauen Flecken.', 'Die Köpfchen brauchen lange zum Trocknen.', 'Nicht auf offene Wunden.'], [
   ('Wofür nahm man das Öl?', 'bei blauen Flecken', 'gegen Zahnweh', 'zum Kochen'),
   ('Wo pflückst du?', 'auf einer ungedüngten Wiese', 'am Straßenrand', 'auf der Hundewiese'),
   ('Etwas schwillt stark an. Was tust du?', 'zum Arzt gehen', 'mehr Öl nehmen', 'eine Woche warten')]),
 'arnikaoel': (['Arnika ist geschützt, wir kaufen die Blüten in der Apotheke.', 'Das Öl ist nur für außen und nur auf heiler Haut.', 'Nichts für Kinder unter zwölf.'], [
   ('Woher kommen die Blüten?', 'aus der Apotheke', 'von der Bergwiese', 'vom Straßenrand'),
   ('Wie benutzt du das Öl?', 'nur außen auf heiler Haut', 'als Tee trinken', 'auf offene Wunden'),
   ('Für wen ist es nichts?', 'für Kinder unter zwölf', 'für Wanderer', 'für Gärtner')]),
 'kraeuteressig': (['Die Kräuter müssen ganz vom Essig bedeckt sein.', 'Bärlauch kann man mit giftigen Pflanzen verwechseln, also Blatt für Blatt prüfen.', 'Schimmel heißt wegwerfen.'], [
   ('Was passiert, wenn Kräuter herausschauen?', 'sie können schimmeln', 'sie schmecken süßer', 'nichts'),
   ('Welche giftige Pflanze sieht wie Bärlauch aus?', 'das Maiglöckchen', 'der Löwenzahn', 'die Brennnessel'),
   ('Womit füllst du auf?', 'mit Apfelessig', 'mit Leitungswasser', 'mit Milch')]),
 'salbeiessig': (['Salbeiessig benutzt man nur verdünnt im Waschwasser.', 'Er erfrischt, gegen Schwitzen ist er nicht bewiesen.', 'Nicht trinken, nicht in die Augen.'], [
   ('Wie benutzt du ihn?', 'verdünnt im Waschwasser', 'pur auf die Haut', 'als Getränk'),
   ('Was machst du mit den Blättern zuerst?', 'anwelken lassen', 'in Wasser kochen', 'einfrieren'),
   ('Wohin darf er nicht?', 'auf wunde Haut', 'ins Waschwasser', 'in eine Glasflasche')]),
 'oxymel': (['Sauerhonig nimmt man löffelweise in Wasser.', 'Nie für Kinder unter einem Jahr.', 'Bei Luftnot oder langem Husten zum Arzt.'], [
   ('Was steckt im Sauerhonig?', 'Honig und Essig', 'Zucker und Milch', 'Salz und Öl'),
   ('Für wen ist er verboten?', 'für Kinder unter einem Jahr', 'für Erwachsene', 'für Großeltern'),
   ('Der Husten geht schon zwei Wochen. Was tust du?', 'zum Arzt gehen', 'mehr Honig essen', 'nichts')]),
 'nesselessig': (['Brennnesseln schneidet man mit Handschuhen.', 'Das Haarwasser kommt nach dem Waschen abgekühlt über den Kopf.', 'Im Kühlschrank aufheben und in zwei Tagen verbrauchen.'], [
   ('Wann kommt das Wasser auf den Kopf?', 'nach dem Waschen, abgekühlt', 'kochend heiß', 'vor dem Schlafen ins Kissen'),
   ('Wie lange hält es sich?', 'nur etwa zwei Tage im Kühlschrank', 'ein ganzes Jahr', 'für immer'),
   ('Was schützt deine Hände beim Ernten?', 'Handschuhe', 'Essig', 'nichts, das muss brennen')]),
 'thymianoel': (['Rebeln heißt, die Blättchen vom Stiel streifen.', 'Das Öl ist zum Einreiben, nicht für die Küche.', 'Bei kleinen Kindern lassen wir es, und nie ins Gesicht.'], [
   ('Was heißt rebeln?', 'die Blättchen vom Stiel streifen', 'den Thymian kochen', 'die Wurzel ausgraben'),
   ('Wohin reibst du das Öl?', 'auf Brust und Rücken', 'unter die Nase', 'in die Augen'),
   ('Bei wem lassen wir es?', 'bei kleinen Kindern', 'bei Opa', 'bei Wanderern')]),
 'spitzoel': (['Spitzwegerich hat lange, schmale Blätter mit geraden Adern.', 'Die Blätter müssen ganz trocken sein.', 'Das Öl kommt auf heile Haut, nicht in die Wunde.'], [
   ('Wie sehen die Blätter aus?', 'lang und schmal mit geraden Adern', 'rund wie ein Teller', 'gefiedert wie beim Farn'),
   ('Wann sind sie trocken genug?', 'wenn sie knistern', 'wenn sie noch saftig sind', 'gleich nach dem Pflücken'),
   ('Wo sammelst du?', 'abseits von Wegen und Straßen', 'am Parkplatz', 'auf der Hundewiese')]),
}
