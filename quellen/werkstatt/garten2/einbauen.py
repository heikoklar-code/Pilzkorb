#!/usr/bin/env python3
"""Garten Stufe 2 und Marktverkauf in index.html einbauen.  Aufruf: python3 einbauen.py /pfad/zu/index.html
Ersetzt nur genau benannte Stellen und bricht ab, wenn eine fehlt oder öfter vorkommt."""
import sys, pathlib
ziel = pathlib.Path(sys.argv[1]); hier = pathlib.Path(__file__).parent
s = ziel.read_text(encoding='utf-8')
if 'const lehreBereit=' in s: sys.exit('Schon eingebaut.')
def eins(alt, neu, n=1):
    global s
    if s.count(alt) != n: sys.exit(f'Stelle passt nicht ({s.count(alt)}× statt {n}): {alt[:70]}')
    s = s.replace(alt, neu)
eins("const beete=()=>st.beet=st.beet||[null,null,null,null];",
     "const beete=()=>{const B=st.beet=st.beet||[null,null,null,null];if(st.gart&&st.gart.lj>2&&B.length<5)B.push(null);return B};")
eins("frei=[0,1,2,3].filter(i=>!B[i])", "frei=B.map((x,i)=>i).filter(i=>!B[i])", 2)
eins("B[i]=b;save();beep(440,.1);gartenZeig(", "lehreSetzen(b,k,txt);B[i]=b;save();beep(440,.1);gartenZeig(")
eins("if(saatgut){menge=Math.max(1,menge-1);st.saat++}", "if(saatgut){menge=Math.max(1,menge-1);st.saat++;lehreSaat(b.p)}")
eins("B[i]=null;G.vor[i]=b.p;", "lehreErnte(b);B[i]=null;G.vor[i]=b.p;")
eins("if(ok){beete().forEach(b=>{if(b&&!reif(b))b.pf=1})", "if(ok){G.ok=(G.ok||0)+1;beete().forEach(b=>{if(b&&!reif(b))b.pf=1})")
eins("(beete().some(reif)||!!pflegeJetzt()||keimJetzt());", "(beete().some(reif)||!!pflegeJetzt()||keimJetzt()||lehreBereit());")
eins('<button class="go alt" type="button" data-owiese="1">',
     '<button class="go${lehreBereit()?\'\':\' alt\'}" type="button" data-l="zeig">🎓 Lehre beim Gärtner</button><button class="go alt" type="button" data-owiese="1">')
# Spinat und Buschbohne: Bilder aus Serie 369; bis sie da sind, bleibt das Zeichen
eins("spinat:{n:'Spinat',ic:'🌿',", "spinat:{n:'Spinat',ic:'🌿',img:'spinat',")
eins("buschbohne:{n:'Buschbohnen',ic:'🫘',", "buschbohne:{n:'Buschbohnen',ic:'🫘',img:'buschbohne',")
eins("""const gBild=P=>P.img?`<img src="img/motive/${P.img}.webp" alt="">`""", """const gBild=P=>P.img?`<img src="img/motive/${P.img}.webp" alt="" onerror="this.outerHTML='<i>${P.ic}</i>'">`""")
# Marktstand: Knopf „Alle“
eins('data-hofw="verk:${k}" ${frisch()[h.f]>0?\'\':\'disabled\'}>Verkaufen: ${h.verk} Taler</button>',
     'data-hofw="verk:${k}" ${frisch()[h.f]>0?\'\':\'disabled\'}>Verkaufen: ${h.verk} Taler</button>${h.alle&&frisch()[h.f]>1?`<button class="go" type="button" data-hofw="alle:${k}">Alle: ${h.verk*frisch()[h.f]} Taler</button>`:\'\'}')
eins("}else{if(!(F[h.f]>0))return;F[h.f]--;st.taler=(st.taler||0)+h.verk}", "}else{if(!(F[h.f]>0))return;const n=a==='alle'?F[h.f]:1;F[h.f]-=n;st.taler=(st.taler||0)+n*h.verk}")
eins('<figure><img src="img/motive/${h.img}.webp" alt="">', '<figure><img src="img/motive/${h.img}.webp" alt="" onerror="this.style.visibility=\'hidden\'">')
s = s.replace('Weißkohl gibt es am Marktstand.', 'Gemüse kommt aus deinem Garten, Weißkohl auch vom Marktstand.')
a = '// Besuche\nconst besuchG'
eins(a, (hier/'lehre.js').read_text(encoding='utf-8') + a)
eins('.gBuch p{margin:6px 0}', '.gBuch p{margin:6px 0}.lz{margin:4px 0}.gBeete{grid-template-columns:none;grid-auto-flow:column;grid-auto-columns:1fr}')
ziel.write_text(s, encoding='utf-8'); print('Garten Stufe 2 eingebaut.')
