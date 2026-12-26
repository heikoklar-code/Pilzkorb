# Gaststube und Nachbarn fragen nur nach dem, was offen ist und was es in diesem Monat wirklich gibt.
# Aufruf: python3 einbau2.py [PFAD/index.html]  (nach einbau.py; ändert nur diese eine Datei)
import sys, pathlib
f = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).parents[3] / 'index.html')
s = f.read_text(encoding='utf-8')

def ersetze(alt, neu):
    global s
    assert s.count(alt) == 1, f'Stelle nicht eindeutig gefunden: {alt[:60]}'
    s = s.replace(alt, neu)

# 1. Erntemonate (0 = Januar, von–bis) für die Zutaten aus der Natur
ersetze("const inMo=(k,m=mon())=>{",
"""// Zutaten der Gerichte: nur in den Monaten, in denen man sie wirklich sammelt (nachgeprüft am 26.12.2026)
Object.assign(PM,{baer:[2,4],loewenzahn:[2,4],nessel:[2,6],waldm:[3,4],erdb:[5,7],himb:[6,7],brom:[7,9],heidel:[6,8],preisel:[7,9],holu:[7,9],hage:[8,11],hasel:[8,9],bueckr:[8,9],eichl:[8,10],kast:[8,10]});
const inMo=(k,m=mon())=>{""")
ersetze("return v.h&&!v.twin&&v.s.includes(se)&&P.has(k)})};", "return v.h&&!v.twin&&v.s.includes(se)&&inMo(k)&&P.has(k)})};")

# 2. Was gibt es jetzt? Danach richten sich die Wünsche
ersetze("const gastSt=",
"""const imZeitraum=(m,[a,b])=>a<=b?m>=a&&m<=b:m>=a||m<=b;
// Gekaufte oder gepflückte Zutaten, die auch ihre Zeit haben
const MONATZ={zwetschge:[7,9],buchsalat:[3,4],wildsalat:[4,9]};
const zutatJetzt=k=>k==='pilz'?imZeitraum(mon(),[5,9]):HOFW[k]?true:FISCH[k]?!(FISCH[k].sch||[]).includes(sea()):k==='hblute'?imZeitraum(mon(),[4,5]):!!SP[k]&&SP[k].s.includes(sea())&&inMo(k);
const jetztDa=x=>Object.keys(x.w).every(zutatJetzt)&&(!MONATZ[x.k]||imZeitraum(mon(),MONATZ[x.k]));
const gastSt=""")

# 3. Gaststube: nur offene Gerichte, die man jetzt kochen kann. Zu wenige: der Gast hat keinen besonderen Wunsch
ersetze("const gastSt=()=>{if(!st.gast||st.gast.lvl!==st.lvl){const all=BUCH.kb.st.slice(0,bOpen('kb')+1).flatMap(s=>s.r.map(x=>x.k));st.gast={lvl:st.lvl,w:shuffle(all).slice(0,GAST.length),d:GAST.map(()=>null)};save()}return st.gast};",
"""const gastSt=()=>{const all=()=>shuffle(BUCH.kb.st.slice(0,bOpen('kb')+1).flatMap(s=>s.r).filter(jetztDa).map(x=>x.k));
  if(!st.gast||st.gast.lvl!==st.lvl){const L=all();st.gast={lvl:st.lvl,w:GAST.map((g,i)=>L[i]||null),d:GAST.map(()=>null)};save()}
  // Alte Spielstände: unpassende Wünsche austauschen
  const g=st.gast,falsch=(k,i)=>k&&!g.d[i]&&!jetztDa(bRec('kb',k));
  if(g.w.some(falsch)){const L=all().filter(k=>!g.w.includes(k)&&!g.d.some(d=>d&&d.k===k));g.w=g.w.map((k,i)=>falsch(k,i)?L.shift()||null:k);save()}
  return g};""")
ersetze("`<span>Wünscht sich: <b>${w.n}</b>${frei.includes(g.w[i])?'':' (hast du gerade nicht)'}</span>`",
"(w?`<span>Wünscht sich: <b>${w.n}</b>${frei.includes(g.w[i])?'':' (hast du gerade nicht)'}</span>`:'<span>Hat keinen besonderen Wunsch und nimmt gern, was du hast.</span>')")

ersetze("${buImg(d?bRec('kb',d.k):w)}", "${d||w?buImg(d?bRec('kb',d.k):w):''}")

# 4. Nachbarn: Gerichte nur zur passenden Zeit. Salben, Tee und Saft aus dem Regal gehen immer
ersetze("const nbKann=id=>{const [b,k]=id.split(':');return lager()[id]>0||tabOk(b==='kb'?'kueche':'kraeuter')&&BUCH[b].st.slice(0,bOpen(b)+1).some(S0=>S0.r.some(x=>x.k===k))};",
"""const nbKann=id=>{const [b,k]=id.split(':'),offen=tabOk(b==='kb'?'kueche':'kraeuter')&&BUCH[b].st.slice(0,bOpen(b)+1).some(S0=>S0.r.some(x=>x.k===k));
  return b==='kb'?offen&&jetztDa(bRec(b,k)):lager()[id]>0||offen&&jetztDa(bRec(b,k))};""")
ersetze("const nbSt=()=>{if(!st.nb||st.nb.lvl!==st.lvl){",
"const nbSt=()=>{const alt0=st.nb;if(!st.nb||st.nb.lvl!==st.lvl||alt0.wer&&!alt0.fertig&&alt0.i!=null&&!NB[alt0.wer].w[alt0.i][1].some(nbKann)){")
# Keine passende Bitte mehr: den alten Wunsch nicht weiter zeigen
ersetze("if(!neu.wer){return neu}st.nb=neu;save()}return st.nb};", "st.nb=neu;save()}return st.nb};")

# 5. Holunderblüten auch dann, wenn die Hollerküchle offen sind
ersetze("(mon()===4||mon()===5)&&poiOk('holu'))", "(mon()===4||mon()===5)&&(poiOk('holu')||tabOk('kueche')&&BUCH.kb.st.slice(0,bOpen('kb')+1).some(S0=>S0.r.some(x=>x.k==='hollerkuechle'))))")
f.write_text(s, encoding='utf-8')
print('eingebaut in', f)
