const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:760,height:340}}),err=[];p.on('pageerror',e=>err.push(e.message));p.on('response',r=>{if(r.status()>=400)err.push(r.url())});
await p.goto('http://localhost:8778/index.html');await p.waitForTimeout(2500);
console.log((await p.evaluate(()=>document.body.innerText)).match(/Version R\d+[^\n]*/)?.[0],JSON.stringify(err));await b.close()})();
