# Garten ausgebaut (Strang „Gartenbau im Spiel ausarbeiten“, 25.12.2026)

Fertig zum Einbau, noch NICHT im Spiel. Einbau: `python3 quellen/werkstatt/garten/einbauen.py index.html`
(ersetzt den Block „Eigener Garten“ und drei Einzelstellen, bricht ab, wenn eine Stelle nicht mehr passt).

## Was dazukommt
- 8 neue Gemüse (Zuckererbse, Busch- und Stangenbohne, Tomate, Gurke, Kürbis, Weißkohl, Rote Bete), zusammen 18
- Ein Pflege-Handgriff je Monat (Gießen, Mulchen, Hacken, Jäten, Schnecken, Eisheilige), bringt mehr Ertrag
- Kompost vom Hof fürs Beet; Fruchtfolge (Beet wählen); Radieschen als Markiersaat bei Möhren
- Eigenes Saatgut bei Erbsen und Bohnen; Keimprobe im Winter; Gartenbuch; „❗ Mein Garten“ auf dem Hof
- Gemüse passt freiwillig in Gerichte des Kochbuchs (Punkte extra)

## Alte Spielstände
`st.beet`, `st.saat` bleiben gültig. Neu: `st.hum` (Kompost), `st.gart` (Fruchtfolge, Gartenbuch).
`st.frisch` hat neue Schlüssel: feldsalat spinat radieschen erbse bohne tomate gurke kuerbis weisskohl rotebete.

## Geprüft
760x340 und 844x390, Probelauf über 24 Monate mit allen Gemüsen: keine Skriptfehler.

## Anleitung (beim Einbau ergänzen)
Im Garten gibt es vier Beete. Wähle beim Säen das Beet: Nicht zweimal hintereinander dieselbe Pflanzenfamilie.
Einmal im Monat wartet ein Handgriff. Kompost bekommst du am Komposthaufen. Im Winter kannst du altes Saatgut prüfen.

## Noch ohne eigenes Bild (Zeichen statt Bild)
Spinat, Buschbohne, Rote Bete. Nichts bestellt.

## Quellen
- Aussaatzeiten: https://www.bzfe.de/fileadmin/resources/Bildung/Tabelle_Aussaat_und_Pflanzzeiten.pdf
- Gießen, Mulchen, Hacken: https://www.nabu.de/aktiv-werden/naturnah-gaertnern/pflanzen-und-pflanztipps/tipps-fuer-die-bewaesserung-im-garten
- Schnecken: https://www.nabu.de/aktiv-werden/naturnah-gaertnern/pflanzenschutz-ohne-gift/tipps-gegen-schnecken-im-garten
- Fruchtfolge: https://www.nabu.de/aktiv-werden/naturnah-gaertnern/pflanzen-und-pflanztipps/mischkultur-und-fruchtfolge-weckruf-fuer-den-boden
- Stickstoff bei Hülsenfrüchten: https://utopia.de/ratgeber/knoellchenbakterien-das-sollten-hobbygaertnerinnen-wissen_210181/
- Möhren, Markiersaat: https://www.gartenakademie.sachsen.de/download/2_GAK_Fachtext_Moehre.pdf
- Saatgut: https://utopia.de/ratgeber/samenfestes-saatgut-das-steckt-dahinter/ und https://www.gartenjournal.net/bohnen-saatgut-ernten
- Keimprobe: https://www.oekotest.de/bauen-wohnen/Keimprobe-Kann-ich-Samen-vom-Vorjahr-noch-verwenden_13595_1.html
- Eisheilige: https://www.oekotest.de/freizeit-technik/Aussaat-im-Mai-Welches-Gemuese-kann-im-Mai-ausgesaet-werden_13793_1.html
