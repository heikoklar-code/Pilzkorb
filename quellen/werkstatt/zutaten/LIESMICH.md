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
