# Opas Werkbank: Baupläne und Material (25.12.2026)

Fertig und im Querformat getestet (760x340, 844x390). Noch nicht im Spiel.

## Einbau (Stand 26.12.2026)
Die Werkbank ist schon im Spiel. Neu dazu nur auf `wissenshof` im Hauptordner:
`python3 quellen/werkstatt/werkbank/hofplaetze.py` (braucht `img/motive/insektenhotel_dunkel.webp`).
Nicht vorher `einbauen.py` laufen lassen (das war der erste Einbau). `werk.js` ist der neue Block zum Nachlesen.

Was das Skript ändert (Wünsche von Heiko, 26.12.):
- Igelhaufen auf die Wiese, Frühbeet in den Garten (Plan erst mit eigenem Garten).
- Trockenrahmen lehnt schräg an der linken Wand, Insektenhotel dunkler, Futterhaus auf einem Stamm.
- Drei neue Pläne: Krauthobel (eine Portion mehr je Gärtopf), Krautstampfer (ein Fehler kostet keine Portion),
  Kellerregal (drei Töpfe statt zwei). Noch ohne Schrittbilder, gezeichnete Ersatzbilder.

## Was drin ist
- 11 Baupläne mit gezeichnetem Plan (Maße), Material, Werkzeug, 6 Schritten, Merksätzen und Nutzen.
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
- Bienen (`quellen/konzept/Bienen_Imkern.md`, Abschnitt 6): 7 Baupläne als eigene Gruppe, erst nach Heikos Ja.
- Handwerk: Brennnesselschnur als weiteres Material.

## Bilder (nichts Neues bestellt)
Schrittbilder der ersten 8 Pläne sind da (nur `insekt_5` fehlt). Für die 3 neuen Pläne fehlen sie noch.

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

## Baupläne zum Nachbauen (26.12.2026)

Im Ordner `bauplaene/` liegt zu jedem Bauprojekt ein PDF (Material, Zeichnungen, Handgriffe, Schritte).
Neu erzeugen: `NODE_PATH=$(npm root -g) python3 NAME.py ZIEL.pdf` (gemeinsame Teile: `bauplan.py`; Futterhaus hat ein eigenes Skript).
Das Spiel ist davon nicht geändert.
