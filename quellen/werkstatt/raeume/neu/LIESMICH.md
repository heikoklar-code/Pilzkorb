# Neue Raumbilder mit eingemalter Oma (Serie 425), Einbau von Heiko verlangt am 29.12.2026

Stube, Küche, Kräuterapotheke: Vorschlag A. Oma (und in der Stube Opa) sind ins Bild gemalt.

Einbau:
1. Alle `*.webp` hier nach `img/raeume/` kopieren (ersetzt stube, 5 Jahreszeiten, kueche, kraeuter).
2. In `index.html` den Block von `const rBild=` bis vor `const RAUM_TABS=` an `RAUM.js` angleichen:
   in `bild` fallen oma_sitzend, opa_schnitzt, oma_kraeuter, buch_kochbuch, buch_heilkunde weg (henkelkorb bleibt),
   dazu neue Klickflächen und rote Punkte für Quiz, Naturkunde, Opa, Kochbuch, Heilkunde-Buch.
   Nicht blind überschreiben, falls sich der Block seitdem geändert hat (Stand: wissenshof vom 29.12.).
3. Die Bilder sind gleich benannt wie die alten: prüfen, ob Handys/sw.js sie neu laden.
4. Im Spiel bei 844x390 und 760x340 ansehen (Klickflächen hier nur im Nachbau geprüft, nicht im Spiel).
