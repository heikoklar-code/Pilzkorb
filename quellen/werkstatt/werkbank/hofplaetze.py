# Zweite Runde (26.12.): neue Plätze für die Bauten und drei Baupläne für die Vorratskammer.
# Aufruf im Hauptordner, nachdem die Werkbank schon eingebaut ist: python3 quellen/werkstatt/werkbank/hofplaetze.py
# Braucht zusätzlich img/motive/insektenhotel_dunkel.webp
s=open('index.html',encoding='utf-8').read()
def rep(alt,neu,n=1):
    global s
    assert s.count(alt)==n,(alt,s.count(alt))
    s=s.replace(alt,neu)
assert 'const werkHof=' not in s,'schon eingebaut'

# --- Drei neue Baupläne ---
rep("fenster:{img:'mat_fenster',","klinge:{n:'Hobelklinge vom Schmied',e:'Stück',t:6},rundholz:{n:'Buchenholz',e:'Stück',t:3},fenster:{img:'mat_fenster',")
rep("const matBild=m=>`","const matBild=m=>!m.img?'':`")
rep("const schrittBild=(k,i,ersatz)=>i<0||","const schrittBild=(k,i,ersatz)=>i<0||PLAN[k].ob||")
rep("// Die Baupläne.","""Object.assign(ZEICH,{
  hobel:()=>zT(170,42,'von oben','middle',11)+zR(30,86,280,70,'#c9a06a')+zR(30,76,280,12,'#a9743f')+zR(30,154,280,12,'#a9743f')+zP('M150 90 L172 90 L196 152 L174 152 Z','#8a8f94')+zP('M140 90 L150 90 L174 152 L164 152 Z','#3a2410')+
    zR(208,92,62,58,'#e3c48a',8)+zC(239,121,16,'#a9743f')+zM(30,196,310,196,'60')+zM(20,76,20,166,'18')+zT(160,66,'Klinge schräg, Spalt 2 mm','middle',11)+zT(239,182,'Halter schützt die Finger','middle',10.5)+zT(170,232,'Brett aus Buche, 2 cm stark, Leisten als Führung','middle',11),
  stampfer:()=>zT(170,42,'von der Seite','middle',11)+zP('M60 108 Q46 108 46 122 Q46 136 60 136 L190 134 L204 146 L292 150 Q304 121 292 92 L204 96 L190 110 Z','#c9a06a')+
    zL(214,110,284,108,'#a9743f',1)+zL(214,134,284,136,'#a9743f',1)+zM(46,184,298,184,'40 im Ganzen')+zM(46,82,190,82,'Griff, 3,5 dick')+zM(316,92,316,150,'8')+zT(170,218,'Aus einem Stück trockener Buche, ohne Lack','middle',11),
  regal:()=>zT(110,42,'von vorn','middle',11)+zT(266,42,'darauf achten','middle',11)+zR(48,56,12,168,'#a9743f')+zR(168,56,12,168,'#a9743f')+[64,106,148,190].map(y=>zR(60,y+24,108,8,'#c9a06a')+[0,1,2].map(i=>zR(70+i*32,y+2,22,22,'#dbeef2',5)).join('')).join('')+
    zM(48,238,180,238,'90')+zM(32,56,32,224,'150')+zM(196,96,196,138,'35')+zT(268,80,'30 tief','middle',11)+zT(268,110,'an der Wand','middle',11)+zT(268,126,'festschrauben','middle',11)+zT(268,156,'Schweres','middle',11)+zT(268,172,'nach unten','middle',11)+zT(268,202,'kühl und dunkel','middle',11)});
const hobelBild=()=>zP('M6 46 L62 20 L74 32 L18 60 Z','#c9a06a')+zP('M34 34 L42 30 L48 44 L40 48 Z','#8a8f94');
const stampferBild=()=>zP('M10 58 L44 36 L40 26 L64 12 Q78 24 70 40 L50 46 L44 40 L14 64 Z','#c9a06a');

// Die Baupläne.""")
rep("\n  beet:{g:'hof',","""
  hobel:{g:'vorrat',n:'Krauthobel',img:null,icon:'hobelBild',ob:1,ort:'vorrat',w:45,p:10,t:24,mat:{bretter:2,klinge:1},wz:['Säge','Stechbeitel','Schrauben und Schraubendreher','Schleifpapier'],falsch:['Spanplatte','Lack'],
    nutz:'Der Kohl wird fein und gleichmäßig. Jeder Topf Sauerkraut gibt eine Portion mehr.',
    s:['Ein Brett aus Buche glatt schleifen','In die Mitte eine schräge Öffnung sägen','Die Klinge schräg einsetzen, sodass ein schmaler Spalt bleibt','Die Klinge festschrauben','Zwei Leisten als Führung aufschrauben','Einen Halter für den Kohlkopf bauen'],
    merk:['Der Halter schützt die Finger, gerade beim letzten Rest.','Je schmaler der Spalt, desto feiner das Kraut.','Nach dem Hobeln trocken wischen, sonst rostet die Klinge und das Holz quillt.']},
  stampfer:{g:'vorrat',n:'Krautstampfer',img:null,icon:'stampferBild',ob:1,ort:'vorrat',w:30,p:8,t:14,mat:{rundholz:1},wz:['Säge','Schnitzmesser','Raspel','Schleifpapier'],falsch:['Lack','Leim'],
    nutz:'Der Saft steht sicher. Ein Fehler beim Ansetzen kostet keine Portion.',
    s:['Ein trockenes Stück Buche aussuchen','Auf 40 cm absägen','Kopf und Griff anzeichnen','Den Griff dünner schnitzen','Alles mit Raspel und Schleifpapier glätten','Mit heißem Wasser abspülen und gut trocknen lassen'],
    merk:['Buche ist hart und gibt keinen Geschmack ab.','Ohne Lack, denn der Kopf steht im Kraut.','Gestampft wird, bis der Saft über dem Kraut steht.']},
  regal:{g:'vorrat',n:'Kellerregal',img:'vorratsregal',ob:1,ort:'vorrat',w:60,p:14,t:40,mat:{bretter:5},wz:['Säge','Schrauben und Schraubendreher','Handbohrer','Wasserwaage'],falsch:['Spanplatte','Wäscheleine'],
    nutz:'Mehr Platz: Du kannst drei Töpfe Sauerkraut gleichzeitig ansetzen statt zwei.',
    s:['Die Bretter für Seiten und Böden zusägen','Die Schraubenlöcher vorbohren','Die Böden zwischen die Seitenwände schrauben','Hinten eine schräge Leiste gegen das Wackeln anschrauben','Aufstellen und mit der Wasserwaage ausrichten','Oben an der Wand festschrauben'],
    merk:['Vorräte mögen es kühl, dunkel und trocken.','Auf jedes Glas gehört das Datum.','Schwere Töpfe stehen unten.']},
  beet:{g:'hof',""")
rep("hof:'Für Hof und Garten'","hof:'Für Hof und Garten',vorrat:'Für die Vorratskammer'")
rep("`<svg class=\"${kl}\" viewBox=\"0 0 80 80\" aria-hidden=\"true\">${fruehbeetBild()}</svg>`","`<svg class=\"${kl}\" viewBox=\"0 0 80 80\" aria-hidden=\"true\">${PLAN[k].icon==='hobelBild'?hobelBild():PLAN[k].icon==='stampferBild'?stampferBild():fruehbeetBild()}</svg>`")

# --- Plätze ---
rep("img:'insektenhotel',w:45","img:'insektenhotel_dunkel',w:45")
rep("t:14,hof:[194,236,62],","t:14,ort:'wiese',")
rep("t:22,hof:[104,104,44],","t:22,hof:[199,222,54],pfahl:1,")
rep("t:24,hof:[164,166,44],","t:24,hof:[0,-52,50],tf:'translate(150 226) skewX(14) skewY(10) scale(.62 1)',")
rep("img:'fruehbeet',w:75","img:'fruehbeet',ort:'garten',w:75")
rep("p:16,t:36,hof:[598,268,76],","p:16,t:36,")
a=s.index("  Object.entries(PLAN).forEach(([k,p])=>{if(!(st.hofbau&&st.hofbau[k]))return;"); e=s.index('\n',a)
s=s[:a]+'  s+=werkHof();'+s[e:]
rep("const planHat=","""// Wo die Bauten stehen: auf dem Hof, auf der Wiese, im Garten oder in der Vorratskammer
const ORT={hof:'steht auf dem Hof',wiese:'liegt auf der Wiese',garten:'steht in deinem Garten',vorrat:'steht in der Vorratskammer'};
const ortText=p=>ORT[p.ort||'hof'];
const werkHof=()=>Object.entries(PLAN).map(([k,p])=>{if(!(st.hofbau&&st.hofbau[k])||!p.hof)return'';const [x,y,w]=p.hof;
  const b=p.img?`<image class="hz" data-hof="werk" href="img/motive/${p.img}.webp" x="${x}" y="${y}" width="${w}" height="${w}"${p.tf?` transform="${p.tf}"`:''}/>`:'';
  // Futterhaus: auf einen Stamm gesetzt, gut von der Stube aus zu sehen
  return p.pfahl?`<ellipse cx="${x+w/2}" cy="${y+w+34}" rx="17" ry="4" fill="#000" opacity=".3"/><path d="M${x+w/2-4} ${y+w-8} h8 l1 42 h-10 Z" fill="#5d4128" stroke="#33200f" stroke-width="1.5"/><path d="M${x+w/2-12} ${y+w-7} L${x+w/2} ${y+w+7} L${x+w/2+12} ${y+w-7}" fill="none" stroke="#4a3220" stroke-width="3"/>`+b:b}).join('');
const werkWiese=()=>st.ort==='wiese'&&st.hofbau&&st.hofbau.igel?`<g pointer-events="none" transform="translate(${X({x:1150/MW,y:900/MH})} ${Y({x:1150/MW,y:900/MH})}) scale(${MK})"><ellipse cy="38" rx="62" ry="13" fill="#000" opacity=".25"/><image href="img/motive/totholz_haufen.webp" x="-75" y="-90" width="150" height="150"/></g>`:'';
const gartenBeetBild=()=>st.hofbau&&st.hofbau.beet?`<img src="img/motive/fruehbeet.webp" alt="Dein Frühbeet" style="float:right;width:72px;height:72px;object-fit:contain">`:'';
// Vorratskammer: was die Bauten beim Sauerkraut bringen
const topfMax=()=>st.hofbau&&st.hofbau.regal?3:2;
const topfPortionen=f=>Math.max(2,4-Math.max(0,f-(st.hofbau&&st.hofbau.stampfer?1:0)))+(st.hofbau&&st.hofbau.hobel?1:0);
const planGesperrt=k=>PLAN[k].ort==='garten'&&nbHand().g<HANDN&&!(st.hofbau||{})[k];
const planHat=""")
# Figur auf der Karte liegt über dem Haufen
rep("  // Figur\n","  s+=werkWiese();\n  // Figur\n")
rep("zeig(`<b>Dein Garten im ${MON[m]}.</b>","zeig(`${gartenBeetBild()}<b>Dein Garten im ${MON[m]}.</b>")
rep("'✓ steht auf dem Hof'","'✓ '+ortText(p)")
rep("${p.n} steht jetzt auf dem Hof. ${p.nutz}","${p.n} ${ortText(p).replace(' ',' jetzt ')}. ${p.nutz}")
rep("Das erste Stück bleibt auf dem Hof,","Das erste Stück bleibt bei dir,")
rep("data-w=\"kauf\"${st.know<p.w?' disabled':''}>Bauplan erwerben: ${p.w} Wissen</button>","data-w=\"kauf\"${st.know<p.w||planGesperrt(k)?' disabled':''}>Bauplan erwerben: ${p.w} Wissen</button>${planGesperrt(k)?'<p class=\"hint\">Dafür brauchst du zuerst deinen eigenen Garten.</p>':''}")
rep("if(planHat(wk.k)||st.know<p.w)return;","if(planHat(wk.k)||planGesperrt(wk.k)||st.know<p.w)return;")
# --- Sauerkraut ---
rep("return h+(T.length<2?","return h+(T.length<topfMax()?")
rep("T.length>=2)return;kr={art:'setzen'","T.length>=topfMax())return;kr={art:'setzen'")
rep("p:Math.max(2,4-kr.f)","p:topfPortionen(kr.f)")
open('index.html','w',encoding='utf-8').write(s)
