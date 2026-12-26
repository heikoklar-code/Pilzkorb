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
Die 9 Bilder aus Serie 160 liegen in `motive/`.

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

## Gruppe C: Stufe 1 bis 4 (vom Nutzer am 24.12.2026 zum Start freigegeben)
Es gilt der Auftrag oben (Punkte 1 bis 7). Rezepte in `quellen/buecher/inhalt.py` (nur lesen). Vorhandene Schrittbilder gibt es hier keine.
Gleiche Schlüssel wie im Spiel. Jeder Strang nutzt nur seine eigenen Serien-Nummern, damit sich nichts doppelt.

| Gruppe | Stufe | Gerichte | Serien |
|---|---|---|---|
| C1 | 1 | Kräuterquark (`quark`), Kräuterbutterbrot (`kbrot`), Frühlingssalat mit Buchenblättern (`buchsalat`), Wildkräuter-Salat (`wildsalat`), Walderdbeerquark (`erdquark`), Waldbeeren-Kompott (`kompott`) | 201 bis 204 |
| C2 | 1 | Geröstete Bucheckern (`bucheckern`), Heiße Maronen (`maronen`), Hagebuttentee (`hagetee`), Brennnesselsuppe (`nsuppe`), Pilz-Rührei (`ruehrei`), Stockbrot (`stockbrot`) | 205 bis 208 |
| C3 | 2 | Kartoffelsuppe mit Kräutern (`kartsuppe`), Neunkräutersuppe (`neunsuppe`), Waldpilzsuppe mit Sauerklee (`pilzsuppe`), Suppe aus Trockenpilzen (`trockensuppe`), Linsensuppe (`linsen`), Maronensuppe (`maronisuppe`) | 209 bis 212 |
| C4 | 2 | Holunderbeerensuppe (`fliedersuppe`), Rote Waldgrütze (`gruetze`), Grießbrei mit Waldbeeren (`griess`), Walderdbeeren mit Waldmeister (`maibeeren`), Apfelmus (`apfelmus`), Bratapfel (`bratapfel`) | 213 bis 216 |
| C5 | 3 | Pilzpfanne mit Bärlauch (`pfanne`), Pilz-Bratkartoffeln (`bratkart`), Kartoffelpuffer (`puffer`), Heidelbeer-Pfannkuchen (`pfannkuchen`), Gebratene Rotaugen (`rotaugen`), Forelle mit Bärlauchbutter (`forellebutter`) | 217 bis 220 |
| C6 | 3 | Barsch mit Pfifferlingen (`barschpfanne`), Parasol-Schnitzel (`parasolschnitzel`), Löwenzahnsalat mit Speck (`speckloewe`), Hollerküchle (`hollerkuechle`), Pfifferling-Nudeln (`pfiffnudeln`), Kräuter-Frikadellen (`frikadellen`) | 221 bis 224 |
| C7 | 4 | Haselnusskuchen (`hkuchen`), Nussplätzchen (`plaetzchen`), Kräuterfladenbrot (`fladen`), Roggenbrot mit Sauerteig (`sauerteig`), Kräuterbrot (`kbrotlaib`), Zwetschgenkuchen (`zwetschge`) | 225 bis 228 |
| C8 | 4 | Honigkuchen (`honigkuchen`), Pilzquiche (`quiche`), Pilzstrudel (`pstrudel`), Apfelstrudel (`astrudel`), Dampfnudeln (`dampfnudel`), Eichelbrot (`eichelbrot`) | 229 bis 232 |

### Stand Gruppe B (24.12.2026)
6 Gerichte liegen in `muster/gerichte/`, alle Bilder sind da (Serie 163, angesehen, in `motive/`). Noch nicht im Spiel.
Kochangaben geprüft: 70 °C für 2 Minuten, eigenes Brett für rohes Fleisch (BfR), Huhn nicht abwaschen (AOK mit BfR/RKI).
Gemeldete Handgriffe: Fleisch in Stücke schneiden / würfeln · in Portionen anbraten · mit Flüssigkeit ablöschen · Zwiebel schneiden · Pilze putzen und schneiden · Brötchen einweichen und Hackteig kneten · Laib formen · Braten einreiben · begießen · Häute entfernen · Beize ansetzen · Soße binden · Gargrad prüfen (anschneiden, Thermometer, Gabelprobe).

### Stand Gruppe C1 (24.12.2026)
6 Gerichte liegen in `muster/gerichte/`. Alle 37 Bilder liegen in `motive/` (Serie 201 bis 203, die 3 Salatbilder aus Serie 241; nicht neu bestellen). Die Salatbilder nimmt der Nutzer so, wie sie sind (24.12.).
Kochangaben geprüft: Sauerklee nur wenig (Oxalsäure, utopia.de), Waschen senkt das Fuchsbandwurm-Risiko nur, sicher ist Erhitzen (AOK).

### Stand Gruppe C2 (24.12.2026)
6 Gerichte liegen in `muster/gerichte/`, alle Bilder `k1_*` liegen in `motive/` (Serie 205 und 206, je am 24.12. freigegeben und bestellt; nicht noch einmal bestellen). Beim Bild `k1_bucheckern_abreiben` sind falsch gemalte Nüsse am unteren Rand weggeschnitten.
Vorhandene Bilder werden mitgenutzt (z. B. `maronen_einritzen`, `pilze_putzen`, `stockbrot`). Beim Stockbrot nutzt das Spiel als fertiges Gericht noch `holzstapel`.
Gemeldete Handgriffe: Bucheckern schälen · Maronen einritzen und warm schälen · Hagebutten halbieren und auskratzen · Kräuter trocknen · Brennnesseln mit Handschuhen pflücken · Zwiebel würfeln · Kartoffeln schälen und würfeln · Suppe pürieren · Pilze putzen und schneiden · Eier aufschlagen und verquirlen · Teig kneten und gehen lassen · Teig rollen und um den Stock wickeln · Feuer machen bis zur Glut und löschen.

### Stand Gruppe C4 (24.12.2026)
6 Gerichte liegen in `muster/gerichte/`. Die 42 Bilder `k2_*` sind erzeugt und liegen in `motive/` (Serie 213 bis 215, nicht noch einmal bestellen). `k2_gruetze_einruehren` wurde mit Serie 216 ersetzt (nicht noch einmal bestellen).
Kochangaben geprüft: Holunder 10 bis 20 Minuten über 80 °C, Kerne aussieben (oekotest.de), Waldmeister wenig, angewelkt, Stielenden nicht eintauchen (nabu.de).
Beim Einbau beachten: Fertigbilder zeigen Dinge, die nicht im Rezept stehen (Holunderbeerensuppe mit Klößchen, Waldmeister in Blüte, Bratapfel mit Walnüssen, Grütze mit Vanillesoße). Apfelmus und Bratapfel nutzen `apfelmus` und `bratapfel`, das Spiel noch `b_wildapfel`.
Gemeldete Handgriffe: Beeren verlesen und waschen · Beeren mit der Gabel abstreifen · durch ein Sieb streichen · Stärke anrühren und binden · Grieß einrieseln lassen · Kräuter anwelken · Zuckersirup kochen · Äpfel vierteln und Kerngehäuse entfernen · Apfel ausstechen · Nüsse hacken · dünsten · zerstampfen · im Ofen backen.

### Stand Gruppe C6 (24.12.2026)
6 Gerichte liegen in `muster/gerichte/`. 35 Bilder `k3_*` am 24.12. freigegeben und bestellt (nicht neu bestellen): Serie221 batch_6b2d4c9235b4819091278e461b9f05fd, Serie222 batch_6b2d4c9313d88190a9f21f779a57e988, Serie223 batch_6b2d4c9408b08190a9e0f4f8671e3c00.
Alle 35 Bilder `k3_*` liegen in `motive/` (3 davon als Ersatz aus Serie 224, batch_6b2d5243b2648190aefbf0f2b820e1b2, abgeholt, nicht neu bestellen).
Das Falsch-Bild `k1_ruehrei_bad` (Serie 205, Gruppe C2) wird mitbenutzt und liegt in `motive/`.
Beim Einbau: als fertiges Gericht `pfifferling_nudeln` und `kraeuter_frikadellen` nehmen (das Spiel zeigt bei beiden noch `pilzpfanne_preisel`).
Gemeldete Handgriffe: Barsch schuppen und filetieren · Pilze putzen und schneiden · Zwiebel würfeln · mehlieren und panieren · Stiel beim Parasol herausdrehen · Speck würfeln und auslassen · mit Essig ablöschen · Kräuter waschen und zupfen · dünnen Teig rühren · im heißen Fett ausbacken (mit Fettbrand-Regel) · Nudeln kochen · Kräuter blanchieren und hacken · Brötchen einweichen und Hackteig kneten · Frikadellen formen · Gargrad prüfen.

### Stand Gruppe C5 (24.12.2026)
6 Gerichte liegen in `muster/gerichte/`. Alle 36 Bilder `k3_*` sind da (in `motive/`, geprüft, Probierseiten auf 760x340 und 844x390 durchgeklickt). Prompts: `quellen/prompts/Serie217` bis `219_Prompt.txt` (vom Nutzer am 24.12. freigegeben und bestellt: Serie217 batch_6b2d4c9b06848190b0f54020e8bd4830, Serie218 batch_6b2d4c9c03308190a8d651e60a016707, Serie219 batch_6b2d4c9d02988190af2a898ff6f8a1d6; fertig abgeholt). Zwei Ersatzbilder (puffer_bereit, puffer_setzen, Serie220) sind da und eingebunden.
Kochangaben geprüft: Bärlauch jedes Blatt einzeln prüfen, Geruchsprobe unsicher (BfR, NABU), brennendes Fett nur mit Deckel löschen (Feuerwehr Bayern), grüne Stellen und Keime an Kartoffeln entfernen (BfR), Waschen reicht gegen den Fuchsbandwurm nicht sicher (Öko-Test).
Gemeldete Handgriffe: Pilze putzen und schneiden · Kräuter in Streifen schneiden und hacken · Butter mit Kräutern verkneten · kalte Kartoffeln pellen und in Scheiben schneiden · Zwiebel würfeln · Kartoffeln reiben und im Tuch ausdrücken · Pfannkuchenteig glatt rühren · Pfannkuchen wenden · brennendes Fett mit dem Deckel löschen · Fisch schuppen, ausnehmen, waschen und trocken tupfen · mehlieren · Gargrad beim Fisch prüfen (Rückenflosse, Gräte).

### Stand Gruppe C8 (24.12.2026)
6 Gerichte liegen in `muster/gerichte/`. 35 Bilder `k5_*` liegen in `motive/` (abgeholt und angesehen, nicht noch einmal bestellen): Serie229 batch_6b2d4c81f7c481908beedf99d4b8ce79, Serie230 batch_6b2d4c832b1081909e96350187e1a619, Serie231 batch_6b2d4c8435408190b6241227070ac30e. Abholen nach /mnt/project-files/kochbuch/bilder/SerieNNN.
Beim Einbau: Fertigbild `dampfnudeln` zeigt Vanillesoße, im Rezept steht Holundersoße.

## Gruppe C7: Bildauftrag (24.12.2026, vom Nutzer freigegeben, Sammelauftrag, niedrige Qualität)
Serie225 batch_6b2d4c847e8081909a2043f6402bbf7b, Serie226 batch_6b2d4c858ae8819082a25131519a6a67, Serie227 batch_6b2d4c86a9608190a4c1c40d6fb07e4d (je 14 Bilder `k4_*`). Nicht noch einmal bestellen.

### Stand Gruppe C3 (24.12.2026)
6 Gerichte liegen in `muster/gerichte/`. 37 Bilder `k2_*` vom Nutzer freigegeben und bestellt (nicht noch einmal bestellen): Serie209 batch_6b2d4cb4158c81908832dec2cd00fb16, Serie210 batch_6b2d4cb51be88190bd031ae2289a8fbf, Serie211 batch_6b2d4cb5ec3c81908a1fbf58f213f807. Prompt für alle drei: `quellen/prompts/Serie209_Prompt.txt`. Abholen nach /mnt/project-files/kochbuch/bilder/SerieNNN.
Beim Einbau: Linsensuppe nutzt als fertiges Gericht `linsensuppe` (das Spiel zeigt noch `einkochtopf`), Maronensuppe das neue `k2_maronisuppe_fertig`.
Alle 37 Bilder liegen in `motive/` (die 4 Pilzbilder aus Serie 212 ersetzt, geprüft). Abgeholt, nicht neu bestellen.
Gemeldete Handgriffe: Gemüse und Zwiebel würfeln · Zwiebel glasig dünsten · mit Brühe oder Wasser aufgießen · stampfen · heiße Suppe pürieren · Kräuter verlesen und waschen, Brennnessel anfassen · Pilze trocken putzen · mit Mehl bestäuben und glatt angießen · Trockenpilze einweichen und Sud durchseihen · Linsen verlesen · Maronen einritzen, rösten, heiß schälen.
Stand: alle 42 Bilder abgeholt und in `motive/`, Seiten getestet. Schwach: `k4_sauerteig_gehen` (sieht schon gebacken aus), `k4_kbrotlaib_flach` (kaum als misslungen erkennbar), `k4_kbrotlaib_bereit` (Bärlauch nicht eindeutig). Ersatz als Serie228 erst nach Freigabe.
Serie228 (3 Ersatzbilder) freigegeben und bestellt: batch_6b2d5225c14881909732bb46d7498295. Nicht noch einmal bestellen.
Serie232 (Ersatz k5_astrudel_ziehen, freigegeben) bestellt: batch_6b2d531491f4819083875ef01459b2b0. Abgeholt und eingesetzt: der Teig liegt jetzt auf den Handrücken.

## Auftrag: Handgriff-Karten Paket 1 (Stufe 1), Start von Heiko am 24.12.2026 freigegeben
- 16 Karten, Nummern aus `handgriffe.md`: 1, 2, 3, 4, 5, 6, 11, 15, 16, 25, 27, 29, 37, 40, 45, 51.
- Eine Karte: Name, 3 bis 4 Bilder, je ein kurzer Satz, "Woran du es merkst", Achtung nur wo nötig. Vorbild ist die Karte "Fisch ausnehmen" im Muster (`muster/vorlage.html`, `muster/gerichte/forelleblau.json`).
- Ablage in `handgriffe/`, alle Karten im selben Format, dazu eine Probierseite zum Durchklicken (Querformat 760x340 und 844x390 testen).
- Wo dieselbe Karte in mehreren Gerichten vorkommt, nur einmal bauen. Vorhandene Schrittbilder in `motive/` wiederverwenden, wenn sie passen.
- Sachangaben vor dem Einbau prüfen (Messer, heißes Fett, Feuer, Pilze, Wildpflanzen).
- Bilder: Sammelauftrag, niedrige Qualität, Bildserien 250 bis 259. Erst Anzahl und Kosten nennen, bestellen NUR nach Heikos ausdrücklicher Freigabe, dann alle 10 Minuten nachsehen.
- Nichts in `index.html` einbauen, das macht der Einbau-Strang.

### Stand Handgriff-Karten Paket 1 (24.12.2026)
16 Karten liegen in `handgriffe/` (eine JSON-Datei je Karte). Probierseite: `python3 quellen/werkstatt/kochbuch/handgriffe/bauen.py ZIEL.html`, getestet 760x340 und 844x390. Noch nicht im Spiel.
7 Bilder (`quellen/prompts/Serie250_Prompt.txt`) am 24.12. freigegeben und bestellt: batch_6b2d547905bc81909f4fa0041a86389d (nicht noch einmal bestellen).
Abgeholt, angesehen, in `motive/`. Alle Karten sind bebildert. Die Eier-Karte ist auf Wunsch des Nutzers geteilt (25a aufschlagen, 25b trennen): jetzt 17 Karten.
Die 4 Bucheckern-Bilder aus Serie 206 sind abgeholt und liegen in `motive/`.
Serie228 abgeholt, angesehen und eingesetzt. Alle 42 Bilder von C7 sind fertig.

## Gruppe A (Fisch), Stand 24.12.2026
Fertig: 5 Gerichte in `muster/gerichte/` mit allen Bildern (Serie 154, 155, 161, 242). Handgriffe an den Strang "Kochbuch weiterentwickeln" gemeldet. Noch nicht im Spiel.

### Handgriff-Karten neu gestaltet (24.12.2026, Wunsch des Nutzers)
Die ersten Karten waren ihm zu leicht gemacht (Handgriffe vermischt, Bilder aus Rezepten zusammengesucht). Jetzt: 29 Karten, je ein Handgriff, je 4 Schritte mit Titel, Satz und eigenem Bild (`hg_*`), Antippen zeigt den Schritt groß. Die Stände weiter oben zu den 16 bzw. 17 Karten sind damit überholt.
Vom Nutzer am 24.12. freigegeben und bestellt (nicht noch einmal bestellen): 251 batch_6b2d5be845e48190971eaa45286aeee6, 252 batch_6b2d5be9689c819099673171e2f70e64, 253 batch_6b2d5bea4c088190a5c73be2cb114a3c, 254 batch_6b2d5bebbf9c8190947017e84649b87c, 255 batch_6b2d5beccebc81908381463fc0bd9c35. Abholen nach /mnt/project-files/kochbuch/bilder/SerieNNN. Quellen: `handgriffe/QUELLEN.md`.

Stand: 116 Bilder abgeholt und angesehen. 108 liegen in `motive/`, 8 waren falsch: Ersatz `quellen/prompts/Serie256_Prompt.txt`, am 24.12. freigegeben und bestellt: batch_6b2d619187a48190be31f5bae6dcd6e7 (nicht noch einmal bestellen).
Serie 256 abgeholt und angesehen: alle 116 Bilder liegen in `motive/`.

## Auftrag: Handgriff-Karten Paket 2 und 3 (Heiko am 24.12.2026: "alles starten")
- Paket 2 (Stufe 2 und 3): Nummern aus `handgriffe.md`: 7, 8, 9, 12, 14, 18, 21, 22, 23, 33, 35, 36, 38, 39, 41, 42, 43, 48, 53, 54, 55, 56, 57. Bildserien 260 bis 279.
- Paket 3 (Stufe 4 und 5): 10, 13, 17, 20, 24, 26, 28, 30, 31, 32, 34, 44, 46, 47, 49, 50, 52. Bildserien 280 bis 299.
- Aufbau wie die neu gestalteten Karten von Paket 1 in `handgriffe/` (vorlage.html, bauen.py, QUELLEN.md): je Karte nur ein Handgriff, 4 Schritte mit Überschrift, eigene Bilder mit gleichen Händen, gleicher Kleidung und gleichem Brett, keine aus Rezepten zusammengesuchten Bilder, keine weißen Felder, lange Namen umbrechen.
- Heikos Wunsch: ordentliche und sorgfältige Recherche und Ausarbeitung. Sachangaben mit Quellen in QUELLEN.md prüfen.
- Bilder: Sammelauftrag, niedrige Qualität. Erst Anzahl und Kosten nennen, bestellen NUR nach Heikos ausdrücklicher Freigabe im eigenen Strang, dann alle 10 Minuten nachsehen.
- Nichts in `index.html` einbauen, das macht der Einbau-Strang.

### Stand Handgriff-Karten Paket 2 (24.12.2026)
35 Karten (Nummern 30 bis 64) liegen in `handgriffe/`, Prompts `quellen/prompts/Serie260` bis `265` (140 Bilder). Bilder noch NICHT bestellt, wartet auf Heikos Freigabe. Noch nicht im Spiel.

### Stand Handgriff-Karten Paket 3 (24.12.2026)
23 Karten (Stufe 4 und 5) liegen in `handgriffe/` (70_ bis 92_), Quellen in `handgriffe/QUELLEN_paket3.md`, auf 760x340 und 844x390 geprüft. 92 Bilder beschrieben in `quellen/prompts/Serie280` bis `283_Prompt.txt`, am 25.12. von Heiko freigegeben und bestellt (nicht noch einmal bestellen): Serie280 batch_6b2df6ea70bc819095ba34397e666f79, Serie281 batch_6b2df6eb4a288190b432d76d5c691dfb, Serie282 batch_6b2df6ec2d28819084cd97a793fd36dd, Serie283 batch_6b2df6ed4c848190bdbeff766c08a80c. Abholen nach /mnt/project-files/kochbuch/bilder/SerieNNN.

Stand 25.12.: Serie 280 bis 283 abgeholt und angesehen, 79 Bilder in `motive/`, 13 falsch. Ersatz `quellen/prompts/Serie285_Prompt.txt`, am 25.12. freigegeben und bestellt: batch_6b2dfe7ceaf8819081f451e44632b47d (nicht noch einmal bestellen).

Stand 25.12.: Bildbeschreibungen Paket 2 geschärft (jede Karte beschreibt Gefäß, Lebensmittel und Zustand in allen vier Bildern gleich) und bestellt, zusammen mit `hg_puerieren_1` und `hg_sosse_3` aus Paket 1: batch_6b2dfcc39e5c819096ef12553ec6c352 (142 Bilder, Ordner /mnt/project-files/kochbuch/bilder/Serie260-269, nicht noch einmal bestellen).

Stand 25.12.: Sammelauftrag abgeholt und angesehen, 119 Bilder in `motive/` und `img/motive/`, 23 falsch. Ersatz `quellen/prompts/Serie270_Prompt.txt`, erst nach Heikos Freigabe bestellen. Karten 30 bis 64 noch nicht im Spiel.

Serie270 (23 Ersatzbilder) am 25.12. von Heiko freigegeben und bestellt: batch_6b2e01bebdfc819091321ceaac25e76b (nicht noch einmal bestellen).

Stand 25.12.: Serie 285 abgeholt und angesehen. Alle 92 Bilder von Paket 3 liegen in `motive/`, die 23 Karten sind vollstaendig. Noch nicht im Spiel (Einbau-Strang).

Stand 25.12.: Serie270 abgeholt und angesehen (22 übernommen). Offen: 6 Ersatzbilder gesammelt in `quellen/prompts/Serie271_Prompt.txt`, nicht bestellt.

Serie271 (14 Bilder) am 25.12. von Heiko mit "bestellen" freigegeben und bestellt: batch_6b2e10f90b20819090e1a14a5cc30322 (nicht noch einmal bestellen).

Stand 25.12.: Serie271 abgeholt, 12 übernommen; 2 Ersatzbilder in `quellen/prompts/Serie272_Prompt.txt`, nicht bestellt.

Serie272 (2 Bilder) am 25.12. von Heiko freigegeben und bestellt: batch_6b2e19ea8e4c81909583d5a523237242 (nicht noch einmal bestellen).

Stand 25.12.: Serie272 abgeholt, beide gut. Alle Bilder der Karten Paket 2 sind da.

Stand 25.12.: In `Serie351_Prompt.txt` sammelt Heiko Korrekturen (auch Karte 60 aus Paket 2, `hg_trockenpilze_4`). Noch nicht bestellt, nicht doppelt aufnehmen.

Serie351 (7 Bilder) am 25.12. auf Heikos Anweisung bestellt: batch_6b2e46e1c3888190993f7dab316dc6eb (nicht noch einmal bestellen).

Serie351 abgeholt, alle 7 gut und eingesetzt. Alle Karten sind bebildert, Heiko kontrolliert mit /mnt/project-files/kochbuch/Handgriff_Karten_alle.html.

Stand 25.12. abends: Heiko hat die Karten geprüft. Alle bis auf 32_apfel, 39_filetieren, 74_rueckenflosse, 81_strudel_rollen an den Einbau-Strang gegeben. Neuer Prompt Serie353 (8 Bilder) liegt bei Heiko zur Kontrolle, bestellen erst nach seinem Ja.

Serie353 (8 Bilder) am 25.12. von Heiko mit "absenden als Sammelauftrag" freigegeben und bestellt: batch_6b2e975d9b9c8190bce536d222ef2cfb (nicht noch einmal bestellen).

Serie353 abgeholt und eingesetzt (25.12.). Rueckenflosse 2 und 3 treffen die Scherenstellung noch nicht. Karten 32, 39, 70, 77 liegen bei Heiko zur Kontrolle, noch nicht an den Einbau gegeben.

Serie363 eingesetzt: hg_rueckenflosse_2 mit gezeichnetem Pfeil. Karte 74_rueckenflosse liegt bei Heiko zur Kontrolle.

## Mitmachen: Aufbau jeder Frage (seit 26.12., von Heiko so bestätigt)
- `lage`: ein bis zwei Sätze, was gerade passiert ist. `lb`: Bild dazu (Schlüssel aus `bilder`). Das Bild darf die Antwort nicht verraten, sonst `bereit` nehmen.
- Antwortbilder nur, wenn **alle** Antworten eines haben (mit Text darunter), sonst lauter Textknöpfe ohne leere Kacheln.
- Keine sinnlosen Füll-Antworten; lieber nur zwei Antworten. Nicht "dieser/diese" als Antworttext.
- Im Spiel nötig (index.html): `lage` und `lb` anzeigen, Antworttext auch im Kochbuch unter den Bildern, Textliste wie in `muster/vorlage.html`.
