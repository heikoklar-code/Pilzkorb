# Ruf-Stufen neu (Auftrag Heiko, 29.12.2026)

Heiko: „Der Ruf Waldlegende wurde viel zu früh erreicht. … Die Punktanforderungen müssen viel höher sein, man kann auch mehr Stufen oder Zwischenstufen einbauen. Die letzte Stufe sollte man erst erreichen wenn man alle Poi aus der Naturkunde sicher kennt.“

Ein Titel braucht **beides**: genug Punkte UND die bestandene Stufe im Naturkunde-Quiz (`wbSt().lv`).

| Titel | ab Punkten | bestandene Naturkunde-Stufe | Preise am Markt (m) |
|---|---|---|---|
| Waldneuling | 0 | – | 1 |
| Beerensammler | 200 | – | 1.05 |
| Sammelprofi | 500 | 1 | 1.15 |
| Spurenleser | 1000 | 1 | 1.2 |
| Waldkenner | 1800 | 2 | 1.3 |
| Pilzexperte | 3000 | 3 | 1.5 |
| Naturkundiger | 4500 | 4 | 1.6 |
| Waldweiser | 6500 | 5 | 1.65 |
| Meister des Waldes | 10000 | 6 | 1.75 |
| Waldlegende | 15000 | 7 | 2 |

Stufe 7 heißt: das Stufen-Quiz zu allen Arten aller Gruppen bestanden, falsche Antworten so lange wiederholt, bis sie richtig sind. Die Punktzahlen sind geschätzt, nicht durchgespielt.

## Beim Einbau beachten
- `TITLES` bekommt eine Mindeststufe, `tIdx()` prüft Punkte und Stufe.
- Feste Nummern hängen an Titeln und müssen mitwandern: `wxHtml` und Wald-Quiz (`ti>=2`, `ti>=3`, `TITLES[2]`, `TITLES[3]`) sollen weiter bei **Waldkenner** und **Pilzexperte** greifen (neu Nummer 4 und 5).
- Bestehende Spielstände: Punkte bleiben, Titel wird neu berechnet. `st.title` ist eine Nummer der alten Liste und muss einmal neu gesetzt werden, ohne Fest-Fenster.
- Anzeige „nächster Titel“ (`rufHtml`, „Ziele“ um `K('🎖️ Dein Ruf'…`) muss auch die fehlende Naturkunde-Stufe nennen, der Balken darf nicht bei 100 % ohne Erklärung stehen.
- Text im Fest-Fenster „Du weißt jetzt so viel wie …“ hängt an `ti===2/3`.
- Geschichten: es gibt 6 (`GESCH`), eine je Titel für die ersten 6 Titel reicht so.
- Anleitung (Tabelle der Titel) anpassen.
- Werden später neue Arten ergänzt, bleibt `lv` 7; sie werden dann nicht nachgeprüft.
