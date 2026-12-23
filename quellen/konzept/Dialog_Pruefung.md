# Prüfung der Dialoge und Texte in index.html

Stand: 23.12.2026, Zweig `relaunch`. Nicht geprüft: Wissensdaten zwischen `/*WB-START*/` und `/*WB-END*/`, die Geschichte von Jonas.
Nur angeschaut, nicht bewertet: Küche, Nachtwanderung und morscher Ast (sind ausgeschaltet).

Die Zeilennummern stimmen für den Stand beim Prüfen. Die Datei wurde während der Prüfung schon weiter bearbeitet, deshalb können sie sich um ein paar Zeilen verschieben. Maßgeblich ist der Suchtext in der zweiten Spalte (genau so steht er in index.html).

## A. Stört am meisten: Stimme von Oma und Opa, Titel, falsche Verben, alte Begriffe

| Zeile | Jetziger Text (Suchtext) | Vorschlag | Grund |
|---|---|---|---|
| 1146 | `Ich bin Opa. Früher hatten wir keinen Kühlschrank.` | `Früher hatten wir keinen Kühlschrank.` (der Satz „Ich bin Opa“ fällt weg) | Ein echter Opa stellt sich seinem Enkel nicht mit „Ich bin Opa“ vor. Wirkt wie ein Spieledialog. Wenn eine Vorstellung nötig ist: „Na, da bist du ja! Früher hatten wir keinen Kühlschrank …“ |
| 1096 | `Herzlichen Glückwunsch, ${ANR()}! Du hast die Stufe ${w.lv} bestanden. Du erhältst den Titel: ${wbN(w.lv-1)}${w.lv===7?' in der':' der'} Naturkunde. Hier ist dein Abzeichen.` | `Geschafft, ${ANR()}! Stufe ${w.lv} hast du bestanden. Hier ist dein Abzeichen „${wbN(w.lv-1)}“.` | „Du erhältst den Titel“ ist Behördendeutsch, und Titel sollen nur Abzeichen sein. „Neuling der Naturkunde“ ist ein schiefes Bild. Eine Oma sagt „Geschafft!“ und gibt das Abzeichen. |
| 1100 | `Dein Titel: <b>${wbN(6)} in der Naturkunde</b>.` | `Dafür bekommst du das Abzeichen <b>„${wbN(6)}“</b>.` | Wieder „Titel“. „Hüter des Wissens in der Naturkunde“ klingt wie eine Urkunde. |
| 2286 | `from:'Schlag in der Naturkunde Stufe 2 auf'` | `from:'Öffne in der Naturkunde Stufe 2'` | „aufschlagen“ für Stufen ist hier noch übrig geblieben. |
| 2277 | `n:'Handwerksweg: '+wbTitel(),t:'Dein Titel in der Naturkunde. Jedes bestandene Stufen-Quiz bei deiner Oma bringt dich eine Stufe weiter.'` | `n:'Naturkunde: '+wbTitel(),t:'Dein Abzeichen in der Naturkunde. Jedes bestandene Stufen-Quiz bei deiner Oma bringt dich eine Stufe weiter.'` | „Titel“ soll „Abzeichen“ heißen. „Handwerksweg“ passt nicht zur Naturkunde (es geht um Pilze und Tiere, nicht um ein Handwerk) und taucht sonst nirgends als Begriff auf. |
| 1051 | `<b>Dein Handwerksweg: ${wbTitel()}</b>` | `<b>Dein Abzeichen: ${wbTitel()}</b>` | Wie oben. Einheitlicher Begriff „Abzeichen“. |
| 1029 | `'Noch ohne Titel'` | `'noch keins'` (ergibt „Dein Abzeichen: noch keins“) | „Titel“ vermeiden. |
| 1098 | `'Jetzt kannst du den Handwerksweg abschließen.'` | `'Jetzt kannst du die letzte Stufe abschließen.'` | „Handwerksweg“ (siehe oben). |
| 1719 | `Mit allen ${VQA().length} Stempeln wirst du <b>Kenner der Verwechslungen</b>.` | `Hast du alle ${VQA().length} Stempel, bekommst du das Abzeichen <b>„Kenner der Verwechslungen“</b>.` | „wirst du Kenner“ ist wieder ein Titel, den Oma verleiht. Abzeichen statt Titel. |
| 2256 | `Dazu kommen die langen Erzählungen der Beraterin.` | `Dazu kommen die langen Erzählungen deiner Oma.` | Alter Begriff „Beraterin“. Im Haus wohnt deine Oma. |
| 13 | `Eine Pilzberaterin prüft die Funde` | `Deine Oma prüft die Funde` | Alter Begriff (Beschreibung des Spiels, z. B. für die Suche). Dort stehen auch noch „Jahreszeiten wechseln“ und der Satzrest „Ähnlich einem Wimmelbild- und Entdeckerspiel.“, besser: „Es ist ähnlich wie ein Wimmelbild- und Entdeckerspiel.“ |
| 475 | `Bei der Beratung bringt ungefähr jeder vierte essbare Pilz doppelte Punkte.` | `Bei deiner Oma bringt ungefähr jeder vierte essbare Pilz doppelte Punkte.` | „Beratung“ ist der alte Name. Steht sichtbar im Fundbuch bei den Tieren. |
| 480 | `Pilze von totem Holz bringen bei der Beratung 1 Punkt mehr.` | `Pilze von totem Holz bringen bei deiner Oma 1 Punkt mehr.` | Wie oben. |
| 568 | `Jeder essbare Pilz bringt bei der Beratung 1 Punkt mehr.` (beim Pilzmesser) | `Jeder essbare Pilz bringt bei deiner Oma 1 Punkt mehr.` | Wie oben, steht am Markt. |
| 1285 | `Jeder essbare Fund bringt bei der Beratung 1 Wissen mehr.` | `Jeder essbare Fund bringt bei deiner Oma 1 Wissen mehr.` | Wie oben. |
| 572 | `Kräutergarten an der Hütte` | `Kräutergarten am Haus` | Das Häuschen heißt „Haus im Wald“, nicht „Hütte“. |
| 481 | `Trüffel findest du schon ab Wissensstufe 3.` | `Trüffel findest du schon früher.` (oder an die neue Stufe anpassen) | Die alten Wissensstufen gibt es nicht mehr. Der Spieler denkt an Stufe 3 der Naturkunde, das stimmt nicht. Bitte im Code prüfen, wann es wirklich gilt. |
| 980 | `data-wqnext="1">Frage stellen</button>` | `data-wqnext="1">Frag mich!</button>` | Nicht der Spieler stellt die Frage, sondern deine Oma. Der Knopf sagt das Gegenteil. |
| 1101 | `Was du falsch hattest, fragt dich deine Oma danach noch einmal ab.` | `Was du falsch hattest, frage ich dich danach noch einmal.` | Im selben Reiter spricht Oma beim Wald-Quiz und Verwechslungsquiz selbst („Ich habe noch 3 Fragen“, „Ich zeige dir zwei Bilder“). Hier redet plötzlich ein Erzähler über sie. Einheitlich: Oma spricht selbst mit „ich“. Das gilt für den ganzen Absatz ab „Hier zeigst du, was du kannst.“ |
| 1101 | `Bestanden ist sie ab 80 % richtig.` | `Du bestehst sie, wenn du 8 von 10 Fragen richtig hast.` | Prozent klingt nach Schule. So versteht es jeder. |
| 1889 | `Ja, genau der Zunderschwamm, den du im Spiel an alten Buchen findest.` | `Ja, genau der Zunderschwamm, den du bei uns im Wald an alten Buchen findest.` | Oma erzählt. Eine Oma sagt nicht „im Spiel“, das reißt aus der Geschichte. Außerdem prüfen, ob der Zunderschwamm in der Start-Naturkunde schon vorkommt, sonst kündigt der Satz etwas an, das der Spieler nicht findet. |
| 1906 | `Wenn du im Spiel einen Zunderschwamm an einer Buche findest, dann denk an Ötzi.` | `Wenn du mal einen Zunderschwamm an einer Buche findest, dann denk an Ötzi.` | Wie oben. |
| 2097 | `So wie du es in diesem Spiel tust.` | `So wie du es bei mir tust.` | Wie oben: Oma redet vom Haus im Wald, nicht vom Spiel. |
| 1487 | `Ein Sammler verrät: Wer es einmal selbst gemacht hat, schmeckt den Wald darin.` | `Mein Vater hat immer gesagt: Wer es einmal selbst gemacht hat, schmeckt den Wald darin.` (oder den Satz weglassen) | Deine Oma erzählt diese Geschichte. Wer ist „ein Sammler“? Wirkt wie aus einem Ratgeber abgeschrieben. Persönlich klingt es echt. |
| 1489 | `Ein Sammler verrät noch einen Trick:` | `Und noch ein Trick von mir:` | Wie oben. |
| 1136 | `Wir bauen es mit deinem Namen ins Spiel ein.` | `Wenn es stimmt, kommt es ins Spiel. Deinen Namen nennen wir nur, wenn du das möchtest.` | Widerspruch: Der Name ist freiwillig, und jede Einsendung wird erst geprüft. So klingt es wie ein Versprechen, das nicht immer gilt. |

## B. Etwas wird angekündigt, das es (noch) nicht gibt

| Zeile | Jetziger Text (Suchtext) | Vorschlag | Grund |
|---|---|---|---|
| 2259 | `Unter dem <b>morschen Ast</b> wohnen die Tiere des Waldbodens. Leg ihn danach immer vorsichtig zurück.` | Satz weglassen, solange `AST=0` ist (oder nur zeigen, wenn `AST` an ist). | Der morsche Ast ist ausgeschaltet. Fundbuch-Reiter „Kleintiere“. |
| 2260 | `'Wohnt unter morschem Holz'` | `'Wohnt am Waldboden'` | Wie oben. |
| 2217 | `Keine Würmer mehr. Du findest sie in leeren Verstecken und unter dem morschen Ast.` | `Keine Würmer mehr. Du findest sie in leeren Verstecken.` | Wie oben, beim Angeln. |
| 2181 | `Haltbares bringt am Markt mehr und lässt sich auch im Winter kochen.` | `Haltbares bringt am Markt mehr Taler.` | Die Küche ist ausgeschaltet (`KUECHE=0`). |
| 2242 | `Dein Fang liegt jetzt im Vorrat für die Küche oder den Markt.` | `Dein Fang liegt jetzt im Vorrat. Du kannst ihn am Markt verkaufen.` | Wie oben. |
| 2292 | `Gekocht wird im Haus im Wald unter „Küche“.` | (nur prüfen) | Der Reiter „Rezepte“ ist ohne Küche versteckt. Gut so, beim Einschalten der Küche passt der Text. |

## C. Grammatikfehler, die im Spiel wirklich auftreten

| Zeile | Jetziger Text (Suchtext) | Vorschlag | Grund |
|---|---|---|---|
| 1847 | `Richtig, das ist ein <b>${v.n}</b>! ${v.f} +${pts} Punkte` | Artikel nach Geschlecht: `das ist ${EIN[...]}`, oder einfacher `Richtig: <b>${v.n}</b>!` | Ergibt „Richtig, das ist ein Kohlmeise!“, „ein Amsel“, „ein Ringeltaube“. |
| 1848 | `Leider nicht. Das war ein <b>${v.n}</b>. ${v.f}` | `Leider nicht. Das war: <b>${v.n}</b>. ${v.f}` | Wie oben („Das war ein Amsel“). |
| 889 | `Ein <b>${v.n}</b>! ${v.f} Den lassen wir stehen.` | `${EIN[gx(it)]} <b>${v.n}</b>! …` (Geschlecht in `GSX` ergänzen) und `Den` durch `Den/Die` je nach Geschlecht ersetzen | Ergibt „Ein Nebelkappe! … Den lassen wir stehen.“ |
| 2145 | `Das Eichhörnchen bringt dir einen <b>${SP[st.gift].n}</b> für den Korb.` | `Das Eichhörnchen bringt dir etwas für den Korb: <b>${SP[st.gift].n}</b>.` | Ergibt „einen Rotkappe“, „einen Krause Glucke“, „einen Speisemorchel“. |
| 2170 | `Im nächsten Waldstück wartet bestimmt ein <b>${SURP[a].n}</b> auf dich!` | `Im nächsten Waldstück kommt bestimmt jemand vorbei: <b>${SURP[a].n}</b>!` | Ergibt „ein Weinbergschnecke“. |
| 2170 | `Du legst ${SP[f].n} aus.` | `Du legst etwas aus: ${SP[f].n}.` | Ergibt „Du legst Haselnuss aus.“ |
| 894 | `Es frisst dein Futter:` | `Das Tier frisst dein Futter:` | „Es“ passt nicht zu „der Fuchs“, „die Schnecke“. |
| 903 | `Der Igel schnüffelt: Bei <b>${T[c[0].t].n}</b> riecht es nach Pilzen.` | `Der Igel schnüffelt: Dort riecht es nach Pilzen: <b>${T[c[0].t].n}</b>.` | Ergibt „Bei Alte Buche“, „Bei Unter Fichten“, „Bei Sonnige Lichtung“. |
| 1055 | `Du hast ${p.n} noch nicht im Wald gefunden. Sobald du es findest, schreibt dir deine Oma das Wissen hier auf.` | `Diese Art hast du noch nicht im Wald gefunden. Sobald du sie findest, schreibe ich dir das Wissen hier auf.` | „Du hast Steinpilz noch nicht gefunden … sobald du es findest“ ist falsch (fehlender Artikel, falsches „es“). |
| 898, 1182 | `Roh nur wenige essen, geröstet schmecken sie nussig.` | `Roh sollte man nur wenige essen, geröstet schmecken sie nussig.` | Satz ohne Verb. |
| 1383 | `weil roh oder zu kurz gegart stark abführend wirkt` | `weil er roh oder zu kurz gegart stark abführend wirkt` | Es fehlt „er“. |
| 2682 | `Orange Bauch: <b>Bergmolch</b>.` | `Oranger Bauch: <b>Bergmolch</b>.` | Grammatik. |
| 1400 | `Sie heißt Hundsrose.` | Satz weglassen (davor steht schon „canina heißt Hunds-“) oder: `Darum heißt sie Hundsrose.` | Doppelt und abgehackt. |
| 1450 | `Sein Steinmarder-Verwandter lebt eher in Dörfern` | `Sein Verwandter, der Steinmarder, lebt eher in Dörfern` | Schiefes Wort. |

## D. Widersprüche und uneinheitliche Begriffe

| Zeile | Jetziger Text (Suchtext) | Vorschlag | Grund |
|---|---|---|---|
| 1103 | `Arten, die du noch nicht gefunden hast, kommen auch dran. Wer viel weiß, kommt so schneller voran.` | Entweder nur gefundene Arten abfragen oder ehrlich sagen: `Ich frage auch nach Arten, die du noch nicht gefunden hast. Lies ruhig vorher in der Naturkunde nach.` | Widerspruch: In der Naturkunde ist das Wissen für ungefundene Arten verschlossen („Sobald du es findest …“). Der Spieler kann die Antworten also nirgends lesen. Bitte im Code entscheiden. |
| 1044 | `Deine Oma hat dir Stufe ${wbOpenSt()} aufgeschrieben.` | `Deine Oma hat dir das Wissen bis Stufe ${wbOpenSt()} aufgeschrieben.` | Bei Stufe 3 klingt es so, als fehlten Stufe 1 und 2. |
| 1136, 2256 | `Mit jedem neuen Titel erzählt dir deine Oma ein Stück Wissen aus alter Zeit.` / `Mit jedem neuen Titel erzählt dir deine Oma ein Stück Waldwissen von früher.` | `Mit jedem neuen Ruf-Titel …` und beide Sätze gleich formulieren | „Titel“ meint hier den Ruf (Punkte), der Spieler denkt aber an die Naturkunde-Abzeichen. Zwei Fassungen desselben Satzes. |
| 1138 | `Die nächste Geschichte gibt es ab dem Titel` | `Die nächste Geschichte gibt es ab dem Ruf-Titel` | Wie oben. |
| 2123 | `Das nächste Kapitel erzählt dir deine Oma bei deinem nächsten Besuch.` | `Das nächste Kapitel erzähle ich dir im nächsten Waldstück.` | An anderer Stelle (Zeile 2111, 2138) heißt es „im nächsten Waldstück“. Einheitlich. |
| 201, 3545 | `aria-pressed="false">Fähigkeiten</button>` / `Du findest es im Fundbuch unter Fähigkeiten.` | Reiter umbenennen in `Abzeichen` (oder `Abzeichen und Hilfen`) | Unter „Fähigkeiten“ stehen Ruf-Titel, Naturkunde-Abzeichen, Gründungsmitglied, Gekauftes und Tier-Hilfen bunt gemischt. Ein Abzeichen ist keine Fähigkeit. |
| 893, 894 | `Neue Fähigkeit: ${up.t}` / `Neue Hilfe: ${up.n}.` | Ein Wort für beides, z. B. überall `Neue Hilfe` | Dasselbe Ereignis heißt einmal Fähigkeit, einmal Hilfe. |
| 1063 | `Für jede Art gibt es <b>7 Stufen</b> mit je 3 Wissen.` | `Für jede Art gibt es <b>7 Stufen</b> mit je 3 Dingen, die du lernst.` | „Wissen“ ist im Spiel auch das, womit man bezahlt („kostet 40 Wissen“). Hier ist der Inhalt gemeint. Das verwirrt. |
| 2297 | `` ${!ok&&v.need?` · ab Stufe ${v.need}`:''}${!ok&&v.hneed?` · ab Kräuterkunde ${v.hneed}`:''} `` | Entfernen oder auf die Naturkunde-Stufe umstellen | Alte Stufen („Kräuterkunde“, Pilzkunde-Stufe) gibt es nicht mehr. Der Spieler hält „ab Stufe 3“ für die Naturkunde-Stufe. |
| 473 | `Ist ein Versteck leer, zeigt der Igel, ob der nächste Pilz links oder rechts liegt.` | `Ist ein Versteck leer, zeigt der Igel, wo es in der Nähe nach Pilzen riecht.` | Der Igel sagt im Spiel nicht links oder rechts, sondern nennt die Fundstelle. |
| 1006 | `Das spricht sich herum: +${SPENDE.p} Punkte für deinen Ruf. Geht immer wieder.` | `Du hilfst, den Wald zu schützen. Danke!` (Punkte ruhig behalten, aber nicht als „Ruf kaufen“ betonen) | Ruf für Geld klingt nach Angeberei und passt nicht zum Grundsatz „nicht gierig“. „Geht immer wieder“ klingt wie ein Spieltrick. |
| 2162 | `Danke für deine Spende! Dein Ruf wächst:` | `Danke für deine Spende! Der Wald dankt es dir:` | Wie oben. |

## E. Klingt hölzern, ist aber kein Fehler

| Zeile | Jetziger Text (Suchtext) | Vorschlag | Grund |
|---|---|---|---|
| 1147 | `` ${good} essbar${bad?`, ${bad} aussortiert. `` | `` ${good} sind essbar${bad?`, ${bad} habe ich aussortiert. `` | Gesprochen klingt ein ganzer Satz wärmer als eine Liste. |
| 1713 | `Begegne erst einem der beiden Tiere im Wald.` | `Sobald du eins der beiden Tiere im Wald gesehen hast, zeige ich dir das Paar.` | „Begegne“ als Befehl ist steif. |
| 1720 | `Begegne erst ein paar Tieren im Wald, dann kann ich dir Paare zeigen.` | `Schau dich erst im Wald nach ein paar Tieren um, dann zeige ich dir Paare.` | Wie oben. |
| 2154 | `Finde erst ein paar Arten im Wald, dann kann ich dich abfragen.` | `Bring mir erst ein paar Funde aus dem Wald, dann frage ich dich.` | „abfragen“ klingt nach Schule. |
| 1059 | `Wird frei, wenn du bei deiner Oma das Stufen-Quiz ${s-1} bestanden hast und die Stufe für ${WBC[s]} Wissen öffnest.` | `Wird frei, wenn du bei deiner Oma das Quiz zu Stufe ${s-1} bestanden hast. Dann öffnest du die Stufe für ${WBC[s]} Wissen.` | „das Stufen-Quiz 1“ ist ungewohnt, zwei Sätze lesen sich leichter. |
| 2189 | `Im nächsten Waldstück (am nächsten Tag) erhitzt du es ein zweites Mal.` | `Morgen, also im nächsten Waldstück, erhitzt du es ein zweites Mal.` | Klammer stört den Lesefluss. |
| 900 | `Der Frischling wühlt Bucheckern hervor: +1, und eine kommt in deinen Vorrat.` | `Der Frischling wühlt Bucheckern hervor: +1 Punkt, und eine kommt in deinen Vorrat.` | „+1“ ohne „Punkt“ ist unklar (Punkt oder Wissen?). Gleiches im Satz daneben: `wühlt nach Wurzeln und Würmern: +1.` |
| 1008 | `kommt das Tier ins nächste Waldstück und frisst: <b>+3 Punkte</b>.` | `… und frisst: <b>+3 Freundschaftspunkte</b>.` | Es sind Freundschaftspunkte, nicht Spielpunkte. |
| 3466, 3525 | `<b>Ja, das ist nötig:</b> Mein Wissen darf` / `<b>Ja, das ist nötig:</b> Mein Hinweis darf` | `<b>Pflicht:</b> Mein Wissen darf` / `<b>Pflicht:</b> Mein Hinweis darf` | „Ja, das ist nötig“ ist ein schiefer Satz. Darunter steht schon „Freiwillig:“, das Gegenstück ist „Pflicht:“. |
| 3459, 3566 | `Gutes Wissen bauen wir in ein neues Update ein.` / `gute Verbesserungen kommen ins nächste Update.` | `Gutes Wissen kommt mit einer der nächsten Versionen ins Spiel.` | „Update“ ist ein Fachwort. |
| 6 | `<title>Wissenshof – Der Pilzkorb</title>` | `<title>Wissenshof: Der Pilzkorb</title>` | Gedankenstrich; passt dann auch zu „Teil 1: Der Pilzkorb“. |
| 1728 | `Dein Ruf wächst: <b>+${VQP} Punkte</b>` | `+${VQP} Punkte.` | Ruf und Punkte werden gemischt. Kurz und klar reicht. |

## Was gut ist (bitte so lassen)

- Die Sprüche von Oma und Opa (`SPR_OMA`, `SPR_OPA`) klingen echt und warm, besonders „Der Wald ist kein Laden“ und die Bienen von Opa.
- Opa beim Erzählen: „Setz dich zu uns. Deine Oma und ich haben dir viel zu erzählen.“ passt gut.
- Korb leer: „Schön, dass du da bist, mein Junge! Dein Korb ist gerade leer.“ passt gut.
- Hinweise zur Natur („Nur im Spiel: Im echten Wald Wildtiere bitte nicht füttern.“, Ast zurücklegen, geschützte Pflanzen stehen lassen) sind freundlich und nicht belehrend.

## Zusammenfassung: die häufigsten Probleme

1. **Titel statt Abzeichen**: In der Naturkunde wird immer noch ein „Titel“ verliehen („Du erhältst den Titel“, „Dein Titel“, „Handwerksweg“, „Noch ohne Titel“, „wirst du Kenner“). Zusätzlich heißen die Ruf-Stufen auch „Titel“. Vorschlag: In der Naturkunde und beim Verwechslungsquiz nur „Abzeichen“; beim Ruf „Ruf-Titel“.
2. **Alte Begriffe**: „Beratung“, „Beraterin“, „Hütte“, „Wissensstufe“, „Kräuterkunde“, „aufschlagen“ stehen noch an mehreren Stellen, vor allem in den Tier-Hilfen, am Markt und im Fundbuch.
3. **Wechselnde Stimme**: Mal spricht Oma selbst („Ich zeige dir …“), mal ein Erzähler über sie („fragt dich deine Oma ab“), im selben Fenster. In den Geschichten sagt Oma „im Spiel“. Vorschlag: In Sprechblasen und Quiz-Fenstern spricht Oma immer selbst mit „ich“, in Hinweisen darunter heißt es „deine Oma“.
4. **Artikel aus eingesetzten Namen**: Wo ein Name automatisch eingesetzt wird, entstehen Fehler („ein Kohlmeise“, „einen Rotkappe“, „Bei Alte Buche“, „Ein Nebelkappe“). Am einfachsten: den Namen hinter einen Doppelpunkt setzen, dann braucht es keinen Artikel.
5. **Ankündigungen ohne Inhalt**: Morscher Ast und Küche werden noch erwähnt, obwohl sie ausgeschaltet sind.
6. **Schul- und Spieledeutsch**: Prozent, „abfragen“, „Begegne erst …“, „Update“, „Ja, das ist nötig“. Kurze, gesprochene Sätze wirken wärmer.
7. **Ein Wort für zwei Dinge**: „Wissen“ ist Inhalt und Bezahlung zugleich, „Fähigkeit“ und „Hilfe“ meinen dasselbe, unter „Fähigkeiten“ stehen auch Abzeichen.
