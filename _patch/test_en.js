const fs = require('fs');
const path = require('path');
const { JSDOM } = require('/tmp/domtest/node_modules/jsdom');
const ROOT = '/workspace/icu-app';
const HASH = fs.readFileSync(path.join(ROOT, 'newhash.txt'), 'utf8').trim();
const bundle = fs.readFileSync(path.join(ROOT, `app.${HASH}.js`), 'utf8');
const route = encodeURIComponent(JSON.stringify({ s: 'calcs' }));
const dom = new JSDOM(`<!doctype html><html lang="en" dir="ltr"><head><meta charset="utf-8"></head><body><div id="root"></div></body></html>`, {
  runScripts: 'outside-only', pretendToBeVisual: true,
  url: 'https://dr-ahmed-icu.github.io/icu-app/#r=' + route,
});
const { window } = dom;
window.localStorage.setItem('drug-ref-prefs-v1', JSON.stringify({ lang: 'en' }));
window.matchMedia = () => ({ matches: false, addListener() {}, removeListener() {}, addEventListener() {}, removeEventListener() {} });
window.scrollTo = () => {};
window.fetch = (url) => {
  const clean = String(url).split('?')[0].replace(/^https?:\/\/[^/]+/, '').replace(/^\.\//, '').replace(/^\//, '');
  try { const body = fs.readFileSync(path.join(ROOT, clean), 'utf8');
    return Promise.resolve({ ok: true, status: 200, text: () => Promise.resolve(body), json: () => Promise.resolve(JSON.parse(body)) }); }
  catch (e) { return Promise.resolve({ ok: false, status: 404, text: () => Promise.resolve(''), json: () => Promise.resolve({}) }); }
};
const errs = [];
console.error = (...a) => errs.push(a.join(' ').slice(0, 200));
window.eval(bundle);
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
function setVal(el, v) {
  Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, 'value').set.call(el, v);
  el.dispatchEvent(new window.Event('input', { bubbles: true }));
}
(async () => {
  await sleep(400);
  const rows = [...window.document.querySelectorAll('.sc-row')].map((r) => r.querySelector('.sc-nm').textContent.trim());
  console.log('lang=' + window.document.documentElement.lang + ' dir=' + window.document.documentElement.dir);
  console.log('rows: ' + rows.join(' | '));
  const row = [...window.document.querySelectorAll('.sc-row')].find((r) => r.querySelector('.sc-nm').textContent.includes('MAP'));
  row.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
  await sleep(80);
  const ins = [...window.document.querySelectorAll('.cl-in')];
  setVal(ins[0], '85'); await sleep(40);
  setVal(ins[1], '50'); await sleep(60);
  const band = window.document.querySelector('.sc-band');
  console.log('band: ' + (band ? band.textContent.slice(0, 320) : 'none'));
  const bodyTxt = window.document.body.textContent;
  const leak = [...new Set((bodyTxt.match(/[\u0600-\u06FF][\u0600-\u06FF\s\u060C\u061B\u061F]{2,40}/g) || []))];
  console.log('arabic leaked in en mode: ' + (leak.length ? leak.slice(0, 20).join(' || ') : 'none'));
  console.log('errors: ' + (errs.length ? errs.slice(0, 5).join(' || ') : 'none'));
  process.exit(0);
})();
