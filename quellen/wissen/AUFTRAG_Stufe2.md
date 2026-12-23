# Arbeitsauftrag: neue POIs für Naturkunde-Stufe 2

Projekt: Browserspiel „Wissenshof – Teil 1: Der Pilzkorb“. Es bewahrt altes, nützliches Wissen über Natur und Selbstversorgung und gibt es weiter.
Zielgruppe: Jugendliche ab 14, Erwachsene von 35 bis 55, die altes Wissen nachholen wollen, und Großeltern.

Lies ZUERST:
1. `quellen/wissen/LIESMICH.md`, mit Aufbau, Leitfrage, Stufen und Regeln für Stufe 6
2. mindestens zwei fertige Dateien aus deiner Gruppe als Vorbild für Ton, Länge und Form (siehe Liste unten)

## Aufgabe
Schreibe für jede deiner 5 Arten eine Datei `quellen/wissen/<dateiname>.md`, genau im Format der vorhandenen Dateien:
- Kopfzeile `# Deutscher Name (Wissenschaftlicher Name)`
- dann `Kategorie: … · Bild im Spiel: \`schlüssel\``, wenn nötig mit kurzem Zusatz wie bei `knollenblaetterpilz.md`
- 7 Stufen mit genau diesen Überschriften: `## Stufe N · Name · Thema`
  - Bei Tieren, Vögeln und Insekten heißt Stufe 5 „Nutzen und Helfen“, sonst „Nutzen und Verarbeiten“.
  - Bei giftigen Arten darfst du Stufe 5 anders benennen, wie in `fliegenpilz.md` oder `knollenblaetterpilz.md` (Schutz, Erste Hilfe, Giftnotruf).
- Jede Stufe hat genau 3 Fakten. Jeder Fakt hat:
  - 1 bis 3 einfache Sätze. Wichtige Wörter stehen in `**fett**`.
  - die Zeile `   - Frage: …`
  - die Zeile `   - ✔ richtige Antwort · ✘ falsche Antwort · ✘ falsche Antwort`. Die falschen Antworten sollen glaubhaft und ähnlich lang sein.
- Unter jeder Stufe steht eine Zeile `Quellen: …` mit echten, nachprüfbaren Quellen.

## Regeln (vom Spieleentwickler festgelegt, unbedingt einhalten)
- **Leitfrage bei jedem Fakt:** „Welche Relevanz und welchen Nutzen hat das für den Spieler?“ Nur Nützliches: etwas tun können, Gefahr vermeiden, Irrtümer erkennen, die Natur schützen. Keine oberflächlichen „nett zu wissen“-Fakten. Es sollen die **21 wichtigsten, nützlichsten Informationen** zu der Art sein.
- **Jeden Fakt im Internet nachprüfen** (WebSearch). Gute Quellen sind Behörden, Fachverbände (DGfM, NABU, BUND, LBV, Deutscher Jagdverband, Landesfischereiverbände), Universitäten, Giftinformationszentren, BfR, RKI und Gesetze. Wikipedia nur als Ergänzung. Erfinde keine Quellen.
- Was je nach Bundesland verschieden oder unsicher ist, wird mit ⚠ markiert und kurz erklärt, wie in `steinpilz.md` und `reh.md`.
- **Sammel-Grundsatz** (nur so viel ernten, wie man braucht und verarbeiten kann, und so sammeln, dass die Natur nicht leidet): Er darf vorkommen, aber NICHT bei jeder Art als eigener Fakt.
- **Stufe 6 „Überliefertes“:** nur Wissen, das heute noch jemandem nützt. Dazu gehören alte Handgriffe, alte Regeln und Hausmittel, die man **prüft**: Was stimmt, was ist ein gefährlicher Irrtum? Namen, Sagen und Lieder höchstens als kleine Beigabe, nie als eigene Quizfrage.
- **Heilkunde:** Überlieferte Anwendungen dürfen erzählt werden, auch Tinkturen, Salben, Umschläge und auch bei ungenießbaren oder giftigen Pflanzen. Immer klar trennen: so hat man es früher gemacht · das weiß man heute (anerkannt, nicht belegt oder gefährlich) · darauf musst du achten (innerlich/äußerlich, Gegenanzeigen, wann zum Arzt). Keine Heilversprechen (nicht „heilt“, sondern „wurde genutzt gegen“). Bei stark giftigen Pflanzen keine Anleitung zum Selbermachen und keine Mengen. Genaue Regeln: `quellen/konzept/Wissensbuecher.md`, Abschnitt Heilkunde.
- **Fachlich genau:** Das Reh hat ein Gehörn, Hirsche haben ein Geweih. Bärlauch: nur 1 Blatt pro Pflanze ernten. Kein Widerspruch zu den vorhandenen Dateien.
- Einfache Sprache ohne Fachwörter, oder Fachwörter kurz erklären. Keine Gedankenstriche als Satzzeichen, lieber Punkt oder Doppelpunkt.
- Verweise gern auf die Verwechslung mit Arten aus Stufe 1, wenn sie wichtig ist (Stufe 3 „Sicher unterscheiden“).
- Ändere KEINE anderen Dateien, nichts committen, `index.html` nicht anfassen.

## Rückmeldung am Ende (kurz)
- welche Dateien du geschrieben hast
- welche Stellen unsicher sind oder ⚠ tragen
- welche Fakten du absichtlich weggelassen hast, weil sie nicht stimmten
