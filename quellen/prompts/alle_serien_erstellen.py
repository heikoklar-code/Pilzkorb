"""Erstellt aus allen Dateien SerieNN_Prompt.txt die Bilder ueber die OpenAI-Schnittstelle.

Dieses Skript in denselben Ordner legen wie die Prompt-Dateien.
Vier Wege: sofort erstellen, Sammelauftrag (halber Preis, bis 24 Stunden),
Sammelauftraege abholen, Vergleichstest in niedriger Qualitaet.
Fertige Bilder werden uebersprungen.
"""
import base64
import io
import json
import os
import re
import sys
import time
import zipfile
from pathlib import Path

from openai import OpenAI
from PIL import Image

# ---------------- Einstellungen ----------------
MODELL = "gpt-image-2.6-sunburst"
BILDGROESSE = "1024x1024"
REFERENZ_BILD_NAME = "stil_referenz.png"   # wird genutzt, falls vorhanden
VERSUCHE = 4                               # Versuche pro Bild

BASIS_STIL = """
Fotorealistisches, hochwertiges Motiv für ein Handyspiel.
Natürliche Farben, weiches neutrales Tageslicht, klare erkennbare Formen.
Ein Motiv, vollständig freigestellt auf transparentem Hintergrund (PNG).
Das Motiv ist mittig, ganz zu sehen und füllt den Bildbereich gut aus.
Keine Schrift, kein Rahmen, kein Logo, kein Landschaftshintergrund,
kein Schatten auf dem Boden, nichts, was nicht in der Beschreibung steht.
Quadratisches Bild, saubere Konturen, realistische Details.
"""

ORDNER = Path(__file__).resolve().parent
ZIEL = ORDNER / "Alle_Serien_Bilder"
FEHLERDATEI = ZIEL / "fehler.txt"
STATUSDATEI = ZIEL / "sammel_status.json"
QUALITAETEN = {"1": "low", "2": "medium", "3": "high"}
# grobe Preise in Cent je Bild beim sofortigen Erstellen (medium selbst gemessen)
CENT = {"low": 2.5, "medium": 4.5, "high": 5.4}
ZEILE = re.compile(r"^\s*\d+[.)]\s+([\w\-]+\.png)\s*:\s*(.+?)\s*$", re.IGNORECASE)


def prompts_finden():
    gefunden = {}
    for datei in ORDNER.glob("Serie*_Prompt.txt"):
        treffer = re.match(r"Serie(\d+)_Prompt\.txt$", datei.name)
        if treffer:
            gefunden[int(treffer.group(1))] = datei
    return gefunden


def prompt_lesen(datei):
    text = datei.read_text(encoding="utf-8-sig")
    thema = ""
    treffer = re.search(r"Thema dieser Serie:\s*(.+)", text)
    if treffer:
        thema = treffer.group(1).strip()
    motive = [(m.group(1), m.group(2)) for m in map(ZEILE.match, text.splitlines()) if m]
    return thema, motive


def auswahl_lesen(eingabe, vorhanden):
    """'41' oder '41-45' oder '41,44,47' oder 'alle'."""
    eingabe = eingabe.strip().lower()
    if eingabe == "alle":
        return sorted(vorhanden)
    nummern = set()
    for teil in eingabe.split(","):
        teil = teil.strip()
        if "-" in teil:
            von, bis = teil.split("-", 1)
            nummern.update(range(int(von), int(bis) + 1))
        elif teil:
            nummern.add(int(teil))
    return sorted(n for n in nummern if n in vorhanden)


def ist_transparent(pfad):
    with Image.open(pfad) as bild:
        if bild.mode == "P":
            bild = bild.convert("RGBA")
        if bild.mode not in ("RGBA", "LA"):
            return False
        return bild.getchannel("A").getextrema()[0] < 255


def merken(meldung):
    print("  " + meldung)
    with FEHLERDATEI.open("a", encoding="utf-8") as datei:
        datei.write(time.strftime("%d.%m.%Y %H:%M ") + meldung + "\n")


def prompt_bauen(thema, beschreibung):
    return (f"Erstelle genau dieses Motiv:\n\n{beschreibung}\n\n"
            f"Zusammenhang der Bildserie: {thema}\n\nStilvorgaben:\n{BASIS_STIL}")


def bild_holen(client, prompt, qualitaet):
    referenz = ORDNER / REFERENZ_BILD_NAME
    werte = dict(model=MODELL, size=BILDGROESSE, quality=qualitaet, background="transparent")
    if referenz.exists():
        with referenz.open("rb") as vorlage:
            antwort = client.images.edit(
                image=vorlage,
                prompt="Erstelle das Motiv im gleichen visuellen Stil wie das Referenzbild "
                       "(Freistellung, Licht, Detailgrad). Das Motiv selbst richtet sich nur "
                       "nach dieser Beschreibung:\n\n" + prompt,
                **werte,
            )
    else:
        antwort = client.images.generate(prompt=prompt, **werte)
    return base64.b64decode(antwort.data[0].b64_json)


def abbruchgrund(fehler):
    """Fehler, bei denen Weitermachen keinen Sinn hat (Guthaben, Schlüssel, Modell)."""
    text = str(fehler).lower()
    if getattr(fehler, "status_code", None) in (401, 403, 404):
        return True
    return any(w in text for w in ("insufficient_quota", "billing_hard_limit", "billing hard limit"))


def vorhanden_ist(pfad):
    return pfad.exists() and pfad.stat().st_size > 0


def status_lesen():
    if STATUSDATEI.exists():
        return json.loads(STATUSDATEI.read_text(encoding="utf-8"))
    return {}


def status_schreiben(status):
    ZIEL.mkdir(exist_ok=True)
    halb = STATUSDATEI.with_suffix(".tmp")
    halb.write_text(json.dumps(status, indent=1, ensure_ascii=False), encoding="utf-8")
    halb.replace(STATUSDATEI)


def speichern(pfad, daten, nummer):
    pfad.parent.mkdir(parents=True, exist_ok=True)
    halb = pfad.with_name(pfad.name + ".tmp")
    halb.write_bytes(daten)
    halb.replace(pfad)
    if not ist_transparent(pfad):
        merken(f"Serie {nummer} {pfad.name}: Hintergrund nicht durchsichtig")


def zip_packen(basis, nummer, namen):
    """ZIP nur, wenn die Serie vollständig ist."""
    ordner = basis / f"Serie{nummer:02d}"
    if namen and all(vorhanden_ist(ordner / n) for n in namen):
        with zipfile.ZipFile(basis / f"Serie{nummer:02d}_Pilzkorb.zip", "w",
                             zipfile.ZIP_STORED) as archiv:
            for name in namen:
                archiv.write(ordner / name, arcname=name)


def qualitaet_fragen():
    wahl = input("Qualität?  1 = niedrig, 2 = mittel (wie bisher), 3 = hoch: ").strip()
    if wahl not in QUALITAETEN:
        sys.exit("Die Eingabe habe ich nicht verstanden.")
    return QUALITAETEN[wahl]


def plan_machen(vorhanden, basis):
    eingabe = input("Welche Serien? (z. B. 44  oder  41-43  oder  41,44,47  oder  alle): ")
    try:
        auswahl = auswahl_lesen(eingabe, vorhanden)
    except ValueError:
        sys.exit("Die Eingabe habe ich nicht verstanden.")
    laufend = status_lesen()
    plan = []
    for nummer in auswahl:
        if str(nummer) in laufend:
            print(f"Serie {nummer} steckt schon in einem Sammelauftrag, ich lasse sie aus.")
            continue
        thema, motive = prompt_lesen(vorhanden[nummer])
        if len(motive) != 12:
            print(f"Achtung: Serie {nummer} enthält {len(motive)} statt 12 Motive.")
        offen = [(n, b) for n, b in motive
                 if not vorhanden_ist(basis / f"Serie{nummer:02d}" / n)]
        if offen:
            plan.append((nummer, thema, motive, offen))
    anzahl = sum(len(p[3]) for p in plan)
    if not anzahl:
        sys.exit("Nichts zu tun: Alle gewählten Bilder gibt es schon.")
    return plan, anzahl


def bestaetigen(anzahl, qualitaet, faktor):
    euro = anzahl * CENT[qualitaet] * faktor / 100
    print(f"\n{anzahl} neue Bilder, grob geschätzt {euro:.2f} Euro.")
    if input("Starten? (j/n): ").strip().lower() != "j":
        sys.exit("Abgebrochen. Es wurde nichts erstellt.")


def sofort(client, plan, anzahl, qualitaet, basis):
    fertig = fehler = in_folge = 0
    for nummer, thema, motive, offen in plan:
        for dateiname, beschreibung in offen:
            print(f"[{fertig + fehler + 1}/{anzahl}] Serie {nummer}: {dateiname} ...")
            for versuch in range(1, VERSUCHE + 1):
                try:
                    daten = bild_holen(client, prompt_bauen(thema, beschreibung), qualitaet)
                    speichern(basis / f"Serie{nummer:02d}" / dateiname, daten, nummer)
                    fertig += 1
                    in_folge = 0
                    break
                except Exception as e:
                    if abbruchgrund(e):
                        merken(f"Abbruch bei Serie {nummer} {dateiname}: {e}")
                        sys.exit("Gestoppt: Bitte Guthaben, Schlüssel und Modellname prüfen.")
                    abgelehnt = getattr(e, "status_code", None) == 400
                    if versuch < VERSUCHE and not abgelehnt:
                        warten = 20 * versuch
                        print(f"  Problem, neuer Versuch in {warten} Sekunden: {e}")
                        time.sleep(warten)
                        continue
                    merken(f"Serie {nummer} {dateiname}: {e}")
                    fehler += 1
                    in_folge += 1
                    break
            if in_folge >= 5:
                sys.exit("Gestoppt: 5 Fehler hintereinander. Siehe fehler.txt.")
        zip_packen(basis, nummer, [n for n, _ in motive])
    print(f"\nFertig. Neu erstellt: {fertig}. Fehlgeschlagen: {fehler}.")
    print(f"Die Bilder liegen in: {basis}")


def abgeben(client, plan, qualitaet):
    """Ein Sammelauftrag je Serie."""
    if (ORDNER / REFERENZ_BILD_NAME).exists():
        print("Hinweis: Das Referenzbild wird bei Sammelaufträgen nicht benutzt.")
    for nummer, thema, motive, offen in plan:
        zeilen = [json.dumps({
            "custom_id": dateiname,
            "method": "POST",
            "url": "/v1/images/generations",
            "body": {"model": MODELL, "prompt": prompt_bauen(thema, beschreibung),
                     "size": BILDGROESSE, "quality": qualitaet,
                     "background": "transparent", "output_format": "png", "n": 1},
        }, ensure_ascii=False) for dateiname, beschreibung in offen]
        datei = io.BytesIO(("\n".join(zeilen) + "\n").encode("utf-8"))
        try:
            hoch = client.files.create(file=(f"Serie{nummer:02d}.jsonl", datei), purpose="batch")
            auftrag = client.batches.create(input_file_id=hoch.id,
                                            endpoint="/v1/images/generations",
                                            completion_window="24h")
        except Exception as e:
            merken(f"Serie {nummer} nicht abgegeben: {e}")
            sys.exit("Gestoppt. Schon abgegebene Serien bleiben erhalten.")
        status = status_lesen()
        status[str(nummer)] = {"auftrag": auftrag.id, "namen": [n for n, _ in motive]}
        status_schreiben(status)
        print(f"Serie {nummer} abgegeben ({len(offen)} Bilder).")
    print("\nSpäter das Skript neu starten und 3 wählen, um die Bilder abzuholen.")


def ergebnisse_speichern(client, datei_id, nummer):
    gespeichert = 0
    for zeile in client.files.content(datei_id).content.decode("utf-8").splitlines():
        if not zeile.strip():
            continue
        eintrag = json.loads(zeile)
        name = Path(eintrag["custom_id"]).name
        antwort = eintrag.get("response") or {}
        if antwort.get("status_code") != 200:
            merken(f"Serie {nummer} {name}: {eintrag.get('error') or antwort.get('body')}")
            continue
        daten = base64.b64decode(antwort["body"]["data"][0]["b64_json"])
        speichern(ZIEL / f"Serie{nummer:02d}" / name, daten, nummer)
        gespeichert += 1
    return gespeichert


def abholen(client):
    status = status_lesen()
    if not status:
        sys.exit("Es gibt keine offenen Sammelaufträge.")
    for schluessel in sorted(status, key=int):
        nummer, eintrag = int(schluessel), status[schluessel]
        auftrag = client.batches.retrieve(eintrag["auftrag"])
        if auftrag.status not in ("completed", "failed", "expired", "cancelled"):
            print(f"Serie {nummer}: noch in Arbeit ({auftrag.status}).")
            continue
        anzahl = 0
        for datei_id in (auftrag.output_file_id, auftrag.error_file_id):
            if datei_id:
                anzahl += ergebnisse_speichern(client, datei_id, nummer)
        if auftrag.status != "completed":
            merken(f"Serie {nummer}: Auftrag {auftrag.status}: {getattr(auftrag, 'errors', None)}")
        zip_packen(ZIEL, nummer, eintrag["namen"])
        fehlt = sum(not vorhanden_ist(ZIEL / f"Serie{nummer:02d}" / n) for n in eintrag["namen"])
        print(f"Serie {nummer}: {anzahl} Bilder abgeholt, {fehlt} fehlen.")
        if fehlt:
            print("  Fehlende Bilder kannst du neu abgeben. Grund steht in fehler.txt.")
        del status[schluessel]
        status_schreiben(status)


def main():
    if not os.getenv("OPENAI_API_KEY"):
        sys.exit("OPENAI_API_KEY wurde nicht gefunden. Bitte zuerst den Schlüssel setzen.")
    vorhanden = prompts_finden()
    if not vorhanden:
        sys.exit(f"Keine Dateien 'SerieNN_Prompt.txt' gefunden in: {ORDNER}")
    ZIEL.mkdir(exist_ok=True)
    client = OpenAI(timeout=300, max_retries=0)

    print(f"Gefunden: Serie {min(vorhanden)} bis {max(vorhanden)} ({len(vorhanden)} Dateien)\n")
    print("1 = sofort erstellen")
    print("2 = Sammelauftrag abgeben (halber Preis, dauert bis zu 24 Stunden)")
    print("3 = Sammelaufträge abholen")
    print("4 = Vergleichstest in niedriger Qualität (eigener Ordner)")
    wahl = input("Deine Wahl: ").strip()

    if wahl == "1":
        qualitaet = qualitaet_fragen()
        plan, anzahl = plan_machen(vorhanden, ZIEL)
        bestaetigen(anzahl, qualitaet, 1)
        sofort(client, plan, anzahl, qualitaet, ZIEL)
    elif wahl == "2":
        qualitaet = qualitaet_fragen()
        plan, anzahl = plan_machen(vorhanden, ZIEL)
        bestaetigen(anzahl, qualitaet, 0.5)
        abgeben(client, plan, qualitaet)
    elif wahl == "3":
        abholen(client)
    elif wahl == "4":
        basis = ZIEL / "Vergleich_niedrig"
        basis.mkdir(exist_ok=True)
        plan, anzahl = plan_machen(vorhanden, basis)
        bestaetigen(anzahl, "low", 1)
        sofort(client, plan, anzahl, "low", basis)
    else:
        sys.exit("Die Eingabe habe ich nicht verstanden.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nAbgebrochen. Beim nächsten Start geht es dort weiter.")
