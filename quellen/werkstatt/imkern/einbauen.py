# Setzt imkern.js in index.html ein. Aufruf im Projektordner: python3 -I quellen/werkstatt/imkern/einbauen.py [index.html]
import sys,os
ziel=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(ziel,encoding='utf-8').read()
js=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'imkern.js'),encoding='utf-8').read()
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
open(ziel,'w',encoding='utf-8').write(s)
print('eingebaut')
