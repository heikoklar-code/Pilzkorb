# Kaninchen in den eingebauten Stall. Aufruf: python3 kaninchen.py index.html index.html  (Quelle, Ziel)
import sys,pathlib
h=pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
def ers(a,b):
    global h
    assert h.count(a)==1,(a,h.count(a));h=h.replace(a,b)
ers("let stallFrage=null;\n","""const KANIN_AB=6;              // so viele Ziegen-Monate, dann kommen die Kaninchen dazu
const KANIN=[
 [null,'Warum leben hier immer zwei Kaninchen?','Kaninchen brauchen Gesellschaft','Eines allein wird zu dick','Zwei halten den Stall sauber','Kaninchen leben nicht gern allein. Zwei sind das Mindeste.'],
 [null,'Was muss immer in der Raufe sein?','Heu','Brot','Zucker','Heu gibt es immer, jeden Tag frisches.'],
 [[2,3,4],'Endlich wächst frisches Grün. Wie fütterst du es?','Langsam mehr, Tag für Tag','Gleich einen ganzen Berg','Nur ganz nass und gefroren','Der Bauch muss sich langsam umgewöhnen.'],
 [null,'Warum ist Kauen für Kaninchen so wichtig?','Die Zähne wachsen das ganze Leben lang','Sonst werden die Ohren krumm','Damit das Fell glänzt','Heu und Grünes nutzen die Zähne ab. Schau sie regelmäßig an.'],
 [[5,6,7],'Es wird heiß. Was brauchen die Kaninchen?','Schatten, viel Schatten','Einen Platz in der prallen Sonne','Eine warme Decke','Kaninchen vertragen Hitze schlecht. Mindestens die Hälfte liegt im Schatten.'],
 [null,'Wie hebst du ein Kaninchen hoch?','Eine Hand unter die Brust, eine unter das Becken','An den Ohren','Am Nackenfell','So fühlt es sich sicher und verletzt sich nicht.'],
 [null,'Was schützt Kaninchen vor zwei gefährlichen Seuchen?','Impfen gegen RHD und Myxomatose','Ein Glöckchen am Hals','Jede Woche baden','Die Impfung ist auch für Kaninchen draußen wie drinnen empfohlen.']];
let stallFrage=null;
""")
ers("(frisch().milch>0&&s.k!==st.lvl?","(s.n>=KANIN_AB?tier('kaninchen_haus','Zwei Kaninchen','Mist zum Düngen.',s.h===st.lvl?'<span class=\"beet\">Versorgt</span>':b('h','Versorgen')):\n      tier('kaninchen_haus','Kaninchen',`Kommen nach ${KANIN_AB} Monaten Ziegenpflege (${s.n} von ${KANIN_AB}).`,''))+\n    (frisch().milch>0&&s.k!==st.lvl?")
ers("const L=(a==='z'?ZIEGE:SCHAF)","const L=({z:ZIEGE,s:SCHAF,h:KANIN})[a]")
ers("else if(schurZeit(m)&&st.lvl-s.schur>=6)","else if(a==='s'&&schurZeit(m)&&st.lvl-s.schur>=6)")
ers('.stT .go{','.stT b{font-size:13px;line-height:1.1}.stT small{line-height:1.15}.stT img{width:44px;height:44px}\n.stT .go{')
pathlib.Path(sys.argv[2]).write_text(h,encoding='utf-8')
