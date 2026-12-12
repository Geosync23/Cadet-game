const { chromium } = require('playwright'); const fs = require('fs'); const dir = process.argv[2];
(async () => { const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); const p = await ctx.newPage();
  await ctx.route('**/*', r => { const u = new URL(r.request().url()); if (u.host !== 'appassets.androidplatform.net') return r.abort(); const f = dir + '/' + (u.pathname.replace(/^\/+/, '') || 'index.html'); r.fulfill({ body: fs.readFileSync(f), contentType: f.endsWith('.js') ? 'application/javascript' : 'text/html; charset=utf-8' }); });
  await p.addInitScript(() => { window.__saved = []; window.CadetApp = { saveFile: (n, t) => window.__saved.push([n, t]) }; });
  await p.goto('https://appassets.androidplatform.net/index.html'); await p.waitForTimeout(3000);
  await p.evaluate(() => { const url = URL.createObjectURL(new Blob(['{"hello":"wren"}'], { type: 'application/json' })), a = document.createElement('a'); a.href = url; a.download = 'starship-cadet-day1-0800.json'; document.body.appendChild(a); a.click(); a.remove(); });
  await p.waitForTimeout(800); console.log(JSON.stringify(await p.evaluate('window.__saved'))); await b.close(); })();
