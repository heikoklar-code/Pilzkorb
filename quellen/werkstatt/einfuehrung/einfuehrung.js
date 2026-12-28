// Entwurf: freiwillige Einführung für neue Spieler. Noch NICHT im Spiel.
// Gehört in den Skript-Block von index.html (benutzt $, st, anrHtml, anrSet, save, wbSt).
const EINF='pilzkorb-einf';
const EINF_S=[
 {z:['[data-ort="wald"]','[data-ort="wiese"]'],h:'Sammeln',t:'Im <b>Wald</b> und auf der <b>Wiese</b> findest du Pilze, Kräuter und Früchte. Tipp dort eine Stelle an. Nimm nur so viel, wie du brauchst.'},
 {z:['[data-raum="stube"]'],h:'Bei Oma und Opa',t:'Bring deine Funde in die <b>Gute Stube</b>. Oma prüft sie mit der Lupe. Dort liest du die Naturkunde und machst ihr Quiz. Echte Pilze lässt du immer von einer Pilzberatung prüfen.'},
 {z:['[data-raum="vorrat"]','[data-raum="markt"]'],h:'Vorrat und Markt',t:'In der <b>Vorratskammer</b> liegt, was du für den Winter haltbar machst. Am <b>Marktstand</b> verkaufst und kaufst du für Taler.'},
 {z:['[data-monat]','[data-er]'],h:'Das Jahr läuft weiter',t:'Mit <b>▶</b> geht es in den nächsten Monat, dann wächst Neues. Unter <b>🏆</b> siehst du, was du schon erreicht hast.'},
 {z:[],h:'Los geht’s',t:'Ein <b>roter Punkt</b> zeigt dir, wo gerade etwas zu tun ist. Fang am besten im Wald an. Viel Freude auf dem Wissenshof!'}];
document.head.insertAdjacentHTML('beforeend',`<style>
#einf{position:fixed;inset:0;z-index:1800;display:none}
#einf.dunkel{background:rgba(20,28,10,.55)}
#einf .eRing{box-sizing:border-box;position:absolute;border:4px solid #ffd35a;border-radius:16px;box-shadow:0 0 14px 4px rgba(255,211,90,.8);pointer-events:none}
#einf .eKarte{position:absolute;left:50%;bottom:12px;transform:translateX(-50%);width:min(560px,calc(100% - 24px));max-height:calc(100% - 76px);overflow:auto;box-sizing:border-box;background:#fbf0da;color:#3d2a14;border:3px solid #c8642a;border-radius:18px;padding:12px 18px;text-align:center}
#einf .eKarte h2{margin:0 0 6px;font-size:21px;color:#7a3b12}
#einf .eKarte p{margin:0 0 10px;font-size:15px;line-height:1.4}
#einf .acts{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin:6px 0 0}
#einf .go{min-height:40px;font-size:15px;padding:0 18px}
#einf .eZ{display:block;font-size:12px;opacity:.7;margin-bottom:2px}
</style>`);
document.body.insertAdjacentHTML('beforeend','<div id="einf" role="dialog" aria-modal="true"></div>');
let einfI=-1;
const einfZu=()=>{$('einf').style.display='none';einfI=-1};
const einfZeig=i=>{einfI=i;const E=$('einf');E.style.display='block';
  if(i<0){E.className='dunkel';E.innerHTML=`<div class="eKarte"><h2>Neu auf dem Wissenshof?</h2><p>Oma und Opa zeigen dir in <b>5 kurzen Schritten</b>, wo du was findest. Du kannst jederzeit aufhören.</p><p style="margin-bottom:0"><b>Wie soll Oma dich nennen?</b></p>${anrHtml('einf')}<div class="acts"><button class="go" type="button" data-e="0">Ja, zeig mir den Hof</button><button class="go alt" type="button" data-e="zu">Nein, ich schau selbst</button></div></div>`;return}
  const s=EINF_S[i],letzte=i===EINF_S.length-1;E.className='';
  const rs=s.z.map(q=>document.querySelector('#hofP '+q)).filter(Boolean).map(el=>el.getBoundingClientRect());
  // Alles abdunkeln, nur die erklärten Knöpfe bleiben hell
  E.style.background='';
  const ringe=rs.length?`<svg width="100%" height="100%" style="position:absolute;inset:0"><mask id="eM"><rect width="100%" height="100%" fill="#fff"/>${rs.map(r=>`<rect x="${r.left-4}" y="${r.top-4}" width="${r.width+8}" height="${r.height+8}" rx="14" fill="#000"/>`).join('')}</mask><rect width="100%" height="100%" fill="rgba(20,28,10,.55)" mask="url(#eM)"/></svg>`+rs.map(r=>`<div class="eRing" style="left:${r.left-6}px;top:${r.top-6}px;width:${r.width+12}px;height:${r.height+12}px"></div>`).join(''):'';
  E.innerHTML=ringe+`<div class="eKarte"><span class="eZ">Schritt ${i+1} von ${EINF_S.length}</span><h2>${s.h}</h2><p>${s.t}</p><div class="acts">${letzte?'':'<button class="go alt" type="button" data-e="zu">Beenden</button>'}${i?`<button class="go alt" type="button" data-e="${i-1}">Zurück</button>`:''}<button class="go" type="button" data-e="${letzte?'zu':i+1}">${letzte?'Fertig':'Weiter'}</button></div></div>`};
$('einf').addEventListener('click',e=>{e.stopPropagation();
  const a=e.target.closest('[data-anr]');if(a){anrSet(+a.dataset.anr);einfZeig(-1);const n=$('einfNm');if(n)n.focus();return}
  const b=e.target.closest('[data-e]');if(!b)return;b.dataset.e==='zu'?einfZu():einfZeig(+b.dataset.e)});
document.addEventListener('input',e=>{if(e.target.id==='einfNm'){wbSt().nm=e.target.value.trim().slice(0,20);save()}});
addEventListener('resize',()=>{if(einfI>=0)einfZeig(einfI)});
// Angebot nur für wirklich Neue, nur einmal
const einfAngebot=()=>{try{if(localStorage.getItem(EINF)||(st&&st.score>0))return false;localStorage.setItem(EINF,'1')}catch(e){return false}einfZeig(-1);return true};
// In den Einstellungen (⚙) jederzeit noch einmal ansehen
$('setFs').insertAdjacentHTML('afterend','<button class="go alt" type="button" id="setEinf">Einführung ansehen</button>');
$('setEinf').addEventListener('click',()=>{zu();showHof();einfZeig(0)});
