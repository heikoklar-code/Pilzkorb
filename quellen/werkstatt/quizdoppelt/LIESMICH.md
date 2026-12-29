# Doppelte Quizfragen in höheren Stufen (29.12.2026)

Regel (Heiko, 29.12.): Höhere Stufen fragen nur neue Arten und neue Fakten. Was in früheren Stufen geprüft ist, ist abgeschlossen.

## Fertig zum Einbau
`fragen.json`: je Eintrag Art, Stufe, Nummer (1 bis 3), alte Frage (zur Kontrolle), neue Frage und Antworten.
Die **erste Antwort ist die richtige**. Der Fakt-Text bleibt unverändert, die neue Frage fragt nach einem
anderen Teil desselben, schon belegten Textes. Einbau (nur der Einbau-Strang) in `quellen/wissen/<art>.md`,
dann `python3 quellen/wissen/bauen.py`.

## Noch offen: Hier braucht es einen neuen Fakt mit Quelle
Art, Stufe.Nummer (doppelt zu):
feldahorn 6.2 (3.3), loewenzahn 6.3 (5.2), igel 6.1 (1.3), schopftintling 6.2 (2.3), singdrossel 6.1 (4.2),
rotkehlchen 6.2 (2.3), vogelkirsche 6.2 (1.3), cfalter 6.3 (1.3), fliegenpilz 6.2 (4.2), scheinerdbeere 6.1 (1.3)

## Nicht vollständig geprüft
Gefunden wurde das mit einem Ähnlichkeits-Vergleich der Texte. Er übersieht Wiederholungen in anderem
Wortlaut (z. B. tannenmeise 6.2 zu 2.1). Vollständig geht es nur, wenn alle 5061 Fragen gelesen werden.
Nicht mitgezählt: Fragen, die ein Merkmal zum Unterscheiden von einem Doppelgänger noch einmal brauchen.

## Stand 29.12.2026 nach dem vollständigen Lesen
- `fundliste.txt`: 338 spätere Fakten innerhalb derselben Art (167 kürzbar, 171 brauchen einen neuen Fakt). Ersetzt die Liste der 10 offenen Fälle oben.
- `zweiarten.txt`: Doppelungen zwischen zwei Arten. Nur die 372 ähnlichsten Paare gelesen, es kann weitere geben.
- Offen: Heiko entscheidet, ob Erste-Hilfe- und Schutz-Sätze je Art stehen bleiben. Neue Fakten sind noch nicht geschrieben, am Spiel ist nichts geändert (außer den 28 Ersatzfragen).

## Entscheidung Heiko 29.12.2026 und Stand
„Erweitern statt kürzen“: Was beim späteren Fakt neu war, wandert in den früheren; der spätere Platz bekommt einen ganz neuen Fakt. Doppelungen zwischen zwei Arten bleiben.
- `neu/*.json`: alle 338 neuen Fakten fertig (Pilze 71, Kräuter und Früchte 97, Tiere/Insekten/Vögel 101, Bäume 41, Am Bach 28). Felder: art, stufe, nr, fakt, frage, antworten (erste richtig), quellen, erweitert (früherer Fakt, neuer ganzer Text; Frage dort bleibt).
- Für den Einbau: alle `neu/*.json` in `quellen/wissen/<art>.md` übernehmen (späteren Fakt samt Frage und Quelle ersetzen, `erweitert.text` in den früheren Fakt), dann `python3 quellen/wissen/bauen.py`. Mehrere Einträge mit gleichem `erweitert` haben denselben Text.
- Geprüft: jeder Platz aus `fundliste.txt` genau einmal, kein ersetzter Platz wird erweitert, keine widersprüchlichen Erweiterungen; 279 von 338 Fragen haben eine längere falsche Antwort.
- Am 29.12. ins Spiel übernommen (quellen/wissen und index.html), noch in keinem Paket.

## Nachgebessert am 29.12.: 74 schwache Fakten ersetzt
`schwach.json` nennt die 74 Plätze (Art, Stufe, Nummer). In `neu/*.json` stehen dort jetzt neue Fakten mit Frage, Antworten und Quelle.
- Für den Einbau: nur diese 74 Plätze noch einmal nach `quellen/wissen/<art>.md` übernehmen (Fakt, Frage, Antworten, Quelle), dann `python3 quellen/wissen/bauen.py`.
- `erweitert` ist schon eingebaut, nicht noch einmal anwenden.
- Stufenbilder dieser Plätze prüfen: Sie zeigen vielleicht noch den alten Fakt.
