# Heilkunde Stufe 3 "Hausmittel aus der Küche" (Entwurf, 24.12.2026)

**Fertig:** 12 Einträge: `stufe3.py` (Texte, je 3 Bilder), `lernen3.py` (Merksätze, Fragen), `muster/anwendungen/*.json` (Zuschauen, Mitmachen, Aus dem Kopf), alle 12 im Browser durchgespielt. Der Nutzer hat noch nichts geprüft.

**Bilder:** alle 37 `hk3_*` liegen in `img/motive/` (25.12., Serie 291 bis 293 und 303). Nichts mehr zu bestellen. Vorhandene Bilder mit fremden Kräutern, rotem Saft oder Einkochgläsern sind ersetzt.

**Einbauen (nach den Bildern):** wie Stufe 5 (`LIESMICH.md`). `stufe3.py` ersetzt den bisherigen Block "Hausmittel aus der Küche" in `quellen/buecher/inhalt.py`, gleiche Schlüssel. `EINLEITUNG` an den Anfang der Stufe.

**Geändert gegenüber dem Spiel:** Thymiansirup zieht eine Stunde; Rettich über Nacht; Zwiebelsirup "in ein, zwei Tagen aufbrauchen"; Wadenwickel mit körperwarmem Wasser (28 bis 35 Grad); Fußbad von 33 bis höchstens 40 Grad.

**Quellen:**
- Honig und Babys: https://www.bfr.bund.de/cm/350/hinweise_fuer_verbraucher_zum_botulismus_durch_lebensmittel.pdf
- Husten, Zwiebelsaft, Honig: https://www.apotheken-umschau.de/krankheiten-symptome/symptome/husten-welche-hausmittel-helfen-715983.html
- Thymian: https://www.ema.europa.eu/de/medicines/herbal/thymi-herba
- Schwarzer Rettich: https://www.altmeyers.org/de/naturheilkunde/raphani-sativi-radix-23830
- Ohrenschmerzen: https://www.kinderaerzte-im-netz.de/media/65987e14b49d380b37b0c769/source/elterninformation-ohrenschmerzen-pdf..pdf
- Kartoffelwickel: https://www.css.ch/de/privatkunden/meine-gesundheit/gesundheitslexikon/hausmittel/warmer-kartoffelwickel.html
- Quarkwickel: https://www.aponet.de/artikel/wickeln-mit-quark-28538
- Kohlwickel (Studie): https://pubmed.ncbi.nlm.nih.gov/26889617/
- Dampf: https://www.srf.ch/news/schweiz/verbruehungen-mit-wasser-kinderaerzte-schlagen-alarm-vorsicht-beim-inhalieren
- Fußbad: https://kneippbund.at/anwendungen/das-temperaturansteigende-fussbad/ · https://www.dak.de/dak/gesundheit/koerper-seele/fussbaeder_136714
- Wadenwickel: https://register.awmf.org/assets/guidelines/027-074l_S3_Fiebermanagement-Kinder-Jugendliche_2025-07.pdf · https://www.apotheken-umschau.de/therapie/therapiearten/wadenwickel-bei-kindern-was-beachten-792531.html
- Kirschkernkissen (Brandgefahr): https://www.oekotest.de/kinder-familie/Waermekissen-im-Test-Nur-eins-ist-sehr-gut_109975_1.html
- Haferstroh: https://www.altmeyers.org/de/naturheilkunde/avenae-stramentum-22826

**Ohne eigene Quelle, vorsichtshalber so geschrieben:** Haltbarkeit der Sirupe, Koch- und Ziehzeit beim Haferstroh, Backofen 100 Grad beim Kissen, Milcheiweiß beim Quark, Zuckerkrankheit beim Fußbad und Kartoffelwickel.

**Nach Heikos Durchsicht (25.12.):** Zwiebelsirup-Bilder neu in `Serie321_Prompt.txt` (nicht bestellt, Sammelbestellung; weitere Funde aus der Durchsicht vorher sammeln).

**Bildprüfung aller 12 (25.12.):** Serie321, 322, 323 noch nicht bestellt. Quelle der Texte und Bildzuordnung: `quelle3/daten3.py`. `neu~alt` heißt: das neue Bild, sobald es in `img/motive/` liegt. Danach `python3 -B quellen/werkstatt/heilkunde/quelle3/schreib.py`.

**Bestellt (25.12., Ja von Heiko):** Serie321 batch_6b2e2fca4bec8190868b77cc0daa9891 (6), Serie322 batch_6b2e2fcb9b9481908ffca2d18d849123 (15), Serie323 batch_6b2e2fcda20881909dbd34cdf90a1cba (14). PNG nach /mnt/project-files/heilkunde/bilder/SerieNNN.

**Eingebaut (25.12.):** 35 Bilder geprüft und in img/motive. Ausnahme hk3_kern_kissen: die mitgemalten Steine sahen wie Nüsse aus, darum ist das Kissen aus hk3_kern_ofen freigestellt. Alle 12 Seiten durchgeklickt (844x390), ohne Fehler.
