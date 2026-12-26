const VERSION = 'e65258d4df94';
const DATA_V = '3d099a34c700';
const CACHE = 'drug-ref-' + VERSION;
/* Drug data lives in its own cache keyed on the DATA version, not the build: a new build
   keeps every label the doctor already downloaded, and only a data change replaces them. */
const DATA_CACHE = 'drug-data-' + DATA_V;
const ASSETS = [
  './', './index.html', './app.e65258d4df94.js?v=e65258d4df94', './assets/app.css?v=e65258d4df94',
  './assets/preview.js?v=e65258d4df94', './manifest.webmanifest', './icons/icon-192.png', './icons/icon-512.png', './icons/icon-maskable-512.png',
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
    try {
      const dc = await caches.open(DATA_CACHE);
      const req = new Request('./data/index.json?v=' + DATA_V, { cache: 'reload' });
      const res = await fetch(req);
      if (res && res.ok) await dc.put('./data/index.json?v=' + DATA_V, res);
    } catch {}
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter((k) => k !== CACHE && k !== DATA_CACHE).map((k) => caches.delete(k)));
    await self.clients.claim();
    // The page that was open when the new worker took over is still running the old bundle. It has to
    // know, so it can reload itself instead of showing yesterday's screen with today's cache behind it.
    const pages = await self.clients.matchAll({ type: 'window' });
    pages.forEach((page) => page.postMessage({ type: 'sw-activated', version: VERSION }));
  })());
});

self.addEventListener('fetch', (event) => {
  const request = event.request;
  const url = new URL(request.url);
  if (url.origin !== location.origin) return;

  // version.json is the one file that must always come from the network: caching it would let the app
  // compare itself against a copy of itself and conclude it is current.
  if (url.pathname.endsWith('/version.json')) return;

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
      const cache = await caches.open(DATA_CACHE);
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
    // Exact match only: every asset URL is stamped with the build id, so a loose match could hand back
    // an older stamped file from the same cache.
    const hit = await caches.match(request);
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
