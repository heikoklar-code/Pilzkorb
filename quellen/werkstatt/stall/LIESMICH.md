# Stall (Ziegen und Schafe): fertig zum Einbau

Vorschlag zum Lesen: https://claude.ai/artifact/Y4eYd8LRCXVLTzwZipPJXq
Nur vorhandene Bilder (milchziege, schaf, ziegenkaese, nb_baeuerin). Keine Bestellung nötig.

## Dateien
- `stall.js`: ganze Logik und 13 Fragen der Bäuerin.
- `stall.css`: drei Karten nebeneinander (passt bei 760x340 und 844x390).
- `probe.py`: baut die Stellen in eine Kopie von index.html ein (`python3 probe.py <repo> <ziel.html>`), dort stehen die vier Einbaustellen.

## Einbaustellen (wie probe.py)
1. `stall.js` vor „Gaststube“ einfügen.
2. „Bei der Bäuerin“: Knopf „In den Stall“ (`data-stall="open"`). Der Stall ist damit nach 5 Handschlägen offen.
3. `huehner()`: `2+Math.floor(R()*3)` durch `eierMenge(mon())` ersetzen (Winter und Mauser weniger Eier).
4. `stall.css` in den `<style>`-Block.

## Beim Einbau beachten
- Milch geht in `frisch().milch`. Stellt der Einbau-Strang Milch und Eier auf ein Lager um, muss `stall.js` dieselbe Stelle nutzen.
- Neu: `FRISCH.kaese` (Frischkäse) und `st.stall` im Spielstand.
- Wolle wird nur gezählt (`st.stall.wolle`); Verwendung kommt mit dem Handwerk.
- Geprüft: Ertrag, Schur, Frischkäse, Eiermenge im Browser, keine Fehler. Nicht geprüft: Zusammenspiel mit dem neuen Milch-Lager.

## Nachtrag 26.12.: Kaninchen
- `python3 quellen/werkstatt/stall/kaninchen.py index.html index.html` (Stall ist schon eingebaut; das Skript ergänzt Karte, 7 Fragen und kleinere Schrift in den Karten).
- Kaninchen kommen nach 6 Monaten Ziegenpflege, bringen Mist (Würmer) und Wissen; geschlachtet wird nichts.
- Geprüft bei 760x340 und 844x390 ohne Fehler. Fakten: TVT-Merkblatt 157 https://www.landkreis-passau.de/media/10279/tvt-mb_157_heimtiere-kaninchen_092019.pdf
- Stall-Innenbild steht in `quellen/prompts/Sammelliste_Nachbarschaft.md` (3b), noch nicht bestellt.
