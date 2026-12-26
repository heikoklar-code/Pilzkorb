# Ersetzt die eingebaute Streuobstwiese (Fassung 1) durch Fassung 2.
# Aufruf im Projektordner: python3 -I quellen/werkstatt/obst/einbauen2.py [index.html]
import sys,os
ziel=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(ziel,encoding='utf-8').read()
hier=os.path.dirname(os.path.abspath(__file__))
js=open(os.path.join(hier,'obst.js'),encoding='utf-8').read()
A="// ===== Streuobstwiese: Obstbäume und Haselnuss";B="// ===== Gaststube: Gerichte aus dem Lager servieren"
assert s.count(B)==1,'Gaststube nicht gefunden'
assert 'data-owiese="1"' in s,'Knopf im Garten fehlt: erst die Fassung 1 einbauen'
assert 'Fassung 2)' not in s,'schon eingebaut'
assert s.count(A)==1,'Fassung 1 nicht gefunden'
a=s.index(A);b=s.index(B)
alt=s[a:b]
assert 'const obstAntwort' in alt and alt.rstrip().endswith('obstAntwort(+b.dataset.oq)});'),'Der Obst-Block wurde verändert, bitte von Hand zusammenführen'
s=s[:a]+js+s[b:]
open(ziel,'w',encoding='utf-8').write(s)
print('Fassung 2 eingebaut')
