# Quellen für Anleitung und Kochbuch

- `anleitung/anleitung.html` mit Bildern ist die Vorlage für `anleitung.pdf`.
- `kochbuch/kbgen.py` enthält alle Rezepte und erzeugt `kochbuch/kochbuch.html`.
- `node pdf.js` macht aus beiden die PDFs im Hauptordner.

Ablauf nach einer Änderung:

    python3 kochbuch/kbgen.py
    node pdf.js
