#!/usr/bin/env python3
"""Schreibt Kochbuch und Heilkunde als Konstante BUCH in index.html (zwischen /*BUCH-START*/ und /*BUCH-END*/).
Aufruf im Hauptordner: python3 quellen/buecher/bauen.py"""
import json, os, sys
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
from inhalt import BUECHER, HEIL_EINLEITUNG, HEIL_EINLEITUNG1
pfad = os.path.join(HIER, '..', '..', 'index.html')
daten = {b: {'n': n, 'st': [{'n': s, 'r': rs} for s, rs in st]} for b, (n, st) in BUECHER.items()}
daten['hk']['st'][4]['i'] = HEIL_EINLEITUNG
daten['hk']['st'][0]['i'] = HEIL_EINLEITUNG1
# Wunschbilder: sobald img/motive/<Name>.webp da ist, ersetzt es das Ersatzbild
WUNSCH = {'kbrot': 'kraeuterbutter', 'quark': 'kraeuterquark', 'pfannkuchen': 'heidelbeer_pfannkuchen', 'hagetee': 'hagebuttentee', 'stockbrot': 'stockbrot', 'kartsuppe': 'kartoffelsuppe', 'linsen': 'linsensuppe', 'maronisuppe': 'maronensuppe', 'apfelmus': 'apfelmus', 'bratapfel': 'bratapfel', 'griess': 'griessbrei', 'bratkart': 'pilz_bratkartoffeln', 'puffer': 'kartoffelpuffer', 'pfiffnudeln': 'pfifferling_nudeln', 'frikadellen': 'kraeuter_frikadellen', 'pstrudel': 'pilz_strudel', 'quiche': 'pilz_quiche', 'hkuchen': 'haselnusskuchen', 'plaetzchen': 'nussplaetzchen', 'fladen': 'fladenbrot', 'sauerteig': 'sauerteig', 'kbrotlaib': 'kraeuterbrot', 'zwetschge': 'zwetschgenkuchen', 'honigkuchen': 'honigkuchen', 'astrudel': 'apfelstrudel', 'dampfnudel': 'dampfnudeln', 'eichelbrot': 'eichelbrot', 'kamille': 'kamillentee', 'minze': 'pfefferminztee', 'melisse': 'melissentee', 'linde': 'lindenbluetentee', 'salbei': 'salbeitee', 'fenchel': 'fencheltee', 'thymian': 'thymian', 'haustee': 'teemischung', 'bauchtee': 'bauchtee', 'brombeerblatt': 'brombeerblatttee', 'leinsamen': 'leinsamen', 'schafgarbe': 'schafgarbentee', 'zwiebelsirup': 'zwiebelsirup', 'thymiansirup': 'thymiansirup', 'rettich': 'rettich_honig', 'zwiebelsack': 'zwiebelsaeckchen', 'kartwickel': 'kartoffelwickel', 'quarkwickel': 'quarkwickel', 'kohlwickel': 'kohlwickel', 'inhalieren': 'inhalieren', 'fussbad': 'fussbad', 'wadenwickel': 'wadenwickel', 'kirschkern': 'kirschkernkissen', 'haferbad': 'haferstroh', 'ringeloel': 'ringelblumenoel', 'rotoel': 'rotoel', 'lavendeloel': 'lavendeloel', 'kamilloel': 'kamillenoel', 'gaensoel': 'gaensebluemchenoel', 'arnikaoel': 'arnikaoel', 'kraeuteressig': 'kraeuteressig', 'salbeiessig': 'salbeiessig', 'oxymel': 'sauerhonig', 'nesselessig': 'nessel_haarwasser', 'thymianoel': 'thymianoel', 'spitzoel': 'spitzwegerichoel'}
for b in daten.values():
    for s in b['st']:
        for x in s['r']:
            w = WUNSCH.get(x['k'])
            if w and os.path.exists(os.path.join(HIER, '..', '..', 'img', 'motive', w + '.webp')):
                x['img'] = w
# Anwendungen zum Durchspielen (Zuschauen, Mitmachen, Aus dem Kopf): eine Datei je Eintrag in anwendungen/
for b in daten.values():
    for s in b['st']:
        for x in s['r']:
            p = os.path.join(HIER, 'anwendungen', x['k'] + '.json')
            if os.path.exists(p):
                x['mu'] = json.load(open(p, encoding='utf-8'))
                for n in x['mu']['bilder'].values():
                    assert os.path.exists(os.path.join(HIER, '..', '..', 'img', 'motive', n + '.webp')), n
for b in daten.values():
    for s in b['st']:
        for x in s['r']:
            assert len(set(x['s'])) == len(x['s']) and not set(x['f']) & set(x['z']), x['k']
            assert os.path.exists(os.path.join(HIER, '..', '..', 'img', 'motive', x['img'] + '.webp')), x['img']
daten['kb']['hg'] = json.load(open(os.path.join(HIER, 'handgriffe', 'karten.json'), encoding='utf-8'))
for c in daten['kb']['hg']:
    for q in c['bilder']:
        assert os.path.exists(os.path.join(HIER, '..', '..', 'img', 'motive', q['bild'] + '.webp')), q['bild']
import giftpflanzen as G
daten['hk']['gift'] = {'n': G.NAME, 'i': G.EINLEITUNG, 'r': [{**x, **G.LERNEN[x['k']]} for x in G.STUFE]}
for x in daten['hk']['gift']['r']:
    for n in x['bilder']:
        assert os.path.exists(os.path.join(HIER, '..', '..', 'img', 'motive', n + '.webp')), n
import kraeuter_mehr as A
import kraeuter_nachtrag as A2
A.STUFE = A.STUFE + A2.STUFE
A.LERNEN = {**A.LERNEN, **A2.LERNEN}
daten['hk']['extra'] = {'n': 'Mehr Kräuter und Früchte', 'r': [{**x, **A.LERNEN[x['k']]} for x in A.STUFE]}
for x in daten['hk']['extra']['r']:
    x['mu'] = json.load(open(os.path.join(HIER, 'anwendungen', x['k'] + '.json'), encoding='utf-8'))
    for n in [*x['bilder'], *x['mu']['bilder'].values()]:
        assert os.path.exists(os.path.join(HIER, '..', '..', 'img', 'motive', n + '.webp')), n
import pilze_baeume as C
daten['hk']['baum'] = {'n': 'Pilze und Bäume', 'r': [{**x, **C.LERNEN[x['k']]} for x in C.STUFE]}
for x in daten['hk']['baum']['r']:
    x['mu'] = json.load(open(os.path.join(HIER, 'anwendungen', x['k'] + '.json'), encoding='utf-8'))
    for n in [*x['bilder'], *x['mu']['bilder'].values()]:
        assert os.path.exists(os.path.join(HIER, '..', '..', 'img', 'motive', n + '.webp')), n
s = open(pfad, encoding='utf-8').read()
a, e = s.index('/*BUCH-START*/') + 14, s.index('/*BUCH-END*/')
s = s[:a] + 'const BUCH=' + json.dumps(daten, ensure_ascii=False, separators=(',', ':')) + ';' + s[e:]
open(pfad, 'w', encoding='utf-8').write(s)
print({b: [len(x['r']) for x in v['st']] for b, v in daten.items()})
