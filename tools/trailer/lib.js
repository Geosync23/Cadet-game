// The trailer's stage: opens the game (a test copy with the checks' eval hook added; the game file itself is never
// changed) in a phone-shaped headless browser with a virtual clock, three.js served locally as the checks do.
//   const { open } = require('./lib'); const g = await open({ hash: '#dev' });
//   g.ev(src) evals inside the game; g.step(n, dtMs) runs n frames; g.shot(path); g.close()
// Setup once: mkdir -p /tmp/cadet-work/three && cd /tmp/cadet-work/three && npm pack three@0.128.0 && tar xzf three-0.128.0.tgz
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const WORK = process.env.CADET_WORK || '/tmp/cadet-work';
const GAME = path.resolve(__dirname, '../../starship-cadet.html');
const INIT = `(() => { let vt = 1000; const cbs = []; performance.now = () => vt; Date.now = () => vt;
  window.requestAnimationFrame = cb => { cbs.push(cb); return cbs.length; };
  window.__step = (n, dtMs) => { for (let k = 0; k < n; k++) { vt += dtMs; const q = cbs.splice(0); for (const cb of q) cb(vt); } }; })();`;
// what a trailer frame never shows: Dev mode's card, tag and arrow, toasts and tips
const CLEAN = '#dmSheet,#dmTag,#dmArrow,#dmCard,.dmNote{display:none!important} #devPoint,#actBar{display:none!important} .devmode .hud{outline:none!important;box-shadow:none!important;border:1px solid var(--line)!important;cursor:default!important}';
async function open(o = {}) {
  const THREE = fs.readFileSync(WORK + '/three/package/build/three.min.js', 'utf8');
  const html = fs.readFileSync(o.game || GAME, 'utf8'); const i = html.lastIndexOf('})();');
  const tmp = path.join(WORK, `trailer_${process.pid}.html`);
  fs.writeFileSync(tmp, html.slice(0, i) + 'window.__sc = src => eval(src);\n' + html.slice(i));
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'] });
  const ctx = await b.newContext({ viewport: { width: o.w || 960, height: o.h || 540 }, deviceScaleFactor: o.dsf || 2, hasTouch: true, isMobile: true });
  const page = await ctx.newPage(); const errs = [];
  page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); page.on('pageerror', e => errs.push('pageerror ' + e.message));
  await page.route(/three\.min\.js/, r => r.fulfill({ body: THREE, contentType: 'application/javascript' }));
  if (!o.realClock) await page.addInitScript(INIT);
  await page.goto('file://' + tmp + (o.query || '') + (o.hash === undefined ? '#dev' : o.hash));
  await page.waitForFunction('window.__sc !== undefined', null, { timeout: 90000 });
  if (o.clean !== false) await page.addStyleTag({ content: CLEAN });
  // draw only when asked: run(n) simulates n frames and draws the last; step(n) draws every frame (filming)
  await page.evaluate(s => window.__sc(s), "(() => { const rr = renderer.render.bind(renderer); window.__skip = false; renderer.render = (s, c) => { if (!window.__skip) rr(s, c); }; })()");
  const g = { page, errs, b,
    run: async (n, dt = 1000 / 30) => { if (n > 1) await page.evaluate(([n, dt]) => { window.__skip = true; window.__step(n, dt); window.__skip = false; }, [n - 1, dt]); await page.evaluate(dt => window.__step(1, dt), dt); },
    // contact sheet of the PNGs in a folder (for choosing frames)
    sheet: (dir, cols = 6, rows = 2, w = 180) => require('child_process').execSync(`ffmpeg -loglevel error -y -pattern_type glob -i '${dir}/*.png' -vf "scale=${w}:-1,tile=${cols}x${rows}" ${dir}/sheet.jpg`),
    ev: src => page.evaluate(s => window.__sc(s), src),
    step: (n, dt = 1000 / 30) => page.evaluate(([n, dt]) => window.__step(n, dt), [n, dt]),
    shot: p => page.screenshot({ path: p }),
    sleep: ms => new Promise(r => setTimeout(r, ms)),
    close: async () => { await b.close(); try { fs.unlinkSync(tmp); } catch (e) {} } };
  return g;
}
module.exports = { open, WORK };
