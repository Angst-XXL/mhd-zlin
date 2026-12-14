// MHD Zlín – offline režim.
// Soubory webu: nejdřív síť, při výpadku uložená kopie. Kopie se tiše obnovuje, jen když už je uložená
// (tedy když uživatel stažení pro offline povolil). Písma se ukládají vždy (jsou malá).
// Hlavička x-offline: 1 (vynucený offline režim) vrací rovnou uloženou kopii bez sítě.
const DATA = 'mhdzl-data', FONTS = 'mhdzl-fonts';
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
const keyOf = u => u.origin + (u.pathname.endsWith('/') ? u.pathname + 'index.html' : u.pathname);
self.addEventListener('fetch', e => {
  const r = e.request;
  if (r.method !== 'GET') return;
  const u = new URL(r.url);
  if (u.host === 'fonts.googleapis.com' || u.host === 'fonts.gstatic.com') {
    e.respondWith((async () => {
      const c = await caches.open(FONTS), hit = await c.match(r);
      const net = fetch(r).then(res => { if (res.ok || res.type === 'opaque') c.put(r, res.clone()); return res; });
      if (hit) { net.catch(() => {}); return hit; }
      return net;
    })());
    return;
  }
  if (u.origin !== location.origin) return;
  e.respondWith((async () => {
    const c = await caches.open(DATA), key = keyOf(u), hit = await c.match(key);
    if (hit && r.headers.get('x-offline')) return hit;
    try {
      const res = await fetch(r);
      if (res.ok && hit && !u.searchParams.has('nocache')) c.put(key, res.clone());
      return res;
    } catch (err) {
      if (hit) return hit;
      throw err;
    }
  })());
});
