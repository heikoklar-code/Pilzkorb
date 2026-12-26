const {chromium}=require('playwright');
(async()=>{const [src,out,scale]=process.argv.slice(2);const b=await chromium.launch();
const p=await b.newPage({viewport:{width:2400,height:1697},deviceScaleFactor:+scale||1});
await p.goto('file://'+src);await p.evaluate(()=>document.fonts.ready);await p.waitForLoadState('networkidle');
const bad=await p.evaluate(()=>{const r=[];document.querySelectorAll('img').forEach(i=>{if(!i.naturalWidth)r.push('fehlt '+i.src.split('/').pop())});
document.querySelectorAll('.box').forEach(e=>{if(e.scrollHeight>e.clientHeight+2||e.scrollWidth>e.clientWidth+2)r.push('zu eng: '+e.innerText.slice(0,40)+' '+(e.scrollHeight-e.clientHeight)+'/'+(e.scrollWidth-e.clientWidth));
const b=e.getBoundingClientRect();[...e.querySelectorAll('p,h3,li,table')].forEach(c=>{const q=c.getBoundingClientRect();if(q.bottom>b.bottom+1||q.right>b.right+1||q.top<b.top-1)r.push('ragt raus: '+c.innerText.slice(0,40))})});return r});
console.log(bad.join('\n')||'alles passt');
if(out.endsWith('.pdf'))await p.pdf({path:out,width:'2400px',height:'1697px',printBackground:true});else await p.screenshot({path:out});await b.close()})();
