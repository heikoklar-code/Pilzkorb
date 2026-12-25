# -*- coding: utf-8 -*-
"""Wissen und Lernkontrolle zu Stufe 1. Je Eintrag 3 Merksätze und 3 Fragen (Frage, richtig, falsch, falsch)."""
LERNEN = {
 'kamille': (['Echte Kamille hat innen einen hohlen Blütenboden und duftet würzig.', 'Beim Ziehen bleibt der Deckel drauf, damit die Duftstoffe im Tee bleiben.', 'Wer Korbblütler nicht verträgt, trinkt keine Kamille.'], [
   ('Woran erkennst du die Echte Kamille?', 'am hohlen Blütenboden und am würzigen Duft', 'an roten Blüten', 'an stacheligen Blättern'),
   ('Warum kommt ein Deckel auf den Tee?', 'Damit die Duftstoffe nicht mit dem Dampf davonfliegen.', 'Damit er schneller kalt wird.', 'Damit er süßer wird.'),
   ('Wer sollte Kamille weglassen?', 'wer Korbblütler nicht verträgt', 'wer gern wandert', 'wer Brot mag')]),
 'minze': (['Pfefferminze hat einen vierkantigen Stängel und riecht kühl.', 'Sie wird bei Völlegefühl und Blähungen getrunken.', 'Bei Sodbrennen kann sie es schlimmer machen.'], [
   ('Wie fühlt sich der Stängel der Minze an?', 'vierkantig', 'hohl und rund', 'holzig wie ein Ast'),
   ('Wann trinkt man Pfefferminztee?', 'bei Völlegefühl und Blähungen', 'bei einem Knochenbruch', 'gegen Sonnenbrand'),
   ('Wer sollte vorsichtig sein?', 'wer oft Sodbrennen oder Gallensteine hat', 'wer viel läuft', 'wer früh aufsteht')]),
 'melisse': (['Melisse riecht nach Zitrone.', 'Sie duftet am stärksten vor der Blüte.', 'Man trinkt sie bei Unruhe und zum Einschlafen.'], [
   ('Wonach riecht die Melisse?', 'nach Zitrone', 'nach Zwiebel', 'nach Rauch'),
   ('Wann erntest du sie am besten?', 'vor der Blüte', 'wenn sie verblüht ist', 'mitten im Winter'),
   ('Wobei trinkt man Melissentee?', 'bei Unruhe und zum Einschlafen', 'gegen eine Schnittwunde', 'gegen Zahnschmerzen')]),
 'linde': (['Die Blüten werden mit dem Flügelblatt gepflückt.', 'Man trinkt den Tee heiß bei Erkältung.', 'Honig erst in den trinkwarmen Tee, nie für Kinder unter einem Jahr.'], [
   ('Was pflückst du mit den Blüten?', 'das schmale Flügelblatt', 'die Rinde', 'die Wurzel'),
   ('Wann rührst du den Honig ein?', 'wenn der Tee trinkwarm ist', 'ins kochende Wasser', 'schon beim Trocknen'),
   ('Wer bekommt keinen Honig?', 'Kinder unter einem Jahr', 'Erwachsene', 'Großeltern')]),
 'salbei': (['Salbeitee ist bei rauem Hals zum Gurgeln gut.', 'Er enthält Thujon, zu viel davon schadet.', 'Nichts für Kinder, Jugendliche, Schwangere und Stillende.'], [
   ('Wie nimmst du Salbeitee bei rauem Hals?', 'gurgeln und ausspucken', 'kannenweise trinken', 'kochend heiß schlucken'),
   ('Welcher Stoff im Salbei kann zu viel werden?', 'Thujon', 'Zucker', 'Stärke'),
   ('Für wen ist er nichts?', 'für Schwangere und Stillende', 'für Sänger', 'für Lehrer')]),
 'fenchel': (['Die Fenchelfrüchte vorher leicht andrücken.', 'Nicht für Kinder unter vier, auch Schwangere und Stillende lassen ihn besser.', 'Erwachsene trinken ihn nicht länger als zwei Wochen am Stück.'], [
   ('Was tust du vor dem Aufgießen?', 'die Früchte leicht andrücken', 'sie in Fett braten', 'sie zu feinem Mehl mahlen'),
   ('Ab wann dürfen Kinder Fencheltee trinken?', 'frühestens ab vier Jahren', 'gleich nach der Geburt', 'ab sechs Monaten'),
   ('Wie lange trinkst du ihn höchstens täglich?', 'zwei Wochen', 'ein ganzes Jahr', 'so lange man will')]),
 'nesseltee': (['Gepflückt werden junge Spitzen, mit Handschuhen.', 'Der Tee treibt das Wasser und spült die Harnwege durch.', 'Bei krankem Herz oder kranken Nieren keine Kur.'], [
   ('Was pflückst du?', 'die jungen Spitzen', 'die Wurzel', 'die alten braunen Stängel'),
   ('Was macht der Tee?', 'Er treibt das Wasser.', 'Er macht satt.', 'Er heilt Knochen.'),
   ('Wer lässt die Kur?', 'wer ein krankes Herz oder kranke Nieren hat', 'wer gern Salat isst', 'wer einen Garten hat')]),
 'holubluete': (['Holunder ist ein Strauch aus Holz und duftet süß.', 'Die Dolden nur ausschütteln, nicht waschen.', 'Krautiger, übel riechender oder gefleckter Stängel: stehen lassen.'], [
   ('Was ist der Schwarze Holunder?', 'ein Strauch mit hartem Holz', 'eine weiche Staude', 'ein Gras'),
   ('Wie reinigst du die Dolden?', 'kurz ausschütteln', 'lange waschen', 'in Essig legen'),
   ('Der Stängel ist hohl und rot gefleckt. Was tust du?', 'stehen lassen, das kann Schierling sein', 'trotzdem mitnehmen', 'eine Blüte kosten')]),
 'thymian': (['Geschnitten werden die weichen oberen Triebe.', 'Thymiantee ist bei Husten mit Schleim anerkannt.', 'Honig nie für Kinder unter einem Jahr.'], [
   ('Welche Triebe schneidest du?', 'die weichen oberen', 'bis ins alte Holz', 'die Wurzeln'),
   ('Wobei trinkt man Thymiantee?', 'bei Husten mit Schleim', 'bei Nasenbluten', 'bei Ohrenschmerzen'),
   ('Wer lässt ihn weg?', 'wer Lippenblütler nicht verträgt', 'wer viel liest', 'wer gern Äpfel isst')]),
 'wegerich': (['Ein sauberes Blatt quetschen und den Saft auf den Stich reiben.', 'Die Wirkung beim Stich ist nicht bewiesen.', 'Schwellung im Gesicht, Atemnot oder Stich im Mund: 112.'], [
   ('Was machst du mit dem Blatt?', 'quetschen, bis Saft kommt', 'kochen und essen', 'trocknen und rauchen'),
   ('Jemand wird in den Mund gestochen. Was tust du?', 'sofort die 112 rufen', 'ein Blatt kauen', 'bis morgen warten'),
   ('Wo pflückst du das Blatt?', 'abseits vom Weg', 'am Straßenrand', 'auf der Hundewiese')]),
 'buendel': (['Geerntet wird an einem trockenen Vormittag.', 'Kleine Sträuße kopfüber in den Schatten hängen.', 'Erst raschelnd trocken ins Glas, mit Name und Datum.'], [
   ('Wohin hängst du die Sträuße?', 'schattig und luftig', 'in die pralle Sonne', 'ins Badezimmer'),
   ('Wann sind die Kräuter fertig?', 'wenn sie rascheln und bröseln', 'wenn sie noch biegsam sind', 'nach einer Stunde'),
   ('Was schreibst du aufs Glas?', 'Name und Datum', 'gar nichts', 'nur den Preis')]),
 'blueten': (['Offene Blüten am Vormittag pflücken und welche stehen lassen.', 'Einzeln nebeneinander auf Papier in den Schatten.', 'Trocken, dunkel und höchstens ein Jahr aufheben.'], [
   ('Wie legst du die Blüten hin?', 'einzeln nebeneinander', 'als dicken Haufen', 'in eine Tüte'),
   ('Warum lässt du welche stehen?', 'für die Bienen und die Samen', 'weil sie giftig werden', 'damit der Garten kahl wird'),
   ('Wie lange hebst du sie höchstens auf?', 'ein Jahr', 'zehn Jahre', 'einen Tag')]),
}
