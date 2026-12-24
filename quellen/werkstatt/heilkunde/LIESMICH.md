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

**Bilder Serie 157:** abgeholt und in `img/motive/` abgelegt (5 Stück), in `stufe5.py` eingetragen.

**Wissen und Lernkontrolle (`lernen5.py`):** je Eintrag 3 Merksätze und 3 Fragen (erste Antwort ist richtig, im Spiel mischen). Der Nutzer hat sie noch nicht geprüft. Die bisherige Ansicht in `index.html` fragt nur Zutaten und Schritte ab; Merksätze und Fragen müssen dort neu eingebaut werden.

## Muster "Ringelblumensalbe" (Fertigkeit lernen wie im Kochbuch: Zuschauen, Mitmachen, Aus dem Kopf)
`python3 quellen/werkstatt/heilkunde/muster/bauen.py ringelsalbe ZIEL.html` baut eine Probierseite, noch nicht im Spiel. Inhalt: `muster/anwendungen/ringelsalbe.json`. Alle Bilder sind da (3 aus Serie 162). Der Nutzer hat das Muster noch nicht geprüft.

Bildauftrag Serie 162 (freigegeben 24.12.): `batch_6b2cf83e71c48190bdab550c5ed3cebe`, alle 10 Minuten nachsehen. Erledigt, liegt in `img/motive/`.

**Durchspielen, alle 12 (24.12.):** `muster/anwendungen/*.json`, alle im Browser durchgespielt. Alle 34 Bilder (Serie 164 bis 166) sind in `img/motive/`; bei `hk_wegsalbe_seihen` wurden falsche Blätter wegretuschiert. Bereit zum Einbau, sobald der Nutzer die Seiten angesehen hat.

Bildaufträge Serie 164 bis 166 (freigegeben 24.12.): `batch_6b2d527209148190854b6139c492735c`, `batch_6b2d52735d0c8190bdb38364c0a3cb82`, `batch_6b2d5274acf4819087fa192d2ad4f581`. Abgeholt.
