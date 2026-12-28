# Pilzkorb – Arbeitsweise (dauerhafte Wünsche des Nutzers)

- Immer auf Deutsch antworten, einfach und ohne Fachwörter erklären (Nutzer ist Anfänger). Eigene Vorschläge sind erwünscht.
- Das ganze Spiel steckt in `index.html`. Bilder liegen in `img/motive/` (WebP, 360x360, durchsichtig). Anleitung und Kochbuch werden aus `quellen/` erzeugt (siehe `quellen/LIESMICH.md`).

## Stand des Projekts
- `quellen/STAND.md` (fertig, offen, als Nächstes) zuerst lesen und am Ende ergänzen. In diese Datei hier kommen nur dauerhafte Regeln.

## Nach jeder Änderung
1. Im Browser im Querformat testen (760x340 und 844x390).
2. Auf `wissenshof` speichern.
3. Kochbuch nur bei Bedarf anpassen.

## Paket für wissenshof.de (23.12.2026)
- Nur bauen und schicken, wenn der Nutzer darum bittet, nicht nach jeder Änderung.
- Nur beim Paket (24.12.2026): Anleitung anpassen und `VER` in `index.html` hochzählen (damit Handys die neue Version laden). Die Nummer in `VER` (…r45) ist die Nummer des ZIP-Pakets (`wissenshof_r45.zip`) und steht auf der Startseite („Version R45 vom …“, Wunsch 24.12.2026): beide immer gleich halten.
- Beim Paket auch das Plakat „Wissenshof auf einen Blick“ aktualisieren (`quellen/plakat/`), so wie die Anleitung (Wunsch 26.12.2026). Ablauf in `quellen/plakat/LIESMICH.md`.
- Vorher nachsehen, welche Version läuft (`curl -s https://wissenshof.de/index.html | grep -o "const VER='[^']*'"`), und nur die Änderungen seit dieser Version packen: `bash quellen/umzug/paket.sh ZIEL.zip STAND`. STAND = der Commit, aus dem das laufende Paket gebaut wurde (beim Paketbau in `quellen/STAND.md` notieren). Fehlt der Eintrag: der erste Commit mit dieser VER, damit nichts fehlt.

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
- Wissens-Fakten werden mit jeder Stufe hochwertiger (24.12.2026): oben echtes Fachwissen, keine Allgemeinplätze (`quellen/wissen/LIESMICH.md`).
- Der Hinweis „Echte Pilze immer von einer Pilzberatung prüfen lassen“ bleibt auf dem Startbildschirm und bei „Impressum und Datenschutz“; im Haus steht er nicht mehr (Wunsch 24.12.2026).
- Ton der Texte (23.12.2026): nicht förmlich und nicht übergenau, sondern warm, wie deine Oma erzählt. Hinweise nur dort, wo wirklich etwas passieren kann, nicht bei jedem Eintrag; das Allgemeine (Arzt) einmal vorne im Buch.
- Heilkunde ist dem Nutzer sehr wichtig (23.12.2026): Altes Wissen über Heilkräuter weitergeben, auch Tinkturen, Salben und Umschläge und auch bei ungenießbaren oder giftigen Pflanzen. Klar trennen: früher so gemacht · heute bekannt · darauf achten. Keine Heilversprechen (auch ein Arzt gibt keine). Bei stark giftigen Pflanzen keine Anleitung zum Selbermachen. Regeln: `quellen/konzept/Wissensbuecher.md`, Abschnitt Heilkunde. Anwendungen mit Anleitung stehen nur in der Heilkunde. Die Naturkunde nennt die möglichen Anwendungen kurz und verweist auf die Heilkunde (25.12.2026).

## Datenschutz und Impressum
- Impressum und Datenschutz: Seite im Spiel (Knopf „§ Impressum und Datenschutz“ im Fundbuch). Angaben stehen in der Konstante `IMP` in `index.html` (Name und Anschrift sind eingetragen).
- Das Spiel lädt nichts von fremden Anbietern (Schrift liegt in `fonts/`). So soll es bleiben: keine fremden Zählprogramme, keine Werbung, keine externen Dienste. Eigener Aufrufzähler `zaehler.php` (Wunsch 28.12.2026): zählt nur auf wissenshof.de, speichert nur Zahlen im Ordner `zaehler/` (nie löschen oder überschreiben), keine IP, nichts auf dem Gerät.
- Einsendungen: Pflicht-Häkchen „Wissen dauerhaft im Spiel und in Büchern zum Spiel verwenden“; freiwillig „Name nennen“ und „Aufnahme im Original abspielen“. Jede Einsendung bekommt eine Nummer (W0001 …). Die Liste mit Nummer, Name und E-Mail führt nur der Nutzer privat, nie auf GitHub. Bei Widerruf werden Name und Original-Aufnahme entfernt, das Wissen bleibt.
- Original-Aufnahmen kommen NIE ins GitHub-Lager, sondern nur in einen Ordner `wissen/` beim Webhoster.
- Künftig nur mit der anonymen GitHub-Adresse speichern (nicht mit der privaten E-Mail).

## Großes Ziel
- Aus Pilzkorb soll ein umfangreiches Spiel werden, das altes, aber lebensnotwendiges Wissen bewahrt und weitergibt (Richtung Selbstversorger).
- Opa ist eingebaut (Serie 16, zeigt sich im Haus bei Vorrat und Erzählen). Er erklärt traditionelles Handwerk, zum Beispiel Holz sammeln, hacken und trocknen.
- Opa hat auch Bienen (so wie der Vater des Nutzers, ein Imker).
- Langsam und tief lernen: 7 Wissensstufen × 3 Fakten, das Stufen-Quiz schaltet Erweiterungen frei (`quellen/konzept/Plan_Wissensstufen.md`). Größere Umbauten erst besprechen, dann umsetzen.
- Zielgruppe: Jugendliche ab 14 und junge Erwachsene, Erwachsene von 35 bis 55, die altes Wissen nachholen wollen, und Großeltern, die ihr Wissen weitergeben sollen.
- „Dein Wissen teilen“ (Reiter Erzählen): Alle Spieler dürfen einsenden, jede Einsendung wird vor dem Einbau geprüft. Projekt-E-Mail deinwissen@smart.ms (Konstante `TEIL_AN` in `index.html`, auch für „✉️ Kontakt“).
- Grundsatz Geld: Das Wissen im Spiel bleibt immer kostenlos. Bezahlt werden darf nur Zusätzliches (gedrucktes Koch- oder Wissensbuch, Unterstützer-Version mit besonderer Grafik, Spenden, Fördergeld). Ideen werden in `quellen/konzept/Ideen_Finanzierung.md` gesammelt; neue Ideen dort ergänzen.
- Name: **Wissenshof**, Untertitel „Teil 1: Der Pilzkorb“. Alle Speicher-Schlüssel `pilzkorb-…` NICHT ändern, sonst ist der Spielstand weg. Es gibt keine Claude-Artefakte zum Spiel mehr (am 24.12.2026 gelöscht): nichts dorthin veröffentlichen, getestet wird im Browser.

## Wissenshof: ein Name, ein Arbeitsstand (24.12.2026)
- Das Projekt läuft bei all-inkl (wissenshof.de). Änderungen immer so durchführen, dass es dort weiter funktioniert.
- Gebaut wird nur auf dem GitHub-Zweig `wissenshof`. Ein neuer Zweig nur, wenn wirklich eine zweite Fassung gebaut werden soll, dann mit eigenem Namen.
- `main` ist nur die Umzugs-Seite an der alten Adresse: nicht mehr ändern und eingeschaltet lassen, bis die alten Spieler drüben sind (erst danach das Lager auf privat).
- Nicht bevormunden: Zeitplan und Umfang entscheidet der Nutzer.
- wissenshof.de: Paket dem Nutzer schicken, er entpackt es bei all-inkl in den Hauptordner.
- WICHTIGSTE VORGABE: höchstens 3 Klicks für den Spieler.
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
- Recherche (24.12.2026): in eigenen, frischen Strängen, je Strang eine Gruppe mit 5 Arten (nicht je Art). Recherche und Prüfung im selben Strang, Ergebnis als Dateien nach `quellen/wissen/` auf `wissenshof`, nicht durch Gespräche weiterreichen. Ins Spiel baut später ein Strang ein, wenn die Stufe vollständig ist. Der Nutzer startet die Stränge nacheinander.
- Standard-Modell ist **Sonnet**. Opus nur für schwierige Aufgaben und dann in einer eigenen Sitzung.
- Helfer (Agenten) nur nach Zustimmung des Nutzers. Vorher eine grobe Schätzung nennen (Anzahl Helfer, ungefähre Tokens, ungefährer Anteil an der 5-Stunden-Grenze).
- Helfer laufen mit Sonnet, höchstens 2 gleichzeitig.
- Für jedes große Thema eine neue Sitzung (z. B. „Stufe 4 einbauen“, „Bilder einbauen“). Lange Sitzungen machen jede Antwort teurer.
- Nach einer größeren Aufgabe kurz sagen, wie aufwendig sie war; der Nutzer prüft den Verbrauch unter claude.ai → Einstellungen → Nutzung.
