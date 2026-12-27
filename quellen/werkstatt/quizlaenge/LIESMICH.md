# Quizantworten in der Länge ausgleichen (27.12.2026)

Wunsch: Bei mindestens einem Drittel der Fragen soll die längste Antwort nicht die richtige sein.
Geändert wurde nur je eine falsche Antwort; die richtigen Antworten sind unverändert.

- Schon in den Quellen: Naturkunde (`quellen/wissen/*.md`, 491 Antworten), Bücher (`quellen/buecher/`).
- Direkt in `index.html` (Verwechslungsquiz, Beet, Stall, Obst, Bienen u. a.): `ersetzungen.json`.

Einbau (nur der Einbau-Strang), im Hauptordner: `python3 quellen/werkstatt/quizlaenge/einbauen.py`
Läuft es ein zweites Mal, ändert es nichts.

Neue Quizfragen: je Art und Stufe bzw. je Rezept mindestens eine Frage, bei der eine falsche Antwort länger ist.
