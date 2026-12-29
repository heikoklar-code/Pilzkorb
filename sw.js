// Pilzkorb: einfacher Zwischenspeicher. Erst aus dem Netz laden, bei fehlender Verbindung aus dem Speicher.
const C='pilzkorb-v2';
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET')return;
  // Die Seite selbst immer frisch vom Netz holen, damit neue Versionen sofort ankommen.
  const q=e.request.mode==='navigate'||/\/(index\.html)?$/.test(new URL(e.request.url).pathname)?new Request(e.request.url,{cache:'no-cache'}):e.request;
  e.respondWith(fetch(q).then(r=>{const u=new URL(e.request.url);if(r.ok&&u.origin===location.origin&&(!u.search||u.pathname.includes('/img/raeume/'))){const c=r.clone();caches.open(C).then(x=>x.put(e.request,c))}return r})
    .catch(()=>caches.match(e.request)));
});
