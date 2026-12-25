# Streuobstwiese: Obstbäume und Haselnuss (25.12.2026)

Fertiger Baustein, getestet auf dem Stand R55 (760×340 und 844×390, keine Fehler). Noch NICHT im Spiel.

## Einbau (Einbau-Strang)
`python3 -I quellen/werkstatt/obst/einbauen.py index.html`, danach wie gewohnt testen und `VER` hochzählen.
Das Skript setzt `obst.js` vor die Gaststube, hängt im Garten den Knopf „Zur Streuobstwiese“ an und
ergänzt in `nbGeben` die Jungpflanze als zusätzliche Gabe (die Saatgut-Zeile bleibt).
Bricht es mit „Stelle nicht eindeutig gefunden“ ab, hat ein anderer Strang dieselbe Stelle geändert: dann von Hand setzen.
Anleitung mit anpassen.

## Was drin ist
- Erreichbar aus dem eigenen Garten (also nach 5 Handschlägen mit dem Gärtner). 8 Plätze.
- Apfel, Birne, Süßkirsche, Sauerkirsche, Zwetschge, Quitte, Hasel. 2 Jungbäume zum Start, danach je 1 pro Hilfe für den Gärtner.
- Pflanzen: Oktober, November, März, April. Erste Ernte frühestens 9 Monate später (`OBST_WARTE`).
- Apfel, Birne, Süßkirsche, Hasel: erst Ertrag, wenn zwei davon stehen.
- Pflege: Stamm schützen, Gießen im ersten Sommer, Schnitt zur richtigen Zeit. Gepflegt = 1 Frucht mehr.
- Ertrag 2 bis 5 je Baum und Jahr, +3 Punkte, danach eine Frage (richtig: +2 Wissen).
- Früchte liegen in `st.frisch` (bringen beim Kochen Punkte extra), Haselnüsse in `st.vorrat.hasel` (Haselnusskuchen, Markt).
- Schnitt gibt `st.reisig` und bei der Hasel `st.ruten`: Material für Werkbank und Handwerk (noch ohne Verwendung).

## Abgestimmt
- Garten-Strang: Beete, `st.saat`, `st.hum`, `st.gart` gehören ihm; Obst und `st.obst` hierher.

## Noch nicht drin
- Verkauf der frischen Früchte am Markt (sollte so gelöst werden wie bei Milch und Eiern).
- Bilder (nicht bestellt): Streuobstwiese als großes Bild; je Art ein kleines Baumbild; Jungbaum mit Pfahl; Haselstrauch.
- Walnuss, Wildobst, Veredeln, Lagern und Haltbarmachen (Vorschlag im Dokument).

## Quellen (nachgesehen am 25.12.2026)
- LWG Bayern, Kulturanleitung Haselnuss: https://lwg.bayern.de/mam/cms06/gartenbau/dateien/lwg_kulturanleitung_haselnuss.pdf
- LfL Bayern, Pflanzanleitung Streuobstbäume: https://www.lfl.bayern.de/mam/cms07/iab/dateien/foerder-merkblatt_pflanzanleitung-streuobstbaeume.pdf
- Gartenbauvereine MV, Obstanbau im Hausgarten (Befruchtung): https://mv.gartenbauvereine.org/wp-content/uploads/2020/05/Obstanbau-im-Hausgarten.pdf
- Sachsen, Publikationen (Schnittzeit Kern- und Steinobst): https://publikationen.sachsen.de/bdb/artikel/41193/documents/62866
- LWG, Quitte (selbstfruchtbar, Flaum, Schnitt): https://www.lwg.bayern.de/gartenakademie/gartendokumente/infoschriften/085838/index.php
- Gartenakademie RLP, Hauszwetsche: https://www.gartenakademie.rlp.de/Internet/Obstsort.nsf/186a46766c669b864125680e0057538d/282470c2f8c6f8d44125681f00354a9a?OpenDocument=
- Schattenmorelle selbstfruchtbar: https://www.pflanzen-fuer-unsere-gaerten.ch/de-ch/artikel/1469/prunus-cerasus-schattenmorelle-
- Pflückreife, Lagern: https://www.stadtgruppe-frankfurt.de/gartentipps/nr-24-obsternte-aepfel-birnen-quitten-pflaumen-und-zwetschen-tafeltrauben/
