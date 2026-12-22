# Die Wissensbücher (Stand 22.12.2026, zum Besprechen)

## Entscheidungen des Nutzers (22.12.2026)
- „Pilzkunde, Kräuter und Gewässerkunde kommen in die Naturkunde“ ist **inhaltlich** gemeint: Pilze, Kräuter und Fische sind Gruppen von Arten in der Naturkunde.
- **Die Titel und die Fertigkeiten fallen weg.** Die alten, mit Wissen gekauften Stufen (Pilzkunde, Kräuterwissen, Kochkunst, Gewässerkunde) gibt es nicht mehr.
- Korrektur: **Die Ruf-Titel bleiben** (Waldneuling … Waldlegende). Wegfallen nur die gekauften Fertigkeiten.
- **Jedes Buch (Fachgebiet) hat eigene Wissenspunkte**, zum Beispiel Naturkunde-Wissen, Küchen-Wissen.
- **Das Stufensystem gibt neue POIs frei.** Der Wald zeigt nur freigeschaltete POIs (Basis-Set zum Start, Erweiterungen über die Stufen).
- Jedes weitere Buch bekommt **eine eigene Umgebung**, so wie der Wald für die Naturkunde: zum Beispiel Küche (Kochbuch), Werkstatt (Handwerk), Garten, Stall.


Festgelegt vom Nutzer: Aus dem Wissensbuch werden **mehrere Wissensbücher**. Jedes hat denselben Aufbau
(Arten oder Themen mit 7 Stufen × 3 Wissen, Stufen-Quiz bei Oma in Etappen, Stufe mit Wissen aufschlagen).

| Nr. | Wissensbuch | Inhalt | Wer erklärt | Stand |
|---|---|---|---|---|
| 1 | **Naturkunde** | Arten des Waldes: Pilze, Kräuter, Früchte, Tiere, Insekten, Vögel, Bäume; später Fische (Bach), Moor, Berg … | Oma | in Arbeit (35 Arten fertig) |
| 2 | **Kochbuch** | Gerichte, Zubereiten, Haltbarmachen (Vorrat) | Oma | geplant |
| 3 | **Heilkunde** | Überliefertes Wissen über Heilpflanzen | Oma | geplant, besonders vorsichtig (siehe unten) |
| 4 | **Handwerk** | Holz, Werkzeug, Bienen, Hof | Opa | geplant |
| 5 … | weitere | Ideen: Garten, Wetter und Himmel, Tiere auf dem Hof, Wasser und Feuer | | offen |

## Die alten Fertigkeiten gehen in die Bücher über

| Bisher (Fertigkeit, kostet Wissen) | Kommt in |
|---|---|
| Pilzkunde (10 Stufen) | Naturkunde |
| Kräuterwissen (6 Stufen) | Naturkunde |
| Gewässerkunde (4 Stufen) | Naturkunde |
| Kochkunst (4 Stufen) | Kochbuch |

**Vorschlag:** Die Fertigkeiten werden nicht mehr einzeln gekauft. Jede Stufe eines Buches schaltet
die passenden Fertigkeiten mit frei. So gibt es nur noch **einen** Weg: lernen, Quiz bestehen, Stufe mit Wissen aufschlagen.

Verteilung in der Naturkunde (20 Fertigkeiten auf 7 Stufen):

| Naturkunde-Stufe | schaltet frei (Beispiel) |
|---|---|
| 1 Neuling | Pilzkunde I, Kräuterkunde I, Gewässerkunde I |
| 2 Lehrling | Scharfer Blick, Kräuterkunde II, Fischregeln |
| 3 Geselle | Pilzkunde II, Kräuterblick, Spürnase |
| 4 Wandergeselle | Meisterwissen (Trüffel), Wildfrucht-Kenner, Geduldiger Angler |
| 5 Meister | Pilzkenner, Heilkräuterwissen, Fischkenner |
| 6 Altmeister | Waldläufer, Marktkunde, Kräutermeister |
| 7 Hüter des Wissens | Pilzsachverständiger, Großmeister der Pilze |

Achtung: Bisher kann man „Pilzkunde I“ schon für 8 Wissen lernen. Mit dem Vorschlag kommt sie erst mit
Naturkunde Stufe 1, also nach dem ersten Stufen-Quiz und 40 Wissen. Dann müssten die Preise der Stufen
neu gerechnet werden (die Fertigkeiten kosteten zusammen 2022 Wissen).

## Heilkunde: besondere Vorsicht
- Das Spiel gibt **keine Heilanweisungen**. Es erzählt, was früher überliefert wurde, und sagt dazu, was die Wissenschaft heute weiß.
- Jede Seite hat den Hinweis: Bei Beschwerden zum Arzt oder in die Apotheke.
- Quellen: amtliche Bewertungen (zum Beispiel HMPC der Europäischen Arzneimittel-Agentur, Kommission E), keine Ratgeber-Seiten.
- Giftige Verwechslungen und Gegenanzeigen kommen zuerst.

## Offene Fragen an den Nutzer
1. Sollen die alten Fertigkeiten mit den Buch-Stufen frei werden (Vorschlag oben) oder weiter einzeln gekauft werden, nur unter dem Buch angezeigt?
2. Wie heißt der Titel-Weg, wenn es mehrere Bücher gibt? Ein Titel pro Buch (zum Beispiel „Geselle der Naturkunde“) oder ein gemeinsamer?
3. Was kommt zur Bescherung am 24.12.? Vorschlag: nur die Naturkunde, die anderen Bücher als „kommt bald“ (verschlossen) im Reiter Lernen.

## Entscheidungen vom 22.12.2026 (zweiter Teil), umgesetzt
- Im Wald gibt es nur die 35 POIs des Basis-Sets, dazu die giftigen Doppelgänger, vor denen ihre Fakten warnen. Weitere POIs kommen mit der nächsten Naturkunde-Stufe (Feld `ab` in `quellen/wissen/bauen.py`).
- Vögel auf der Karte: nur die 5 POI-Vögel. Blätter im Versteck: nur die 5 POI-Bäume. Insekten auf der Karte: nur die POI-Insekten.
- Angeln: erst mit der zweiten Stufe, sobald die Fische als POIs recherchiert sind (Gruppe `fische` mit `ab` 2).
- Küche (Reiter, Rezepte, Kochkunst) erscheint erst mit dem Kochbuch. Der Nutzer entscheidet, wann.
- Nichts wird als „kommt bald“ angekündigt. Neues erscheint erst, wenn es eingeführt ist (Schalter `KUECHE`, `NACHT_ON`, `AST` in `index.html`).
- Die alten Fertigkeiten sind ausgeblendet. „Scharfer Blick“ (Doppelgänger im Wald erkennen) gibt es ab Naturkunde-Stufe 2.
- Pilzpulver und Einwecken im Vorrat gehen ohne Kochkunst.
- Das Verwechslungsquiz fragt nur Paare zu freigeschalteten Arten.
- Die Preise werden vorerst nicht neu gerechnet.
