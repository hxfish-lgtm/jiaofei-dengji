/* 缴费登记 PWA · 离线缓存 */
const CACHE = 'jiaofei-v4';
const ASSETS = [
  './index.html',
  './manifest.json',
  './jszip.min.js',
  './icon-180.png',
  './icon-192.png',
  './icon-512.png'
];

self.addEventListener('install', (e) => {
  self.skipWaiting();
  e.waitUntil(
    caches.open(CACHE).then(async (c) => {
      for (const u of ASSETS) {
        try {
          const r = await fetch(new Request(u, { cache: 'reload' }));
          // 只缓存真实可用的响应，避免把 404 缓存进去
          if (r && (r.ok || r.type === 'opaque')) await c.put(u, r.clone());
        } catch (err) {}
      }
    })
  );
});

self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches.keys()
      .then((ks) => Promise.all(ks.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.protocol !== 'http:' && url.protocol !== 'https:') return;

  // 页面导航：永远先取网络最新版（绕过 HTTP 缓存），断网再回落缓存
  if (req.mode === 'navigate') {
    e.respondWith(
      fetch(req, { cache: 'no-store' })
        .then((r) => {
          if (r && r.ok) {
            const cp = r.clone();
            caches.open(CACHE).then((c) => c.put('./index.html', cp)).catch(() => {});
          }
          return r;
        })
        .catch(() => caches.match('./index.html').then((m) => m || caches.match(req)))
    );
    return;
  }

  e.respondWith(
    caches.match(req, { ignoreSearch: true }).then((hit) => {
      if (hit && (hit.ok || hit.type === 'opaque')) return hit;
      return fetch(req)
        .then((r) => {
          if (r && (r.ok || r.type === 'opaque')) {
            const cp = r.clone();
            caches.open(CACHE).then((c) => c.put(req, cp)).catch(() => {});
          }
          return r;
        })
        .catch(() => hit);
    })
  );
});
