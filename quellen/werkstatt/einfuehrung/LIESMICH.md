# Einführung für neue Spieler (Entwurf, 28.12.2026)

Noch NICHT im Spiel. Erst Heikos Abnahme, dann baut der Einbau-Strang ein.

- Code: `einfuehrung.js` (am Ende des Skript-Blocks von `index.html` einfügen).
- Start-Knopf: aus `if(!rlInfo()&&!beschInfo()&&st&&st.score>0)zgIntro()` wird
  `if(!einfAngebot()&&!rlInfo()&&!beschInfo()&&st&&st.score>0)zgIntro()`.
  Damit ersetzt das Angebot bei Neuen den alten Text „Willkommen im neuen Wissenshof“; die Namenswahl ist mit drin.
- Nur neue Spieler (0 Punkte), nur einmal; unter ⚙ „Einführung ansehen“ jederzeit wieder.
- Geprüft bei 844x390 und 760x340 in einer Testkopie.
- Beim Einbau: Anleitung ergänzen, `VER` hochzählen.
