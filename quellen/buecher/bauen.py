#!/usr/bin/env python3
"""Schreibt Kochbuch und Heilkunde als Konstante BUCH in index.html (zwischen /*BUCH-START*/ und /*BUCH-END*/).
Aufruf im Hauptordner: python3 quellen/buecher/bauen.py"""
import json, os, sys
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
from inhalt import BUECHER
pfad = os.path.join(HIER, '..', '..', 'index.html')
daten = {b: {'n': n, 'st': [{'n': s, 'r': rs} for s, rs in st]} for b, (n, st) in BUECHER.items()}
for b in daten.values():
    for s in b['st']:
        for x in s['r']:
            assert len(set(x['s'])) == len(x['s']) and not set(x['f']) & set(x['z']), x['k']
            assert os.path.exists(os.path.join(HIER, '..', '..', 'img', 'motive', x['img'] + '.webp')), x['img']
s = open(pfad, encoding='utf-8').read()
a, e = s.index('/*BUCH-START*/') + 14, s.index('/*BUCH-END*/')
s = s[:a] + 'const BUCH=' + json.dumps(daten, ensure_ascii=False, separators=(',', ':')) + ';' + s[e:]
open(pfad, 'w', encoding='utf-8').write(s)
print({b: [len(x['r']) for x in v['st']] for b, v in daten.items()})
