#!/usr/bin/env python3
"""Baut entwurf.html: Entwurf für die Räume in Omas Haus (nur Vorschlag, nicht im Spiel).
Hintergründe: bild/<raum>.webp (Serie 159). Aufruf: python3 entwurf.py ; dann
entwurf.html?raum=stube|kueche|vorrat|kraeuter|markt öffnen."""
M='../../../img/motive/'
def bild(n,x,b,h,z=2):  # x = Mitte, b = Unterkante, h = Größe in Pixeln (Bühne 844x390)
    return f'<img class="o" src="{M}{n}.webp" style="left:{x-h/2}px;bottom:{b}px;width:{h}px;height:{h}px;z-index:{z}">'
def schild(t,x,y): return f'<b class="s" style="left:{x}px;top:{y}px">{t}</b>'
R={
'stube':('Gute Stube',
  bild('oma_sitzend',105,8,262,3)+bild('opa',772,8,285,3)+bild('henkelkorb',300,88,100,5)+bild('wissensbuch',428,92,84,5)+bild('teetasse_honig',540,94,60,5)+bild('hauskatze',672,2,92,5)
  +schild('Quiz bei Oma',48,128)+schild('Korb zeigen',252,314)+schild('Lernen',398,314)+schild('Opa erzählt',700,74)+schild('Tiere am Fenster',150,62)),
'kueche':('Küche',
  bild('oma_kocht',650,138,188,2)+bild('buch_kochbuch',775,126,78,5)+bild('kraeuterquark',574,128,56,5)
  +schild('Am Herd kochen',52,196)+schild('Kochbuch',732,276)),
'vorrat':('Vorratskammer',
  schild('Dein Vorrat',70,150)+schild('Haltbar machen',356,200)),
'kraeuter':('Kräuterapotheke',
  bild('oma_kraeuter',215,6,268,3)+bild('buch_heilkunde',560,126,70,5)
  +schild('Kräuterschrank',30,110)+schild('Tees und Salben',682,108)+schild('Heilkunde-Buch',500,278)),
'markt':('Marktstand',
  bild('honigglas',258,156,66,5)+bild('einweckglas',324,154,74,5)+bild('holundergelee',390,156,64,5)+bild('seife_kraeuter',462,152,82,5)+bild('eierkorb',540,152,84,5)+bild('pilzkorb_luftig',614,152,82,5)
  +bild('sackkarre',80,14,130,5)+bild('geldbeutel',766,22,92,5)
  +schild('Meine Waren verkaufen',332,290)+schild('Waren kaufen',30,240)+schild('Ausrüstung kaufen',686,276)),
}
btn=''.join(f'<a data-r="{k}" href="?raum={k}">{v[0]}</a>' for k,v in R.items())
css='''*{box-sizing:border-box;margin:0;padding:0}body{font-family:sans-serif;background:#000;overflow:hidden}
.r{position:relative;width:844px;height:390px;overflow:hidden;display:none}.r>*{position:absolute}
.bg{left:0;top:0;width:844px;height:390px;object-fit:cover}
.o{object-fit:contain;filter:drop-shadow(0 6px 5px rgba(0,0,0,.5))}
b.s{z-index:7;background:#fbf0da;border:2px solid #c8642a;border-radius:14px;padding:3px 10px;font-size:14px;color:#3a2410;white-space:nowrap;box-shadow:0 3px 8px rgba(0,0,0,.4)}
nav{position:fixed;left:0;top:0;width:844px;display:flex;gap:6px;padding:6px 8px;z-index:20}
nav a{background:#fbf0da;color:#3a2410;border:2px solid #8a5a32;border-radius:12px;padding:5px 12px;font-weight:700;font-size:14px;text-decoration:none}
nav a.on{background:#c8642a;color:#fff;border-color:#fff3d6}nav .z{margin-left:auto}'''
html=f'<!DOCTYPE html><meta charset="utf-8"><title>Entwurf Räume</title><style>{css}</style><nav>{btn}<a class="z" href="#">Zurück zur Karte</a></nav>'
for k,(n,inhalt) in R.items():
    html+=f'<div class="r" id="{k}"><img class="bg" src="bild/{k}.webp">{inhalt}</div>'
html+="<script>const k=new URLSearchParams(location.search).get('raum')||'stube';document.getElementById(k).style.display='block';document.querySelector('[data-r='+k+']').className='on'</script>"
open('entwurf.html','w',encoding='utf-8').write(html)
