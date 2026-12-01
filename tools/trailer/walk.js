// Feasibility test (b): smooth footage without a graphics chip. The game's clock is stepped by hand, one frame of
// 1/30 s at a time, and each frame is saved as a picture; ffmpeg then joins them. Nothing depends on how fast this
// machine draws, so motion is even by construction; this script also measures it.
//   node tools/trailer/walk.js [seconds=3] [out=/tmp/cadet-work/walk]
const H = require('./drive.js'); const { execSync } = require('child_process'); const fs = require('fs');
const secs = +(process.argv[2] || 3), out = process.argv[3] || '/tmp/cadet-work/walk';
(async () => { process.env.TR_OUT = out; const g = await H.start('frames', { dsf: 2 });
  await g.page.addStyleTag({ content: '*,*::before,*::after{transition:none!important;animation:none!important}' });   // page fades run on real time: off while filming
  await g.sign(); await g.run(200); await g.zoom(g.z); await g.to(7 * 60 + 25); await g.ev("deviceShow('home'); deviceClose()");
  await g.ev("TRL.go(3, '=')"); await g.run(90);          // the promenade on Deck 3 at breakfast time
  // walk to the servery the game's own way: the open tile beside it, through playerGo (what a tap on the floor does)
  console.log('walk to', await g.ev("(() => { const it = ITEMS.find(i => i.hit && /^Servery/.test(i.t)); if (!it) return 'no servery'; const P = new THREE.Vector3(); it.hit.getWorldPosition(P); const c = nearestOpen(P.x, P.z, player); return JSON.stringify([it.t, c, playerGo(c)]); })()"));
  await g.run(20);                                          // already moving when the shot starts
  const pos = [], t0 = Date.now(), N = Math.round(secs * 30);
  for (let i = 0; i < N; i++) { await g.step(1, 1000 / 30); await g.shot(`${g.D}/f${String(i).padStart(4, '0')}.png`); pos.push(JSON.parse(await g.ev('JSON.stringify([player.obj.position.x, player.obj.position.z, target.x, target.z])'))); }
  const ms = Date.now() - t0; await g.close();
  const d = pos.slice(1).map((p, i) => Math.hypot(p[0] - pos[i][0], p[1] - pos[i][1])), c = pos.slice(1).map((p, i) => Math.hypot(p[2] - pos[i][2], p[3] - pos[i][3]));
  const st = a => { const m = a.reduce((x, y) => x + y, 0) / a.length; return { mean: +m.toFixed(4), min: +Math.min(...a).toFixed(4), max: +Math.max(...a).toFixed(4), sd: +Math.sqrt(a.reduce((x, y) => x + (y - m) ** 2, 0) / a.length).toFixed(4) }; };
  const e0 = Date.now(); execSync(`ffmpeg -loglevel error -y -framerate 30 -i ${g.D}/f%04d.png -c:v libx264 -pix_fmt yuv420p -crf 17 -preset slow -movflags +faststart ${out}/walk-test.mp4`);
  console.log(JSON.stringify({ frames: N, captureSec: +(ms / 1000).toFixed(1), perSecondOfFootage: +(ms / 1000 / secs).toFixed(1), encodeSec: +((Date.now() - e0) / 1000).toFixed(1), playerStepPerFrame_m: st(d), cameraStepPerFrame_m: st(c), mp4Bytes: fs.statSync(out + '/walk-test.mp4').size }));
})().catch(e => { console.error('FAIL', e); process.exit(1); });
