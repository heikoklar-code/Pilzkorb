# Werkstatt Kochbuch: Stufe 5 (Fisch und Fleisch)

Stand 24.12.2026: Rezepte vom Nutzer für gut befunden ("das hört sich alles gut an"). Noch nicht im Spiel.

## Einbauen (Haupt-Sitzung)
1. Die 12 Rezepte aus `stufe5.py` als 5. Stufe in `quellen/buecher/inhalt.py` übernehmen, dann `python3 quellen/buecher/bauen.py`.
2. Neu: `m` = Fleisch vom Markt kostet Taler (Hack 8, Hähnchen 10, Schwein 12, Rind 15, Reh 20; geschätzt). Auch Speck und Hackfleisch in Stufe 3 umstellen.
3. Neu: `b` = 3 Bilder der Arbeitsschritte. Beim Rezeptlesen zeigen, am Ende das fertige Gericht (`img`, Bild ist da).
   Die Schrittbilder kommen aus `quellen/prompts/Serie154` bis `156`. Die 36 fertigen Bilder liegen in `motive/` (360x360 WebP) und kommen beim Einbau nach `img/motive/`.
4. Beim Abfragen heißen die falschen Zutaten `f`. Dem Nutzer war das Wort "Fallen" unverständlich: im Spiel nicht verwenden.

## Bildaufträge (24.12.2026, vom Nutzer freigegeben, niedrige Qualität, Sammelauftrag)
Serie154 batch_6b2cd3598a008190a758a593e7ca148b, Serie155 batch_6b2cd35a63f4819083e343d983e37b33, Serie156 batch_6b2cd35b0cc88190ab384a8bac99f3e1. Nicht noch einmal bestellen.

## Muster "Forelle blau" (Konzept Zubereiten lernen)
`python3 quellen/werkstatt/kochbuch/muster/bauen.py ZIEL.html` baut eine eigene Probierseite (noch nicht im Spiel).
9 Bilder fehlen: `quellen/prompts/Serie160_Prompt.txt` (erst nach Freigabe bestellen).

## Weitere Gerichte nach dem Muster (Vorgabe des Nutzers, 24.12.2026)
- Ein Strang je Gruppe von Gerichten; der Nutzer gibt jede Gruppe einzeln zum Start frei.
- Die Gruppen-Stränge bauen keine Handgriff-Karten und bestellen dafür keine Bilder. Sie melden alle Handgriffe, die ihre Gerichte brauchen.
- Die Meldungen werden gesammelt und, je nach Menge, als ein oder mehrere eigene Stränge umgesetzt.

## Auftrag für Gruppen-Stränge (Gruppe A: Fisch, vom Nutzer am 24.12.2026 zum Start freigegeben)
Gerichte A: Barsch im Backteig (`barschteig`), Forelle in der Salzkruste (`salzkruste`), Fisch im Blatt (`fischblatt`),
Fischsuppe (`fischsuppe`), Hechtklößchen (`hechtkl`). Rezepte in `stufe5.py`.

1. Je Gericht `muster/gerichte/SCHLUESSEL.json` nach dem Vorbild `forelleblau.json` anlegen
   (Ablauf: Zuschauen, Mitmachen, Aus dem Kopf). `handgriff` weglassen und in den Schritten kein `hg` setzen.
2. Alle gebrauchten Handgriffe melden, keine Handgriff-Bilder bestellen.
3. Vorhandene Schrittbilder (`motive/k5_SCHLUESSEL_*`) nutzen, nur fehlende neu beschreiben
   (neue Prompt-Datei mit der nächsten freien Nummer, `quellen/prompts/UEBERSICHT.md` ergänzen).
4. Vor jeder Bestellung Anzahl und Kosten nennen und auf das ausdrückliche Ja des Nutzers warten.
   Sammelauftrag, niedrige Qualität (`quellen/bilder_api.py`), danach alle 10 Minuten nachsehen.
5. Jedes Bild ansehen (Messer, Hände, Fischart). Kochangaben vor dem Einbau nachprüfen.
6. Testen: `python3 quellen/werkstatt/kochbuch/muster/bauen.py SCHLUESSEL ZIEL.html`, im Browser 760x340 und 844x390.
7. Nichts an `index.html` ändern.

## Gruppe B: Fleisch (vom Nutzer am 24.12.2026 zum Start freigegeben)
Gerichte B: Hähnchen in Pilzrahm (`huhnpilz`), Rindergulasch mit Pilzen (`rindgulasch`), Hackbraten (`hackbraten`),
Schweinebraten (`schweinebraten`), Rehgulasch (`rehgulasch`), Sauerbraten (`sauerbraten`). Rezepte in `stufe5.py`.
Es gilt derselbe Auftrag wie oben für Gruppe A (Punkte 1 bis 7).
Zusätzlich: Geflügel, Hackfleisch und Wild ganz durchgaren (innen mindestens 70 °C für zwei Minuten).
