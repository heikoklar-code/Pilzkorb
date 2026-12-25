#!/usr/bin/env python3
"""Baut den erweiterten Garten in index.html ein.  Aufruf: python3 einbauen.py /pfad/zu/index.html
Ersetzt nur genau benannte Stellen und bricht ab, wenn eine fehlt oder doppelt ist."""
import sys, pathlib
ziel = pathlib.Path(sys.argv[1]); hier = pathlib.Path(__file__).parent
s = ziel.read_text(encoding='utf-8')
if 'const gartenWartet=' in s: sys.exit('Garten ist schon eingebaut.')
def eins(alt, neu):
    global s
    if s.count(alt) != 1: sys.exit(f'Stelle nicht eindeutig ({s.count(alt)}×): {alt[:60]}')
    s = s.replace(alt, neu)
a = s.index('// Eigener Garten (nach 5 Handschlägen'); b = s.index('// Besuche\nconst besuchG')
s = s[:a] + (hier/'garten.js').read_text(encoding='utf-8') + s[b:]
# Kompost am Hof gibt jetzt auch Erde fürs Beet
eins("st.kp=st.lvl;const n=3+Math.floor(R()*3);st.wurm=(st.wurm||0)+n;save();", "st.kp=st.lvl;const n=3+Math.floor(R()*3);st.wurm=(st.wurm||0)+n;st.hum=Math.min(6,(st.hum||0)+1);save();")
eins("Die anderen machen weiter gute Erde.`", "Die anderen machen weiter gute Erde: <b>+1 Schaufel Kompost</b> für deine Beete.`")
# Hofschild zeigt, wenn im Garten etwas wartet
eins("schild('garten',60,262,'Mein Garten')", "schild('garten',72,262,gartenWartet()?'❗ Mein Garten':'Mein Garten')")
# Aussehen
eins('</style>', (hier/'garten.css').read_text(encoding='utf-8') + '</style>') if s.count('</style>') == 1 else eins('.rbrett{display:grid;', (hier/'garten.css').read_text(encoding='utf-8') + '.rbrett{display:grid;')
ziel.write_text(s, encoding='utf-8'); print('Garten eingebaut.')
