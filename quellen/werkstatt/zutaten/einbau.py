# Zutaten der freigeschalteten Gerichte wachsen sicher in Wald und Wiese.
# Aufruf: python3 einbau.py [PFAD/index.html]  (ändert nur diese eine Datei, VER zählt der Einbau hoch)
import sys, pathlib
f = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).parents[3] / 'index.html')
s = f.read_text(encoding='utf-8')

def ersetze(alt, neu):
    global s
    assert s.count(alt) == 1, f'Stelle nicht eindeutig gefunden: {alt[:60]}'
    s = s.replace(alt, neu)

ersetze("const genMap=()=>{useMap(mon());",
"""// Was die offenen Rezepte aus Wald und Wiese brauchen (nur passend zur Jahreszeit und zum Ort): so viele Stücke wie das Gericht, mindestens 2
const zutatenHier=se=>{const Z={};['kb','hk'].filter(b=>tabOk(b==='kb'?'kueche':'kraeuter')).forEach(b=>BUCH[b].st.slice(0,bOpen(b)+1).forEach(S0=>S0.r.forEach(x=>Object.entries(x.w).forEach(([k,c])=>{if(SP[k]&&HAB[k]&&SP[k].s.includes(se)&&ortOk(k)&&inMo(k))Z[k]=Math.max(Z[k]||2,c)}))));return Z};
const genMap=()=>{useMap(mon());""")

ersetze("  const rare=avail.filter(k=>SP[k].need);\n",
"""  const rare=avail.filter(k=>SP[k].need);
  // Zuerst die Zutaten der freigeschalteten Gerichte, damit sie immer einen Platz bekommen
  Object.entries(zutatenHier(se)).forEach(([k,c])=>{for(let i=0;i<c;i++)put(k,HAB[k].p)});
""")
# Platz für die Tiere frei halten (sonst verdrängen Pilze und Kräuter sie)
ersetze("  if(avail.length)for(let i=0;i<Math.max(goods,places.length);i++){",
"  const frei=()=>cap.reduce((a,c,i)=>a+c-fill[i].length,0);\n  if(avail.length)for(let i=0;i<Math.max(goods,places.length)&&frei()>5;i++){")
ersetze("  for(let i=0;i<nh;i++){let k=rnd(availH);", "  for(let i=0;i<nh&&frei()>5;i++){let k=rnd(availH);")
# Wiese: sieben statt fünf Plätze, damit alles hineinpasst
ersetze("(wi?5:2)+fl('reh')", "(wi?7:2)+fl('reh')")
f.write_text(s, encoding='utf-8')
print('eingebaut in', f)
