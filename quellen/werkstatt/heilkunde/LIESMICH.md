# Heilkunde Stufe 5 "Salben und Tinkturen" (Entwurf, 24.12.2026)

**Fertig:** 12 Texte im Oma-Ton (Form vom Nutzer an der Beinwellsalbe gutgeheißen), je 3 vorhandene Bilder, Zutaten und Schritte. Die übrigen 11 Texte hat der Nutzer noch nicht geprüft.

**Einbauen (Haupt-Sitzung):**
1. `stufe5.py`: `STUFE` als fünfte Stufe `(NAME, STUFE)` an `HEIL` in `quellen/buecher/inhalt.py` hängen.
2. Neu gegenüber Stufe 1 bis 4: Felder `t` (Absätze) und `bilder`. Die Ansicht in `index.html` muss Text und Bilder zeigen; `EINLEITUNG` gehört an den Anfang der Stufe.
3. `python3 quellen/buecher/bauen.py`, im Querformat testen.

**Vorschau:** `python3 quellen/werkstatt/heilkunde/vorschau.py /tmp/vorschau.html`

**Quellen:**
- Europäische Arzneimittel-Agentur: Beinwellwurzel https://www.ema.europa.eu/de/documents/herbal-summary/comfrey-root-summary-public_de.pdf · Baldrian https://ema.europa.eu/de/documents/herbal-summary/valerian-root-summary-public_de.pdf · Arnika https://www.ema.europa.eu/de/medicines/herbal/arnicae-flos
- Ringelblume https://www.altmeyers.org/de/naturheilkunde/calendulae-flos-22130
- Johanniskraut https://www.altmeyers.org/de/naturheilkunde/johanniskraut-14701
- Propolis (Allergie) https://www.bfr.bund.de/cm/343/einschaetzung_von_propolis_und_gelee_royal.pdf
- Harz-Allergie https://pubmed.ncbi.nlm.nih.gov/9833065/
- Gänseblümchen (nicht belegt) https://www.apotheken.de/alternativmedizin/heilpflanzen/8348-ganseblumchen

- Fichtenharzsalbe (finnische Studien) https://pubmed.ncbi.nlm.nih.gov/18284391/
- Spitzwegerich https://www.altmeyers.org/de/naturheilkunde/plantaginis-lanceolatae-herba-21366

**Bilder Serie 157** (vom Nutzer freigegeben, 24.12.): Sammelauftrag `batch_6b2cd8b9035c81909f24729378e781e8`. Abholen: `python3 -B quellen/bilder_api.py /tmp/s157 --holen <Nummer>`, ansehen, als WebP (360x360) nach `img/motive/`, dann in `stufe5.py` als letztes Tinktur-Bild eintragen (`propolis_filtern` als mittleres bei Propolis).
