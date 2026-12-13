# Starship Cadet: device check (keep in the repo, next to player_check.py)
# Checks section 19 (the device engineer): the device's two layers, the apps and the skin.
#   every app registered with deviceApp opens, draws something, and leaves no errors (DEV.errors, the page's errors)
#   the home screen shows the time and a tile for every app, with badges (unread mail on the Mail tile and the button)
#   tapping a tile opens the app; Back goes home; Close and the button close it; deviceOn('open' / 'close') fire once each
#   deviceDo runs an app's action (Mail: reading marks it read); deviceNotify badges an app until it's opened
#   heads-ups (0.35.29, were the calendar reminders): traditions, appointments, meals; a queue, busy, Go there, tap, off;
#   Don't and Remind me; Jobs only tracks
#   Maps (0.35.3): every deck draws; picking a room and Go there sets the goal arrow (setGoal)
#   Play on a message from home (0.35.27); the Needs page's icons, colours and short effect lines (0.35.28)
#   Memos (0.35.4): the form, pin to Home, Remember this on Mail, saved; tips once each with a switch; the phone's
#   camera framing while the sheet is open (deviceFrame), none on wide screens
#   a need's bar pulses while section 15's needPulse says it just rose (0.35.19)
#   the Schedule lists only what really happens (0.35.18): every ship item and tradition for a week has people there
#   deviceChoose (0.35.23): a question with buttons for section 13's New game; Not now and the × give -1; refused while
#   a meeting is up, cancelled by a meeting drawn over it (0.35.25)
#   Pillar 4 pages (0.35.22): the season, reputation in the Record, keepsakes in the Wallet, Left the Dugnad in the Roster
#   the arrival (0.35.21): locked until handed over, the first switch-on, Settling in with Go there and the end button
#   days off (0.35.17): section 14's playerShiftOn shows Day off in Schedule, the strip and the Calendar
#   never opens by itself (0.35.15): a ship day of reminders, tips, notices, an address, a dialogue, an invitation
#   and a drag up from the bottom edge leave it shut; only the Device button opens it
#   0.35.14: the Maps plan kept between ship minutes, unknown appointment fields kept
#   the phone review (0.35.12): tap the ship to close (a drag doesn't), the bezel's grip and swipe, no rebuild when unchanged
#   Quiet off shift and the #seek chip's look (0.35.11)
#   Calendar days and group meetings (0.35.10): See the day, Make an appointment that day, pick the place on Maps,
#   two or more people (a seat each, kept and cancelled together)
#   the Roster (0.35.16): everyone by department, where they are, quarters for sleepers, Go there; Maps has no people
#   Ship news (0.35.8): section 20's shipNews feed in the Ship app
#   Appointments (0.35.6): ask someone for tomorrow at a meeting place; an answer, booked or offered; saved
#   the meeting panel (deviceDialogue(view, onTap)) and the Captain's address (deviceAddress) draw and report taps
#   the shim: device.addSection(id, title, render) still draws, and never replaces a native app
#   the look (0.35.1): nothing under 15px, buttons 44px high, no blur or backdrop filter, the screen's text 7:1
#   New game in Settings (2026-10-22): no New game on the HUD; Settings asks on its page; Keep playing changes nothing;
#   the question goes with the page; Start over (saving on) starts Day 0 at the arrival (INTRO_START, 17:15) on Deck 5
#   patch 0.92.3 (FX4): the work meter shows with the device open, never over it; Name on the beam's heads-up 25 minutes
#   before; the Schedule tracker's name; no "Mind out" bump line
#   phone and wide sizes: the panel fits on screen; opening it adds nothing to the 3D scene, draw calls stay under 450
# Setup and environment as for cadet_test.py.
# Run:  python3 device_check.py BUILD.html
import sys, json
exec(open(__file__.replace('device_check.py', 'cadet_test.py')).read().split("a, shots = run(")[0])
from playwright.sync_api import sync_playwright

ok = True
def check(cond, msg):
    global ok
    if not cond: ok = False; print('FAIL', msg)
    return cond

SIZES = [('phone', 390, 844), ('wide', 1280, 800)]
# the look rules: nothing under 15px, every button 44px high, no blur or backdrop filter, text 7:1 on the screen
LOOK = r"""(() => {
  const dev = document.getElementById('device'), lum = c => { const v = c.match(/[\d.]+/g).slice(0, 3).map(x => +x / 255).map(x => x <= .04045 ? x / 12.92 : ((x + .055) / 1.055) ** 2.4); return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]; };
  const small = [], tiny = [], blur = [];
  for (const e of dev.querySelectorAll('*')) {
    const cs = getComputedStyle(e); if (e.offsetParent === null) continue;
    if (e.childNodes.length && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) && parseFloat(cs.fontSize) < 15) small.push(e.tagName + ':' + e.textContent.slice(0, 20));
    if (e.tagName === 'BUTTON' && e.getBoundingClientRect().height < 44) tiny.push(e.textContent.slice(0, 20));
    if ((cs.backdropFilter && cs.backdropFilter !== 'none') || (cs.webkitBackdropFilter && cs.webkitBackdropFilter !== 'none') || (cs.filter && cs.filter !== 'none')) blur.push(e.tagName);
  }
  const st = getComputedStyle(dev), ink = lum(st.getPropertyValue('--crt-ink').trim().replace(/^#(..)(..)(..)$/, (m, r, g, b) => `rgb(${parseInt(r, 16)},${parseInt(g, 16)},${parseInt(b, 16)})`)),
    bgc = getComputedStyle(dev.querySelector('.crt')).backgroundColor, bg = lum(bgc);
  return { small: small.slice(0, 4), tiny: tiny.slice(0, 4), blur: blur.slice(0, 4), contrast: Math.round((Math.max(ink, bg) + .05) / (Math.min(ink, bg) + .05) * 10) / 10 };
})()"""

# New game in Settings (2026-10-22, from the HUD's "+"): no "+" on the HUD; Settings > New game asks on the page;
# Keep playing changes nothing; leaving Settings forgets the question; Start over (real saving, no ?nosave) starts a
# fresh game on Day 0 at the arrival (INTRO_START) by the shuttle
NEWQ = "(() => { const b = [...document.querySelectorAll('#devBody button')].map(x => x.textContent); const t = document.getElementById('devBody').textContent; return { b, ask: t.includes('Start a new game? Your current game will be lost.') }; })()"
def newgame(pw, path):
    print('new game in Settings:')
    g = Game(pw, path, 390, 844); g.step(3)
    hud = g.ev("[!!document.getElementById('newgame'), [...document.querySelectorAll('.controls button, #hud button, button')].filter(b => b.offsetWidth && !b.closest('#device') && /new game|^\\+$/i.test(b.textContent.trim() + ' ' + (b.getAttribute('aria-label') || ''))).length]")
    check(hud == [False, 0], f'new game: no New game button left on the HUD: {hud}')
    st = "JSON.stringify([SHIP.time.day, Math.floor(SHIP.time.min / 60), deckDef.num, Object.keys(SHIP.flags).length, player.here()])"
    g.ev("deviceShow('settings')"); g.step(2); s0 = g.ev(st)
    q = g.ev(NEWQ); check('New game' in q['b'] and not q['ask'], f'new game: Settings has a New game button and isn\'t asking yet: {q}')
    g.page.get_by_role('button', name='New game', exact=True).click(); g.step(2); q = g.ev(NEWQ)
    check(q['ask'] and 'Start over' in q['b'] and 'Keep playing' in q['b'] and 'New game' not in q['b'], f'new game: it asks on the page with Start over and Keep playing: {q}')
    g.page.get_by_role('button', name='Keep playing', exact=True).click(); g.step(2); q = g.ev(NEWQ)
    check(not q['ask'] and 'New game' in q['b'] and g.ev(st) == s0 and g.ev("DEV.open && DEV.app") == 'settings', f'new game: Keep playing changes nothing: {q} {s0} -> {g.ev(st)}')
    g.ev("deviceDo({ app: 'settings', do: 'newgame' }); deviceShow('home'); deviceShow('settings')"); g.step(2)
    check(not g.ev(NEWQ)['ask'], 'new game: the question should not outlive the Settings page')
    g.ev("deviceDo({ app: 'settings', do: 'newgame' }); deviceClose(); deviceShow('settings')"); g.step(2)
    check(not g.ev(NEWQ)['ask'], 'new game: the question should not outlive closing the device')
    g.close()
    # Start over with real saving: a game moved on (a flag, an hour later), then Settings > New game > Start over
    g = Game(pw, path, 390, 844)
    g.page.goto(g.page.url.replace('?nosave&debug', '?debug')); g.page.wait_for_function('window.__sc !== undefined || window.__err', timeout=60000); g.step(5)
    g.ev("SHIP.flags.__probe = 1; introFlagSet('intro.device'); SHIP.time.min += 60")   # (the device is locked on the arrival evening until it's handed over)
    g.ev("deviceShow('settings'); deviceShow('settings'); deviceDo({ app: 'settings', do: 'newgame' })"); g.step(2)
    g.ev("[...document.querySelectorAll('#devBody button')].find(b => b.textContent === 'Start over').click()"); g.step(5)   # (the arrival's own panels may sit over the sheet)
    s1 = g.ev("({ day: SHIP.time.day, min: SHIP.time.min, deck: deckDef.num, probe: !!SHIP.flags.__probe, open: DEV.open, intro: typeof introOn === 'function' ? introOn() : null })")
    arr = g.ev('INTRO_START.min')   # (DS1: the arrival moved to 17:15; the check reads it)
    check(s1['day'] == 0 and s1['min'] == arr and s1['deck'] == 5 and not s1['probe'] and not s1['open'], f'new game: Start over should start a fresh game on Day 0 at the arrival time ({arr}) on Deck 5, the device shut: {s1}')
    check(not [e for e in g.errors if 'favicon' not in e], f'new game: page errors: {g.errors[:4]}')
    g.ev('localStorage.clear()'); g.close()

def run(path):
    with sync_playwright() as pw:
        for name, w, h in SIZES:
            print(f'{name} ({w} x {h}):')
            g = Game(pw, path, w, h)
            g.page.add_style_tag(content='#devHu:not([hidden]){display:flex!important}')   # cadet_test's Game hides the heads-up strip; this check needs it
            g.step(3)
            apps = g.ev("deviceApps().map(a => a.id)")
            D9 = g.ev("typeof DEVICE9_ON !== 'undefined' && DEVICE9_ON")   # the nine-app device: hub tiles over the old pages (which stay, by id)
            print('  apps:', apps, '(nine-app device)' if D9 else '')
            check(len(apps) >= 4 and all(a in apps for a in (['today', 'work', 'people', 'maps', 'inbox', 'me', 'hobbies', 'music', 'settings'] if D9 else ['needs', 'jobs', 'mail', 'wallet'])), f'the first apps are there: {apps}')
            if D9: check(apps == ['today', 'work', 'people', 'maps', 'inbox', 'me', 'hobbies', 'music', 'settings'], f'nine-app device: the nine tiles in order (no Welcome aboard without the arrival): {apps}')
            MEM = "[scene.children.length, renderer.info.memory.geometries, renderer.info.memory.textures]"
            mem0 = g.ev(MEM)
            g.ev("window.__ev = []; deviceOn('open', () => __ev.push('open')); deviceOn('close', () => __ev.push('close'))")
            # the home screen
            g.page.click('#devBtn'); g.step(2)
            home = g.ev("""(() => { const b = document.getElementById('devBody'); return { open: !document.getElementById('device').hidden, app: DEV.app,
              tiles: [...b.querySelectorAll('.apps .app')].map(t => t.dataset.app), text: b.textContent, back: !document.getElementById('devBack').disabled }; })()""")
            check(home['open'] and home['app'] == 'home' and not home['back'], f'the button opens the home screen: {home["app"]}')
            check(home['tiles'] == apps, f'a tile for every app, in order: {home["tiles"]}')
            check('Day ' in home['text'], 'the home screen shows the day and time')
            mem1, calls1 = g.ev(MEM), g.ev("renderer.info.render.calls")
            check(mem1[0] == mem0[0] and calls1 < 450, f'no 3D objects added while open, draw calls under 450: {mem0} -> {mem1}, {calls1} calls')
            # (on a phone the framing shows a little more of the deck, so the first open may upload a few shared things once)
            # every app opens and draws
            for a in apps:
                g.ev("while (TIP_Q.length) tipDone()")   # a first-open tip card sits over the grid's lower rows: put it away before the tap
                g.page.click(f'#devBody .apps .app[data-app="{a}"]'); g.step(1)
                r = g.ev("""(() => { const b = document.getElementById('devBody'); return { app: DEV.app, kids: b.children.length, text: b.textContent.slice(0, 80),
                  head: document.getElementById('devT').textContent, back: !document.getElementById('devBack').disabled, failed: b.textContent.includes('failed to draw') }; })()""")
                print(f'  {a}: {r["head"]!r} {r["text"]!r}')
                check(r['app'] == (g.ev(f"dev9Land('{a}')") if D9 else a) and r['kids'] > 0 and r['back'] and not r['failed'], f'{a} opens and draws: {r}')
                lk = g.ev(LOOK)
                check(not lk['small'] and not lk['tiny'] and not lk['blur'] and lk['contrast'] >= 7, f'{a}: the look rules (15px+, 44px targets, no blur, 7:1): {lk}')
                g.page.click('#devBack'); g.step(1)
                check(g.ev("DEV.app") == 'home', f'Back from {a} goes home')
            # mail: badge, read through deviceDo, tile badge clears
            ml = g.ev("""(() => { SHIP.mail = []; mailSend({ from: 'Stores', subject: 'Filters low', body: 'Two left.' }); deviceRefresh();
              const out = { btn: document.getElementById('devMail').textContent, tile: (document.querySelector('#devBody .app[data-app="' + (typeof dev9Tile === 'function' ? dev9Tile('mail') : 'mail') + '"] b') || {}).textContent };
              deviceShow('mail'); document.querySelector('#devBody button.row').click();
              out.read = mailUnread(); out.body = document.getElementById('devBody').textContent.includes('Two left.'); deviceShow('home'); return out; })()""")
            check(ml == {'btn': '1', 'tile': '1', 'read': 0, 'body': True}, f'mail: badges, tap to read: {ml}')
            # notify: a badge until the app is opened; urgent ones toast (the arrow queue's pop-up queue, on from 0.92.0, emptied first: a pop-up then shows at once)
            nt = g.ev("""(() => { if (typeof GUIDE !== 'undefined') GUIDE.tq.length = 0; TOAST_AT = -1e9; deviceNotify({ app: 'wallet', text: 'Paid', urgent: true }); const t = (document.querySelector('#devBody .app[data-app="' + (typeof dev9Tile === 'function' ? dev9Tile('wallet') : 'wallet') + '"] b') || {}).textContent;
              const toast = document.getElementById('tx').textContent; deviceShow('wallet'); deviceShow('home');
              return [t, toast, !!document.querySelector('#devBody .app[data-app="' + (typeof dev9Tile === 'function' ? dev9Tile('wallet') : 'wallet') + '"] b')]; })()""")
            check(nt == ['1', 'Paid', False], f'deviceNotify: badge, toast, cleared on opening: {nt}')
            # heads-ups (0.35.29, built on the calendar reminders): R.ahead (15) ship minutes before a tradition, the strip off
            # shift and a quiet Calendar badge on shift; nothing earlier; none for Don't; Remind me shows even on shift
            g.ev("while (TIP_Q.length) tipDone()")   # tip cards close on the game clock since 0.28.48 (they used to on real seconds): clear any waiting, so heads-ups aren't held behind one
            rm = g.ev("""(() => { const t0 = shipNow(), R = SHIP.device.calendarRemind, out = {}; R.ahead = 15; R.on = true;
              const tr = devTraditions(t0, t0 + 14 * 1440); if (!tr.length) return 'no traditions in two weeks';
              const x = tr[0], save = { day: SHIP.time.day, min: SHIP.time.min }, hu = () => document.getElementById('devHu');
              const at = (m, f) => { SHIP.time.day = Math.floor(m / 1440) + 1; SHIP.time.min = ((m % 1440) + 1440) % 1440; devHeadsReset(); delete DEV.notes.calendar;
                devTickMin = -1; f && f(); deviceTick(); const h = hu(), shown = !!h && !h.hidden && HU_Q.some(q => q.title === x.title); return [DEV.notes.calendar || 0, shown ? h.textContent : '']; };
              out.kind = x.kind; out.title = x.title;
              out.before = at(x.at - 10); out.early = at(x.at - 25);
              R.per[x.kind] = false; out.dont = at(x.at - 10);
              const onShift = (x.at % 1440) - 10 >= DEV_SHIFT.from && (x.at % 1440) - 10 < DEV_SHIFT.to && devShiftOn(Math.floor(x.at / 1440) + 1);
              R.per[x.kind] = true; out.remind = at(x.at - 10); delete R.per[x.kind];
              out.onShift = onShift;
              SHIP.time.day = save.day; SHIP.time.min = save.min; devHeadsReset(); delete DEV.notes.calendar; devTickMin = -1; return out; })()""")
            print('  reminders:', rm)
            if check(isinstance(rm, dict), f'reminders: {rm}'):
                check((rm['before'][0] == 1 and not rm['before'][1]) if rm['onShift'] else ('starts in 10 min' in rm['before'][1] and rm['title'] in rm['before'][1]), f'a heads-up 10 minutes before (the strip, or a badge on shift): {rm["before"]}')
                check(rm['early'] == [0, ''], f'nothing 25 minutes before (15 ahead): {rm["early"]}')
                check(rm['dont'] == [0, ''], f"nothing for one marked Don't: {rm['dont']}")
                check('starts in 10 min' in rm['remind'][1], f'Remind me always shows: {rm["remind"]}')
            # heads-ups for everything in the Schedule (0.35.29): an appointment 15 and 0 minutes before, with Go there; a meal;
            # Meals and your shift off; one at a time (a queue); waits behind a meeting; no repeat (saved); a tap opens the
            # Schedule; off with the switch; inside the screen on a phone
            g.ev("while (TIP_Q.length) tipDone()")
            hu = g.ev("""(() => { const ev0 = __ev.slice(), wasOpen = DEV.open, D = SHIP.device, R = D.calendarRemind, save = { day: SHIP.time.day, min: SHIP.time.min }, keepAppts = D.appts; R.ahead = 15;
              const keepTr = devTraditions; devTraditions = () => [];   // appointments and meals only: a tradition at the same minute (the rec deck's Float hour, day 3 21:30) would queue too
              const el = () => document.getElementById('devHu'), txt = () => { const h = el(); return h && !h.hidden ? h.textContent : ''; };
              const go = (m, keep) => { SHIP.time.day = Math.floor(m / 1440) + 1; SHIP.time.min = ((m % 1440) + 1440) % 1440; if (!keep) devHeadsReset(); devTickMin = -1; deviceTick(); return txt(); };
              const d = SHIP.time.day + 2, T = (d - 1) * 1440 + 1290, pl = apptPlaces().find(x => /mess|lounge/i.test(x.name)) || apptPlaces()[0], who = apptPeople().slice(0, 2).map(p => p.id);
              D.appts = [{ id: 901, with: [who[0]], at: T, len: 30, where: pl.id, kind: 'social', status: 'yes' }]; const nm = apptName(who[0]);
              const out = { soon: go(T - 15) };
              out.go = [...el().querySelectorAll('button')].map(b => b.textContent).join();
              el().querySelector('button').click(); out.goal = typeof IX_GOAL !== 'undefined' && !!IX_GOAL && IX_GOAL.place === pl.id; out.hidden = el().hidden;
              if (typeof clearGoal === 'function') clearGoal();
              out.start = go(T); out.again = go(T + 1, true) === out.start && HU_Q.filter(q => q.key.startsWith('appt|')).length === 1;
              out.saved = deviceLoad(JSON.parse(JSON.stringify({ device: D }))).calendarRemind.heard.some(k => k.endsWith('|start'));
              const bf = (d - 1) * 1440 + MEALS.breakfast[0]; D.appts = []; out.meal = go(bf - 15); R.everyday = false; out.mealOff = go(bf - 15); R.everyday = true;
              D.appts = [{ id: 902, with: [who[0]], at: T, len: 30, where: pl.id, kind: 'social', status: 'yes' }, { id: 903, with: [who[1] || who[0]], at: T + 5, len: 30, where: pl.id, kind: 'social', status: 'yes' }];
              go(T - 10); out.queue = [HU_Q.filter(q => q.key.startsWith('appt|')).length, txt().includes('starts in 10 min')]; devHeadsDo('done'); out.next = txt().includes('starts in 15 min');
              devHeadsReset(); document.body.classList.add('dlgon'); go(T - 10, true); out.busy = [txt(), HU_Q.filter(q => q.key.startsWith('appt|')).length];
              document.body.classList.remove('dlgon'); devTickMin = -1; SHIP.time.min += 1; deviceTick(); out.after = txt().includes('starts in');
              const r = el().getBoundingClientRect(); out.inside = r.left >= 0 && r.right <= innerWidth && r.height > 0 && r.height <= 120;
              el().click(); out.tap = [DEV.open, DEV.app]; if (!wasOpen) deviceClose();
              R.on = false; out.off = go(T - 15); D.appts = []; out.offMeal = go(bf - 15); R.on = true;
              devTraditions = keepTr; D.appts = keepAppts; SHIP.time.day = save.day; SHIP.time.min = save.min; devHeadsReset(); devTickMin = -1; delete DEV.notes.calendar; __ev.length = 0; __ev.push(...ev0); out.nm = nm; return out; })()""")
            print('  heads-ups:', hu)
            check(hu['soon'].startswith('Meet-up with ' + hu['nm'] + ' starts in 15 min') and hu['go'] == 'Go there' and hu['goal'] and hu['hidden'], f'heads-up: an appointment 15 min before, Go there sets the arrow: {hu}')
            check(hu['start'].startswith('Meet-up with ' + hu['nm'] + ' is starting') and hu['again'] and hu['saved'], f'heads-up: as it starts, once, remembered in the save: {hu}')
            check(hu['meal'].startswith('Breakfast starts in 15 min') and hu['mealOff'] == '', f'heads-up: meals, and the switch for meals and shift: {hu}')
            check(hu['queue'] == [2, True] and hu['next'] and hu['busy'] == ['', 2] and hu['after'], f'heads-up: one at a time, waits behind a meeting: {hu}')
            check(hu['inside'] and hu['tap'] == [True, 'schedule'] and hu['off'].startswith('Meet-up with ') and hu['offMeal'] == '', f'heads-up: on screen, a tap opens the Schedule; switched off, only appointments: {hu}')
            # 0.35.33 (reviewer 2): a showing strip steps back when a chat card opens (it waits); a group that gains a person
            # isn't announced again
            g.ev("while (TIP_Q.length) tipDone()")
            cb = g.ev("""(() => { const D = SHIP.device, keepA = D.appts, save = { day: SHIP.time.day, min: SHIP.time.min }, d = SHIP.time.day + 2, T = (d - 1) * 1440 + 1290;
              const pl = apptPlaces()[0], ps = apptPeople().slice(0, 2).map(p => p.id), el = document.getElementById('devHu');
              const keepTr = devTraditions; devTraditions = () => [];   // appointments only (as above)
              D.appts = [{ id: 911, grp: 911, with: [ps[0]], at: T, len: 30, where: pl.id, kind: 'social', status: 'yes' }];
              SHIP.time.day = d; SHIP.time.min = 1290 - 15; devHeadsReset(); devTickMin = -1; deviceTick(); const out = { shown: !el.hidden };
              let c = document.getElementById('chat'), made = false; if (!c) { c = document.createElement('div'); c.id = 'chat'; document.body.appendChild(c); made = true; }
              const was = [c.hidden, c.className]; c.hidden = false; c.className = 'devchat'; SHIP.time.min += 1; devTickMin = -1; deviceTick(); out.back = el.hidden && HU_Q.filter(q => q.key.startsWith('appt|')).length === 1;
              c.hidden = was[0]; c.className = was[1]; if (made) c.remove(); SHIP.time.min += 1; devTickMin = -1; deviceTick(); out.again = !el.hidden;
              devHeadsDo('done'); D.appts.push({ id: 912, grp: 911, with: [ps[1] || ps[0]], at: T, len: 30, where: pl.id, kind: 'social', status: 'yes' });
              SHIP.time.min += 1; devTickMin = -1; deviceTick(); out.grown = el.hidden && HU_Q.filter(q => q.key.startsWith('appt|')).length === 0;
              devTraditions = keepTr; D.appts = keepA; SHIP.time.day = save.day; SHIP.time.min = save.min; devHeadsReset(); devTickMin = -1; return out; })()""")
            print('  heads-up vs chat card, group:', cb)
            check(cb == {'shown': True, 'back': True, 'again': True, 'grown': True}, f'heads-up: waits while a chat card is open; a grown group is not new: {cb}')
            # section 18's occasions in the Schedule and heads-ups (0.35.30): a booked Captain's table is listed and gets a heads-up
            # with Go there; a chance one (the bridge invite, a surprise) never shows; one already kept doesn't either
            g.ev("while (TIP_Q.length) tipDone()")
            oc = g.ev("""(() => { if (typeof OCCASIONS === 'undefined' || !Array.isArray(SHIP.occasions)) return { own: false };
              const keep = SHIP.occasions.slice(), save = { day: SHIP.time.day, min: SHIP.time.min }, d = [3, 4, 5, 6, 7, 8, 9].map(k => SHIP.time.day + k).find(x => !devTraditions((x - 1) * 1440 + 1140, (x - 1) * 1440 + 1200).length) || SHIP.time.day + 3, T = (d - 1) * 1440 + 1170, ct = OCCASIONS.captainsTable;
              const ch = Object.keys(OCCASIONS).find(k => OCCASIONS[k].chance);
              SHIP.occasions.push({ id: 'captainsTable', key: 'captainsTable@' + d, at: T, len: 90, deck: ct.deck, room: ct.room, status: 'asked', kind: 'invite' });
              if (ch) SHIP.occasions.push({ id: ch, key: ch + '@' + d, at: T - 600, len: 30, deck: OCCASIONS[ch].deck, room: OCCASIONS[ch].room, status: 'asked', kind: 'meeting' });
              SHIP.occasions.push({ id: 'readyRoom', key: 'readyRoom@' + d, at: T - 400, len: 25, deck: 1, room: 'R', status: 'kept', kind: 'summons' });
              const titles = devDay(d).map(x => x.title), out = { own: true, listed: titles.includes(ct.title), chance: !ch || !titles.includes(OCCASIONS[ch].title), kept: !titles.includes(OCCASIONS.readyRoom.title) };
              SHIP.time.day = d; SHIP.time.min = 1170 - 15; devHeadsReset(); devTickMin = -1; deviceTick(); const h = document.getElementById('devHu');
              out.hu = h && !h.hidden ? h.textContent : ''; out.go = DEV.hu && DEV.hu.goal ? [DEV.hu.goal.deck, DEV.hu.goal.room] : null;
              SHIP.occasions.length = 0; SHIP.occasions.push(...keep); SHIP.time.day = save.day; SHIP.time.min = save.min; devHeadsReset(); devTickMin = -1; return out; })()""")
            # the heads-up never covers section 15's needs strip or activity bar (0.35.31): on a phone it moves below them
            # (stand-ins with those ids when this build has none); on a wide screen they're apart and it stays at the top
            ov = g.ev("""(() => { const made = []; for (const [id, top] of [['needStrip', 124], ['actBar', 166]]) if (!document.getElementById(id)) {
                const e = document.createElement('div'); e.id = id; e.style.cssText = 'position:fixed;left:14px;top:' + top + 'px;width:212px;height:36px'; document.body.appendChild(e); made.push(e); }
              DEVICE_SKIN.heads({ text: 'Dinner starts in 15 min', where: 'the mess, Deck 3', go: true });
              const r = id => document.getElementById(id).getBoundingClientRect(), h = r('devHu'), hit = ['needStrip', 'actBar'].filter(id => { const b = r(id); return b.width && b.right > h.left && b.left < h.right && b.bottom > h.top && b.top < h.bottom; });
              const out = { hit, top: Math.round(h.top), bottom: Math.round(h.bottom), inside: h.bottom <= innerHeight };
              DEVICE_SKIN.heads(null); made.forEach(e => e.remove()); return out; })()""")
            print('  heads-up vs needs strip:', ov)
            check(ov['hit'] == [] and ov['inside'] and ov['bottom'] > ov['top'], f'heads-up: never over the needs strip or activity bar: {ov}')
            # apptAdd (0.35.32): section 18's occasionAdd books a real appointment: once, a spot in the room (locked rooms too),
            # the host in `with`, listed by its title, no Cancel; meeting it (the occasion's met) keeps it; saved and read back
            aa = g.ev("""(() => { if (typeof occasionAdd !== 'function') return { own: false };
              const D = SHIP.device, keepA = D.appts.slice(), keepO = SHIP.occasions.slice(), d = SHIP.time.day + 3, T = (d - 1) * 1440 + 1170;
              D.appts = []; SHIP.occasions.length = 0; const r = occasionAdd('captainsTable', T, true); occasionAdd('captainsTable', T, true);
              const a = D.appts[0], pl = a && apptPlace(a), out = { own: true, n: D.appts.length, host: a && a.with.join(), kind: a && a.kind, room: pl && [pl.deck, pl.room], occ: a && a.occ };
              out.sched = devDay(d).filter(x => x.title === OCCASIONS.captainsTable.title).map(x => x.kind);
              deviceShow('appointments'); out.cancel = [...document.querySelectorAll('#devBody button')].some(b => b.textContent === 'Cancel it');
              out.saved = deviceLoad(JSON.parse(JSON.stringify({ device: D }))).appts.some(x => x.occ === a.occ && x.title === OCCASIONS.captainsTable.title);
              const dd = Math.floor(T / 1440) + 1, held = typeof shipDay === 'function' ? shipDay(dd).occ : null; out.free = !held || !(held.get(a.where) || []).some(([x, y]) => x < T + a.len && T - 10 < y);   // 0.35.35: a seat no plan holds
              if (r) { r.met = true; devTickMin = -1; deviceTick(); out.kept = a.status; a.status = 'missed'; devTickMin = -1; deviceTick(); out.final = a.status; }   // 0.35.38: missed is final
              D.appts = keepA; SHIP.occasions.length = 0; SHIP.occasions.push(...keepO); deviceShow('home'); return out; })()""")
            # a New game starts with no appointments (0.35.37, reviewer 1b): the old game's would list and walk people to old times
            ng = g.ev("""(() => { const D = SHIP.device, keep = D.appts.slice(); D.appts = [{ id: 950, with: ['pell'], at: shipNow() + 600, len: 30, where: apptPlaces()[0].id, kind: 'social', status: 'yes' }];
              simNote('newGame', { arrival: false }); const out = D.appts.length; D.appts = keep; return out; })()""")
            check(ng == 0, f'a New game clears the appointments: {ng}')
            print('  apptAdd:', aa)
            check(not aa['own'] or (aa['n'] == 1 and aa['host'] == 'marrow' and aa['kind'] == 'invite' and aa['room'] == [2, 'C'] and aa['occ'] == 'captainsTable@' + str(aa['occ']).split('@')[-1]
                and aa['sched'] == ['appt'] and not aa['cancel'] and aa['saved'] and aa['free'] and aa['kept'] == 'kept' and aa['final'] == 'missed'), f'apptAdd: an occasion becomes one appointment, listed, kept when met: {aa}')
            print('  occasions:', oc)
            check(not oc['own'] or (oc['listed'] and oc['chance'] and oc['kept'] and oc['hu'].startswith("The Captain's table starts in 15 min") and oc['go'] == [2, 'C']), f'occasions: in the Schedule with a heads-up and Go there; no surprises, none kept: {oc}')
            # Jobs tracks only: no Take it on the device; Track switches the arrow off and on
            jb = g.ev("""(() => { deviceShow('jobs'); const t = document.getElementById('devBody').textContent; deviceShow('home'); return [t.includes('Take it'), t.includes('job board')]; })()""")
            check(jb == [False, True], f'Jobs: no taking on the device, points to the board: {jb}')
            # Maps: every deck draws; tap a room on the plan, Go there points the goal arrow at it
            mp = g.ev("""(() => { const out = {}; deviceShow('maps');
              for (const n of (typeof DECK_ORDER !== 'undefined' ? DECK_ORDER : Object.keys(DECKS).map(Number))) { deviceDo({ app: 'maps', do: 'deck', arg: +n }); out[n] = document.querySelectorAll('#devBody .devmap rect[data-room]').length; }
              deviceDo({ app: 'maps', do: 'deck', arg: 3 }); const r = [...document.querySelectorAll('#devBody .devmap rect[data-room]')].find(x => DECKS[3].rooms[x.dataset.room] && /galley|mess/i.test(DECKS[3].rooms[x.dataset.room].name));
              r.dispatchEvent(new MouseEvent('click', { bubbles: true }));
              const go = [...document.querySelectorAll('#devBody .btns .act')].find(b => b.textContent === 'Go there'); go && go.click();
              out.goal = IX_GOAL && [IX_GOAL.deck, IX_GOAL.room, IX_GOAL.label]; clearGoal(); deviceShow('home'); return out; })()""")
            print('  maps:', mp)
            check(all(mp[n] > 5 for n in mp if n != 'goal'), f'every deck draws its rooms: {mp}')
            check(mp['goal'] and mp['goal'][0] == 3 and isinstance(mp['goal'][1], str), f'Go there sets the goal arrow: {mp["goal"]}')
            # Maps has no people (0.35.16, the user's answer); the plan is kept between ship minutes (0.35.14); appointments
            # keep fields other sections add (socKept)
            pp = g.ev("""(() => { deviceShow('maps'); const out = [];
              for (const n of (typeof DECK_ORDER !== 'undefined' ? DECK_ORDER : Object.keys(DECKS).map(Number))) { deviceDo({ app: 'maps', do: 'deck', arg: +n }); out.push(document.querySelectorAll('#devBody .devmap circle.m-per').length); }
              const s1 = document.querySelector('#devBody .devmap'); deviceRefresh(); DEVICE_SKIN.draw('maps', Object.assign(deviceView('maps'), { title: 'Maps again' }));
              const s2 = document.querySelector('#devBody .devmap'); deviceDo({ app: 'maps', do: 'deck', arg: deckDef.num }); deviceShow('home');
              return [out.every(x => x === 0), s1 === s2, !document.getElementById('devBody').textContent.includes('On duty on this deck'),
                deviceLoad({ device: { appts: [{ id: 1, with: ['calder'], at: 9000, where: '3-mess-1', status: 'kept', socKept: true }] } }).appts[0].socKept === true]; })()""")
            check(pp == [True, True, True, True], f'Maps: no people on any deck, the plan kept between ship minutes; other sections\' appointment fields kept: {pp}')
            # the Roster (0.35.16): everyone by department, people you know first; tap a name for where they are; asleep or
            # washing reads "In their quarters"; Go there aims the arrow at their room; Maps' old person links open it
            rs = g.ev("""(() => { const save = { day: SHIP.time.day, min: SHIP.time.min }, out = {}, ps = rosterPeople(); out.n = ps.length;
              deviceShow('roster'); const t = document.getElementById('devBody').textContent; out.depts = ['Command', 'Works', 'Galley'].every(d => t.includes(d));
              SHIP.time.min = 120; const sleeper = ps.find(x => { try { const w = whereIs(x.p, shipNow()); return w && w.act === 'sleep'; } catch (e) { return false; } });
              out.sleep = sleeper ? rosterWhere(sleeper.p).line : 'nobody asleep';
              SHIP.time.min = 600; const worker = ps.find(x => rosterWhere(x.p).room && /^On duty/.test(rosterWhere(x.p).line));
              if (worker) { deviceDo({ app: 'roster', do: 'pick', arg: worker.p.id }); out.line = document.getElementById('devBody').textContent.includes(rosterWhere(worker.p).line);
                const go = [...document.querySelectorAll('#devBody .btns .act')].find(b => b.textContent === 'Go there'); go && go.click();
                const w = rosterWhere(worker.p); out.goal = !!(IX_GOAL && IX_GOAL.deck === w.deck && IX_GOAL.room === w.room); clearGoal(); }
              deviceShow('home'); deviceDo({ app: 'maps', who: ps[0].p.id }); out.who = [DEV.app, rosterPick === ps[0].p.id];
              deviceShow('home'); deviceDo({ app: 'maps', do: 'person', arg: ps[1].p.id }); out.person = [DEV.app, rosterPick === ps[1].p.id];
              rosterPick = null; SHIP.time.day = save.day; SHIP.time.min = save.min; deviceShow('home'); return out; })()""")
            print('  roster:', rs)
            check(rs.get('n', 0) >= 20 and rs.get('depts') and rs.get('sleep') == 'In their quarters.' and rs.get('line') and rs.get('goal')
                  and rs.get('who') == ['roster', True] and rs.get('person') == ['roster', True], f'Roster: everyone by department, quarters for sleepers, where and Go there, Maps links: {rs}')
            # Memos: write one with the form, it's saved in SHIP.device and pins to Home; Mail's Remember this makes one
            mm = g.ev("""(() => { SHIP.device.memos = []; deviceShow('memos'); deviceDo({ app: 'memos', do: 'new' });
              const f = document.querySelector('#devBody form.devform'); if (!f) return 'no form';
              f.querySelector('input').value = 'Ask Pell'; f.querySelector('textarea').value = 'About the fan hall.'; f.requestSubmit();
              const out = [SHIP.device.memos.map(m => m.title)]; deviceDo({ app: 'memos', do: 'pin', arg: SHIP.device.memos[0].id }); deviceShow('home');
              out.push(document.getElementById('devBody').textContent.includes('Ask Pell: About the fan hall.'));
              mailSend({ from: 'Galley', subject: 'Cake tonight', body: 'Tomas turns 24.' }); const id = SHIP.mail[0].id;
              deviceDo({ app: 'mail', do: 'remember', arg: id }); out.push(SHIP.device.memos[0].title);
              const sv = JSON.parse(JSON.stringify({ device: SHIP.device })); out.push(sv.device.memos.length, deviceLoad(sv).memos.length, deviceLoad({ device: { memos: [7, null, { title: 3 }] } }).memos.length);
              SHIP.device.memos = []; return out; })()""")
            check(mm == [['Ask Pell'], True, 'Cake tonight', 2, 2, 0], f'memos: the form, pin to Home, Remember this, saved and read back, junk refused: {mm}')
            # calls home (0.35.27, social B2): Mail from homeFolks() first under "From home"; Play while mailPlayable(m), a tap
            # calls mailPlay(m) and closes the device on true (stays open on false); no button without them. Stand-ins
            # when this build has no section 20c, else only the grouping and the button are checked
            pl = g.ev("""(() => { const own = typeof mailPlay === 'function' && typeof homeFolks === 'function', got = [], ev0 = __ev.slice(), wasOpen = DEV.open;
              const done = new Set(); if (!own) { window.homeFolks = () => ['Gran', 'Mum']; window.mailPlayable = m => m.from === 'Gran' && m.subject === 'A recorded message' && !done.has(m.id);
                window.mailPlay = m => { got.push(m.id); if (got.length > 1) return false; done.add(m.id); return true; }; }
              const data = own && homeFolks().includes('Gran'), H0 = own && SHIP.social.stories && SHIP.social.stories.home ? JSON.stringify(SHIP.social.stories.home) : null;
              if (data) homeC('gran').msg = { day: SHIP.time.day, i: 0, done: false };   // with 20c's real mailPlayable: a real recorded message from Gran waiting (social B2)
              const btns = () => [...document.querySelectorAll('#devBody button')].map(b => b.textContent);
              mailSend({ from: 'Gran', subject: 'A recorded message', body: 'Hello, love.', quiet: true }); const m = SHIP.mail[0];
              mailSend({ from: 'Galley', subject: 'Plain', body: 'No play.', quiet: true }); const p = SHIP.mail[0];
              deviceShow('mail'); const t = document.getElementById('devBody').textContent; const out = { order: t.indexOf('From home') >= 0 && t.indexOf('From home') < t.indexOf('A recorded message') && t.indexOf('A recorded message') < t.indexOf('Ship mail') && t.indexOf('Ship mail') < t.indexOf('Plain') };
              deviceDo({ app: 'mail', do: 'read', arg: p.id }); out.plain = !btns().includes('Play');
              deviceDo({ app: 'mail', do: 'read', arg: m.id }); out.play = btns().includes('Play') && btns().indexOf('Play') < btns().indexOf('Remember this');
              if (!own) { deviceDo({ app: 'mail', do: 'play', arg: m.id }); out.closed = !DEV.open;
                deviceShow('mail'); out.gone = !btns().includes('Play');
                done.clear(); deviceDo({ app: 'mail', do: 'play', arg: m.id }); out.stays = DEV.open; out.got = got.slice();
                for (const n of ['homeFolks', 'mailPlayable', 'mailPlay']) delete window[n]; deviceRefresh(); const t2 = document.getElementById('devBody').textContent; out.none = !btns().includes('Play') && !t2.includes('From home'); }
              deviceDo({ app: 'mail', do: 'read', arg: m.id }); SHIP.mail = SHIP.mail.filter(x => x !== m && x !== p); if (!wasOpen) deviceClose();
              if (own) { if (H0) SHIP.social.stories.home = JSON.parse(H0); else if (SHIP.social.stories) delete SHIP.social.stories.home; }   // the home state as it was
              __ev.length = 0; __ev.push(...ev0); out.own = own; out.data = data; return out; })()   // the open / close count is checked later""")
            check((pl['plain'] if pl['own'] and not pl['data'] else all(pl.get(k) for k in ['order', 'plain', 'play'])) and (pl['own'] or (all(pl.get(k) for k in ['closed', 'gone', 'stays', 'none']) and len(pl.get('got', [])) == 2)), f'Mail: From home, Play on a recorded message: {pl}')
            # the servery queue line says no made-up wait (0.35.27, the user: no invented numbers)
            check('In the queue for the servery: about' not in open(sys.argv[1]).read(), 'the servery queue line has no guessed wait')
            # tips: once each, saved, off in Settings; the card closes on a tap
            # (0.99.101, DEVWAIT101_ON: the device is open here, and with it open only a tip about the device shows, so these use app-tip ids, 't:a-...'; any other id waits for the device to close)
            tp = g.ev("""(() => { const D = SHIP.device; while (TIP_Q.length) tipDone(); D.tipsSeen = {}; const out = [tipShow('t:a-t1', 'First tip'), tipShow('t:a-t1', 'Again')];
              const c = document.getElementById('devTip'); out.push(!c.hidden && c.textContent.includes('First tip')); c.click(); out.push(c.hidden);
              D.settings.tips = false; out.push(tipShow('t:a-t2', 'Off')); D.settings.tips = true; out.push(!!D.tipsSeen['t:a-t1']); D.tipsSeen = {}; return out; })()""")
            check(tp == [True, False, True, True, False, True], f'tips: once each, a tap closes, the switch: {tp}')
            # tipSeen (0.35.26, for section 21): seen without showing; a waiting tip is dropped, the one on screen stays
            ts = g.ev("""(() => { const D = SHIP.device; while (TIP_Q.length) tipDone(); D.tipsSeen = {}; const c = document.getElementById('devTip');
              const out = [tipSeen('t:a-s1'), tipSeen('t:a-s1'), c.hidden, tipShow('t:a-s1', 'Never')];
              tipShow('t:a-s2', 'On screen'); tipShow('t:a-s3', 'Waiting'); out.push(tipSeen('t:a-s3'), TIP_Q.length, tipSeen('t:a-s2'), TIP_Q.length, c.textContent.includes('On screen'), tipSeen(''), tipSeen(7));
              c.click(); out.push(c.hidden, TIP_Q.length); D.tipsSeen = {}; return out; })()""")
            check(ts == [True, False, True, False, False, 1, False, 1, True, False, False, True, 0], f'tipSeen: marks without showing, drops a waiting tip, leaves the one on screen: {ts}')
            # Ship news (0.35.8): section 20's shipNews, newest first (a stand-in when this build has none); the News feed (0.28.44) shows them as Overheard
            sn = g.ev("""(() => { const own = typeof shipNews === 'function'; if (!own) window.shipNews = n => [{ text: 'The scrubber on Deck 4 is rattling.', from: 'Pell Varga', at: shipNow() - 30 }].slice(0, n);
              const out = [own, devNews().length]; deviceShow('ship'); const t = document.getElementById('devBody').textContent;
              out.push(t.includes('Ship news') || t.includes('Overheard') || t.includes('No news yet') || (SHIP.news || []).some(x => t.includes(x.text)), !devNews().length || t.includes(devNews()[0].text)); if (!own) delete window.shipNews; deviceShow('home'); return out; })()""")
            print('  ship news:', sn)
            check(sn[1] >= (0 if sn[0] else 1) and sn[2] and sn[3], f'Ship news: the feed shows in the Ship app: {sn}')
            # an action with no verb opens its app (the social engineer's Meet up: { app: 'appointments', with })
            ap = g.ev("(() => { deviceDo({ app: 'appointments', with: 'calder' }); const a = DEV.app; deviceShow('home'); return a; })()")
            check(ap == 'appointments', f'deviceDo with no verb opens the app: {ap}')
            # Appointments: who, when, where, ask; the answer comes from section 14's apptReply when it's there
            at = g.ev("""(() => { SHIP.device.appts = []; deviceShow('appointments'); deviceDo({ app: 'appointments', do: 'new' });
              const who = apptPeople()[0], pl = apptPlaces(); if (!who || !pl.length) return ['no people or places', !!who, pl.length];
              deviceDo({ app: 'appointments', do: 'who', arg: who.id }); deviceDo({ app: 'appointments', do: 'day', arg: SHIP.time.day + 1 });
              deviceDo({ app: 'appointments', do: 'where', arg: pl[0].id }); deviceDo({ app: 'appointments', do: 'ask' });
              const out = [pl.length, typeof apptSay, SHIP.device.appts.length + (apptDraft && apptDraft.later ? 1 : 0) + (/Sorry/.test(apptSay || '') ? 1 : 0)];
              const sv = JSON.parse(JSON.stringify({ device: SHIP.device })); out.push(deviceLoad(sv).appts.length === SHIP.device.appts.length);
              apptDraft = null; apptSay = null; SHIP.device.appts = []; deviceShow('home'); return out; })()""")
            print('  appointments:', at)
            check(at[0] >= 5 and at[1] == 'string' and at[2] == 1 and at[3] is True, f'appointments: places, an answer, booked or offered, saved: {at}')
            # group meetings (0.35.10): two people, a seat each, one grp; one row in Coming up; cancelling drops both;
            # meeting one of them keeps them all
            gm = g.ev("""(() => { const D = SHIP.device; D.appts = []; deviceShow('appointments'); deviceDo({ app: 'appointments', do: 'new' });
              const ps = apptPeople().slice(0, 2), pl = apptPlaces().find(x => /mess|lounge/i.test(x.name)) || apptPlaces()[0];
              for (const p of ps) deviceDo({ app: 'appointments', do: 'who', arg: p.id });
              deviceDo({ app: 'appointments', do: 'day', arg: SHIP.time.day + 1 }); deviceDo({ app: 'appointments', do: 'where', arg: pl.id });
              const out = [apptDraft.with.length, [...document.querySelectorAll('#devBody .btns .act')].some(b => b.textContent === 'Ask all 2')];
              deviceDo({ app: 'appointments', do: 'ask' });
              out.push(typeof apptSay === 'string' && (apptDraft === null ? D.appts.length === 2 : !!(apptDraft.later || apptDraft.some || /another time/.test(apptSay))));
              D.appts = []; apptDraft = { with: ps.map(p => p.id), day: SHIP.time.day + 1, min: 1140, where: pl.id }; const at = SHIP.time.day * 1440 + 1140;
              apptBook(apptDraft.with, at, 30, 'social'); apptDraft = null; apptSay = null; deviceShow('appointments');
              const A = D.appts; out.push(A.length, A[0].grp === A[1].grp && !!A[0].grp, A[0].where !== A[1].where);
              const sv = JSON.parse(JSON.stringify({ device: D })); out.push(deviceLoad(sv).appts.every(a => a.grp === A[0].grp));
              const t = document.getElementById('devBody').textContent; out.push(t.includes(apptName(ps[0].id) + ', ' + apptName(ps[1].id)));
              const save = { day: SHIP.time.day, min: SHIP.time.min }; SHIP.time.day = Math.floor(at / 1440) + 1; SHIP.time.min = at % 1440 + 3;
              A[0].status = 'kept'; devTickMin = -1; deviceTick(); out.push(A[1].status);
              SHIP.time.day = save.day; SHIP.time.min = save.min; devTickMin = -1; devHeadsReset();
              A[0].status = A[1].status = 'yes'; deviceDo({ app: 'appointments', do: 'drop', arg: A[0].id }); out.push(A.map(a => a.status).join());
              D.appts = []; deviceShow('home'); return out; })()""")
            print('  group meeting:', gm)
            check(gm == [2, True, True, 2, True, True, True, True, 'kept', 'no,no'], f'group meetings: ask all, a seat each, saved, one row, kept together, cancelled together: {gm}')
            # a need's bar pulses (0.35.19) while section 15's needPulse(k) says it just rose (a stand-in when there's none)
            # with section 15's own needPulse (it reads NEED_PULSE[k], a time, and a const can't be swapped) the check sets that
            # time; without it, a stand-in function
            g.ev("""(() => { window.__ownPulse = typeof needPulse === 'function' && typeof NEED_PULSE !== 'undefined';
              if (__ownPulse) { for (const k in NEED_PULSE) delete NEED_PULSE[k]; NEED_PULSE.energy = performance.now() + 1e9; }
              else { window.__pk = 'energy'; window.needPulse = k => k === window.__pk; } deviceShow('needs'); })()"""); g.step(2)
            p1 = g.ev("[...document.querySelectorAll('#devBody .need.pulse')].map(r => r.getAttribute('aria-label'))")
            g.ev("if (window.__ownPulse) delete NEED_PULSE.energy; else window.__pk = null"); g.step(2)
            p2 = g.ev("document.querySelectorAll('#devBody .need.pulse').length")
            g.ev("if (!window.__ownPulse) delete window.needPulse; deviceShow('home')")   # (0.35.20: works with the real needPulse too)
            check(p1 == [g.ev("NEED_LABEL.energy")] and p2 == 0, f'Needs: the bar pulses while it has just risen, then stops: {p1} {p2}')
            # the needs-display redesign (0.35.28): section 15's icons and colours (amber under NEED_LOW) when it has them,
            # short effect lines from NEED_FX's numbers, what holds you back first; nothing wider than the screen
            nd = g.ev("""(() => { const N = SHIP.player.needs, keep = { ...N }; Object.assign(N, { hunger: 10, energy: 90, fitness: 90, hygiene: 60, social: 60, bathroom: 60 });
              deviceShow('needs'); const body = document.getElementById('devBody'), T = [...body.querySelectorAll('p, div')].map(e => e.textContent);
              const has = t => T.some(x => x === t), rows = [...body.querySelectorAll('.need')], own = typeof NEED_COL !== 'undefined' && typeof NEED_ICON !== 'undefined';
              const out = { hungry: has('▼ Hungry: tasks −15%'), rested: has('▲ Well rested: tasks +15%'), fit: has('▲ Fit: walking +5%, tiring −6%'),
                order: T.findIndex(x => x.startsWith('▼ Hungry')) < T.findIndex(x => x.startsWith('▲ ')), wide: body.scrollWidth <= body.clientWidth + 1, own };
              if (own) { const nc = k => rows[NEED_KEYS.indexOf(k)].style.getPropertyValue('--nc');
                out.icons = body.querySelectorAll('.need svg path').length === NEED_KEYS.length; out.amber = nc('hunger') === NEED_AMBER && nc('energy') === NEED_COL.energy; }
              else out.plain = !body.querySelector('.need svg') && !rows.some(r => r.style.getPropertyValue('--nc'));
              Object.assign(N, keep); deviceShow('home'); return out; })()""")
            print('  needs page:', nd)
            check(all(nd.get(k) for k in ['hungry', 'rested', 'fit', 'order', 'wide']) and (nd['icons'] and nd['amber'] if nd['own'] else nd['plain']), f'Needs: icons and colours, short effect lines: {nd}')
            # the Schedule only lists what really happens (0.35.18, the user: "the schedule says there is a Works meeting but
            # nothing happened"): for a week, every ship item and tradition has at least two people there doing it (an
            # event's tag, the drill, the bunk tidy) within its first 45 minutes (0.34.51: Open door fills as shifts end), on its deck
            sh = g.ev("""(() => { const S = schedData(), bad = [], seen = []; const d0 = SHIP.time.day;
              for (let d = d0; d < d0 + 7; d++) for (const x of devDay(d)) {
                if (x.kind !== 'ship' && x.kind !== 'tradition') continue;
                const m = /Deck (\\d)/.exec(x.where), deck = m ? +m[1] : null; let best = 0;
                for (let k = 0; k <= 45; k += 5) { let n = 0; const t = (d - 1) * 1440 + x.from + k;
                  for (const p of S.people) { let w = null; try { w = whereIs(p, t); } catch (e) {} if (w && w.tag && /^(ev-|drill$|inspection$)/.test(w.tag) && (!deck || w.deck === deck || x.kind === 'ship')) n++; }
                  best = Math.max(best, n); }
                seen.push(x.title); if (best < 2) bad.push(d + ' ' + hhmm(x.from) + ' ' + x.title + ' (' + best + ')'); }
              return [seen.length, bad, seen.some(t => /briefing/i.test(t))]; })()""")
            print('  schedule items checked:', sh[0], 'not happening:', sh[1])
            check(sh[0] >= 5 and not sh[1] and not sh[2], f'the Schedule lists only what really happens: {sh}')
            # days off (0.35.17): section 14's playerShiftOn(d) (a stand-in here: Saturday and Sunday off) shows "Day off" in
            # Schedule, the strip and the Calendar, with no shift that day
            do = g.ev("""(() => { const own = typeof playerShiftOn === 'function'; if (!own) window.playerShiftOn = d => weekday(d) < 5;
              let d = SHIP.time.day; while (weekday(d) !== 5) d++; const out = [own, devDay(d).some(x => x.kind === 'shift'), devDay(d).some(x => x.title === 'Day off')];
              let w = SHIP.time.day; while (weekday(w) >= 5) w++; out.push(devDay(w).some(x => x.kind === 'shift'));
              const save = { day: SHIP.time.day, min: SHIP.time.min }; SHIP.time.day = d; SHIP.time.min = 600;
              deviceShow('schedule'); out.push(document.getElementById('devBody').textContent.includes('Day off'), devNow().now.startsWith('Day off'));
              SHIP.time.day = save.day; SHIP.time.min = save.min; deviceShow('calendar'); if (typeof DEVICE9_ON !== 'undefined' && DEVICE9_ON) deviceDo({ app: 'schedule', do: 'day', arg: d });
              out.push(document.getElementById('devBody').textContent.includes('Day off'));
              if (!own) delete window.playerShiftOn; deviceShow('home'); return out; })()""")
            check(do[1:] == [False, True, True, True, True, True], f'days off: no shift, "Day off" in Schedule, the strip and the Calendar: {do}')
            # the Calendar's days (0.35.10): tap a day, See the day (Schedule shows it), Make an appointment (that day);
            # Pick on the map, then Meet here sets the place
            cd = g.ev("""(() => { const d = SHIP.time.day + 4, out = []; deviceShow('calendar'); deviceDo({ app: 'calendar', do: 'day', arg: d });
              const bs = [...document.querySelectorAll('#devBody .btns .act')].map(b => b.textContent); out.push((typeof DEVICE9_ON !== 'undefined' && DEVICE9_ON) ? (deviceDo({ app: 'schedule', do: 'day', arg: d }), [...document.querySelectorAll('#devBody .btns .act')].some(b => b.textContent === 'Make an appointment')) : bs.includes('See the day') && bs.includes('Make an appointment'));
              deviceDo({ app: 'schedule', day: d }); out.push(DEV.app, document.getElementById('devBody').textContent.includes(WEEKDAYS[weekday(d)] + ', Day ' + d));
              deviceDo({ app: 'appointments', day: d }); out.push(DEV.app, apptDraft && apptDraft.day === d, apptDraft && apptDraft.min);
              deviceDo({ app: 'appointments', do: 'map' }); out.push(DEV.app, mapFor);
              const k = Object.keys(DECKS[3].rooms).find(x => /mess/i.test(DECKS[3].rooms[x].name || '')); deviceDo({ app: 'maps', do: 'deck', arg: 3 }); deviceDo({ app: 'maps', do: 'pick', arg: k });
              const meet = [...document.querySelectorAll('#devBody .btns .act')].find(b => b.textContent === 'Meet here'); meet && meet.click();
              out.push(DEV.app, !!(apptDraft && apptDraft.where && apptDeckOf(apptDraft.where) === 3), mapFor);
              apptDraft = null; calDay = null; schedDay = null; deviceShow('home'); return out; })()""")
            print('  calendar days:', cd)
            check(cd == [True, 'schedule', True, 'appointments', True, 1080, 'maps', 'appointments', 'appointments', True, None], f'Calendar days: see the day, an appointment that day, a place from Maps: {cd}')
            # Quiet off shift (0.35.11): off shift, a work notice is a badge, not a toast; on shift it still toasts.
            # Section 20's #seek chip in the screen's style (a stand-in chip when the build has none)
            qt = g.ev("""(() => { const st = SHIP.device.settings, save = SHIP.time.min, tx = () => document.getElementById('tx').textContent, out = [];
              st.quiet = true; SHIP.time.min = 1200; document.getElementById('tx').textContent = ''; if (typeof GUIDE !== 'undefined') GUIDE.tq.length = 0; TOAST_AT = -1e9; deviceNotify({ app: 'jobs', text: 'Quiet test', urgent: true }); out.push(DEV.notes.jobs, tx().includes('Quiet test'));
              SHIP.time.min = 600; if (typeof GUIDE !== 'undefined') GUIDE.tq.length = 0; TOAST_AT = -1e9; deviceNotify({ app: 'jobs', text: 'Shift test', urgent: true }); out.push(tx().includes('Shift test'));
              st.quiet = false; SHIP.time.min = 1200; if (typeof GUIDE !== 'undefined') GUIDE.tq.length = 0; TOAST_AT = -1e9; deviceNotify({ app: 'jobs', text: 'Loud test', urgent: true }); out.push(tx().includes('Loud test'));
              SHIP.time.min = save; delete DEV.notes.jobs; document.getElementById('tx').textContent = '';
              out.push(deviceLoad({ device: { settings: { quiet: true } } }).settings.quiet, deviceLoad({}).settings.quiet);
              let sk = document.getElementById('seek'), made = false; if (!sk) { sk = document.createElement('div'); sk.id = 'seek'; sk.innerHTML = '<b>Tomas</b> waves you over.'; document.body.appendChild(sk); made = true; }
              const was = sk.hidden; sk.hidden = false; const cs = getComputedStyle(sk); out.push(cs.fontFamily.includes('monospace'), parseFloat(cs.fontSize) >= 15, cs.backdropFilter === 'none' || !cs.backdropFilter, sk.getBoundingClientRect().height >= 44);
              sk.hidden = was; if (made) sk.remove(); return out; })()""")
            check(qt == [1, False, True, True, True, False, True, True, True, True], f'Quiet off shift, saved; the #seek chip in the screen style: {qt}')
            # the meeting panel and the Captain's address: they draw, and taps report back
            dl = g.ev("""(() => { const got = []; deviceDialogue({ title: 'Briefing', name: 'Chief Ines Calder', who: 'calder', text: 'Gather round.', choices: null, i: 0, n: 2 }, k => got.push(k === undefined ? 'next' : k));
              const p = document.getElementById('devDlg'); const out = [!p.hidden, p.textContent.includes('Gather round.')]; p.querySelector('.next').click();
              deviceDialogue({ title: 'Briefing', name: 'You', text: '', choices: ['Yes', 'No'], i: 1, n: 2 }, k => got.push(k)); p.querySelectorAll('.btns .act')[1].click();
              deviceDialogue(null); out.push(p.hidden, got.join(','));
              deviceAddress({ from: 'Captain Odile Marrow', text: 'All hands, the storm has passed.' }); const a = document.getElementById('devAddr'); out.push(!a.hidden && a.textContent.includes('storm has passed'));
              a.click(); out.push(a.hidden); return out; })()""")
            check(dl == [True, True, True, 'next,1', True, True], f'meeting panel and address: {dl}')
            # the shim
            sh = g.ev("""(() => { device.addSection('test', 'Test', el => { el.textContent = 'shim works'; }); device.addSection('mail', 'Old inbox', el => { el.textContent = 'old'; });
              device.show('test'); const a = document.getElementById('devBody').textContent; device.show('mail'); const b = document.getElementById('devT').textContent;
              DEVICE_APPS.delete('test'); device.show('status'); return [a, b, DEV.app]; })()""")
            check(sh == ['shim works', 'Inbox' if D9 else 'Mail', 'home'], f'addSection shim: {sh}')
            # it fits on screen
            box = g.ev("(() => { const r = document.getElementById('device').getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; })()")
            check(box[0] >= 0 and box[1] >= 0 and box[2] <= w and box[3] <= h, f'the panel fits on screen: {box}')
            g.page.click('#devClose'); g.step(1)
            check(g.ev("document.getElementById('device').hidden && !DEV.open"), 'Close closes it')
            g.page.click('#devBtn'); g.step(1); g.page.click('#devClose'); g.step(1)   # wide: the side panel covers the button; Close is the way out
            g.step(60)
            fr = g.ev("[DEV.frOn, Math.round(DEV.fr * 100) / 100, Math.round((camera.top + camera.bottom) * 1000) / 1000]")
            check(fr[0] is False and fr[2] == 0, f'after closing, the camera is centred again: {fr}')
            g.ev("deviceShow('home')"); g.step(60)
            fo = g.ev("[DEV.frOn, Math.round(DEV.fr * 100) / 100, Math.round((camera.top + camera.bottom) * 1000) / 1000]")
            if name == 'phone': check(fo[0] is True and fo[1] == 1 and fo[2] < 0, f'phone: the view eases so you stay above the sheet: {fo}')
            else: check(fo[0] is False and fo[2] == 0, f'wide: no reframing for the side panel: {fo}')
            g.ev("deviceClose()"); g.step(60)
            m1 = g.ev(MEM); g.ev("deviceShow('home')"); g.step(60); g.ev("deviceClose()"); g.step(60); m2 = g.ev(MEM)
            check(m1 == m2, f'opening again adds nothing (no leak): {m1} -> {m2}')
            ev = g.ev("__ev")
            check(ev == ['open', 'close', 'open', 'close', 'open', 'close', 'open', 'close'], f'deviceOn fires once per open and close: {ev}')
            # the arrival (0.35.21): locked until it's handed over (section 15's deviceLocked, section 21's flag), the first
            # switch-on once, Settling in (section 21's SETTLE) with Go there and "I know my way around" (introEnd).
            # Stand-ins when the build has no sections 15/21 for this; with them, their real state is set and put back
            g.ev("deviceClose()"); g.step(1)
            ar = g.ev("""(() => { const out = {}, real = typeof SETTLE !== 'undefined' && typeof introOn === 'function' && typeof deviceLocked === 'function';
              const keepIntro = SHIP.intro ? JSON.parse(JSON.stringify(SHIP.intro)) : undefined, keepBoot = SHIP.device.booted;
              const lock = on => { if (real) { SHIP.intro.on = true; SHIP.intro.ended = false; if (typeof introFlagSet === 'function') introFlagSet('intro.device', on ? null : true); } else window.deviceLocked = () => on; };
              if (!real) { SHIP.intro = { on: true, skipped: false, ended: false, settle: {} }; window.introOn = () => true; window.introEnd = () => { window.__ended = true; };
                window.SETTLE = [{ id: 'washed', title: 'Washed and fed', teacher: 'tomas', place: { deck: 4, room: 'Port washroom' } }, { id: 'eat', title: 'Eat with the crew', teacher: 'brennan', place: { deck: 3, room: 'Mess hall' } }, { id: 'friend', title: 'Make a friend', teacher: 'pell', place: null }]; }
              else { window.__ended = false; SHIP.intro.settle = {}; }
              lock(true); mailSend({ from: 'Stores', subject: 'Locked test', body: '.' }); deviceRefresh();
              document.getElementById('devBtn').click(); out.locked = [DEV.open, document.getElementById('devMail') ? document.getElementById('devMail').hidden : true];
              devTickMin = -1; deviceTick(); out.bootReset = SHIP.device.booted === false;
              lock(false); document.getElementById('devBtn').click(); out.boot = [DEV.open, DEV.app, document.getElementById('devBody').textContent.includes('Assigned to')];
              deviceClose(); document.getElementById('devBtn').click(); out.second = DEV.app;
              const L = SETTLE; SHIP.intro.settle = { [L[0].id]: 100 };
              out.listed = deviceApps().some(a => a.id === 'settle'); deviceShow('settle'); const t = document.getElementById('devBody').textContent;
              out.count = t.includes('1 of ' + L.length); out.done = t.includes('✓ ' + L[0].title);
              const go = [...document.querySelectorAll('#devBody .row button')].find(b => b.textContent === 'Go there'); out.go = !!go; if (go) { go.click(); out.goal = !!IX_GOAL; clearGoal(); }
              deviceShow('home'); out.home = (typeof DEVICE9_ON !== 'undefined' && DEVICE9_ON) ? deviceApps()[1].id === 'settle' && document.querySelector('#devBody .apps .app[data-app="settle"] span').textContent === 'Welcome' : document.getElementById('devBody').textContent.includes('Settling in: 1 of ' + L.length);
              if (real) { const endF = introEnd; window.__endCalls = 0; }
              deviceShow('settle'); const endB = () => [...document.querySelectorAll('#devBody .btns .act')].find(b => /way around|end the welcome/.test(b.textContent));
              endB().click(); out.firstTap = /end the welcome/.test(endB().textContent);
              deviceShow('home'); deviceShow('settle'); out.reset = /way around/.test(endB().textContent);   // 0.35.24: leaving clears the confirm
              endB().click(); endB().click();
              out.ended = real ? !!SHIP.intro.ended : !!window.__ended;
              SHIP.intro.settle = { all: 1 }; out.hiddenWhenAll = !deviceApps().some(a => a.id === 'settle');
              deviceShow('home');
              if (real) { SHIP.intro = keepIntro; } else { SHIP.intro = keepIntro; for (const k of ['deviceLocked', 'introOn', 'introEnd', 'SETTLE', '__ended']) delete window[k]; }
              SHIP.device.booted = keepBoot; SHIP.mail = SHIP.mail.filter(m => m.subject !== 'Locked test'); settleSure = false; return out; })()""")
            print('  arrival:', ar)
            check(ar.get('locked') == [False, True] and ar.get('bootReset') and ar.get('boot') == [True, 'boot', True] and ar.get('second') == 'home'
                  and ar.get('listed') and ar.get('count') and ar.get('done') and ar.get('go') and ar.get('goal') and ar.get('home')
                  and ar.get('firstTap') and ar.get('reset') and ar.get('ended') and ar.get('hiddenWhenAll'), f'the arrival: locked, the first switch-on once, Settling in, the end button: {ar}')
            # deviceChoose (0.35.23): a question in the panel's style (section 13's New game asks it); the choice's index, -1 for
            # Not now and for the ×; the panel goes
            ch = g.ev("""(() => { const got = [], q = { title: 'New game', text: 'How do you want to start?', choices: ['Arrive by shuttle (Sunday evening)', 'Skip to Monday morning'] };
              deviceChoose(q, k => got.push(k)); const p = document.getElementById('devDlg'), out = [!p.hidden, p.textContent.includes('How do you want to start?'), p.querySelectorAll('.btns .act').length];
              p.querySelectorAll('.btns .act')[1].click(); out.push(p.hidden);
              deviceChoose(q, k => got.push(k)); p.querySelectorAll('.btns .act')[2].click();
              deviceChoose(q, k => got.push(k)); p.querySelector('.x').click(); out.push(p.hidden, got.join(','), !DEV.choose); return out; })()""")
            check(ch == [True, True, 3, True, True, '1,-1,-1', True], f'deviceChoose: the question, a choice, Not now, the ×: {ch}')
            # 0.35.25 (reviewer 2): one panel for both. A question is refused while a meeting is up; a meeting drawn over a
            # question cancels it (-1) and keeps its own taps and ×
            cm = g.ev("""(() => { const got = [], taps = [], q = { title: 'New game', text: 'Start?', choices: ['A', 'B'] }, p = document.getElementById('devDlg');
              deviceDialogue({ title: 'Briefing', name: 'Chief', text: 'Gather round.', choices: null, i: 0, n: 1 }, k => taps.push(k === undefined ? 'next' : k));
              const out = [deviceChoose(q, k => got.push(k)), p.textContent.includes('Gather round.')];
              deviceDialogue(null); out.push(deviceChoose(q, k => got.push('q' + k)));
              deviceDialogue({ title: 'Briefing', name: 'Chief', text: 'Over here.', choices: null, i: 0, n: 1 }, k => taps.push(k === undefined ? 'next' : k));
              out.push(got.join(','), !DEV.choose, p.textContent.includes('Over here.')); p.querySelector('.next').click(); out.push(taps.join(','));
              deviceDialogue(null); out.push(p.hidden); return out; })()""")
            check(cm == [False, True, True, 'q-1', True, True, 'next', True], f'deviceChoose and meetings share the panel safely: {cm}')
            # Pillar 4 pages (0.35.22): the season on Home and the Calendar (section 18's seasonOf), reputation in the Record
            # (section 20's repView, words only), keepsakes in the Wallet (keepsakes), "Left the Dugnad" in the Roster
            # (movedOn; they leave the lists). Stand-ins without them; with them, section 20's own state is set and put back
            p4 = g.ev("""(() => { const out = {}, has = n => { try { return eval('typeof ' + n) === 'function'; } catch (e) { return false; } };
              const own = { season: has('seasonOf'), rep: has('repView'), keep: has('keepsakes'), moved: has('movedOn') };
              if (!own.season) window.seasonOf = d => ({ id: 'sowing', name: 'Sowing', day: d, week: Math.ceil(d / 7) });
              if (!own.rep) window.repView = () => ({ depts: [{ dept: 'works', band: 'known', name: 'They know your name' }, { dept: 'helm', band: 'new', name: 'New face' }],
                ship: { work: 'Work: steady', kindness: 'Kindness: kind', spirit: 'Spirit: cheerful' }, knownFor: ['fixing fans'], notes: [{ day: 3, from: 'Chief Calder', text: 'Good work on the scrubber.' }] });
              const keepSoc = own.keep || own.moved ? JSON.stringify({ k: SHIP.social.keepsakes || null, m: SHIP.social.moved || null }) : null;
              if (own.keep) (SHIP.social.keepsakes = SHIP.social.keepsakes || []).push({ from: 'tomas', what: 'a brass compass', day: 4 });
              else window.keepsakes = () => [{ from: 'tomas', what: 'a brass compass', day: 4, name: 'Tomas' }];
              if (own.moved) (SHIP.social.moved = SHIP.social.moved || []).push({ id: 'pell', day: 9 });
              else { window.movedOn = () => [{ id: 'pell', name: apptName('pell'), role: 'Works technician', day: 9, to: null }]; window.movedOff = id => id === 'pell'; }
              const sn = seasonOf(SHIP.time.day).name;
              deviceShow('home'); out.home = document.getElementById('devBody').textContent.includes('Season: ' + sn);
              deviceShow('calendar'); out.cal = (typeof DEVICE9_ON !== 'undefined' && DEVICE9_ON) || document.getElementById('devBody').textContent.includes('Season: ' + sn);
              deviceShow('record'); const r = document.getElementById('devBody').textContent; out.rep = r.includes('Reputation') && (own.rep || r.includes('They know your name') && r.includes('Known for: fixing fans'));
              deviceShow('wallet'); out.keep = document.getElementById('devBody').textContent.includes('A brass compass');
              deviceShow('roster'); const ro = document.getElementById('devBody').textContent; out.left = ro.includes('Left the Dugnad') && !rosterPeople().some(x => x.p.id === 'pell');
              if (keepSoc) { const k = JSON.parse(keepSoc); if (own.keep) { if (k.k) SHIP.social.keepsakes = k.k; else delete SHIP.social.keepsakes; } if (own.moved) { if (k.m) SHIP.social.moved = k.m; else delete SHIP.social.moved; } }
              for (const n of ['seasonOf', 'repView', 'keepsakes', 'movedOn', 'movedOff']) if (Object.prototype.hasOwnProperty.call(window, n)) delete window[n];
              // 0.35.24 (reviewer 2): rows with missing fields don't break the pages
              if (own.keep) (SHIP.social.keepsakes = SHIP.social.keepsakes || []).push({ from: 'tomas', day: null }); else window.keepsakes = () => [{ from: 'tomas', day: null }, null];
              if (own.moved) (SHIP.social.moved = SHIP.social.moved || []).push({ id: 'pell', day: null }); else window.movedOn = () => [{ id: 'pell', day: null }, null];
              deviceShow('wallet'); out.keepBad = !/failed to draw|Day null/.test(document.getElementById('devBody').textContent);   // 0.35.26: a null day isn't 'Day null'
              deviceShow('roster'); out.movedBad = !/failed to draw|Day null/.test(document.getElementById('devBody').textContent);
              if (keepSoc) { const k = JSON.parse(keepSoc); if (own.keep) { if (k.k) SHIP.social.keepsakes = k.k; else delete SHIP.social.keepsakes; } if (own.moved) { if (k.m) SHIP.social.moved = k.m; else delete SHIP.social.moved; } }
              for (const n of ['keepsakes', 'movedOn']) if (Object.prototype.hasOwnProperty.call(window, n)) delete window[n];
              deviceShow('home'); out.own = own; return out; })()""")
            print('  pillar 4 pages:', p4)
            check(all(p4.get(k) for k in ['home', 'cal', 'rep', 'keep', 'left', 'keepBad', 'movedBad']), f'season on Home and Calendar, reputation, keepsakes, Left the Dugnad: {p4}')
            if name == 'phone':
                # the top-left place and clock (0.35.34, 0.35.36, reviewer 2b): at widths 320-600 and landscape phones, every weekday
                # on days 1-365 and every room name aboard: the clock on one line, nothing under the buttons, above the Device button
                HUDCHK = """(() => { const keep = { day: SHIP.time.day, room: document.getElementById('room').textContent, deck: document.getElementById('deck').textContent }, bad = [];
                  const R = e => e.getBoundingClientRect(), hud = document.querySelector('.hud'), clock = document.getElementById('clock'), btn = document.getElementById('devBtn');
                  const btns = [...document.querySelectorAll('.controls button')].filter(b => b.offsetWidth).map(R);
                  const hits = () => { const h = R(hud); return btns.some(b => b.left < h.right && h.left < b.right && b.top < h.bottom && h.top < b.bottom) || h.bottom > R(btn).top; };
                  const days = []; for (const a of [1, 10, 100, 300, 359]) for (let k = 0; k < 7; k++) days.push(a + k);
                  for (const d of days) { SHIP.time.day = d; updateClock(); if (R(clock).height > 20 || clock.scrollWidth > clock.clientWidth + 1 || hits()) { bad.push('day ' + d + ': ' + clock.textContent); break; } }
                  SHIP.time.day = keep.day; updateClock();
                  const names = new Set(); for (const n of (typeof DECK_ORDER !== 'undefined' ? DECK_ORDER : Object.keys(DECKS).map(Number))) for (const k in DECKS[n].rooms || {}) { const r = DECKS[n].rooms[k]; if (r && r.name) names.add(r.name + '|' + n); }
                  for (const x of names) { const [nm, n] = x.split('|'); document.getElementById('room').textContent = nm; document.getElementById('deck').textContent = (typeof deckWord === 'function' ? deckWord(+n) : 'Deck ' + n) + ', CSV Dugnad';
                    if (hits()) { bad.push(nm); if (bad.length > 3) break; } }
                  document.getElementById('room').textContent = keep.room; document.getElementById('deck').textContent = keep.deck;
                  return { n: names.size, bad, clock: clock.textContent }; })()"""
                hud = {}
                for vw, vh in [(320, 640), (340, 700), (360, 740), (375, 667), (390, 844), (412, 915), (430, 932), (480, 800), (540, 900), (600, 900), (640, 960), (700, 1000), (720, 1100), (768, 1024), (601, 375), (667, 375), (740, 360), (844, 390), (900, 420), (900, 760), (1024, 600), (1280, 800)]:
                    g.page.set_viewport_size({'width': vw, 'height': vh}); g.step(1); r = g.ev(HUDCHK)
                    if r['bad']: hud[f'{vw}x{vh}'] = r['bad']
                g.page.set_viewport_size({'width': w, 'height': h}); g.step(1); g.ev("updateClock()")
                print('  HUD sweep (sizes with a problem):', hud or 'none')
                check(not hud, f'HUD: one-line clock, nothing under the buttons, above the Device button, at every size: {hud}')
            g.ev("deviceClose(); window.__opens = 0"); g.step(1)
            # never opens by itself (0.35.15, the user: "sometimes it just pops up"): a whole ship day of reminders, tips,
            # notices, an address, the meeting panel and an invitation, and a drag up from the bottom edge (the old swipe)
            g.ev("deviceClose()"); g.step(2)
            g.ev("""(() => { window.__opens = 0; deviceOn('open', () => { window.__opens++; });
              const D = SHIP.device, save = { day: SHIP.time.day, min: SHIP.time.min }, t0 = shipNow(); D.tipsSeen = {}; D.calendarRemind.on = true;
              D.appts.push({ id: 900, with: ['calder'], at: t0 + 600, len: 30, where: (apptPlaces()[0] || {}).id || 'x', kind: 'social', status: 'asked', by: 'calder' });
              D.appts.push({ id: 901, with: ['calder'], at: t0 + 300, len: 30, where: (apptPlaces()[0] || {}).id || 'x', kind: 'social', status: 'yes', by: null });
              for (let m = t0; m < t0 + 1440; m += 5) { SHIP.time.day = Math.floor(m / 1440) + 1; SHIP.time.min = m % 1440; devTickMin = -1; deviceTick(); device.refresh(); }
              tipShow('auto1', 'A tip.'); deviceNotify({ app: 'jobs', text: 'A job broke.', urgent: true }); deviceNotify({ app: 'mail', text: 'Mail.' });
              deviceAddress({ from: 'Captain', text: 'All hands.' }); deviceAddress(null);
              deviceDialogue({ title: 'Briefing', name: 'Chief', text: 'Gather round.', choices: null, i: 0, n: 1 }, () => {}); deviceDialogue(null);
              while (TIP_Q.length) tipDone(); D.appts = D.appts.filter(a => a.id < 900); D.tipsSeen = {};
              SHIP.time.day = save.day; SHIP.time.min = save.min; devTickMin = -1; devHeadsReset(); for (const k in DEV.notes) delete DEV.notes[k]; })()""")
            g.page.mouse.move(w / 2, h - 10); g.page.mouse.down(); g.page.mouse.move(w / 2, h - 200, steps=8); g.page.mouse.up(); g.step(2)
            self_open = g.ev("[window.__opens, DEV.open, document.getElementById('device').hidden]")
            check(self_open == [0, False, True], f'the device never opens by itself (a day of reminders, tips, notices, an address, a dialogue, an invitation; a drag up from the bottom): {self_open}')
            g.page.click('#devBtn'); g.step(1)
            check(g.ev("[window.__opens, DEV.open]") == [1, True], 'the Device button still opens it')
            g.ev("deviceClose()"); g.step(1)
            # the phone review (0.35.12): a drag over the ship leaves it open, a tap closes it; a swipe down on the bezel
            # closes it, its grip is 44px tall; an unchanged screen isn't rebuilt
            if name == 'phone':
                g.ev("deviceShow('home')"); g.step(2)
                bz = g.ev("(() => { const r = document.getElementById('devBez').getBoundingClientRect(); return [r.left + r.width / 2, r.top, r.bottom]; })()")
                pt = [w / 2, max(140, bz[1] - 120)]
                same = g.ev("(() => { const f = document.getElementById('devBody').firstChild; deviceRefresh(); deviceRefresh(); return document.getElementById('devBody').firstChild === f; })()")
                g.page.mouse.move(*pt); g.page.mouse.down(); g.page.mouse.move(pt[0] + 60, pt[1] + 40, steps=5); g.page.mouse.up(); g.step(1)
                drag = g.ev("DEV.open")
                g.page.mouse.click(*pt); g.step(1)
                tapped = g.ev("!DEV.open")
                g.ev("deviceShow('home')"); g.step(2)
                grip = g.ev(f"(() => {{ const e = document.elementFromPoint({bz[0]}, {bz[1]} - 12); return !!(e && e.closest('#devBez')); }})()")
                g.page.mouse.move(bz[0], bz[1] + 8); g.page.mouse.down(); g.page.mouse.move(bz[0], bz[1] + 90, steps=5); g.page.mouse.up(); g.step(1)
                swiped = g.ev("!DEV.open")
                check([same, drag, tapped, grip, swiped] == [True] * 5, f'phone: no rebuild when unchanged, a drag leaves it open, a tap closes it, the grip reaches 44px, a swipe down closes it: {[same, drag, tapped, grip, swiped]}')
            # the user's playtest notes, patch 0.92.3 (FX4). #20: a long job's work meter stays on screen with the device open, never
            # over it (it was hidden while the device was open); on a phone above the device, on a wide screen beside it
            mt = g.ev("""(() => { const st = document.createElement('style'); st.textContent = '#needStrip:not([hidden]){display:flex!important}'; document.head.appendChild(st);
              const kA = ACT, kP = actProgress; ACT = { x: player.obj.position.x, y: 0, z: player.obj.position.z }; actProgress = () => ({ title: 'Repairing', frac: .3, left: 20 });
              const out = {}; try { deviceClose(); actBar(); const b = document.getElementById('actBar'); out.closed = !b.hidden;
                deviceShow('mail'); actBar(); const r = b.getBoundingClientRect(), d = document.getElementById('device').getBoundingClientRect();
                out.open = !b.hidden; out.over = r.right > d.left && r.left < d.right && r.bottom > d.top && r.top < d.bottom; out.onScreen = r.top >= 0 && r.bottom <= innerHeight && r.right <= innerWidth; out.w = Math.round(r.width); }
              finally { ACT = kA; actProgress = kP; deviceClose(); actBar(); st.remove(); }
              return out; })()""")
            print('  the work meter with the device open:', mt)
            check(mt['closed'] and mt['open'] and not mt['over'] and mt['onScreen'] and mt['w'] > 40, f'the work meter shows with the device open, on screen and never over the device (0.92.3 #20): {mt}')
            # #12: Name on the beam's heads-up 25 minutes before (other heads-ups keep the setting's 15), on shift too, "at the end of shift in the Works department"
            bm = g.ev("""(() => { const save = { day: SHIP.time.day, min: SHIP.time.min }, out = { day: null };
              for (let d = 1; d <= 21 && out.day === null; d++) { const x = devDay(d).find(x => x.kind === 'tradition' && /^name-on-the-beam/.test(x.tkind || '')); if (x) out.day = [d, x.from]; }
              const kb = devHuBusy; devHuBusy = () => false;   // a tip waiting on this page would hold the strip back (it waits its turn in play)
              try { if (out.day) { const [d, at] = out.day, look = m => { SHIP.time.day = d; SHIP.time.min = at - m; devHeadsReset(); devTickMin = -1; deviceTick(); const h = document.getElementById('devHu'); return h && !h.hidden ? h.textContent : ''; };
                out.at26 = look(26); out.at25 = look(25); } } finally { devHuBusy = kb; }
              SHIP.time.day = save.day; SHIP.time.min = save.min; devHeadsReset(); devTickMin = -1; return out; })()""")
            print('  Name on the beam heads-up:', bm)
            check(bm['day'] and 'Name on the beam' not in bm['at26'] and 'Name on the beam starts at the end of shift in the Works department' in bm['at25'], f"Name on the beam's heads-up 25 minutes before, at the end of shift in the Works department (0.92.3 #12): {bm}")
            # #14: "Tracked" is now the Schedule tracker wherever you see it; #2: the bump line "Mind out" is gone, the others stay
            nm = g.ev("""({ app: DEVICE_APPS.get('tracked') && DEVICE_APPS.get('tracked').title, head: (document.getElementById('trkT') || {}).textContent, btn: document.getElementById('trkBtn').getAttribute('aria-label'), btnText: document.getElementById('trkBtn').textContent.trim(),
              view: (DEVICE_APPS.get('tracked').view() || {}).title, pad: typeof PAD_SET_ACTS !== 'undefined' ? (PAD_SET_ACTS.find(a => a[0] === 'view') || [])[1] : 'Schedule tracker', words: SHUFFLE_WORDS.slice() })""")
            print('  names:', nm)
            check(nm['app'] == nm['head'] == nm['view'] == nm['pad'] == 'Schedule tracker' and nm['btn'].startswith('Schedule tracker') and nm['btnText'] == 'Schedule tracker', f'"Tracked" renamed the Schedule tracker (0.92.3 #14): {nm}')
            # the lift's badge stays inside its deck button on a 320 px phone (RV11: it ran 27 px past it); it says "→ Tracked" (0.92.6 #12, the user's)
            g.page.set_viewport_size({'width': 320, 'height': 640}); g.step(2)
            lb = g.ev("""(() => { const keep = IX_GOAL; setGoal({ deck: deckDef.num === 3 ? 4 : 3, room: 'M', label: 'the check' }); openLiftPanel();
              const e = document.querySelector('.lift .deckbtn.goal em'), out = e ? (r => { const p = e.closest('.deckbtn').getBoundingClientRect(); return { em: Math.round(r.right), btn: Math.round(p.right), text: e.textContent }; })(e.getBoundingClientRect()) : null;
              const L = document.getElementById('lift'); if (L) L.hidden = true; clearGoal(); if (keep) setGoal(keep); return out; })()""")
            g.page.set_viewport_size({'width': w, 'height': h}); g.step(2)
            print('  the lift badge at 320 px:', lb)
            check(lb and lb['em'] <= lb['btn'] and lb['text'] == '→ Tracked', f'the lift\'s "→ Tracked" badge (0.92.6 #12) fits inside its deck button at 320 px (0.92.3 #14, RV11): {lb}')
            check(not any('mind out' in w.lower() for w in nm['words']) and len(nm['words']) == 4, f'the bump line "Mind out" removed, the others kept (0.92.3 #2): {nm["words"]}')
            if D9:   # the nine-app device (DEVICE9_ON): Today's two parts, old ids, badges, Back, and the pages that moved
                n9 = g.ev("""(() => { const o = {}, body = () => document.getElementById('devBody'), txt = () => body().textContent, head = () => document.getElementById('devT').textContent,
                  btn = t => [...body().querySelectorAll('button')].find(b => b.textContent === t || b.querySelector('.rt') && b.querySelector('.rt').textContent === t),
                  bar = () => [...body().querySelector('.btns').querySelectorAll('button')].map(b => b.textContent), tile = id => document.querySelector('#devBody .app[data-app="' + id + '"] b');
                  while (TIP_Q.length) tipDone(); clearGoal(); const R = SHIP.device.calendarRemind, d0 = SHIP.time.day; R.on = true; apptDraft = null; schedDay = null; DEV.notes = {};
                  deviceShow('home'); deviceShow('today'); o.today = [DEV.app, head()]; o.bar = bar(); o.days = body().querySelectorAll('.btns')[1].querySelectorAll('button').length;
                  deviceShow('calendar'); o.cal = DEV.app; deviceShow('tracked'); o.trk = DEV.app;
                  const it = trkItems().find(x => x.sec === 'on' && !x.later && x.goal), row = () => it && [...body().querySelectorAll('button.row')].find(b => DEVICE_SKIN.actOf(b).arg === it.key);
                  if (row()) { row().click(); o.goal = !!(IX_GOAL && IX_GOAL.trk === it.key); o.shut = !DEV.open; deviceShow('schedule'); o.says = /Tracking|The arrow points here/.test(txt()); row().click(); o.stop = !IX_GOAL && DEV.open; }
                  let d = d0 + 1, x = null; for (; d < d0 + 7 && !x; d++) x = devDay(d).find(q => q.kind === 'tradition' && !/^appt-/.test(q.tkind || '')); d--;
                  if (x) { const k = x.tkind, rb = () => [...body().querySelectorAll('.btns button')].find(b => { const a = DEVICE_SKIN.actOf(b); return a && a.do === 'remind' && a.arg === k; });
                    delete R.per[k]; deviceShow('schedule'); deviceDo({ app: 'schedule', do: 'day', arg: d }); o.dayHead = [...body().querySelectorAll('p.head')].some(p => p.textContent.includes(d === d0 + 1 ? 'Tomorrow' : 'Day ' + d)); o.rem = [rb() && rb().textContent];
                    rb().click(); o.rem.push(R.per[k], rb().textContent, txt().includes('no reminder')); rb().click(); o.rem.push(R.per[k], txt().includes('remind me, even on shift')); rb().click(); o.rem.push(R.per[k]); delete R.per[k];
                    o.bars = !!body().querySelector('.tl'); o.foot = [...body().querySelectorAll('.btns')].pop().textContent;
                    btn('Make an appointment').click(); o.draft = [DEV.app, !!apptDraft && apptDraft.day === d, head()]; deviceDo({ app: 'appointments', do: 'cancel' }); }
                  const who = apptPeople()[0].id, pl = apptPlaces()[0], at = d0 * 1440 + 1080, keep = SHIP.device.appts.slice();
                  SHIP.device.appts.push({ id: 9001, with: [who], at, len: 30, where: pl.id, kind: 'invite', status: 'asked', by: who });
                  deviceShow('home'); o.badge = (tile('today') || {}).textContent; deviceShow('appointments'); o.barN = bar()[1]; o.heads = [...body().querySelectorAll('p.head')].map(p => p.textContent);
                  o.wait = txt().includes(apptName(who)) && !!btn('Accept') && !!btn('Decline'); btn('Accept').click(); o.booked = SHIP.device.appts.find(a => a.id === 9001).status === 'yes' && !!btn('Cancel it') && bar()[1] === 'Appointments';
                  const made = apptAdd({ id: 'check9', with: [who], at: at + 120, len: 30, where: pl.deck + '|' + pl.room, kind: 'checkup', status: 'yes', by: who, title: 'Health check' });
                  deviceRefresh(); o.ship = !!made && txt().includes('Health check') && txt().includes('booked for you') && [...body().querySelectorAll('button')].filter(b => b.textContent === 'Cancel it').length === 1;
                  deviceShow('schedule'); deviceDo({ app: 'schedule', do: 'day', arg: d0 + 1 }); const rows = [...body().querySelectorAll('.row')].map(r => r.textContent);
                  o.onDay = [rows.some(r => /booked$/.test(r) && !/Health check/.test(r)), rows.some(r => /Health check/.test(r) && /booked for you/.test(r))];
                  SHIP.device.appts = keep; schedDay = null;
                  DEV.notes = {}; deviceShow('home'); const b0 = (tile('today') || {}).textContent; deviceNotify({ app: 'calendar', text: 'x', urgent: false }); deviceNotify({ app: 'appointments', text: 'x', urgent: false }); deviceRefresh();
                  o.notes = [b0 || null, (tile('today') || {}).textContent]; deviceShow('appointments'); deviceShow('home'); o.notes.push((tile('today') || {}).textContent); deviceShow('calendar'); deviceShow('home'); o.notes.push(!!tile('today'));
                  o.titles = ['calendar', 'roster', 'memos', 'works', 'maps', 'settle', 'wallet'].map(id => dev9Name(DEVICE_APPS.get(dev9Tile(id)), true));
                  deviceShow('tiles'); document.getElementById('devBack').click(); o.back = [DEV.app]; deviceShow('padsettings'); document.getElementById('devBack').click(); o.back.push(DEV.app); deviceShow('ship'); document.getElementById('devBack').click(); o.back.push(DEV.app);
                  deviceShow('me'); o.me = [DEV.app, bar()]; deviceShow('wallet'); o.carry = [DEV.app === (DEVICE_APPS.has('pockets') ? 'pockets' : 'wallet'), /credits/.test(txt()), head()];
                  deviceShow('record'); o.story = [head(), txt().includes('Reputation'), !txt().includes('Jobs on the recent record') && !txt().includes('No jobs on your record')];
                  deviceShow('work'); o.work = [DEV.app, head(), txt().includes('On your record') || dev9Parts('work').includes('works')];
                  deviceShow('maps'); o.quick = [head(), txt().includes('Quick places'), !!btn('Your bunk')]; btn('Your bunk').click(); o.quick.push(!!IX_GOAL && IX_GOAL.trk === 'place:bed', !DEV.open); clearGoal();
                  deviceShow('hobbies'); o.free = [head(), !!btn('Tiles'), !!btn('Read') || body().querySelectorAll('button.row').length >= 5, !txt().includes('With your own things'), txt().includes('crew store')]; btn('Tiles').click(); o.free.push(DEV.app);
                  deviceShow('people'); o.people = [DEV.app, bar()]; deviceShow('roster'); o.people.push(head(), !btn('Everyone'), txt().includes('Command') || txt().includes('Works'));
                  deviceShow('inbox'); o.inbox = [DEV.app, bar().map(s => s.replace(/ \\(.*/, ''))]; deviceShow('memos'); o.inbox.push(!!btn('New note')); deviceShow('ship'); o.inbox.push(!txt().includes('Around you') && txt().includes('Systems'));
                  deviceShow('home'); o.home = [...body().querySelectorAll('p')].length >= 3 && !txt().includes('Settling in:'); return o; })()""")
                print('  nine-app device:', n9)
                check(n9['today'] == ['schedule', 'Today'] and n9['bar'] == ['Schedule', 'Appointments'] and n9['days'] == 7, f'nine: Today opens on the Schedule, two parts, seven days: {n9["today"]} {n9["bar"]} {n9["days"]}')
                check(n9['cal'] == 'schedule' and n9['trk'] == 'schedule', f'nine: the old Calendar and tracker ids open Today\'s Schedule: {n9["cal"]} {n9["trk"]}')
                check('goal' not in n9 or (n9['goal'] and n9['shut'] and n9['says'] and n9['stop']), f'nine: a row today leads the arrow (the device closes), says so, and a second tap stops: {n9}')
                check('rem' in n9 and n9['dayHead'] and n9['rem'] == ["Don't remind me", False, 'Remind me', True, True, True, False] and n9['bars'] and 'Make an appointment' in n9['foot'], f'nine: a later day, the reminder\'s three states, the time bar, the foot: {n9.get("rem")} {n9.get("foot")}')
                check(n9.get('draft') == ['appointments', True, 'New appointment'], f'nine: Make an appointment opens the form on that day: {n9.get("draft")}')
                check(n9['badge'] == '1' and n9['barN'] == 'Appointments (1 waiting)' and n9['heads'][:2] == ['Waiting for your answer', 'Booked'] and n9['wait'] and n9['booked'], f'nine: an invitation waits (badge, the button, Accept and Decline), then is booked with Cancel it: {n9["badge"]} {n9["barN"]} {n9["heads"]}')
                check(n9['ship'] and n9['onDay'] == [True, True], f'nine: a ship-made appointment is "booked for you" with no Cancel; both are on that day\'s Schedule: {n9["ship"]} {n9["onDay"]}')
                check(n9['notes'] == [None, '2', '1', False], f'nine: badges sent to calendar and appointments show on Today and clear page by page: {n9["notes"]}')
                check(n9['titles'] == ['Today', 'People', 'Inbox', 'Work', 'Map', 'Welcome aboard', 'Me'], f'nine: a pop-up is titled by its tile: {n9["titles"]}')
                check(n9['back'] == ['hobbies', 'settings', 'home'], f'nine: Back from Tiles and Controller returns to the app, from a part to Home: {n9["back"]}')
                check(n9['me'] == ['needs', ['Needs', 'Carrying', 'My story']] and n9['carry'] == [True, True, 'Me'] and n9['story'] == ['Me', True, True], f'nine: Me: {n9["me"]} {n9["carry"]} {n9["story"]}')
                check(n9['work'] == ['jobs', 'Work', True], f'nine: Work opens on the job, with the record\'s job history: {n9["work"]}')
                check(n9['quick'] == ['Map', True, True, True, True], f'nine: Map\'s quick places, a tap leads the arrow: {n9["quick"]}')
                check(n9['free'] == ['Free time', True, True, True, True, 'tiles'], f'nine: Free time is one list, Tiles opens its page: {n9["free"]}')
                check(n9['people'] == ['crew', ['People I know', 'Full crew roster'], 'People', True, True], f'nine: People: {n9["people"]}')
                check(n9['inbox'] == ['mail', ['Mail', 'Ship news', 'Notes'], True, True] and n9['home'], f'nine: Inbox: {n9["inbox"]}; Home: {n9["home"]}')
            errs = g.ev("DEV.errors")
            check(not errs, f'no app errors: {errs}')
            check(not g.errors, f'no page errors: {g.errors[:5]}')
            g.close()
        newgame(pw, path)
    print('device_check:', 'OK' if ok else 'FAILED')
    return ok

if __name__ == '__main__':
    sys.exit(0 if run(sys.argv[1]) else 1)
