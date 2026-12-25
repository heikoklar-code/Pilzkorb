# Baut eine Probe-Fassung (index_stallprobe.html im Zielordner) mit eingebautem Stall. Aufruf: python3 probe.py <repo> <ziel.html>
import sys,pathlib
r=pathlib.Path(sys.argv[1]);h=(r/'index.html').read_text(encoding='utf-8');d=r/'quellen/werkstatt/stall'
def ers(a,b):
    global h
    assert h.count(a)==1,(a,h.count(a));h=h.replace(a,b)
ers('// ===== Gaststube: Gerichte aus dem Lager servieren',(d/'stall.js').read_text(encoding='utf-8')+'// ===== Gaststube: Gerichte aus dem Lager servieren')
ers('<button class="go" type="button" data-butter="1">Butter schütteln</button>\'}</div>','<button class="go" type="button" data-butter="1">Butter schütteln</button>\'}<button class="go alt" type="button" data-stall="open">In den Stall</button></div>')
ers('e=2+Math.floor(R()*3);st.federn','e=eierMenge(mon());st.federn')
assert '</style>' in h
h=h.replace('</style>',(d/'stall.css').read_text(encoding='utf-8')+'</style>',1)
pathlib.Path(sys.argv[2]).write_text(h,encoding='utf-8')
