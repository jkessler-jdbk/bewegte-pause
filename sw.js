/* Pausenzeit JDBK · Service Worker
   VERSION bei jeder neuen Seitenversion erhöhen (auch in version.txt).
   Dann erkennen Touchpanels und Handys das Update und zeigen „Jetzt aktualisieren“. */
const VERSION = 'v10';
const CACHE = 'pausenzeit-jdbk-' + VERSION;
const ASSETS = ['./', './index.html', './manifest.webmanifest',
  './icons/icon-192.png', './icons/icon-512.png', './icons/icon-maskable-512.png',
  './icons/apple-touch-icon.png', './icons/favicon-32.png'];

self.addEventListener('install', ev => {
  ev.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS.map(u => new Request(u, { cache: 'reload' })))));
});
self.addEventListener('activate', ev => {
  ev.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k.startsWith('pausenzeit-jdbk-') && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('message', ev => { if (ev.data === 'SKIP_WAITING') self.skipWaiting(); });
self.addEventListener('fetch', ev => {
  const req = ev.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== self.location.origin) return;
  if (req.mode === 'navigate') {
    ev.respondWith(caches.open(CACHE).then(c => c.match('./index.html'))
      .then(hit => hit || fetch(req)).catch(() => caches.match('./index.html')));
    return;
  }
  ev.respondWith(caches.match(req, { ignoreSearch: true }).then(hit => hit || fetch(req)));
});
