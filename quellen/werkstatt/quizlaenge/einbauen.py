#!/usr/bin/env python3
"""Baut die längeren falschen Quizantworten ins Spiel ein (im Hauptordner aufrufen).
1. Naturkunde und Bücher kommen aus den schon geänderten Quellen (die beiden bauen.py).
2. Quizfragen, die direkt in index.html stehen, ersetzt ersetzungen.json: [Frage, alt, neu]."""
import json, subprocess, sys
for b in ('quellen/wissen/bauen.py', 'quellen/buecher/bauen.py'):
    subprocess.run([sys.executable, '-B', b], check=True)
s = open('index.html', encoding='utf-8').read()
lit = lambda t, q: q + t.replace(q, '\\' + q) + q
neu_n, fehlt = 0, []
for frage, alt, neu in json.load(open('quellen/werkstatt/quizlaenge/ersetzungen.json', encoding='utf-8')):
    i, ok = s.find(frage), False
    while i >= 0 and not ok:
        seg = s[i + len(frage):i + len(frage) + 700]
        for q in ('\'', '"'):
            if lit(neu, q) in seg:
                ok = True
                break
            j = seg.find(lit(alt, q))
            if j >= 0:
                a = i + len(frage) + j
                s = s[:a] + lit(neu, q) + s[a + len(lit(alt, q)):]
                neu_n, ok = neu_n + 1, True
                break
        i = s.find(frage, i + 1)
    if not ok:
        fehlt.append((frage, alt))
open('index.html', 'w', encoding='utf-8').write(s)
print('direkt ersetzt:', neu_n, '| nicht gefunden:', len(fehlt))
for f in fehlt:
    print('  ', f)
sys.exit(1 if fehlt else 0)
