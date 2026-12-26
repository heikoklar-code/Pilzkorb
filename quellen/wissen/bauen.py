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

# Reihenfolge der Kategorien und der Arten darin. Steht hinter einem Dateinamen „@2“, erscheint die Art
# erst ab Naturkunde-Stufe 2 im Wald (ohne Zusatz: gleich zum Start). Neue Arten einer Stufe werden nur
# eingebaut, wenn ALLE Dateien dieser Gruppe und Stufe fertig sind (sonst nur ein Hinweis).
S2 = lambda *n: [x + '@2' for x in n]
S3 = lambda *n: [x + '@3' for x in n]
S4 = lambda *n: [x + '@4' for x in n]
S5 = lambda *n: [x + '@5' for x in n]
S6 = lambda *n: [x + '@6' for x in n]
KAT = [
    ('pilze', 'Pilze', ['steinpilz', 'pfifferling', 'maronenroehrling', 'fliegenpilz', 'knollenblaetterpilz']
        + S2('gallenroehrling', 'raukopf', 'semmelstoppelpilz', 'krause_glucke', 'parasol')
        + S3('speisemorchel', 'fruehjahrslorchel', 'schopftintling', 'riesenbovist', 'satansroehrling')
        + S4('hallimasch', 'schwefelkopf', 'perlpilz', 'pantherpilz', 'birkenpilz')
        + S5('wiesenchampignon', 'weisser_knollenblaetterpilz', 'samtfussruebling', 'austernseitling', 'judasohr')
        + S6('flockenstieliger_hexenroehrling', 'stockschwaemmchen', 'gifthaeubling', 'spitzmorchel', 'violetter_roetelritterling')
        + S3('trueffel')),
    ('kraeuter', 'Kräuter', ['baerlauch', 'brennnessel', 'sauerklee', 'waldmeister', 'loewenzahn']
        + S2('maigloeckchen', 'herbstzeitlose', 'giersch', 'spitzwegerich', 'weisse_taubnessel')
        + S3('aronstab', 'schierling', 'schafgarbe', 'gundermann', 'johanniskraut')
        + S4('knoblauchsrauke', 'vogelmiere', 'wilde_moehre', 'maedesuess', 'fingerhut')
        + S5('gaensebluemchen', 'scharbockskraut', 'schluesselblume', 'sauerampfer', 'riesenbaerenklau')
        + S6('beinwell', 'brunnenkresse', 'hirtentaeschel', 'buschwindroeschen', 'mistel')),
    ('fruechte', 'Früchte des Waldes', ['heidelbeere', 'himbeere', 'brombeere', 'walderdbeere', 'haselnuss']
        + S2('tollkirsche', 'scheinerdbeere', 'holunder', 'hagebutte', 'schlehe')
        + S3('weissdorn', 'pfaffenhuetchen', 'vogelkirsche', 'preiselbeere', 'einbeere')
        + S4('kornelkirsche', 'johannisbeere', 'esskastanie', 'heckenkirsche', 'seidelbast')
        + S5('faulbaum', 'roter_holunder', 'zwergholunder', 'liguster', 'efeu')
        + S6('gemeiner_schneeball', 'sanddorn', 'berberitze', 'mispel', 'wilde_stachelbeere')),
    ('tiere', 'Tiere', ['reh', 'wildschwein', 'fuchs', 'eichhoernchen', 'igel']
        + S2('rothirsch', 'dachs', 'feldhase', 'kreuzotter', 'feuersalamander')
        + S3('erdkroete', 'ringelnatter', 'blindschleiche', 'mauswiesel', 'waschbaer')
        + S4('hermelin', 'damhirsch', 'wildkaninchen', 'waldeidechse', 'schlingnatter')
        + S5('wolf', 'baummarder', 'steinmarder', 'maulwurf', 'zauneidechse')
        + S6('wildkatze', 'iltis', 'mufflon', 'roetelmaus', 'springfrosch')
        + S3('grasfrosch', 'siebenschlaefer', 'braunes_langohr')),
    ('insekten', 'Insekten und Kleintiere', ['waldameise', 'honigbiene', 'hirschkaefer', 'tagpfauenauge', 'erdhummel']
        + S2('zecke', 'eichenprozessionsspinner', 'wespe', 'hornisse', 'marienkaefer')
        + S3('maikaefer', 'zitronenfalter', 'weinbergschnecke', 'asiatischer_marienkaefer', 'schwebfliege')
        + S4('regenwurm', 'kreuzspinne', 'ohrwurm', 'totengraeber', 'admiral')
        + S5('buchdrucker', 'cfalter', 'kleinerfuchs', 'mistkaefer', 'spanwegschnecke')
        + S6('heupferd', 'holzbiene', 'trauermantel', 'florfliege', 'feuerwanze')
        + S3('kaisermantel')),
    ('voegel', 'Vögel', ['amsel', 'kohlmeise', 'buntspecht', 'rotkehlchen', 'kuckuck']
        + S2('buchfink', 'eichelhaeher', 'zaunkoenig', 'ringeltaube', 'schwarzspecht')
        + S3('maeusebussard', 'kleiber', 'zilpzalp', 'singdrossel', 'kolkrabe')
        + S4('blaumeise', 'gruenspecht', 'gimpel', 'rotmilan', 'sperber')
        + S5('haubenmeise', 'tannenmeise', 'goldhaehnchen', 'elster', 'star')
        + S6('erlenzeisig', 'kernbeisser', 'bergfink', 'turmfalke', 'goldammer')
        + S3('waldkauz')),
    ('baeume', 'Bäume', ['buche', 'eiche', 'fichte', 'birke', 'kiefer']
        + S2('weisstanne', 'hainbuche', 'bergahorn', 'winterlinde', 'eberesche')
        + S3('esche', 'laerche', 'eibe', 'salweide', 'schwarzerle')
        + S4('feldahorn', 'wildapfel', 'douglasie', 'robinie', 'stechpalme')
        + S5('traubeneiche', 'spitzahorn', 'rosskastanie', 'walnuss', 'sommerlinde')
        + S6('zitterpappel', 'bergulme', 'grauerle', 'moorbirke', 'schwarzpappel')),
    ('bach', 'Am Bach', S2('bachforelle', 'aesche', 'groppe', 'flussbarsch', 'edelkrebs')
        + S3('signalkrebs', 'wasseramsel', 'eisvogel', 'prachtlibelle', 'koecherfliege')
        + S4('biber', 'graureiher', 'bergmolch', 'rueckenschwimmer', 'sumpfdotterblume')
        + S5('hecht', 'rotauge', 'stichling', 'teichmolch', 'fischotter')
        + S6('aal', 'bachflohkrebs', 'teichmuschel', 'wasserlaeufer', 'gelbrandkaefer')),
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
    k = re.sub(r'^(b_|vogel_|fisch_)', '', b)
    return FUND.get(datei, [k])


def main():
    wb, kat = {}, []
    for kid, kname, eintraege in KAT:
        liste = [(e.split('@')[0], int(e.split('@')[1]) if '@' in e else 1) for e in eintraege]
        fertig = []
        for ab in sorted(set(a for _, a in liste)):
            teil = [d for d, a in liste if a == ab]
            fehlt = [d for d in teil if not os.path.exists(os.path.join(HIER, d + '.md'))]
            if fehlt:
                print(f'Hinweis: {kname}, Stufe {ab} noch nicht eingebaut, es fehlen: {", ".join(fehlt)}')
                continue
            fertig += [(d, ab) for d in teil]
        if not fertig:
            continue
        kat.append([kid, kname, [d for d, _ in fertig]])
        for d, ab in fertig:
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
