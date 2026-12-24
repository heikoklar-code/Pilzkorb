#!/usr/bin/env python3
"""Baut die Probierseite aller Handgriff-Karten als eine HTML-Datei (Bilder und Schrift eingebettet).
Aufruf im Hauptordner: python3 quellen/werkstatt/kochbuch/handgriffe/bauen.py ZIEL.html
Je Karte eine Datei NR_schluessel.json. Fehlende Bilder erscheinen als "Bild folgt"."""
import base64, glob, json, os, sys

HIER = os.path.dirname(os.path.abspath(__file__))
ORDNER = [os.path.join(HIER, '..', 'motive'), 'img/motive']


def daten(pfad, art):
    with open(pfad, 'rb') as f:
        return f'data:{art};base64,' + base64.b64encode(f.read()).decode()


karten, bilder, fehlen = [], {}, []
for pfad in sorted(glob.glob(os.path.join(HIER, '*.json'))):
    with open(pfad, encoding='utf-8') as f:
        karten.append(json.load(f))
    for b in karten[-1]['bilder']:
        name = b['bild']
        for o in ORDNER:
            p = os.path.join(o, name + '.webp')
            if os.path.exists(p):
                bilder[name] = daten(p, 'image/webp')
                break
        else:
            fehlen.append(name)

with open(os.path.join(HIER, 'vorlage.html'), encoding='utf-8') as f:
    html = f.read()
html = html.replace('/*KARTEN*/[]', json.dumps(karten, ensure_ascii=False).replace('</', '<\\/'))
html = html.replace('/*BILDER*/{}', json.dumps(bilder))
html = html.replace('/*SCHRIFT*/', daten('fonts/grandstander-latin.woff2', 'font/woff2'))
with open(sys.argv[1], 'w', encoding='utf-8') as f:
    f.write(html)
print(len(karten), 'Karten, fehlende Bilder:', len(fehlen), ' '.join(fehlen))
