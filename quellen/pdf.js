// Erzeugt anleitung.pdf und kochbuch.pdf aus den HTML-Vorlagen in diesem Ordner.
// Aufruf:  python3 kochbuch/kbgen.py && node pdf.js   (braucht Playwright mit Chromium)
const {chromium}=require('playwright'),path=require('path');
const jobs=[['anleitung/anleitung.html','../anleitung.pdf','Spielanleitung'],['kochbuch/kochbuch.html','../kochbuch.pdf','Das Waldkochbuch']];
(async()=>{const b=await chromium.launch();
for(const [src,out,name] of jobs){const p=await b.newPage();
  await p.goto('file://'+path.join(__dirname,src),{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
  await p.pdf({path:path.join(__dirname,out),format:'A4',printBackground:true,preferCSSPageSize:true,displayHeaderFooter:true,headerTemplate:'<div></div>',
    footerTemplate:`<div style="width:100%;text-align:center;font-size:9px;color:#9a8a70;font-family:sans-serif">Wissenshof · ${name} · Seite <span class="pageNumber"></span> von <span class="totalPages"></span></div>`});
  console.log(out,'fertig');await p.close()}
await b.close()})();
