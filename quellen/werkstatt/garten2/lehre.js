// ===== Garten Stufe 2: Lehre beim Gärtner (drei Lehrjahre) und Gemüse am Marktstand =====
// Gemüse und Kräuter aus dem Garten: am Marktstand verkaufen (kein Kaufen), im Vorrat mit Bild
[['feldsalat','Feldsalat','feldsalat',1],['spinat','Spinat','spinat',1],['radieschen','Radieschen','radieschen',1],['moehre','Möhren','z_moehren',1],['zwiebel','Zwiebeln','z_zwiebel',1],['kartoffel','Kartoffeln','z_kartoffeln',1],['petersilie','Petersilie','petersilie',1],['schnittlauch','Schnittlauch','schnittlauch',1],['dill','Dill','dill',1],['ringelblume','Ringelblumen','ringelblumenbeet',1],['erbse','Erbsen','erbsen',2],['bohne','Bohnen','stangenbohnen',2],['tomate','Tomaten','tomate_strauch',2],['gurke','Gurken','gurke_ranke',2],['kuerbis','Kürbis','kuerbis',4],['rotebete','Rote Bete','rote_bete',2]]
  .forEach(([f,n,img,verk])=>{HOFW['gm_'+f]={n,ein:n,f,kauf:0,verk,img,selbst:1,alle:1}});
// Lehrjahre: erst die Aufgaben, dann drei Fragen beim Gärtner. Erste Antwort ist die richtige.
const LEHRE=[
 {n:'Säen und Pflegen',lohn:'4 Tütchen Saatgut und 10 Wissen',q:[
  ['Wie tief säst du Kürbis- oder Bohnenkerne?',['Etwa doppelt so tief, wie der Kern groß ist','Eine Handlänge tief','Obenauf, ohne Erde'],'Große Kerne wollen bedeckt sein, aber nicht vergraben.'],
  ['Basilikum und Kresse sind Lichtkeimer. Was heißt das beim Säen?',['Nur andrücken und kaum Erde darüber','Tief in die Erde stecken','Erst im Keller keimen lassen'],'Lichtkeimer brauchen Helligkeit zum Keimen.'],
  ['Deine Radieschen stehen viel zu dicht. Was tust du?',['Einige herausziehen, damit die anderen Platz haben','Alle stehen lassen','Die Blätter abschneiden'],'Das heißt vereinzeln. Ohne Platz bilden sich keine Knollen.']]},
 {n:'Boden und Fruchtfolge',lohn:'ein fünftes Beet',q:[
  ['Wie lange wartest du, bis Kohl wieder ins selbe Beet darf?',['Vier Jahre','Vier Wochen','Gar nicht, Kohl liebt seinen Platz'],'So lange Pause schützt vor Krankheiten, die im Boden warten.'],
  ['Warum säst du vor Kohl keinen Senf als Gründüngung?',['Senf gehört zur selben Familie und kann die Kohlhernie weitergeben','Senf macht den Kohl scharf','Senf wächst nur im Winter'],'Beide sind Kreuzblütler und teilen sich Krankheiten.'],
  ['Eine Kohlpflanze hat dicke Knoten an der Wurzel. Wohin damit?',['Mit der ganzen Wurzel ausgraben, nicht auf den Kompost','Kleinhacken und untergraben','Auf den Kompost, der macht alles gut'],'Das ist die Kohlhernie. Ihre Sporen überdauern viele Jahre.']]},
 {n:'Saatgut und Vorrat',lohn:'der Abschluss deiner Lehre und ein Handschlag',q:[
  ['Solltest du Kerne aus dem eigenen Kürbis wieder säen?',['Lieber nicht: Bienen können Zierkürbis eingekreuzt haben','Ja, die werden immer süßer','Ja, wenn sie groß sind'],'Gekauftes Saatgut ist beim Kürbis der sichere Weg.'],
  ['Ein selbst gezogener Kürbis schmeckt bitter. Was tust du?',['Ausspucken und alles wegwerfen, Kochen hilft nicht','Lange kochen, dann ist es gut','Mit Zucker überdecken'],'Bitter ist beim Kürbis ein Warnzeichen für ein Gift.'],
  ['Wie bewahrst du eigene Bohnenkerne auf?',['Trocken, kühl und dunkel, mit Namen und Jahr beschriftet','Feucht in einer Plastiktüte','Auf der sonnigen Fensterbank'],'Feuchte Kerne schimmeln, Wärme nimmt ihnen die Keimkraft.']]}];
const lj=()=>{const G=gart();if(!G.lj){G.lj=1;G.ok=G.ok||0}return G.lj};
const lehrZiele=()=>{const G=gart(),n=lj();
  if(n===1)return [[`Fünf verschiedene Sorten ernten`,Object.keys(G.n).length,5],['Drei Handgriffe im Beet richtig machen',G.ok||0,3]];
  if(n===2)return [['Ein Jahr lang nie dieselbe Familie nacheinander ins Beet (Monate)',st.lvl-G.j2,12],['Sechs Ernten in diesem Jahr',(G.ern||0)-G.e2,6],['Zwei davon mit Kompost',(G.kn||0)-G.k2,2]];
  if(n===3)return [['Bei Erbsen oder Bohnen eigenes Saatgut gewinnen',G.ges||0,1],['Aus dem eigenen Saatgut ernten',G.ee||0,1]];
  return []};
const lehreBereit=()=>{if(nbHand().g<HANDN||lj()>3)return false;return gart().pr!==st.lvl&&lehrZiele().every(z=>z[1]>=z[2])};
const lehreSetzen=(b,k,txt)=>{const G=gart();if(G.eig&&G.eig[k]>0){G.eig[k]--;b.eig=1;txt.push('Das ist dein eigenes Saatgut.')}
  if(b.mued&&lj()===2){G.j2=st.lvl;G.e2=G.ern||0;G.k2=G.kn||0;txt.push('Dein Fruchtfolge-Jahr beim Gärtner beginnt neu.')}};
const lehreSaat=k=>{const G=gart();G.eig=G.eig||{};G.eig[k]=(G.eig[k]||0)+1;if(lj()===3)G.ges=1};
const lehreErnte=b=>{const G=gart();G.ern=(G.ern||0)+1;if(b.hum)G.kn=(G.kn||0)+1;if(b.eig&&lj()===3&&G.ges)G.ee=1};
let lFr=null;
const lKnopf=(a,t,alt)=>`<button class="go${alt?' alt':''}" type="button" data-l="${a}">${t}</button>`;
const lehreZeig=()=>{const n=lj(),o={btn:'Zurück',zu:()=>gartenZeig(),bg:'garten_eigen'};
  if(n>3)return zeig('<b>Deine Lehre ist abgeschlossen.</b><br>„Jetzt kannst du es selbst weitergeben“, sagt der Gärtner.',nbBild('🧑‍🌾'),o);
  const L=LEHRE[n-1],Z=lehrZiele();
  zeig(`<b>${n}. Lehrjahr: ${L.n}</b>${Z.map(([t,h,s])=>`<p class="lz">${h>=s?'✅':'⬜'} ${t}: ${Math.max(0,Math.min(h,s))} von ${s}</p>`).join('')}<small>Danach stellt dir der Gärtner drei Fragen. Dein Lohn: ${L.lohn}.</small>`+
    (lehreBereit()?`<div class="nbG">${lKnopf('start','Die drei Fragen beantworten')}</div>`:gart().pr===st.lvl?'<br><small>Im nächsten Monat fragt er wieder.</small>':''),nbBild('🧑‍🌾'),o)};
const lehreFrage=()=>{const n=lj(),[t,a]=LEHRE[n-1].q[lFr.i];lFr.o=shuffle(a.map((x,j)=>[x,j===0]));
  zeig(`<small>${n}. Lehrjahr, Frage ${lFr.i+1} von 3</small><br><b>${t}</b><div class="nbG">${lFr.o.map(([x],j)=>lKnopf('a'+j,x,1)).join('')}</div>`,nbBild('🧑‍🌾'),{btn:'Abbrechen',zu:()=>gartenZeig(),bg:'garten_eigen'})};
const lehreAntwort=j=>{if(!lFr||!lFr.o)return;const n=lj(),[,a,m]=LEHRE[n-1].q[lFr.i],ok=lFr.o[j][1];lFr.o=null;if(ok){lFr.r++;tune([880,1100,1320])}else beep(260,.25,'square',200);
  zeig((ok?'<b>Richtig.</b> ':`<b>Nicht ganz.</b> Richtig ist: ${a[0]}. `)+m+`<div class="nbG">${lKnopf('weiter','Weiter')}</div>`,nbBild('🧑‍🌾'),{btn:'Abbrechen',zu:()=>gartenZeig(),bg:'garten_eigen'})};
const lehreWeiter=()=>{if(!lFr)return;if(++lFr.i<3)return lehreFrage();
  const G=gart(),n=lj(),r=lFr.r,o={btn:'Zurück',zu:()=>gartenZeig(),bg:'garten_eigen'};lFr=null;
  if(r<3){G.pr=st.lvl;save();return zeig(`<b>${r} von 3 richtig.</b><br>„Schlaf eine Nacht darüber. Im nächsten Monat frage ich wieder.“`,nbBild('🧑‍🌾'),o)}
  G.lj=n+1;let lohn='';
  if(n===1){st.saat+=4;st.know+=10;G.j2=st.lvl;G.e2=G.ern||0;G.k2=G.kn||0;lohn='Du bekommst <b>4 Tütchen Saatgut</b> und <b>10 Wissen</b>. Das zweite Lehrjahr beginnt.'}
  if(n===2){beete();lohn='Der Gärtner steckt dir ein <b>fünftes Beet</b> ab. Das dritte Lehrjahr beginnt.'}
  if(n===3){const H=nbHand();H.g++;st.score+=30;lohn='Du gibst ihm ein Tütchen von deinem eigenen Saatgut. 🤝 <b>Handschlag!</b> „Ausgelernt“, sagt er. +30 Punkte.'}
  save();hud();tune([523,659,784,1046]);zeig(`<b>Alle drei richtig!</b><br>${lohn}`,nbBild('🤝'),o)};
$('fundP').addEventListener('click',e=>{const b=e.target.closest('[data-l]');if(!b)return;const a=b.dataset.l;
  if(a==='zeig')lehreZeig();else if(a==='start'&&lehreBereit()){lFr={i:0,r:0};lehreFrage()}else if(a==='weiter')lehreWeiter();else if(a[0]==='a')lehreAntwort(+a.slice(1))});
