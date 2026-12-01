// The storyboard: lays the plan's words over the chosen stills (the game's own terminal look) and builds
// plans/trailer/storyboard.html, one self-contained page (pictures embedded).
//   node tools/trailer/board.js            stills come from /tmp/cadet-work/stills (tools/trailer/stills.js, title.js)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path'); const { execSync } = require('child_process');
const SRC = process.env.TR_OUT || '/tmp/cadet-work/stills', OUT = path.resolve(__dirname, '../../plans/trailer');
const pick = (scene, re) => { const f = fs.readdirSync(`${SRC}/${scene}`).filter(n => re.test(n)).sort()[0]; if (!f) throw new Error(`no still ${scene} ${re}`); return `${SRC}/${scene}/${f}`; };
// pos: where the words sit ('low' = lower third, 'top' = under the game's place-and-time card); never over a face or a game card
const BEATS = [
  { t: '0 to 6 s', words: 'CSV Wren. Day 1.', shots: [
    { id: '1a-terminal', src: ['title', /^02/], pos: 'low', note: 'The crew terminal wakes: the "tap to wake" line, then the boot lines and STARSHIP CADET type on. In landscape the terminal sits in the top half with the rest empty, so the film starts pushed in on it. The music starts here.' },
    { id: '1b-shuttle', src: ['day1', /^02-arrive/], pos: 'low', note: 'Cut to the shuttle bay. The Tern\'s ramp drops and Zeke walks up to meet you. Slow push-in.' },
    { id: '1c-zeke', src: ['day1', /^04-arrive/], pos: 'low', note: 'Zeke waiting at the foot of the ramp; you step down. The words come up here.' }] },
  { t: '6 to 14 s', words: 'You\'re the new cadet.', shots: [
    { id: '2a-bunk-dark', src: ['day1', /bunk_0559/], pos: 'low', note: 'Bunk 1 at 05:59, everyone asleep. Held for a second.' },
    { id: '2b-bunk-lit', src: ['day1', /bunk_0606\./], pos: 'low', note: '06:06, the same frame: the ship\'s day lights start to come up and Tomas is first out of bed. One take with 2a.' },
    { id: '2c-wardrobe', src: ['day1', /-wardrobe\./], pos: 'low', note: '06:10, full daylight: clean clothes at your wardrobe. A quick cut.' },
    { id: '2d-breakfast', src: ['day1', /^14-brief_1/], pos: 'low', note: 'The mess at breakfast ("Toast or porridge?"). You walk in to the servery: the trailer\'s walking shot.' }] },
  { t: '14 to 26 s', words: 'Learn the ship. One job at a time.', shots: [
    { id: '3a-clock-in', src: ['day1', /^20-work_panel2/], pos: 'top', note: 'The time clock: "Clocked in at 09:02. Have a good shift." A tap, then cut.' },
    { id: '3b-briefing', src: ['brief', /^01-brief_1_wide/], pos: 'top', note: 'Chief Calder\'s Monday briefing in the Works bay, her first line on its card.' },
    { id: '3c-board', src: ['day1', /^22-work_panel\./], pos: 'none', note: 'The job board, your shadow job marked "Take this one". No words over this one. In landscape the board is taller than the screen, so the shot scrolls it a little.' },
    { id: '3d-lathe', src: ['day1', /make_do_b/], pos: 'low', note: 'Making a bracket at the lathe, Zeke beside you talking you through it. Slow push-in.' },
    { id: '3e-repair', src: ['day1', /job_do_b/], pos: 'low', note: 'The repair itself: the light relays in a Deck 4 utility closet, Zeke shadowing.' }] },
  { t: '26 to 38 s', words: 'Sixty people live here. Get to know them.', shots: [
    { id: '4a-dinner', src: ['day1', /^42-dinner_wide/], pos: 'top', note: 'Dinner at the long table, the mess full, Zeke chatting (the speech bubble). Slow drift across the room.' },
    { id: '4b-gift', src: ['thu', /gift_after/], pos: 'top', note: 'A gift: a tin of tea for Commander Vance. "Thank you, Cadet. Most kind. Correctly wrapped, too."' },
    { id: '4c-call', src: ['thu', /^11-call_mum/], pos: 'top', note: 'The call-home booth: Mum on the relay. "Are you eating? Is there food? Proper food, I mean, not just biscuits."' }] },
  { t: '38 to 50 s', words: 'Every week, something worth turning up for.', shots: [
    { id: '5a-last-light', src: ['thu', /^04-lastlight_wide/], pos: 'low', note: 'The Last Light: the crew at the bow windows, Dr. Sato telling the story; the pale blink of the beacon passes over the room.' },
    { id: '5b-line', src: ['sun', /line_card7\./], pos: 'top', note: 'Crossing the Line: the whole crew along the rope, the oath on its card, the sky outside turned amber.' },
    { id: '5c-quiz', src: ['thu', /quiz_q1\./], pos: 'top', note: 'Quiz night: Tomas\'s first question and its four answers.' },
    { id: '5d-swap', src: ['sun', /^01-market/], pos: 'top', note: 'Proposed in place of Winner Stays On (see the changes below): the Sunday swap meet on the promenade.' }] },
  { t: '50 to 56 s', words: 'Nobody\'s saving the galaxy. Somebody\'s fixing the oven.', shots: [
    { id: '6a-hobby', src: ['day1', /^44-hobby/], pos: 'low', note: 'Evening in the junior common room: you with a book on the rug. Still camera.' },
    { id: '6b-evening', src: ['day1', /lights_2159/], pos: 'low', note: 'Bunk 1 at 21:59, you in bed. The closing line comes up.' },
    { id: '6c-lights-out', src: ['day1', /lights_2204/], pos: 'low', note: '22:04, the same frame after lights out (one slow take with 6b, the last lamps going down). It mirrors the 06:00 wake.' }] },
  { t: '56 to 60 s', words: 'Starship Cadet. A cozy life aboard the CSV Wren.', shots: [
    { id: '7-title-card', card: true, note: 'The title card, in the crew terminal\'s own look. The only frame not filmed in the game. The song\'s last bar ends here.' }] },
];
const CSS = `html,body{margin:0;background:#000}#f{position:relative;width:960px;height:540px;overflow:hidden;background:#03141a}
#f img{position:absolute;inset:0;width:960px;height:540px}
.w{position:absolute;left:44px;max-width:700px;padding:13px 16px 14px;border-radius:12px;border:2px solid #4ab1a3;background:rgba(3,20,26,.88);color:#6ff0dc;
  font:600 22px/1.32 ui-monospace,"Cascadia Mono",Menlo,Consolas,monospace;text-shadow:0 0 5px rgba(95,227,208,.45);box-shadow:0 8px 28px rgba(0,0,0,.55),inset 0 0 22px rgba(0,0,0,.5)}
.w::before{content:"> ";color:#4ab1a3}.w.low{bottom:52px}.w.top{top:84px}.w.mid{bottom:150px}.w.right{left:auto;right:44px;bottom:52px;max-width:430px}
.card{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;padding:0 110px;background:radial-gradient(ellipse at 50% 42%,#06222b 0,#03141a 62%,#020c10 100%);font-family:ui-monospace,"Cascadia Mono",Menlo,Consolas,monospace}
.card::after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.16) 0 1px,transparent 1px 3px);pointer-events:none}
.card small{color:#4ab1a3;font-size:15px;letter-spacing:.06em;line-height:1.6}.card h1{margin:18px 0 22px;color:#e8fffb;font-size:60px;line-height:1.06;letter-spacing:.06em;text-shadow:0 0 14px rgba(95,227,208,.55)}
.card p{margin:0;color:#6ff0dc;font-size:21px;line-height:1.4;text-shadow:0 0 5px rgba(95,227,208,.45)}.card p::before{content:"> ";color:#4ab1a3}`;
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
(async () => {
  fs.mkdirSync(OUT + '/stills', { recursive: true });
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 960, height: 540 }, deviceScaleFactor: 2 }); const page = await ctx.newPage();
  for (const B of BEATS) for (const s of B.shots) {
    const img = s.card ? '' : `<img src="file://${pick(...s.src)}">`;
    const inner = s.card ? `<div class="card"><small>CONCORD SURVEY SERVICE<br>CSV WREN · CREW TERMINAL</small><h1>STARSHIP<br>CADET</h1><p>A cozy life aboard the CSV Wren.</p></div>` : (s.pos === 'none' ? '' : `<div class="w ${s.pos}">${esc(B.words)}</div>`);
    fs.writeFileSync('/tmp/cadet-work/board-frame.html', `<!doctype html><meta charset="utf-8"><style>${CSS}</style><div id="f">${img}${inner}</div>`); await page.goto('file:///tmp/cadet-work/board-frame.html'); await page.waitForLoadState('load'); await page.waitForTimeout(120);
    s.file = `${OUT}/stills/${s.id}.jpg`; await page.screenshot({ path: s.file, type: 'jpeg', quality: 90 });
    const small = `/tmp/cadet-work/board-${s.id}.jpg`; execSync(`ffmpeg -loglevel error -y -i ${s.file} -vf scale=960:540 -q:v 5 ${small}`); s.b64 = fs.readFileSync(small).toString('base64');
  }
  await b.close();
  const notes = fs.readFileSync(path.join(__dirname, 'board-notes.html'), 'utf8');
  const beats = BEATS.map((B, i) => `<section class="beat"><header><span class="t">${B.t}</span><h2>Beat ${i + 1}</h2><p class="words">${esc(B.words)}</p></header>
<div class="row">${B.shots.map(s => `<figure><img loading="lazy" alt="${esc(s.id)}" src="data:image/jpeg;base64,${s.b64}"><figcaption><b>${s.id.split('-')[0]}</b> ${esc(s.note)}</figcaption></figure>`).join('')}</div>
<label>Your notes on beat ${i + 1}<textarea data-k="beat${i + 1}" rows="2" placeholder="Keep, change, swap a shot..."></textarea></label></section>`).join('\n');
  const html = fs.readFileSync(path.join(__dirname, 'board-page.html'), 'utf8').replace('<!--BEATS-->', beats).replace('<!--NOTES-->', notes);
  fs.writeFileSync(OUT + '/storyboard.html', html);
  console.log('storyboard', (html.length / 1e6).toFixed(2) + ' MB', BEATS.reduce((n, B) => n + B.shots.length, 0) + ' stills');
})().catch(e => { console.error('FAIL', e); process.exit(1); });
