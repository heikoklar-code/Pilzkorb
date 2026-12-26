# Opas Bienenstand, Paket A und B (Stand 26.12.2026, noch nicht im Spiel)

Freigegeben von Heiko am 26.12.: Bienenstand öffnet mit dem eigenen Garten, kein Volk stirbt, Paket A fertig machen,
Bilder bestellen, wo die vorhandenen nicht ganz passen.

Inhalt: Stufe 1 bis 3 (12 Lektionen mit Frage, +2 Wissen), Bienenjahr (ein Satz je Monat), Schild „Bienen“ auf dem Hof.

Einbau: erst die Bilder der Serie380 als WebP ablegen (7 mal `img/motive/im_*.webp`, 360x360 durchsichtig;
`ws_bienenstand.png` als `img/raeume/bienenstand.webp`), dann
`python3 -I quellen/werkstatt/imkern/einbauen.py`. Durchgespielt bei 760x340 und 844x390 mit Platzhalterbildern.

Obstwiese: Der Knopf „Bienen holen“ (st.obst.bienen) bleibt vorerst, denn ein eigenes Volk kommt erst mit Paket B.

Fakten geprüft an: lwg.bayern.de (volkskontrolle-fluglochbeobachtung, volkskontrolle-durchsicht, ist_das_volk_weiselrichtig,
das_bienenjahr_arbeiten_an_den_bienen, spaetsommerpflege, blütentrachten_im_jahreslauf), stadtbienen.org/wissen/imkerwissen/standorte.

## Paket B (26.12., von Heiko mit „a“ freigegeben)
Stufe 4 bis 7 (16 Lektionen), eigenes Volk nach Stufe 3 (ein Knopf), je Monat eine Arbeit mit Frage, Honig im Juni und Juli
(`st.frisch.honig`, am Marktstand 6 Taler, +3 Punkte in Gerichten mit Honig), Wachs (`st.frisch.wachs`, +3 in Salben),
setzt `st.obst.bienen`. Ein Volk stirbt nie. Zwei Jahre durchgespielt.
Noch offen: 3 Bilder (im_milbenbrett, im_vespa, im_zeidler), erst nach Heikos Ja bestellen. Ohne sie fehlt dort nur das Bild.

## Teil C und D (26.12.2026)
Einbau wie bisher: `python3 -I quellen/werkstatt/imkern/einbauen.py` (baut A bis D auf einmal ein, die Werkbank muss schon drin sein).

- `imkern_c.js`: 15 Handgriffe (Zuschauen, Reihenfolge antippen, Merkfrage; frei nach der jeweiligen Stufe, je +5 Punkte), Schwarm beim Gärtner (Mai/Juni, nach dem Handgriff „Schwarm einschlagen“; Handschlag + 2 Saatgut), Honig gegen Butter bei der Bäuerin (Handschlag).
- `bienenplaene.js`: 7 Baupläne in der Werkbank-Gruppe „Für die Bienen“, frei je nach Bienenstufe. Wirkung: Tränke und Holzbeute je +1 Glas Honig im Juni, Sonnenschmelzer +1 Wachs je Ernte. Bienenwachs vom eigenen Volk ist Werkbank-Material.
- Bestäubung: eigenes Volk bringt bei Gurke und Kürbis +1 Ertrag (dazu +1 Obst aus Teil B). Honig am Marktstand: seit Teil B.
- Bilder: je Handgriff vorerst ein vorhandenes Motiv, die Baupläne zeigen die Zeichnung. Alles Fehlende steht in `Bilderliste.md` (nichts bestellt).
- Geprüft mit Playwright in 760x340 und 844x390: 15 Handgriffe, 7 Pläne gebaut, Ernte, Schwarm, Tausch, keine Fehler.
- Fakten: LWG Bayern (Gemülldiagnose/Schadschwellen, Wachsgewinnung, Kerzen 78–83 °C, Zandermaß 420×220, Beute 22–28 mm), Ökotest (Tränke). Strohkorb ohne Maße (keine geprüfte Quelle). Die übrigen Handgriff-Schritte sind allgemeines Imkerwissen, nicht einzeln belegt.

## Bilder Serie 380 sind da (26.12.2026)
7× `img/motive/im_*.webp` und `img/raeume/bienenstand.webp`, alle angesehen. Bei im_seitlich stand der Imker vor dem Flugloch: auf die andere Seite gespiegelt. Damit kann A bis D eingebaut werden. Offen (nicht bestellt): siehe Bilderliste.md.
