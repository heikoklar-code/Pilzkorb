# Lese-Seite Stufe 7 (Texte, Merksätze, Fragen). Aufruf: python3 -B leseseite.py ZIEL.html
import base64, html, os, sys
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); sys.path[:0] = [H, W]
from daten7 import TECHNIK, R, EIBISCH, QUELLEN
from stufe7 import NAME, EINLEITUNG, STUFE
from lernen7 import LERNEN
e = html.escape
pflanze = {x['k']: x['bild'] for x in R + [EIBISCH]}
def img(n):
    p = os.path.join(W, '..', '..', '..', 'img', 'motive', n + '.webp')
    return '<img alt="" src="data:image/webp;base64,%s">' % base64.b64encode(open(p, 'rb').read()).decode() if os.path.exists(p) else ''
o = ['<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Heilkunde Stufe 7: Bonbons</title><meta name="claude:search" content="Lesefassung der Heilkunde Stufe 7: Kräuterbonbons und Pastillen selber machen, mit Grundtechnik, zwölf Rezepten, Merksätzen und antippbaren Quizfragen.">',
 '<style>body{background:#f4ecd8;color:#3a2c1a;font:18px/1.55 Georgia,serif;max-width:40em;margin:0 auto;padding:1em}h1,h2{line-height:1.2;color:#8a3f14}h3{font-size:1em;margin-bottom:.2em}section{border:2px solid #c8a878;border-radius:14px;padding:.2em 1.1em 1em;margin:1.4em 0}img{width:150px;max-width:40%;float:right}button{display:block;width:100%;text-align:left;font:inherit;margin:.3em 0;padding:.4em .8em;border:2px solid #c9b48a;border-radius:10px;background:none;color:inherit;cursor:pointer}button.ja{border-color:#4f8a2f;background:#dcebc8}button.nein{border-color:#b4452a;background:#f2c4b8}a{color:#8a3f14}</style></head><body>',
 f'<h1>Heilkunde, Stufe 7: {e(NAME)}</h1>'] + [f'<p>{e(t)}</p>' for t in EINLEITUNG]
o.append('<section><h2>Zuerst die Grundtechnik</h2>' + ''.join(f'<h3>{e(a)}</h3><p>{e(b)}</p>' for a, b in TECHNIK) + '</section>')
for i, x in enumerate(STUFE, 1):
    merk, fragen = LERNEN[x['k']]
    h = f"<section><h2>{i}. {e(x['n'])}</h2>{img(pflanze[x['k']])}<p><i>Oma: „{e(x['o'])}“</i></p>" + ''.join(f'<p>{e(t)}</p>' for t in x['t'])
    h += '<h3>Das merkst du dir</h3><ul>' + ''.join(f'<li>{e(m)}</li>' for m in merk) + '</ul><h3>Kannst du es schon?</h3>'
    for j, (q, *a) in enumerate(fragen):
        d = (i + j) % 3
        h += f'<p><b>{e(q)}</b></p>' + ''.join(f'<button data-r="{int(t == a[0])}">{e(t)}</button>' for t in a[d:] + a[:d])
    o.append(h + '</section>')
o.append('<section><h2>Nachgeprüft bei</h2><ul>' + ''.join(f'<li><a href="{u}">{e(n)}</a></li>' for n, u in QUELLEN) + '</ul></section>')
o.append("<script>document.addEventListener('click',e=>{const b=e.target.closest('button[data-r]');if(b)b.className=b.dataset.r==='1'?'ja':'nein'})</script></body></html>")
open(sys.argv[1], 'w', encoding='utf-8').write(''.join(o))
