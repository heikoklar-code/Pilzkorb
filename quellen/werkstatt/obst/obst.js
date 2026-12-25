// ===== Streuobstwiese: Obstbäume und Haselnuss (Vorschlag, Werkstatt "obst") =====
// Zeit wie im Garten: ein Waldstück = ein Monat (st.lvl, mon()). Monate: 0 = Januar.
const OBST_WARTE=9; // Monate vom Pflanzen bis zur ersten Ernte (gerafft, änderbar)
const OBST_PFLANZ=[9,10,2,3]; // Oktober, November, März, April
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
 hasel:{n:'Hasel',f:'Haselnüsse',ic:'🌰',vorrat:'hasel',zwei:1,ernte:[8],schnitt:[0,1,2,11],
  q:['Was tust du nach der Ernte mit den Haselnüssen?',['Gleich luftig in der Schale trocknen, höchstens bei 40 Grad','Feucht in einen Beutel stecken','Bei 200 Grad im Ofen trocknen']]}};
Object.assign(FRISCH,{apfel:['Äpfel',/Äpfel|\bApfel(?!essig)/],birne:['Birnen',/Birne/],kirsche:['Kirschen',/Kirsche/],
 sauerkirsche:['Sauerkirschen',/Sauerkirsch/],zwetschge:['Zwetschgen',/Zwetschge/],quitte:['Quitten',/Quitte/]});
const obstSt=()=>st.obst=st.obst||{b:[null,null,null,null,null,null,null,null],gut:0,da:0};
const obstAnz=a=>obstSt().b.filter(b=>b&&b.a===a).length;
// Welche Pflege steht an? Höchstens eine je Baum und Monat.
const obstPflege=b=>{const O=OBST[b.a],alt=st.lvl-b.m,m=mon();
 if(!b.schutz&&alt<3)return ['schutz','Stamm schützen'];
 if(alt<12&&[4,5,6,7].includes(m)&&b.giess!==st.lvl)return ['giess','Gießen'];
 if(alt>=3&&O.schnitt.includes(m)&&!(st.lvl-b.schnitt<6))return ['schnitt',b.a==='hasel'?'Auslichten':'Schneiden'];
 return null};
const obstZwei=b=>!OBST[b.a].zwei||obstAnz(b.a)>1;
const obstReif=b=>obstZwei(b)&&st.lvl-b.m>=OBST_WARTE&&OBST[b.a].ernte.includes(mon())&&!(st.lvl-b.ernte<6);
let oFrage=null,oPlatz=-1;
const obstZu={btn:'Zum Garten',zu:()=>gartenZeig(),bg:'garten_eigen'};
const obstBack={btn:'Zurück',zu:()=>obstZeig(),bg:'garten_eigen'};
const obstZeig=msg=>{if(nbHand().g<HANDN)return;const S0=obstSt(),m=mon();
 if(!S0.da){S0.da=1;S0.gut+=2;save();msg=msg||'Der Gärtner bringt dir <b>2 Jungbäume</b> zum Anfangen mit.'}
 zeig(`<b>Deine Streuobstwiese im ${MON[m]}.</b> Jungpflanzen: ${S0.gut}${msg?`<br><i>${msg}</i>`:''}<style>.obstG>*{min-width:0!important;min-height:44px!important;box-sizing:border-box;font-size:12.5px!important;padding:3px 4px!important;line-height:1.25}</style><div class="nbG obstG" style="display:grid;grid-template-columns:repeat(4,1fr);gap:5px">${S0.b.map((b,i)=>{
   if(!b)return S0.gut>0&&OBST_PFLANZ.includes(m)?`<button class="go alt" type="button" data-oplatz="${i}">＋ Hier pflanzen</button>`:'<span class="beet leer">freier Platz</span>';
   const O=OBST[b.a],p=obstPflege(b);
   if(obstReif(b))return `<button class="go" type="button" data-oernte="${i}">${O.ic} ${O.f} ernten</button>`;
   if(p)return `<button class="go alt" type="button" data-opflege="${i}">${O.ic} ${O.n}: ${p[1]}</button>`;
   const r=b.m+OBST_WARTE-st.lvl;
   return `<span class="beet">${O.ic} ${O.n}: ${!obstZwei(b)?'braucht Partner':r>0?'wächst an':'trägt im '+MON[O.ernte[0]]}</span>`}).join('')}</div>`+
  (!OBST_PFLANZ.includes(m)?'<small>Gepflanzt wird im Herbst und im zeitigen Frühjahr.</small>':S0.gut<1?'<small>Neue Jungpflanzen bringt der Gärtner mit, wenn du ihm hilfst.</small>':''),nbBild('🌳'),obstZu)};
const obstWahl=i=>{oPlatz=i;zeig(`<b>Was pflanzt du?</b><div class="nbG">${Object.keys(OBST).map(k=>`<button class="go alt" type="button" data-opflanz="${k}">${OBST[k].ic} ${OBST[k].n}${obstAnz(k)?' ('+obstAnz(k)+')':''}</button>`).join('')}</div><small>Apfel, Birne, Süßkirsche und Hasel tragen erst richtig, wenn eine zweite Sorte in der Nähe blüht. Pflanz davon immer zwei.</small>`,nbBild('🌱'),obstBack)};
const obstPflanzen=k=>{const S0=obstSt();if(oPlatz<0||S0.b[oPlatz]||S0.gut<1||!OBST_PFLANZ.includes(mon()))return;S0.gut--;S0.b[oPlatz]={a:k,m:st.lvl};oPlatz=-1;save();beep(440,.1);
 obstZeig(`${OBST[k].n} gepflanzt. Die Veredelungsstelle, der Knubbel unten am Stamm, bleibt über der Erde. Gleich kräftig angießen!${k==='hasel'?' (Ein Strauch, kein Stamm: einfach mit Laub mulchen.)':''}`)};
const obstPflegen=i=>{const b=obstSt().b[i];if(!b)return;const p=obstPflege(b);if(!p)return;let t;
 if(p[0]==='schutz'){b.schutz=1;t=b.a==='hasel'?'Du mulchst den jungen Strauch mit Laub. So bleibt der Boden feucht.':'Ein Pfahl als Halt, ein Drahtkorb um die Wurzeln gegen Wühlmäuse und ein Gitter um den Stamm gegen Hasen und Rehe.'}
 else if(p[0]==='giess'){b.giess=st.lvl;b.pfl=1;t='Im ersten Sommer braucht ein junger Baum Wasser, lieber selten und reichlich.'}
 else{b.schnitt=st.lvl;b.pfl=1;st.reisig=(st.reisig||0)+2;t='Du nimmst heraus, was nach innen wächst oder sich kreuzt, damit Licht und Luft in die Krone kommen. <b>+2 Reisig</b>.';
  if(b.a==='hasel'){st.ruten=(st.ruten||0)+3;t='Du nimmst alte Triebe bodennah heraus, damit junge nachkommen. <b>+2 Reisig und +3 Haselruten</b>.'}}
 save();beep(330,.1);obstZeig(t)};
const obstErnten=i=>{const b=obstSt().b[i];if(!b||!obstReif(b))return;const O=OBST[b.a],alt=st.lvl-b.m;
 const n=Math.min(5,2+(b.pfl?1:0)+(alt>=24?1:0)+(alt>=36?1:0));b.ernte=st.lvl;b.pfl=0;st.score+=3;
 if(O.vorrat)st.vorrat[O.vorrat]=(st.vorrat[O.vorrat]||0)+n;else frisch()[O.frisch]+=n;save();hud();tune([523,659,784]);
 const o=shuffle(O.q[1].map((t,j)=>[t,j===0]));oFrage={o,a:b.a};
 zeig(`${O.ic} <b>${n} × ${O.f} geerntet, +3 Punkte.</b><br>Der Gärtner fragt: „${O.q[0]}“<div class="nbG">${o.map(([t],j)=>`<button class="go alt" type="button" data-oq="${j}">${t}</button>`).join('')}</div>`,nbBild('🧑‍🌾'),obstBack)};
const obstAntwort=j=>{if(!oFrage)return;const [,ok]=oFrage.o[j],richtig=OBST[oFrage.a].q[1][0];oFrage=null;if(ok){st.know+=2;tune([880,1100,1320])}else beep(260,.25,'square',200);save();hud();
 zeig(ok?'<b>Richtig, +2 Wissen.</b>':`„Nicht ganz. Merk dir: <b>${richtig}</b>.“`,nbBild('🧑‍🌾'),obstBack)};
$('fundP').addEventListener('click',e=>{const t=e.target;let b;
 if(t.closest('[data-owiese]'))obstZeig();
 else if((b=t.closest('[data-oplatz]')))obstWahl(+b.dataset.oplatz);
 else if((b=t.closest('[data-opflanz]')))obstPflanzen(b.dataset.opflanz);
 else if((b=t.closest('[data-opflege]')))obstPflegen(+b.dataset.opflege);
 else if((b=t.closest('[data-oernte]')))obstErnten(+b.dataset.oernte);
 else if((b=t.closest('[data-oq]')))obstAntwort(+b.dataset.oq)});
