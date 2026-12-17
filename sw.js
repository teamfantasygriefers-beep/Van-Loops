// Road Trip Planner service worker: the app works offline once visited; "Save for offline" also keeps a trip's photos.
const CACHE = 'rtp-v19', TRIPS = 'rtp-trips';
const SHELL = ['./', './index.html', './manifest.webmanifest', './icon-192.png', './icon-512.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE && k !== TRIPS).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const req = e.request, u = new URL(req.url);
  if (req.method !== 'GET') return;
  if (u.origin !== location.origin) {
    // photos saved for offline: try the network, fall back to the saved copy
    if (req.destination === 'image') e.respondWith(fetch(req).catch(() => caches.match(req, { ignoreVary: true }).then(r => r || Response.error())));
    return;
  }
  // network first for the page and data so updates show up; fall back to the cached copy offline
  e.respondWith(fetch(req).then(r => { if (r.ok) { const c = r.clone(); caches.open(CACHE).then(x => x.put(req, c)); } return r; }).catch(() => caches.match(req, { ignoreSearch: true }).then(r => r || caches.match('./index.html'))));
});

// campsite alerts sent as push notifications (see supabase/push.sql and tools/alerts_check.py)
self.addEventListener('push', e => {
  let d = {}; try { d = e.data ? e.data.json() : {}; } catch (x) { d = { body: e.data ? e.data.text() : '' }; }
  e.waitUntil(self.registration.showNotification(d.title || 'Loops', { body: d.body || '', icon: 'icon-192.png', badge: 'badge-96.png', tag: d.tag || 'loops', renotify: !!d.tag, data: { url: d.url || './#favs' } }));
});
self.addEventListener('notificationclick', e => {
  e.notification.close();
  const scope = self.registration.scope, url = new URL((e.notification.data && e.notification.data.url) || './#favs', scope).href;
  e.waitUntil(clients.matchAll({ type: 'window', includeUncontrolled: true }).then(ws => {
    if (url.startsWith(scope)) for (const w of ws) if (w.url.startsWith(scope) && 'focus' in w) return w.navigate(url).then(x => (x || w).focus(), () => w.focus());
    return clients.openWindow(url);
  }));
});
