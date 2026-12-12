const { chromium } = require('playwright'); const fs = require('fs');
const dir = process.argv[2];
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, offline: false });
  const p = await ctx.newPage(); const errs = [], outside = [];
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('pageerror', e => errs.push('pageerror ' + e.message));
  await ctx.route('**/*', r => { const u = new URL(r.request().url());
    if (u.host !== 'appassets.androidplatform.net') { outside.push(u.href); return r.abort(); }
    const f = dir + '/' + (u.pathname.replace(/^\/+/, '') || 'index.html');
    if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: 'Not found' });
    r.fulfill({ body: fs.readFileSync(f), contentType: f.endsWith('.js') ? 'application/javascript' : 'text/html; charset=utf-8' }); });
  await p.addInitScript(() => { window.__saved = []; window.CadetApp = { saveFile: (n, t) => window.__saved.push([n, t.length, t.slice(0, 40)]) }; });
  await p.goto('https://appassets.androidplatform.net/index.html'); await p.waitForTimeout(4000);
  const R = {}; R.three = await p.evaluate('typeof THREE + " r" + (window.THREE && THREE.REVISION)');
  await p.touchscreen.tap(195, 600); await p.waitForTimeout(2000);
  if (await p.isVisible('#tiNew')) { await p.tap('#tiNew').catch(() => {}); await p.waitForTimeout(1500); }
  R.manifest = await p.isVisible('text=Sign and go aboard');
  await p.fill('form input', 'Testa'); await p.tap('text=Sign and go aboard'); await p.waitForTimeout(5000);
  R.hud = await p.isVisible('#clock'); await p.screenshot({ path: 'app-hud.png' });
  R.saved = await p.evaluate("Object.keys(localStorage).filter(k => /cadet|save|slot/i.test(k)).length");
  // open the device's Saves app by its own buttons and press Download my save
  await p.evaluate("(document.getElementById('devBtn') || {}).click && document.getElementById('devBtn').click()"); await p.waitForTimeout(1500);
  await p.screenshot({ path: 'app-dev.png' });
  R.text = (await p.evaluate('document.body.innerText')).replace(/\s+/g, ' ').slice(0, 300);
  R.outside = outside; R.errors = errs; console.log(JSON.stringify(R, null, 1)); await b.close();
})();
