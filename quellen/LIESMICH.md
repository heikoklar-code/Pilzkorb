# Quellen für Anleitung und Kochbuch

- `anleitung/anleitung.html` mit Bildern ist die Vorlage für `anleitung.pdf`.
- `kochbuch/kbgen.py` enthält alle Rezepte und erzeugt `kochbuch/kochbuch.html`.
- `node pdf.js` macht aus beiden die PDFs im Hauptordner.

Ablauf nach einer Änderung:

    python3 kochbuch/kbgen.py
    node pdf.js

Wissensbuch (35 Arten × 7 Stufen × 3 Fakten):

- Die Fakten stehen in `wissen/*.md` (eine Datei pro Art).
- `python3 wissen/bauen.py` schreibt sie als Konstante `WB` in `index.html` (zwischen `/*WB-START*/` und `/*WB-END*/`).
- Nach jeder Änderung an einer Wissensdatei das Programm einmal laufen lassen.
