# Heilkunde Zusatz A: 14 Kräuter und Früchte (25.12.2026)
**Fertig, noch nicht im Spiel:** `zusatz_a.py` (Texte, Merksätze, Fragen), `muster/anwendungen/*.json` (Durchspielen), alle 14 im Browser ohne Fehler geöffnet.
Gundermann, Giersch, Vogelmiere, Knoblauchsrauke, Sauerampfer, Scharbockskraut, Heidelbeere, Himbeerblatt, Hagebutte, Weißdorn, Mädesüß, Hirtentäschel, Lungenkraut, Schlüsselblume.

**Bilder:** 35 neue `hka_*`, Prompt `quellen/prompts/Serie341_Prompt.txt`. Bestellt am 25.12. nach Heikos Ja: `batch_6b2e3fe842d08190bac89d0afc39ff81`, Ablage `/mnt/project-files/heilkunde/bilder/Serie341/`. 27 geprüft und in `img/motive/`. Verworfen (nachbestellt als Serie342, `batch_6b2e42e047e8819085aa606a825c40f3`; 7 davon im Spielordner, beim Suppenbild das Blatt weggeschnitten). Für die nächste Sammelbestellung: hka_ampfer_bereit (Blätter ohne die zwei Zipfel); bis dahin steht dort `sauerampfer`: hka_rauke_quetschen, hka_ampfer_bereit, hka_ampfer_suppe (Blattform falsch), hka_gunder_tasse (Blätter falsch), hka_primel_bereit, hka_primel_seihen, hka_primel_tasse (keine Schlüsselblume), hka_himbeer_tasse (andere Tasse). Hagebutte braucht keine neuen. Danach jedes Bild ansehen (nur die richtige Pflanze).

**Einbauen:** wie `zusatz.py`; `LERNEN` hat dieselbe Form. Die Naturkunde verweist schon hierher.

**Offen / unsicher:** Lungenkraut: Angabe "beim Echten keine Leberstoffe gefunden" stammt aus einer Zusammenfassung (therapeutika.ch), die Originalstudie war nicht abrufbar. Giersch, Vogelmiere, Knoblauchsrauke: nur überliefertes Wissen, keine belegte Wirkung. Teemengen bei Hirtentäschel, Lungenkraut, Hagebutte, Weißdorn sind übliche Hausmittel-Mengen, nicht aus einer Monographie.

**Quellen:**
- EU-Arzneibehörde: Heidelbeere https://www.ema.europa.eu/de/documents/herbal-summary/dried-bilberry-fruit-summary-public_de.pdf · Himbeerblatt https://www.ema.europa.eu/de/medicines/herbal/rubi-idaei-folium und https://ema.europa.eu/documents/herbal-monograph/final-community-herbal-monograph-rubus-idaeus-l-folium_en.pdf · Weißdorn https://ema.europa.eu/de/documents/herbal-summary/hawthorn-leaf-and-flower-summary-public_de.pdf · Schlüsselblume https://ema.europa.eu/de/documents/herbal-summary/primula-flower-summary-public_de.pdf
- altmeyers.org: Heidelbeere https://www.altmeyers.org/de/naturheilkunde/myrtilli-fructus-22852 · Mädesüß https://www.altmeyers.org/de/naturheilkunde/spiraeae-ulmariae-flos-23468 · Hirtentäschel https://www.altmeyers.org/de/naturheilkunde/bursae-pastoris-herba-23028 · Gundermann https://www.altmeyers.org/de/naturheilkunde/glechomae-herba-157819 · Giersch https://www.altmeyers.org/de/naturheilkunde/giersch-161006
- Pfarrer Künzle, "Chrut und Uchrut": https://projekt-gutenberg.org/authors/johann-kuenzle/books/chrut-und-uchrut/chapter/4 (und /5, /6)
- Hildegard, Physica (deutsch): https://www.imagomundi.biz/wp-content/uploads/2022/02/PNHG71-Naturkunde-Hildegard_von_Bingen.pdf
- Knoblauchsrauke https://utopia.de/ratgeber/knoblauchsrauke-anwendung-und-wirkung-des-krauts · Sauerampfer https://www.ptaheute.de/serien/heimische-heilpflanzen/sauerampfer-salatgewuerz-und-erkaeltungsmittel · Scharbockskraut https://www.apotheken.de/alternativmedizin/heilpflanzen/12639-scharbockskraut · Lungenkraut https://therapeutika.ch/Pulmonaria+officinalis · Hagebutte https://www.doccheck.com/de/detail/articles/14294-arthrose-heilsame-hagebutte
- Erkennen und Sammeln: `quellen/wissen/<art>.md`

## Nachtrag: Wacholderbeere (25.12.2026, nach Heikos Ja)
**Fertig geschrieben, noch nicht im Spiel:** `zusatz_a2.py` (Text, Merksätze, Fragen), `muster/anwendungen/wacholderbeere.json` (Durchspielen). Die 14 anderen sind schon eingebaut, nur dieser Eintrag ist neu.
**Bilder sind da** (Serie354, `batch_6b2e9790beec8190b47c62ef778f7483`, alle 4 geprüft, in `img/motive/`; auch hka_ampfer_bereit, jetzt in `sauerampfer.json`). Früher fehlten (für die nächste Sammelbestellung, niedrige Qualität, noch nicht bestellt; vorhanden sind `z_wacholder`, `hk_teekanne_zu`):
- hka_wacholder_bereit: Holzbrett mit kleiner Schale dunkler Wacholderbeeren, grauem Steinmörser, weißer Porzellan-Teekanne mit Deckel, kleinem Metallsieb, weißer Tasse, Teelöffel und Kupferkessel
- hka_wacholder_moersern: grauer Steinmörser mit Stößel, darin blauschwarze Wacholderbeeren, angedrückt und aufgebrochen, ganze Beeren noch erkennbar
- hka_wacholder_seihen: weiße Porzellan-Teekanne gießt durch ein kleines Metallsieb mit angedrückten dunklen Wacholderbeeren blass gelblichen Tee in eine weiße Tasse
**Quellen:** https://lfl.bayern.de/mam/cms04/wissenstransfer/dateien/w41_wacholder-ein_arzneilich_interessanter_baum.pdf (Verdauung, Kneipp) · https://www.altmeyers.org/de/naturheilkunde/juniperi-fructus-22368 (Tee, Dauer, wer ihn weglässt) · https://www.ptaheute.de/serien/heimische-heilpflanzen/wacholder-mehr-als-ein-gewuerz (Menge, Nieren) · https://www.helsana.ch/de/blog/ernaehrung/heilende-ernaehrung/wacholder.html (Beerenkur) · Hildegard nach `quellen/wissen/wacholderbeere.md`.
**Unsicher:** Ob Wacholder gesunden Nieren wirklich schadet, ist umstritten; die Vorsicht bei kranken Nieren bleibt.
