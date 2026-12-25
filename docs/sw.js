const N="aeen-v4";
self.addEventListener("install",e=>e.waitUntil(caches.open(N).then(c=>c.addAll(["./","data.js","font.ttf"]))));
self.addEventListener("fetch",e=>{if(e.request.method!="GET")return;
e.respondWith(fetch(e.request).then(r=>{const c=r.clone();caches.open(N).then(x=>x.put(e.request,c));return r}).catch(()=>caches.match(e.request,{ignoreSearch:true})))});
