# Übergabe: Stufe 4 fertigstellen (Stand 23.12.2026)

**Erledigt am 23.12.2026:** Stufe 4 ist komplett eingebaut (40 Arten, 5 neue Bäume, VER r10). Offen nur: Bilder Serie 39.

Auftrag und Artenliste: `quellen/wissen/AUFTRAG_Stufe4.md` und `quellen/konzept/Stufe4_Vorschlag.md`.
Regeln wie bei Stufe 3 (Vorbild: z. B. `quellen/wissen/salweide.md`), Heilkunde-Regel beachten: in der Naturkunde keine Heilanwendungen, nur ein Satz mit Verweis auf die Heilkunde.

## Stand
- Die 4 Helfer wurden durch die Nutzungsgrenze unterbrochen. Ihre Dateien sind gespeichert, aber **nicht geprüft** und evtl. unvollständig.
- Datei vorhanden (prüfen mit `lies()` aus `bauen.py`: je Stufe 3 Fakten, je 3 Antworten, Quellen): hallimasch, schwefelkopf, perlpilz, pantherpilz, birkenpilz, knoblauchsrauke, vogelmiere, kornelkirsche, johannisbeere, esskastanie, heckenkirsche, seidelbast, hermelin, regenwurm, kreuzspinne, ohrwurm, totengraeber, admiral, feldahorn, wildapfel, douglasie, robinie.
- Noch zu schreiben (18): wilde_moehre, maedesuess, fingerhut, damhirsch, wildkaninchen, waldeidechse, schlingnatter, blaumeise, gruenspecht, gimpel, rotmilan, sperber, stechpalme, biber, graureiher, bergmolch, rueckenschwimmer, sumpfdotterblume.

## Danach
1. In `bauen.py` die Gruppen mit `S4`/`@4` eintragen (wie S3), `python3 quellen/wissen/bauen.py`.
2. Prüfen, ob jede Art im Wald erscheinen kann (SP, SURP, KT, BV, FISCH, BAUM). Neue Bäume (feldahorn, wildapfel, douglasie, robinie, stechpalme) brauchen BAUM-Einträge und SVG-Blätter `b_…` (Bilder kommen mit Serie 39).
3. Test 760x340 und 844x390, VER hochzählen, auf `wissenshof` speichern, Test-Artefakt (nur index.html), Umzugspaket neu bauen.
