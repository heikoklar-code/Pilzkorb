# -*- coding: utf-8 -*-
"""Wissen und Lernkontrolle zu Stufe 3. Je Eintrag 3 Merksätze und 3 Fragen (Frage, richtig, falsch, falsch)."""
LERNEN = {
 'zwiebelsirup': (['Zucker oder Honig zieht den Saft aus der Zwiebel.', 'Dass der Sirup den Husten verkürzt, ist nicht bewiesen.', 'Sirup mit Honig nie an Kinder unter einem Jahr.'], [
   ('Warum steht nach ein paar Stunden Saft im Glas?', 'Der Zucker zieht ihn aus der Zwiebel.', 'Die Zwiebel schmilzt.', 'Aus der Luft sammelt sich Wasser.'),
   ('Wer darf keinen Sirup mit Honig bekommen?', 'Kinder unter einem Jahr', 'Schulkinder', 'Großeltern'),
   ('Was tust du bei Luftnot?', 'sofort die 112 rufen', 'mehr Sirup löffeln', 'bis morgen warten')]),
 'thymiansirup': (['Zugedeckt ziehen lassen, damit der Duft im Sud bleibt.', 'Thymian wird seit langem bei Husten mit Schleim genommen.', 'Dauert Husten länger als eine Woche, gehört er zum Arzt.'], [
   ('Warum deckst du beim Ziehen zu?', 'damit der Duft nicht mit dem Dampf entweicht', 'damit der Thymian schneller wächst', 'damit es Farbe verliert'),
   ('Wobei hat Thymian einen alten guten Ruf?', 'Husten mit Schleim bei Erkältung', 'gebrochene Knochen', 'Zahnschmerzen'),
   ('Wann gehört Husten zum Arzt?', 'wenn er länger als eine Woche dauert', 'erst nach einem Jahr', 'nie')]),
 'rettich': (['Der Honig zieht den Saft aus dem Rettich, unten tropft er ins Glas.', 'Wer Gallensteine hat, lässt den schwarzen Rettich.', 'Wegen des Honigs nie für Kinder unter einem Jahr.'], [
   ('Wozu bohrst du unten ein Loch?', 'damit der Saft ins Glas tropft', 'damit Luft hineinpfeift', 'damit der Rettich wächst'),
   ('Wer soll keinen schwarzen Rettich nehmen?', 'wer Gallensteine hat', 'wer gern liest', 'wer im Garten arbeitet'),
   ('Was füllst du in die Mulde?', 'Honig', 'heißes Öl', 'Kochsalz')]),
 'zwiebelsack': (['Nur angenehm warm, vorher am Unterarm prüfen.', 'Nichts ins Ohr, auch kein Zwiebelsaft.', 'Kind unter zwei Jahren mit Ohrenweh und Fieber: zum Arzt.'], [
   ('Wo prüfst du die Wärme?', 'an der Innenseite des Unterarms', 'mit dem Fuß', 'gar nicht'),
   ('Was darf ins Ohr hinein?', 'nichts', 'ein Stück Zwiebel', 'heißer Saft'),
   ('Wann geht ihr zum Arzt?', 'wenn hinter dem Ohr eine Schwellung ist', 'wenn die Zwiebel riecht', 'wenn die Mütze drückt')]),
 'kartwickel': (['Außen wird der Wickel schneller mild als innen.', 'Vor dem Auflegen am Unterarm prüfen.', 'Nicht bei Fieber und nicht auf offene Haut.'], [
   ('Warum prüfst du die Wärme am Unterarm?', 'Innen bleiben die Kartoffeln lange heiß.', 'Damit sie schneller garen.', 'Damit der Arm nicht friert.'),
   ('Wann lässt du den Wickel weg?', 'bei Fieber', 'an einem Sonntag', 'im Winter'),
   ('Was machst du, wenn er unangenehm wird?', 'sofort abnehmen', 'noch ein Tuch darauf', 'aushalten')]),
 'quarkwickel': (['Quark soll kühl sein, nicht eiskalt.', 'Nie auf offene Wunden.', 'Nach 15 bis 20 Minuten ist er warm und kommt weg.'], [
   ('Wie soll der Quark sein?', 'kühl, aber nicht eiskalt', 'kochend heiß', 'tiefgefroren'),
   ('Wohin darf der Quarkwickel nicht?', 'auf offene Wunden', 'auf heile Haut', 'auf einen warmen Knöchel'),
   ('Wann kommt er ab?', 'wenn er nach etwa 15 bis 20 Minuten warm ist', 'erst nach drei Tagen', 'nie')]),
 'kohlwickel': (['Die Mittelrippe kommt weg, dann walzt man die Blätter bis zum Saft.', 'Bei Knie-Arthrose kann der Wickel Schmerzen lindern.', 'Juckt oder brennt es, sofort abnehmen.'], [
   ('Warum walzt du die Blätter?', 'damit Saft austritt und sie weich anliegen', 'damit sie bitter werden', 'damit sie schneller schimmeln'),
   ('Wobei hat eine Studie eine Hilfe gezeigt?', 'Schmerzen bei Knie-Arthrose', 'Knochenbruch', 'Fieber'),
   ('Wann nimmst du den Wickel ab?', 'wenn es juckt oder brennt', 'wenn er grün aussieht', 'nie')]),
 'inhalieren': (['Schüssel auf den Tisch, nie auf den Schoß.', 'Nichts für Kinder, die Verbrühungsgefahr ist groß.', 'Bei Asthma vorher den Arzt fragen.'], [
   ('Wo steht die Schüssel?', 'fest auf dem Tisch', 'auf dem Schoß', 'auf dem Bett'),
   ('Für wen ist Dampf nichts?', 'für Kinder', 'für Erwachsene mit Schnupfen', 'für die Oma, die gern Tee trinkt'),
   ('Wer fragt vorher den Arzt?', 'wer Asthma hat', 'wer blaue Augen hat', 'wer Kuchen mag')]),
 'fussbad': (['Lauwarm beginnen und heißes Wasser langsam am Rand zugießen.', 'Nicht bei Krampfadern, Thrombose oder krankem Herz.', 'Danach Wollsocken an und eine halbe Stunde ruhen.'], [
   ('Wohin gießt du das heiße Wasser?', 'am Rand, nicht auf die Füße', 'direkt auf die Zehen', 'in die Socken'),
   ('Wer lässt das Bad weg?', 'wer Krampfadern hat', 'wer gern wandert', 'wer Bücher liest'),
   ('Was folgt nach dem Bad?', 'Socken an und ruhen', 'barfuß in den Schnee', 'sofort rennen')]),
 'wadenwickel': (['Nur bei warmen Händen und Füßen, nie bei Frösteln.', 'Das Wasser ist körperwarm, nicht kalt.', 'Ein Baby unter drei Monaten mit 38 Grad gehört sofort zum Arzt.'], [
   ('Wann legst du keinen Wickel an?', 'wenn die Füße kalt sind', 'wenn die Füße warm sind', 'wenn es draußen regnet'),
   ('Wie warm ist das Wasser?', 'nur wenig kühler als die Haut', 'eiskalt', 'kochend'),
   ('Was tust du bei einem Baby unter drei Monaten mit 38 Grad?', 'sofort zum Arzt', 'Wickel und abwarten', 'nichts')]),
 'kirschkern': (['Die Kerne müssen ganz trocken sein, sonst schimmelt das Kissen.', 'Beim Wärmen dabeibleiben, es kann brennen.', 'Vor dem Auflegen schütteln und am Unterarm prüfen.'], [
   ('Warum müssen die Kerne ganz trocken sein?', 'sonst schimmeln sie im Kissen', 'sonst werden sie rot', 'sonst wachsen Bäume'),
   ('Was darfst du nicht tun, während das Kissen wärmt?', 'weggehen und vergessen', 'die Uhr stellen', 'nachschauen'),
   ('Wer bekommt kein warmes Kissen ins Bett?', 'Babys', 'Großväter beim Lesen', 'Kinder, die schon groß sind')]),
 'haferbad': (['Haferstrohbad ist eine alte Hilfe bei juckender, trockener Haut.', 'Lauwarm baden, nicht heiß.', 'Nicht bei Fieber, schwerem Herzleiden oder großflächig nässender Haut.'], [
   ('Wobei nimmt man Haferstrohbad?', 'bei juckender, trockener Haut', 'bei Zahnweh', 'bei Knochenbruch'),
   ('Wie warm ist das Wasser?', 'lauwarm', 'kochend', 'eiskalt'),
   ('Wann lässt du es?', 'bei Fieber', 'bei trockener Haut', 'am Samstag')]),
}
