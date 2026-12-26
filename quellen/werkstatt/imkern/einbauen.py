# Setzt Opas Bienenstand (imkern.js, imkern_c.js, bienenplaene.js) in index.html ein. Aufruf im Projektordner: python3 -I quellen/werkstatt/imkern/einbauen.py [index.html]
import sys,os
ziel=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(ziel,encoding='utf-8').read()
hier=os.path.dirname(os.path.abspath(__file__))
lies=lambda n:open(os.path.join(hier,n),encoding='utf-8').read()
js=lies('imkern.js')+lies('imkern_c.js')
def ersetze(alt,neu):
    global s
    assert s.count(alt)==1,f'Stelle nicht eindeutig gefunden: {alt[:60]}'
    s=s.replace(alt,neu)
assert 'const IMK=' not in s,'schon eingebaut'
css='#fundC:has(.imk){width:min(100%,720px);font-size:14px;line-height:1.3}#fundC:has(.imk) .celeImg{flex:0 0 100px;width:100px;min-width:0;align-self:flex-start}.imk p{margin:4px 0}.imk .bauG .go{min-height:34px}.imk .nbG .go{padding:5px 12px;font-size:13px}.imk summary{margin:3px 0}.imk details:not([open]){display:inline-block;margin-right:14px}\n'
ersetze(".bauG{",css+".bauG{")
ersetze("const hofSvg=()=>{",js+"const hofSvg=()=>{")
ersetze("  s+=schild('ziele',","  if(imkOffen())s+=`<image class=\"hz\" data-hof=\"imker\" href=\"img/motive/ort_bienenhaus.webp\" x=\"196\" y=\"200\" width=\"74\" height=\"74\"/>`+schild('imker',233,280,'🐝 Bienen');\n  s+=schild('ziele',")
ersetze("else if(k==='ziele')ziele()","else if(k==='imker')imkZeig();else if(k==='ziele')ziele()")
ersetze("h(s,'","h(s,'imk ")
ersetze("  z(H.g>=HANDN,'Mein Garten","  z(H.g>=HANDN,'Opas Bienenstand',`Öffnet sich mit deinem Garten. Lerne dort Stufe 1 bis 3, dann bekommst du ein eigenes Volk.`);\n  z(H.g>=HANDN,'Mein Garten")
# ---- Paket C: Baupläne auf Opas Werkbank ----
ersetze('/*WERK-END*/','/*WERK-END*/\n'+lies('bienenplaene.js'))
ersetze("const matDa=k=>matSt()[k]||0;","const matDa=k=>k==='bwachs'?frisch().wachs:matSt()[k]||0;")
ersetze("Object.entries(p.mat).forEach(([m,n])=>{matSt()[m]-=n});","Object.entries(p.mat).forEach(([m,n])=>{if(m==='bwachs')frisch().wachs-=n;else matSt()[m]-=n});")
ersetze("Object.entries(PGRUPPE).map(([g,n])=>","Object.entries(PGRUPPE).filter(([g])=>Object.values(PLAN).some(p=>p.g===g&&(!p.ab||imkFertig(p.ab-1)))).map(([g,n])=>")
ersetze("Object.entries(PLAN).filter(([,p])=>p.g===g)","Object.entries(PLAN).filter(([,p])=>p.g===g&&(!p.ab||imkFertig(p.ab-1)))")
ersetze("Object.entries(MAT).map(([k,m])=>","Object.entries(MAT).filter(([k])=>imkOffen()||!['schale','gitter','blech','docht','bwachs'].includes(k)).map(([k,m])=>")
# ---- Paket D: Nachbarn und Bestäubung ----
ersetze("let neu={lvl:st.lvl,wer:null};","let neu={lvl:st.lvl,wer:null};\n  const ib=imkNachbar();if(ib){st.nb={lvl:st.lvl,wer:ib==='schwarm'?'g':'b',imk:ib,fertig:false};save();return st.nb}")
ersetze("const nbZeig=(msg)=>{const n=nbSt();if(!n.wer)return;","const nbZeig=(msg)=>{const n=nbSt();if(!n.wer)return;if(n.imk)return imkNb();")
ersetze("if(b.mued)menge=Math.max(1,menge-1);","if(st.imk&&st.imk.volk&&(b.p==='gurke'||b.p==='kuerbis')){menge++;extra.push('Bestäubung')}\n  if(b.mued)menge=Math.max(1,menge-1);")
open(ziel,'w',encoding='utf-8').write(s)
print('eingebaut')
