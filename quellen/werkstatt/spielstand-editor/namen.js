const fs=require('fs'),http=require('http'),path=require('path'),{chromium}=require('playwright');
// Liest die Namen aus dem laufenden Spiel. Aufruf: node namen.js names.json
const ROOT=path.join(__dirname,'../../..');
(async()=>{let h=fs.readFileSync(path.join(ROOT,'index.html'),'utf8');
const m='window.claude?.hot?.snapshot?.(()=>st);';
h=h.replace(m,'window.__x={SP,BV,BAUM,KT,WPOI:WB.poi,REC,SHOP,FRISCH,STAGES,HSTAGES,CSTAGES,GSTAGES,HOFBAU,BAU,BUCH,WB,TITLES,MON,SURP,FISCH};'+m);
const srv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p==='/')return r.end(h);const f=path.join(ROOT,p);fs.existsSync(f)?r.end(fs.readFileSync(f)):(r.statusCode=404,r.end())}).listen(8765);
const b=await chromium.launch(),pg=await b.newPage();pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto('http://localhost:8765/');await pg.waitForTimeout(2500);
const x=await pg.evaluate(()=>{const n=o=>Object.fromEntries(Object.entries(o||{}).map(([k,v])=>[k,(v&&(v.n||v[0]&&typeof v[0]==='string'&&v[0].length<40&&v[0]))||null]));const X=window.__x;
return {BV:n(X.BV),BAUM:n(X.BAUM),KT:n(X.KT),SP:n(X.SP),SURP:n(X.SURP),REC:n(X.REC),SHOP:n(X.SHOP),FRISCH:n(X.FRISCH),STAGES:X.STAGES.map(a=>a.n),HSTAGES:X.HSTAGES.map(a=>a.n),CSTAGES:X.CSTAGES.map(a=>a.n),GSTAGES:X.GSTAGES.map(a=>a.n),HOFBAU:n(X.HOFBAU),BAU:n(X.BAU),
kb:Object.fromEntries(Object.entries(X.BUCH).flatMap(([b,v])=>v.st.flatMap(s=>s.r.map(r=>[b+':'+r.k,r.n])))),buchN:n(X.BUCH),WB:{pois:X.WB.poi?Object.fromEntries(Object.entries(X.WB.poi).map(([k,v])=>[k,v.n||v[0]])):null,keys:Object.keys(X.WB)},TITLES:X.TITLES}});
fs.writeFileSync(process.argv[2]||'names.json',JSON.stringify(x));await b.close();srv.close()})();
