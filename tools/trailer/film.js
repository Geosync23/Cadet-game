// The full cut's footage: each part plays the game to its shots and saves them frame by frame (1920 x 1080 JPEGs,
// one per 1/30 s of game time, the clock stepped by hand so motion is even whatever the machine's speed).
//   node tools/trailer/film.js arrive|work|evening|thu|sun     -> /tmp/cadet-work/film/<shot>/f0000.jpg ...
// cut.sh joins them. Shot lengths here are the cut list's (bars of the title song: 109.09 frames each).
const H = require('./drive.js'); const fs = require('fs'); const DAY = n => (n - 1) * 1440;
const OUT = process.env.TR_FILM || '/tmp/cadet-work/film';
const cap = async (g, name, n, o = {}) => {   // o.z [from, to] zoom, o.lapse k (k game frames per film frame), o.at { frame: fn }
  const ONLY = process.env.TR_ONLY ? process.env.TR_ONLY.split(',') : null, dry = ONLY && !ONLY.includes(name);   // TR_ONLY=lathe,repair: the other shots are played through, not filmed
  const dir = `${OUT}/${name}`; if (!dry) fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true }); await g.hide('Tap your device');
  const t0 = Date.now(), c0 = await g.ev('clockText()');
  if (o.off) await g.ev(`(() => { const W = innerWidth, H = innerHeight; camera.setViewOffset(W, H, ${o.off[0]} * W, ${o.off[1]} * H, W, H); camera.updateProjectionMatrix(); })(); 0`);   // o.off [x, y]: the framing shifted by this share of the screen (keeps a neighbouring room out of shot)
  for (let i = 0; i < n; i++) {
    if (o.at && o.at[i]) await o.at[i]();
    if (o.z) await g.ev(`camera.zoom = ${(o.z[0] + (o.z[1] - o.z[0]) * i / (n - 1)).toFixed(5)}; camera.updateProjectionMatrix(); 0`);
    if (o.lapse > 1) await g.page.evaluate(([k, dt]) => { window.__skip = true; window.__step(k, dt); window.__skip = false; }, [o.lapse - 1, 1000 / 30]);
    if (dry) { await g.page.evaluate(dt => { window.__skip = true; window.__step(1, dt); window.__skip = false; }, 1000 / 30); continue; }
    await g.step(1); await g.page.screenshot({ path: `${dir}/f${String(i).padStart(4, '0')}.jpg`, type: 'jpeg', quality: 95 });
  }
  console.log(`SHOT ${name}: ${n} frames, ${c0} to ${await g.ev('clockText()')}, ${((Date.now() - t0) / 1000).toFixed(0)} s`);
};
const begin = async g => { await g.page.addStyleTag({ content: '*,*::before,*::after{transition:none!important;animation:none!important}' }); await g.run(10); await g.page.fill('form input', 'Robin'); await g.page.tap('text=Sign and go aboard'); };
const panel = async (g, re) => { for (let i = 0; i < 25; i++) { if ((await g.btns()).join('|').match(re)) return true; await g.run(20); } console.log('PANEL NOT FOUND', String(re)); return false; };
const goalIs = async (g, re) => { const inf = JSON.parse(await g.info()); return !!(inf[4] && re.test(inf[4][0])) && !inf[5]; };
const until = async (g, re) => {   // play on (the game's own arrow, no filming) until the arrow names the wanted step
  for (let i = 0; i < 60; i++) { await g.full(); await g.skipTalk(); if ((await g.btns()).length) { await g.click('close|×'); await g.run(10); }
    if (await goalIs(g, re)) return true; const inf = JSON.parse(await g.info()); if (!inf[5]) { let u = await g.ev('TRL.use()'); if (u === 'deck') { await g.run(30); await g.ev('TRL.use()'); } } await g.run(120); }
  console.log('GOAL NOT REACHED', String(re)); return false; };
const use = async g => { let u = await g.ev('TRL.use()'); if (u === 'deck') { await g.run(30); u = await g.ev('TRL.use()'); } return u; };
const PARTS = {
  async arrive(g) {
    await begin(g); await g.hud(false); await g.run(204);
    await cap(g, 'shuttle', 89, { z: [1.12, 1.24] });
    await g.hud(true); await g.to(340); await g.ev("devmodeWake(); actStart('sleep', playerBed())"); await g.run(90); await g.until(358.3);
    await cap(g, 'bunk', 109, { z: [1.15, 1.22], lapse: 4 });
    await g.ev('ACT && actEnd(true)'); await g.to(7 * 60 + 25); await g.ev("TRL.go(3, '=')"); await g.run(90); await g.zoom(1.15);
    console.log('walk', await g.ev("(() => { const it = ITEMS.find(i => i.hit && /^Servery/.test(i.t)); const P = new THREE.Vector3(); it.hit.getWorldPosition(P); const c = nearestOpen(P.x, P.z, player); return JSON.stringify([c, playerGo(c)]); })()")); await g.run(20);
    await cap(g, 'walk', 109, {});
  },
  async tour(g) {   // the arrival evening: stay with Zeke on his tour until Deck 3, then film walking behind him
    await begin(g); await g.hud(false); await g.run(300); let last = '', seen3 = 0;
    for (let i = 0; i < 500; i++) { await g.full();
      const st = JSON.parse(await g.ev("JSON.stringify([SHIP.intro.step, deckDef.num, clockText(), !!DIALOGUE, typeof DEV !== 'undefined' && DEV.open, (a => a ? [Math.round(a.x), Math.round(a.z)] : null)(TRL.crew('torres-zeke')), document.getElementById('room').textContent])"));
      const key = st[0] + '|' + st[1] + '|' + st[6]; if (key !== last) { last = key; console.log(i, JSON.stringify(st)); }
      if (st[1] === 3 && st[5] && /Promenade|Lift plaza|Mess/.test(st[6]) && ++seen3 >= 2) break;
      const lift = await g.ev("(() => { const s = introStepById(SHIP.intro.step), d = s && s.checkpoint && s.checkpoint.deck; if (d && d !== deckDef.num && /lift/i.test(document.getElementById('room').textContent)) { goToDeck(d); return d; } return 0; })()"); if (lift) { console.log('lift to', lift); await g.run(60); continue; }
      if (st[3]) await g.skipTalk();
      else if (st[4]) await g.ev('deviceClose()');
      else if (st[0] === 'stow') await g.ev("(() => { const w = clothesWardrobe(); if (w && w.tile) player.obj.position.copy(cellPos(...w.tile)); wardrobeUse(); })()");
      else if (st[5]) await g.ev("TRL.near('torres-zeke')");
      else await g.ev('TRL.use()');
      await g.run(90); }
    const walk = () => g.ev("(() => { const a = TRL.crew('torres-zeke'); if (!a) return; const c = nearestOpen(a.x, a.z, player); if (c) playerGo(c); })()");
    await g.zoom(1.0); await walk(); await g.run(15); const at = {}; for (let f = 0; f < 150; f += 12) at[f] = walk;
    await cap(g, 'tour', 150, { z: [1.0, 1.06], at });
  },
  async plaza(g) {   // cut 3's arrival shot: the same tour, but filmed as the lift lets you out onto Deck 3's lift plaza behind Zeke (not the mess)
    await begin(g); await g.hud(false); await g.run(300);
    for (let i = 0; i < 500; i++) { await g.full();
      const st = JSON.parse(await g.ev("JSON.stringify([SHIP.intro.step, deckDef.num, !!DIALOGUE, typeof DEV !== 'undefined' && DEV.open, !!TRL.crew('torres-zeke')])"));
      if (st[1] === 3) break;
      const lift = await g.ev("(() => { const s = introStepById(SHIP.intro.step), d = s && s.checkpoint && s.checkpoint.deck; if (d && d !== deckDef.num && /lift/i.test(document.getElementById('room').textContent)) { goToDeck(d); return d; } return 0; })()"); if (lift) { console.log('lift to', lift); if (lift === 3) break; await g.run(60); continue; }
      if (st[2]) await g.skipTalk();
      else if (st[3]) await g.ev('deviceClose()');
      else if (st[0] === 'stow') await g.ev("(() => { const w = clothesWardrobe(); if (w && w.tile) player.obj.position.copy(cellPos(...w.tile)); wardrobeUse(); })()");
      else if (st[4]) await g.ev("TRL.near('torres-zeke')");
      else await g.ev('TRL.use()');
      await g.run(90); }
    const walk = () => g.ev("(() => { const a = TRL.crew('torres-zeke'); if (!a) return; const c = nearestOpen(a.x, a.z, player); if (c) playerGo(c); })()");
    await g.zoom(+(process.env.TR_PLAZA_Z || 1.1)); await g.run(+(process.env.TR_PLAZA_PRE || 20)); await walk(); const at = {}; for (let f = 0; f < 160; f += 12) at[f] = walk;
    await cap(g, 'plaza', +(process.env.TR_PLAZA_N || 120), { z: [+(process.env.TR_PLAZA_Z || 1.1), +(process.env.TR_PLAZA_Z || 1.1) + 0.06], at, off: (process.env.TR_PLAZA_OFF || '-0.2,0').split(',').map(Number) });
  },
  async wash(g) {   // cut 3's morning shot: the Deck 4 washroom before breakfast; you walk in from the corridor to the basins (the game's own tap, walk and wash)
    await begin(g); await g.run(200); await g.to(+(process.env.TR_WASH_T || 6 * 60 + 33)); await g.ev("TRL.go(4, 'p')"); await g.run(30);
    const c = (process.env.TR_WASH_FROM || '6,4'); await g.ev(`player.obj.position.copy(cellPos(${c})); target.copy(player.obj.position).setY(.7); lastRoom = null; 0`); await g.run(60); await g.zoom(1.15);
    console.log('wash', await g.ev("(() => { const P = new THREE.Vector3(); let best = null, bd = 1e9; for (const i of ITEMS) { if (!i.hit || !/^Basins/.test(i.t)) continue; i.hit.getWorldPosition(P); const d = Math.hypot(P.x - player.obj.position.x, P.z - player.obj.position.z); if (d < bd) { bd = d; best = [i, P.clone()]; } } return best ? best[0].t + ':' + !!playerTap(best[0], best[1].clone(), best[1].clone()) + ' ' + bd.toFixed(1) : 'none'; })()"));
    await g.run(+(process.env.TR_WASH_PRE || 14));
    await cap(g, 'wash', +(process.env.TR_WASH_N || 130), { z: [1.4, 1.5], off: (process.env.TR_WASH_OFF || '0.12,-0.08').split(',').map(Number) }); console.log(await g.info());
  },
  async work(g) {
    await begin(g); await g.run(200); await g.to(8 * 60 + 52); await g.ev("TRL.go(5, 'w')"); await g.run(30); await g.ev("TRL.near('calder')"); await g.run(120);
    await cap(g, 'brief', 91, { z: [0.9, 0.97], at: { 52: () => g.ev('TRL.talk(1)') } });
    await g.skipTalk(); await g.run(20); await g.ev("deviceShow('home'); deviceClose()"); await g.zoom(1.15); await g.run(60);
    await use(g); await panel(g, /clock in/i);
    await cap(g, 'clock', 73, { at: { 26: () => g.click('^clock in') } });
    await g.click('×'); await g.run(60); await g.skipTalk(); await use(g); await panel(g, /take it/i);
    await cap(g, 'board', 54, { at: { 34: () => g.click('take it') } });
    await g.click('close'); await g.run(20);
    await until(g, /lathe/i); await use(g); await cap(g, 'lathe', 109, { z: [1.15, 1.3] });
    await g.zoom(1.15); await until(g, /repair/i); await use(g); await cap(g, 'repair', 109, { z: [1.15, 1.28] });
  },
  async evening(g) {
    await begin(g); await g.run(200); await g.to(18 * 60 + 8); await g.ev("TRL.go(3, 'M')"); await g.run(60);
    for (let i = 0; i < 6 && !/eat/.test(JSON.parse(await g.info())[5] || ''); i++) { await g.skipTalk(); await use(g); await g.run(200); }
    await g.run(330); await cap(g, 'dinner', 109, { z: [0.9, 0.98] });
    await g.ev('ACT && actEnd(true)'); await g.to(20 * 60 + 20); await g.ev("TRL.go(4, 'j')"); await g.run(120); await g.ev('hobbyStart(hobbyHere()[0])'); await g.run(200);
    await cap(g, 'hobby', 87, { z: [1.15, 1.25] });
    await g.ev('ACT && actEnd(true)'); await g.to(21 * 60 + 54); await g.ev("devmodeWake(); actStart('sleep', playerBed())"); await g.run(90); await g.until(21 * 60 + 56.5);
    await cap(g, 'lights', 131, { z: [1.15, 1.1], lapse: 4 });
  },
  async thu(g) {
    await begin(g); await g.run(200); await g.hud(false); await g.to(DAY(4) + 14 * 60 + 12); await g.ev("TRL.go(3, 'L')"); await g.run(260);
    await cap(g, 'lastlight', 110, { z: [0.9, 0.97] });
    await g.zoom(1.15); await g.to(DAY(4) + 17 * 60 + 40); console.log('gift', await g.ev("(() => { const k = Object.keys(SOC_GIFTS); return JSON.stringify([giftAdd(k[0]), SHIP.player.carry]); })()"));
    const who = await g.ev("(() => { const a = DECK_CREW.filter(x => x.p && x.p.id && Math.hypot(x.x - player.obj.position.x, x.z - player.obj.position.z) < 9)[0]; return a ? a.p.id : null; })()"); console.log('gift to', who);
    await g.ev(`TRL.near('${who}')`); await g.run(20); await g.tap(who); await g.run(150); await panel(g, /give/i);
    await cap(g, 'gift', 109, { at: { 30: () => g.click('gift|give') } });
    await g.ev('typeof chatClose === "function" && chatClose()'); await g.skipTalk(); await g.to(DAY(4) + 18 * 60 + 20); await g.ev("TRL.go(3, 'B')"); await g.run(60); await g.ev('homeBooth()'); await g.run(30); await g.ev('TRL.talk(1)'); await g.run(20);
    await cap(g, 'call', 109, { z: [1.15, 1.22], at: { 22: () => g.click('call mum'), 62: async () => { await g.ev('TRL.talk(2)'); console.log('call card', await g.ev('DIALOGUE && (DIALOGUE.queue[DIALOGUE.i] || {}).text')); } } });
    await g.skipTalk(); await g.to(DAY(4) + 20 * 60 + 3); await g.ev("TRL.go(3, 'L')"); await g.run(120); await g.ev("TRL.near('tomas')"); await g.run(20); await g.tap('tomas'); await g.run(150); await g.ev('TRL.talk(1)'); await g.run(60);
    await cap(g, 'quiz', 54, { z: [0.9, 0.93] });
  },
  async sun(g) {
    await begin(g); await g.run(200); await g.hud(false); await g.to(DAY(7) + 10 * 60 + 40); await g.ev("TRL.go(3, '=')"); await g.run(430);
    await cap(g, 'swap', 55, { z: [1.15, 1.18] });
    await g.to(DAY(7) + 14 * 60 + 24); await g.ev("TRL.go(3, 'L')"); await g.run(300);
    for (let i = 0; i < 80 && !(await g.ev('!!DIALOGUE')); i++) await g.run(30);
    await g.ev('TRL.talk(6)'); await g.run(25); console.log('line card', await g.ev('(DIALOGUE.queue[DIALOGUE.i] || {}).text'));
    await cap(g, 'line', 109, { z: [1.05, 0.95], at: { 64: () => g.ev('TRL.talk(1)') } });
  },
};
(async () => { const name = process.argv[2]; process.env.TR_OUT = '/tmp/cadet-work/film-tmp'; const g = await H.start(name, { dsf: 2 });
  try { await PARTS[name](g); } catch (e) { console.log('PART ERROR', String(e && e.stack || e).slice(0, 700)); } console.log('errs', g.errs.slice(0, 3)); await g.close(); })();
