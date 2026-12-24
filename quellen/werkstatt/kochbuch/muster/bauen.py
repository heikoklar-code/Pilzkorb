#!/usr/bin/env python3
"""Baut das Muster "Forelle blau" als eine einzige HTML-Datei (Bilder und Schrift eingebettet).
Aufruf im Hauptordner: python3 quellen/werkstatt/kochbuch/muster/bauen.py ZIEL.html
Fehlende Bilder erscheinen als "Bild folgt"; nach neuen Bildern einfach noch einmal bauen."""
import base64, json, os, sys

HIER = os.path.dirname(os.path.abspath(__file__))
ORDNER = [os.path.join(HIER, '..', 'motive'), 'img/motive']
BILDER = {
    'fertig': 'forelle_blau', 'bereit': 'k5_forelleblau_bereit', 'innen': 'k5_forelleblau_innen',
    'sud': 'k5_forelleblau_sud2', 'rein': 'k5_forelleblau_hineinlegen', 'ziehen': 'k5_forelleblau_ziehenlassen',
    'sprudeln': 'k5_forelleblau_sprudeln', 'flosse': 'k5_forelleblau_flosse', 'raus': 'k5_forelleblau_ziehen',
    'aus1': 'h_ausnehmen_schnitt', 'aus2': 'h_ausnehmen_innereien', 'aus3': 'h_ausnehmen_niere',
}

def daten(pfad, art):
    with open(pfad, 'rb') as f:
        return f'data:{art};base64,' + base64.b64encode(f.read()).decode()

bilder = {}
for kurz, name in BILDER.items():
    for o in ORDNER:
        p = os.path.join(o, name + '.webp')
        if os.path.exists(p):
            bilder[kurz] = daten(p, 'image/webp')
            break

html = open(os.path.join(HIER, 'vorlage.html'), encoding='utf-8').read()
html = html.replace('/*BILDER*/{}', json.dumps(bilder))
html = html.replace('/*SCHRIFT*/', daten('fonts/grandstander-latin.woff2', 'font/woff2'))
open(sys.argv[1], 'w', encoding='utf-8').write(html)
print('fehlende Bilder:', [BILDER[k] for k in BILDER if k not in bilder])
