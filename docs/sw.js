// surum 7b2c740bba
const C='yuz-atolyesi',L=["./", "uygulama.webmanifest", "simge-192.png", "ben.js?v=b280ff4b", "detect.js?v=ecd06832", "giris-1.js?v=f51447ad", "giris-2.js?v=f51447ad", "giris-3.js?v=f51447ad", "giris-son.jpg?v=e70254a3", "goz.js?v=464119f8", "human.js?v=f7b65bcf", "models.js?v=2750451c"];
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil((async()=>{await clients.claim();const c=await caches.open(C),ok=new Set(L.map(u=>new URL(u,registration.scope).href));for(const r of await c.keys())if(new URL(r.url).origin==location.origin&&!ok.has(r.url))await c.delete(r);})()));
self.addEventListener('message',e=>{if(e.data=='sakla')e.waitUntil((async()=>{const c=await caches.open(C);for(const u of L)if(!await c.match(u))await c.add(u).catch(()=>{});e.source&&e.source.postMessage('saklandi')})())});
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!='GET')return;
  if(r.mode=='navigate'){e.respondWith(fetch(r,{cache:'no-cache'}).then(x=>{if(x.ok){const y=x.clone();e.waitUntil(caches.open(C).then(c=>c.put('./',y)))}return x}).catch(()=>caches.match('./')));return}
  if(u.origin==location.origin&&u.search.startsWith('?v=')||/fonts\.(googleapis|gstatic)\.com/.test(u.host))e.respondWith(caches.match(r).then(m=>m||fetch(r).then(x=>{if(x.ok){const y=x.clone();e.waitUntil(caches.open(C).then(c=>c.put(r,y)))}return x})));
});
