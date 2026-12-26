// ---------- Altes Handwerk: drei neue Pläne, Meisterstück, Verschenken, Weitergeben, Markt, Meisterwand ----------
Object.assign(MAT,{
  nessel:{n:'Brennnesselstängel',e:'Bündel',wo:'im Wald und auf der Wiese, August bis Oktober'},
  gruenholz:{n:'Frisches Birkenholz',e:'Stück',t:2},
  steine:{n:'Feldsteine',e:'Karre',t:2},
  schotter:{n:'Schotter',e:'Sack',t:1}});
PGRUPPE.hand='Altes Handwerk';
ORT.kueche='hängt in der Küche';ORT.zeug='liegt in Opas Werkstatt';
S.schilfnessel=`<svg viewBox="0 0 80 80">${[22,34,46,58].map((x,i)=>`<path d="M${x} 74 Q${x+(i%2?6:-4)} 40 ${x+(i%2?2:8)} 8" fill="none" stroke="#7f9a3a" stroke-width="4" stroke-linecap="round"/>`).join('')}<path d="M16 56 h50" stroke="#c9a06a" stroke-width="5" stroke-linecap="round"/></svg>`;
Object.assign(PLAN,{
  schnur:{g:'hand',n:'Nesselschnur',ob:1,icon:'schnur',ort:'zeug',gibt:'schnur',w:25,p:6,t:0,lehrt:'Die Schäferin',mat:{nessel:2},wz:['Handschuhe','Eimer mit Wasser','Klopfholz'],falsch:['Kochtopf','Leim'],
    nutz:'Jedes Mal entsteht ein Knäuel Schnur für deine anderen Baupläne.',
    s:['Stängel schneiden und die Blätter von oben nach unten abstreifen','Die Stängel zwei bis vier Wochen ins Wasser legen','Abwaschen und draußen trocknen','Die Stängel mit dem Holz weich klopfen','Die Fasern vom holzigen Kern abziehen','Zwei Faserbündel gegeneinander zur Schnur verdrehen'],
    merk:['Das Liegen im Wasser heißt Rösten. Zu lange macht die Fasern brüchig.','Die Brennnessel war neben Flachs und Hanf lange eine wichtige Faserpflanze.','Schneide nur eine Handvoll, Raupen brauchen die Nesseln auch.']},
  loeffel:{g:'hand',n:'Kochlöffel',ob:1,icon:'loeffel',ort:'kueche',w:35,p:8,t:12,lehrt:'Der Schreiner',mat:{gruenholz:1},wz:['Beil','Schnitzmesser','Löffelmesser'],falsch:['Eibenholz','Lack'],
    nutz:'Mit dem eigenen Löffel bringt jedes Gericht, das du kochst, 1 Punkt mehr.',
    s:['Das Holzstück der Länge nach spalten','Die Kernseite glatt hauen, bis das Mark ganz weg ist','Den Umriss aufzeichnen und grob heraushauen','Die Mulde mit dem Löffelmesser quer zur Faser ausheben','Stiel und Unterseite sauber schneiden','Zehn Tage schattig trocknen lassen und dann einölen'],
    merk:['Frisches Holz schneidet sich leicht, trockenes macht Blasen.','Bleibt das Mark drin, reißt der Löffel.','Eibe ist giftig und kommt nie in die Küche.']},
  mauer:{g:'hand',n:'Trockenmauer',ob:1,icon:'mauer',fest:1,hof:[505,268,90],w:55,p:14,t:0,lehrt:'Der Müller',mat:{steine:4,schotter:2},wz:['Spaten','Wasserwaage','Handschuhe'],falsch:['Mörtel','Blumenerde'],
    nutz:'Eidechsen ziehen ein. Von April bis September bringt dir das jeden Monat 2 Punkte.',
    s:['An sonniger Stelle 20 cm tief ausheben','Schotter als Fundament einfüllen','Die großen Steine ganz nach unten setzen','Jeden Stein auf zwei andere legen und lange Steine quer nach hinten','Die Mauer leicht nach hinten neigen und mit Schotter hinterfüllen','Oben mit den flachsten Steinen abschließen'],
    merk:['Keine Fuge läuft durch zwei Reihen.','Selbst bauen nur bis etwa 50 bis 70 cm Höhe.','Steine aus Haufen in der Landschaft bleiben liegen, dort wohnen schon Tiere.']}});
const HWBILD={
  schnur:()=>`<ellipse cx="40" cy="44" rx="26" ry="22" fill="#b7a46a" stroke="#5a3a1e" stroke-width="2"/>`+[-14,-6,2,10].map(d=>`<path d="M16 ${44+d} Q40 ${30+d} 64 ${46+d}" fill="none" stroke="#7d6a34" stroke-width="2"/>`).join('')+`<path d="M62 56 q10 10 4 18" fill="none" stroke="#7d6a34" stroke-width="3"/>`,
  loeffel:()=>zP('M46 10 Q66 10 66 28 Q66 40 52 40 L22 72 L14 64 L44 34 Q32 18 46 10 Z','#d8b47a',2)+`<ellipse cx="51" cy="24" rx="9" ry="10" fill="#a9743f"/>`,
  mauer:()=>[[6,56,24],[32,56,20],[54,56,20],[10,40,20],[32,40,26],[60,40,12],[16,24,22],[40,24,20]].map(([x,y,w],i)=>zR(x,y,w,15,i%2?'#a8a296':'#bdb7a8',5)).join('')};
Object.assign(ZEICH,{
  schnur:()=>zT(170,50,'Aus zwei Faserbündeln wird eine Schnur','middle',11)+
    [0,1,2,3,4,5,6,7].map(i=>zL(30+i*34,110,64+i*34,140,'#7d6a34',7)+zL(30+i*34,140,64+i*34,110,'#b7a46a',7)).join('')+zM(30,175,302,175,'so lang du willst')+zT(170,205,'Jedes Bündel rechts drehen, beide links zusammenlegen','middle',10.5),
  loeffel:()=>zT(100,44,'von oben','middle',11)+zP('M40 80 Q96 62 110 100 Q96 138 40 120 Q24 100 40 80 Z','#d8b47a')+zP('M108 92 L300 94 L300 108 L108 108 Z','#d8b47a')+`<ellipse cx="66" cy="100" rx="30" ry="18" fill="#a9743f"/>`+zM(30,160,300,160,'30')+zM(20,76,20,124,'7')+zT(170,200,'Das Mark in der Mitte des Holzes muss weg','middle',11)+zT(170,222,'Maserung läuft der Länge nach','middle',11),
  mauer:()=>zT(170,42,'Schnitt durch die Mauer','middle',11)+zP('M70 200 L250 200 L250 224 L70 224 Z','#cfc9b8')+[0,1,2,3].map(i=>zR(92+i*6,176-i*32,70,30,'#bdb7a8',6)+zR(166+i*6,176-i*32,52,30,'#a8a296',6)).join('')+zP('M230 80 L262 80 L262 200 L230 200 Z','#cfc9b8')+zM(60,200,60,224,'20')+zM(284,80,284,200,'50 bis 70')+zT(110,70,'10° geneigt','middle',11)+zT(170,243,'unten Schotter, hinten Schotter, keine Erde, kein Mörtel','middle',10.5)});
FRISCH.thymian=['Thymian',/Thymian/];

// Meisterstück: ab dem dritten Stück, wenn kein Fehler dabei war
const hwM=k=>!!(st.meister&&st.meister[k]);
const HWM={
  besen:'Noch ein Ei mehr: zwei Eier extra jeden Monat.',schnur:'Du drehst zwei Knäuel statt einem.',korb:'Aus jedem Fund an Reisig, Schilf und Weide werden drei.',
  loeffel:'Der Bonus eines Gerichts hält einen Monat länger.',mauer:'In den Fugen wächst Thymian: Von Mai bis September erntest du welchen.',
  igel:'Jede Ernte im Garten bringt 3 Punkte mehr statt 2.',insekt:'Die Wildbienen bestäuben fleißig: jede Ernte im Garten 1 Punkt mehr.',nist:'Die Meisen holen Raupen: jede Ernte im Garten 1 Punkt mehr.',
  futter:'Von November bis Februar bringt der Betrieb am Haus jeden Monat 3 Punkte.',rahmen:'Jede Anwendung in der Heilkunde bringt 3 Punkte mehr statt 2.',beet:'Jede Ernte im Garten bringt 1 Punkt mehr.',
  hobel:'Jeder Topf Sauerkraut gibt zwei Portionen mehr.',stampfer:'Zwei Fehler beim Ansetzen kosten keine Portion.',regal:'Vier Töpfe Sauerkraut gleichzeitig.'};
const hwEier=()=>st.hofbau&&st.hofbau.besen?(hwM('besen')?2:1):0;
const hwErnte=()=>(st.hofbau&&st.hofbau.igel?(hwM('igel')?3:2):0)+['insekt','nist','beet'].filter(hwM).length;
const hwName=()=>{const w=wbSt();return w.nm?escH(w.nm):''};
const hwWann=()=>`${MON[mon()]}, Jahr ${1+Math.floor((8+st.lvl)/12)}`;
const hwPruefen=k=>{if((st.gebaut||{})[k]>=3&&!wk.err&&!hwM(k)){st.meister=st.meister||{};st.meister[k]=hwWann();st.score+=10;return true}return false};
const hwMeisterText=k=>`<br><b>✨ Dein Meisterstück!</b> ${hwName()?`„Von ${hwName()}“ steht daran. `:''}+10 Punkte. ${HWM[k]||''}`;
// Nach dem Bauen: Meisterstück prüfen, Schnur ins Material, Mauer wird nicht verkauft
const hwNachBau=(k,erst)=>{const p=PLAN[k],neu=hwPruefen(k);let t='';
  if(p.gibt){const n=hwM(k)?2:1;matSt()[p.gibt]=matDa(p.gibt)+n;if(!erst&&st.bauten)st.bauten[k]=0;t=`<br>+${n} Knäuel Schnur (du hast ${matDa(p.gibt)}).`}
  if(p.fest&&!erst&&st.bauten)st.bauten[k]=0;
  return t+(neu?hwMeisterText(k):'')};

// Verschenken und Weitergeben
const hwWer=k=>{const n=(st.geschenkt||{})[k]||'';return n.includes('g')?'b':'g'};
const hwSchenken=k=>{if(!hwM(k)||!((st.bauten||{})[k]>0)||st.hws===st.lvl)return;const w=hwWer(k);
  st.bauten[k]--;st.hws=st.lvl;nbHand()[w]++;st.geschenkt=st.geschenkt||{};st.geschenkt[k]=(st.geschenkt[k]||'')+w;save();hud();tune([523,659,784,1046]);
  wk={k,ph:'fertig',msg:`🤝 Handschlag! ${NB[w].n} freut sich über dein Meisterstück und nimmt es mit nach Hause.`}};
const hwLehren=k=>{if(!hwM(k)||(st.gelehrt||{})[k])return;const w=Object.keys(st.gelehrt||{}).length%2?'b':'g';
  wk={k,ph:'ord',n:0,err:0,lehr:w,ord:shuffle(PLAN[k].s.map((_,i)=>i))}};
const hwGelehrt=()=>{const k=wk.k,w=wk.lehr;st.gelehrt=st.gelehrt||{};st.gelehrt[k]=w;nbHand()[w]++;save();hud();tune([523,659,784,1046]);
  wk={k,ph:'fertig',msg:`🤝 Handschlag! Du hast ${w==='g'?'dem Gärtner':'der Bäuerin'} gezeigt, wie es geht: ${PLAN[k].n}.`}};
const hwGeschenkt=w=>{const L=Object.keys(st.geschenkt||{}).filter(k=>st.geschenkt[k].includes(w)),G=Object.keys(st.gelehrt||{}).filter(k=>st.gelehrt[k]===w);
  return (L.length?`<br>Bei ${w==='g'?'ihm':'ihr'} siehst du deine Geschenke: <b>${L.map(k=>PLAN[k].n).join(', ')}</b>.`:'')+(G.length?`<br>Selbst gemacht, so wie du es gezeigt hast: <b>${G.map(k=>PLAN[k].n).join(', ')}</b>.`:'')};

// Handwerkermarkt: einmal im Jahr, September bis November, ab fünf Meisterstücken
const hwAnzahl=()=>Object.keys(st.meister||{}).length;
const hwJahr=()=>1+Math.floor((8+st.lvl)/12);
const hwMarktOffen=()=>hwAnzahl()>=5&&mon()>=8&&mon()<=10&&st.hwm!==hwJahr();
const hwMarkt=()=>{if(!hwMarktOffen())return;const t=5*hwAnzahl();st.hwm=hwJahr();st.taler=(st.taler||0)+t;save();hud();tune([523,659,784,1046]);showHof();
  zeig(`<b>Handwerkermarkt auf deinem Hof!</b> Die Leute aus dem Dorf sehen dir zu und bestaunen deine ${hwAnzahl()} Meisterstücke. In deiner Kasse klingeln <b>${t} Taler</b>. Nächstes Jahr im Herbst kommen sie wieder.`,bildS('henkelkorb'),{btn:'Schön',zu:()=>showHof()})};

// Meisterwand
const hwWandHtml=()=>{const L=Object.entries(st.meister||{}).filter(([k])=>PLAN[k]);
  return `<div class="wkopf"><button class="go alt" type="button" data-w="${wk.von==='stube'?'zu':'liste'}">← Zurück</button><h2>Meisterwand</h2><span>${L.length} ${L.length===1?'Meisterstück':'Meisterstücke'}</span></div>`+
  (L.length?`<div class="hwand">${L.map(([k,d])=>`<figure>${planBild(k,'wbi')}<figcaption><b>${PLAN[k].n}</b><br><small>${d}${hwName()?' · '+hwName():''}</small></figcaption></figure>`).join('')}</div>`:'<p>Hier ist noch Platz. Ein Meisterstück entsteht, wenn du etwas zum dritten Mal baust und dabei keinen Fehler machst.</p>')+
  `<p class="hint">Ab fünf Meisterstücken gibt es im Herbst den Handwerkermarkt auf deinem Hof.</p>`};

// Zusätze an der Werkbank, nach dem normalen Aufbau
const hwNachZeig=()=>{const c=$('werkC');
  if(!wk){c.querySelectorAll('.wbp').forEach(b=>{if(hwM(b.dataset.w.slice(2))){b.classList.add('meister');b.insertAdjacentHTML('afterbegin','<em>✨</em>')}});
    c.insertAdjacentHTML('beforeend',`<p><button class="go" type="button" data-hw="wand">✨ Meisterwand (${hwAnzahl()})</button></p>`);return}
  if(wk.ph!=='plan')return;const k=wk.k,p=PLAN[k];if(!p)return;
  const box=c.querySelector('.wzwei>div:last-child');if(!box)return;
  let h=p.lehrt?`<p class="hn">${p.lehrt} zeigt dir dieses Handwerk.</p>`:'';
  if(hwM(k)){h+=`<p class="hwm">✨ <b>Meisterstück</b> (${st.meister[k]}${hwName()?', von '+hwName():''})<br>${HWM[k]||''}</p>`;
    if((st.bauten||{})[k]>0)h+=st.hws===st.lvl?'<p class="hn">In diesem Monat hast du schon etwas verschenkt.</p>':`<button class="go" type="button" data-hw="schenk">Verschenken an ${hwWer(k)==='g'?'den Gärtner':'die Bäuerin'}</button> `;
    if(!(st.gelehrt||{})[k])h+='<button class="go alt" type="button" data-hw="lehr">Einem Nachbarn zeigen</button>'}
  else if((st.gebaut||{})[k])h+=`<p class="hn">Meisterstück: Baue es zum dritten Mal ohne Fehler (bisher ${st.gebaut[k]}×).</p>`;
  box.insertAdjacentHTML('beforeend',h)};
$('werkP').addEventListener('click',e=>{const b=e.target.closest('[data-hw]');if(!b)return;const a=b.dataset.hw;
  if(a==='wand')wk={wand:1};else if(a==='schenk')hwSchenken(wk.k);else if(a==='lehr')hwLehren(wk.k);werkZeig();$('werkC').scrollTop=0});
// Meisterwand in der Guten Stube
const hwStube=()=>{const r=$('raumB');if(!r||hr!=='stube'||!hwAnzahl())return;
  r.insertAdjacentHTML('beforeend','<button class="rs hwknopf" type="button" data-hwstube="1" style="left:380px;top:318px">✨ Meisterwand</button>')};
$('hutC').addEventListener('click',e=>{if(!e.target.closest('[data-hwstube]'))return;st.werk=st.werk||{};wk={wand:1,von:'stube'};$('werkP').style.display='grid';werkZeig();$('werkC').scrollTop=0});

// Auf dem Hof: goldene Sterne an den Meisterstücken, die Mauer und der Markt
const hwMauerHof=()=>{if(!(st.hofbau&&st.hofbau.mauer))return'';const [x,y,w]=PLAN.mauer.hof;return `<svg class="hz" data-hof="werk" x="${x}" y="${y}" width="${w}" height="${w}" viewBox="0 0 80 80" overflow="visible">${HWBILD.mauer()}</svg>`};
const werkHof=()=>hwMauerHof()+werkHof0()+Object.keys(st.meister||{}).filter(k=>PLAN[k]&&PLAN[k].hof&&(st.hofbau||{})[k]).map(k=>{const [x,y,w]=PLAN[k].hof;
    return `<text pointer-events="none" x="${x+w-4}" y="${y+14}" font-size="18" fill="#ffd54a" stroke="#6b4a10" stroke-width="3" paint-order="stroke">★</text>`}).join('')+
  (hwMarktOffen()?'<g class="hz" data-hof="hwm" transform="translate(560 190)" tabindex="0" role="button" aria-label="Handwerkermarkt"><rect x="-88" y="-14" width="176" height="28" rx="14" fill="#ffe08a" stroke="#8a5a32" stroke-width="2.5"/><text y="5" text-anchor="middle" font-family="Grandstander,sans-serif" font-weight="800" font-size="14" fill="#3a2410">❗ Handwerkermarkt</text></g>':'');
$('hofP').addEventListener('click',e=>{if(e.target.closest('[data-hof="hwm"]'))hwMarkt()});

// Was Mauer und Meisterstücke beim Monatswechsel bringen
const werkMonat=()=>{let t=werkMonat0();const m=mon(),H=st.hofbau||{};
  if(H.mauer&&m>=3&&m<=8){st.score+=2;t+='Die Eidechsen sonnen sich auf deiner Mauer: <b>+2 Punkte</b>. '}
  if(hwM('mauer')&&m>=4&&m<=8){frisch().thymian++;t+='In den Mauerfugen erntest du <b>Thymian</b>. '}
  if(hwM('futter')&&(m>=10||m<=1)){st.score+=3;t+='Gäste am Futterhaus: <b>+3 Punkte</b>. '}
  return t};
