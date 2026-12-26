# Baut die Kontroll-Seiten Stufe 7: index.html (Auswahl), lesen.html und je Rezept eine Durchspiel-Seite.
# Aufruf im Hauptordner: python3 -B quellen/werkstatt/heilkunde/quelle7/durchspiel.py ZIELORDNER
import json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); sys.path.insert(0, W)
from stufe7 import STUFE
z = sys.argv[1]; os.makedirs(z, exist_ok=True)
for x in STUFE:
    subprocess.run([sys.executable, '-B', os.path.join(W, 'muster/bauen.py'), x['k'], os.path.join(z, x['k'] + '.html')], check=True)
subprocess.run([sys.executable, '-B', os.path.join(H, 'leseseite.py'), os.path.join(z, 'lesen.html')], check=True)
liste = [['lesen', 'Alles lesen']] + [[x['k'], f"{i}. {x['n']}"] for i, x in enumerate(STUFE, 1)]
open(os.path.join(z, 'index.html'), 'w', encoding='utf-8').write('''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Heilkunde Stufe 7: Bonbons</title><meta name="claude:search" content="Kontrollfassung der Heilkunde Stufe 7: Kräuterbonbons und Pastillen selber machen, zum Lesen und zum Durchspielen je Rezept mit Bildern.">
<style>html,body{margin:0;height:100%;background:#26361f}body{display:flex;flex-direction:column;height:100dvh}select{font:600 15px system-ui,sans-serif;margin:4px 8px;padding:4px 10px;border-radius:999px;border:2px solid #c8632a;background:#fbf1dc;color:#8a3f14}iframe{flex:1;min-height:0;border:0;width:100%}</style></head><body>
<select id="wahl" aria-label="Rezept wählen"></select><iframe id="seite" title="Inhalt"></iframe>
<script>const L=''' + json.dumps(liste, ensure_ascii=False) + ''';const w=document.getElementById('wahl'),f=document.getElementById('seite');
w.innerHTML=L.map(([k,n])=>`<option value="${k}">${n}</option>`).join('');
const zeige=()=>{const k=location.hash.slice(1),g=L.some(x=>x[0]===k)?k:'lesen';w.value=g;f.src=g+'.html'};
w.onchange=()=>location.hash=w.value;addEventListener('hashchange',zeige);zeige();</script></body></html>''')
