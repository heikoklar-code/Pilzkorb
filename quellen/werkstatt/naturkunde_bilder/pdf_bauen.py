import base64,io,sys
from PIL import Image
sys.dont_write_bytecode=True
import re
NAMEN=r'(?:Falsche[rn]? (?:Pfifferling\w{0,2})|(?:[\wÄÖÜäöüß]+-)?\w*(?:[Ss]teinpilz(?:es|en|e)?|[Pp]fifferling(?:s|en|e)?|[Mm]aronenröhrling(?:s|en|e)?|Marone(?:n)?|Braunkappe(?:n)?|[Ff]liegenpilz(?:es|en|e)?|Pantherpilz(?:es)?|Perlpilz(?:es|e)?|Kaiserling|Parasol|[Kk]nollenblätterpilz(?:es|en|e)?|Gallenröhrling(?:s|en|e)?|Satansröhrling|Raukopf(?:-Pilze)?|Ölbaumpilz|[Cc]hampignons?|[Bb]ovist(?:e)?|Gifthäubling|Giftschirmling(?:e|en)?|Träuschling|Rotkappe))(?![\wäöüß-])'
E='<svg class="z" viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="#2e7d32"/><path d="M28 22v17q0 9 9 9t9-9V22M37 22v56M67 78V22q-12 8-11 34h11" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>';G='<span class="z g">☠</span>';U='<span class="z u">✖</span>'
def zeichen(n):
    if re.search(r'Falsche|Gallenröhr',n): return U
    if re.search(r'[Ff]liegenpilz|Panther|[Kk]nollenblätter|Satans|Raukopf|Ölbaum|Gift',n): return G
    return E
def M(t): return re.sub(NAMEN,lambda m:m.group(0)+'\u2060'+zeichen(m.group(0)),t)
sys.path.insert(0,'/home/user/pilzkorb/quellen/wissen'); import bauen as b
C={'steinpilz_3':'Links: Steinpilz (helles Netz, gelbliche Röhren) · Rechts: Gallenröhrling (dunkles Netz, rosa Röhren)',
'steinpilz_7':'Links: Fichten-Steinpilz · Rechts: Sommer-Steinpilz',
'pfifferling_3':'Links: Echter Pfifferling · Rechts: Falscher Pfifferling',
'pfifferling_7':'Links: Echter Pfifferling · Mitte: Blasser Pfifferling · Rechts: Amethyst-Pfifferling',
'maronenroehrling_3':'Links: Maronenröhrling · Mitte: Steinpilz · Rechts: Gallenröhrling',
'fliegenpilz_3':'Links: Pantherpilz · Rechts: Perlpilz',
'fliegenpilz_7':'Links: Königsfliegenpilz · Rechts: Parasol',
'knollenblaetterpilz_3':'Links: Wiesenchampignon (rosa Lamellen) · Rechts: Grüner Knollenblätterpilz (weiße Lamellen)',
'knollenblaetterpilz_6':'Links: junger Knollenblätterpilz · Rechts: junger Bovist'}
N={}
NEU={'steinpilz_3','steinpilz_7','maronenroehrling_3','maronenroehrling_5','knollenblaetterpilz_7'}
MAP={'maronenroehrling_5':'maronenroehrling_6','maronenroehrling_6':'maronenroehrling_7','maronenroehrling_7':'maronenroehrling_5'}
def img(k):
    k=MAP.get(k,k)
    a=Image.open(f'/mnt/project-files/naturkunde/bilder/Serie{ {'pfifferling_3':405,'fliegenpilz_3':406,'maronenroehrling_4':406}.get(k,396 if k in NEU else 392)}/nk_{k}.png').convert('RGBA').resize((520,520),Image.LANCZOS); bg=Image.new('RGB',a.size,(255,255,255)); bg.paste(a,(0,0),a); a=bg
    o=io.BytesIO(); a.save(o,'JPEG',quality=84); return 'data:image/jpeg;base64,'+base64.b64encode(o.getvalue()).decode()
h=['''<!DOCTYPE html><meta charset="utf-8"><style>body{font-family:'Liberation Serif',serif;margin:0;color:#2b2b2b}
h1{font-size:17pt;margin:0 0 8px;break-before:page}h1:first-of-type{break-before:auto}.s{display:flex;gap:14px;align-items:center;border:2px solid #8a6a3a;border-radius:10px;padding:10px 14px;margin:0 0 10px;min-height:74mm;break-inside:avoid}
figure{margin:0;width:70mm;flex:none}figcaption{font-size:9.5pt;text-align:center;color:#6b4a1f;line-height:1.25}.s img{width:70mm;height:70mm;flex:none}h2{font-size:12pt;color:#6b4a1f;margin:0 0 6px}p{font-size:11pt;line-height:1.3;margin:0 0 6px}.z{display:inline-block;width:1.15em;height:1.15em;line-height:1.15em;border-radius:50%;text-align:center;color:#fff;font:bold .72em/1.6em "DejaVu Sans";width:1.6em;height:1.6em;margin:0 1px 0 2px;vertical-align:.12em;font-style:normal}.e{background:#2e7d32}.g{background:#b71c1c}.u{background:#8d6e63}.leg{font-size:10pt;margin:0 0 8px}svg.z{width:1.2em;height:1.2em;vertical-align:-.22em;margin:0 1px 0 2px}p.f{color:#a3261a;font-style:italic}</style>''']
for art,name in [('steinpilz','Steinpilz'),('pfifferling','Pfifferling'),('maronenroehrling','Maronenröhrling'),('fliegenpilz','Fliegenpilz'),('knollenblaetterpilz','Knollenblätterpilz')]:
    p=b.lies(art)
    nutz='Nutzen und Helfen' if art in('fliegenpilz','knollenblaetterpilz') else 'Nutzen und Verarbeiten'
    T=['Neuling · Erkennen und Sicherheit','Lehrling · Wo und wann','Geselle · Sicher unterscheiden','Wandergeselle · Zusammenhänge','Meister · '+nutz,'Altmeister · Überliefertes','Hüter des Wissens · Bewahren und Weitergeben']
    h.append(f'<h1>{M(name)}</h1><p class="leg">{E} essbar (immer gut gegart) &nbsp; {G} giftig &nbsp; {U} ungenießbar oder nicht empfehlenswert</p>')
    for i,s in enumerate(p['s']):
        k=f'{art}_{i+1}'
        h.append(f'<div class="s"><figure><img src="{img(k)}">'+(f'<figcaption>{M(C[k])}</figcaption>' if k in C else '')+f'</figure><div><h2>Stufe {i+1} · {T[i]}</h2>'+''.join(f'<p>{n+1}. {M(x["t"])}</p>' for n,x in enumerate(s))+(f'<p class="f">Fehler im Bild: {N[k]}</p>' if k in N else '')+'</div></div>')
open('m.html','w').write(''.join(h))
