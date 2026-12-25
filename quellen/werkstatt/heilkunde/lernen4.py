# -*- coding: utf-8 -*-
"""Wissen und Lernkontrolle zu Stufe 4. Je Eintrag 3 Merksätze und 3 Fragen (Frage, richtig, falsch, falsch)."""
LERNEN = {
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
 'apfelessig': (['Apfelstücke immer bedeckt halten und täglich umrühren.', 'Die glatte Essigmutter ist gut, pelziger Schimmel ist schlecht.', 'Für Auszüge nimmst du Essig mit mindestens fünf Prozent Säure.'], [
   ('Warum kommt nur ein Tuch auf das Glas?', 'der Essig braucht Luft', 'damit es schneller friert', 'damit er dunkel wird'),
   ('Was ist die glatte Haut obenauf?', 'die Essigmutter', 'Schimmel', 'Fett'),
   ('Was machst du bei pelzigem Belag?', 'alles wegwerfen', 'abschöpfen und trinken', 'Zucker dazugeben')]),
 'himbeeressig': (['Die Beeren müssen ganz vom Essig bedeckt sein.', 'Getrunken wird er nur verdünnt.', 'Er erfrischt, das Fieber selbst heilt er nicht.'], [
   ('Wie trinkst du ihn?', 'ein Löffel auf ein Glas Wasser', 'pur aus der Flasche', 'heiß mit Salz'),
   ('Wie lange zieht er?', 'etwa zwei Wochen', 'eine Stunde', 'ein Jahr'),
   ('Was tut er bei Fieber?', 'er erfrischt und wird gern getrunken', 'er heilt das Fieber', 'er ersetzt den Arzt')]),
 'rosmarinessig': (['Rosmarinessig kommt nur verdünnt auf die Haut.', 'Er belebt, darum lieber morgens als abends.', 'Nicht in der Schwangerschaft und nicht auf wunde Haut.'], [
   ('Wann passt er gut?', 'am Morgen zum Wachwerden', 'kurz vor dem Schlafen', 'zum Trinken'),
   ('Ab welchem Alter?', 'ab zwölf Jahren', 'ab dem ersten Tag', 'ab drei Jahren'),
   ('Wohin darf er nicht?', 'auf wunde Haut', 'in die Waschschüssel', 'in eine Glasflasche')]),
 'lavendelessig': (['Lavendelessig wird immer verdünnt.', 'Beim Umschlag bleiben die Augen zu.', 'Plötzliches, sehr starkes Kopfweh gehört zum Arzt.'], [
   ('Wie machst du den Umschlag?', 'Tuch in verdünnten Essig, auswringen, auflegen', 'Essig pur in die Augen', 'heißes Tuch mit Essig pur'),
   ('Womit beginnst du?', 'mit getrockneten Blüten', 'mit nassen Stielen', 'mit der Wurzel'),
   ('Wann gehst du zum Arzt?', 'bei plötzlichem, sehr starkem Kopfweh', 'wenn der Essig duftet', 'nie')]),
 'rosenessig': (['Nur ungespritzte Rosen, keine aus dem Laden.', 'Als Umschlag immer verdünnt und kühl.', 'Plötzliches, sehr starkes Kopfweh gehört zum Arzt.'], [
   ('Welche Rosen nimmst du?', 'ungespritzte aus dem Garten', 'Blumen aus dem Laden', 'welke vom Straßenrand'),
   ('Wo trocknen die Blätter?', 'im Schatten', 'in der prallen Sonne', 'im Wasser'),
   ('Wie legst du ihn auf?', 'verdünnt auf einem kühlen Tuch', 'pur in die Augen', 'kochend heiß')]),
 'klettenessig': (['Nur eine Klette, die du sicher kennst.', 'Im Herbst oder zeitigen Frühjahr graben.', 'Immer verdünnt auf die Kopfhaut, nicht in die Augen.'], [
   ('Wann gräbst du die Wurzel?', 'im Herbst des ersten Jahres oder zeitig im Frühjahr', 'im Hochsommer bei voller Blüte', 'mitten im Winter bei Frost'),
   ('Wozu nahm man sie?', 'für Haare und Kopfhaut', 'gegen Zahnweh', 'als Brotbelag'),
   ('Wer lässt sie weg?', 'wer Korbblütler nicht verträgt', 'wer gern Äpfel isst', 'wer blonde Haare hat')]),
 'loewenzahnessig': (['Nur sauber gesammelt, weit weg von Straßen.', 'Vor dem Essen ein Löffel in Wasser.', 'Nicht bei Gallensteinen.'], [
   ('Wann nimmst du ihn?', 'vor dem Essen, in Wasser', 'pur vor dem Schlafen', 'kochend heiß'),
   ('Wo sammelst du?', 'auf einer sauberen Wiese', 'an der Autostraße', 'auf der Hundewiese'),
   ('Wer lässt ihn weg?', 'wer Gallensteine hat', 'wer Salat mag', 'wer Äpfel mag')]),
 'meerrettichessig': (['Reiben nur bei offenem Fenster.', 'Nicht für Kinder unter vier Jahren und nicht bei Magengeschwür.', 'Bei Luftnot oder Fieber zum Arzt.'], [
   ('Wie reibst du die Wurzel?', 'bei offenem Fenster', 'mit dem Gesicht dicht darüber', 'im Schlafzimmer mit zu'),
   ('Für wen ist er nichts?', 'für Kinder unter vier Jahren', 'für Erwachsene mit Schnupfen', 'für Gärtner'),
   ('Wie nimmst du ihn?', 'ein Teelöffel in warmem Wasser', 'ein ganzes Glas pur', 'als Augentropfen')]),
}
