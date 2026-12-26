// ===== Opas Bienenstand, Paket A: Stufe 1 bis 3 und das Bienenjahr. Vorlage: quellen/werkstatt/imkern/ =====
// Öffnet sich mit dem eigenen Garten (Heiko 26.12.2026). Nutzt: zeig, bildS, nbHand, HANDN, st, save, hud, tune, beep, shuffle, mon.
const IMK_ST=['Zuschauen','Blüten und Futter','Das Volk öffnen'];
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
['Die Stockkarte','Dein Opa schreibt auf: Datum, Brut, Futter und was ihm auffällt. Vor dem nächsten Öffnen liest er nach und weiß, worauf er achten muss.','im_stockkarte','Wozu ist die Stockkarte gut?',['Zum Vergleichen beim nächsten Mal','Nur für den Honigverkauf','Zum Anzünden des Smokers']]]];
// Bienenjahr, Januar bis Dezember
const IMK_JAHR=['Die Bienen sitzen eng beisammen. Wir lassen sie in Ruhe und schauen nur, ob das Flugloch frei ist.',
'Ich hebe den Kasten hinten an. Ist er leicht, bekommen sie Futterteig.','An einem milden Tag schaue ich kurz hinein: Gibt es Eier? Reicht das Futter?',
'Die Kirschen blühen, jetzt brauchen sie mehr Platz.','Jede Woche sehe ich nach, ob das Volk ans Schwärmen denkt.','Der erste Honig ist reif. Geschleudert wird an einem trockenen Tag.',
'Nach der letzten Ernte geht es gegen die Varroamilbe.','Jetzt wird gefüttert, und die Fluglöcher werden klein gehalten, damit niemand räubert.',
'Bis etwa zum 10. September muss das Winterfutter im Kasten sein.','Ein Gitter vor das Flugloch, sonst zieht eine Maus ein.',
'Ich sehe nur nach, ob die Deckel fest sitzen.','Ist keine Brut mehr da, bekommen sie die Winterbehandlung. Abends ziehen wir Kerzen.'];
const imkOffen=()=>nbHand().g>=HANDN;
const imkSt=()=>{st.imk=st.imk||{};st.imk.ok=st.imk.ok||{};return st.imk};
const imkFertig=s=>IMK[s].every((_,i)=>imkSt().ok[s+'.'+i]);
const imkOpen=()=>{let s=0;while(s<IMK.length-1&&imkFertig(s))s++;return s};
let imkQ=null;// offene Lektion {s,i,o,msg}
const imkBild=(n,h)=>`<img src="img/motive/${n}.webp" alt="" style="height:${h}px;max-width:100%;object-fit:contain">`;
const imkZeig=()=>{if(!imkOffen())return;const top=imkOpen();imkQ=null;
  zeig(`<div class="imk"><b>Opas Bienenstand.</b><br>„Jetzt im ${MON[mon()]}: ${IMK_JAHR[mon()]}“`+IMK.slice(0,top+1).map((L,s)=>`<details${s===top?' open':''}><summary><b>Stufe ${s+1}: ${IMK_ST[s]}</b>${imkFertig(s)?' ✓':''}</summary><div class="bauG">${L.map(([t],i)=>`<button class="go bau" type="button" data-imk="l:${s}:${i}">${imkSt().ok[s+'.'+i]?'✓ ':''}${t}</button>`).join('')}</div></details>`).join('')+'</div>',
    imkBild('opa_imker',120),{btn:'Zurück',bg:'bienenstand'})};
const imkLektion=()=>{const q=imkQ,[t,text,bild,frage]=IMK[q.s][q.i];
  zeig(`<div class="imk"><b>${t}</b><br>${text}<p><b>${frage}</b>${q.msg?' <i>'+q.msg+'</i>':''}</p><div class="nbG">${q.o.map(([a],j)=>`<button class="go alt" type="button" data-imk="a:${j}">${a}</button>`).join('')}</div></div>`,
    imkBild(bild,100),{btn:'Zurück',zu:imkZeig,bg:'bienenstand'})};
const imkTun=c=>{const [a,x,y]=c.split(':');
  if(a==='l'){imkQ={s:+x,i:+y,msg:'',o:shuffle(IMK[+x][+y][4].map((t,j)=>[t,j===0]))};imkLektion();return}
  if(a!=='a'||!imkQ)return;const q=imkQ,o=q.o[+x];if(!o)return;
  if(!o[1]){q.msg='Noch nicht, lies noch einmal.';beep(260,.25,'square',200);imkLektion();return}
  const k=q.s+'.'+q.i,neu=!imkSt().ok[k],vorher=imkFertig(q.s);imkSt().ok[k]=1;if(neu)st.know+=2;
  const stufe=!vorher&&imkFertig(q.s);save();hud();tune(stufe?[523,659,784,1046]:[660,880]);
  zeig(`<div class="imk"><b>Richtig!</b>${neu?' +2 Wissen.':''}`+(stufe?`<br>„${q.s<IMK.length-1?`Gut gemacht. Jetzt zeige ich dir: ${IMK_ST[q.s+1]}.`:'Du hast gut hingeschaut und gelernt. Aus dir wird ein Imker.'}“`:'')+'</div>',imkBild(IMK[q.s][q.i][2],100),{btn:'Weiter',zu:imkZeig,bg:'bienenstand'})};
$('fundP').addEventListener('click',e=>{const b=e.target.closest('[data-imk]');if(b)imkTun(b.dataset.imk)});
