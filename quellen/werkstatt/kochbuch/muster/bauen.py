#!/usr/bin/env python3
"""Baut die Probierseite eines Gerichts als eine einzige HTML-Datei (Bilder und Schrift eingebettet).
Aufruf im Hauptordner: python3 quellen/werkstatt/kochbuch/muster/bauen.py forelleblau ZIEL.html
Die Inhalte je Gericht stehen in gerichte/SCHLUESSEL.json (Vorbild: forelleblau.json).
Fehlende Bilder erscheinen als "Bild folgt"; nach neuen Bildern einfach noch einmal bauen."""
import base64, json, os, sys

HIER = os.path.dirname(os.path.abspath(__file__))
ORDNER = [os.path.join(HIER, '..', 'motive'), 'img/motive']


def daten(pfad, art):
    with open(pfad, 'rb') as f:
        return f'data:{art};base64,' + base64.b64encode(f.read()).decode()


schluessel, ziel = sys.argv[1], sys.argv[2]
with open(os.path.join(HIER, 'gerichte', schluessel + '.json'), encoding='utf-8') as f:
    gericht = json.load(f)
bilder, fehlen = {}, []
for kurz, name in gericht.pop('bilder').items():
    for o in ORDNER:
        p = os.path.join(o, name + '.webp')
        if os.path.exists(p):
            bilder[kurz] = daten(p, 'image/webp')
            break
    else:
        fehlen.append(name)

with open(os.path.join(HIER, 'vorlage.html'), encoding='utf-8') as f:
    html = f.read()
html = html.replace('/*NAME*/', gericht['name'])
html = html.replace('/*DATEN*/{}', json.dumps(gericht, ensure_ascii=False).replace('</', '<\\/'))
html = html.replace('/*BILDER*/{}', json.dumps(bilder))
html = html.replace('/*SCHRIFT*/', daten('fonts/grandstander-latin.woff2', 'font/woff2'))
with open(ziel, 'w', encoding='utf-8') as f:
    f.write(html)
print('fehlende Bilder:', len(fehlen))
