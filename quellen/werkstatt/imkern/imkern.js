// ===== Opas Bienenstand, Paket A und B: Stufe 1 bis 7, Bienenjahr, eigenes Volk, Honig und Wachs. Vorlage: quellen/werkstatt/imkern/ =====
// Öffnet sich mit dem eigenen Garten (Heiko 26.12.2026). Nutzt: zeig, bildS, nbHand, HANDN, st, save, hud, tune, beep, shuffle, mon.
const IMK_ST=['Zuschauen','Blüten und Futter','Das Volk öffnen','Schwarm und junges Volk','Honig und Wachs','Gesund durch den Winter','Bewahren und weitergeben'];
// [Titel, Text, Bild, Frage, [richtig, falsch, falsch]]
const IMK=[[
['Am Flugloch lesen','Du musst den Kasten nicht öffnen, um viel zu sehen. Tragen die Bienen dicke, bunte Pollenhöschen heim, dann ziehen sie junge Brut auf, und die Königin ist sehr wahrscheinlich da.','biene_pollen','Was verraten dir die Pollenhöschen?',['Im Volk wächst junge Brut heran','Das Volk will ausziehen','Der Honig ist reif']],
['Ruhig und von der Seite','Stell dich neben den Kasten, nicht davor. So stehst du den Bienen nicht im Weg, und sie fliegen in Ruhe aus und ein.','im_seitlich','Wo stellst du dich hin?',['Seitlich neben den Kasten','Direkt vor das Flugloch','Auf den Deckel']],
['Opas Werkzeug','Dein Opa hat den Smoker für den Rauch, den Stockmeißel, um verklebte Teile zu lösen, einen Besen zum sanften Abkehren und den Hut mit Schleier.','stockmeissel','Wozu braucht er den Stockmeißel?',['Zum Lösen verklebter Teile','Zum Schleudern des Honigs','Zum Füttern']],
['Ein gutes Plätzchen','Morgensonne, mittags etwas Schatten, kein Zugwind, das Flugloch nach Osten oder Südosten und eine Tränke in der Nähe. Zum Nachbarn hin hilft eine Hecke: Dann fliegen die Bienen höher darüber weg.','ort_bienenhaus','Was braucht ein guter Bienenstand?',['Windschutz und Morgensonne','Einen dunklen Keller','Den ganzen Tag Schatten im kalten Loch']]],
[
['Der Frühling','Hasel und Weide liefern den ersten Pollen. Dann kommen die Obstbäume, der Löwenzahn und der Raps. Jetzt wächst das Volk.','salweide_bienen','Was blüht für die Bienen zuerst?',['Hasel und Weide','Linde','Efeu']],
['Der Sommer','Brombeere, Robinie, Klee und Linde tragen den Sommer. Unter einer blühenden Linde hörst du das Summen schon von Weitem.','linde_biene','Wann blüht die Linde?',['Im Sommer','Im März','Im Oktober']],
['Der Spätsommer','Besenheide, Goldrute, Minze und zuletzt der Efeu. Seine unscheinbaren Blüten sind im Herbst ein gedeckter Tisch.','im_efeubiene','Welche Pflanze hilft ganz spät im Jahr?',['Efeu','Kirsche','Weide']],
['Die Trachtlücke','So heißt die Zeit, in der wenig blüht. Dann passt dein Opa auf, dass genug Futter im Kasten ist. Ein Volk darf keinen Tag hungern.','im_futterteig','Was ist eine Trachtlücke?',['Eine Zeit mit wenig Blüten','Ein Loch im Bienenkasten','Die Ruhe im Winter']]],
[
['Rauch mit Maß','Ein kurzer Stoß Rauch am Flugloch oder unter dem Deckel, mehr nur, wenn nötig. In den Smoker kommen trockene Hobelspäne, morsches Holz oder getrocknete Kräuter.','im_rauch','Wie viel Rauch gibst du?',['So wenig wie nötig','So viel wie möglich','Gar keinen, du klopfst an']],
['Die Wabe halten','Zieh das Rähmchen langsam heraus und halte es über dem offenen Kasten. Fällt eine Biene oder die Königin herunter, landet sie zu Hause und nicht im Gras.','im_halten','Wo hältst du die Wabe?',['Über dem offenen Kasten','Neben dem Weg','Über der Wiese']],
['Winzige Eier','Stehende Eier, so fein wie ein Stiftchen, heißen Stifte. Ein Ei bleibt nur etwa drei Tage ein Ei. Siehst du Stifte, war die Königin also gerade erst da, auch wenn du sie nicht findest.','im_stifte','Was zeigen dir die Stifte?',['Die Königin hat vor Kurzem Eier gelegt','Der Honig ist reif','Das Volk friert']],
['Die Stockkarte','Dein Opa schreibt auf: Datum, Brut, Futter und was ihm auffällt. Vor dem nächsten Öffnen liest er nach und weiß, worauf er achten muss.','im_stockkarte','Wozu ist die Stockkarte gut?',['Zum Vergleichen beim nächsten Mal','Nur für den Honigverkauf','Zum Anzünden des Smokers']]],
[
['Schwarmzellen','Hängen lange Zellen wie kleine Zapfen an den Waben, dann plant das Volk auszuziehen. Von April an sieht dein Opa alle sieben Tage nach, spätestens alle neun.','weiselzelle','Wie oft siehst du in der Schwarmzeit nach?',['Alle sieben Tage','Einmal im Sommer','Jede Stunde']],
['Der Ableger','Eine Brutwabe mit einer Königinnenzelle und Bienen kommt in einen eigenen Kasten. So wächst aus einem starken Volk ein junges. Nach etwa drei Wochen schaust du nach junger Brut.','beute_offen','Was ist ein Ableger?',['Ein junges Volk aus einem starken','Ein altes Rähmchen','Ein Futtergefäß']],
['Einen Schwarm fangen','Die Traube leicht mit Wasser benebeln, in die Schwarmkiste kehren und kühl und dunkel stellen. Nach ein bis zwei Tagen ziehen die Bienen in ihre neue Wohnung.','schwarmkiste','Wohin kommt die Kiste zuerst?',['Kühl und dunkel','In die pralle Sonne','Neben den Ofen']],
['Ein altes Recht','Zieht dein Schwarm aus, bleibt er deiner, solange du ihm sofort folgst. Gibst du auf, gehört er niemandem mehr. So steht es bis heute im Gesetz.','bienenschwarm','Wann verlierst du deinen Schwarm?',['Wenn du ihm nicht sofort folgst','Sobald er auffliegt','Niemals']]],
[
['Ist der Honig reif?','Die Waben sollen zu mehr als zwei Dritteln mit Wachs verschlossen sein. Dann die Stoßprobe: die Wabe kräftig nach unten rucken. Spritzt nichts heraus, ist er so weit.','raehmchen_honig','Bei der Stoßprobe spritzt es. Was heißt das?',['Der Honig ist noch nicht reif','Er ist besonders gut','Er ist zu alt']],
['Ernten und schleudern','An einem trockenen Tag, denn Honig zieht Wasser aus der Luft. Entdeckeln, schleudern, durch ein doppeltes Sieb laufen lassen, zwei bis drei Tage ruhen lassen, abschäumen, abfüllen.','honigschleuder','Warum ein trockener Tag?',['Honig zieht Wasser aus der Luft','Die Schleuder rostet sonst','Die Bienen schlafen dann']],
['Wachs gewinnen','Alte Waben kommen bald in den Wachsschmelzer, sonst machen sich Wachsmotten darüber her. An blankem Eisen wird flüssiges Wachs grau.','wachsbloecke','Was macht blankes Eisen mit dem Wachs?',['Es wird grau','Es wird süß','Gar nichts']],
['Ein ehrliches Glas','Wer Honig verkauft, schreibt aufs Glas: Honig, Ursprungsland, Name und Anschrift, Gewicht, mindestens haltbar bis, Losnummer und wie man ihn lagert. Die Losnummer darf fehlen, wenn das Datum auf den Tag genau ist.','honigglas','Was gehört auf das Glas?',['Das Ursprungsland','Die Farbe des Bienenkastens','Der Name der Königin']]],
[
['Milben zählen','Eine Einlage unter dem Volk fängt die Varroamilben, die herabfallen. Fallen im Juli mehr als fünf bis zehn am Tag, wird bald behandelt.','im_milbenbrett','Was zählst du auf der Einlage?',['Herabgefallene Milben','Bienen am Flugloch','Volle Honigzellen']],
['Der Plan gegen die Milbe','Im Frühling Drohnenbrut ausschneiden, nach der letzten Ernte zum Beispiel Ameisensäure, im Winter ohne Brut zum Beispiel Oxalsäure. Nur zugelassene Mittel, genau nach Zettel, mit Schutz, und jede Behandlung ins Bestandsbuch.','raehmchen_brut','Wann wird nicht mit Säure behandelt?',['Solange Honig für die Ernte eingetragen wird','Im Winter ohne Brut','Nach der letzten Ernte']],
['Auffüttern','Gleich nach der letzten Ernte, abends: drei Kilo Zucker auf zwei Liter Wasser. Ein Volk braucht rund 14 bis 16 Kilo Wintervorrat. Fremden Honig bekommt es nie, er kann Krankheiten bringen.','im_futterteig','Warum wird abends gefüttert?',['Damit keine Räuberei entsteht','Weil Zucker sonst schmilzt','Weil nur dann die Königin frisst']],
['Ein neuer Gast','Die Asiatische Hornisse ist dunkel, mit einem orangen Band am Hinterleib und gelben Beinspitzen. Sichtung oder Nest meldest du der Naturschutzbehörde und gehst nicht selbst heran. Unsere heimische Hornisse ist geschützt.','im_vespa','Du entdeckst ihr Nest. Was tust du?',['Melden','Selbst abbrennen','Wegschauen']]],
[
['Die Zeidler','Früher hielten Zeidler ihre Bienen in hohlen Bäumen im Wald. Im Nürnberger Reichswald bekamen sie 1350 von Kaiser Karl dem Vierten besondere Rechte.','im_zeidler','Wo hielten die Zeidler ihre Bienen?',['In hohlen Bäumen','In Kellern','Auf Dächern']],
['Körbe aus Stroh','Lange lebten die Völker in Strohkörben, unten mit Moos abgedichtet, und wurden zur Heideblüte gefahren. Erst um 1850 kamen Rähmchen zum Herausnehmen und bald die Honigschleuder.','bienenkorb_stroh','Was war um 1850 neu?',['Rähmchen zum Herausnehmen','Bienen ohne Stachel','Honig ohne Blüten']],
['Die Wildbienen','Wo viele Völker auf wenige Blüten treffen, wird es für Wildbienen eng. Darum lieber wenige Völker und viele Blumen.','mauerbiene','Was hilft allen Bienen?',['Mehr Blüten','Mehr Völker auf engem Raum','Weniger Wasser']],
['Selbst anfangen','Ein Kurs beim Imkerverein und ein erfahrener Pate. Spätestens zu Beginn meldest du deine Völker beim Veterinäramt, je nach Bundesland auch bei der Tierseuchenkasse.','opa_imker','Was musst du tun, wenn du Bienen hältst?',['Sie beim Veterinäramt melden','Gar nichts','Nur Honig verschenken']]]];
// Bienenjahr, Januar bis Dezember
const IMK_JAHR=['Die Bienen sitzen eng beisammen. Wir lassen sie in Ruhe und schauen nur, ob das Flugloch frei ist.',
'Ich hebe den Kasten hinten an. Ist er leicht, bekommen sie Futterteig.','An einem milden Tag schaue ich kurz hinein: Gibt es Eier? Reicht das Futter?',
'Die Kirschen blühen, jetzt brauchen sie mehr Platz.','Jede Woche sehe ich nach, ob das Volk ans Schwärmen denkt.','Der erste Honig ist reif. Geschleudert wird an einem trockenen Tag.',
'Nach der letzten Ernte geht es gegen die Varroamilbe.','Jetzt wird gefüttert, und die Fluglöcher werden klein gehalten, damit niemand räubert.',
'Bis etwa zum 10. September muss das Winterfutter im Kasten sein.','Ein Gitter vor das Flugloch, sonst zieht eine Maus ein.',
'Ich sehe nur nach, ob die Deckel fest sitzen.','Ist keine Brut mehr da, bekommen sie die Winterbehandlung. Abends ziehen wir Kerzen.'];
// ----- Eigenes Volk: ab Stufe 4. Je Monat eine Arbeit. Es stirbt nie (Heiko 26.12.2026), Versäumtes bringt nur weniger Honig.
// [Knopf, Frage, [richtig, falsch, falsch], Art]  Monat 0=Januar
const IMK_ARB={1:['Gewicht prüfen','Der Kasten ist leicht. Was tust du?',['Futterteig auflegen','Honig herausnehmen','Den Kasten offen lassen'],'pflege'],
 2:['Kurz hineinschauen','Es ist mild. Woran siehst du, dass die Königin da war?',['An stehenden Eiern','An leeren Waben','Am Wetter'],'pflege'],
 3:['Mehr Platz geben','Die Kirschen blühen. Was braucht das Volk?',['Eine zweite Kiste','Weniger Platz','Ein geschlossenes Flugloch'],'pflege'],
 4:['Nach Schwarmzellen sehen','Wie oft siehst du jetzt nach?',['Alle sieben Tage','Nur im Herbst','Gar nicht'],'pflege'],
 5:['Honig ernten','Wann ist eine Wabe reif?',['Wenn bei der Stoßprobe nichts spritzt','Wenn sie leer ist','Wenn es regnet'],'ernte'],
 6:['Ernten und Milben behandeln','Was kommt nach der letzten Ernte?',['Die Behandlung gegen die Milbe','Die Winterruhe ohne Futter','Ein neuer Anstrich'],'ernte'],
 7:['Auffüttern','Wann fütterst du?',['Abends','In der Mittagshitze','Nur im Frühling'],'futter'],
 8:['Winterfutter abschließen','Bis wann soll das Futter im Kasten sein?',['Etwa bis zum 10. September','Bis Weihnachten','Bis zum Frühling'],'futter'],
 9:['Mäusegitter anbringen','Wozu das Gitter am Flugloch?',['Damit keine Maus einzieht','Damit keine Biene hinaus kann','Gegen den Regen'],'pflege'],
 11:['Winterbehandlung','Wann wird jetzt behandelt?',['Wenn keine Brut mehr da ist','Mitten in der Brutzeit','Während der Honigernte'],'milbe']};
const imkVolk=()=>imkSt().volk;
const imkArbeit=()=>{const v=imkVolk();return v&&v.getan!==st.lvl?IMK_ARB[mon()]:null};
// Gläser Honig: 2 im Juni, 1 im Juli, dazu bis zu 2 für Pflege, je 1 für Futter und Milbenbehandlung im letzten Jahr
const imkErnte=()=>{const v=imkVolk(),j=mon()===5,n=(j?2:1)+(j&&st.hofbau&&st.hofbau.bi_traenke?1:0)+(j&&st.hofbau&&st.hofbau.bi_beute?1:0)+(j?Math.min(2,v.pflege||0):0)+(j&&v.futter?1:0)+(j&&v.milbe?1:0);if(j){v.pflege=0;v.futter=0;v.milbe=0}return n};
const imkVolkHtml=()=>{if(!imkFertig(2))return '';const v=imkVolk();
  if(!v)return '<div class="nbG"><button class="go" type="button" data-imk="volk">Dein eigenes Volk holen</button></div>';
  const a=imkArbeit(),F=frisch();return `<p><b>Dein Volk.</b> Honig: ${F.honig} · Wachs: ${F.wachs}</p>`+(a?`<div class="nbG"><button class="go" type="button" data-imk="w">${a[0]}</button></div>`:`<p class="hint">${v.getan===st.lvl?'Für diesen Monat ist alles getan.':'Dein Volk braucht jetzt Ruhe.'}</p>`)};
let imkA=null;
const imkArbeitZeig=()=>{const a=imkArbeit();if(!a)return imkZeig();
  zeig(`<div class="imk"><b>${a[0]}</b><p><b>${a[1]}</b>${imkA.msg?' <i>'+imkA.msg+'</i>':''}</p><div class="nbG">${imkA.o.map(([t],j)=>`<button class="go alt" type="button" data-imk="x:${j}">${t}</button>`).join('')}</div></div>`,imkBild('opa_imker',100),{btn:'Zurück',zu:imkZeig,bg:'bienenstand'})};
const imkArbeitFertig=()=>{const a=imkArbeit(),v=imkVolk(),F=frisch();if(!a)return;let t='Gut gemacht.',bild='bienenbeute';
  if(a[3]==='ernte'){const n=imkErnte();const w=st.hofbau&&st.hofbau.bi_sonne?2:1;F.honig+=n;F.wachs+=w;t=`<b>${n} ${n>1?'Gläser':'Glas'} Honig</b> und <b>${w>1?'2 Stücke':'ein Stück'} Wachs</b>. Den Honig findest du in deinem Lager.`+vkFirst('imk_honig','Am Ende bleibt das Entdeckelungswachs übrig. Es ist das feinste Wachs vom ganzen Volk.');bild='honigglas'}
  else if(a[3]==='pflege')v.pflege=(v.pflege||0)+1;else v[a[3]]=1;
  v.getan=st.lvl;st.score+=5;save();hud();tune([523,659,784,1046]);
  zeig(`<div class="imk">${t} +5 Punkte.</div>`,imkBild(bild,100),{btn:'Weiter',zu:imkZeig,bg:'bienenstand'})};
FRISCH.honig=['Honig',/Honig(?!kuchen)/];FRISCH.wachs=['Bienenwachs',/Bienenwachs/];
HOFW.honig={n:'Honig',ein:'Glas Honig',f:'honig',kauf:0,verk:6,img:'honigglas',selbst:1};
const imkOffen=()=>nbHand().g>=HANDN;
const imkSt=()=>{st.imk=st.imk||{};st.imk.ok=st.imk.ok||{};return st.imk};
const imkFertig=s=>IMK[s].every((_,i)=>imkSt().ok[s+'.'+i]);
const imkOpen=()=>{let s=0;while(s<IMK.length-1&&imkFertig(s))s++;return s};
let imkQ=null;// offene Lektion {s,i,o,msg}
const imkBild=(n,h)=>`<img src="img/motive/${n}.webp" alt="" style="height:${h}px;max-width:100%;object-fit:contain">`;
const imkZeig=()=>{if(!imkOffen())return;const top=imkOpen();imkQ=null;imkA=null;
  zeig(`<div class="imk"><b>Opas Bienenstand.</b><br>„Jetzt im ${MON[mon()]}: ${IMK_JAHR[mon()]}“`+imkVolkHtml()+IMK.slice(0,top+1).map((L,s)=>`<details${s===top?' open':''}><summary><b>Stufe ${s+1}: ${IMK_ST[s]}</b>${imkFertig(s)?' ✓':''}</summary><div class="bauG">${L.map(([t],i)=>`<button class="go bau" type="button" data-imk="l:${s}:${i}">${imkSt().ok[s+'.'+i]?'✓ ':''}${t}</button>`).join('')}</div>${imkHgKnoepfe(s)}</details>`).join('')+'</div>',
    imkBild('opa_imker',120),{btn:'Zurück',bg:'bienenstand'})};
const imkLektion=()=>{const q=imkQ,[t,text,bild,frage]=IMK[q.s][q.i];
  zeig(`<div class="imk"><b>${t}</b><br>${text}<p><b>${frage}</b>${q.msg?' <i>'+q.msg+'</i>':''}</p><div class="nbG">${q.o.map(([a],j)=>`<button class="go alt" type="button" data-imk="a:${j}">${a}</button>`).join('')}</div></div>`,
    imkBild(bild,100),{btn:'Zurück',zu:imkZeig,bg:'bienenstand'})};
const imkTun=c=>{const [a,x,y]=c.split(':');
  if(a==='h'||a==='hw'||a==='ho'||a==='hf')return imkHgTun(a,x);
  if(a==='n')return imkNbAntwort(x);
  if(a==='volk'){if(!imkFertig(2)||imkVolk())return;imkSt().volk={seit:st.lvl};if(st.obst)st.obst.bienen=1;st.know+=2;save();hud();tune([523,659,784,1046]);
    zeig('<div class="imk">„Hier, ein junges Volk von meinen Bienen. Jetzt ist es deins.“<br>Jeden Monat gibt es etwas zu tun. Vergisst du es, stirbt niemand, du erntest nur weniger.<br><small>Deine Obstbäume tragen nun eine Frucht mehr. +2 Wissen.</small></div>',imkBild('beute_offen',100),{btn:'Weiter',zu:imkZeig,bg:'bienenstand'});return}
  if(a==='w'){const k=imkArbeit();if(!k)return;imkA={msg:'',o:shuffle(k[2].map((t,j)=>[t,j===0]))};imkArbeitZeig();return}
  if(a==='x'&&imkA){const o=imkA.o[+x];if(!o)return;if(!o[1]){imkA.msg='Noch nicht, überleg noch mal.';beep(260,.25,'square',200);imkArbeitZeig();return}imkA=null;imkArbeitFertig();return}
  if(a==='l'){imkQ={s:+x,i:+y,msg:'',o:shuffle(IMK[+x][+y][4].map((t,j)=>[t,j===0]))};imkLektion();return}
  if(a!=='a'||!imkQ)return;const q=imkQ,o=q.o[+x];if(!o)return;
  if(!o[1]){q.msg='Noch nicht, lies noch einmal.';beep(260,.25,'square',200);imkLektion();return}
  const k=q.s+'.'+q.i,neu=!imkSt().ok[k],vorher=imkFertig(q.s);imkSt().ok[k]=1;if(neu)st.know+=2;
  const stufe=!vorher&&imkFertig(q.s);save();hud();tune(stufe?[523,659,784,1046]:[660,880]);
  zeig(`<div class="imk"><b>Richtig!</b>${neu?' +2 Wissen.':''}`+(stufe?`<br>„${q.s<IMK.length-1?`Gut gemacht. Jetzt zeige ich dir: ${IMK_ST[q.s+1]}.`:'Du hast gut hingeschaut und gelernt. Jetzt weißt du, was ein Imker wissen muss.'}“`:'')+'</div>',imkBild(IMK[q.s][q.i][2],100),{btn:'Weiter',zu:imkZeig,bg:'bienenstand'})};
$('fundP').addEventListener('click',e=>{const b=e.target.closest('[data-imk]');if(b)imkTun(b.dataset.imk)});
