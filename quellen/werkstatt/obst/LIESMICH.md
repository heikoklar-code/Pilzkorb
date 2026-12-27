# Streuobstwiese: Obstbäume und Haselnuss (Stand 26.12.2026)

Fertiger Baustein, getestet auf dem Stand R55 (760×340 und 844×390, keine Fehler). Noch NICHT im Spiel.

## Einbau (Einbau-Strang)
Fassung 1 ist schon im Spiel. **Fassung 2** (26.12.) ersetzt nur den Obst-Block:
`python3 -I quellen/werkstatt/obst/einbauen2.py index.html`, dann testen und `VER` hochzählen, Anleitung anpassen.
Das Skript bricht ab, wenn der eingebaute Block verändert wurde. Alte Spielstände mit 8 Plätzen laufen weiter.
(`einbauen.py` ist nur für einen Stand ganz ohne Obstwiese.) Getestet auf Stand dd1b947, 760×340 und 844×390, keine Fehler.

## Was drin ist
- Obstwiese (8 Plätze) und Hecke (4 Plätze), erreichbar aus dem eigenen Garten. 2 Jungbäume zum Start, danach je 1 pro Hilfe für den Gärtner.
- Wiese: Apfel, Birne, Süßkirsche, Sauerkirsche, Zwetschge, Quitte, Hasel. Hecke: Hasel, Walnuss, Holunder, Schlehe, Hagebutte.
- Pflanzen: Oktober, November, März, April. Erste Ernte frühestens 9 Monate später (`OBST_WARTE`, von Heiko bestätigt).
- Pflege: Stamm schützen/Mulchen, Gießen, Schnitt, Leimring im Oktober. Heckenschnitt nur Oktober bis Februar.
- 11 Krankheiten und Schädlinge (`OKRANK`): erst erkennen, dann richtig handeln (+3 Wissen). Höchstens eine neue je Monat.
- Fallobst (Aug. bis Okt.): zurechtschneiden (3 Äpfel) oder Saft (Verkauf 6 Taler).
- Obstkeller: Äpfel, Birnen, Quitten einlagern, monatlich durchsehen, im Winter Extra-Punkte. 3 Monate nicht nachgesehen: halber Verlust.
- Veredeln: Reiser im Dez./Jan. schneiden, im Feb./März veredeln (Apfel, Birne). Der Baum braucht dann keinen Partner.
- Bienen (März bis Mai holen): 1 Frucht mehr, außer Hasel und Walnuss (Windbestäubung). Merker `st.obst.bienen`.
- Früchte in `st.frisch` (apfel, birne, kirsche, sauerkirsche, zwetschge, quitte, walnuss) oder `st.vorrat` (hasel, holu, schlehe, hage).
- Schnitt gibt `st.reisig` und bei der Hasel `st.ruten` (noch ohne Verwendung).

## Noch nicht drin
- Verkauf der frischen Früchte am Markt (wie bei Milch und Eiern lösen).
- Bilder (nicht bestellt): Obstwiese und Hecke als große Bilder, je Art ein Baumbild, Obstkeller, Krankheitsbilder.

## Quellen (nachgesehen am 25. und 26.12.2026)
- LWG Bayern, Kulturanleitung Haselnuss: https://lwg.bayern.de/mam/cms06/gartenbau/dateien/lwg_kulturanleitung_haselnuss.pdf
- LfL Bayern, Pflanzanleitung Streuobstbäume: https://www.lfl.bayern.de/mam/cms07/iab/dateien/foerder-merkblatt_pflanzanleitung-streuobstbaeume.pdf
- Gartenbauvereine MV, Obstanbau im Hausgarten (Befruchtung): https://mv.gartenbauvereine.org/wp-content/uploads/2020/05/Obstanbau-im-Hausgarten.pdf
- Sachsen, Publikationen (Schnittzeit Kern- und Steinobst): https://publikationen.sachsen.de/bdb/artikel/41193/documents/62866
- LWG, Quitte (selbstfruchtbar, Flaum, Schnitt): https://www.lwg.bayern.de/gartenakademie/gartendokumente/infoschriften/085838/index.php
- Gartenakademie RLP, Hauszwetsche: https://www.gartenakademie.rlp.de/Internet/Obstsort.nsf/186a46766c669b864125680e0057538d/282470c2f8c6f8d44125681f00354a9a?OpenDocument=
- Schattenmorelle selbstfruchtbar: https://www.pflanzen-fuer-unsere-gaerten.ch/de-ch/artikel/1469/prunus-cerasus-schattenmorelle-
- Pflückreife, Lagern: https://www.stadtgruppe-frankfurt.de/gartentipps/nr-24-obsternte-aepfel-birnen-quitten-pflaumen-und-zwetschen-tafeltrauben/
- LfL Bayern, Feuerbrand: https://www.lfl.bayern.de/ips/kleingarten/035205/
- LWG, Schadsymptome Obst: https://www.lwg.bayern.de/mam/cms06/gartenakademie/dateien/infoschrift_schadsymptome_obst.pdf
- LWG, Pflanzenschutz im Garten: https://lwg.bayern.de/mam/cms06/gartenakademie/dateien/pflanzenschutzbroschuere.pdf
- LWG, Walnuss: https://www.lwg.bayern.de/mam/cms06/gartenakademie/dateien/3191-echte_walnuss.pdf
- LWG, Veredelungstechniken: https://www.lwg.bayern.de/mam/cms06/gartenakademie/dateien/3102-veredlungstechniken.pdf
- LGL Bayern, Patulin (Schimmelgift in faulem Obst): https://www.lgl.bayern.de/lebensmittel/chemie/schimmelpilzgifte/patulin/
- Heckenschnitt, Schlehe, Holunder, Hagebutte: wie im Wissensbuch (dort geprüft)

## Fassung 3 (27.12.): Bilder und Hintergründe
Einsetzen: `python3 -I quellen/werkstatt/obst/einbauen3.py index.html` (setzt Fassung 2 voraus).
Bringt die gemalte Obstwiese/Hecke je Jahreszeit als Hintergrund und die Bilder `img/motive/ob_*.webp` (Serie 409, ins Paket mitnehmen).
Getestet bei 760x340 und 844x390 ohne Fehler. Bei `ob_hagebutte` wurden die mitgemalten Blüten wegretuschiert.
