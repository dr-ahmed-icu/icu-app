const VERSION = '6f111bd58546';
const DATA_V = 'd88ade8abf84';
const CACHE = 'drug-ref-' + VERSION;
const ASSETS = [
  './', './index.html', './assets/app.js?v=6f111bd58546', './assets/app.css?v=6f111bd58546',
  './manifest.webmanifest', './icons/icon-192.png', './icons/icon-512.png', './icons/icon-maskable-512.png',
  // the drug manifest is small and stamped, so it is precached under the exact URL the app asks for
  './data/index.json?v=' + DATA_V
];

self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE);
    await Promise.all(ASSETS.map(async (url) => {
      const target = url.includes('?') ? url : url + '?v=' + VERSION;
      const request = new Request(target, { cache: 'reload' });
      const response = await fetch(request);
      if (response && response.ok) await cache.put(url, response);
    }));
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)));
    await self.clients.claim();
  })());
});

self.addEventListener('fetch', (event) => {
  const request = event.request;
  const url = new URL(request.url);
  if (url.origin !== location.origin) return;

  if (request.mode === 'navigate') {
    event.respondWith((async () => {
      try {
        const fresh = await fetch(new Request(request.url, { cache: 'no-store' }));
        const cache = await caches.open(CACHE);
        cache.put('./index.html', fresh.clone()).catch(() => {});
        return fresh;
      } catch {
        const cached = await caches.match('./index.html');
        return cached || Response.error();
      }
    })());
    return;
  }

  // Label files are stamped with the data version and must never be served from an older entry:
  // the match is exact, and the fetch bypasses the HTTP cache that GitHub Pages sets to ten minutes.
  if (url.pathname.indexOf('/data/') !== -1) {
    event.respondWith((async () => {
      const cache = await caches.open(CACHE);
      const hit = await cache.match(request);
      if (hit) return hit;
      try {
        const response = await fetch(new Request(request.url, { cache: 'reload' }));
        if (response && response.ok) cache.put(request, response.clone()).catch(() => {});
        return response;
      } catch {
        return Response.error();
      }
    })());
    return;
  }

  event.respondWith((async () => {
    const hit = await caches.match(request, { ignoreSearch: true });
    if (hit) return hit;
    try {
      const response = await fetch(request);
      const cache = await caches.open(CACHE);
      cache.put(request, response.clone()).catch(() => {});
      return response;
    } catch {
      return Response.error();
    }
  })());
});
