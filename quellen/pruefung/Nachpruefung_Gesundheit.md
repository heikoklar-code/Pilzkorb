# Nachprüfung, Gruppe 1: Gesundheit und Sicherheit (26.12.2026)

Zu Punkt 10a in `quellen/PROBLEME.md`. `index.html` wurde nicht geändert, das macht der Einbau-Strang.

## Geändert in `quellen/wissen/` (kommt mit `python3 quellen/wissen/bauen.py` ins Spiel)
- **Kreuzotter:** Der Satz über „lockeres Abbinden“ widersprach sich selbst. Jetzt: nicht abbinden, ruhig halten, 112 oder Giftnotruf. (Apotheken Umschau)
- **Spitzmorchel:** „mindestens 5 Minuten kochen“ war zu kurz und passte nicht zur Speisemorchel. Jetzt: mindestens 20 Minuten, höchstens 100 g frische. (DGfM, VAPKO)
- **Austernseitling / Ohrförmiger Seitling:** Todesfälle in Japan 2004 sind belegt (PubMed 15954908), „soll“ gestrichen.
- **Schopftintling:** „ein Fünftel“ Coprin ist nicht gesichert. Jetzt: höchstens sehr wenig, manche finden gar nichts. (Zeitschrift für Mykologie 1994, imwaldzuhause.de)
- **Pfaffenhütchen:** „30 bis 40 Samen“ bestätigt (NABU), Markierung weg.
- **Zecke:** 185 Risikogebiete 2026 bestätigt (Ärzteblatt, RKI), Markierung weg.
- **Tigerschnegel:** Länge passt jetzt überall (bis 20 cm; Naturschutzbund Österreich).

## Heilkunde
Alle Texte der Stufen 1 bis 5 und der Zusätze A, B, C, Tramete und Wacholder gelesen. Zwei Lücken bei Altersgrenzen (EU-Arzneibehörde):
- **Beinwellsalbe:** auch nichts für Jugendliche, höchstens 10 Tage.
- **Arnikatinktur:** erst ab 12 Jahren, nicht in Schwangerschaft und Stillzeit.

Geändert in `quellen/werkstatt/heilkunde/` (stufe5.py, muster/anwendungen/beinsalbe.json, arnikatinktur.json).

### Für den Einbau-Strang: gleiche Sätze in `quellen/buecher/` nachziehen
- `inhalt.py`, beinsalbe: „Für Kinder, Schwangere und Stillende ist sie nichts.“ → „Für Kinder, Jugendliche, Schwangere und Stillende ist sie nichts, und länger als zehn Tage nimmt sie keiner.“
- `inhalt.py`, arnikatinktur: nach „Wer Kamille nicht verträgt, lässt die Finger davon.“ ergänzen: „Sie ist erst ab zwölf Jahren und nichts in der Schwangerschaft und Stillzeit.“
- `anwendungen/beinsalbe.json`: „nur ein paar Tage. Nichts für Kinder, Schwangere und Stillende.“ → „höchstens zehn Tage. Nichts für Kinder, Jugendliche, Schwangere und Stillende.“
- `anwendungen/arnikatinktur.json`: nach „Geschluckt ist Arnika giftig.“ ergänzen: „Erst ab zwölf Jahren, nicht in Schwangerschaft und Stillzeit.“

## Was nicht neu nachgeschlagen wurde
- Andere ⚠-Stellen zur Gesundheit (z. B. Tollkirsche, Seidelbast, Brombeere/Fuchsbandwurm, Rauschbeere): gelesen; der Text sagt dort selbst, dass die Angaben schwanken oder offen sind. Markierung bleibt.
- Heilkunde-Angaben ohne eigene Quelle (Haltbarkeit der Sirupe, Haferstroh-Zeiten, Ofenhitze beim Kirschkernkissen, einige Teemengen): weiter Erfahrungswerte.

## Noch offen (nächste Gruppen)
Recht (Jagd-, Schonzeiten, Sammel- und Schnittverbote), Natur und Überliefertes, Maße der Baupläne. Rund 380 ⚠-Zeilen in `quellen/wissen/`, meist in diesen Bereichen.
