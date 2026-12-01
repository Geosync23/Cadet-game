// Scouting for new shots: plays Zeke's arrival tour and saves a small picture at each new step or room, then looks at
// Deck 4 and Deck 3 in the morning.   node tools/trailer/scout.js tour|morning   -> /tmp/cadet-work/scout/<part>/
const H = require('./drive.js');
const begin = async g => { await g.page.addStyleTag({ content: '*,*::before,*::after{transition:none!important;animation:none!important}' }); await g.run(10); await g.page.fill('form input', 'Robin'); await g.page.tap('text=Sign and go aboard'); };
const P = {
  async tour(g) { await begin(g); await g.hud(false); await g.run(300); let last = '', n = 0;
    for (let i = 0; i < 500; i++) { await g.full();
      const st = JSON.parse(await g.ev("JSON.stringify([SHIP.intro.step, deckDef.num, clockText(), !!DIALOGUE, typeof DEV !== 'undefined' && DEV.open, (a => a ? [Math.round(a.x), Math.round(a.z), a.room || ''] : null)(TRL.crew('torres-zeke')), document.getElementById('room').textContent, DECK_CREW.length, DIALOGUE ? (DIALOGUE.queue[DIALOGUE.i]||{}).text : ''])"));
      const key = st[0] + '|' + st[1] + '|' + st[6]; if (key !== last) { last = key; console.log(i, JSON.stringify(st)); await g.shot(`${g.D}/${String(n++).padStart(2, '0')}-${i}.png`); }
      if (!st[0] || st[0] === 'done') break;
      const lift = await g.ev("(() => { const s = introStepById(SHIP.intro.step), d = s && s.checkpoint && s.checkpoint.deck; if (d && d !== deckDef.num && /lift/i.test(document.getElementById('room').textContent)) { goToDeck(d); return d; } return 0; })()"); if (lift) { console.log('lift to', lift); await g.run(60); continue; }
      if (st[3]) await g.skipTalk();
      else if (st[4]) await g.ev('deviceClose()');
      else if (st[0] === 'stow') await g.ev("(() => { const w = clothesWardrobe(); if (w && w.tile) player.obj.position.copy(cellPos(...w.tile)); wardrobeUse(); })()");
      else if (st[5]) await g.ev("TRL.near('torres-zeke')");
      else await g.ev('TRL.use()');
      await g.run(90); } },
  async morning(g) { await begin(g); await g.run(200);
    for (const [deck, room, t] of JSON.parse(process.env.TR_SPOTS || '[[4,"=",400],[4,"=",420],[4,"=",440],[4,"+",430],[5,"=",510]]')) { await g.to(t); console.log(deck, room, await g.ev(`String(TRL.go(${deck}, '${room}'))`)); await g.run(200); await g.snap(`d${deck}-${room}-${t}`); await g.zoom(0.9); await g.run(1); await g.snap(`d${deck}-${room}-${t}-wide`); await g.zoom(1.15); } },
};
(async () => { const name = process.argv[2]; process.env.TR_OUT = '/tmp/cadet-work/scout'; const g = await H.start(name, { dsf: 1 }); try { await P[name](g); } catch (e) { console.log('ERR', String(e && e.stack || e).slice(0, 600)); } console.log('errs', g.errs.slice(0, 3)); await g.close(); })();
