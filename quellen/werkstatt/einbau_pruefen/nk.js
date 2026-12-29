const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();for(const [w,h] of [[760,340],[844,390],[1920,950]]){const p=await b.newPage({viewport:{width:w,height:h}}),err=[];p.on('pageerror',e=>err.push(e.message));p.on('response',r=>{if(r.status()>=400&&!/zaehler|spielstand/.test(r.url()))err.push(r.url())});
await p.goto('http://localhost:8766/_t.html');await p.waitForTimeout(600);const E=c=>p.evaluate(c=>__e(c),c);
await E("['einf','start'].forEach(i=>{const x=document.getElementById(i);if(x)x.style.display='none'});st.title=tIdx();st.tv=2;wbSt().lv=6");
const fehlt=await E("JSON.stringify([...NKA].filter(k=>!WB.poi[k]))");
let n=0;const arts=JSON.parse(await E("JSON.stringify([...NKA])"));
for(const a of arts){await E(`wbV='${a}';htab='lernen';renderHut();$('hutP').style.display='grid'`);const c=await p.$$eval('#hutC .nkf img',async L=>{for(const i of L){i.loading='eager';await i.decode().catch(()=>{})}return L.filter(i=>i.naturalWidth>0).length});n+=c}
await E("wbV='steinpilz';renderHut()");await p.waitForTimeout(300);
await p.evaluate(()=>document.querySelectorAll('#hutC .wbs')[2].scrollIntoView());await p.waitForTimeout(400);await p.screenshot({path:`/tmp/t/nk${w}.png`});
await p.click('#hutC .wbs:nth-of-type(3) .nkf').catch(()=>p.locator('#hutC .nkf').nth(2).click());await p.waitForTimeout(400);await p.screenshot({path:`/tmp/t/nkg${w}.png`});
console.log(w,'fehlende Arten',fehlt,'Bilder',n,err.slice(0,3));await p.close()}await b.close()})();
