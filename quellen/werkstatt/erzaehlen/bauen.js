// Prüft die Geschichten und baut die Leseseite: node bauen.js ziel.html
const fs=require('fs');
const L=[...require('./opa.js'),...require('./eis.js'),...require('./oma.js')],K=require('./kurz.js');
let lang=0,n=0;
for(const g of L){if(g.kap.length!==4||g.q.length!==3)throw g.k+' unvollständig';
  for(const q of g.q){if(q.o.length!==3||q.a<0||q.a>2)throw g.k+' Frage';n++;const m=Math.max(...q.o.map(o=>o.length));if(q.o[q.a].length<m)lang++}
  console.log(g.k,g.wer,g.kap.map(c=>c.x.length).join(' '))}
console.log('Fragen',n,'längste Antwort nicht richtig',lang);
const neu=['koehler_1','eis_1','sauerkraut_2','hildegard_2','hildegard_3'];
const wer={opa:'Dein Opa',oma:'Deine Oma'},p=t=>t.split(/\n\n+/).map(x=>`<p>${x}</p>`).join('');
const sort=[...L.filter(g=>g.wer==='opa'),...L.filter(g=>g.wer==='oma')];
const html=`<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Neue Geschichten zum Lesen</title>
<style>body{font:18px/1.6 Georgia,serif;background:#fbf3e2;color:#33261a;max-width:720px;margin:0 auto;padding:20px}h1{font-size:26px}h2{margin-top:36px;font-size:22px}h3{font-size:18px}img{display:block;width:100%;max-width:480px;border-radius:10px}details{border:2px solid #c8a26a;border-radius:10px;padding:0 14px;margin:10px 0}summary{cursor:pointer;padding:12px 0;font-weight:bold}summary small{font-weight:normal;display:block}.ok{font-weight:bold;color:#2f6b2f}</style></head><body>
<h1>Neue Geschichten zum Lesen</h1><p>Tippe auf eine Geschichte. Die richtige Antwort im Rätsel ist grün. Unter jeder Überschrift steht das Bild dazu.</p>
<h2>Lange Geschichten</h2>${sort.map(g=>`<details><summary>${wer[g.wer]}: ${g.n}<small>${g.sub}</small></summary>${g.kap.map((c,i)=>`<h3>Kapitel ${i+1}: ${c.t}</h3><img src="b/${g.k}_${i+1}.webp" alt="${c.a}">${neu.includes(g.k+'_'+(i+1))?'<p><i>Dieses Bild stimmt noch nicht.</i></p>':''}${p(c.x)}`).join('')}<h3>Rätsel</h3>${g.q.map(q=>`<p>${q.q}</p><ul>${q.o.map((o,i)=>`<li${i===q.a?' class="ok"':''}>${o}</li>`).join('')}</ul>`).join('')}</details>`).join('')}
<h2>Kurze Stücke</h2>${K.map(k=>`<details><summary>${wer[k.wer]}: ${k.n}</summary>${p(k.t)}</details>`).join('')}
</body></html>`;
if(process.argv[2])fs.writeFileSync(process.argv[2],html);
