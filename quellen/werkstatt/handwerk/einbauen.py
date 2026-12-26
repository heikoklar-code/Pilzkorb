# Setzt handwerk.js hinter Opas Werkbank in index.html ein und verbindet die Wirkungen. Aufruf im Hauptordner.
# Nach werkbank/einbauen.py und imkern/einbauen.py ausführen. Zweiter Aufruf ersetzt nur den Block.
s=open('index.html',encoding='utf-8').read()
js=open('quellen/werkstatt/handwerk/handwerk.js',encoding='utf-8').read()
def rep(alt,neu,n=1):
    global s
    assert s.count(alt)==n,(alt,s.count(alt))
    s=s.replace(alt,neu)
if '/*HAND-START*/' in s:
    a,e=s.index('/*HAND-START*/'),s.index('/*HAND-END*/')
    s=s[:a]+'/*HAND-START*/\n'+js+s[e:]
    open('index.html','w',encoding='utf-8').write(s); raise SystemExit
# Werkbank
rep("const werkHof=()=>","const werkHof0=()=>")
rep("const werkMonat=()=>","const werkMonat0=()=>")
rep("c.innerHTML=h};\nconst werkbank=","c.innerHTML=h;hwNachZeig()};\nconst werkbank=")
rep("const k=wk.k,p=PLAN[k];if(!planGeht(k))return;Object","const k=wk.k,p=PLAN[k];if(wk.lehr){hwGelehrt();return}if(!planGeht(k))return;Object")
rep("`+3 Punkte. Das Stück liegt bereit zum Verkaufen.`}`};","p.fest?'+3 Punkte. Die Mauer ist ein Stück länger.':p.gibt?'+3 Punkte.':`+3 Punkte. Das Stück liegt bereit zum Verkaufen.`}`};\n  wk.msg+=hwNachBau(k,erst);save();hud();")
rep("if(wk.ph==='plan'){const hat=planHat(k);","if(wk.wand){}else if(wk.ph==='plan'){const hat=planHat(k);") if False else None
rep("else{const k=wk.k,p=PLAN[k],blatt=zBlatt(p.n,ZEICH[k]());","else if(wk.wand)h=hwWandHtml();\n  else{const k=wk.k,p=PLAN[k],blatt=zBlatt(p.n,ZEICH[k]());")
rep("const planBild=(k,kl='wbi')=>PLAN[k].img?","const planBild=(k,kl='wbi')=>HWBILD[k]?`<svg class=\"${kl}\" viewBox=\"0 0 80 80\" aria-hidden=\"true\">${HWBILD[k]()}</svg>`:PLAN[k].img?")
rep("st.hofbau&&st.hofbau.korb?2:1","st.hofbau&&st.hofbau.korb?(hwM('korb')?3:2):1")
rep("const topfMax=()=>st.hofbau&&st.hofbau.regal?3:2;","const topfMax=()=>st.hofbau&&st.hofbau.regal?(hwM('regal')?4:3):2;")
rep("f-(st.hofbau&&st.hofbau.stampfer?1:0)))+(st.hofbau&&st.hofbau.hobel?1:0)","f-(st.hofbau&&st.hofbau.stampfer?(hwM('stampfer')?2:1):0)))+(st.hofbau&&st.hofbau.hobel?(hwM('hobel')?2:1):0)")
# Wirkungen im übrigen Spiel
rep("(st.hofbau&&st.hofbau.besen?1:0)","hwEier()",2) if s.count("(st.hofbau&&st.hofbau.besen?1:0)")==2 else rep("(st.hofbau&&st.hofbau.besen?1:0)","hwEier()",3)
rep("(st.hofbau&&st.hofbau.igel?2:0)","hwErnte()")
rep("(st.score+=2,' Sauber getrocknet: <b>+2 Punkte</b>.'):'')","(st.score+=hwM('rahmen')?3:2,` Sauber getrocknet: <b>+${hwM('rahmen')?3:2} Punkte</b>.`):'')+(b==='kb'&&st.hofbau&&st.hofbau.loeffel?(st.score+=1,' Mit deinem Löffel gerührt: <b>+1 Punkt</b>.'):'')")
rep("u:st.lvl+(art==='weg'?3:1)","u:st.lvl+(art==='weg'?3:1)+(hwM('loeffel')?1:0)")
# Brennnesselstängel sammeln (August bis Oktober)
rep("|Schilfhalme|Weidenruten/.test(t)","|Schilfhalme|Weidenruten|Brennnesselstängel/.test(t)")
rep("    if(/Schilfhalme/.test(t)){","""    if(/Brennnesselstängel/.test(t)){const n=matZu('nessel');t=`Lange Brennnesselstängel. Mit Handschuhen schneidest du eine Handvoll: <b>+${n} Bündel</b> (du hast ${matDa('nessel')}). Den Rest lässt du für die Raupen stehen.`}
    if(/Schilfhalme/.test(t)){""")
rep("LEER.forEach(([t,ic])=>{EIC[t]=ic});","LEER.push(['Lange Brennnesselstängel stehen hier.','schilfnessel',['gras','busch','blumen'],7,9],['Lange Brennnesselstängel am Wegrand.','schilfnessel',['gras','busch','blumen','moos'],7,9]);\nLEER.forEach(([t,ic])=>{EIC[t]=ic});")
# Stube, Nachbarbesuche, Spielstand
rep("raumFit();return}","hwStube();raumFit();return}")
rep(":''}`,nbBild('🧑‍🌾')",":''}${hwGeschenkt('g')}`,nbBild('🧑‍🌾')")
rep("${msg?`<br><i>${msg}</i>`:''}<div class=\"nbG\">${fertig","${msg?`<br><i>${msg}</i>`:''}${hwGeschenkt('b')}<div class=\"nbG\">${fertig")
rep("bauten gebaut vk","bauten gebaut meister geschenkt gelehrt vk")
rep(".go.klein{min-height:30px;",".rs.hwknopf{color:#3a2410;background:#fbf0da;border-color:#8a5a32}.wbp.meister{box-shadow:0 0 0 3px #e0ac2a}.wbp em{font-style:normal;float:right}.hwm{background:#fff3c4;border-radius:10px;padding:6px 10px}.hwand{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:10px}.hwand figure{margin:0;padding:8px;text-align:center;background:#f6ecca;border:4px solid #8a5a32;border-radius:8px}.hwand figure>*:first-child{width:70px;height:70px;object-fit:contain}.go.klein{min-height:30px;")
# Block zuletzt einsetzen, damit die Ersetzungen oben ihn nicht treffen
rep('/*WERK-END*/','/*WERK-END*/\n/*HAND-START*/\n'+js+'/*HAND-END*/')
open('index.html','w',encoding='utf-8').write(s)
