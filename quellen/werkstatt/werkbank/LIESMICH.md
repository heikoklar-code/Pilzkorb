# Opas Werkbank: Baupläne und Material (25.12.2026)

Fertig und im Querformat getestet (760x340, 844x390). Noch nicht im Spiel.

## Einbau
Auf `wissenshof` im Hauptordner: `python3 quellen/werkstatt/werkbank/einbauen.py`. Das ersetzt den alten
Werkbank-Block in `index.html` durch `werk.js` und setzt die Anschlussstellen. Es bricht mit Fehlermeldung ab,
wenn eine Stelle nicht mehr passt (dann liegt die fertige Fassung auf `claude/project-thread-9t92y6`).
Danach wie gewohnt `VER`, Anleitung (Werkbank, Material, Verkaufen) und Paket.
Weitere Änderungen an `werk.js` nimmt das Skript beim zweiten Aufruf mit (nur den Block).

## Was drin ist
- 8 Baupläne mit gezeichnetem Plan (Maße), Material, Werkzeug, 6 Schritten, Merksätzen und Nutzen.
- Ablauf wie beim Kochen: Plan mit Wissen erwerben, Material sammeln, beim ersten Mal zuschauen, Material wählen,
  Schritte ordnen. Ab dem zweiten Stück aus dem Kopf.
- Material: Reisig (dürre Äste im Wald), Schilfrohr und Weidenruten (feuchte Wiese, Oktober bis Februar),
  Bretter, Draht, Schnur, Leinen, Stroh, altes Fenster (gegen Taler).
- Das erste Stück steht auf dem Hof (Insektenhotel und Trockenrahmen neu platziert), weitere kann man verkaufen
  (höchstens 2 Stück im Monat, auch am Marktstand).
- Wirkung: siehe `nutz` je Plan in `werk.js`.
- Neue Kleinigkeit: Anzündholz aus Reisig.
- Alte Spielstände: schon gebaute Projekte gelten als Plan erworben und gebaut.

## Noch nicht drin (Wünsche anderer Stränge, gleicher Aufbau)
- Fermentieren: Krauthobel, Krautstampfer, Kellerregal.
- Bienen (`quellen/konzept/Bienen_Imkern.md`, Abschnitt 6): 7 Baupläne als eigene Gruppe, erst nach Heikos Ja.
- Handwerk: Brennnesselschnur als weiteres Material.

## Bilder (nichts bestellt)
Frühbeet ist gezeichnet. Möglich: je Bauschritt ein Bild (48) plus Frühbeet und Schilfbund, zusammen 50 Bilder.

## Quellen
- Schnittzeiten und Röhricht: https://dejure.org/gesetze/BNatSchG/39.html
- Holz sammeln nur mit Erlaubnis: https://www.thueringenforst.de/aktuelles-service/aktuelle-meldungen/detailseite/darf-ich-im-wald-holz-sammeln-was-waldbesuchende-beim-holzsammeln-wissen-sollten
- Wildbienen-Nisthilfen: https://www.bund-bremen.net/fileadmin/bremen/Publikationen/Stadtnatur/Gefaehrdete_Wildbienen-Nisthilfen_bauen_und_Lebensraeume_schaffen.pdf
  und https://www.nabu-sinsheim.de/hilfe-notfall-kontakt-tipps-wissenswertes-infos/tipps-f%C3%BCr-den-bau-eines-insektenhotels/
- Nistkasten-Maße: https://samen.de/voegel/vogelfutter-voegel/nistkasten-selber-bauen/
- Futterhaus: https://www.nabu.de/tiere-und-pflanzen/voegel/helfen/vogelfuetterung/11771.html/
- Reisigbesen: https://www.nabu.de/aktiv-werden/tipps-und-anleitungen/mal-und-basteltipps/einen-reisigbesen-binden
- Igel: https://gartenkunde.com/tiere-im-garten/igelhaus-bauen-und-aufstellen
- Weiden einweichen: https://korbsalix.at/wissenswertes/anleitung-weiden-einweichen/
- Frühbeet: https://www.plantura.garden/gartenpraxis/tipps-und-tricks/fruehbeet-selber-bauen
- Die Maße von Trockenrahmen, Futterhaus, Igelhaufen, Korb und Frühbeet sind Richtwerte, nicht aus einer Bauanleitung.
