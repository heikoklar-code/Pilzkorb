# -*- coding: utf-8 -*-
"""Wissen und Lernkontrolle zu Stufe 5. Je Eintrag 3 Merksätze und 3 Fragen (Frage, richtig, falsch, falsch)."""
LERNEN = {
 'ringelsalbe': (['Ringelblumensalbe nimmt man bei rauer Haut und kleinen Schrammen.', 'Dafür werden die getrockneten Blüten sanft in Öl gewärmt, dann kommt Bienenwachs dazu.', 'Wer Korbblütler nicht verträgt, probiert erst einen Tupfer am Arm.'], [
   ('Wofür nimmt man Ringelblumensalbe?', 'für raue Haut und kleine Schrammen', 'gegen Husten', 'für tiefe, entzündete Wunden'),
   ('Was macht aus dem Öl eine feste Salbe?', 'Bienenwachs', 'Zucker', 'kaltes Wasser'),
   ('Mit welchen Pflanzen ist die Ringelblume verwandt?', 'mit Kamille und Gänseblümchen', 'mit Brennnessel und Minze', 'mit Fichte und Kiefer')]),
 'beinsalbe': (['Beinwellsalbe kann bei Prellungen und Verstauchungen helfen.', 'Die Wurzel enthält Stoffe, die der Leber schaden.', 'Nie einnehmen, nur auf heile Haut und nur ein paar Tage.'], [
   ('Wobei kann Beinwellsalbe helfen?', 'bei Prellungen und Verstauchungen', 'bei Bauchweh', 'bei offenen Wunden'),
   ('Warum darf Beinwell nie in den Mund?', 'Er enthält Stoffe, die der Leber schaden.', 'Er schmeckt nur bitter.', 'Er färbt die Zähne.'),
   ('Für wen ist die selbst gemachte Salbe nichts?', 'für Kinder, Schwangere und Stillende', 'für alle, die wandern', 'für alle, die im Garten arbeiten')]),
 'wegsalbe': (['Spitzwegerich nimmt man für gereizte, leicht entzündete Haut.', 'Gesammelt werden saubere Blätter abseits von Wegen.', 'Die Blätter erst antrocknen lassen, sonst verdirbt die Salbe.'], [
   ('Wofür ist Spitzwegerichsalbe gedacht?', 'für gereizte Haut', 'für Knochenbrüche', 'gegen Fieber'),
   ('Wo sammelst du die Blätter?', 'auf sauberen Flächen abseits von Wegen', 'direkt am Straßenrand', 'auf der Hundewiese'),
   ('Warum lässt man die Blätter antrocknen?', 'Zu viel Wasser lässt die Salbe verderben.', 'Damit sie grüner wird.', 'Damit sie süß schmeckt.')]),
 'gaensesalbe': (['Gänseblümchensalbe ist ein altes Hausmittel bei blauen Flecken und Beulen.', 'Ihre Wirkung ist nicht bewiesen.', 'Wer von Kamille Ausschlag bekommt, lässt sie weg.'], [
   ('Wofür nahm man Gänseblümchensalbe?', 'bei blauen Flecken und Beulen', 'gegen Zahnweh', 'zum Einschlafen'),
   ('Ist die Wirkung bewiesen?', 'Nein, es ist ein altes Hausmittel.', 'Ja, sicher.', 'Ja, sie ersetzt den Arzt.'),
   ('Wer sollte sie weglassen?', 'wer Kamille nicht verträgt', 'wer gern Salat isst', 'wer rote Haare hat')]),
 'johannissalbe': (['Johanniskrautblüten sind gelb, in Öl wird daraus das rote Rotöl.', 'Die Salbe nimmt man bei trockener Haut und verspannten Muskeln.', 'Danach nicht gleich in die pralle Sonne.'], [
   ('Welche Farbe bekommt das Öl mit Johanniskraut?', 'rot', 'blau', 'schwarz'),
   ('Was solltest du nach dem Einreiben meiden?', 'die pralle Sonne', 'den Schatten', 'das Trinken von Wasser'),
   ('Was gilt für Johanniskraut zum Schlucken?', 'nur mit dem Arzt, es verträgt sich mit vielen Tabletten nicht', 'man kann es nehmen, so viel man will', 'es ist dasselbe wie die Salbe')]),
 'pechsalbe': (['„Pech“ ist ein altes Wort für Harz, mit dem die Fichte ihre Wunden verschließt.', 'Harz nur nehmen, wenn der Baum es schon abgegeben hat, und nie auf offener Flamme schmelzen.', 'Viele Menschen sind gegen Harz allergisch, darum erst einen Tupfer probieren.'], [
   ('Was meinte man früher mit „Pech“ bei dieser Salbe?', 'das Harz der Bäume', 'Unglück', 'Straßenteer'),
   ('Wie schmilzt du das Harz?', 'im Wasserbad', 'auf der offenen Flamme', 'in der Sonne auf dem Autodach'),
   ('Wohin gehören eitrige oder heiße Stellen?', 'zum Arzt', 'unter eine dicke Schicht Pechsalbe', 'an die frische Luft und abwarten')]),
 'propsalbe': (['Propolis ist das Kittharz, mit dem Bienen ihren Stock abdichten.', 'Die Wirkung ist nicht sicher bewiesen.', 'Propolis löst oft Allergien aus, darum erst am Arm probieren.'], [
   ('Was ist Propolis?', 'das Kittharz der Bienen', 'eine Blüte', 'eine Honigsorte'),
   ('Was tust du vor dem ersten Gebrauch?', 'einen Tupfer am Arm probieren', 'gleich alles eincremen', 'die Salbe kosten'),
   ('Die Haut wird rot und juckt. Was jetzt?', 'abwaschen und nicht mehr benutzen', 'noch mehr auftragen', 'ein Pflaster darüber und weitermachen')]),
 'ringeltinktur': (['Eine Tinktur ist ein Auszug in starkem Alkohol.', 'Ringelblumentinktur wird immer mit Wasser verdünnt.', 'Kinder und Schwangere nehmen lieber einen Tee aus den Blüten.'], [
   ('Worin ziehen die Blüten bei einer Tinktur?', 'in starkem Alkohol', 'in Milch', 'in Salzwasser'),
   ('Wie benutzt du die Tinktur?', 'mit Wasser verdünnt', 'pur auf die Wunde', 'heiß gemacht'),
   ('Was nehmen Kinder stattdessen?', 'einen Tee aus den Blüten', 'die doppelte Menge Tinktur', 'die Tinktur pur')]),
 'arnikatinktur': (['Arnika ist geschützt, man kauft die getrockneten Blüten.', 'Verdünnt als Umschlag bei Prellungen und blauen Flecken.', 'Nur außen und nur auf heile Haut, geschluckt ist sie giftig.'], [
   ('Woher kommen die Blüten?', 'aus der Apotheke', 'von der Bergwiese ausgerissen', 'vom Straßenrand'),
   ('Wie wendest du Arnikatinktur an?', 'verdünnt als Umschlag auf heile Haut', 'als Tropfen zum Schlucken', 'pur in eine offene Wunde'),
   ('Wer lässt die Finger davon?', 'wer Kamille nicht verträgt', 'wer gern wandert', 'wer Gemüse anbaut')]),
 'proptinktur': (['Propolis löst sich in starkem Alkohol, nicht in Wasser.', 'Wer Bienenprodukte nicht verträgt, Asthma hat, schwanger ist oder ein Kind ist, lässt sie weg.', 'Schwillt etwas im Mund an oder wird die Luft knapp, sofort die 112 rufen.'], [
   ('Worin löst sich Propolis?', 'in starkem Alkohol', 'in kaltem Wasser', 'in Essigwasser'),
   ('Wer sollte die Tinktur weglassen?', 'wer Asthma hat', 'wer gut schläft', 'wer Honigbrot nicht kennt'),
   ('Der Mund schwillt an und die Luft wird knapp. Was tust du?', 'sofort die 112 rufen', 'schlafen gehen', 'noch ein paar Tropfen nehmen')]),
 'baldriantinktur': (['Baldrian hilft bei innerer Unruhe und schlechtem Einschlafen, manchmal erst nach ein paar Wochen.', 'Die Tinktur enthält Alkohol und macht müde, danach nicht Auto fahren.', 'Nichts für Kinder unter zwölf und nicht in der Schwangerschaft.'], [
   ('Welcher Teil vom Baldrian kommt ins Glas?', 'die Wurzel', 'die Rinde', 'die Frucht'),
   ('Was solltest du nach den Tropfen nicht tun?', 'Auto fahren', 'lesen', 'ins Bett gehen'),
   ('Du schläfst seit Wochen schlecht. Was dann?', 'mit dem Arzt sprechen', 'die ganze Flasche trinken', 'Kaffee dazu trinken')]),
 'wachswickel': (['Der Wachswickel wärmt die Brust und tut bei Husten gut.', 'Vor dem Auflegen die Wärme am Handgelenk prüfen.', 'Nicht bei Fieber und nicht bei Bienenallergie.'], [
   ('Was tust du, bevor du den Wickel auflegst?', 'die Wärme am Handgelenk prüfen', 'ihn in den Kühlschrank legen', 'ihn in Folie packen'),
   ('Wann lässt du den Wickel weg?', 'bei Fieber', 'im Winter', 'am Abend'),
   ('Was bewirkt der Wickel sicher?', 'angenehme Wärme', 'er beseitigt jede Erkältung', 'er ersetzt den Arzt bei Atemnot')]),
}
