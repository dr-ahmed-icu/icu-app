const VERSION = '6682b8a77bf3';
const DATA_V = '21706f17cf85';
const CACHE = 'drug-ref-' + VERSION;
/* Drug data lives in its own cache keyed on the DATA version, not the build: a new build
   keeps every label the doctor already downloaded, and only a data change replaces them. */
const DATA_CACHE = 'drug-data-' + DATA_V;
const EU_IMGS = ["./img/a2c-diagram.png","./img/a4c-diagram.png","./img/a4c-real.jpg","./img/body_a2c.svg","./img/body_a4c.svg","./img/body_airway.svg","./img/body_dvt.svg","./img/body_eye.svg","./img/body_fast.svg","./img/body_gastric.svg","./img/body_ij.svg","./img/body_ivc.svg","./img/body_lung_front.svg","./img/body_nerve.svg","./img/body_plax.svg","./img/body_psax.svg","./img/body_renal.svg","./img/body_shock.svg","./img/body_subcostal.svg","./img/body_suprasternal.svg","./img/effusion.jpg","./img/grip-cardiac.jpg","./img/grip-real.jpg","./img/grip_convex.svg","./img/grip_linear.svg","./img/grip_phased.svg","./img/lus-blines.jpg","./img/lus-seashore.jpg","./img/map_echo_ar.svg","./img/map_echo_en.svg","./img/plasx-diagram.jpg","./img/plasx-mmode.jpg","./img/plasx-real.jpg","./img/probe_types.svg","./img/psax-real.jpg","./img/screen_a3c.svg","./img/screen_airway.svg","./img/screen_artefacts.svg","./img/screen_dshape.svg","./img/screen_dvt.svg","./img/screen_effusion.svg","./img/screen_fast.svg","./img/screen_gastric.svg","./img/screen_ivc.svg","./img/screen_lvfn.svg","./img/screen_needle.svg","./img/screen_nerve.svg","./img/screen_onsd.svg","./img/screen_pneumo.svg","./img/screen_probe_beam.svg","./img/screen_probe_marker.svg","./img/screen_renal.svg","./img/screen_subcostal.svg","./img/screen_suprasternal.svg","./img/screen_tamponade.svg","./img/screen_valves.svg","./img/screen_valves_veg.svg","./img/still-a4c.svg","./img/still-plax.svg","./img/still-psax.svg","./img/tapse-mmode.jpg","./img/tte-views.jpg"];
const CVL_IMGS = ['./img/cvl/t1.png','./img/cvl/t2.png','./img/cvl/t3.png','./img/cvl/t4.png','./img/cvl/t5.png','./img/cvl/t6.png','./img/cvl/t7.png'];
const ABX_IMG = ['./img/abx-chart.jpg','./img/aware-poster.jpg'];
const ECG_IMGS = ["./assets/ecg/normal1.webp","./assets/ecg/af1.webp","./assets/ecg/svt1.webp","./assets/ecg/vt1.webp","./assets/ecg/vf2.webp","./assets/ecg/asys_crop.webp","./assets/ecg/avb1b.webp","./assets/ecg/wen2.webp","./assets/ecg/mob2b.webp","./assets/ecg/avb3.webp","./assets/ecg/antlat.webp","./assets/ecg/inf1.webp","./assets/ecg/khigh.webp","./assets/ecg/klow.webp","./assets/ecg/tors.webp","./assets/ecg/wpw1.webp","./assets/ecg/lvh1.webp","./assets/ecg/peri1.webp","./assets/ecg/pe2.webp"];
const ASSETS = [
  './', './index.html', './app.6682b8a77bf3.js?v=6682b8a77bf3', './assets/app.css?v=6682b8a77bf3',
  './assets/preview.js?v=6682b8a77bf3', ...EU_IMGS, ...CVL_IMGS, ...ABX_IMG, ...ECG_IMGS, './manifest.webmanifest', './icons/icon-192.png', './icons/icon-512.png', './icons/icon-maskable-512.png',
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
      /* The echo and ultrasound section is data too: it is stamped with the data version and must
         be there on a phone that has never opened it online. */
      const trUrl = './data/trade-eg.json?v=' + DATA_V;
      const trRes = await fetch(new Request(trUrl, { cache: 'reload' }));
      if (trRes && trRes.ok) await dc.put(trUrl, trRes);
      const unUrl = './data/unsourced.json?v=' + DATA_V;
      const unRes = await fetch(new Request(unUrl, { cache: 'reload' }));
      if (unRes && unRes.ok) await dc.put(unUrl, unRes);
      const ivUrl = './data/iv.json?v=' + DATA_V;
      const ivRes = await fetch(new Request(ivUrl, { cache: 'reload' }));
      if (ivRes && ivRes.ok) await dc.put(ivUrl, ivRes);
      const euUrl = './data/echo-us.json?v=' + DATA_V;
      const euRes = await fetch(new Request(euUrl, { cache: 'reload' }));
      if (euRes && euRes.ok) await dc.put(euUrl, euRes);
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
