# Pilzkorb – Arbeitsweise (dauerhafte Wünsche des Nutzers)

- Immer auf Deutsch antworten, einfach und ohne Fachwörter erklären (Nutzer ist Anfänger). Eigene Vorschläge sind erwünscht.
- Das ganze Spiel steckt in `index.html`. Bilder liegen in `img/motive/` (WebP, 360x360, durchsichtig). Anleitung und Kochbuch werden aus `quellen/` erzeugt (siehe `quellen/LIESMICH.md`).

## Nach jeder Änderung
1. Im Browser im Querformat testen (760x340 und 844x390).
2. Auf `wissenshof` speichern.
3. Das Claude-Artefakt „Pilzkorb“ neu veröffentlichen (https://claude.ai/artifact/VhFdXYQQgdVHo8FmnWfUKK, öffentlich geteilt, nur geänderte Dateien schicken).
4. Anleitung und Kochbuch mit anpassen.
5. Die Konstante `VER` in `index.html` hochzählen, damit Handys die neue Version laden.

## Paket für wissenshof.de (23.12.2026)
- Nur bauen und schicken, wenn der Nutzer darum bittet, nicht nach jeder Änderung.
- Vorher nachsehen, welche Version läuft (`curl -s https://wissenshof.de/index.html | grep -o "const VER='[^']*'"`), und nur die Änderungen seit dieser Version packen: `bash quellen/umzug/paket.sh ZIEL.zip STAND` (STAND = letzter Commit mit dieser VER, damit nichts fehlt).

- Abgleich mehrerer Geräte (24.12.2026): `spielstand.php` speichert auf wissenshof.de unter einem Code im Ordner `spielstaende/` (nie löschen oder überschreiben). Test mit `php -S`. Änderungen am gespeicherten Inhalt auch im Datenschutz nachführen.

## Bilder von ChatGPT
- Bilder können auch direkt über die OpenAI-API erzeugt werden (24.12.2026): `python3 quellen/bilder_api.py ZIELORDNER PROMPTDATEI` (Wunsch des Nutzers: immer als Sammelauftrag in niedriger Qualität; Abholen mit `--holen`) (Schlüssel liegt in der Umgebung „Pilzkorb“). Kostet Geld des Nutzers: vorher Anzahl und ungefähre Kosten nennen und auf sein Ja warten. Ergebnisse ansehen, erst dann als WebP in `img/motive/` ablegen.
- Immer schon den Prompt für die NÄCHSTE Bildserie mitliefern, bevor der Nutzer das Ergebnis der letzten Serie schickt.
- Jeder Prompt endet mit „Nenne die ZIP-Datei genau: SerieNN_Pilzkorb.zip“ (die ersten 8 Buchstaben müssen die Serie eindeutig zeigen).
- Ein Prompt wird NIE nachträglich geändert, sobald er beim Nutzer ist (er ist dann schon bei ChatGPT in Arbeit).
- Vor jedem neuen Prompt `quellen/prompts/UEBERSICHT.md` lesen: keine Art doppelt (auch andere Namen derselben Art prüfen). Danach die Übersicht aktualisieren.
- Aussortierte Bilder werden ersetzt (23.12.2026): jedes in `quellen/prompts/Serie101_Sammelliste.md` eintragen. Bei 12 Motiven den Prompt Serie 101 erstellen und dem Nutzer schicken.
- Prompts IMMER als Datei liefern (Fenster mit Download-Symbol): als `quellen/prompts/SerieNN_Prompt.txt` speichern und mit SendUserFile (display: attach) schicken, nicht nur als Text im Chat.

## Inhaltliche Festlegungen
- Abendsegler und andere Nachttiere gehören zur Nachtwanderung (Laterne).
- Das Häuschen heißt „Haus im Wald“ (früher Pilzberatung). Dort wohnt Oma: Im Spiel immer „deine Oma“ (und „dein Opa“) sagen, nie nur „Oma“ (Ausnahme: Geschichte von Jonas und seiner Oma). Sie prüft die Funde, stellt die Quizfragen und erzählt Geschichten.
- Reiter im Haus: Korb, Lernen, Quiz, Küche, Vorrat, Markt, Tiere, Erzählen. Ein roter Punkt zeigt, wo gerade etwas zu tun ist.
- Deine Oma spricht dich nur mit der gewählten Anrede an (mein Junge, mein Mädel oder Name), nie mit einem Titel. Nach einer bestandenen Stufe sagt sie: „Herzlichen Glückwunsch, Lena! Du hast die Stufe 5 bestanden. Du erhältst den Titel: Meister der Naturkunde. Hier ist dein Abzeichen.“
- Das Verwechslungsquiz findet bei Oma im Reiter Quiz statt.
- Wissens-Fakten (`quellen/wissen/`): Bei jedem Fakt fragen „Welche Relevanz und welchen Nutzen hat das für den Spieler?“. Nur Nützliches (tun können, Gefahr vermeiden, Irrtümer erkennen, Natur schützen). Jeden Fakt vor dem Einbau im Internet nachprüfen und Quellen nennen.
- Sammel-Grundsatz immer wieder erwähnen (nicht bei jeder Art als Fakt): nur so viel ernten, wie man braucht und verarbeiten kann, und so sammeln, dass die Natur nicht darunter leidet.
- Der Hinweis „Echte Pilze immer von einer Pilzberatung prüfen lassen“ bleibt (echte Beratungsstelle).
- Ton der Texte (23.12.2026): nicht förmlich und nicht übergenau, sondern warm, wie deine Oma erzählt. Hinweise nur dort, wo wirklich etwas passieren kann, nicht bei jedem Eintrag; das Allgemeine (Arzt) einmal vorne im Buch.
- Heilkunde ist dem Nutzer sehr wichtig (23.12.2026): Altes Wissen über Heilkräuter weitergeben, auch Tinkturen, Salben und Umschläge und auch bei ungenießbaren oder giftigen Pflanzen. Klar trennen: früher so gemacht · heute bekannt · darauf achten. Keine Heilversprechen (auch ein Arzt gibt keine). Bei stark giftigen Pflanzen keine Anleitung zum Selbermachen. Regeln: `quellen/konzept/Wissensbuecher.md`, Abschnitt Heilkunde. In der Naturkunde keine konkreten Heilanwendungen, nur ein Verweis auf das Buch Heilkunde.

## Datenschutz, Impressum und Umzug (Stand 21.12.2026)
- Impressum und Datenschutz: Seite im Spiel (Knopf „§ Impressum und Datenschutz“ im Fundbuch). Angaben stehen in der Konstante `IMP` in `index.html` (Name und Anschrift sind eingetragen).
- Das Spiel lädt nichts von fremden Anbietern (Schrift liegt in `fonts/`). So soll es bleiben: keine Zählprogramme, keine Werbung, keine externen Dienste.
- Einsendungen: Pflicht-Häkchen „Wissen dauerhaft im Spiel und in Büchern zum Spiel verwenden“; freiwillig „Name nennen“ und „Aufnahme im Original abspielen“. Jede Einsendung bekommt eine Nummer (W0001 …). Die Liste mit Nummer, Name und E-Mail führt nur der Nutzer privat, nie auf GitHub. Bei Widerruf werden Name und Original-Aufnahme entfernt, das Wissen bleibt.
- Original-Aufnahmen kommen NIE ins GitHub-Lager und nicht ins Claude-Artefakt, erst nach dem Umzug in einen Ordner `wissen/` beim Webhoster.
- Umzug (ab 22.12.2026 in Arbeit): all-inkl.com mit wissenshof.de, SSL ist eingerichtet (Umzugspaket: `bash quellen/umzug/paket.sh ZIEL.zip`), danach GitHub-Lager auf privat. An der alten Adresse bleibt die Umzugs-Seite aus `quellen/umzug/` (nimmt den Spielstand mit).
- Künftig nur mit der anonymen GitHub-Adresse speichern (nicht mit der privaten E-Mail).

## Großes Ziel (Stand 21.12.2026)
- Aus Pilzkorb soll ein umfangreiches Spiel werden, das altes, aber lebensnotwendiges Wissen bewahrt und weitergibt (Richtung Selbstversorger).
- Opa ist eingebaut (Serie 16, zeigt sich im Haus bei Vorrat und Erzählen). Er erklärt traditionelles Handwerk, zum Beispiel Holz sammeln, hacken und trocknen.
- Opa hat auch Bienen (so wie der Vater des Nutzers, ein Imker).
- Nächster Schwerpunkt: Balancing grundlegend umbauen, langsamer und tiefer lernen. Basis-Set 35 POIs (7 Kategorien × 5), 7 Wissensstufen × 3 Fakten, Stufen-Quiz schaltet Erweiterungen frei. Planung: `quellen/konzept/Plan_Wissensstufen.md` (dazu `Wissen_vertiefen.md`). Erst besprechen, dann umsetzen.
- Zielgruppe: Jugendliche ab 14 und junge Erwachsene, Erwachsene von 35 bis 55, die altes Wissen nachholen wollen, und Großeltern, die ihr Wissen weitergeben sollen.
- „Dein Wissen teilen“ ist eingebaut (Reiter Erzählen): Text, Diktieren, Sprachaufnahme, Senden über das Teilen-Menü. Alle Spieler dürfen einsenden; jede Einsendung wird vor dem Einbau geprüft. Die Projekt-E-Mail-Adresse steht in der Konstante `TEIL_AN` in `index.html`: deinwissen@smart.ms. Dieselbe Adresse nutzt der Knopf „✉️ Kontakt“ unten im Fundbuch.
- Vorlesen (🔊) und Schriftgröße (im Fundbuch) sind eingebaut.
- Grundsatz Geld: Das Wissen im Spiel bleibt immer kostenlos. Bezahlt werden darf nur Zusätzliches (gedrucktes Koch- oder Wissensbuch, Unterstützer-Version mit besonderer Grafik, Spenden, Fördergeld). Ideen werden in `quellen/konzept/Ideen_Finanzierung.md` gesammelt; neue Ideen dort ergänzen.
- Neuer Name (festgelegt 21.12.2026): **Wissenshof**, Untertitel „Teil 1: Der Pilzkorb“. Adresse wissenshof.de bei all-inkl bestellt (Tarif Privat, SSL-Zusatz nötig). Markenregister geprüft: frei. Intern bleiben alle Speicher-Schlüssel `pilzkorb-…` (NICHT ändern, sonst ist der Spielstand weg). Das Claude-Artefakt heißt weiter „Pilzkorb“.

## Wissenshof: ein Name, ein Arbeitsstand (24.12.2026)
- Das Projekt heißt **Wissenshof** und läuft bei all-inkl (wissenshof.de). Umstellung am 24.12.2026 um 16:00. Änderungen immer so durchführen, dass es dort weiter funktioniert.
- Gebaut wird nur auf dem GitHub-Zweig `wissenshof`. Ein neuer Zweig nur, wenn wirklich eine zweite Fassung gebaut werden soll, dann mit eigenem Namen.
- `main` ist nur die Umzugs-Seite an der alten Adresse: nicht mehr ändern und eingeschaltet lassen, bis die alten Spieler drüben sind (erst danach das Lager auf privat).
- Test-Artefakt „Pilzkorb Test“: https://claude.ai/artifact/5v1CD7n83riGJ4Hcain13X (Slug 27cb17f2-d178-44c3-a36c-097adab10e8a, nur geänderte Dateien schicken).
- Nicht bevormunden: Zeitplan und Umfang entscheidet der Nutzer.
- Die Claude-Artefakte nehmen höchstens 512 Dateien, das Test-Artefakt ist voll (23.12.2026). Neue Bilder mit `python3 quellen/artefakt_test.py ZIEL.html SERIEN…` in die Seite packen und diese Datei als index.html hochladen. Beim Relaunch gilt dasselbe für das öffentliche Artefakt; GitHub hat keine Grenze.
- Zum Relaunch gehört auch wissenshof.de (Umzug läuft, 23.12.2026): Paket mit `bash quellen/umzug/paket.sh ZIEL.zip` bauen, dem Nutzer schicken, er entpackt es bei all-inkl. Der Test-Knopf „Bücher öffnen“ steckt nur in `quellen/artefakt_test.py`, nie in `index.html`.
- WICHTIGSTE VORGABE (23.12.2026): höchstens 3 Klicks für den Spieler (manche sind fast 77). ENTSCHIEDEN: Morgen wird nach wissenshof.de umgezogen. Die alte Adresse (`main`, altes Spiel) bringt Spieler ab 24.12. 16 Uhr nach 5 Sekunden selbst hinüber (Spielstand kommt mit, dann „Spielen“ und „Los geht’s“). Die Einladung ist seit 23.12. auf `main` (Commit 9306340). Die neue Version liegt im Hauptordner von wissenshof.de.
- Gründungsmitglieder: Wer vor dem Relaunch gespielt hat, hat `pilzkorb-gruender` im Speicher (oder einen alten Spielstand `pilzkorb-wald`) und bekommt das Abzeichen „Gründungsmitglied“.
- Monate (22.12.2026): Ein Waldstück = ein Monat, Start im September. 12 eigene Monatskarten (Serie 29/30, Oktober = bisherige Herbstkarte) kommen in `MONIMG` in `index.html`; Fundstellen pro Karte von Hand setzen. Neue POIs/Erweiterungen bekommen später eigene Karten oder Varianten.
- Wissensbücher (22.12.2026): Das erste heißt **Naturkunde** (früher „Wissensbuch“; intern bleibt `WB`/`st.wb`). Geplant: Kochbuch, Heilkunde, Handwerk, weitere. Pilzkunde, Kräuterwissen und Gewässerkunde gehören zur Naturkunde, Kochkunst zum Kochbuch. Konzept: `quellen/konzept/Wissensbuecher.md`.
- Wissensbuch-Daten: nach jeder Änderung in `quellen/wissen/*.md` `python3 quellen/wissen/bauen.py` laufen lassen.
- Umfang: so viele geprüfte POIs wie möglich, keine feste Zahl. Rest folgt in wöchentlichen Updates.
- Stufenweise Einführung (22.12.2026): Im Wald nur freigeschaltete POIs der Naturkunde (Start: 35 Basis-POIs; giftige Doppelgänger nur, wenn sie selbst als POI freigeschaltet sind). Neue Gruppen bekommen in `quellen/wissen/bauen.py` die Stufe `ab`. Fische kommen mit Stufe 2. Ruf-Titel bleiben, alte Fertigkeiten sind weg, jedes Buch bekommt eigene Wissenspunkte.
- Nichts als „kommt bald“ ankündigen: Küche (`KUECHE`), Nachtwanderung (`NACHT_ON`) und morscher Ast (`AST`) erscheinen erst, wenn der Nutzer sie einführt. Küche kommt mit dem Kochbuch.

## Drei Arten von Sitzungen (24.12.2026)
- **Bauen:** ein Thema, z. B. „Kochbuch“. Nur **eine** Haupt-Sitzung baut am Hauptprogramm (`index.html`, `VER`, Paket für wissenshof.de). Weitere Bau-Sitzungen dürfen parallel entwickeln: Sie legen alles in `quellen/werkstatt/THEMA/` ab, mit einer kurzen `LIESMICH.md` (was ist fertig, wie einbauen), und ändern das Hauptprogramm nicht. Die Haupt-Sitzung baut es später ein.
- **Ideen:** Wünsche sammeln und besprechen, baut nichts.
- **Drumherum:** Verein, Werbung, Geld, ändert nichts am Spiel.
- Wie lange eine Sitzung läuft, bleibt flexibel. Jede Sitzung startet der Nutzer selbst in der App, keine Untersitzungen.

## Sparsam arbeiten (Nutzungsvolumen, 23.12.2026)
- Standard-Modell ist **Sonnet**. Opus nur für schwierige Aufgaben und dann in einer eigenen Sitzung.
- Helfer (Agenten) nur nach Zustimmung des Nutzers. Vorher eine grobe Schätzung nennen (Anzahl Helfer, ungefähre Tokens, ungefährer Anteil an der 5-Stunden-Grenze).
- Helfer laufen mit Sonnet, höchstens 2 gleichzeitig.
- Für jedes große Thema eine neue Sitzung (z. B. „Stufe 4 einbauen“, „Bilder einbauen“). Lange Sitzungen machen jede Antwort teurer.
- Nach einer größeren Aufgabe kurz sagen, wie aufwendig sie war; der Nutzer prüft den Verbrauch unter claude.ai → Einstellungen → Nutzung.
