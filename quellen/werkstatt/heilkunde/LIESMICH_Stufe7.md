# Heilkunde Stufe 7 "Bonbons und Pastillen" (Entwurf, 26.12.2026)

**Fertig (noch nicht von Heiko geprüft):** Stufen-Einleitung, Grundtechnik, 12 Rezepte mit Text, Merksätzen, Fragen, 57 Bilder (Serie 387, `img/motive/hk7_*`, Dosen per Skript beschriftet) und Durchspiel-Seiten. **Offen:** Heikos Urteil; vorgeschlagen, nicht bestellt: 16 Bilder neu (12 „bereit“ mit Dose, Backpapier, Puderzucker; hk7_anisfenchel_sud; dunkle Fassung von Zuckerkochen, Tropfen, Stäuben für Malz).

- Ändern nur in `quelle7/daten7.py` bzw. `quelle7/schreib7.py`, dann `python3 -B quelle7/schreib7.py` (erzeugt `stufe7.py`, `lernen7.py`, `muster/anwendungen/*.json`, Bilderliste).
- Bilder neu umrechnen: `python3 -B quelle7/bilder.py ORDNER_PNG` (vom Hauptordner aus; PNG in Projektdateien heilkunde/bilder/Serie387).
- Durchspiel-Seiten: `python3 -B quelle7/durchspiel.py ZIELORDNER` (vom Hauptordner aus).
- Lese-Seite: `python3 -B quelle7/leseseite.py ZIEL.html` (Quellen stehen am Ende).
- Die Grundtechnik (`TECHNIK` in `stufe7.py`) gehört im Spiel an den Anfang der Stufe.
- Nichts in `index.html` (Einbau-Strang).
