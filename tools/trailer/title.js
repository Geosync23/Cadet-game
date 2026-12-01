// The title terminal's stills (the real title screen, no Dev link): asleep ("tap to wake") and woken (the menu).
//   node tools/trailer/title.js [outdir]
const { open } = require('./lib'); const out = process.argv[2] || '/tmp/cadet-work/stills/title';
(async () => { require('fs').mkdirSync(out, { recursive: true });
  const g = await open({ hash: '#title', realClock: true, clean: false });
  await g.sleep(2500); await g.shot(out + '/00-asleep.png');
  await g.page.touchscreen.tap(480, 300); await g.sleep(400); await g.shot(out + '/01-waking.png'); await g.sleep(2500); await g.shot(out + '/02-woken.png');
  console.log(await g.page.evaluate(() => document.getElementById('title').innerText.replace(/\n+/g, ' | ').slice(0, 300)), g.errs.slice(0, 2)); await g.close(); })();
