"""Zeigt je Sammelauftrag, wie viele Bilder und Verbrauchseinheiten (Tokens) er hatte.

In denselben Ordner legen wie alle_serien_erstellen.py. Liest nur, erstellt keine
Bilder. Der Schluessel kommt wie bisher aus OPENAI_API_KEY.
"""
import json
import re
import time
from pathlib import Path

from openai import OpenAI

ORDNER = Path(__file__).resolve().parent


def serie_je_datei():
    zuordnung = {}
    for datei in ORDNER.glob("Serie*_Prompt.txt"):
        nummer = re.match(r"Serie(\d+)", datei.name).group(1)
        for name in re.findall(r"([\w\-]+\.png)", datei.read_text(encoding="utf-8-sig")):
            zuordnung.setdefault(name, nummer)
    return zuordnung


def main():
    client = OpenAI()
    serien = serie_je_datei()
    zeilen = []
    for auftrag in client.batches.list(limit=100):
        if not auftrag.output_file_id:
            continue
        nummer, bilder, rein, raus, qualitaet = "?", 0, 0, 0, set()
        try:
            inhalt = client.files.content(auftrag.output_file_id).content.decode("utf-8")
        except Exception as fehler:
            print(f"{auftrag.id}: nicht mehr abrufbar ({fehler})")
            continue
        for zeile in inhalt.splitlines():
            if not zeile.strip():
                continue
            eintrag = json.loads(zeile)
            body = (eintrag.get("response") or {}).get("body") or {}
            verbrauch = body.get("usage")
            if not verbrauch:
                continue
            nummer = serien.get(eintrag.get("custom_id"), nummer)
            bilder += 1
            rein += verbrauch.get("input_tokens", 0)
            raus += verbrauch.get("output_tokens", 0)
            qualitaet.add(str(body.get("quality", "?")))
        if bilder:
            tag = time.strftime("%d.%m. %H:%M", time.localtime(auftrag.created_at))
            zeilen.append(f"Serie {nummer:>3}  {tag}  Bilder {bilder:>2}  Qualitaet {'/'.join(qualitaet):<7}"
                          f"  rein {rein:>6}  raus {raus:>7}  raus je Bild {raus // bilder:>5}")
    text = "\n".join(sorted(zeilen)) or "Keine abgeschlossenen Sammelauftraege gefunden."
    print(text)
    (ORDNER / "kosten.txt").write_text(text + "\n", encoding="utf-8")
    print("\nGespeichert in kosten.txt")


if __name__ == "__main__":
    main()
