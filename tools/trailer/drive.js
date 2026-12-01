// The trailer's driver: helpers on top of lib.js to reach a moment the way a player does (the game's own arrow, real taps,
// the game's own skip), and to take clean frames. Used by stills.js and walk.js.
const { open } = require('./lib.js'); const { execSync } = require('child_process');
exports.start = async (name, o = {}) => { const g = await open({ hash: '#dev', dsf: +(process.env.DSF || 1), ...o }); const D = (process.env.TR_OUT || '/tmp/cadet-work/stills') + '/' + name; execSync('rm -rf ' + D + '; mkdir -p ' + D);
  await g.ev(`window.TRL = {
    info: () => JSON.stringify([clockText(), deckDef.num, document.getElementById('room').textContent, DIALOGUE ? (DIALOGUE.queue[DIALOGUE.i]||{}).text : null, (G => G ? [G.label, G.deck, G.room, G.crew, G.place, String(G.item || '')] : null)(goalNow()), ACT ? ACT.kind + ':' + ACT.phase : null, DECK_CREW.length, SHIP.intro && SHIP.intro.step]),
    go: (deck, room) => devmodeMove(deck, () => ixGoalWorld({ room }), r => r === room),
    goG: () => { const G = goalNow(); if (!G || !G.deck) return null; return devmodeMove(G.deck, () => ixGoalWorld(G)); },
    crew: id => DECK_CREW.find(x => x.p && x.p.id === id),
    near: id => { const a = TRL.crew(id); if (!a) return null; const n = nearestOpen(a.x, a.z, player); if (n) { player.obj.position.copy(cellPos(...n)); target.copy(player.obj.position).setY(.7); } return n; },
    scr: (x, y, z) => { const v = new THREE.Vector3(x, y, z).project(camera); return [(v.x + 1) / 2 * innerWidth, (1 - v.y) / 2 * innerHeight]; },
    crewScr: id => { const a = TRL.crew(id); return a ? TRL.scr(a.x, 1.0, a.z) : null; },
    itemScr: re => { const it = (typeof TAPPABLE !== 'undefined' ? TAPPABLE : []).concat(typeof ITEMS !== 'undefined' ? ITEMS : []).find(i => i && i.hit && re.test(i.t || '')); if (!it) return null; const p = new THREE.Vector3(); it.hit.getWorldPosition(p); return TRL.scr(p.x, p.y, p.z).concat([it.t]); },
    use: () => { const g = goalNow(); if (!g || !g.deck) return 'no goal'; if (g.deck !== deckDef.num) { goToDeck(g.deck); return 'deck'; } const w = ixGoalWorld(g); if (!w) return 'no world';
      if (g.crew) { const n = nearestOpen(w.x, w.z, player); if (n) player.obj.position.copy(cellPos(...n)); return 'crew'; }
      devmodeMove(g.deck, () => w); const P = new THREE.Vector3(), pos = i => { i.hit.getWorldPosition(P); return P.clone(); };
      let it = g.item ? ITEMS.find(i => g.item instanceof RegExp ? g.item.test(i.t) : i.t === g.item) : null;
      if (!it) { let bd = 2.2; for (const i of ITEMS) { if (!i.hit || i.lift) continue; const q = pos(i), d = Math.hypot(q.x - w.x, q.z - w.z); if (d < bd) { bd = d; it = i; } } }
      if (!it) return 'no item'; const q = pos(it); return it.t + ':' + !!playerTap(it, q.clone(), q.clone()); },
    goalScr: () => { const G = goalNow(); if (!G) return null; const w = ixGoalWorld(G); return w ? TRL.scr(w.x, w.y === undefined ? 1.0 : w.y, w.z) : null; },
    talk: n => { for (let k = 0; k < (n || 1); k++) if (DIALOGUE) { const l = DIALOGUE.queue[DIALOGUE.i]; if (l && l.choice) dialogueChoose(1); else dialogueNext(); } },
  }; 0`);
  await g.page.addStyleTag({ content: '.controls,#toast,.toast,#needStrip,#needFx,#devHu,.devhu,#devBtn,#devMail,#trkBtn,#seatBtn,#handBtns,#putDown,.ixpin,.ixlab,.nf,.devtip,#hobbyBtn,#repairBtn,#liftBtn,#ixGoal{display:none!important} body.nohud .hud{display:none!important}' });
  g.full = () => g.ev("NEED_KEYS.forEach(k => SHIP.player.needs[k] = 100)");
  g.walls = m => g.ev(`(() => { for (let i = 0; i < 3 && wallsMode !== '${m}'; i++) wallsBtn.onclick(); return wallsMode; })()`);
  g.z = +(process.env.TR_ZOOM || 1.15); g.zoom = z => { g.z = z; return g.ev(`camera.zoom = ${z}; camera.updateProjectionMatrix(); 0`); };
  g.to = async (abs) => { await g.ev(`skipTo(${abs})`); await g.run(3); await g.full(); };
  g.tap = async (what) => { const p = JSON.parse(await g.ev(typeof what === 'string' ? `JSON.stringify(TRL.crewScr('${what}'))` : `JSON.stringify(TRL.itemScr(${what}))`)); if (!p) { console.log('tap: not found', String(what)); return false; } await g.page.touchscreen.tap(p[0], p[1]); await g.run(4); return p; };
  g.hide = (txt) => g.page.evaluate(t => { for (const e of document.querySelectorAll('body *')) if (e.children.length === 0 && e.textContent.trim() === t) (e.closest('div,button') || e).style.display = 'none'; }, txt);
  g.tapGoal = async () => { const p = JSON.parse(await g.ev('JSON.stringify(TRL.goalScr())')); if (!p) return false; await g.page.touchscreen.tap(p[0], p[1]); await g.run(4); return p; };
  g.btns = () => g.page.evaluate(() => [...document.querySelectorAll('button')].filter(b => b.offsetParent && !b.closest('.controls') && b.getBoundingClientRect().width > 0 && getComputedStyle(b).display !== 'none').map(b => b.textContent.trim().slice(0, 28)));
  g.click = re => g.page.evaluate(src => { const r = new RegExp(src, 'i'); const b = [...document.querySelectorAll('button')].find(b => b.offsetParent && r.test(b.textContent)); if (b) b.click(); return !!b; }, re);
  let k = 0; g.D = D; g.info = () => g.ev('TRL.info()');
  g.snap = async (label) => { await g.hide('Tap your device'); if (Math.abs(await g.ev('camera.zoom') - g.z) > 0.01) await g.zoom(g.z); await g.run(1); await g.sleep(150); const p = `${D}/${String(k++).padStart(2, '0')}${label ? '-' + String(label).replace(/[^a-z0-9]+/gi, '_').slice(0, 30) : ''}.png`; await g.shot(p); console.log(k - 1, label || '', (await g.info()).slice(0, 240)); };
  g.sign = async () => { await g.run(10); await g.page.fill('form input', 'Robin'); await g.page.tap('text=Sign and go aboard'); await g.run(30); };
  g.clock = async () => { const t = await g.ev('shipNow()'); return t; };
  g.until = async (abs, chunk = 15) => { for (let i = 0; i < 4000 && await g.ev('shipNow()') < abs; i++) await g.run(chunk); };   // real frames up to a ship minute (lights, crowds settle)
  g.skipTalk = () => g.ev("for (let i = 0; i < 60 && DIALOGUE; i++) TRL.talk(1)");
  g.rot = async n => { await g.ev(`azT += ${n} * Math.PI / 2`); await g.run(60); };
  g.hud = on => g.page.evaluate(on => document.body.classList.toggle('nohud', !on), on);
  g.done = async (cols, rows) => { console.log('errs', g.errs.slice(0, 3)); g.sheet(D, cols, rows || Math.ceil(k / cols), 216); await g.close(); };
  return g; };
