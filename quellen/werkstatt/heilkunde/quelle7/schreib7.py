# -*- coding: utf-8 -*-
"""Erzeugt stufe7.py, lernen7.py, muster/anwendungen/*.json und die Bilderliste. Aufruf: python3 -B quelle7/schreib7.py"""
import json, os, pprint, sys
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); ROOT = os.path.join(W, '..', '..', '..')
sys.path.insert(0, H)
from daten7 import NAME, EINLEITUNG, TECHNIK, R, EIBISCH

neu = {}  # Bildname -> Beschreibung
def N(name, was):
    neu.setdefault(name, was); return name
def vorhanden(n): return os.path.exists(os.path.join(ROOT, 'img/motive', n + '.webp'))

def schritt(bild, was, t, m, w, a=None, hg=None):
    s = {'b': [bild], 'was': [was], 't': t, 'm': m, 'w': w}
    if a: s['a'] = a
    if hg: s['hg'] = 1
    return s

def o(t, b, r=None, n=None):
    return {'t': t, 'r': 1, 'b': b} if r else {'t': t, 'n': n, 'b': b}

KOCHEN = lambda: N('hk7_zucker_kochen', 'schwerer hoher Topf, goldgelber Zucker mit kleinen zähen Blasen, Zuckerthermometer auf 150 Grad')
PROBE = lambda: N('hk7_wasserprobe', 'Teelöffel tropft heißen Zucker in ein Glas kaltes Wasser, harter Faden')
TROPFEN = lambda: N('hk7_tropfen', 'zwei Teelöffel setzen runde Zuckertropfen auf Backpapier')
STAUB = lambda: N('hk7_stauben', 'erkaltete Bonbons werden in Puderzucker gewendet')
BRUCH = {'name': 'Wasserprobe', 'titel': 'Ist der Zucker fertig?'}

def kochschritte(kurz):
    return [
     schritt(KOCHEN(), 'Zucker kocht im Topf', f'{kurz} leise kochen, bis etwa 150 Grad.', 'Die Blasen werden klein und zäh, die Masse goldgelb.', 'Jetzt nicht mehr weggehen.', 'Kochender Zucker verbrennt schlimm.'),
     schritt(PROBE(), 'Wasserprobe', 'Einen Tropfen in kaltes Wasser fallen lassen.', 'Er wird hart und bricht mit einem Knacks.', 'Klebt er noch, kochst du weiter.', hg=1),
     schritt(TROPFEN(), 'Tropfen auf Backpapier', 'Vom Herd nehmen und mit zwei Löffeln kleine Tropfen setzen.', 'Die Tropfen bleiben rund und werden fest.', 'Flink sein, aber ruhig.'),
    ]
def schluss(k, n):
    return [schritt(STAUB(), 'Bonbons in Puderzucker', 'Ganz auskühlen lassen und in Puderzucker wenden.', 'Nichts klebt mehr aneinander.', 'Warm in die Dose, das gibt einen Klumpen.'),
            schritt(N(f'hk7_{k}_dose', f'offene Blechdose mit {n}, leeres Etikett vorn'), 'Dose mit Etikett', 'In die Dose füllen, Deckel zu, Etikett mit Name und Datum.', 'Die Dose ist trocken und fest verschlossen.', 'Kühl und trocken, nicht in den Kühlschrank.')]

HANDGRIFF = lambda: dict(BRUCH, bilder=[[PROBE(), 'Tropfen ins kalte Wasser, kurz warten, dann biegen. Bricht er mit einem Knacks, ist er fertig. Lässt er sich kneten, kocht es weiter.']])
MERKFRAGE = {'f': 'Wann kommen die Bonbons weg?', 'o': [{'t': 'wenn sie fleckig sind oder muffig riechen'}, {'t': 'wenn sie süß schmecken', 'n': 'Süß sollen sie sein.'}, {'t': 'wenn Puderzucker daran ist', 'n': 'Der schützt vor dem Kleben.'}]}

def paket(x, schritte, zutaten, falsch, fragen, geraete, dauer, warum, griff):
    d = {'name': x['n'], 'dauer': dauer, 'oma': x['oma'], 'lob': 'Die Dose stellen wir gleich auf den Tisch.',
         'bereit': {'zutaten': ', '.join(zutaten), 'geraete': geraete}, 'schritte': schritte, 'zutaten': zutaten, 'falsch': falsch,
         'fragen': fragen, 'merkfrage': MERKFRAGE, 'warum': warum}
    if griff: d['handgriff'] = griff
    b = {'fertig': f"hk7_{x['k']}_dose", 'bereit': N(f"hk7_{x['k']}_bereit", f"Zutaten und Geräte für {x['n']} auf dem Küchentisch")}
    for s in schritte: b.update({n: n for n in s['b']})
    for q in fragen: b.update({c['b']: c['b'] for c in q['o']})
    d['bilder'] = b
    json.dump(d, open(os.path.join(W, 'muster/anwendungen', x['k'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

FALSCH_Q = [o('wild weiterrühren', 'holzloeffel', n='Dann wird der Zucker körnig.'), o('in den Kühlschrank stellen', 'hk_q_kuehlschrank', n='Dort ziehen sie Wasser und kleben.')]
stufe = []
alle = R[:5] + [EIBISCH] + [R[10]] + R[5:10]   # Reihenfolge wie im Konzept
for x in alle:
    k = x['k']
    if k == 'eibischpastille':
        zut = ['Eibischwurzel', 'kaltes Wasser', 'Gummi arabicum (30 g)', 'Puderzucker']
        sch = [
         schritt('eibisch_wurzel', 'Eibischwurzel', '20 g Wurzel klein schneiden und mit 100 ml kaltem Wasser ansetzen.', 'Kleine, helle Stücke liegen im Wasser.', 'Kalt, nicht warm.'),
         schritt('hk_eibisch_seihen', 'durch ein Tuch gießen', 'Nach zwei Stunden durch ein sauberes Tuch gießen.', 'Das Wasser ist leicht schlüpfrig.', 'Oft umrühren hilft.'),
         schritt(N('hk7_gummi_loesen', 'Schale mit hellem Gummi-arabicum-Pulver, das in den Eibischauszug eingerührt wird'), 'Gummi arabicum einrühren', '40 ml vom Auszug mit 30 g Gummi arabicum verrühren und über Nacht quellen lassen.', 'Ein zäher, klarer Brei ohne Klümpchen.', 'Geduld, das löst sich langsam.'),
         schritt(N('hk7_teig_kneten', 'Hände kneten einen hellen Pastillenteig mit Puderzucker'), 'Teig kneten', 'So viel Puderzucker einkneten, bis ein fester Teig entsteht.', 'Er klebt nicht mehr an den Fingern.', 'Saubere Hände, mein Kind.', hg=1),
         schritt(N('hk7_ausstechen', 'ausgerollter Teig, kleine runde Pastillen werden ausgestochen'), 'ausrollen und ausstechen', 'Fingerdünn ausrollen und kleine Kreise ausstechen.', 'Alle sind etwa gleich dick.', 'Gleich dick trocknet gleich schnell.'),
         schritt(N('hk7_trocknen', 'Pastillen trocknen auf Backpapier auf einem Gitter'), 'Pastillen trocknen', 'Zwei bis drei Tage luftig trocknen und zwischendurch wenden.', 'Außen trocken und fest.', 'Nicht in den heißen Ofen.'),
         schritt(N(f'hk7_{k}_dose', 'offene Blechdose mit hellen Eibisch-Pastillen zwischen Papier, leeres Etikett vorn'), 'Dose mit Etikett', 'Mit Papier dazwischen in die Dose, Etikett mit Name und Datum.', 'Nichts ist feucht.', 'In zwei Wochen aufbrauchen.')]
        fr = [{'f': 'Die Wurzel ist geschnitten. Was jetzt?', 'o': [o('kalt ansetzen', 'hk_eibisch_kalt', 1), o('aufkochen', 'abkochtopf', n='Hitze mag der Schleim nicht.')]},
              {'f': 'Der Teig ist ausgestochen. Was jetzt?', 'o': [o('luftig trocknen', 'hk7_trocknen', 1), o('feucht in den Kühlschrank', 'hk_q_kuehlschrank', n='Dort trocknen sie nicht durch.')]},
              {'f': 'Wohin mit der Dose?', 'o': [o('trocken in den Schrank', f'hk7_{k}_dose', 1), o('in die pralle Sonne', 'hk_q_sonne', n='Dort wird alles weich.')]}]
        griff = {'name': 'Kneten', 'titel': 'Pastillenteig kneten', 'bilder': [['hk7_teig_kneten', 'Immer wenig Puderzucker dazu, kneten, wieder ein wenig, bis nichts mehr klebt.']]}
        paket(x, sch, zut, ['Salz', 'Essig', 'Mehl'], fr, 'Messer, Glas, sauberes Tuch, Schale, Löffel, Nudelholz, kleiner Ausstecher, Gitter, Blechdose', 'Drei bis vier Tage: 2 Stunden ziehen, über Nacht quellen, 2 bis 3 Tage trocknen',
              'Der Schleim geht nur langsam ins kalte Wasser, das Gummi muss quellen und die Pastille muss ganz durchtrocknen, sonst schimmelt sie.', griff)
    else:
        if k == 'honigbonbon':
            zut = ['Zucker (150 g)', 'Honig (60 g)', 'Wasser (50 ml)', 'Zitronensaft (1 Teelöffel)', 'Puderzucker']
            vor = [schritt(N('hk7_zucker_wasser', 'Zucker und Wasser im hohen Topf'), 'Zucker und Wasser', 'Zucker, Wasser und Zitrone bis etwa 130 Grad kochen.', 'Große, helle Blasen.', 'Kleine Hitze.'),
                   schritt(N('hk7_honig_rein', 'Honig läuft vom Löffel in den Zuckertopf'), 'Honig einrühren', 'Den Honig einrühren.', 'Es schäumt kurz auf und duftet.', 'Honig brennt schnell an.')]
            kurz, pflanze = 'Alles', 'Honig'
        elif k == 'malzbonbon':
            zut = ['Zucker (150 g)', 'Gerstenmalzextrakt (80 g)', 'Wasser (40 ml)', 'Puderzucker']
            vor = [schritt(N('hk7_malz_topf', 'Zucker, Wasser und dunkler Malzextrakt im großen Topf'), 'Malz in den Topf', 'Zucker, Malzextrakt und Wasser in den großen Topf geben.', 'Alles verrührt sich braun und glatt.', 'Der Topf darf nur ein Drittel voll sein.')]
            kurz = 'Die Masse'
        else:
            zut = [x['zutat'], 'Wasser', 'Zucker (200 g)', 'Zitronensaft (1 Teelöffel)', 'Puderzucker']
            vor = []
            if k == 'anisfenchel':
                vor.append(schritt(N('hk7_anis_moersern', 'Mörser mit angequetschten kleinen Anis- und Fenchelfrüchten (kein Sternanis)'), 'Körner anquetschen', 'Die Körner im Mörser anquetschen.', 'Es duftet kräftig.', 'Nur quetschen, kein Pulver.'))
            if k == 'hagebonbon':
                vor.append(schritt(N('hk7_hagebutte_weichen', 'getrocknete rote Hagebuttenschalen ohne Kerne in einer Schüssel Wasser'), 'Schalen einweichen', 'Die Schalen über Nacht einweichen.', 'Sie sind weich und prall.', 'Ohne Kerne und Härchen.'))
            sud_t = {'fichtenbonbon': 'Die Spitzen im Topf 15 Minuten leise köcheln, dann in einer Schüssel über Nacht zugedeckt ziehen lassen.',
                     'hagebonbon': 'Am nächsten Tag im Topf 10 Minuten leise köcheln und in eine Schüssel umfüllen.',
                     'holubonbon': 'Die Blüten abzupfen, mit heißem Wasser übergießen, 15 Minuten zugedeckt ziehen lassen.',
                     'anisfenchel': 'Mit kochendem Wasser übergießen, 15 Minuten zugedeckt ziehen lassen.'}.get(k, 'Mit heißem Wasser übergießen, 10 Minuten zugedeckt ziehen lassen.')
            vor += [schritt(N(f'hk7_{k}_sud', f"{x['zutat']} werden in einer Kanne oder im Topf zum starken Sud angesetzt"), 'Sud ansetzen', sud_t, 'Der Sud ist kräftig gefärbt und duftet.', x['menge'][0].upper() + x['menge'][1:] + '.'),
                    schritt(N(f'hk7_{k}_seihen', f"Sud mit {x['zutat']} wird durch ein feines Sieb in den hohen Topf gegossen"), 'abseihen', 'Durch ein feines Sieb gießen, 100 ml abmessen, Zucker und Zitrone dazu.', 'Nichts Grünes oder Körniges schwimmt mehr.', 'Gut ausdrücken.')]
            kurz = 'Sud und Zucker'
        sch = vor + kochschritte(kurz)
        if k == 'malzbonbon':  # dunkler Zucker (Serie 394)
            sch[1]['b'] = [N('hk7_malz_kochen', 'dunkelbrauner Malzzucker kocht im Topf')]
            sch[1]['m'] = 'Die Blasen werden klein und zäh, die Masse dunkelbraun.'
            sch[-1]['b'] = [N('hk7_malz_tropfen', 'dunkle Malztropfen auf Backpapier')]
        if x.get('nach'):
            sch.insert(len(sch) - 1, schritt(N(f'hk7_{k}_einruehren', f"fein zerriebene trockene Blätter ({x['zutat']}) werden in den Zuckertopf neben dem Herd gerührt"), 'Blätter einrühren', f"Den Topf vom Herd nehmen und {x['nach']} einrühren.", 'Es duftet sofort.', 'Kurz und flink rühren.'))
        sch += schluss(k, x['n'])
        if k == 'malzbonbon':
            sch[-2]['b'] = [N('hk7_malz_stauben', 'dunkle Malzbonbons in Puderzucker')]
        erste = sch[0]
        fr = [{'f': 'Der Zucker kocht. Woher weißt du, dass er fertig ist?', 'o': [o('Wasserprobe: der Tropfen knackt', 'hk7_wasserprobe', 1), o('er blubbert, also ist er fertig', 'hk7_zucker_wasser', n='Am Blubbern allein siehst du es nicht.')]},
              {'f': 'Die Tropfen sind kalt. Was jetzt?', 'o': [o('in Puderzucker wenden', 'hk7_malz_stauben' if k == 'malzbonbon' else 'hk7_stauben', 1), o('in die pralle Sonne legen', 'hk_q_sonne', n='Dann schmilzt alles zusammen.')]},
              {'f': 'Wohin mit den Bonbons?', 'o': [o('trocken in die Dose', f'hk7_{k}_dose', 1), FALSCH_Q[1]]}]
        paket(x, sch, zut, ['Salz', 'Essig', 'Senf'], fr, ('hoher schwerer Topf, Holzlöffel, Küchenthermometer, ' + ('' if k in ('honigbonbon', 'malzbonbon') else 'Sieb, ') + 'Glas mit kaltem Wasser, zwei Teelöffel, Backpapier, Blechdose'),
              {'fichtenbonbon': 'Zwei Tage: der Sud zieht über Nacht, das Kochen dauert etwa 45 Minuten', 'hagebonbon': 'Zwei Tage: über Nacht einweichen, dann etwa 1 Stunde'}.get(k, 'Etwa 1 Stunde und 1 Stunde zum Auskühlen'),
              'Erst muss fast alles Wasser verdampfen, sonst bleibt das Bonbon klebrig. Und warm darf es nicht in die Dose.', HANDGRIFF())
    stufe.append(x)

with open(os.path.join(W, 'stufe7.py'), 'w', encoding='utf-8') as f:
    f.write('# -*- coding: utf-8 -*-\n"""Heilkunde Stufe 7 (noch nicht im Spiel). Erzeugt von quelle7/schreib7.py, dort ändern."""\n')
    for nm, v in [('NAME', NAME), ('EINLEITUNG', EINLEITUNG), ('TECHNIK', TECHNIK), ('STUFE', [{'k': x['k'], 'n': x['n'], 'img': f"hk7_{x['k']}_dose", 'o': x['oma'], 't': x['t']} for x in stufe])]:
        f.write(f'{nm} = {pprint.pformat(v, width=160, sort_dicts=False)}\n')
with open(os.path.join(W, 'lernen7.py'), 'w', encoding='utf-8') as f:
    f.write('# -*- coding: utf-8 -*-\n"""Je Eintrag 3 Merksätze und 3 Fragen (Frage, richtig, falsch, falsch). Erzeugt von quelle7/schreib7.py."""\n')
    f.write('LERNEN = ' + pprint.pformat({x['k']: (x['merk'], x['fragen']) for x in stufe}, width=160, sort_dicts=False) + '\n')
fehlt = {k: v for k, v in neu.items() if not vorhanden(k)}
if fehlt: 
  with open(os.path.join(H, 'Bilderliste.md'), 'w', encoding='utf-8') as f:
    f.write(f'# Neue Bilder Heilkunde Stufe 7 ({len(fehlt)}), noch nicht bestellt\nDie Schrift auf den Dosen setzt ein Skript darauf (nicht vom Bildprogramm).\n\n' + ''.join(f'- {k}: {v}\n' for k, v in fehlt.items()))
alt = set()
import glob
for x in stufe:
    d = json.load(open(os.path.join(W, 'muster/anwendungen', x['k'] + '.json'), encoding='utf-8'))
    alt |= {n for n in d['bilder'].values() if not n.startswith('hk7_') and not vorhanden(n)}
print(len(stufe), 'Rezepte;', len(fehlt), 'neue Bilder; fehlende alte:', alt)
