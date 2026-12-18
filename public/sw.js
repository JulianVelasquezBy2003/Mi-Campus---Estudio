/* Guarda la app en el dispositivo para usarla sin internet y entrega los avisos */
const V='campus-2f22bba256', ARCHIVOS=["./", "index.html", "manifest.webmanifest", "lib/pdf-lib.min.js", "lib/pdf.min.js", "lib/pdf.worker.min.js", "lib/sql-asm.js", "fonts/bricolage-latin-ext.woff2", "fonts/bricolage-latin.woff2", "fonts/figtree-400.woff2", "fonts/figtree-500.woff2", "fonts/figtree-600.woff2", "fonts/figtree-700.woff2", "fonts/fonts.css", "icons/icon-192.png", "icons/icon-512.png", "icons/icon-maskable-512.png"], AV='avisos-campus';
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(ARCHIVOS)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('campus-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const r=e.request; if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
  if(r.mode==='navigate'){e.respondWith(fetch(r).then(x=>{const c=x.clone();caches.open(V).then(h=>h.put('./',c));return x}).catch(()=>caches.match('./')||caches.match('index.html')));return}
  e.respondWith(caches.match(r).then(x=>x||fetch(r).then(y=>{const c=y.clone();caches.open(V).then(h=>h.put(r,c));return y})));
});
/* Avisos: la app deja la lista en la caché; aquí se muestran los que ya tocan */
async function entregar(){
  const c=await caches.open(AV), r=await c.match('./avisos.json'); if(!r)return;
  const l=await r.json(), ya=Date.now(); let cambio=false;
  for(const x of l){ if(!x.enviado&&x.desde<=ya){ await self.registration.showNotification(x.titulo,{body:x.cuerpo,tag:x.clave,icon:'icons/icon-192.png',badge:'icons/icon-192.png'}); x.enviado=1; cambio=true } }
  if(cambio) await c.put('./avisos.json',new Response(JSON.stringify(l),{headers:{'content-type':'application/json'}}));
}
self.addEventListener('periodicsync',e=>{ if(e.tag==='avisos') e.waitUntil(entregar().catch(()=>{})) });
self.addEventListener('notificationclick',e=>{
  e.notification.close();
  e.waitUntil(clients.matchAll({type:'window',includeUncontrolled:true}).then(l=>l.length?l[0].focus():clients.openWindow('./')));
});
