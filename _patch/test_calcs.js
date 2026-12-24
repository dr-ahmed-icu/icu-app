const fs = require('fs');
const path = require('path');
const { JSDOM } = require('/tmp/domtest/node_modules/jsdom');

const ROOT = '/workspace/icu-app';
const HASH = fs.readFileSync(path.join(ROOT, 'newhash.txt'), 'utf8').trim();
const bundleFile = `app.${HASH}.js`;
const bundle = fs.readFileSync(path.join(ROOT, bundleFile), 'utf8');

const route = encodeURIComponent(JSON.stringify({ s: 'calcs' }));
const html = `<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"></head><body><div id="root"></div></body></html>`;

const dom = new JSDOM(html, {
  runScripts: 'outside-only',
  pretendToBeVisual: true,
  url: 'https://dr-ahmed-icu.github.io/icu-app/#r=' + route,
});
const { window } = dom;

window.matchMedia = window.matchMedia || function () {
  return { matches: false, addListener() {}, removeListener() {}, addEventListener() {}, removeEventListener() {} };
};
window.scrollTo = function () {};
window.requestAnimationFrame = (cb) => setTimeout(cb, 0);
Object.defineProperty(window.navigator, 'clipboard', { value: { writeText: async () => {} }, configurable: true });
window.fetch = function (url) {
  const clean = String(url).split('?')[0].replace(/^https?:\/\/[^/]+/, '').replace(/^\.\//, '').replace(/^\//, '');
  const p = path.join(ROOT, clean.replace(/^icu-app\//, ''));
  try {
    const body = fs.readFileSync(p, 'utf8');
    return Promise.resolve({ ok: true, status: 200, text: () => Promise.resolve(body), json: () => Promise.resolve(JSON.parse(body)) });
  } catch (e) {
    return Promise.resolve({ ok: false, status: 404, text: () => Promise.resolve(''), json: () => Promise.resolve({}) });
  }
};

const errors = [];
window.addEventListener('error', (e) => errors.push('window error: ' + e.message));
const origError = console.error;
console.error = (...a) => { errors.push('console.error: ' + a.join(' ').slice(0, 300)); };

window.eval(bundle);

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

function setVal(el, v) {
  const setter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, 'value').set;
  setter.call(el, v);
  el.dispatchEvent(new window.Event('input', { bubbles: true }));
}

function click(el) {
  el.dispatchEvent(new window.MouseEvent('click', { bubbles: true, cancelable: true, view: window }));
}

function rows() {
  return [...window.document.querySelectorAll('.sc-row')];
}

(async () => {
  await sleep(400);
  const txt = () => window.document.body.textContent || '';
  const report = [];
  report.push('boot text has الحاسبات: ' + /الحاسبات/.test(txt()));
  const names = rows().map((r) => r.querySelector('.sc-nm').textContent.trim());
  report.push('rows (' + names.length + '): ' + names.join(' | '));

  const cases = [
    { pick: 'MAP', inputs: ['110', '70'], expect: '83', label: 'MAP 110/70' },
    { pick: 'eGFR', inputs: ['1.0', '60'], expect: null, label: 'eGFR scr1 age60 male' },
    { pick: 'FENa', inputs: ['20', '100', '140', '1.5'], expect: '0.21', label: 'FENa' },
    { pick: 'ROX', inputs: ['94', '60', '28'], expect: '5.60', label: 'ROX' },
    { pick: 'عجز الماء', inputs: ['155', '70'], expect: '6.4', label: 'free water deficit' },
    { pick: 'تغيّر الصوديوم', inputs: ['120', '70'], expect: null, label: 'Na change' },
    { pick: 'أسمولية', inputs: ['140', '100', '14', '290'], expect: '300', label: 'osmolality' },
    { pick: 'الكالسيوم المصحح', inputs: ['8.0', '2.5'], expect: '9.2', label: 'corrected Ca' },
    { pick: 'الصوديوم المصحح', inputs: ['130', '400'], expect: '134.8', label: 'corrected Na' },
    { pick: 'تصفية الكرياتينين من تجميعة', inputs: ['100', '1800', '1.2', '24'], expect: '104', label: '24h CrCl' },
  ];

  for (const c of cases) {
    const row = rows().find((r) => (r.querySelector('.sc-nm') || {}).textContent && r.querySelector('.sc-nm').textContent.includes(c.pick));
    if (!row) { report.push(c.label + ': ROW NOT FOUND'); continue; }
    click(row);
    await sleep(60);
    const ins = [...window.document.querySelectorAll('.cl-in')];
    for (let i = 0; i < c.inputs.length; i++) {
      if (!ins[i]) { report.push(c.label + ': missing input ' + i); break; }
      setVal(ins[i], c.inputs[i]);
      await sleep(30);
    }
    const num = window.document.querySelector('.sc-band-num');
    const name = window.document.querySelector('.sc-band-name');
    const band = window.document.querySelector('.sc-band');
    const got = num ? num.textContent : '(none)';
    const ok = c.expect === null ? !!num : got === c.expect;
    report.push(`${c.label}: got ${got} [${name ? name.textContent : '-'}] tone=${band ? band.className.replace('sc-band ', '') : '-'} ${ok ? 'OK' : 'MISMATCH expected ' + c.expect}`);
    if (band) {
      const extra = [...window.document.querySelectorAll('.cl-x')].map((x) => x.textContent);
      if (extra.length) report.push('   extra: ' + extra.join(' ; '));
    }
    // back to the list
    const back = window.document.querySelector('.sc-back');
    if (back) { click(back); await sleep(60); }
  }

  // search box filter
  const q = window.document.querySelector('.sc-q');
  if (q) { setVal(q, 'eGFR'); await sleep(60); report.push('search eGFR rows: ' + rows().map((r) => r.querySelector('.sc-nm').textContent.trim()).join(' | ')); setVal(q, ''); }

  console.error = origError;
  console.log(report.join('\n'));
  console.log('ERRORS: ' + (errors.length ? errors.slice(0, 8).join('\n') : 'none'));
  process.exit(0);
})();
