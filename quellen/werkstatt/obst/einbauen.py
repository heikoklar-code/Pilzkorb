# Setzt obst.js in index.html ein. Aufruf im Projektordner: python3 -I quellen/werkstatt/obst/einbauen.py [index.html]
import sys,os
ziel=sys.argv[1] if len(sys.argv)>1 else 'index.html'
s=open(ziel,encoding='utf-8').read()
js=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'obst.js'),encoding='utf-8').read()
def ersetze(alt,neu):
    global s
    assert s.count(alt)==1,f'Stelle nicht eindeutig gefunden: {alt[:60]}'
    s=s.replace(alt,neu)
assert 'const OBST_WARTE' not in s,'schon eingebaut'
# 1. Baustein vor die Gaststube
ersetze("// ===== Gaststube: Gerichte aus dem Lager servieren",js+"// ===== Gaststube: Gerichte aus dem Lager servieren")
# 2. Knopf im Garten
ersetze("),nbBild('🌱'),{btn:'Zurück',zu:()=>showHof(),bg:'garten_eigen'})};",")+'<div class=\"nbG\"><button class=\"go\" type=\"button\" data-owiese=\"1\">🌳 Zur Streuobstwiese</button></div>',nbBild('🌱'),{btn:'Zurück',zu:()=>showHof(),bg:'garten_eigen'})};")
# 3. Pflanzgut als Tauschgabe vom Gärtner (zusätzlich zum Saatgut)
ersetze("  save();hud();tune([523,659,784,1046]);\n  zeig(`🤝","  if(n.wer==='g'&&H.g>HANDN&&st.obst){st.obst.gut++;gabe+=' Und <b>eine Jungpflanze</b> für deine Streuobstwiese.'}\n  save();hud();tune([523,659,784,1046]);\n  zeig(`🤝")
open(ziel,'w',encoding='utf-8').write(s)
print('eingebaut')
