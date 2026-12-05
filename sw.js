// Adventskiste – einfacher Offline-Cache. HTML immer zuerst aus dem Netz (damit Updates sofort ankommen).
const CACHE = 'adventskiste-v25';
const SHELL = ['./', 'index.html', 'manifest.webmanifest', 'lib/jsQR.js', 'lib/qrcode.js', 'lib/pdf.min.js', 'lib/pdf.worker.min.js', 'assets/lid.webp', 'assets/body.webp', 'assets/hat.webp', 'assets/bg.webp',
  'assets/sticker/k1.webp', 'assets/sticker/k10.webp', 'assets/sticker/k11.webp', 'assets/sticker/k12.webp', 'assets/sticker/k13.webp', 'assets/sticker/k14.webp', 'assets/sticker/k15.webp', 'assets/sticker/k16.webp', 'assets/sticker/k17.webp', 'assets/sticker/k18.webp', 'assets/sticker/k19.webp', 'assets/sticker/k2.webp', 'assets/sticker/k20.webp', 'assets/sticker/k21.webp', 'assets/sticker/k22.webp', 'assets/sticker/k23.webp', 'assets/sticker/k24.webp', 'assets/sticker/k25.webp', 'assets/sticker/k26.webp', 'assets/sticker/k27.webp', 'assets/sticker/k28.webp', 'assets/sticker/k29.webp', 'assets/sticker/k3.webp', 'assets/sticker/k30.webp', 'assets/sticker/k31.webp', 'assets/sticker/k32.webp', 'assets/sticker/k33.webp', 'assets/sticker/k34.webp', 'assets/sticker/k4.webp', 'assets/sticker/k5.webp', 'assets/sticker/k6.webp', 'assets/sticker/k7.webp', 'assets/sticker/k8.webp', 'assets/sticker/k9.webp', 'assets/sticker/s1.webp', 'assets/sticker/s10.webp', 'assets/sticker/s11.webp', 'assets/sticker/s12.webp', 'assets/sticker/s13.webp', 'assets/sticker/s14.webp', 'assets/sticker/s15.webp', 'assets/sticker/s16.webp', 'assets/sticker/s17.webp', 'assets/sticker/s18.webp', 'assets/sticker/s2.webp', 'assets/sticker/s20.webp', 'assets/sticker/s21.webp', 'assets/sticker/s22.webp', 'assets/sticker/s23.webp', 'assets/sticker/s24.webp', 'assets/sticker/s25.webp', 'assets/sticker/s26.webp', 'assets/sticker/s27.webp', 'assets/sticker/s28.webp', 'assets/sticker/s29.webp', 'assets/sticker/s3a.webp', 'assets/sticker/s3b.webp', 'assets/sticker/s30.webp', 'assets/sticker/s31.webp', 'assets/sticker/s32.webp', 'assets/sticker/s33.webp', 'assets/sticker/s34.webp', 'assets/sticker/s4.webp', 'assets/sticker/s5.webp', 'assets/sticker/s6a.webp', 'assets/sticker/s6b.webp', 'assets/sticker/s7.webp', 'assets/sticker/s8.webp', 'assets/sticker/s9.webp',
  'icons/icon-192.png', 'icons/icon-512.png', 'icons/apple-touch-icon.png', 'icons/favicon-32.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL))); self.skipWaiting(); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k))))); self.clients.claim(); });
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  const isPage = req.mode === 'navigate' || req.url.endsWith('.html');
  const isPdf = req.url.endsWith('.pdf');
  if (isPage) {
    e.respondWith(fetch(req).then(r => { const copy = r.clone(); caches.open(CACHE).then(c => c.put(req, copy)); return r; }).catch(() => caches.match(req).then(r => r || caches.match('index.html'))));
  } else if (isPdf) {
    // Anleitungen: aus dem Netz, bereits geöffnete auch offline verfügbar
    e.respondWith(fetch(req).then(r => { if (r.ok) { const copy = r.clone(); caches.open(CACHE).then(c => c.put(req, copy)); } return r; }).catch(() => caches.match(req)));
  } else {
    e.respondWith(caches.match(req).then(r => r || fetch(req)));
  }
});
