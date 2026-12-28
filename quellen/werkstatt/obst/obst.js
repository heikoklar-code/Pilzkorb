// ===== Streuobstwiese: Obstbäume und Haselnuss (Werkstatt "obst", Fassung 2) =====
// Zeit wie im Garten: ein Waldstück = ein Monat (st.lvl, mon()). Monate: 0 = Januar.
const OBST_WARTE=9; // Monate vom Pflanzen bis zur ersten Ernte (gerafft, änderbar)
const OBST_PFLANZ=[9,10,2,3]; // Oktober, November, März, April
const OBST_HECKE=[0,1,9,10,11]; // Heckenschnitt nur von Oktober bis Februar (Vogelbrut)
const OBST={
 apfel:{n:'Apfel',f:'Äpfel',ic:'🍎',frisch:'apfel',zwei:1,ernte:[8,9],schnitt:[1,2],
  q:['Woran merkst du, dass ein Apfel pflückreif ist?',['Er löst sich beim Anheben und leichten Drehen','Seine Kerne sind noch weiß','Er hat rote Backen']]},
 birne:{n:'Birne',f:'Birnen',ic:'🍐',frisch:'birne',zwei:1,ernte:[8,9],schnitt:[1,2],
  q:['Wann pflückst du Birnen?',['Wenn sie noch fest sind und die Schale gelbgrün wird','Wenn sie ganz gelb und weich am Baum hängen','Erst nach dem ersten starken Frost']]},
 kirsche:{n:'Süßkirsche',f:'Kirschen',ic:'🍒',frisch:'kirsche',zwei:1,ernte:[5,6],schnitt:[6,7],
  q:['Wann schneidest du einen Kirschbaum am besten?',['Gleich nach der Ernte','Bei strengem Frost im Januar','Während er blüht']]},
 sauerkirsche:{n:'Sauerkirsche',f:'Sauerkirschen',ic:'🍒',frisch:'sauerkirsche',ernte:[6],schnitt:[6,7],
  q:['Braucht die Sauerkirsche Schattenmorelle einen zweiten Baum?',['Nein, sie ist selbstfruchtbar','Ja, immer zwei verschiedene','Ja, eine Süßkirsche gleich daneben']]},
 zwetschge:{n:'Zwetschge',f:'Zwetschgen',ic:'🟣',frisch:'zwetschge',ernte:[8],schnitt:[8,9],
  q:['Woran erkennst du reife Hauszwetschgen?',['Sie sind blau und innen nicht mehr grünlich','Sie sind außen noch grün','Sie sind hart wie ein Stein']]},
 quitte:{n:'Quitte',f:'Quitten',ic:'🍋',frisch:'quitte',ernte:[9],schnitt:[1,2],
  q:['Was machst du mit dem Flaum, bevor du Quitten verarbeitest?',['Abreiben','Mitkochen, er süßt','Mit Öl einreiben und dranlassen']]},
 hasel:{n:'Hasel',f:'Haselnüsse',ic:'🌰',vorrat:'hasel',zwei:1,wind:1,hecke:1,auch:1,ernte:[8],schnitt:[0,1,11],
  q:['Was tust du nach der Ernte mit den Haselnüssen?',['Gleich luftig in der Schale trocknen, höchstens bei 40 Grad','Feucht in einen Beutel stecken','Bei 200 Grad im Ofen trocknen']]},
 walnuss:{n:'Walnuss',f:'Walnüsse',ic:'🌳',frisch:'walnuss',wind:1,hecke:1,ernte:[8,9],schnitt:[6,7],
  q:['Wie trocknest du Walnüsse?',['In einer Lage, luftig und regengeschützt, täglich wenden','Nass in einem Sack','Mit der grünen Hülle im Eimer']]},
 holunder:{n:'Holunder',f:'Holunderbeeren',ic:'🫐',vorrat:'holu',hecke:1,ernte:[7,8],schnitt:OBST_HECKE,
  q:['Wie isst du Holunderbeeren?',['Nur gekocht','Roh vom Strauch','Halbreif und grün']]},
 schlehe:{n:'Schlehe',f:'Schlehen',ic:'🔵',vorrat:'schlehe',hecke:1,ernte:[9,10],schnitt:OBST_HECKE,
  q:['Wann schmecken Schlehen milder?',['Nach dem ersten Frost','Gleich im Juni','Wenn sie noch grün sind']]},
 hage:{n:'Hagebutte',f:'Hagebutten',ic:'🌹',vorrat:'hage',hecke:1,ernte:[9,10],schnitt:OBST_HECKE,
  q:['Was nimmst du aus den Hagebutten heraus, bevor du Mus kochst?',['Die Kerne mit den feinen Härchen','Die rote Schale','Gar nichts']]}};
Object.assign(FRISCH,{apfel:['Äpfel',/Äpfel|\bApfel(?!essig)/],birne:['Birnen',/Birne/],kirsche:['Kirschen',/Kirsche/],
 sauerkirsche:['Sauerkirschen',/Sauerkirsch/],zwetschge:['Zwetschgen',/Zwetschge/],quitte:['Quitten',/Quitte/],walnuss:['Walnüsse',/Walnuss|Walnüsse/]});
// Krankheiten und Schädlinge: b = betroffene Arten, m = Monate, z = was du siehst, t = richtige Hilfe (zuerst), dann zwei falsche
const OKRANK={
 feuerbrand:{n:'Feuerbrand',b:['apfel','birne','quitte'],m:[4,5,6,7],z:'Blüten und junge Triebe sind braunschwarz und welk. Die Triebspitzen krümmen sich wie ein Haken.',
  t:['Weit ins gesunde Holz zurückschneiden, nicht kompostieren, Werkzeug mit Alkohol säubern, der Gartenberatung Bescheid sagen','Die Zweige häckseln und auf den Kompost werfen','Abwarten, das wächst sich aus']},
 schorf:{n:'Schorf',b:['apfel','birne'],m:[4,5,6,7,8],z:'Auf Blättern und Früchten sitzen rundliche, schwarzgrüne, samtige Flecken.',
  t:['Falllaub bis März wegräumen und die Krone luftig auslichten','Das Laub den ganzen Winter liegen lassen','Die Krone jeden Abend nass spritzen']},
 mehltau:{n:'Mehltau',b:['apfel'],m:[3,4,5],z:'Die Triebspitzen sehen aus wie mit Mehl bestäubt.',
  t:['Die befallenen Spitzen bis ins gesunde Holz abschneiden','Kräftig mit Stickstoff düngen','Alles dranlassen']},
 spitzen:{n:'Spitzendürre (Monilia)',b:['kirsche','sauerkirsche'],m:[3,4,5],z:'Nach der Blüte vertrocknen ganze Zweigspitzen, die braunen Blüten bleiben hängen.',
  t:['Kranke Triebe bis ins gesunde Holz zurückschneiden','Die trockenen Spitzen bis zum nächsten Jahr lassen','Mehr gießen, sie haben nur Durst']},
 faeule:{n:'Fruchtfäule (Monilia)',b:['apfel','birne','zwetschge','kirsche','sauerkirsche'],m:[5,6,7,8],z:'Früchte faulen braun, mit hellen Pusteln, oft in Ringen.',
  t:['Faule und eingetrocknete Früchte absammeln, nicht kompostieren','Die eingetrockneten Früchte am Baum lassen','Die faulen Stellen mit einkochen']},
 krebs:{n:'Obstbaumkrebs',b:['apfel','birne'],m:[2,3,4,8],z:'Am Ast ist eine eingesunkene, offene Wunde mit wulstigem Rand.',
  t:['Bis ins gesunde Holz herausschneiden und das Werkzeug säubern','Die Wunde mit feuchter Erde zustopfen','Bei Regen ein bisschen daran ritzen']},
 rost:{n:'Birnengitterrost',b:['birne'],m:[5,6,7,8],z:'Die Birnenblätter haben leuchtend orange Flecken.',
  t:['Wenige Flecken sind harmlos. Bei vielen nach Wacholder in der Nähe schauen, dort überwintert der Pilz','Den Birnbaum sofort fällen','Jedes Blatt mit Öl einreiben']},
 wickler:{n:'Apfelwickler',b:['apfel'],m:[5,6,7,8],z:'Im Apfel ist ein Bohrloch mit braunen Krümeln.',
  t:['Befallene Äpfel gleich absammeln und entsorgen','Die Äpfel liegen lassen','Den Baum im Juni kahl schneiden']},
 spanner:{n:'Frostspanner',b:['apfel','birne','kirsche','sauerkirsche','zwetschge'],m:[3,4],z:'Die jungen Blätter sind voller Löcher, kleine grüne Raupen fressen daran.',
  t:['Raupen ablesen und im Oktober einen Leimring um den Stamm legen','Die Meisen vertreiben','Jetzt im April den Baum fällen']},
 fliege:{n:'Kirschfruchtfliege',b:['kirsche'],m:[5,6],z:'In den Kirschen sitzen kleine weiße Maden.',
  t:['Alle Kirschen ernten, auch die heruntergefallenen, und nächstes Jahr Gelbtafeln zur Beobachtung aufhängen','Die befallenen Kirschen am Baum lassen','Nur noch späte Sorten pflanzen']},
 bohrer:{n:'Haselnussbohrer',b:['hasel'],m:[7,8],z:'Manche Nüsse sind viel zu früh braun und haben ein kreisrundes Loch.',
  t:['Die befallenen Nüsse absammeln','Sie mit den guten zusammen trocknen','Den Strauch mehr gießen']}};
const obstSt=()=>{const S0=st.obst=st.obst||{b:[],gut:0,da:0};while(S0.b.length<12)S0.b.push(null);S0.lager=S0.lager||{};S0.reiser=S0.reiser||{};return S0};
const obstAnz=a=>obstSt().b.filter(b=>b&&b.a===a).length;
const obstSeit=(x,n)=>x==null||st.lvl-x>=n;
// Welche Pflege steht an? Höchstens eine je Baum und Monat.
const obstPflege=b=>{const O=OBST[b.a],alt=st.lvl-b.m,m=mon();
 if(!b.schutz&&alt<3)return ['schutz',O.hecke?'Mulchen':'Stamm schützen'];
 if(alt<12&&[4,5,6,7].includes(m)&&b.giess!==st.lvl)return ['giess','Gießen'];
 if(alt>=3&&O.schnitt.includes(m)&&obstSeit(b.schnitt,6))return ['schnitt',O.hecke?'Auslichten':'Schneiden'];
 if(m===9&&alt>=1&&['apfel','birne','kirsche','sauerkirsche','zwetschge'].includes(b.a)&&obstSeit(b.ring,6))return ['ring','Leimring'];
 if([1,2].includes(m)&&!b.v&&obstSt().reiser[b.a]>0)return ['veredeln','Veredeln'];
 return null};
const obstZwei=b=>!OBST[b.a].zwei||!!b.v||obstAnz(b.a)>1;
const obstReif=b=>obstZwei(b)&&st.lvl-b.m>=OBST_WARTE&&OBST[b.a].ernte.includes(mon())&&obstSeit(b.ernte,6);
// Einmal je Monat kann sich eine Krankheit oder ein Schädling zeigen
const obstKrankNeu=()=>{const S0=obstSt();if(S0.km===st.lvl)return;S0.km=st.lvl;
 const L=[];S0.b.forEach(b=>{if(b&&!b.k&&st.lvl-b.m>=2)Object.keys(OKRANK).forEach(k=>{const K=OKRANK[k];if(K.b.includes(b.a)&&K.m.includes(mon())&&!(k==='spanner'&&!obstSeit(b.ring,8)))L.push([b,k])})});
 if(L.length&&R()<.4){const [b,k]=rnd(L);b.k=k}save()};
let oFrage=null,oPlatz=-1,oTeil=0;
const obstZu={btn:'Zum Garten',zu:()=>gartenZeig(),bg:'garten_eigen'};
const obstBack={btn:'Zurück',zu:()=>obstZeig(),bg:'garten_eigen'};
const obstKnopf=(a,t,alt=1)=>`<button class="go${alt?' alt':''}" type="button" data-o="${a}">${t}</button>`;
// Frage stellen: die erste Antwort ist richtig, angezeigt wird gemischt
const obstFrage=(kopf,q,ant,fertig,bild='🧑‍🌾')=>{const o=shuffle(ant.map((t,j)=>[t,j===0]));oFrage={o,richtig:ant[0],fertig};
 zeig(`${kopf?kopf+'<br>':''}${q}<style>.obstF>*{font-size:13px!important;min-height:30px!important;padding:2px 10px!important;line-height:1.2}</style><div class="nbG obstF">${o.map(([t],j)=>`<button class="go alt" type="button" data-oq="${j}">${t}</button>`).join('')}</div>`,nbBild(bild),obstBack)};
const obstSagen=(t,bild='🌳')=>{save();hud();zeig(t,nbBild(bild),obstBack)};
const obstLagerAnz=()=>Object.values(obstSt().lager).reduce((a,x)=>a+x,0);
const obstFallBaum=()=>[7,8,9].includes(mon())&&obstSt().fm!==st.lvl&&obstSt().b.some(b=>b&&['apfel','birne','zwetschge'].includes(b.a)&&st.lvl-b.m>=OBST_WARTE&&obstZwei(b));
const obstZeig=msg=>{if(nbHand().g<HANDN)return;const S0=obstSt(),m=mon();
 if(!S0.da){S0.da=1;S0.gut+=2;save();msg=msg||'Der Gärtner bringt dir <b>2 Jungbäume</b> zum Anfangen mit.'}
 obstKrankNeu();
 const feld=i=>{const b=S0.b[i];
   if(!b)return S0.gut>0&&OBST_PFLANZ.includes(m)?obstKnopf('platz:'+i,'＋ Pflanzen'):'<span class="beet leer">frei</span>';
   const O=OBST[b.a],p=obstPflege(b);
   if(obstReif(b))return obstKnopf('ernte:'+i,`${O.ic} ${O.f} ernten`,0);
   if(b.k)return obstKnopf('krank:'+i,`🔍 ${O.n}: nachsehen`,0);
   if(p)return obstKnopf('pflege:'+i,`${O.ic} ${O.n}: ${p[1]}`);
   const r=b.m+OBST_WARTE-st.lvl;
   return `<span class="beet">${O.ic} ${O.n}: ${!obstZwei(b)?'braucht Partner':r>0?'wächst an':'trägt im '+MON[O.ernte[0]]}</span>`};
 const tun=[obstKnopf('teil',oTeil?'🍎 Zur Wiese':'🌿 Zur Hecke')];
 if(obstFallBaum())tun.push(obstKnopf('fall','🍂 Fallobst',0));
 if([8,9,10].includes(m)&&['apfel','birne','quitte'].some(k=>frisch()[k]>0)||obstLagerAnz()||S0.saft)tun.push(obstKnopf('keller','🧺 Obstkeller'));
 if([11,0,1].includes(m)&&S0.rm!==st.lvl&&(obstAnz('apfel')||obstAnz('birne')))tun.push(obstKnopf('reiser','✂️ Reiser schneiden'));
 if(!S0.bienen&&[2,3,4].includes(m)&&S0.b.some(b=>b))tun.push(obstKnopf('bienen','🐝 Bienen holen'));
 const ids=oTeil?[8,9,10,11]:[0,1,2,3,4,5,6,7];
 zeig(`<b>${oTeil?'Deine Hecke':'Deine Obstwiese'} im ${MON[m]}.</b> Jungpflanzen: ${S0.gut}${S0.bienen?' · 🐝':''}${msg?`<br><i>${msg}</i>`:''}<style>.obstG>*{min-width:0!important;min-height:44px!important;box-sizing:border-box;font-size:12.5px!important;padding:3px 4px!important;line-height:1.25}.obstT>*{font-size:12.5px!important;min-height:32px!important;padding:1px 8px!important}</style><div class="nbG obstG" style="display:grid;grid-template-columns:repeat(4,1fr);gap:5px">${ids.map(feld).join('')}</div><div class="nbG obstT">${tun.join('')}</div>`+
  (!OBST_PFLANZ.includes(m)?'<small>Gepflanzt wird im Herbst und im zeitigen Frühjahr.</small>':S0.gut<1?'<small>Neue Jungpflanzen bringt der Gärtner mit, wenn du ihm hilfst.</small>':''),nbBild(oTeil?'🌿':'🌳'),obstZu)};
const obstWahl=i=>{oPlatz=i;const hecke=i>7,L=Object.keys(OBST).filter(k=>hecke?OBST[k].hecke:!OBST[k].hecke||OBST[k].auch);
 zeig(`<b>Was pflanzt du?</b><div class="nbG obstW">${L.map(k=>obstKnopf('pflanz:'+k,`${OBST[k].ic} ${OBST[k].n}${obstAnz(k)?' ('+obstAnz(k)+')':''}`)).join('')}</div><small>${hecke?'Eine Hecke mit heimischen Sträuchern füttert Vögel und Insekten. Von der Hasel pflanzt du am besten zwei.':'Apfel, Birne, Süßkirsche und Hasel tragen erst richtig, wenn eine zweite Sorte in der Nähe blüht. Pflanz davon immer zwei.'}</small>`,nbBild('🌱'),obstBack)};
const obstPflanzen=k=>{const S0=obstSt();if(oPlatz<0||S0.b[oPlatz]||S0.gut<1||!OBST_PFLANZ.includes(mon())||!OBST[k])return;S0.gut--;S0.b[oPlatz]={a:k,m:st.lvl};oPlatz=-1;save();beep(440,.1);
 obstZeig(`${OBST[k].n} gepflanzt. ${OBST[k].hecke?'Gleich angießen und mit Laub mulchen.':'Der Knubbel unten am Stamm, die Veredelungsstelle, bleibt über der Erde. Gleich angießen!'}`)};
const obstPflegen=i=>{const b=obstSt().b[i];if(!b)return;const p=obstPflege(b);if(!p)return;const O=OBST[b.a];let t;
 if(p[0]==='veredeln'){obstFrage('<b>Veredeln.</b> Du setzt ein Reis einer zweiten Sorte auf deinen Baum.','Wie verbindest du Reis und Ast beim Kopulieren?',
   ['Gleich dick, lange glatte Schrägschnitte, fest verbinden und mit Wachs verstreichen','Ein dickes Stück mit Nagel an den Stamm schlagen','Das Reis neben den Baum in die Erde stecken'],(ok,richtig)=>{
   if(!ok){beep(260,.25,'square',200);return obstSagen(`„So wächst es nicht an. Merk dir: <b>${richtig}</b>.“`,'🧑‍🌾')}
   obstSt().reiser[b.a]--;b.v=1;st.know+=3;tune([523,659,784,1046]);obstSagen(`<b>Veredelt, +3 Wissen.</b> Jetzt blühen zwei Sorten an einem Baum. Er braucht keinen Partner mehr und trägt 1 Frucht mehr.`,'🧑‍🌾')});return}
 if(p[0]==='schutz'){b.schutz=1;t=O.hecke?'Du mulchst die junge Pflanze mit Laub. So bleibt der Boden feucht.':'Ein Pfahl als Halt, ein Drahtkorb um die Wurzeln gegen Wühlmäuse und ein Gitter um den Stamm gegen Hasen und Rehe.'}
 else if(p[0]==='giess'){b.giess=st.lvl;b.pfl=1;t='Im ersten Sommer braucht eine junge Pflanze Wasser, lieber selten und reichlich.'}
 else if(p[0]==='ring'){b.ring=st.lvl;t='Du legst einen Leimring dicht um Stamm und Pfahl. Die flügellosen Weibchen des Frostspanners kommen nicht mehr hinauf. Im Frühjahr nimmst du ihn wieder ab.'}
 else{b.schnitt=st.lvl;b.pfl=1;st.reisig=(st.reisig||0)+2;t=O.hecke?'Du nimmst alte Triebe bodennah heraus, damit junge nachkommen. Geschnitten wird nur von Oktober bis Februar, dann brütet kein Vogel darin. <b>+2 Reisig</b>.':b.a==='walnuss'?'Die Walnuss schneidet man wenig und im Sommer, dann blutet sie kaum. <b>+2 Reisig</b>.':'Du nimmst heraus, was nach innen wächst oder sich kreuzt, damit Licht und Luft in die Krone kommen. <b>+2 Reisig</b>.';
  if(b.a==='hasel'){st.ruten=(st.ruten||0)+3;t=t.replace('<b>+2 Reisig</b>','<b>+2 Reisig und +3 Haselruten</b>')}}
 save();beep(330,.1);obstZeig(t)};
const obstKrank=i=>{const b=obstSt().b[i];if(!b||!b.k)return;const K=OKRANK[b.k],andere=shuffle(Object.keys(OKRANK).filter(k=>k!==b.k&&OKRANK[k].b.includes(b.a)).concat(shuffle(Object.keys(OKRANK).filter(k=>k!==b.k&&!OKRANK[k].b.includes(b.a))))).slice(0,2);
 obstFrage(`<b>${OBST[b.a].n}:</b> ${K.z}`,'Was ist das?',[K.n,...andere.map(k=>OKRANK[k].n)],(ok)=>{
  if(!ok){beep(260,.25,'square',200);return obstSagen('„Schau noch einmal genau hin.“ Der Baum wartet auf der Wiese.','🧑‍🌾')}
  obstFrage(`<b>Richtig, ${K.n}.</b>`,'Was tust du?',K.t,(gut,richtig)=>{delete b.k;
   if(gut){b.pfl=1;st.know+=3;tune([880,1100,1320]);obstSagen('<b>Gut gemacht, +3 Wissen.</b> Der Baum erholt sich.','🧑‍🌾')}
   else{b.schaden=1;beep(260,.25,'square',200);obstSagen(`„Besser so: <b>${richtig}</b>.“ Diesmal trägt der Baum etwas weniger.`,'🧑‍🌾')}})})};
const obstErnten=i=>{const S0=obstSt(),b=S0.b[i];if(!b||!obstReif(b))return;const O=OBST[b.a],alt=st.lvl-b.m;
 const n=Math.max(1,Math.min(6,2+(b.pfl?1:0)+(alt>=24?1:0)+(alt>=36?1:0)+(S0.bienen&&!O.wind?1:0)+(b.v?1:0)-(b.k||b.schaden?1:0)));
 b.ernte=st.lvl;b.pfl=0;delete b.k;delete b.schaden;st.score+=3;if(O.vorrat)st.vorrat[O.vorrat]=(st.vorrat[O.vorrat]||0)+n;else frisch()[O.frisch]+=n;save();hud();tune([523,659,784]);
 obstFrage(`${O.ic} <b>${n} × ${O.f} geerntet, +3 Punkte.</b>`,`Der Gärtner fragt: „${O.q[0]}“`,O.q[1],(ok,richtig)=>{if(ok){st.know+=2;tune([880,1100,1320])}else beep(260,.25,'square',200);
  obstSagen(ok?'<b>Richtig, +2 Wissen.</b>':`„Nicht ganz. Merk dir: <b>${richtig}</b>.“`,'🧑‍🌾')})};
// Fallobst
const obstFall=()=>{if(!obstFallBaum())return;const S0=obstSt();
 obstFrage('<b>Unter den Bäumen liegt Fallobst.</b> Manches ist nur angestoßen, manches faul.','Wohin mit den faulen?',
  ['Ganz wegwerfen, nicht in Saft oder Mus','Die faule Stelle mitpressen, das merkt man nicht','Liegen lassen, das düngt'],(ok,richtig)=>{
  if(ok){st.know+=1;tune([880,1100])}else beep(260,.25,'square',200);S0.fm=st.lvl;save();hud();
  zeig(`${ok?'<b>Richtig, +1 Wissen.</b>':`Merk dir: <b>${richtig}</b>.`} Die angestoßenen verarbeitest du heute noch.<div class="nbG">${obstKnopf('mus','🔪 Zurechtschneiden (+3 Äpfel)',0)}${obstKnopf('saft','🧃 Saft pressen (+1 Flasche)',0)}</div>`,nbBild('🍂'),obstBack);S0.fallDa=1})};
const obstVerwerten=was=>{const S0=obstSt();if(!S0.fallDa)return;S0.fallDa=0;beep(440,.1);
 if(was==='mus'){frisch().apfel+=3;save();obstZeig('Du schneidest die braunen Stellen weg. 3 Äpfel für Küche und Vorrat.')}
 else{S0.saft=(S0.saft||0)+1;save();obstZeig('Eine Flasche Saft. Du findest sie im Obstkeller.')}};
// Obstkeller: Lagern und Saft
const obstKeller=msg=>{const S0=obstSt(),m=mon(),F=frisch(),L=S0.lager;
 // lange nicht nachgesehen: eine faule Frucht steckt die anderen an
 if(obstLagerAnz()&&S0.lm!=null&&st.lvl-S0.lm>=3){Object.keys(L).forEach(k=>L[k]=Math.floor(L[k]/2));S0.lm=st.lvl;save();msg='Lange nicht nachgesehen: Eine faule Frucht hat andere angesteckt. Die Hälfte ist verloren.'}
 const was=Object.keys(L).filter(k=>L[k]>0).map(k=>`${OBST[k].f} ${L[k]}`).join(' · ')||'noch nichts';
 const T=[];
 if([8,9,10].includes(m)&&['apfel','birne','quitte'].some(k=>F[k]>0))T.push(obstKnopf('ein','📥 Einlagern',0));
 if(obstLagerAnz()&&S0.dm!==st.lvl)T.push(obstKnopf('durch','👀 Durchsehen',0));
 if(obstLagerAnz())T.push(obstKnopf('raus','📤 Alles holen'));
 if(S0.saft)T.push(obstKnopf('verk','💰 1 Flasche Saft verkaufen (6 Taler)'));
 zeig(`<b>Dein Obstkeller.</b> Im Lager: ${was}. Saft: ${S0.saft||0}${msg?`<br><i>${msg}</i>`:''}<div class="nbG">${T.join('')}</div><small>Von Dezember bis April bringt Lagerobst beim Herausholen Punkte extra.</small>`,nbBild('🧺'),obstBack)};
const obstEin=()=>{obstFrage('<b>Einlagern.</b>','Welche Früchte kommen ins Lager?',['Nur heile, trockene, mit Stiel','Auch angestoßene, die reifen nach','Alle frisch gewaschen und noch nass'],(ok,r1)=>{
  if(!ok){beep(260,.25,'square',200);return obstKeller(`Merk dir: ${r1}. Versuch es noch einmal.`)}
  obstFrage('<b>Richtig.</b>','Wohin damit?',['Kühl und luftig, nicht neben die Kartoffeln','Warm neben den Ofen','Dicht an dicht zu den Kartoffeln'],(gut,r2)=>{
   if(!gut){beep(260,.25,'square',200);return obstKeller(`Merk dir: ${r2}. Versuch es noch einmal.`)}
   const S0=obstSt(),F=frisch();['apfel','birne','quitte'].forEach(k=>{if(F[k]>0){S0.lager[k]=(S0.lager[k]||0)+F[k];F[k]=0}});S0.lm=S0.dm=st.lvl;st.know+=1;save();hud();tune([880,1100]);obstKeller('Eingelagert, +1 Wissen.')},'🧺')},'🧺')};
const obstDurch=()=>{const S0=obstSt();if(S0.dm===st.lvl)return;S0.dm=S0.lm=st.lvl;const L=Object.keys(S0.lager).filter(k=>S0.lager[k]>0);let t='Alles noch heil.';
 if(L.length&&R()<.4){const k=rnd(L);S0.lager[k]--;t=`Du sortierst eine faule Frucht aus (${OBST[k].n}), bevor sie die anderen ansteckt.`}st.score+=1;save();hud();obstKeller(t+' +1 Punkt.')};
const obstRaus=()=>{const S0=obstSt(),F=frisch(),n=obstLagerAnz();if(!n)return;Object.keys(S0.lager).forEach(k=>{F[k]+=S0.lager[k];S0.lager[k]=0});
 let t='Zurück in die Küche.';if([11,0,1,2,3].includes(mon())){st.score+=2*n;t=`Frisches Obst mitten im Winter: <b>+${2*n} Punkte</b>.`}save();hud();obstKeller(t)};
const obstVerkauf=()=>{const S0=obstSt();if(!S0.saft)return;S0.saft--;st.taler=(st.taler||0)+6;save();hud();tune([660,880]);obstKeller('Verkauft, +6 Taler.')};
// Veredeln: Reiser schneiden (Winter)
const obstReiser=()=>{const S0=obstSt();if(S0.rm===st.lvl)return;
 obstFrage('<b>Edelreiser.</b> Im Winter ruht der Baum, jetzt schneidest du einjährige Triebe einer guten Sorte.','Wie hebst du sie bis zum Veredeln auf?',
  ['Kühl, etwas feucht und frostfrei','Auf der warmen Fensterbank','Trocken in der Sonne'],(ok,richtig)=>{
  if(!ok){beep(260,.25,'square',200);return obstSagen(`Merk dir: <b>${richtig}</b>.`,'🧑‍🌾')}
  S0.rm=st.lvl;['apfel','birne'].forEach(k=>{if(obstAnz(k))S0.reiser[k]=1});st.know+=1;obstSagen('<b>Gut eingeschlagen, +1 Wissen.</b> Im Februar oder März veredelst du damit: Apfel nur auf Apfel, Birne auf Birne.','✂️')})};
const obstBienen=()=>{obstFrage('<b>Opa bietet dir ein Bienenvolk für die Obstwiese an.</b>','Warum tragen die Bäume mit Bienen mehr?',
  ['Die Bienen tragen Blütenstaub von Blüte zu Blüte','Die Bienen vertreiben jeden Schädling','Bienen düngen die Wurzeln'],(ok,richtig)=>{
  if(!ok){beep(260,.25,'square',200);return obstSagen(`Merk dir: <b>${richtig}</b>.`,'🐝')}
  obstSt().bienen=1;st.know+=2;tune([523,659,784,1046]);obstSagen('<b>Das Volk steht, +2 Wissen.</b> Obstbäume und Blütensträucher tragen jetzt 1 Frucht mehr. Hasel und Walnuss nicht: Ihren Blütenstaub trägt der Wind.','🐝')},'🐝')};
$('fundP').addEventListener('click',e=>{const t=e.target;let b;
 if(t.closest('[data-owiese]')){oTeil=0;obstZeig()}
 else if((b=t.closest('[data-oq]'))){if(!oFrage)return;const F=oFrage,[,ok]=F.o[+b.dataset.oq];oFrage=null;F.fertig(ok,F.richtig)}
 else if((b=t.closest('[data-o]'))){const [a,x]=b.dataset.o.split(':');
  ({platz:()=>obstWahl(+x),pflanz:()=>obstPflanzen(x),pflege:()=>obstPflegen(+x),ernte:()=>obstErnten(+x),krank:()=>obstKrank(+x),teil:()=>{oTeil=1-oTeil;obstZeig()},
   fall:obstFall,mus:()=>obstVerwerten('mus'),saft:()=>obstVerwerten('saft'),keller:()=>obstKeller(),ein:obstEin,durch:obstDurch,raus:obstRaus,verk:obstVerkauf,reiser:obstReiser,bienen:obstBienen})[a]?.()}});
