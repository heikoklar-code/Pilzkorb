# Umzug zu all-inkl (wissenshof.de)

Das Paket für den Webhoster packt `bash quellen/umzug/paket.sh ZIEL.zip` (ohne Bauteile und Notizen).

## Umzugs-Seite

Diese Seite kommt an die ALTE Adresse (heikoklar-code.github.io/Pilzkorb), sobald das Spiel beim neuen Anbieter läuft.

1. In `index.html` hier die Konstante `NEU` auf die neue Adresse setzen.
2. Ein neues, öffentliches GitHub-Lager mit dem Namen `Pilzkorb` anlegen (das bisherige Lager vorher umbenennen und auf privat stellen).
3. Nur diese `index.html` (und eine leere `sw.js`, die den alten Zwischenspeicher ablöst) dort hineinlegen und GitHub Pages einschalten.

Was passiert: Beim ersten Aufruf schickt die Seite den Spielstand, die Schriftgröße und einen Einsende-Entwurf an die neue Adresse mit (`#umzug=…`). Das Spiel übernimmt ihn dort, wenn noch kein Spielstand da ist (oder fragt nach, wenn der alte mehr Punkte hat). Danach leitet die Seite nur noch weiter.
