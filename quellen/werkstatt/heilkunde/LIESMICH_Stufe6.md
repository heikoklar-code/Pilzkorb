# Heilkunde Stufe 6 "Säfte" (Entwurf, 26.12.2026)

**Fertig:** Grundtechnik am Anfang (`saftgrund`) und 12 Säfte: Texte, Merksätze, Fragen, 13 Durchspiel-Seiten.
**Bilder:** alle da (Serie 386 und 389, in `img/motive/` als `hk6_*`), jedes angesehen, Etiketten selbst beschriftet.
Reihenfolge: saftgrund, holunder, sanddorn, schlehe, johannis, heidelsaft, quitte, nesselsaft, loewensaft, wegsaft, birke, krautsaft, kartoffel.
**Stand 27.12.:** Heiko hat „Einbauen“ geschrieben.

**Einbauen:** wie Stufe 5 (`LIESMICH.md`): `stufe6.py` mit `EINLEITUNG` als Stufe 6 "Säfte" an die Heilkunde, Merksätze und Fragen aus `lernen6.py`, Durchspiel-Seiten `muster/anwendungen/<Schlüssel>.json` (`saftgrund` zuerst).

**Ändern:** nur `quelle6/daten6.py` und `quelle6/fragen6.py`, dann `python3 -B quellen/werkstatt/heilkunde/quelle6/schreib6.py`.
Ansehen: `python3 -B quellen/werkstatt/heilkunde/muster/bauen.py SCHLÜSSEL ZIEL.html`.

**Etikett:** Die Namen sind nachträglich ins Bild geschrieben (Grandstander). Bei Neubestellungen wieder so machen.

**Quellen:**
- Dampfentsafter, Abfüllen: https://www.lidl.de/c/anleitung-dampfentsafter-richtig-nutzen/s10005522 · https://www.nabu.de/aktiv-werden/tipps-und-anleitungen/ernaehrung/fluessiges-obst-selbstgemacht
- Holunder: https://www.oekotest.de/essen-trinken/Sind-Holunderbeeren-giftig-oder-kann-man-sie-bedenkenlos-essen_13896_1.html
- Sanddorn: https://www.oekotest.de/freizeit-technik/Sanddorn-ernten-Wie-das-gelingt--und-was-Sie-daraus-machen-koennen_15791_1.html
- Schlehe: https://utopia.de/ratgeber/schlehensaft-rezept-und-wirkung-des-hausmittels/
- Johannisbeere: https://www.css.ch/de/privatkunden/meine-gesundheit/gesundheitslexikon/hausmittel/schwarzer-johannisbeerensaft.html
- Heidelbeere (getrocknet anerkannt): https://www.ema.europa.eu/de/documents/herbal-summary/dried-bilberry-fruit-summary-public_de.pdf
- Fuchsbandwurm: https://www.lgl.bayern.de/gesundheit/infektionsschutz/infektionskrankheiten_a_z/fuchsbandwurm/index.htm
- Brennnessel: https://shop.central-apotheke-leipzig.de/images/Brennnessel.pdf
- Löwenzahn: https://static.shop-apotheke.com/pdf/Beipackzettel-schoenenberger-loewenzahn-200-ml-00692191-bz.pdf
- Spitzwegerich: https://shop.central-apotheke-leipzig.de/images/Spitzwegerich.pdf
- Birke: https://www.gartenjournal.net/birkensaft-ernten · https://utopia.de/ratgeber/birkensaft-das-erfrischungsgetraenk-aus-dem-baumstamm
- Sauerkrautsaft: https://utopia.de/ratgeber/sauerkrautsaft-wirkung-anwendung-und-nebenwirkungen/
- Solanin: https://www.bfr.bund.de/fragen-und-antworten/thema/fragen-und-antworten-zu-solanin-glykoalkaloiden-in-kartoffeln

**Ohne eigene Quelle, vorsichtshalber oder aus Küchenerfahrung geschrieben:** Saft etwa ein Jahr haltbar und zehn Minuten Auskochen; Dämpfzeiten je Frucht; Holundersaft, Johannisbeere, Quitte als Hausmittel; Quitte für Magen und Hals; Kartoffelsaft gegen Sodbrennen (Menge "ein kleines Glas"); Salzmenge und Gärzeit beim Sauerkraut, Vorsicht bei Blutdruck; Spitzwegerich-Saft aus der eigenen Küche (die Dosis stammt vom Apotheken-Presssaft, ebenso bei Brennnessel).

**Hinweis Birke:** Eine Quelle rät Laien vom Anzapfen ab. Der Text nennt die Wunde am Baum und den gekauften Saft als Ausweg.
