#!/usr/bin/env python3
"""Baut das Wissensbuch ins Spiel ein.

Liest alle POI-Dateien in quellen/wissen/*.md (7 Stufen x 3 Fakten mit Quizfrage)
und schreibt die Daten als Konstante WB in index.html, zwischen die Marken
/*WB-START*/ und /*WB-END*/.

Aufruf (im Hauptordner):  python3 quellen/wissen/bauen.py
"""
import json, os, re, sys

HIER = os.path.dirname(os.path.abspath(__file__))
SPIEL = os.path.join(HIER, '..', '..', 'index.html')

# Reihenfolge der Kategorien und der Arten darin. Ein viertes Feld ist die Stufe, ab der die Gruppe
# im Wald erscheint (fehlt es, ist sie ab Stufe 1 da, also gleich zum Start).
KAT = [
    ('pilze', 'Pilze', ['steinpilz', 'pfifferling', 'maronenroehrling', 'fliegenpilz', 'knollenblaetterpilz']),
    ('kraeuter', 'Kräuter', ['baerlauch', 'brennnessel', 'sauerklee', 'waldmeister', 'loewenzahn']),
    ('fruechte', 'Früchte des Waldes', ['heidelbeere', 'himbeere', 'brombeere', 'walderdbeere', 'haselnuss']),
    ('tiere', 'Tiere', ['reh', 'wildschwein', 'fuchs', 'eichhoernchen', 'igel']),
    ('insekten', 'Insekten', ['waldameise', 'honigbiene', 'hirschkaefer', 'tagpfauenauge', 'erdhummel']),
    ('voegel', 'Vögel', ['amsel', 'kohlmeise', 'buntspecht', 'rotkehlchen', 'kuckuck']),
    ('baeume', 'Bäume', ['buche', 'eiche', 'fichte', 'birke', 'kiefer']),
]
# Unter welchen Schlüsseln das Spiel einen Fund dieser Art speichert
FUND = {'wildschwein': ['wildschwein', 'frischling'], 'buntspecht': ['buntspecht', 'specht']}


def fett(t):
    return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t.strip())


def lies(datei):
    zeilen = open(os.path.join(HIER, datei + '.md'), encoding='utf-8').read().split('\n')
    kopf = re.match(r'# (.+?)(?: \((.+)\))?$', zeilen[0])
    bild = re.search(r'Bild im Spiel: `([^`]+)`', zeilen[1]).group(1)
    poi = {'n': kopf.group(1), 'lat': kopf.group(2) or '', 'img': bild, 's': [], 'q': []}
    stufe = None
    for z in zeilen[2:]:
        if z.startswith('## Stufe '):
            stufe = []
            poi['s'].append(stufe)
            poi['q'].append('')
        elif re.match(r'^\d\. ', z):
            stufe.append({'t': fett(z[3:])})
        elif z.strip().startswith('- Frage:'):
            stufe[-1]['f'] = fett(z.split('Frage:', 1)[1])
        elif z.strip().startswith('- ✔'):
            teile = [x.strip() for x in z.strip()[2:].split(' · ')]
            assert len(teile) == 3 and teile[0].startswith('✔') and all(x.startswith('✘') for x in teile[1:]), (datei, z)
            stufe[-1]['o'] = [fett(x[1:]) for x in teile]
        elif z.startswith('Quellen:') and stufe is not None:
            poi['q'][-1] = z[8:].strip()
    assert len(poi['s']) == 7, datei
    for i, s in enumerate(poi['s']):
        assert len(s) == 3 and all('f' in x and 'o' in x for x in s), (datei, i + 1)
    return poi


def schluessel(poi, datei):
    b = poi['img']
    k = b[2:] if b.startswith('b_') else b[6:] if b.startswith('vogel_') else b
    return FUND.get(datei, [k])


def main():
    wb, kat = {}, []
    for eintrag in KAT:
        kid, kname, dateien = eintrag[:3]
        ab = eintrag[3] if len(eintrag) > 3 else 1
        kat.append([kid, kname, dateien])
        for d in dateien:
            p = lies(d)
            p['k'] = schluessel(p, d)
            p['kat'] = kid
            if ab > 1:
                p['ab'] = ab
            wb[d] = p
    daten = json.dumps({'kat': kat, 'poi': wb}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    html = open(SPIEL, encoding='utf-8').read()
    neu, n = re.subn(r'/\*WB-START\*/.*?/\*WB-END\*/', lambda m: '/*WB-START*/const WB=' + daten + ';/*WB-END*/', html, flags=re.S)
    if n != 1:
        sys.exit('Marken /*WB-START*/ und /*WB-END*/ nicht (genau einmal) in index.html gefunden.')
    open(SPIEL, 'w', encoding='utf-8').write(neu)
    print(f'Wissensbuch eingebaut: {len(wb)} Arten, {sum(len(s) for p in wb.values() for s in p["s"])} Fakten, {len(daten) // 1024} KB.')


if __name__ == '__main__':
    main()
