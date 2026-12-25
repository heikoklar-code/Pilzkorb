// Eigener Garten (nach 5 Handschlägen beim Gärtner). Monate: 0 = Januar. Dauer in Waldstücken (= Monaten).
// z = Nährstoffhunger (3 stark, 2 mittel, 1 schwach), fam = Pflanzenfamilie (für die Fruchtfolge)
const BEET={
  feldsalat:{n:'Feldsalat',ic:'🥬',img:'feldsalat',frisch:'feldsalat',z:1,fam:'Baldriangewächse',saen:{6:4,7:3,8:2},q:['Wann säst du Feldsalat für die Ernte im Winter?',['Im Spätsommer','Mitten im Januar','Im April']]},
  spinat:{n:'Spinat',ic:'🌿',frisch:'spinat',z:2,fam:'Fuchsschwanzgewächse',saen:{2:2,3:2,4:2,7:2,8:2},q:['Wann kann man Spinat säen?',['Im Frühjahr und im Spätsommer','Nur im Winter','Nur im Juni']]},
  radieschen:{n:'Radieschen',ic:'🔴',img:'radieschen',frisch:'radieschen',z:1,fam:'Kreuzblütler',saen:{2:1,3:1,4:1,5:1,6:1,7:1,8:1},q:['Wie lange brauchen Radieschen etwa bis zur Ernte?',['Vier bis sechs Wochen','Ein halbes Jahr','Zwei Jahre']]},
  moehre:{n:'Möhren',ic:'🥕',img:'z_moehren',frisch:'moehre',z:2,fam:'Doldenblütler',saen:{2:3,3:3,4:3,5:3},q:['Warum mischt man die winzigen Möhrensamen gern mit Sand?',['Damit sie sich gleichmäßig verteilen','Damit sie nicht keimen','Damit die Möhren salzig werden']]},
  zwiebel:{n:'Steckzwiebeln',ic:'🧅',img:'zwiebel_beet',frisch:'zwiebel',z:1,fam:'Lauchgewächse',saen:{2:5,3:5,9:8},q:['Woran siehst du, dass die Zwiebeln reif sind?',['Das Laub wird gelb und knickt von selbst um','Sie blühen weiß','Das Laub ist kräftig grün']]},
  kartoffel:{n:'Frühkartoffeln',ic:'🥔',img:'z_kartoffeln',frisch:'kartoffel',z:3,fam:'Nachtschattengewächse',saen:{3:3},q:['Was hilft Frühkartoffeln beim Start?',['Sie vorher in flachen Kisten vorkeimen','Sie vorher einfrieren','Sie im Januar in den Schnee legen']]},
  petersilie:{n:'Petersilie',ic:'🌿',img:'petersilie',frisch:'petersilie',viel:3,z:1,fam:'Doldenblütler',saen:{2:3,3:3,4:3,5:3,6:3},q:['Warum brauchst du bei Petersilie Geduld?',['Die Samen keimen langsam, oft erst nach drei bis vier Wochen','Sie keimt über Nacht','Sie keimt nur im Schnee']]},
  schnittlauch:{n:'Schnittlauch',ic:'🌱',img:'schnittlauch',frisch:'schnittlauch',viel:3,z:1,fam:'Lauchgewächse',saen:{2:3,3:3,4:3,7:3},q:['Wie erntest du Schnittlauch richtig?',['Mit der Schere kurz über dem Boden, er treibt neu aus','Mitsamt der Wurzel herausziehen','Nur die Blüten abreißen und den Rest nie']]},
  dill:{n:'Dill',ic:'🌾',img:'dill',frisch:'dill',viel:3,z:1,fam:'Doldenblütler',saen:{3:2,4:2,5:2,6:2},q:['Wo säst du Dill am besten?',['Gleich ins Beet, er mag das Umpflanzen nicht','Im dunklen Keller','Im Wasser']]},
  ringelblume:{n:'Ringelblumen',ic:'🌼',img:'ringelblumenbeet',frisch:'ringelblume',z:1,fam:'Korbblütler',saen:{3:2,4:2,5:2},q:['Wann erntest du Ringelblumenblüten am besten?',['Bei trockenem Wetter','Bei strömendem Regen','Nachts bei Frost']]},
  erbse:{n:'Zuckererbsen',ic:'🫛',img:'erbsen',frisch:'erbse',z:1,fam:'Hülsenfrüchtler',saen:{2:3,3:3,4:3,5:3},q:['Was haben Erbsen mit dem Boden gemeinsam vor?',['Knöllchen an ihren Wurzeln sammeln Stickstoff aus der Luft','Sie machen den Boden sauer wie Essig','Sie vertreiben jeden Regenwurm']]},
  buschbohne:{n:'Buschbohnen',ic:'🫘',frisch:'bohne',z:1,fam:'Hülsenfrüchtler',saen:{4:2,5:2,6:2},q:['Darf man grüne Bohnen roh essen?',['Nein, erst gut durchgekocht','Ja, am besten eine ganze Schale','Nur die ganz kleinen']]},
  stangenbohne:{n:'Stangenbohnen',ic:'🫘',img:'stangenbohnen',frisch:'bohne',viel:2,z:2,fam:'Hülsenfrüchtler',saen:{4:3,5:3,6:3},q:['Was brauchen Stangenbohnen?',['Eine Stange zum Hochklettern','Einen dunklen Schrank','Stehendes Wasser']]},
  tomate:{n:'Tomaten',ic:'🍅',img:'tomate_strauch',frisch:'tomate',viel:2,z:3,fam:'Nachtschattengewächse',saen:{4:3,5:3},q:['Wie gießt du Tomaten?',['Unten an die Erde, die Blätter bleiben trocken','Kräftig von oben über die Blätter','Nur mit Salzwasser']]},
  gurke:{n:'Gurken',ic:'🥒',img:'gurke_ranke',frisch:'gurke',viel:2,z:3,fam:'Kürbisgewächse',saen:{4:2,5:2},q:['Wann dürfen Gurken ins Freie?',['Erst ab Mitte Mai, sie mögen keinen Frost','Schon im Februar','Am liebsten im Schnee']]},
  kuerbis:{n:'Kürbis',ic:'🎃',img:'kuerbis',frisch:'kuerbis',z:3,fam:'Kürbisgewächse',saen:{4:4},q:['Warum steht ein Kürbis gern bei reichlich Kompost?',['Er ist ein Starkzehrer und braucht viele Nährstoffe','Er frisst gern Steine','Er wächst sonst rückwärts']]},
  weisskohl:{n:'Weißkohl',ic:'🥬',img:'weisskohl',frisch:'weisskohl',z:3,fam:'Kreuzblütler',saen:{3:3,4:4,5:5},q:['Was lässt sich aus Weißkohl für den Winter machen?',['Sauerkraut','Marmelade','Mehl']]},
  rotebete:{n:'Rote Bete',ic:'🟣',frisch:'rotebete',z:2,fam:'Fuchsschwanzgewächse',saen:{2:3,3:3,4:3,5:3,6:3},q:['Was ist bei Rote Bete die Knolle, die du isst?',['Eine verdickte Rübe an der Wurzel','Eine Frucht am Strauch','Ein Pilz']]}};
// Gemüse aus dem Garten passt freiwillig zu diesen Gerichten (beim Kochen Punkte extra)
Object.assign(FRISCH,{feldsalat:['Feldsalat',/Feldsalat/],spinat:['Spinat',/Spinat/],radieschen:['Radieschen',/Radieschen/],erbse:['Erbsen',/Erbsen/],bohne:['Bohnen',/Bohnen(?!kraut)/],tomate:['Tomaten',/Tomaten/],gurke:['Gurke',/Gurke/],kuerbis:['Kürbis',/Kürbis/],weisskohl:['Weißkohl',/Weißkohl/],rotebete:['Rote Bete',/Rote Bete/]});
const GKOCH={tomate:'quark kbrot wildsalat ruehrei',gurke:'quark wildsalat buchsalat',radieschen:'quark kbrot wildsalat',feldsalat:'wildsalat buchsalat',spinat:'nsuppe neunsuppe ruehrei',bohne:'kartsuppe linsen',erbse:'kartsuppe huhnpilz',kuerbis:'kartsuppe',weisskohl:'linsen frikadellen',rotebete:'buchsalat sauerbraten'};
BUCH.kb.st.forEach(s=>s.r.forEach(x=>Object.entries(GKOCH).forEach(([k,g])=>{if(g.split(' ').includes(x.k)&&!x.z.some(z=>FRISCH[k][1].test(z)))x.z.push(FRISCH[k][0]+' (wenn du hast)')})));
// Pflege: höchstens ein Handgriff je Monat. Erste Antwort ist die richtige.
const PFLEGE={
  giessen:{ic:'💧',t:'Es ist heiß und die Erde ist trocken. Wie gießt du?',a:['Früh morgens, seltener, aber kräftig an die Wurzeln','Jeden Abend nur kurz über die Blätter','Mittags in der prallen Sonne'],m:'Selten und kräftig gießen holt die Wurzeln in die Tiefe.'},
  mulchen:{ic:'🍂',t:'Die Sonne trocknet dein Beet aus. Was tust du?',a:['Mit Grasschnitt oder Laub abdecken (mulchen)','Die Erde kahl und glatt lassen','Jede Stunde ein Schlückchen Wasser'],m:'Unter der Mulchschicht bleibt die Erde feucht und bekommt Nahrung.'},
  hacken:{ic:'⛏️',t:'Auf dem Beet liegt eine harte Kruste. Was tust du?',a:['Die oberste Schicht vorsichtig aufhacken','Tief zwischen den Wurzeln umgraben','Alles festtreten'],m:'Flaches Hacken hält das Wasser im Boden. Opa sagt: Einmal hacken spart zweimal gießen.'},
  jaeten:{ic:'🌱',t:'Zwischen den jungen Pflanzen wächst Beikraut. Wann jätest du?',a:['Jetzt, solange es noch klein ist','Erst wenn es Samen trägt','Gar nicht, je dichter desto besser'],m:'Junge Saat wird leicht überwuchert. Früh gejätet ist halb so viel Arbeit.'},
  schnecken:{ic:'🐌',t:'Nach dem Regen kommen die Schnecken. Was hilft auf Dauer?',a:['Morgens gießen und Kröten, Amseln und Laufkäfern ein Zuhause geben','Bierfallen aufstellen','Abends das ganze Beet nass machen'],m:'Trockene Abende mögen Schnecken nicht. Bierfallen locken auch die vom Nachbarn an.'},
  eisheilige:{ic:'❄️',t:'Der Mai ist da. Wann dürfen Tomaten, Gurken und Bohnen ins Freie?',a:['Nach den Eisheiligen, ab Mitte Mai','Schon Anfang April','Jederzeit, Frost macht ihnen nichts'],m:'Bis Mitte Mai kann es noch Nachtfrost geben.'}};
const PFM={3:'jaeten',4:'eisheilige',5:'jaeten',6:'giessen',7:'mulchen',8:'schnecken',9:'schnecken'};
const beete=()=>st.beet=st.beet||[null,null,null,null];
const gart=()=>{st.gart=st.gart||{};st.gart.vor=st.gart.vor||[null,null,null,null];st.gart.n=st.gart.n||{};if(st.saat==null)st.saat=0;if(st.hum==null)st.hum=0;return st.gart};
const reif=b=>!!b&&b.m+b.d<=st.lvl;
const pflegeJetzt=()=>{const G=gart(),m=mon();if(G.pm===st.lvl||!beete().some(b=>b&&!reif(b)))return null;
  if(m===7&&G.pj%2)return 'hacken';if(m===6&&G.pj%2)return 'mulchen';return PFM[m]||null};
const keimJetzt=()=>mon()<=2&&gart().keim!==Math.floor((8+st.lvl)/12);
const gartenWartet=()=>nbHand().g>=HANDN&&(beete().some(reif)||!!pflegeJetzt()||keimJetzt());
let gFrage=null,gWahl=null;
const gKnopf=(a,t,alt)=>`<button class="go${alt?' alt':''}" type="button" data-g="${a}">${t}</button>`;
const gBild=P=>P.img?`<img src="img/motive/${P.img}.webp" alt="">`:`<i>${P.ic}</i>`;
const gartenZeig=msg=>{if(nbHand().g<HANDN)return;const B=beete(),G=gart(),m=mon(),geht=Object.keys(BEET).filter(k=>BEET[k].saen[m]!=null),frei=B.indexOf(null),pf=pflegeJetzt();
  gWahl=null;
  const beetHtml=B.map((b,i)=>{if(!b)return `<span class="beet leer">Beet ${i+1}<br>leer</span>`;const P=BEET[b.p],r=b.m+b.d-st.lvl;
    return r>0?`<span class="beet">${gBild(P)}<b>${P.n}</b>noch ${r} ${r===1?'Monat':'Monate'}</span>`:`<button class="beet reif" type="button" data-ernte="${i}">${gBild(P)}<b>${P.n}</b>ernten</button>`}).join('');
  const tun=(pf?gKnopf('pflege',`${PFLEGE[pf].ic} Im Beet ist etwas zu tun`):'')+(keimJetzt()?gKnopf('keim','🫙 Altes Saatgut prüfen'):'')+gKnopf('buch','📖 Gartenbuch',1);
  zeig(`<b>Dein Garten im ${MON[m]}.</b> Saatgut: ${st.saat} · Kompost: ${st.hum}${msg?`<br><i>${msg}</i>`:''}<div class="gBeete">${beetHtml}</div><div class="nbG">${tun}</div>`+
    (frei<0?'<small>Alle Beete sind belegt.</small>':!geht.length?`<small>Im ${MON[m]} ruht der Garten. Säen kannst du wieder später im Jahr.</small>`:st.saat<1?'<small>Du hast kein Saatgut mehr. Der Gärtner bringt welches mit, wenn du ihm hilfst.</small>':`<small>Das kannst du jetzt säen oder pflanzen:</small><div class="nbG">${geht.map(k=>`<button class="go alt" type="button" data-saen="${k}">${BEET[k].ic} ${BEET[k].n}</button>`).join('')}</div>`),nbBild('🌱'),{btn:'Zurück',zu:()=>showHof(),bg:'garten_eigen'})};
// Säen: erst Beet wählen (Fruchtfolge), bei Möhren auch die Markiersaat
const saen=k=>{const B=beete(),G=gart(),P=BEET[k],d=P.saen[mon()];if(d==null||!(st.saat>0))return;const frei=[0,1,2,3].filter(i=>!B[i]);if(!frei.length)return;
  if(frei.length===1&&k!=='moehre')return setzen(k,frei[0],false);
  gWahl=k;gMark=false;beetWahl()};
let gMark=false;
const beetWahl=()=>{const B=beete(),G=gart(),k=gWahl,P=BEET[k],frei=[0,1,2,3].filter(i=>!B[i]);
  zeig(`<b>${P.n}: in welches Beet?</b><div class="nbG">${frei.map(i=>{const v=G.vor[i];return gKnopf(`setz-${i}`,`Beet ${i+1}<small>${v?`vorher: ${BEET[v].n}`:'noch frisch'}</small>`,1)}).join('')}</div>`+
    `<small>Nicht zweimal hintereinander dieselbe Familie in ein Beet. ${P.n}: ${P.fam}.</small>`+
    (k==='moehre'?`<div class="nbG">${gKnopf('mark',gMark?'✓ Radieschen kommen mit':'Radieschen als Markierung mitsäen',!gMark)}</div><small><b>Alter Kniff:</b> Möhren keimen erst nach zwei bis vier Wochen. Radieschen sind schnell da und zeigen dir die Reihe.</small>`:''),nbBild('🌱'),{btn:'Zurück',zu:()=>gartenZeig(),bg:'garten_eigen'})};
const setzen=(k,i,mk)=>{const B=beete(),G=gart(),P=BEET[k],d=P.saen[mon()];if(B[i]||d==null||!(st.saat>0))return;st.saat--;
  const b={p:k,m:st.lvl,d},v=G.vor[i],txt=[`${P.n} in Beet ${i+1}.`];
  if(mk)b.mk=1;
  if(v&&BEET[v].fam===P.fam){b.mued=1;txt.push(`Vorher stand hier dieselbe Familie (${BEET[v].n}). Die Ernte wird kleiner.`)}
  else if(v&&BEET[v].fam==='Hülsenfrüchtler'){b.gut=1;txt.push(`Die Wurzeln von den ${BEET[v].n} haben Stickstoff dagelassen.`)}
  if(P.z===3){if(st.hum>0){st.hum--;b.hum=1;txt.push('Eine Schaufel Kompost kommt dazu.')}else txt.push(`${P.n} hat großen Hunger. Grab den Komposthaufen am Hof um, dann hast du nächstes Mal Kompost.`)}
  B[i]=b;save();beep(440,.1);gartenZeig(txt.join(' '))};
const ernten=(i,saatgut)=>{const B=beete(),G=gart(),b=B[i];if(!b||!reif(b))return;const P=BEET[b.p];
  if(P.fam==='Hülsenfrüchtler'&&saatgut==null){zeig(`<b>Die ${P.n} sind reif.</b><br>Willst du Saatgut gewinnen? Dafür bleiben ein paar Hülsen hängen, bis sie braun sind und rascheln.<div class="nbG">${gKnopf('ernt-'+i+'-0','Alles ernten')}${gKnopf('ernt-'+i+'-1','Ein paar Hülsen ausreifen lassen',1)}</div><small>Das klappt nur mit samenfesten Sorten, nicht mit „F1“.</small>`,nbBild('🧑‍🌾'),{btn:'Zurück',zu:()=>gartenZeig(),bg:'garten_eigen'});return}
  const extra=[];let menge=P.viel||1;
  if(b.hum){menge++;extra.push('Kompost')}if(b.pf){menge++;extra.push('gute Pflege')}if(b.gut){menge++;extra.push('Fruchtfolge')}
  if(b.mued)menge=Math.max(1,menge-1);if(saatgut){menge=Math.max(1,menge-1);st.saat++}
  const pkt=3+extra.length;
  B[i]=null;G.vor[i]=b.p;G.n[b.p]=(G.n[b.p]||0)+1;st.score+=pkt;frisch()[P.frisch]+=menge;if(b.mk)frisch().radieschen+=1;save();hud();tune([523,659,784]);
  const o=shuffle(P.q[1].map((t,j)=>[t,j===0]));gFrage={o,p:b.p,art:'ernte'};
  zeig(`${P.ic} <b>${P.n} geerntet: Ertrag ${menge}, +${pkt} Punkte.</b>${extra.length?` <small>Mehr Ertrag durch ${extra.join(' und ')}.</small>`:''}${b.mk?' <small>Dazu Radieschen aus der Markierung.</small>':''}${saatgut?' <small>+1 Tütchen eigenes Saatgut.</small>':''}<br>Der Gärtner schaut über den Zaun: „Zeig mal, was aus deinem Beet geworden ist! ${P.q[0]}“<div class="nbG">${o.map(([t],j)=>`<button class="go alt" type="button" data-gq="${j}">${t}</button>`).join('')}</div>`,nbBild('🧑‍🌾'),{btn:'Zurück',zu:()=>gartenZeig(),bg:'garten_eigen'})};
const gPflege=()=>{const k=pflegeJetzt();if(!k)return;const P=PFLEGE[k],o=shuffle(P.a.map((t,j)=>[t,j===0]));gFrage={o,p:k,art:'pflege'};
  zeig(`${P.ic} <b>${P.t}</b><div class="nbG">${o.map(([t],j)=>`<button class="go alt" type="button" data-gq="${j}">${t}</button>`).join('')}</div>`,nbBild('🧑‍🌾'),{btn:'Zurück',zu:()=>gartenZeig(),bg:'garten_eigen'})};
const gKeim=()=>{if(!keimJetzt())return;const o=shuffle([['Ein paar Samen auf feuchtes Küchenpapier legen, warm stellen und zählen, was keimt',true],['Sie eine Nacht ins Eisfach legen',false],['Nur ansehen, braune Samen sind gut',false]]);gFrage={o,p:'keim',art:'keim'};
  zeig(`🫙 <b>Du findest ein altes Samentütchen. Wie prüfst du, ob die Samen noch keimen?</b><div class="nbG">${o.map(([t],j)=>`<button class="go alt" type="button" data-gq="${j}">${t}</button>`).join('')}</div>`,nbBild('🧑‍🌾'),{btn:'Zurück',zu:()=>gartenZeig(),bg:'garten_eigen'})};
const gAntwort=j=>{if(!gFrage)return;const F=gFrage,[,ok]=F.o[j],richtig=F.o.find(x=>x[1])[0],G=gart();gFrage=null;
  let dazu='';
  if(F.art==='pflege'){G.pm=st.lvl;G.pj=(G.pj||0)+1;if(ok){beete().forEach(b=>{if(b&&!reif(b))b.pf=1});dazu=' Deine Pflanzen danken es dir mit mehr Ertrag.'}dazu=`<br><small>${PFLEGE[F.p].m}</small>`+dazu}
  if(F.art==='keim'){G.keim=Math.floor((8+st.lvl)/12);if(ok){st.saat++;dazu='<br><small>Mehr als die Hälfte keimt: Das Tütchen kannst du noch säen. +1 Saatgut.</small>'}}
  if(ok){st.know+=2;tune([880,1100,1320])}else beep(260,.25,'square',200);save();hud();
  zeig((ok?'<b>Richtig, +2 Wissen.</b> „Du hast einen grünen Daumen!“':`„Nicht ganz. Merk dir: <b>${richtig}</b>.“`)+dazu,nbBild('🧑‍🌾'),{btn:'Zurück',zu:()=>gartenZeig(),bg:'garten_eigen'})};
const gBuch=()=>{const G=gart(),mk=['Jan','Feb','März','Apr','Mai','Juni','Juli','Aug','Sep','Okt','Nov','Dez'],Z={1:'wenig Hunger',2:'mittlerer Hunger',3:'großer Hunger'};
  zeig(`<b>Dein Gartenbuch</b><div class="gBuch">${Object.entries(BEET).map(([k,P])=>`<p><b>${P.ic} ${P.n}</b>${G.n[k]?` · ${G.n[k]}× geerntet`:''}<br><small>Säen oder pflanzen: ${Object.keys(P.saen).map(m=>mk[m]).join(', ')} · ${P.fam} · ${Z[P.z]}</small></p>`).join('')}</div>`,nbBild('🌱'),{btn:'Zurück',zu:()=>gartenZeig(),bg:'garten_eigen'})};
$('fundP').addEventListener('click',e=>{const b=e.target.closest('[data-g]');if(!b)return;const [a,i,x]=b.dataset.g.split('-');
  if(a==='pflege')gPflege();else if(a==='keim')gKeim();else if(a==='buch')gBuch();else if(a==='mark'&&gWahl){gMark=!gMark;beetWahl()}else if(a==='setz'&&gWahl)setzen(gWahl,+i,gWahl==='moehre'&&gMark);else if(a==='ernt')ernten(+i,x==='1')});
