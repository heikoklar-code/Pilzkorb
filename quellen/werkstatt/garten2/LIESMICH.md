# Garten Stufe 2 und Gemüse am Marktstand (26.12.2026)

Heikos Ja vom 26.12.: Stufe 2 bauen, rohes Gemüse am Marktstand verkaufen, die 3 Bilder auf die Sammelbestellung.
Fertig zum Einbau, noch NICHT im Spiel: `python3 quellen/werkstatt/garten2/einbauen.py index.html`

## Neu
- „🎓 Lehre beim Gärtner“ im Garten: drei Lehrjahre, je Aufgaben und drei Fragen.
  1. Säen und Pflegen: 4 Saatgut, 10 Wissen. 2. Boden und Fruchtfolge: fünftes Beet. 3. Saatgut und Vorrat: Handschlag, 30 Punkte.
- Marktstand „Vom Hof“: jedes Gartengemüse einzeln oder „Alle“ verkaufen (1 bis 4 Taler, kein Kaufen).
- Vorratskammer: das Gemüse steht mit Bild im Regal.

## Bilder
Nichts neu zu bestellen: `spinat` und `buschbohne` sind in Serie369 (schon bestellt), `rote_bete.webp` gibt es.
Sobald `img/motive/spinat.webp` und `buschbohne.webp` liegen, erscheinen sie von selbst; bis dahin steht im Beet ein Zeichen, im Regal bleibt der Platz bei Spinat leer.

## Alte Spielstände
Neu nur Felder in `st.gart` (lj, ok, ern, kn, eig). `st.beet` bekommt nach Lehrjahr 2 einen fünften Platz.

## Geprüft
760x340 und 844x390: alle drei Lehrjahre durchgespielt, Verkauf, keine Skriptfehler.

## Anleitung (beim Paket ergänzen)
Beim Gärtner kannst du in die Lehre gehen: drei Lehrjahre mit kleinen Aufgaben und je drei Fragen. Dein Gemüse kannst du am Marktstand verkaufen.

## Quellen der Fragen
- Saattiefe, Lichtkeimer: https://utopia.de/ratgeber/lichtkeimer-und-dunkelkeimer-erklaerung-und-bekannte-arten/
- Anbaupause, Senf, Kohlhernie: https://www.lksh.de/fileadmin/PDFs/Gartenbau/Fruchtfolge_im_Garten.pdf
- Kürbis bitter, Verkreuzung: https://www.test.de/Gemuese-aus-dem-Garten-Giftige-Bitterstoffe-in-Kuerbis-und-Zucchini-4901183-0/
- Vereinzeln: https://www.gartenakademie.sachsen.de/download/2_GAK_Fachtext_Moehre.pdf
- Bohnenkerne lagern: https://www.gartenjournal.net/bohnen-saatgut-ernten
