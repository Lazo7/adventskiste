// Adventskiste – einfacher Offline-Cache. HTML immer zuerst aus dem Netz (damit Updates sofort ankommen).
const CACHE = 'adventskiste-v53';
// 3.16: Dateien von Themes und 3D-Modellen liegen in einem eigenen Speicher, den die App nach den Listen füllt; er überlebt App-Updates
const INHALT = 'ak-inhalt';
const SHELL = ['./', 'index.html', 'manifest.webmanifest', 'lib/jsQR.js', 'lib/qrcode.js', 'lib/pdf.min.js', 'lib/pdf.worker.min.js', 'assets/lid.webp', 'assets/body.webp', 'assets/hat.webp', 'assets/bg.webp',
  'lib/three.module.min.js', 'lib/rough.js', 'lib/html2canvas.min.js', 'lib/gifenc.esm.js', 'lib/giflese.js', 'lib/ruhig.js', 'lib/ansicht3d.js',
  'icons/icon-192.png', 'icons/icon-512.png', 'icons/apple-touch-icon.png', 'icons/favicon-32.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL))); self.skipWaiting(); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE && k !== INHALT).map(k => caches.delete(k))))); self.clients.claim(); });
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  const u = new URL(req.url);
  // Listen immer aus dem Netz; offline gilt die Fassung, die die App selbst gespeichert hat (sonst käme eine veraltete zurück)
  if (/\/(themes\/themes|modelle\/modelle)\.json$/.test(u.pathname)) return;
  if (/\/(themes|modelle)\//.test(u.pathname)) {
    if (u.searchParams.has('neu')) return; // die App holt gerade eine neue Fassung: direkt aus dem Netz
    const key = u.origin + u.pathname;
    e.respondWith(caches.open(INHALT).then(c => c.match(key).then(r => r || fetch(req).then(n => { if (n.status === 200) c.put(key, n.clone()); return n; }))));
    return;
  }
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
