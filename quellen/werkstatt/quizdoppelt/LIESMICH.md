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
