# Setzt einmachen.js in index.html ein. Aufruf im Projektordner: python3 -I quellen/werkstatt/vorrat/einbauen.py [index.html]
import sys,os
ziel=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(ziel,encoding='utf-8').read()
js=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'einmachen.js'),encoding='utf-8').read()
def ersetze(alt,neu):
    global s
    assert s.count(alt)==1,f'Stelle nicht eindeutig gefunden: {alt[:60]}'
    s=s.replace(alt,neu)
assert 'const EIM=' not in s,'schon eingebaut'
ersetze("const vorratHtml=()=>",js+"const vorratHtml=()=>")
ersetze("+topfHtml()+frischTxt()","+topfHtml()+einmHtml()+frischTxt()")
# Klicks und roter Punkt
ersetze("const kb=e.target.closest('[data-kr]');","const eib=e.target.closest('[data-ei]');if(eib){eiTun(eib.dataset.ei);return}\n  const kb=e.target.closest('[data-kr]');")
ersetze("if(k==='vorrat')return !!(st.weck&&st.lvl>st.weck.lvl);","if(k==='vorrat')return !!(st.weck&&st.lvl>st.weck.lvl)||(st.einm||[]).some(x=>st.lvl>x.m);")
# Regal "Vom Hof" und Markt: selbst Gemachtes nur zeigen, wenn etwas da ist
ersetze("${Object.values(HOFW).map(h=>`<figure>","${Object.values(HOFW).filter(h=>!h.selbst||frisch()[h.f]>0).map(h=>`<figure>")
ersetze("Object.entries(HOFW).map(([k,h])=>`<div class=\"stage\">","Object.entries(HOFW).filter(([k,h])=>!h.selbst||frisch()[h.f]>0).map(([k,h])=>`<div class=\"stage\">")
# Bilder zu den Sauerkraut-Schritten
ersetze("return h+`<p><b>Schritt ${kr.n+1} von ${KSCHRITT.length}: Was kommt jetzt?</b>","return h+`<p>${kr.n?eiBild(KSCHRITT[kr.n-1]):''}<b>Schritt ${kr.n+1} von ${KSCHRITT.length}: Was kommt jetzt?</b>")
open(ziel,'w',encoding='utf-8').write(s)
print('eingebaut')
