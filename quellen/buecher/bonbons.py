# -*- coding: utf-8 -*-
"""Heilkunde Stufe 7 (liest quellen/werkstatt/heilkunde/stufe7.py, lernen7.py und die Durchspiel-Daten in anwendungen/)."""
import importlib.util, json, os
HIER = os.path.dirname(os.path.abspath(__file__))
def _laden(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(HIER, '..', 'werkstatt', 'heilkunde', n + '.py'))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_S, _L = _laden('stufe7'), _laden('lernen7')
NAME = _S.NAME
# Am Anfang der Stufe: Einleitung und Grundtechnik
EINLEITUNG = _S.EINLEITUNG + [f'<b>{a}:</b> {b}' for a, b in _S.TECHNIK]
# Zutaten, die man selbst sammelt: {Rezept: (Fund, Menge, Zutat, die dadurch wegfällt)}
_SAMMELN = {'wegbonbon': ('spitzwegerich', 2, 'Spitzwegerichblätter'), 'fichtenbonbon': ('fspitz', 2, 'junge Fichtenspitzen'),
            'holubonbon': ('hblute', 2, 'Holunderblüten'), 'hagebonbon': ('hage', 2, 'getrocknete Hagebuttenschalen')}
STUFE = []
for x in _S.STUFE:
    k = x['k']
    mu = json.load(open(os.path.join(HIER, 'anwendungen', k + '.json'), encoding='utf-8'))
    merk, fragen = _L.LERNEN[k]
    w = _SAMMELN.get(k)
    STUFE.append({'k': k, 'n': x['n'], 'img': x['img'], 'bilder': [mu['bilder']['bereit'], mu['schritte'][0]['b'][0], x['img']],
                  'w': {w[0]: w[1]} if w else {}, 'z': [z for z in mu['zutaten'] if not w or z != w[2]],
                  's': [s['t'] for s in mu['schritte']], 'f': mu['falsch'], 'o': x['o'], 't': x['t'],
                  'merk': merk, 'fragen': [list(f) for f in fragen]})
