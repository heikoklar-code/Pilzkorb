# Heilkunde Stufe 2 "Mischen und Auskochen" (Entwurf, 24.12.2026)

**Fertig:** 12 Texte (`stufe2.py`), Merksätze und Lernfragen (`lernen2.py`), Durchspielen Zuschauen/Mitmachen/Aus dem Kopf (`muster/anwendungen/*.json`, alle 12 im Browser durchgeklickt). Der Nutzer hat noch nichts davon geprüft.

**Offen:** Bilder, Prompt `quellen/prompts/Serie290_Prompt.txt` (55 Stück). Bestellt am 25.12.: batch_6b2dffac014c8190a1d49ef8b8221bae, Ablage /mnt/project-files/heilkunde/bilder/Serie290. Bis dahin steht dort "Bild folgt", und die Antwortknöpfe zeigen nur Text.

**Einbauen (später, Haupt-Sitzung):** `STUFE` aus `stufe2.py` ersetzt "Mischen und Auskochen" in `HEIL` in `quellen/buecher/inhalt.py`. Schlüssel und Wald-Zutaten sind gleich geblieben. Bei `haustee` steht dort Brennnessel als Wald-Zutat (`{'nessel': 1}`), in der Mischung kommt sie nicht vor.

**Ansehen:** `python3 -B quellen/werkstatt/heilkunde/muster/bauen.py SCHLÜSSEL ZIEL.html`

**Inhaltlich geändert gegenüber dem alten Eintrag:** Bauchtee ab 12, Eichenrinde nur als Umschlag (kein Fußbad), Leinsamen über Nacht quellen, Weidenrinde 15 Minuten kochen.

## Quellen (abgerufen 24.12.2026)
- Eibisch: https://www.ema.europa.eu/en/documents/herbal-monograph/final-european-union-herbal-monograph-althaea-officinalis-l-radix_en.pdf · https://www.apotheken-umschau.de/medikamente/beipackzettel/eibischwurzel-tee-5466861.html
- Leinsamen: https://www.ema.europa.eu/en/documents/herbal-monograph/superseded-final-community-herbal-monograph-linum-usitatissimum-l-semen_en.pdf (ältere Fassung) · https://ema.europa.eu/de/documents/herbal-summary/linseed-summary-public_de.pdf · https://www.bfr.bund.de/mitteilung/blausaeure-und-cadmium-in-leinsamen/
- Schafgarbe: https://www.apotheken-umschau.de/medikamente/beipackzettel/schafgarbenkraut-tee-5467257.html · https://www.gartenjournal.net/schafgarbe-verwechslung
- Königskerze: https://www.ema.europa.eu/en/documents/herbal-monograph/final-european-union-herbal-monograph-verbascum-thapsus-l-v-densiflorum-bertol-v-thapsiforme-schrad-and-v-phlomoides-l-flos_en.pdf (Ziehzeit dort nicht genannt)
- Odermennig: https://ema.europa.eu/en/documents/herbal-monograph/final-european-union-herbal-monograph-agrimonia-eupatoria-l-herba-first-version_en.pdf
- Blutwurz: https://www.ema.europa.eu/en/documents/herbal-monograph/final-community-herbal-monograph-potentilla-erecta-l-raeusch-rhizoma_en.pdf
- Eichenrinde: https://ema.europa.eu/en/documents/herbal-monograph/final-community-herbal-monograph-quercus-robur-l-quercus-petraea-matt-liebl-quercus-pubescens-willd-cortex_en.pdf
- Weidenrinde: https://www.ema.europa.eu/en/documents/herbal-monograph/final-european-union-herbal-monograph-salix-various-species-including-s-purpurea-l-s-daphnoides-vill-s-fragilis-l-cortex_en.pdf
- Fenchel und Anis: https://www.ema.europa.eu/en/documents/herbal-monograph/european-union-herbal-monograph-foeniculum-vulgare-miller-subsp-vulgare-var-dulce-mill-batt-trab-fructus-revision-1_en.pdf · https://ema.europa.eu/en/documents/herbal-monograph/final-community-herbal-monograph-pimpinella-anisum-l-fructus_en.pdf · https://www.verbraucherzentrale.de/wissen/lebensmittel/gesund-ernaehren/fencheltee-gesund-oder-gefaehrlich-was-verbraucherinnen-wissen-sollten-113652
- Brombeerblätter: https://www.apotheken-umschau.de/medikamente/beipackzettel/brombeerblaetter-tee-5488868.html · https://www.altmeyers.org/de/naturheilkunde/rubi-fruticosi-folium-22636
- Melisse, Pfefferminze: https://www.ema.europa.eu/de/documents/herbal-summary/melissa-leaf-summary-public_de.pdf · https://www.altmeyers.org/de/naturheilkunde/menthae-piperitae-folium-20596
- Gänseblümchen (Wirkung nicht belegt): https://www.apotheken.de/alternativmedizin/heilpflanzen/8348-ganseblumchen
- Sammeln (Wurzeln und Rinde gehören nicht zum Handstrauß): https://www.bundesumweltministerium.de/themen/naturschutz-artenvielfalt/artenschutz/artenschutz-durch-den-buerger/darf-ich-blumen-pfluecken

**Stand 25.12.:** Alle Bilder sind da (Serie 290 und 299). Ganze Stufe zum Ansehen: /mnt/project-files/heilkunde/Heilkunde_Stufe2_Kontrolle.html. Wartet auf Kontrolle durch den Nutzer.

## Bildprüfung 25.12.2026
Alle Frage- und Schrittbilder einzeln gegen ihren Satz angesehen. Unpassende Antwortbilder ersetzt, teils durch zusammengesetzte Bilder `img/motive/hk_k_*` (gebaut mit `muster/komposit.py`, keine Bestellung). Serie 362 (9 Bilder, von Heiko bestellt, 25.12.) ist eingebaut; bei hk_bauchtee_deckel wurde der fälschlich gemalte Sternanis abgedeckt. PNG-Originale: /mnt/project-files/heilkunde/bilder/Serie362/.

Stand 25.12.2026, 18:31: Heiko hat die Durchspiel-Seiten mit Bildern angesehen: „passt“. Noch nicht ins Spiel eingebaut.
