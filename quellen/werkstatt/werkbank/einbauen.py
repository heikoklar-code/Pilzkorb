# Setzt quellen/werkstatt/werkbank/werk.js in index.html ein. Aufruf im Hauptordner.
import sys
s=open('index.html',encoding='utf-8').read()
js=open('quellen/werkstatt/werkbank/werk.js',encoding='utf-8').read()
def rep(alt,neu,n=1):
    global s
    assert s.count(alt)==n,(alt,s.count(alt))
    s=s.replace(alt,neu)
if '/*WERK-START*/' in s:
    a,e=s.index('/*WERK-START*/'),s.index('/*WERK-END*/')+len('/*WERK-END*/')
    s=s[:a]+'/*WERK-START*/\n'+js+'/*WERK-END*/'+s[e:]
    open('index.html','w',encoding='utf-8').write(s); sys.exit()
# alter Werkbank-Block raus
a=s.index("const BAU={anz:{n:'Zapfen-Anzünder'"); e=s.index('// ---------- Kurzinfo neben dem Bild in der Naturkunde ----------')
s=s[:a]+'/*WERK-START*/\n'+js+'/*WERK-END*/\n\n'+s[e:]
rep("if((b=t.closest('.rnav [data-ort]')))","if((b=t.closest('.rnav [data-ort]')))") if False else None
rep("else if((b=t.closest('[data-hofbau]')))hofBauen(b.dataset.hofbau);\n  else if((b=t.closest('[data-bau]')))basteln(b.dataset.bau)});","});")
# Bauten auf dem Hof
rep("Object.entries(HOFBAU).forEach(([k,b])=>{if(st.hofbau&&st.hofbau[k])s+=`<image class=\"hz\" data-hof=\"werk\" href=\"img/motive/${b.img}.webp\" x=\"${b.o[0]}\" y=\"${b.o[1]}\" width=\"${b.o[2]}\" height=\"${b.o[2]}\"/>`});",
    "Object.entries(PLAN).forEach(([k,p])=>{if(!(st.hofbau&&st.hofbau[k]))return;const [x,y,w]=p.hof;s+=p.img?`<image class=\"hz\" data-hof=\"werk\" href=\"img/motive/${p.img}.webp\" x=\"${x}\" y=\"${y}\" width=\"${w}\" height=\"${w}\"/>`:`<svg class=\"hz\" data-hof=\"werk\" x=\"${x}\" y=\"${y}\" width=\"${w}\" height=\"${w}\" viewBox=\"0 0 80 80\">${fruehbeetBild()}</svg>`});")
# Fenster
rep('<div class="panel" id="cookP">','<div class="panel" id="werkP"><div class="card" id="werkC"></div></div>\n<div class="panel" id="cookP">')
rep("['hofP','hutP','book','fundP','pickP','quizP','angelP','nachtP','rpP','cookP']","['hofP','hutP','book','fundP','pickP','quizP','angelP','nachtP','rpP','cookP','werkP']")
rep(".bauS{margin:6px 0 0;padding-left:20px}",".bauS{margin:6px 0 0;padding-left:20px}#werkP{z-index:1380;padding:6px}#werkC{width:min(100%,800px);padding:10px 14px 52px}.wkopf{display:flex;align-items:center;gap:10px;margin-bottom:6px}.wkopf h2{flex:1;margin:0;font-size:20px}.wkopf span{font-weight:800;font-size:14px}.wkopf .go{min-height:36px;font-size:14px;padding:0 12px}#werkC h3{margin:10px 0 4px}.wgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:8px}#werkC .wbp svg.wbi{display:block;margin:0 auto}.wzwei{display:flex;gap:12px;align-items:flex-start}.wzwei>div{flex:1;min-width:0}.wzwei>.wbild{flex:1.25}.plan{width:100%;height:auto;display:block;max-height:calc(100vh - 90px)}.wgross{width:100%;max-height:200px;object-fit:contain;display:block}.wmat{list-style:none;padding:0;margin:4px 0}.wmat li{margin:3px 0}.wmat li.da::before{content:'✓ ';color:#3f7a2a;font-weight:800}.wmat li.fehlt::before{content:'○ ';color:#b5521d;font-weight:800}.go.klein{min-height:30px;font-size:13px;padding:0 10px}#werkC .wiss li{margin:2px 0}@media(orientation:portrait){.wzwei{flex-direction:column}.wzwei>div{width:100%}}")
# Sammeln im Wald und auf der Wiese
rep("sammeln=/Eichel|Buchecker|Kiefernzapfen/.test(t)","sammeln=/Eichel|Buchecker|Kiefernzapfen|Dürre Äste|Schilfhalme|Weidenruten/.test(t)")
rep("    if(/Eine Feder/.test(t))t='Eine Feder.","""    if(/Dürre Äste/.test(t)){const n=matZu('reisig');t=`Dürre Äste am Boden. Du bindest sie zu Reisig: <b>+${n} Bündel</b> (du hast ${matDa('reisig')}). Opas Waldstück darfst du absammeln, in fremdem Wald fragt man vorher.`}
    if(/Schilfhalme/.test(t)){const n=matZu('schilf');t=`Trockene Schilfhalme. Du schneidest nur eine Handvoll ab: <b>+${n} Bund</b> (du hast ${matDa('schilf')}). Von März bis September bleibt das Schilf stehen, dann brüten darin Vögel.`}
    if(/Weidenruten/.test(t)){const n=matZu('weide');t=`Biegsame Weidenruten. Im Winter ruht der Saft, jetzt darf man schneiden: <b>+${n} Bund</b> (du hast ${matDa('weide')}). Der Baum treibt im Frühling neu aus.`}
    if(/Eine Feder/.test(t))t='Eine Feder.""")
rep(" ['Dürre Äste am Boden. Gutes Holz für das Feuer.','brennholz',['busch','stumpf','schnee']]];"," ['Dürre Äste am Boden. Gutes Holz für das Feuer.','brennholz',['busch','stumpf','schnee']],\n ['Dürre Äste am Boden. Gutes Holz für das Feuer.','brennholz',['busch','laub','moos']],\n"+
 "".join(f" ['Trockene Schilfhalme stehen am Wasser.','schilf',['gras','moos','blumen'],{a},{b},['feucht']],\n"*2+f" ['Lange, biegsame Weidenruten.','weide',['gras','moos','blumen','busch'],{a},{b},['feucht','hecke']],\n" for a,b in ((9,11),(0,1)))+"];")
rep("LEER.forEach(([t,ic])=>{EIC[t]=ic});","LEER.forEach(([t,ic])=>{EIC[t]=ic});\nS.schilf=`<svg viewBox=\"0 0 80 80\">${[18,30,42,54,64].map((x,i)=>`<path d=\"M${x} 76 Q${x+4} 40 ${x+(i%2?10:-6)} 8\" fill=\"none\" stroke=\"#c2a35a\" stroke-width=\"3.5\"/><ellipse cx=\"${x+(i%2?10:-6)}\" cy=\"10\" rx=\"4\" ry=\"9\" fill=\"#8a6a3a\"/>`).join('')}</svg>`;S.weide=`<svg viewBox=\"0 0 80 80\">${MOTIV('weidenruten')}</svg>`;")
# Wirkung der Bauten
rep("frisch().eier+=e;save();beep(700,.1,'triangle');","frisch().eier+=e+(st.hofbau&&st.hofbau.besen?1:0);save();beep(700,.1,'triangle');")
rep("zeig(`Du holst <b>${e} frische Eier</b>","zeig(`Du holst <b>${e+(st.hofbau&&st.hofbau.besen?1:0)} frische Eier</b>")
# Garten: Frühbeet (früher reif) und Igel (2 Punkte je Ernte), alte und ausgebaute Fassung
FB="st.hofbau&&st.hofbau.beet&&mon()>=2&&mon()<=4?Math.max(1,d-1):d"
if "const b={p:k,m:st.lvl,d},v=G.vor[i]" in s:
    rep("const b={p:k,m:st.lvl,d},v=G.vor[i]","const b={p:k,m:st.lvl,d:"+FB+"},v=G.vor[i]")
    rep("const pkt=3+extra.length;","const pkt=3+extra.length+(st.hofbau&&st.hofbau.igel?2:0);")
else:
    rep("st.saat--;B[i]={p:k,m:st.lvl,d};","st.saat--;B[i]={p:k,m:st.lvl,d:"+FB+"};")
    rep("B[i]=null;st.score+=3;","B[i]=null;const ig=st.hofbau&&st.hofbau.igel?2:0;st.score+=3+ig;")
    rep("zeig(`${P.ic} <b>${P.n} geerntet, +3 Punkte.</b>","zeig(`${P.ic} <b>${P.n} geerntet, +${3+ig} Punkte.</b>")
rep("const fr=frischNutzen(x);if(fr){save();hud()}","const fr=frischNutzen(x)+(b==='hk'&&st.hofbau&&st.hofbau.rahmen?(st.score+=2,' Sauber getrocknet: <b>+2 Punkte</b>.'):'');if(fr){save();hud()}")
rep("const se=sea(),names=growing(se).map(k=>SP[k].n).join(', ');","const se=sea(),names=growing(se).map(k=>SP[k].n).join(', ');\n  gard+=werkMonat();save();")
rep("+`<details class=\"kauf\"${kaufAuf?' open':''}>","+werkMarkt()\n   +`<details class=\"kauf\"${kaufAuf?' open':''}>")
rep("const wa=e.target.closest('[data-wq]');","const wv=e.target.closest('[data-werkvk]');if(wv&&!wv.closest('#werkP')){const k=wv.dataset.werkvk;if(werkVerkauf(k))renderHut(`Verkauft: <b>${PLAN[k].n}</b> für <b>${PLAN[k].t} Taler</b>.`);return}\n  const wa=e.target.closest('[data-wq]');")
rep("werk hofbau vk","werk hofbau mat plan bauten gebaut vk")
open('index.html','w',encoding='utf-8').write(s)
