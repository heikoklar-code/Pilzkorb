# Zutaten in Wald und Wiese (Wunsch Heiko, 26.12.2026)

Heikos Worte: "ich möchte in Wald und Wiese mehr Zutaten für die freigeschalteten Gerichte finden" und
"es ist Juni und ich finde ständig Reisig, altes Laub und Käfer".

## Einbauen (nur Einbau-Strang)
`python3 quellen/werkstatt/zutaten/einbau.py` ändert `index.html`. Danach wie gewohnt VER, Test, Anleitung.

## Was es tut
- Zutaten aller offenen Rezepte (Kochbuch, Heilkunde) wachsen in ihrer Jahreszeit sicher: so viele wie das Gericht, mindestens 2.
  Auch dann, wenn die Art in der Naturkunde noch nicht offen ist.
- Fünf Plätze bleiben für Tiere frei. Die Wiese hat sieben statt fünf Plätze.
- Behebt nebenbei: Bucheckern und Eicheln sind im Wald nie gewachsen.

## Geprüft (26.12., je 300 nachgestellte Gänge)
- Juni, Wald: vorher reichten die Walderdbeeren in 2 bis 6 von 100 Gängen für ein Gericht, nachher in 100.
- Juni, Wiese: vorher Löwenzahn in 1 bis 25 von 100, nachher in 100.
- 760x340 und 844x390: keine Fehler, Wiese mit sieben Plätzen sieht sauber aus.

## Zweiter Teil: Wünsche passend zum Monat (Wunsch Heiko, 26.12.2026)
`python3 quellen/werkstatt/zutaten/einbau2.py` (nach dem ersten Teil, der schon drin ist).
- Gaststube und Nachbarn fragen nur nach offenen Gerichten, deren Zutaten es in diesem Monat gibt. Salben, Tee und Saft aus dem Regal gehen immer.
- Zutaten aus der Natur haben Erntemonate (auch in Wald und Wiese). Gibt es weniger passende Gerichte als Gäste, hat ein Gast keinen besonderen Wunsch.
- Geprüft für alle 12 Monate mit 1, 2 und 5 Kochstufen: keine Fehler, jede gewünschte Wildzutat wächst auch.
- Noch im Browser ansehen: Gaststube mit einem Gast ohne Wunsch.

Quellen für die Erntemonate (26.12.2026): https://www.wildkochen.de/wildfruechte.html ,
https://www.abendzeitung-muenchen.de/ratgeber/ernaehrung/beeren-sammeln-wann-sie-wachsen-wo-man-sie-findet-und-worauf-man-dabei-achten-muss-art-1056201 ,
https://www.kraeuterleben.de/wildkraeuter-kalender ,
https://selbstversorgt-leben.de/selbstversorgung/wildkrauter-sammeln-monatliche-ubersicht-der-schatze/
Haselnuss, Bucheckern, Eicheln, Esskastanie und Waldmeister sind nicht einzeln mit einer Quelle belegt (übliche Herbst- bzw. Frühlingsmonate).
