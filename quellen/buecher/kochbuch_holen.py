#!/usr/bin/env python3
"""Holt Gerichte (Zuschauen, Mitmachen, Aus dem Kopf) und Handgriff-Karten aus quellen/werkstatt/kochbuch/.
Karten, denen noch Bilder fehlen, bleiben draußen; nach dem Nachliefern einfach noch einmal aufrufen.
Aufruf im Hauptordner: python3 -B quellen/buecher/kochbuch_holen.py && python3 -B quellen/buecher/bauen.py"""
import json, glob, os, shutil
W = 'quellen/werkstatt/kochbuch'
# Welche Karte bei welchem Schritt (Zählung ab 0) als Knopf erscheint
ZUORDNUNG = """
quark 0:kraeuter_waschen 1:kraeuter_hacken 2:quark
kbrot 1:kraeuter_waschen,kraeuter_hacken 2:butter
buchsalat 0:kraeuter_waschen 1:salat_schleudern 2:sosse
wildsalat 1:kraeuter_waschen 3:sosse
erdquark 0:beeren_waschen 1:quark
kompott 0:beeren_waschen 3:staerke
bucheckern 1:bucheckern
maronen 0:maronen
hagetee 1:hagebutten
nsuppe 0:brennnessel 1:zwiebel 2:kartoffel_schaelen,wuerfeln 3:puerieren
ruehrei 0:pilze_putzen 1:pilze_schneiden 2:zwiebel 3:ei_aufschlagen
stockbrot 0:hefeteig 3:stockbrot 4:feuer,loeschen
kartsuppe 0:kartoffel_schaelen,wuerfeln,zwiebel 1:glasig 2:abloeschen 3:stampfen 4:kraeuter_hacken
neunsuppe 0:kraeuter_waschen 1:zwiebel,wuerfeln 2:abloeschen 4:puerieren
pilzsuppe 0:pilze_putzen,pilze_schneiden 1:anbraten 2:mehlbinden 3:abloeschen
trockensuppe 0:trockenpilze 1:abseihen 2:zwiebel,glasig
linsen 0:linsen 1:zwiebel,wuerfeln,glasig 3:garziehen
maronisuppe 0:maronen 1:maronen 2:zwiebel,glasig 4:puerieren
fliedersuppe 0:holunder 2:durchstreichen 4:staerke
gruetze 0:beeren_waschen 2:staerke 3:staerke
griess 1:griess
maibeeren 0:anwelken 1:sirup 3:beeren_waschen
apfelmus 0:apfel 2:duensten 3:stampfen
bratapfel 0:apfelstechen 1:nuesse_hacken 4:backofen
pfanne 0:pilze_putzen,pilze_schneiden 3:kraeuter_hacken
bratkart 0:pellkartoffeln 2:pilze_putzen,pilze_schneiden 3:zwiebel
puffer 0:kartoffel_schaelen,reiben 1:reiben 2:ei_aufschlagen 3:fettbrand
pfannkuchen 0:teig_ruehren,beeren_waschen 3:pfannkuchen_wenden,fettbrand
rotaugen 0:schuppen 2:panieren 3:fisch_gar
forellebutter 0:butter,kraeuter_hacken 2:panieren 3:fisch_gar
barschpfanne 0:rueckenflosse,schuppen,filetieren 1:pilze_putzen 2:zwiebel 3:panieren
parasolschnitzel 0:parasol 1:panieren 2:ei_aufschlagen 4:fettbrand
speckloewe 0:kraeuter_waschen 1:speck 2:zwiebel 3:abloeschen
hollerkuechle 1:teig_ruehren 3:ausbacken,fettbrand
pfiffnudeln 0:nudeln 1:pilze_putzen 2:zwiebel
frikadellen 1:blanchieren,kraeuter_hacken 2:hackteig 3:hackteig 4:fleisch_gar
hkuchen 0:nuesse_roesten,nuesse_mahlen 1:schaumig 2:ei_aufschlagen 3:unterheben 4:backform,staebchen
plaetzchen 0:nuesse_mahlen 1:muerbeteig 3:ausstechen 4:backofen
fladen 0:blanchieren,kraeuter_hacken 3:kugeln
sauerteig 0:sauerteig 1:sauerteig 3:laib 4:brot_klopfen
kbrotlaib 1:hefeteig 3:kraeuter_hacken,laib 4:brot_klopfen
zwetschge 0:hefeteig 3:zwetschge 4:backofen
honigkuchen 0:honig_butter 2:backform 3:staebchen
quiche 0:muerbeteig 1:pilze_putzen,pilze_schneiden 2:backform 3:backofen
pstrudel 0:pilze_schneiden 2:strudel_rollen 3:backofen
astrudel 0:apfel 1:strudel_ziehen 2:strudel_rollen 3:backofen
dampfnudel 0:hefeteig 1:kugeln 3:holunder
eichelbrot 0:eicheln 1:eicheln 2:eicheln 3:hefeteig,laib
forelleblau 3:garziehen 4:fisch_gar
barschteig 0:rueckenflosse 1:filetieren,graeten 2:teig_ruehren 4:ausbacken,fettbrand
salzkruste 2:ei_trennen 4:fisch_gar,backofen
fischblatt 0:blanchieren 3:paeckchen 4:glut_garen,fisch_gar
fischsuppe 0:schuppen,filetieren 2:abseihen,abschaeumen 3:garziehen
hechtkl 0:filetieren,graeten 3:kloesschen,garziehen 4:blanchieren
huhnpilz 0:pilze_putzen,pilze_schneiden 1:fleisch_wuerfeln,anbraten 3:abloeschen 4:fleisch_gar
rindgulasch 0:fleisch_wuerfeln,anbraten 2:abloeschen 4:pilze_putzen
hackbraten 0:hackteig 2:hackteig 3:laib 4:fleisch_gar,backofen
schweinebraten 0:einreiben 1:anbraten 3:begiessen,backofen 4:bratensosse
rehgulasch 0:fleisch_parieren,fleisch_wuerfeln 1:anbraten 2:mehlbinden
sauerbraten 0:beize 1:beize 2:anbraten 4:bratensosse
"""

def bild(n):
    z = f'img/motive/{n}.webp'
    q = f'{W}/motive/{n}.webp'
    if os.path.exists(q) and not os.path.exists(z):
        shutil.copy(q, z)
    return os.path.exists(z)

K, alle, spaeter = [], set(), []
for f in sorted(glob.glob(f'{W}/handgriffe/[0-9]*.json')):
    c = json.load(open(f, encoding='utf-8'))
    alle.add(c['schluessel'])
    for b in c['bilder']:
        b.pop('motiv', None)
    if all([bild(b['bild']) for b in c['bilder']]):
        K.append(c)
    else:
        spaeter.append(c['name'])
da = {c['schluessel'] for c in K}

for zeile in ZUORDNUNG.strip().split('\n'):
    k, *teile = zeile.split()
    d = json.load(open(f'{W}/muster/gerichte/{k}.json', encoding='utf-8'))
    for t in teile:
        i, karten = t.split(':')
        namen = karten.split(',')
        assert not set(namen) - alle, (k, set(namen) - alle)
        s = d['schritte'][int(i)]
        L = [n for n in namen if n in da]
        if L and not s.get('hg'):
            s['hg'] = L
    if not any(s.get('hg') in (1, True) for s in d['schritte']):
        d.pop('handgriff', None)
    for n in d['bilder'].values():
        assert bild(n), (k, n)
    if d.get('handgriff'):
        for n, _ in d['handgriff']['bilder']:
            assert d['bilder'].get(n), (k, n)
    json.dump(d, open(f'quellen/buecher/anwendungen/{k}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

json.dump(K, open('quellen/buecher/handgriffe/karten.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(K), 'Karten, noch ohne Bilder:', spaeter)
