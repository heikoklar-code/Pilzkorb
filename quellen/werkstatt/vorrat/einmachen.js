// ===== Einkochkessel, Gärglas und Dörrschnur (Stufe B und C). Vorlage: quellen/werkstatt/vorrat/ =====
// Je Sorte: Zutat aus st.frisch (2 Stück), echte Schritte in der richtigen Reihenfolge, fertige Gläser ins Lager.
const EI_ORT={kessel:['Einkochkessel','Hitze macht haltbar. Obst wird einmal erhitzt, Gemüse zweimal an zwei Tagen.'],
  glas:['Gärglas','Salzwasser und Milchsäure machen Gemüse sauer und haltbar.'],doerr:['Dörrschnur','Ohne Wasser verdirbt nichts so schnell.']};
const EIO=['Waschen','Entsteinen','Ins Glas füllen, 2 cm Rand lassen','Mit Zuckerwasser bedecken','Etwa 30 Minuten bei 90 Grad einkochen','Im Handtuch abkühlen lassen','Deckel prüfen und Datum draufschreiben'];
const EIG=(a,b)=>[...a,'Ins Glas füllen, 2 cm Rand, mit Flüssigkeit bedeckt',b,'Im Handtuch abkühlen lassen und Deckel prüfen'];
const EIM={
 kirschen:{ort:'kessel',n:'Kirschen im Glas',aus:'kirsche',s:EIO,verk:6},
 sauerkirschen:{ort:'kessel',n:'Sauerkirschen im Glas',aus:'sauerkirsche',s:EIO,verk:6},
 zwetschgen:{ort:'kessel',n:'Zwetschgen im Glas',aus:'zwetschge',s:EIO,verk:6},
 apfelmus:{ort:'kessel',n:'Apfelmus im Glas',aus:'apfel',re:/Apfelmus/,verk:6,s:['Waschen','Vierteln und das Kerngehäuse herausschneiden','Mit wenig Wasser weich dünsten','Pürieren','Heiß in Gläser füllen, etwa 2 cm Rand lassen','Etwa 30 Minuten bei 90 Grad einkochen','Im Handtuch abkühlen und Deckel prüfen']},
 birnen:{ort:'kessel',n:'Birnen im Glas',aus:'birne',verk:6,s:['Waschen und schälen','Halbieren und entkernen','Ins Glas füllen, 2 cm Rand lassen','Mit Zuckerwasser bedecken','30 bis 60 Minuten bei 90 Grad einkochen','Im Handtuch abkühlen lassen','Deckel prüfen und Datum draufschreiben']},
 quitten:{ort:'kessel',n:'Quitten im Glas',aus:'quitte',verk:7,s:['Den Flaum abreiben und waschen','Schälen, vierteln und entkernen','Ins Glas füllen, 2 cm Rand lassen','Mit Zuckerwasser bedecken','Etwa 30 Minuten bei 100 Grad einkochen','Im Handtuch abkühlen lassen','Deckel prüfen und Datum draufschreiben']},
 bohnen:{ort:'kessel',n:'Eingeweckte Bohnen',aus:'bohne',zwei:1,verk:7,s:EIG(['Waschen und die Enden abschneiden','1 bis 4 Minuten in kochendem Wasser blanchieren'],'90 bis 120 Minuten bei 100 Grad einkochen')},
 rotebete:{ort:'kessel',n:'Eingeweckte Rote Bete',aus:'rotebete',zwei:1,verk:7,s:EIG(['Waschen und kurz vorkochen','Schälen und in Scheiben schneiden'],'Etwa 90 Minuten bei 100 Grad einkochen')},
 kuerbis:{ort:'kessel',n:'Eingeweckter Kürbis',aus:'kuerbis',zwei:1,verk:7,s:EIG(['Ein Stückchen probieren: bitter heißt wegwerfen','Schälen, würfeln und kurz blanchieren'],'Etwa 90 Minuten bei 100 Grad einkochen')},
 sauregurken:{ort:'glas',n:'Saure Gurken',aus:'gurke',re:/Gewürzgurke|saure Gurke/i,verk:6,s:['Gurken gründlich waschen','Mit Dill und Senfkörnern ins Glas schichten','Salzwasser ansetzen, 20 g Salz je Liter','Die Gurken ganz mit Salzwasser bedecken','Ein Gewicht darauflegen','Eine Woche warm, dann kühl stellen']},
 saurebohnen:{ort:'glas',n:'Saure Bohnen',aus:'bohne',verk:6,s:['Waschen und die Enden abschneiden','5 bis 10 Minuten vorkochen, roh sind sie giftig','Abkühlen lassen','Mit Salzwasser ins Glas füllen','Ein Gewicht darauflegen','Eine Woche warm, dann kühl stellen']},
 sauremoehren:{ort:'glas',n:'Saure Möhren',aus:'moehre',verk:6,s:['Möhren gründlich waschen','In Stifte schneiden','Dicht ins Glas stellen','Salzwasser darüber, 20 g Salz je Liter','Ein Gewicht darauflegen','Eine Woche warm, dann kühl stellen']},
 apfelringe:{ort:'doerr',n:'Apfelringe',aus:'apfel',verk:5,img:'apfelringe',s:['Waschen und das Kerngehäuse ausstechen','In Ringe schneiden','Auf eine Schnur fädeln, ohne dass sie sich berühren','Warm und luftig etwa eine Woche aufhängen','In eine dichte Dose legen']}};
Object.entries(EIM).forEach(([k,e])=>{HOFW['ei_'+k]={n:e.n,ein:e.n,f:'ei_'+k,kauf:0,verk:e.verk,img:e.img||'ei_'+k,selbst:1};FRISCH['ei_'+k]=[e.n,e.re||/$^/]});
// Bild zum gerade erledigten Schritt (nach Stichwort)
const EI_SB=[[/Ins Glas|in Gläser|ins Glas/,'ei_s_fuellen'],[/einkochen/,'ei_s_kessel'],[/abkühlen lassen|Im Handtuch/,'ei_s_abkuehlen'],[/Deckel prüfen/,'ei_s_deckel'],[/Salzwasser (ansetzen|darüber)|mit Salzwasser/,'ei_s_lake'],[/Gewicht/,'ei_s_beschweren'],[/je Kilo/,'ei_s_salzen'],[/Stampfen/,'ei_s_stampfen'],[/ausstechen/,'hg_apfelstechen_2']];
const eiBild=t=>{const b=EI_SB.find(([r])=>r.test(t));return b?`<img src="img/motive/${b[1]}.webp" alt="" style="width:64px;height:64px;vertical-align:middle;margin-right:8px" onerror="this.remove()">`:''};
const EI_FRAGE={kessel:[['Deckel gewölbt?',['Nicht öffnen, wegwerfen','Kurz probieren','Noch einmal kochen']],['Warum kocht man Gemüse zweimal ein?',['Sporen überleben das erste Erhitzen','Wegen der Farbe','Damit das Glas hält']],['Zucchini oder Kürbis schmeckt bitter?',['Wegwerfen','Lange kochen','Sauer einlegen']],['Reicht Essig allein zum Haltbarmachen?',['Nein, dazu Hitze, Zucker oder Salz','Ja, immer','Nur bei Vollmond']]],
  glas:[['Was tust du mit Bohnen, bevor du sie säuerst?',['Vorkochen','Roh einstampfen','Einfrieren']],['Pelziger Schimmel im Glas?',['Wegwerfen','Abschöpfen und essen','Noch einmal aufkochen']],['Verdirbt Jodsalz die Gärung?',['Eine Untersuchung fand das nicht','Ja, immer','Ja, das Glas wird giftig']]],
  doerr:[['Wie lagerst du getrocknete Apfelringe?',['Trocken in einer dichten Dose','Feucht im Beutel','Offen im Bad']]]};
let ei=null;// laufende Arbeit oder Meldung
const einm=()=>st.einm=st.einm||[];
const eiReif=x=>st.lvl>x.m;
const eiPlatz=o=>einm().filter(x=>EIM[x.k].ort===o).length<2;
const eiHtml=o=>{const F=frisch(),[titel,text]=EI_ORT[o];let h=`<h3>${titel}</h3><p class="hint">${text}</p>`;
  if(ei&&ei.ort===o){const e=EIM[ei.k];
    if(ei.art==='setzen')return h+`<p>${ei.n?eiBild(e.s[ei.n-1]):''}<b>${e.n}: Schritt ${ei.n+1} von ${e.s.length}. Was kommt jetzt?</b>${ei.msg?' <i>'+ei.msg+'</i>':''}</p><div class="nbG">${ei.o.filter(i=>i>=ei.n).map(i=>`<button class="go alt" type="button" data-ei="s:${i}">${e.s[i]}</button>`).join('')}<button class="go" type="button" data-ei="weg">Abbrechen</button></div>`;
    if(ei.art==='frage')return h+`<p><b>${ei.t}</b></p><div class="nbG">${ei.o.map(([t],j)=>`<button class="go alt" type="button" data-ei="a:${j}">${t}</button>`).join('')}</div>`;
    h+=`<p class="bonAn">${ei.t}</p>`}
  h+=einm().map((x,i)=>{const e=EIM[x.k];if(e.ort!==o)return '';const r=eiReif(x);return `<div class="stage"><div><b>${e.n}</b><span>${!r?(o==='kessel'?'Steht bis morgen. Im nächsten Monat das zweite Mal erhitzen.':'Noch einen Monat.'):o==='kessel'?'Ein Tag ist vergangen.':'Fertig!'}</span></div>${r?`<button class="go" type="button" data-ei="ab:${i}">${o==='kessel'?'2. Erhitzen':'Ins Lager'}</button>`:'<span class="done">Wartet</span>'}</div>`}).join('');
  const L=Object.entries(EIM).filter(([k,e])=>e.ort===o),da=L.filter(([k,e])=>(F[e.aus]||0)>=2),fehlt=L.filter(([k,e])=>(F[e.aus]||0)<2);
  h+=da.map(([k,e])=>`<div class="stage"><div><b>${e.n}</b><span>Braucht 2× ${FRISCH[e.aus][0]} (du hast ${F[e.aus]}).</span></div><button class="go" type="button" data-ei="neu:${k}" ${eiPlatz(o)?'':'disabled'}>${eiPlatz(o)?'Machen':'Voll'}</button></div>`).join('');
  return h+(fehlt.length?`<details><summary>Dafür fehlt noch die Ernte (${fehlt.length})</summary><p>${fehlt.map(([k,e])=>`${e.n}: 2× ${FRISCH[e.aus][0]}`).join(' · ')}<br>Obst kommt von der Streuobstwiese, Gemüse aus deinem Garten.</p></details>`:'')};
const einmHtml=()=>eiHtml('kessel')+eiHtml('glas')+eiHtml('doerr');
const eiFertig=(k,n,o)=>{const F=frisch(),e=EIM[k];F['ei_'+k]=(F['ei_'+k]||0)+n;const erst=vkFirst('ei_'+o,o==='doerr'?'Getrocknetes hält sich viele Wochen.':o==='glas'?'Sauer Eingelegtes hält sich kühl viele Monate.':'Eingewecktes hält sich kühl etwa ein Jahr.');const Q=rnd(EI_FRAGE[o]);
  ei={ort:o,k,art:'frage',t:`${n}× ${e.n} ${n>1?'stehen':'steht'} im Lager.${erst} Deine Oma fragt: ${Q[0]}`,o:shuffle(Q[1].map((t,j)=>[t,j===0?1:0]))};tune([523,659,784,1046])};
const eiTun=c=>{const [a,x]=c.split(':'),F=frisch(),L=einm();
  if(a==='neu'){const e=EIM[x];if(!e||(F[e.aus]||0)<2||!eiPlatz(e.ort))return;ei={ort:e.ort,k:x,art:'setzen',n:0,f:0,msg:'',o:shuffle(e.s.map((_,j)=>j))}}
  else if(a==='weg')ei=null;
  else if(a==='s'&&ei&&ei.art==='setzen'){const e=EIM[ei.k],i=+x;if(i!==ei.n){ei.f++;ei.msg='Noch nicht, überleg noch mal.';beep(260,.25,'square',200)}else{ei.n++;ei.msg='';beep(660,.1);
    if(ei.n===e.s.length){if((F[e.aus]||0)<2){ei=null}else{F[e.aus]-=2;st.score+=5;const n=ei.f?1:2;
      if(e.ort==='kessel'&&!e.zwei)eiFertig(ei.k,n,e.ort);
      else{L.push({k:ei.k,m:st.lvl,n});ei={ort:e.ort,k:ei.k,art:'info',t:`<b>Geschafft!</b> +5 Punkte. ${e.zwei?'Morgen, also im nächsten Monat, wird noch einmal erhitzt.':'Im nächsten Monat ist es fertig.'}`};tune([523,659,784])}}}}}
  else if(a==='ab'){const y=L[+x];if(!y||!eiReif(y))return;L.splice(+x,1);eiFertig(y.k,y.n,EIM[y.k].ort)}
  else if(a==='a'&&ei&&ei.art==='frage'){const ok=ei.o[+x]&&ei.o[+x][1];if(ok)st.know+=2;ei={ort:ei.ort,k:ei.k,art:'info',t:ok?'<b>Richtig, +2 Wissen.</b>':`Richtig war: <b>${ei.o.find(o=>o[1])[0]}</b>.`};ok?tune([880,1100,1320]):beep(260,.25,'square',200)}
  save();hud();renderHut()};
