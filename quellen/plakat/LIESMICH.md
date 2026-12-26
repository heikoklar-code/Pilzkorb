# Plakat „Der Wissenshof auf einen Blick“

Format quer (bis A1), Bilder und Schrift aus dem Spiel, ohne ChatGPT. Entwurf vom 26.12.2026.

## Bei jedem Einbaupaket aktualisieren (Wunsch Heiko, 26.12.2026, wie die Anleitung)

1. Die Texte und Zahlen in `build.py` stehen fest im Programm. Sie ändern sich nicht von selbst: mit dem Stand des Pakets in `index.html` vergleichen (Stufen und Kosten, Freischaltungen, neue Bereiche, Ausrüstung, Baupläne, Tierfreundschaften, Quiz, Abzeichen) und Neues ergänzen, Entfallenes streichen.
2. Neu erzeugen, im Hauptordner:
   - `python3 quellen/plakat/build.py . /tmp/plakat.html`
   - `node quellen/plakat/render.js /tmp/plakat.html quellen/plakat/Wissenshof_Plakat.pdf 1`
   - `node quellen/plakat/render.js /tmp/plakat.html /mnt/project-files/plakat/Wissenshof_Plakat.png 2`
3. `render.js` muss „alles passt“ melden. Danach das Bild selbst ansehen (nichts verdeckt, Pfeile stimmen).
4. PDF und Bild zusammen mit dem Paket schicken.

Stand des Inhalts: Bau-Stand vom 26.12.2026 morgens. Später Eingebautes (z. B. Bienen) fehlt noch.
