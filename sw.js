// Adventskiste – einfacher Offline-Cache. HTML immer zuerst aus dem Netz (damit Updates sofort ankommen).
const CACHE = 'adventskiste-v46';
const SHELL = ['./', 'index.html', 'manifest.webmanifest', 'lib/jsQR.js', 'lib/qrcode.js', 'lib/pdf.min.js', 'lib/pdf.worker.min.js', 'assets/lid.webp', 'assets/body.webp', 'assets/hat.webp', 'assets/bg.webp',
  'lib/three.module.min.js', 'lib/schneemann_modell.js', 'lib/snowman3d.js', 'assets/ton/ton.json', 'assets/ton/voll_1.m4a', 'assets/ton/voll_2.m4a', 'assets/ton/leer_1.m4a', 'assets/ton/leer_2.m4a', 'assets/ton/ungepackt_1.m4a', 'assets/ton/ungepackt_2.m4a', 'assets/ton/tag24_1.m4a', 'assets/ton/tag24_2.m4a', 'assets/ton/tag24_3.m4a', 'assets/ton/tag24_4.m4a',
  'lib/rough.js', 'lib/bp-theme.js', 'lib/html2canvas.min.js', 'themes/themes.json', 'themes/battleplan/theme.css', 'themes/battleplan/papier.webp', 'themes/battleplan/korn.png', 'themes/battleplan/korn_soft.png', 'themes/battleplan/patrick-hand.woff2', 'themes/battleplan/ar-symbol.svg',
  'icons/icon-192.png', 'icons/icon-512.png', 'icons/apple-touch-icon.png', 'icons/favicon-32.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL))); self.skipWaiting(); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k))))); self.clients.claim(); });
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  const isPage = req.mode === 'navigate' || req.url.endsWith('.html');
  const isPdf = req.url.endsWith('.pdf');
  const is3d = req.url.includes('/assets/3d/');
  const isVer = new URL(req.url).searchParams.has('v');
  if (isPage) {
    e.respondWith(fetch(req).then(r => { const copy = r.clone(); caches.open(CACHE).then(c => c.put(req, copy)); return r; }).catch(() => caches.match(req).then(r => r || caches.match('index.html'))));
  } else if (isPdf) {
    // Anleitungen: aus dem Netz, bereits geöffnete auch offline verfügbar
    e.respondWith(fetch(req).then(r => { if (r.ok) { const copy = r.clone(); caches.open(CACHE).then(c => c.put(req, copy)); } return r; }).catch(() => caches.match(req)));
  } else if (isVer) {
    // 3.14.1: Dateien mit Version in der Adresse (Theme) – aus dem Netz, damit sie zur Seite passen; offline die Kopie aus dem Cache
    e.respondWith(fetch(req).then(r => { if (r.ok) { const copy = r.clone(); caches.open(CACHE).then(c => c.put(req, copy)); } return r; }).catch(() => caches.match(req, { ignoreSearch: true })));
  } else if (is3d) {
    // 3D-Bilder (Beutelansicht): beim ersten Ansehen laden, danach offline aus dem Cache
    e.respondWith(caches.match(req).then(r => r || fetch(req).then(n => { if (n.ok) { const copy = n.clone(); caches.open(CACHE).then(c => c.put(req, copy)); } return n; })));
  } else {
    e.respondWith(caches.match(req).then(r => r || fetch(req)));
  }
});
