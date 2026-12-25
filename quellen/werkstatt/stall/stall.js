// ===== Stall: Ziegen und Schafe (Mentorin: die Bäuerin) =====
// Nutzt aus index.html: zeig, nbBild, nbHand, HANDN, st, save, hud, tune, beep, shuffle, mon, MON, frisch, FRISCH, showHof.
// Ein Monat = ein Waldstück. Wer die Tiere nicht besucht, verliert nichts und kein Tier leidet (die Bäuerin springt ein).
FRISCH.kaese=['Frischkäse',/Frischkäse|Quark/];
const STALL_ZAHL=3;            // so viele Ziegen-Monate, dann kommen die Schafe dazu
const stallSt=()=>st.stall=st.stall||{z:-1,s:-1,k:-1,schur:-99,n:0,wolle:0,mist:0};
const stallOffen=()=>nbHand().b>=HANDN;
const milchZeit=m=>m>=2&&m<=10;  // März bis November: nach dem Ablammen; davor Ruhezeit
const schurZeit=m=>m>=3&&m<=5;   // April bis Juni
// [Monate oder null, Frage, richtig, falsch, falsch, Erklärung]
const ZIEGE=[
 [null,'Warum stehen hier immer zwei Ziegen und nie eine allein?','Ziegen sind Herdentiere und brauchen ihresgleichen','Eine allein frisst zu wenig Heu','Nur zu zweit passen sie in den Stall','Eine Ziege allein fühlt sich verlassen. Zwei sind das Mindeste.'],
 [null,'Wo ruhen Ziegen am liebsten?','Auf einem trockenen, erhöhten Brett','In der feuchten Ecke am Boden','Draußen im Regen','Ziegen klettern gern. Ein erhöhter Liegeplatz ist für sie das Beste.'],
 [[3,4,5,6,7,8],'Du bringst den Ziegen etwas Grünes mit. Was passt?','Äste mit Laub, zum Beispiel Hasel oder Weide','Zweige von der Eibe','Kirschlorbeer aus der Hecke','Ziegen lieben Laub. Eibe, Kirschlorbeer und Buchsbaum sind giftig.'],
 [[2,3,4,5,6,7,8,9,10],'Was machst du vor dem Melken?','Euter säubern und die ersten Strahlen prüfen','Gar nichts, sofort in den Eimer melken','Das Euter mit kaltem Wasser übergießen und nass lassen','Sauberes Euter, die ersten Strahlen ansehen: So bleibt die Milch gut.'],
 [[2,3,4,5,6,7,8,9,10],'Was machst du mit frischer Ziegenmilch, bevor du sie trinkst?','Abkochen','In die Sonne stellen','Mit Brunnenwasser verdünnen','Rohe Milch kann Keime enthalten. Abkochen macht sie sicher.'],
 [[11,0,1],'Die Ziegen geben gerade keine Milch. Warum?','Sie erholen sich vor der Geburt der Zicklein','Sie mögen keinen Schnee','Sie haben zu viel Heu gefressen','Eine Ziege gibt erst nach einer Geburt Milch. Vor der nächsten lässt man sie ausruhen.'],
 [[2,3],'Die Zicklein kommen bald. Wie lange trägt eine Ziege ungefähr?','Etwa fünf Monate','Etwa drei Wochen','Etwa zwei Jahre','Rund 150 Tage, oft werden es Zwillinge.'],
 [null,'Was brauchen Ziegenklauen?','Regelmäßig schneiden, etwa zwei- bis dreimal im Jahr','Nie etwas, sie fallen ab','Jede Woche Öl','Die Klauen wachsen nach. Beim ersten Mal lässt du es dir zeigen.']];
const SCHAF=[
 [[3,4,5],'Wann schert man die Schafe am besten?','Von April bis Juni, vor der großen Hitze','Mitten im Januar','Im November im Regen','Mindestens einmal im Jahr, und danach Schutz vor Kälte, Nässe und praller Sonne.'],
 [null,'Braucht ein Schaf auch bei Frost Wasser?','Ja, jeden Tag sauberes Wasser','Nein, Schnee reicht immer','Nur im Sommer','Schafe trinken jeden Tag einige Liter, im Sommer noch viel mehr.'],
 [[5,6,7,8],'Du machst Heu und findest Jakobskreuzkraut. Was tust du?','Aussortieren, es bleibt auch getrocknet giftig','Mit ins Heu, beim Trocknen verliert es das Gift','Als Leckerbissen extra geben','Die gelbe Blume verliert beim Trocknen den bitteren Geschmack, aber nicht das Gift.'],
 [null,'Was gehört zur Pflege der Schafe?','Klauen ansehen und bei Bedarf schneiden','Wolle täglich waschen','Hörner anmalen','Lahmt ein Schaf, schaut man sofort nach den Klauen.'],
 [[9,10,11,0,1],'Was braucht der Schafstall im Winter?','Trocken, ohne Zugluft, aber gut gelüftet','Alle Fenster und Ritzen dicht','Nasses Stroh, das wärmt','Trockene Einstreu und frische Luft halten die Schafe gesund.']];
let stallFrage=null;
const stallZeig=msg=>{if(!stallOffen())return;const s=stallSt(),m=mon(),schafe=s.n>=STALL_ZAHL;
  const tier=(bild,titel,text,knopf)=>`<div class="stT"><img src="img/motive/${bild}.webp" alt=""><div><b>${titel}</b><small>${text}</small>${knopf}</div></div>`;
  const b=(a,t,alt)=>`<button class="go${alt?' alt':''}" type="button" data-stall="${a}">${t}</button>`;
  zeig(`<b>Der Stall im ${MON[m]}.</b>${msg?`<br><i>${msg}</i>`:''}<div class="stG">`+
    tier('milchziege','Zwei Ziegen',milchZeit(m)?'Sie geben Milch.':'Ruhezeit vor den Zicklein, keine Milch.',s.z===st.lvl?'<span class="beet">Versorgt</span>':b('z','Versorgen'))+
    (schafe?tier('schaf','Zwei Schafe',schurZeit(m)&&st.lvl-s.schur>=6?'Zeit für die Schur.':`Wolle: ${s.wolle}`,s.s===st.lvl?'<span class="beet">Versorgt</span>':b('s','Versorgen')):
      tier('schaf','Schafe',`Kommen nach ${STALL_ZAHL} Monaten Ziegenpflege (${s.n} von ${STALL_ZAHL}).`,''))+
    (frisch().milch>0&&s.k!==st.lvl?tier('ziegenkaese','Frischkäse',`Aus 1 Milch. Du hast ${frisch().milch}.`,b('k','Zubereiten',1)):'')+'</div>',
    nbBild('👩‍🌾'),{btn:'Zurück',zu:()=>showHof()})};
const stallVersorgen=a=>{const s=stallSt(),m=mon();if(s[a]===st.lvl)return;const L=(a==='z'?ZIEGE:SCHAF).filter(q=>!q[0]||q[0].includes(m));
  const q=L[st.lvl%L.length];stallFrage={a,q,o:shuffle([q[2],q[3],q[4]])};
  zeig(`<b>Füttern, frisches Wasser, ausmisten.</b><br>Die Bäuerin fragt: „${q[1]}“<div class="nbG">${stallFrage.o.map((t,i)=>`<button class="go alt" type="button" data-stq="${i}">${t}</button>`).join('')}</div>`,nbBild('👩‍🌾'),{btn:'Zurück',zu:()=>stallZeig()})};
const stallAntwort=i=>{if(!stallFrage)return;const {a,q,o}=stallFrage,ok=o[i]===q[2],s=stallSt(),m=mon();stallFrage=null;s[a]=st.lvl;s.mist++;
  let ertrag='';
  if(a==='z'){s.n++;if(milchZeit(m)){const n=ok?3:2;frisch().milch+=n;ertrag=` Du melkst <b>${n} Kannen Milch</b>.`}}
  else if(schurZeit(m)&&st.lvl-s.schur>=6){s.schur=st.lvl;s.wolle+=2;ertrag=' Die Schafe werden geschoren: <b>+2 Wolle</b>.'}
  st.wurm=(st.wurm||0)+1;               // der Mist kommt auf den Kompost
  if(ok){st.know+=2;tune([880,1100,1320])}else beep(260,.25,'square',200);
  save();hud();
  stallZeig(`${ok?'Richtig, +2 Wissen.':`Merk dir: <b>${q[2]}</b>.`} ${q[5]}${ertrag} Der Mist wandert auf den Kompost.`)};
const stallKaese=()=>{const s=stallSt();if(s.k===st.lvl||!(frisch().milch>0))return;s.k=st.lvl;frisch().milch--;frisch().kaese++;save();tune([660,880,1100]);
  stallZeig('Milch abkochen, etwas abkühlen lassen, Zitronensaft einrühren, die Flocken im Tuch abtropfen lassen: <b>Frischkäse</b>.')};
// Eier nach Jahreszeit (ersetzt die feste Menge in huehner()): Frühling/Sommer viel, Herbst (Mauser) und Winter wenig
const eierMenge=m=>m>=2&&m<=7?3+Math.floor(R()*2):1+Math.floor(R()*2);
$('fundP').addEventListener('click',e=>{const t=e.target;let b;
  if((b=t.closest('[data-stq]')))stallAntwort(+b.dataset.stq);
  else if((b=t.closest('[data-stall]'))){const a=b.dataset.stall;if(a==='k')stallKaese();else if(a==='open')stallZeig();else stallVersorgen(a)}});
