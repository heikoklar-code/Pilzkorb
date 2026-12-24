# Baut eine Vorschau-Seite mit eingebetteten Bildern. Aufruf: python3 quellen/werkstatt/heilkunde/vorschau.py ZIEL.html
import base64, html, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from stufe5 import NAME, EINLEITUNG, STUFE
from lernen5 import LERNEN
def img(n):
    p = os.path.join(H, '..', '..', '..', 'img', 'motive', n + '.webp')
    return '<img alt="" src="data:image/webp;base64,%s">' % base64.b64encode(open(p, 'rb').read()).decode()
e = html.escape
def lernen(k):
    merk, fragen = LERNEN[k]
    h = '<h3>Das merkst du dir</h3><ul>' + ''.join(f'<li>{e(m)}</li>' for m in merk) + '</ul><h3>Kannst du es schon?</h3>'
    for i, (q, *a) in enumerate(fragen):
        # richtige Antwort wandert, im Spiel wird gemischt
        zeig = a[-i:] + a[:-i] if i else a
        h += f'<p><b>{e(q)}</b></p>' + ''.join(f'<button type="button" data-r="{int(t == a[0])}">{e(t)}</button>' for t in zeig)
    return h
o = ['<!DOCTYPE html><html lang="de"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Heilkunde Stufe 5</title>',
     '<style>body{background:#f4ecd8;color:#3a2c1a;font:18px/1.55 Georgia,serif;max-width:40em;margin:0 auto;padding:1em}h1,h2{line-height:1.2}section{background:#fffaf0;border-radius:12px;padding:.5em 1.2em;margin:1.5em 0}.b{display:flex;gap:8px}.b img{width:32%;height:auto}button{display:block;width:100%;text-align:left;font:inherit;margin:.3em 0;padding:.5em .8em;border:1px solid #c9b48a;border-radius:8px;background:#fff;cursor:pointer}button.ja{background:#cfe8b8}button.nein{background:#f2c4b8}</style>',
     f'<h1>Heilkunde, Stufe 5: {e(NAME)}</h1>'] + [f'<p>{e(t)}</p>' for t in EINLEITUNG]
for x in STUFE:
    o.append(f"<section><h2>{e(x['n'])}</h2><div class='b'>{''.join(map(img, x['bilder']))}</div>" + ''.join(f'<p>{e(t)}</p>' for t in x['t']) + lernen(x['k']) + '</section>')
o.append("<script>document.addEventListener('click',e=>{const b=e.target.closest('button[data-r]');if(b)b.className=b.dataset.r==='1'?'ja':'nein'})</script>")
open(sys.argv[1], 'w', encoding='utf-8').write(''.join(o))
