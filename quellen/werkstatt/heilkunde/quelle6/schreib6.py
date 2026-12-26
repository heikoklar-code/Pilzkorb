# -*- coding: utf-8 -*-
"""Erzeugt stufe6.py, lernen6.py, muster/anwendungen/*.json und BILDER_Stufe6.md aus daten6.py.
Aufruf: python3 -B quellen/werkstatt/heilkunde/quelle6/schreib6.py"""
import json, os, sys
Q = os.path.dirname(os.path.abspath(__file__)); H = os.path.dirname(Q); R = os.path.abspath(H + '/../../..')
sys.path.insert(0, Q)
from daten6 import E, EINLEITUNG
from fragen6 import F
M = R + '/img/motive/'
def da(n): return os.path.exists(M + n + '.webp')
def wahl(b):
    if '~' in b:
        a, c = b.split('~'); return a if da(a) else c
    return b
kopf = lambda s: ['# -*- coding: utf-8 -*-', f'"""{s}"""']
st = kopf('Heilkunde Stufe 6 "Säfte" (Entwurf, noch nicht im Spiel). Aufbau wie stufe5.py. Quelle: quelle6/daten6.py') + [
 'def r(k, n, bilder, wald, dazu, schritte, falsch, oma, text):',
 "    return {'k': k, 'n': n, 'img': bilder[-1], 'bilder': bilder, 'w': wald, 'z': dazu, 's': schritte, 'f': falsch, 'o': oma, 't': text}", '',
 "NAME = 'Säfte'", f'EINLEITUNG = {EINLEITUNG!r}', '', 'STUFE = [']
le = kopf('Wissen und Lernkontrolle zu Stufe 6. Je Eintrag 3 Merksätze und 3 Fragen (Frage, richtig, falsch, falsch).') + ['LERNEN = {']
alle_bilder = {}
for e in E:
    k, grund = e['k'], e.get('grund')
    bilder = [wahl(b) for b in e['bilder']] if not grund else ['hk6_auskochen', 'hk6_dampf_herd', 'hk6_lagern']
    text = EINLEITUNG if grund else e['t']
    st.append(f" r({k!r}, {e['n']!r}, {bilder!r}, {e.get('wald', {})!r},\n   {e['z']!r},\n   {[s[2] for s in e['schritte']]!r},\n   {e['falsch']!r},\n   {e['oma']!r},\n   {text!r}),")
    mf, mr, f1, f2 = e['merkfrage']
    le.append(f" {k!r}: ({e['merk']!r}, {F[k]!r}),")
    schritte = []
    for i, (b, was, t, m, w, a) in enumerate(e['schritte']):
        s = {'b': [b], 'was': [was], 't': t, 'm': m, 'w': w}
        if a: s['a'] = a
        schritte.append(s)
    griff = e['griff']
    ziel = next((s for s in schritte if s['b'][0] == griff[2][0][0]), schritte[min(2, len(schritte) - 1)])
    ziel['hg'] = 1
    fragen = [{'f': f, 'o': [{'t': r[0], 'r': 1, 'b': r[1]}, {'t': x[0], 'n': x[1], 'b': x[2]}]} for f, r, x in e['fragen']]
    j = {'name': e['n'], 'dauer': e['dauer'], 'oma': e['oma'], 'lob': e['lob'],
         'bereit': {'zutaten': ', '.join(e['z']), 'geraete': e['geraete']}, 'schritte': schritte,
         'handgriff': {'name': griff[0], 'titel': griff[1], 'bilder': [list(x) for x in griff[2]]},
         'zutaten': e['z'], 'falsch': e['falsch'], 'fragen': fragen,
         'merkfrage': {'f': mf, 'o': [{'t': mr}, {'t': f1[0], 'n': f1[1]}, {'t': f2[0], 'n': f2[1]}]}, 'warum': e['warum']}
    fertig = schritte[-1]['b'][0]
    namen = {'fertig': fertig, 'bereit': f'hk6_{k}_bereit'}
    for n in [s['b'][0] for s in schritte] + [x[0] for x in griff[2]] + [o['b'] for q in fragen for o in q['o']]:
        namen[n] = n
    j['bilder'] = namen
    for n in list(namen.values()) + bilder:
        alle_bilder.setdefault(n, []).append(e['n'])
    with open(f'{H}/muster/anwendungen/{k}.json', 'w', encoding='utf-8') as f:
        json.dump(j, f, ensure_ascii=False, indent=1)
st.append(']'); le.append('}')
open(H + '/stufe6.py', 'w', encoding='utf-8').write('\n'.join(st) + '\n')
open(H + '/lernen6.py', 'w', encoding='utf-8').write('\n'.join(le) + '\n')
fehlt = [n for n in alle_bilder if not da(n)]
open(Q + '/fehlende_bilder.txt', 'w').write('\n'.join(fehlt) + '\n')
print(len(E), 'Einträge,', len(alle_bilder), 'Bilder,', len(fehlt), 'fehlen;', 'alt genutzt:', sorted(n for n in alle_bilder if da(n)))
