import base64,io,sys
from PIL import Image
sys.dont_write_bytecode=True
import re
NAMEN=r'(?:Falsche[rn]? (?:Pfifferling\w{0,2})|(?:[\wÄÖÜäöüß]+-)?\w*(?:[Ss]teinpilz(?:es|en|e)?|[Pp]fifferling(?:s|en|e)?|[Mm]aronenröhrling(?:s|en|e)?|Marone(?:n)?|Gallenröhrling(?:s|en|e)?|Satansröhrling|Rauk(?:o|ö)pf(?:es|e)?(?:-Gift)?|[Kk]nollenblätterpilz(?:es|en|e)?|[Ss]toppelpilz(?:es|en|e)?|Korkstachelinge|Semmelporlinge?|Glucke(?:n)?|Koralle(?:n)?|[Ss]chirmling(?:s|en|e)?|Parasol(?:s|en|e|hüte)?|Hallimasch|Chlorophyllum molybdites))(?![\wäöüß-])'
E='<svg class="z" viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="#2e7d32"/><path d="M28 22v17q0 9 9 9t9-9V22M37 22v56M67 78V22q-12 8-11 34h11" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>';G='<span class="z g">☠</span>';U='<span class="z u">✖</span>'
def zeichen(n,vor):
    if re.search(r'Gallenröhr|Korkstach|Semmelporl',n): return U
    if re.search(r'Bauchweh|Gift|[Kk]nollenblätter|Rauk|molybdites|Garten-Safran',n): return G
    if re.search(r'Koralle|Safranschirm',n): return U
    if re.search(r'^[Ss]chirmling',n): return G
    return E
def M(t): return re.sub(NAMEN,lambda m: m.group(0) if m.string[m.end():].startswith(' im Meer') else m.group(0)+'\u2060'+zeichen(m.group(0),m.string[:m.start()]),t)
sys.path.insert(0,'/home/user/pilzkorb/quellen/wissen'); import bauen as b
C={'gallenroehrling_1':'Links: jung, Röhren noch hell · Mitte und rechts: älter, Röhren altrosa',
'gallenroehrling_4':'Links: älter, Röhren altrosa · Rechts: jung, Röhren noch hell',
'gallenroehrling_2':'Links: Gallenröhrling · Rechts: Steinpilz',
'gallenroehrling_3':'Links: Steinpilz · Mitte: Gallenröhrling · Rechts: Maronenröhrling',
'gallenroehrling_6':'Links: Gallenröhrling · Rechts: Grüner Knollenblätterpilz',
'raukopf_2':'Ein Raukopf mitten zwischen Pfifferlingen',
'raukopf_3':'Links: Echter Pfifferling (Leisten) · Rechts: Raukopf (Lamellen)',
'semmelstoppelpilz_3':'Links: Semmelstoppelpilz (Stacheln) · Rechts: Pfifferling (Leisten)',
'semmelstoppelpilz_6':'Weißer Stoppelpilz (gefährdet, bleibt stehen)',
'semmelstoppelpilz_7':'Links: Semmelstoppelpilz · Rechts: Genabelter Stoppelpilz',
'krause_glucke_3':'Links: Krause Glucke · Rechts: Koralle (Ziegenbart)',
'krause_glucke_6':'Links: junge Glucke · Rechts: alte Glucke',
'parasol_3':'Links: Parasol · Rechts: Garten-Safranschirmling'}
N={}
def img(k):
    a=Image.open(f'/mnt/project-files/naturkunde/bilder/Serie416{'_rosa' if k[:-2]=='gallenroehrling' and k[-1]!='7' else ''}/nk_{k}.png').convert('RGBA').resize((520,520),Image.LANCZOS); bg=Image.new('RGB',a.size,(255,255,255)); bg.paste(a,(0,0),a); a=bg
    o=io.BytesIO(); a.save(o,'JPEG',quality=84); return 'data:image/jpeg;base64,'+base64.b64encode(o.getvalue()).decode()
h=['''<!DOCTYPE html><meta charset="utf-8"><style>body{font-family:'Liberation Serif',serif;margin:0;color:#2b2b2b}
h1{font-size:17pt;margin:0 0 8px;break-before:page}h1:first-of-type{break-before:auto}.s{display:flex;gap:14px;align-items:center;border:2px solid #8a6a3a;border-radius:10px;padding:10px 14px;margin:0 0 10px;min-height:74mm;break-inside:avoid}
figure{margin:0;width:70mm;flex:none}figcaption{font-size:9.5pt;text-align:center;color:#6b4a1f;line-height:1.25}.s img{width:70mm;height:70mm;flex:none}h2{font-size:12pt;color:#6b4a1f;margin:0 0 6px}p{font-size:11pt;line-height:1.3;margin:0 0 6px}.z{display:inline-block;width:1.15em;height:1.15em;line-height:1.15em;border-radius:50%;text-align:center;color:#fff;font:bold .72em/1.6em "DejaVu Sans";width:1.6em;height:1.6em;margin:0 1px 0 2px;vertical-align:.12em;font-style:normal}.e{background:#2e7d32}.g{background:#b71c1c}.u{background:#8d6e63}.leg{font-size:10pt;margin:0 0 8px}svg.z{width:1.2em;height:1.2em;vertical-align:-.22em;margin:0 1px 0 2px}p.f{color:#a3261a;font-style:italic}</style>''']
for art,name in [('gallenroehrling','Gallenröhrling'),('raukopf','Orangefuchsiger Raukopf'),('semmelstoppelpilz','Semmelstoppelpilz'),('krause_glucke','Krause Glucke'),('parasol','Parasol')]:
    p=b.lies(art)
    T=['Neuling · Erkennen und Sicherheit','Lehrling · Wo und wann','Geselle · Sicher unterscheiden','Wandergeselle · Zusammenhänge','Meister · '+('Schutz und Erste Hilfe' if art=='raukopf' else 'Nutzen und Verarbeiten'),'Altmeister · Überliefertes','Hüter des Wissens · Bewahren und Weitergeben']
    h.append(f'<h1>{M(name)}</h1><p class="leg">{E} essbar (immer gut gegart) &nbsp; {G} giftig &nbsp; {U} ungenießbar oder nicht empfehlenswert</p>')
    for i,s in enumerate(p['s']):
        k=f'{art}_{i+1}'
        h.append(f'<div class="s"><figure><img src="{img(k)}">'+(f'<figcaption>{M(C[k])}</figcaption>' if k in C else '')+f'</figure><div><h2>Stufe {i+1} · {T[i]}</h2>'+''.join(f'<p>{n+1}. {M(x["t"])}</p>' for n,x in enumerate(s))+(f'<p class="f">Fehler im Bild: {N[k]}</p>' if k in N else '')+'</div></div>')
open('m.html','w').write(''.join(h))
