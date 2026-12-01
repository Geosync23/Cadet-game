// The storyboard's stills: each scene plays the game to a real moment and saves candidate frames (1080 x 1920).
//   node tools/trailer/stills.js day1|thu|sun|cabin      -> /tmp/cadet-work/stills/<scene>/NN-label.png and sheet.jpg
const H = require('./drive.js'); const DAY = n => (n - 1) * 1440; const Z = +(process.env.TR_ZOOM || 1.15), ZW = 0.9, ZC = 1.62;   // the usual view, wide, close
const follow = async (g, o) => {   // follow the game's own arrow: go to it, tap it, press the panel's main button; snap as told
  let last = '';
  for (let i = 0; i < (o.max || 40); i++) { await g.full(); const inf = JSON.parse(await g.info());
    if (o.stop && await o.stop(inf)) break;
    if (inf[3]) { if (inf[3] !== last && o.dlg) await g.snap(o.tag + '-says'); last = inf[3]; await g.skipTalk(); await g.run(10); continue; }
    const b = (await g.btns()).join('|'); if (b) { if (o.panel) await g.snap(o.tag + '-panel'); if (!(await g.click('^clock in|take it|turn it in|^change'))) await g.click('close|×|back'); await g.run(40); if (o.panel2) await g.snap(o.tag + '-panel2'); await g.click('^close|×'); await g.run(10); continue; }
    let u = 'busy'; if (!inf[5]) { u = await g.ev('TRL.use()'); if (u === 'deck') { await g.run(30); u = await g.ev('TRL.use()'); } }
    await g.run(o.wait || 170); const now = JSON.parse(await g.info()); const key = JSON.stringify([now[4] && now[4][0], now[5]]);
    if (key !== last) { last = key; if (o.each) await o.each(now, u); } }
};
const SCENES = {
  async day1(g) {
    await g.run(10); await g.page.fill('form input', 'Robin'); await g.page.tap('text=Sign and go aboard'); await g.run(110);
    for (const n of [40, 40, 40, 50, 60]) { await g.run(n); await g.snap('arrive'); }
    await g.to(340); await g.ev("deviceShow('home'); deviceClose()"); await g.ev("devmodeWake(); actStart('sleep', playerBed())"); await g.run(90);
    await g.until(359); await g.snap('bunk-0559'); await g.until(361); await g.run(20); await g.snap('bunk-0601'); await g.until(363); await g.snap('bunk-0603'); await g.until(366); await g.snap('bunk-0606'); await g.zoom(ZC); await g.snap('bunk-0606-close'); await g.zoom(Z);
    await g.ev('ACT && actEnd(true)'); await g.run(60); await g.snap('up');
    await follow(g, { tag: 'wardrobe', max: 5, panel: true, panel2: true, each: async () => g.snap('wardrobe') });
    await g.to(7 * 60 + 25); await g.ev("TRL.go(3, 'M')"); await g.run(90);
    await follow(g, { tag: 'breakfast', max: 5, wait: 200, each: async (n) => g.snap('breakfast-' + (n[5] || 'x')) });
    await g.run(120); await g.snap('breakfast-eat');
    await g.to(8 * 60 + 52); await g.ev("TRL.near('calder')"); await g.run(120); await g.snap('brief-1'); await g.ev('TRL.talk(1)'); await g.run(20); await g.snap('brief-2'); await g.zoom(ZW); await g.snap('brief-2-wide'); await g.zoom(Z); await g.skipTalk(); await g.run(20); await g.ev("deviceShow('home'); deviceClose()");
    await follow(g, { tag: 'work', max: 40, panel: true, panel2: true, dlg: false, stop: inf => inf[0] > 'Day 1, Monday 10:20',
      each: async (n) => { await g.snap('work-' + (n[5] || 'go')); if (/make|job/.test(n[5] || '')) { await g.run(90); await g.snap('work-' + n[5] + '-b'); await g.zoom(ZC); await g.snap('work-' + n[5] + '-close'); await g.zoom(Z); } } });
    await g.to(17 * 60 + 3); await g.ev("TRL.go(5, 'w')"); await g.run(120);
    await follow(g, { tag: 'beam', max: 6, each: async (n) => g.snap('beam-' + (n[5] || 'x')) });
    await g.ev('ACT && actEnd(true)'); await g.to(18 * 60 + 8); await g.ev("TRL.go(3, 'M')"); await g.run(60);
    await follow(g, { tag: 'dinner', max: 3, wait: 200, each: async () => {} });
    for (let i = 0; i < 4; i++) { await g.run(170); await g.snap('dinner'); } await g.zoom(ZW); await g.snap('dinner-wide'); await g.zoom(Z);
    await g.ev('ACT && actEnd(true)'); await g.to(20 * 60 + 20); await g.ev("TRL.go(4, 'j')"); await g.run(120); await g.ev("hobbyStart(hobbyHere()[0])"); await g.run(200); await g.snap('hobby'); await g.run(200); await g.snap('hobby'); await g.zoom(ZC); await g.snap('hobby-close'); await g.zoom(Z);
    await g.ev('ACT && actEnd(true)'); await g.to(21 * 60 + 56); await g.ev("devmodeWake(); actStart('sleep', playerBed())"); await g.run(90);
    await g.until(21 * 60 + 59); await g.snap('lights-2159'); await g.until(22 * 60 + 1); await g.snap('lights-2201'); await g.until(22 * 60 + 4); await g.snap('lights-2204'); await g.until(22 * 60 + 12); await g.snap('lights-2212');
  },
  async thu(g) {
    await g.sign(); await g.run(200); await g.to(DAY(4) + 13 * 60 + 57); await g.ev("deviceShow('home'); deviceClose()"); await g.ev("TRL.go(3, 'L')"); await g.run(200);
    for (let i = 0; i < 4; i++) { await g.run(220); await g.snap('lastlight'); } await g.zoom(ZW); await g.snap('lastlight-wide'); await g.zoom(Z);
    await g.to(DAY(4) + 17 * 60 + 40); console.log('gift', await g.ev("(() => { const k = Object.keys(SOC_GIFTS); const a = DECK_CREW.filter(x => x.p && x.p.id)[0]; return JSON.stringify([k.slice(0, 8), giftAdd(k[0]), SHIP.player.carry, a && a.p.id]); })()"));
    const who = await g.ev("(() => { const a = DECK_CREW.filter(x => x.p && x.p.id && Math.hypot(x.x - player.obj.position.x, x.z - player.obj.position.z) < 9)[0]; return a ? a.p.id : null; })()");
    if (who) { await g.ev(`TRL.near('${who}')`); await g.run(20); await g.tap(who); await g.run(150); console.log('chat BTN', (await g.btns()).join('|').slice(0, 200)); await g.snap('chat'); if (await g.click('gift|give')) { await g.run(60); console.log('gift BTN', (await g.btns()).join('|').slice(0, 200)); await g.snap('gift'); await g.click('give|yes|^ok'); await g.run(60); await g.snap('gift-after'); } await g.ev('typeof chatClose === "function" && chatClose()'); await g.skipTalk(); }
    await g.to(DAY(4) + 18 * 60 + 20); await g.ev("TRL.go(3, 'B')"); await g.run(60); await g.ev('homeBooth()'); await g.run(30); await g.ev('TRL.talk(1)'); await g.run(20); await g.snap('call-who');
    await g.click('call mum'); await g.run(40); for (let i = 0; i < 4; i++) { await g.snap('call-mum'); await g.ev('TRL.talk(1)'); await g.run(30); } await g.skipTalk();
    await g.to(DAY(4) + 20 * 60 + 3); await g.ev("TRL.go(3, 'L')"); await g.run(120); await g.ev("TRL.near('tomas')"); await g.run(20); await g.tap('tomas'); await g.run(150); await g.snap('quiz-open'); await g.ev('TRL.talk(1)'); await g.run(60); await g.snap('quiz-q1'); await g.zoom(ZW); await g.snap('quiz-q1-wide'); await g.zoom(Z);
    await g.page.evaluate(() => { const b = [...document.querySelectorAll('.devdlg button')].filter(b => b.offsetParent && b.textContent.trim() !== '×')[0]; if (b) b.click(); }); await g.run(120); await g.snap('quiz-q2'); await g.skipTalk();
    await g.ev('ACT && actEnd(true)'); await g.to(DAY(5) + 19 * 60 + 52); await g.ev("TRL.go(4, 'n')"); await g.run(250); await g.snap('jam'); await g.run(250); await g.snap('jam');
  },
  async sun(g) {
    await g.sign(); await g.run(200); await g.to(DAY(7) + 10 * 60 + 40); await g.ev("deviceShow('home'); deviceClose()"); await g.ev("TRL.go(3, '=')"); await g.run(200); await g.snap('market'); await g.run(250); await g.snap('market');
    await g.to(DAY(7) + 11 * 60 + 40); await g.ev("TRL.go(7, 'T')"); await g.run(200); const who = await g.ev("(g => g && g.crew)(goalNow())"); if (who) { await g.ev(`TRL.near('${who}')`); await g.run(10); await g.tap(who); await g.run(200); console.log('wso BTN', (await g.btns()).join('|').slice(0, 100), await g.info()); await g.click('watch|join|sit|yes'); }
    for (let i = 0; i < 4; i++) { await g.run(330); await g.snap('wso'); } await g.zoom(ZW); await g.snap('wso-wide'); await g.zoom(Z);
    await g.ev('ACT && actEnd(true)'); await g.to(DAY(7) + 14 * 60 + 24); await g.ev("TRL.go(3, 'L')"); await g.run(300); await g.snap('line-gather');
    for (let i = 0; i < 80 && !(await g.ev('!!DIALOGUE')); i++) await g.run(30);
    for (let i = 1; i <= 9; i++) { if ([1, 5, 7, 8, 9].includes(i)) await g.snap('line-card' + i); if (i === 7) { await g.hud(false); await g.zoom(ZW); await g.snap('line-card7-wide'); await g.zoom(Z); await g.hud(true); } await g.ev('TRL.talk(1)'); await g.run(25); }
  },
  async brief(g) {
    await g.sign(); await g.run(200); await g.to(8 * 60 + 52); await g.ev("TRL.go(5, 'w')"); await g.run(30); await g.ev("TRL.near('calder')"); await g.run(120);
    await g.snap('brief-1'); await g.zoom(ZW); await g.snap('brief-1-wide'); await g.zoom(Z); await g.ev('TRL.talk(1)'); await g.run(20); await g.snap('brief-2'); await g.rot(1); await g.snap('brief-2-rot');
  },
  async disc(g) {
    await g.sign(); await g.run(200); await g.to(DAY(7) + 11 * 60 + 40); await g.ev("deviceShow('home'); deviceClose()"); await g.ev("TRL.go(7, 'T')"); await g.run(200);
    const who = await g.ev("(g => g && g.crew)(goalNow())"); if (who) { await g.ev(`TRL.near('${who}')`); await g.run(10); await g.tap(who); await g.run(200); }
    for (let i = 0; i < 12 && !(await g.btns()).join('|').match(/play the next/i); i++) { await g.skipTalk(); await g.run(200); }
    console.log('BTN', (await g.btns()).join('|').slice(0, 120)); await g.click('play the next'); 
    for (let i = 0; i < 6; i++) { await g.run(150); await g.snap('disc'); console.log((await g.btns()).join('|').slice(0, 100)); }
  },
  async cabin(g) {
    await g.sign(); await g.run(60); console.log('set', await g.ev("devmodeRun('Set career', () => devmodeSetCareerTo(12))")); await g.run(60); await g.ev("deviceShow('home'); deviceClose()");
    await g.to(DAY(12) + 20 * 60 + 30); await g.ev('devmodeWake()'); await g.run(90); await g.zoom(ZC);
    for (let r = 0; r < 4; r++) { await g.snap('cabin-rot' + r); await g.walls('down'); await g.run(20); await g.snap('cabin-rot' + r + '-down'); await g.walls('auto'); await g.rot(1); }
    console.log('hob', await g.ev("(() => { const h = hobbyHere(); return JSON.stringify([h, h && h[0] && hobbyStart('read'), ACT && ACT.kind]); })()")); await g.run(220); await g.snap('cabin-read'); await g.rot(1); await g.snap('cabin-read-rot1'); await g.rot(2); await g.snap('cabin-read-rot3'); await g.rot(1);
    await g.ev('ACT && actEnd(true)'); await g.to(DAY(12) + 21 * 60 + 56); await g.ev("actStart('sleep', playerBed())"); await g.run(120);
    for (const r of [0, 1, 3]) { await g.rot(r === 0 ? 0 : r === 1 ? 1 : 2); await g.snap('cabin-bed-rot' + r); } await g.rot(1);
    await g.until(DAY(12) + 22 * 60 + 4); for (const r of [0, 1, 3]) { await g.rot(r === 0 ? 0 : r === 1 ? 1 : 2); await g.snap('cabin-night-rot' + r); }
  },
};
(async () => { const name = process.argv[2]; const g = await H.start(name, { dsf: +(process.env.DSF || 2) }); try { await SCENES[name](g); } catch (e) { console.log('SCENE ERROR', String(e && e.stack || e).slice(0, 600)); } await g.done(8); })();
