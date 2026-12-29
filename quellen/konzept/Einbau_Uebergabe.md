# Übergabe Einbau (29.12.2026)

## Stand
- Zweig `wissenshof`, letzter Einbau 74a28a2. Einzelheiten je Änderung in `quellen/STAND.md`.
- Laufend auf wissenshof.de: R72 (mit curl nachgesehen am 29.12.). `VER` im Lager: 2026-12-29r72.

## Nächstes Paket (nur auf Wunsch)
- R73, gebaut gegen Commit 071544a (vorher mit curl prüfen, ob R72 noch läuft).
- `VER` hochzählen, Anleitung (`quellen/anleitung/anleitung.html`, danach `cd quellen && node pdf.js`; dabei `kochbuch.pdf` vorher sichern und zurückkopieren), Plakat (`quellen/plakat/LIESMICH.md`).
- `bash quellen/umzug/paket.sh /mnt/project-files/pakete/wissenshof_r73.zip 071544a`
- Prüfen: `git worktree add /tmp/t/o 071544a`, ZIP und `quellen/umzug/entpacken.php` hineinkopieren, dort `php entpacken.php`, `php -S 127.0.0.1:8778`, `pk51.js`; jede Datei der ZIP mit dem Lager vergleichen (`.htaccess` mit `quellen/umzug/htaccess.txt`); Worktree entfernen.
- Zeile in `quellen/STAND.md`, Paket-Notiz im Projektgedächtnis (all-inkl-paket). entpacken.php nur auf Wunsch mitgeben.
- Anleitung und Plakat seit R72 nachführen: alle Einträge in `quellen/STAND.md` mit „beim Paket“ bzw. „noch in keinem Paket“ (u. a. obere Leiste, Ortsnamen, Offizin, Ruf-Titel-Tabelle, Fenster schließen, Wollstube mit Filzen, 5 Gäste statt „3 Gäste“ auf dem Plakat, Tierecke, Stufenbilder, Weidenruten am Markt, Knopf „Erzählen“).

## Offen / erwartete Lieferungen
- Erzählungen: 5 Kapitelbilder (koehler_1, eis_1, sauerkraut_2, hildegard_2, hildegard_3) kommen nach Abnahme vom Erzähl-Strang (session_01WKaT3JHD4kpkwXDW4DKC13) nach `img/geschichten/`.
- Gaststube: Gäste am Tisch mit Essen auf dem Geschirr der Kochstufe, liefert der Strang dazu (Serie 454).
- Naturkunde-Stufenbilder (session_01WKaT3KTViqo2e5wpjYcftZ): `quellen/werkstatt/naturkunde_bilder/etappe6/` (32 Insekten, noch nicht im Spiel, `NKA`/`NKT` in index.html), weitere Etappen folgen. `g5/` wartet, bis die Arten im Spiel sind.
- Werkbank: 16 neue Baupläne liegen in `quellen/werkstatt/werkbank/`, noch ohne Einbau-Auftrag.

## Prüfwege
- `quellen/werkstatt/einbau_pruefen/`. Querformat 760x340 und 844x390.
- Naturkunde: nach Änderungen in `quellen/wissen/*.md` `python3 quellen/wissen/bauen.py`.
