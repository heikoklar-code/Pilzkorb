# Prüfskripte für den Einbau
In ein eigenes Arbeitsverzeichnis kopieren (z. B. /tmp/t), aus dem Spielordner starten.
- `python3 eru.py` legt `_t.html` an (index.html mit `window.__e` zum Ausführen im Spiel); danach löschen.
- Server `python3 -m http.server 8766`, dann `NODE_PATH=$(npm root -g) node ba.js` (Starttest, gut: `760 []` und `844 []`) und `nk.js` (Stufenbilder, braucht `_t.html`, derzeit 140 Bilder).
- `pk51.js`: Paketprüfung an Port 8778 (siehe Übergabe).
