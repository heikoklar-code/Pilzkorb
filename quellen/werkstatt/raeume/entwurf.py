#!/usr/bin/env python3
"""Baut entwurf.html: Entwurf für die Räume in Omas Haus (nur Vorschlag, nicht im Spiel).
Aufruf: python3 entwurf.py ; dann entwurf.html?raum=stube|kueche|vorrat|kraeuter|markt öffnen."""
M='../../../img/motive/'
def bild(n,x,b,h,z=2,extra=''):  # x = Mitte, b = Unterkante, h = Größe in Pixeln (Bühne 844x390)
    return f'<img src="{M}{n}.webp" style="left:{x-h/2}px;bottom:{b}px;width:{h}px;height:{h}px;z-index:{z};{extra}">'
def schild(t,x,y): return f'<b class="s" style="left:{x}px;top:{y}px">{t}</b>'
kamin='''<svg style="left:300px;top:44px;z-index:1" width="244" height="252" viewBox="0 0 244 252"><path d="M34 0H210V96H34Z" fill="#8d8378"/><g stroke="#6f665c" stroke-width="3" fill="none"><path d="M34 32H210M34 64H210M80 0V32M150 0V32M60 32V64M120 32V64M178 32V64M90 64V96M160 64V96"/></g><rect x="6" y="92" width="232" height="22" rx="4" fill="#6b4020"/><path d="M22 114H222V252H22Z" fill="#9b9084"/><path d="M50 252V170Q122 108 194 170V252Z" fill="#1e120b"/><ellipse cx="122" cy="228" rx="66" ry="38" fill="#ff8a1e" opacity=".35"/><path d="M84 236Q76 196 104 176Q102 204 118 206Q112 170 134 150Q134 184 156 196Q176 214 160 236Z" fill="#f0661a"/><path d="M100 236Q98 214 114 200Q116 222 128 220Q128 200 140 192Q154 214 144 236Z" fill="#ffc53a"/><rect x="72" y="230" width="100" height="13" rx="6" fill="#5a3216" transform="rotate(6 122 236)"/><rect x="72" y="230" width="100" height="13" rx="6" fill="#70421f" transform="rotate(-6 122 236)"/></svg>'''
def tisch(x,y,w): return f'<svg style="left:{x}px;top:{y}px;z-index:4" width="{w}" height="120" viewBox="0 0 300 120" preserveAspectRatio="none"><path d="M26 30H44L40 120H22ZM256 30H274L278 120H260Z" fill="#5c3517"/><path d="M14 6H286L300 30H0Z" fill="#a86c36"/><rect y="30" width="300" height="12" rx="3" fill="#7c4a22"/></svg>'
def fenster(x,y): return f'<svg style="left:{x}px;top:{y}px;z-index:1" width="120" height="104" viewBox="0 0 120 104"><rect x="4" y="4" width="112" height="94" fill="#bcd6ee" stroke="#7a4a22" stroke-width="8"/><path d="M8 74Q40 52 66 72Q90 56 112 70V94H8Z" fill="#eef4f8"/><path d="M28 80l10-30 10 30ZM84 82l12-36 12 36Z" fill="#3e5c41"/><path d="M60 8V94M8 50H112" stroke="#7a4a22" stroke-width="5"/><path d="M0 0H30Q26 46 2 70ZM120 0H90Q94 46 118 70Z" fill="#b8473a"/></svg>'
def brett(x,y,w,z=1): return f'<i style="left:{x}px;top:{y}px;width:{w}px;height:10px;background:#6b4020;box-shadow:0 5px 6px rgba(0,0,0,.35);z-index:{z}"></i>'
def markise(x,y,w,n=10):
    s=w/n
    f=''.join(f'<path d="M{i*s} 0H{(i+1)*s}V44Q{(i+.5)*s} 66 {i*s} 44Z" fill="{"#b8473a" if i%2==0 else "#f6ead0"}"/>' for i in range(n))
    return f'<svg style="left:{x}px;top:{y}px;z-index:3" width="{w}" height="58">{f}</svg>'
def balken(x,y,w,h,f='#7c4a22',z=2): return f'<i style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{f};border-radius:3px;z-index:{z}"></i>'
markt=(balken(132,70,14,290)+balken(652,70,14,290)+markise(108,46,582)
  +balken(118,236,562,16,'#a86c36',4)+balken(128,252,542,108,'repeating-linear-gradient(90deg,#8a5a32 0 52px,#6b4020 52px 56px)',3)
  +bild('honigglas',196,148,78,5)+bild('einweckglas',272,146,86,5)+bild('holundergelee',350,148,76,5)+bild('seife_kraeuter',436,144,92,5)+bild('eierkorb',528,142,96,5)+bild('pilzkorb_luftig',614,144,92,5)
  +bild('kraeuterbuendel',222,218,90,2)
  +bild('geldbeutel',752,40,92,5)+bild('sackkarre',66,34,128,5)
  +schild('Meine Waren verkaufen',310,268)+schild('Waren kaufen',24,238)+schild('Ausrüstung kaufen',684,266))
R={
'stube':('Gute Stube','#c9a574','#8a5a32',
  kamin+fenster(44,74)+bild('oma_sitzend',236,44,232,3)+tisch(150,262,330)+bild('henkelkorb',300,104,82,5)+bild('wissensbuch',384,108,70,5)+bild('teetasse_honig',442,110,52,5)
  +bild('opa',640,44,236,3)+bild('petroleumlampe',420,235,56,2)+bild('hauskatze',545,30,96,5,'')+bild('brotkorb',190,108,56,5)
  +schild('Korb zeigen',268,296)+schild('Lernen',366,296)+schild('Quiz bei Oma',62,200)+schild('Opa erzählt',598,76)+schild('Tiere am Fenster',42,52)),
'kueche':('Küche','#d9c29a','#9a6a3e',
  fenster(360,66)+bild('kuechenherd_feuer',160,50,250,2)+bild('oma_kocht',600,86,240,2)+tisch(440,262,340)+brett(40,96,240)
  +bild('emaille_kanne',80,284,70)+bild('steinguttopf',160,284,70)+bild('kraeutersalz',236,284,58)+bild('buch_kochbuch',726,108,82,5)+bild('kraeuterquark',482,108,60,5)+bild('kraeuterbuendel',765,240,104)
  +schild('Kochbuch',690,296)+schild('Am Herd kochen',108,138)),
'vorrat':('Vorratskammer','#a98a66','#6e5a48',
  brett(40,166,520)+brett(40,268,520)+bild('vorratsregal',690,40,270,2)
  +bild('einweckglas',100,224,86)+bild('heidel_glas',200,224,80)+bild('honigglas',300,224,76)+bild('sauerkraut_topf',405,222,92)+bild('saft_regal',510,222,90)
  +bild('fass_holz',110,34,130,3)+bild('leinsamensack',240,36,96,3)+bild('eierkorb',346,36,92,3)+bild('marktkorb',470,34,116,3)+bild('petroleumlampe',600,262,70)
  +schild('Dein Vorrat',210,82)+schild('Haltbar machen',640,70)),
'kraeuter':('Kräuterapotheke','#b9b58c','#7d5c3c',
  fenster(362,72)+bild('kraeuterschrank',150,44,262,2)+bild('apotheke_regal',700,44,262,2)+brett(250,60,350)+bild('kraeuter_trocknen',300,238,110)+bild('kraeuterbuendel',548,234,116)
  +bild('oma_kraeuter',304,44,224,3)+tisch(380,266,220)+bild('moerser',440,104,66,5)+bild('buch_heilkunde',530,104,76,5)
  +schild('Heilkunde-Buch',488,296)+schild('Tees und Salben',644,84)+schild('Kräuterschrank',92,84)),
  'markt':('Marktstand','#bcd9ee','#9d968a',markt),
}
btn=''.join(f'<a data-r="{k}" href="?raum={k}">{v[0]}</a>' for k,v in R.items())
css='''*{box-sizing:border-box;margin:0;padding:0}body{font-family:sans-serif;background:#000;overflow:hidden}
.r{position:relative;width:844px;height:390px;overflow:hidden;display:none}.r>*{position:absolute}
.r img{object-fit:contain;filter:drop-shadow(0 5px 4px rgba(0,0,0,.35))}
.w{inset:0 0 92px 0}.f{left:0;right:0;bottom:0;height:92px;border-top:8px solid #5c3a1e}
b.s{z-index:7;background:#fbf0da;border:2px solid #c8642a;border-radius:14px;padding:3px 10px;font-size:14px;color:#3a2410;white-space:nowrap;box-shadow:0 3px 8px rgba(0,0,0,.3)}
nav{position:fixed;left:0;top:0;width:844px;display:flex;gap:6px;padding:6px 8px;z-index:20}
nav a{background:#fbf0da;color:#3a2410;border:2px solid #8a5a32;border-radius:12px;padding:5px 12px;font-weight:700;font-size:14px;text-decoration:none}
nav a.on{background:#c8642a;color:#fff;border-color:#fff3d6}nav .z{margin-left:auto}'''
html=f'<!DOCTYPE html><meta charset="utf-8"><title>Entwurf Räume</title><style>{css}</style><nav>{btn}<a class="z" href="#">Zurück zur Karte</a></nav>'
for k,(n,wand,boden,inhalt) in R.items():
    h=f'<div class="r" id="{k}"><div class="w" style="background:radial-gradient(ellipse at 50% 70%,rgba(255,200,110,.35),rgba(40,20,5,.45)),repeating-linear-gradient(90deg,transparent 0 58px,rgba(0,0,0,.07) 58px 61px),{wand}"></div><div class="f" style="background:repeating-linear-gradient(0deg,rgba(0,0,0,.18) 0 2px,transparent 2px 22px),{boden}"></div>{inhalt}</div>'
    if k=='markt': h=f'<div class="r" id="{k}"><div class="w" style="background:linear-gradient(#a9cdea,#e9f2f6)"></div><div class="f" style="background:radial-gradient(circle at 12px 10px,#b9b2a4 9px,transparent 10px) 0 0/26px 20px,{boden}"></div>{inhalt}</div>'
    html+=h
html+="<script>const k=new URLSearchParams(location.search).get('raum')||'stube';document.getElementById(k).style.display='block';document.querySelector('[data-r='+k+']').className='on'</script>"
open('entwurf.html','w',encoding='utf-8').write(html)
