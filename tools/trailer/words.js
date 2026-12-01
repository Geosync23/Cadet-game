// The cut's overlays: each beat's line as a see-through picture (the crew terminal's look, as on the storyboard),
// and the closing title card.   node tools/trailer/words.js   -> /tmp/cadet-work/film/words/*.png
const { chromium } = require('playwright'); const fs = require('fs'); const out = (process.env.TR_FILM || '/tmp/cadet-work/film') + '/words';
const W = [['b1', 'low', 'CSV Wren. Day 1.'], ['b2', 'low', 'You\'re the new cadet.'], ['b3', 'low', 'Learn the ship. One job at a time.'], ['b4', 'top r', 'Sixty people live here. Get to know them.'],
  ['b5', 'top', 'Every week, something worth turning up for.'], ['b6', 'low', 'Nobody\'s saving the galaxy. Somebody\'s fixing the oven.']];
const CSS = `html,body{margin:0;background:transparent}#f{position:relative;width:960px;height:540px;overflow:hidden}
.w{position:absolute;left:44px;max-width:700px;padding:13px 16px 14px;border-radius:12px;border:2px solid #4ab1a3;background:rgba(3,20,26,.88);color:#6ff0dc;
  font:600 22px/1.32 ui-monospace,"Cascadia Mono",Menlo,Consolas,monospace;text-shadow:0 0 5px rgba(95,227,208,.45);box-shadow:0 8px 28px rgba(0,0,0,.55),inset 0 0 22px rgba(0,0,0,.5)}
.w::before{content:"> ";color:#4ab1a3}.w.low{bottom:52px}.w.top{top:30px}.w.r{left:290px;max-width:640px}
.card{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;padding:0 110px;background:radial-gradient(ellipse at 50% 42%,#06222b 0,#03141a 62%,#020c10 100%);font-family:ui-monospace,"Cascadia Mono",Menlo,Consolas,monospace}
.card::after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.16) 0 1px,transparent 1px 3px)}
.card small{color:#4ab1a3;font-size:15px;letter-spacing:.06em;line-height:1.6}.card h1{margin:18px 0 22px;color:#e8fffb;font-size:64px;line-height:1.06;letter-spacing:.06em;text-shadow:0 0 14px rgba(95,227,208,.55)}
.card p{margin:0;color:#6ff0dc;font-size:22px;line-height:1.4;text-shadow:0 0 5px rgba(95,227,208,.45)}.card p::before{content:"> ";color:#4ab1a3}`;
(async () => { fs.mkdirSync(out, { recursive: true }); const b = await chromium.launch(); const p = await (await b.newContext({ viewport: { width: 960, height: 540 }, deviceScaleFactor: 2 })).newPage();
  const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
  for (const [id, pos, text] of W) { await p.setContent(`<style>${CSS}</style><div id="f"><div class="w ${pos}">${esc(text)}</div></div>`); await p.screenshot({ path: `${out}/${id}.png`, omitBackground: true }); }
  await p.setContent(`<style>${CSS}</style><div id="f"><div class="card"><small>CONCORD SURVEY SERVICE<br>CSV WREN · CREW TERMINAL</small><h1>STARSHIP<br>CADET</h1><p>A cozy life aboard the CSV Wren.</p></div></div>`); await p.screenshot({ path: `${out}/card.png` });
  await b.close(); console.log('words ok'); })();
