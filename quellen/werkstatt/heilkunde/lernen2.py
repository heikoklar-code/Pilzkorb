# -*- coding: utf-8 -*-
"""Wissen und Lernkontrolle zu Stufe 2. Je Eintrag 3 Merksätze und 3 Fragen (Frage, richtig, falsch, falsch)."""
LERNEN = {
 'haustee': (['Nur Kräuter mischen, die raschelnd trocken sind.', 'Dunkel aufbewahren und mit Inhalt und Datum beschriften.', 'Ringelblume ist mit der Kamille verwandt, wer die nicht verträgt, lässt sie weg.'], [
   ('Warum müssen die Kräuter ganz trocken sein?', 'Sonst schimmelt die Mischung.', 'Sonst wird der Tee bitter.', 'Sonst lösen sie sich nicht auf.'),
   ('Wohin kommt die Mischung?', 'in eine dunkle, gut schließende Dose', 'in ein helles Glas am Fenster', 'offen neben den Herd'),
   ('Was schreibst du auf die Dose?', 'was drin ist und wann gemacht', 'gar nichts, das merkt man sich', 'nur den Preis')]),
 'bauchtee': (['Die Früchte im Mörser nur andrücken, erst dann geben sie ihren Duft her.', 'Den Tee zugedeckt ziehen lassen.', 'Ab zwölf Jahren, nicht länger als zwei Wochen täglich und nicht in Schwangerschaft und Stillzeit.'], [
   ('Warum drückst du die Früchte an?', 'damit ihr Duft ins Wasser kommt', 'damit sie weniger werden', 'damit das Wasser schneller kocht'),
   ('Warum kommt ein Deckel auf die Tasse?', 'damit der Duft nicht mit dem Dampf verfliegt', 'damit der Tee kalt wird', 'damit die Früchte aufgehen'),
   ('Wer lässt diesen Tee stehen?', 'kleine Kinder und Schwangere', 'alle, die gern wandern', 'alle über vierzig')]),
 'brombeerblatt': (['Junge Blätter mit Handschuhen pflücken und die stachelige Mittelrippe wegschneiden.', 'Die Gerbstoffe ziehen zusammen, darum bei leichtem Durchfall und zum Gurgeln.', 'Bei Blut, Fieber oder mehr als zwei Tagen Durchfall zum Arzt.'], [
   ('Was schneidest du aus dem Blatt heraus?', 'die stachelige Mittelrippe', 'den ganzen Rand', 'gar nichts'),
   ('Wie heißen die Stoffe, die den Mund zusammenziehen?', 'Gerbstoffe', 'Zuckerstoffe', 'Farbstoffe'),
   ('Der Durchfall hält länger als zwei Tage. Was tust du?', 'zum Arzt gehen', 'noch stärkeren Tee kochen', 'nichts mehr trinken')]),
 'eibisch': (['Der Schleim der Wurzel wird mit kaltem Wasser herausgeholt.', 'Er legt sich schützend über den gereizten Hals.', 'Zu Tabletten eine halbe bis ganze Stunde Abstand halten.'], [
   ('Warum setzt man Eibisch kalt an?', 'sonst geht die Stärke mit hinaus und es wird Kleister', 'weil heißes Wasser die Wurzel färbt', 'weil kaltes Wasser schneller ist'),
   ('Was tust du nach dem Abseihen?', 'kurz erhitzen und bald trinken', 'eine Woche stehen lassen', 'in die Sonne stellen'),
   ('Du nimmst Tabletten. Was gilt?', 'Abstand halten', 'zusammen mit dem Auszug schlucken', 'die Tabletten weglassen')]),
 'leinsamen': (['Ganze Leinsamen nehmen und über Nacht quellen lassen.', 'Der Schleim schützt Magen und Darm.', 'Nichts bei Schluckbeschwerden oder verengtem Darm, Abstand zu Tabletten.'], [
   ('Welche Leinsamen nimmst du?', 'ganze Samen', 'geschrotete Samen', 'gemahlene Samen'),
   ('Wie lange quellen sie?', 'über Nacht', 'eine Minute', 'eine Woche'),
   ('Wer lässt den Leinsamenschleim weg?', 'wer schlecht schlucken kann', 'wer früh aufsteht', 'wer gern Brot isst')]),
 'schafgarbe': (['Schafgarbe hat federfein zerteilte Blätter und einen zähen, behaarten Stängel.', 'Der giftige Schierling hat rötliche Flecken am glatten Stängel.', 'Wer Korbblütler nicht verträgt, lässt den Tee stehen.'], [
   ('Woran erkennst du die Schafgarbe?', 'an den federfeinen Blättern und dem behaarten Stängel', 'an roten Flecken am glatten Stängel', 'an großen runden Blättern'),
   ('Du bist nicht ganz sicher. Was tust du?', 'stehen lassen', 'probieren', 'trotzdem mitnehmen'),
   ('Wann trinkst du ihn bei wenig Appetit?', 'vor dem Essen', 'mitten in der Nacht', 'nur im Winter')]),
 'gaensebl': (['Nur auf ungedüngten Wiesen ohne Hunde pflücken.', 'Die Wirkung ist nicht bewiesen, es ist ein altes Hausmittel.', 'Wer Kamille nicht verträgt, lässt auch diesen Tee.'], [
   ('Wo pflückst du die Blüten?', 'auf einer ungedüngten Wiese ohne Hunde', 'am Straßenrand', 'auf dem Hundeplatz'),
   ('Was weiß man über die Wirkung?', 'Sie ist nicht bewiesen.', 'Sie heilt sicher.', 'Sie ersetzt den Arzt.'),
   ('Mit welcher Pflanze ist das Gänseblümchen verwandt?', 'mit der Kamille', 'mit der Brennnessel', 'mit der Eiche')]),
 'koenigstee': (['Nur die gelben Blüten zupfen und rasch dunkel trocknen.', 'Immer durch ein feines Tuch gießen, die Härchen kratzen im Hals.', 'Ab zwölf Jahren, bei Halsweh mit trockenem Husten.'], [
   ('Warum seihst du durch ein feines Tuch?', 'um die kratzenden Härchen zurückzuhalten', 'damit der Tee süß wird', 'damit er schneller kalt wird'),
   ('Welche Teile nimmst du?', 'nur die Blüten', 'die Wurzel', 'den ganzen Stängel'),
   ('Wie trocknest du die Blüten?', 'rasch, dunkel und luftig', 'nass in einer Tüte', 'wochenlang in der Sonne')]),
 'odermennig': (['Odermennig hat gelbe Blütenähren und Früchte mit Häkchen.', 'Gurgelwasser darf nur handwarm sein.', 'Gurgeln und ausspucken, bei mehr als einer Woche Halsweh zum Arzt.'], [
   ('Wie warm ist das Gurgelwasser?', 'handwarm', 'kochend heiß', 'eiskalt'),
   ('Woran erkennst du die Früchte im Herbst?', 'Sie haben Häkchen und bleiben an den Socken hängen.', 'Sie sind rote Beeren.', 'Sie sind große Nüsse.'),
   ('Was machst du nach dem Gurgeln?', 'ausspucken', 'alles schlucken', 'in die Kanne zurückgießen')]),
 'blutwurz': (['Blutwurz hat vier gelbe Blütenblätter und eine innen rote Wurzel.', 'Die harte Wurzel wird abgekocht, nicht nur aufgegossen.', 'Nur zum Spülen, nur für Erwachsene und höchstens eine Woche.'], [
   ('Wie viele Blütenblätter hat die Blutwurz?', 'vier', 'fünf', 'zehn'),
   ('Woher nimmst du die Wurzel?', 'aus dem Kräuterladen', 'aus dem Wald ausgegraben', 'aus Nachbars Garten'),
   ('Was tust du mit dem Sud?', 'den Mund spülen und ausspucken', 'jeden Tag literweise trinken', 'kochend heiß gurgeln')]),
 'eichenrinde': (['Rinde kaufen, nie vom lebenden Baum schälen.', 'Harte Rinde muss eine Viertelstunde köcheln.', 'Nur als Umschlag für kleine Stellen, nicht auf große offene Wunden.'], [
   ('Warum schält man nichts vom stehenden Baum?', 'Er kann daran sterben.', 'Die Rinde ist dann zu süß.', 'Sie brennt nicht.'),
   ('Wie bereitest du die Rinde zu?', 'eine Viertelstunde leise kochen', 'kurz in kaltes Wasser tauchen', 'in der Pfanne rösten'),
   ('Wann nimmst du den Umschlag nicht?', 'bei großen offenen Wunden', 'bei kleinen gereizten Stellen', 'am Abend')]),
 'weidenrinde': (['In der Weidenrinde steckt Salicin, verwandt mit dem Wirkstoff im Aspirin.', 'Sie wird eine Viertelstunde gekocht.', 'Nichts unter 18, in der Schwangerschaft, bei Aspirin-Unverträglichkeit oder mit Blutverdünnern.'], [
   ('Womit ist der Stoff in der Weidenrinde verwandt?', 'mit dem Wirkstoff im Aspirin', 'mit dem Zucker', 'mit dem Vitamin C'),
   ('Wer darf den Sud nicht trinken?', 'Kinder und Schwangere', 'alle Wanderer', 'alle Gärtner'),
   ('Du nimmst Blutverdünner. Was gilt?', 'keine Weidenrinde', 'doppelt so viel nehmen', 'nur abends nehmen')]),
}
