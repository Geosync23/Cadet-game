import sys, pathlib, json, re
src = pathlib.Path('/tmp/claude-0/s/159500384578/scratchpad/r/intro_check.py').read_text()
WALK_TICK = re.search(r'WALK_TICK = r"""(.*?)"""', src, re.S).group(1)
exec(pathlib.Path('/tmp/claude-0/s/159500384578/scratchpad/r/cadet_test.py').read_text().split("a, shots = run(")[0])
when = sys.argv[2]   # hand | walk | dinner
who = sys.argv[3] if len(sys.argv) > 3 else 'esc'
TAP = """((who) => { const a = DECK_CREW.find(x => x.p && x.p.id === (who === 'esc' ? INTRO_ESCORT : who)); if (!a) return 'not here'; const r = tapCrew(0, 0, a); return JSON.stringify({ r, chat: typeof CHAT !== 'undefined' && CHAT ? { far: !!CHAT.far, p: CHAT.p.id } : null, toast: document.getElementById('toast').classList.contains('show') ? document.getElementById('tt').textContent + ': ' + document.getElementById('tx').textContent.slice(0, 60) : null, dlg: DIALOGUE && DIALOGUE.id }); })"""
ST = "JSON.stringify({ t: clockText().slice(-5), step: SHIP.intro.step, hs: SHIP.intro.done['hand:start'], he: SHIP.intro.done['hand:end'], dev: introFlag('intro.device'), chat: typeof CHAT !== 'undefined' && CHAT ? CHAT.p.id : null, dlg: DIALOGUE && DIALOGUE.id, act: ACT && ACT.kind, said: window.__said.length, missed: SHIP.intro.missed })"
with sync_playwright() as pw:
    g = Game(pw, sys.argv[1], w=390, h=844)
    g.ev("(() => { window.__said = []; const old = bubbleSay; bubbleSay = function (h, text, s) { window.__said.push([clockText().slice(-5), SHIP.intro.step, text.slice(0, 70)]); return old.apply(this, arguments); }; return true; })()")
    g.ev('CLOTHES_ON = true'); g.ev('newGameStart(true)'); g.step(5)
    g.page.fill('form input[maxlength="24"]', 'Sam'); g.page.click('form button'); g.step(5)
    tapped = 0; seen = {}
    for k in range(700):
        g.step(20)
        r = g.page.evaluate('([s, m]) => window.__sc(s)(m)', [WALK_TICK, 'follow'])
        s = json.loads(g.ev(ST))
        trig = (when == 'hand' and s.get('hs') is not None and s.get('he') is None and s['said'] and any(x[1] in ('device','toMess') for x in g.ev('window.__said')[-1:])) or (when == 'walk' and s['step'] == 'works') or (when == 'dinner' and s['dlg'] and 'introDinner' in s['dlg']) or (when == 'bunk' and s['step'] == 'bunk' and s['dlg'])
        if when == 'spam' and k % 2 == 0:
            r2 = g.ev("(() => { const out = []; for (const a of DECK_CREW.filter(x => x.p).sort((x, y) => (y.p.id === INTRO_ESCORT) - (x.p.id === INTRO_ESCORT) || Math.hypot(x.x - player.obj.position.x, x.z - player.obj.position.z) - Math.hypot(y.x - player.obj.position.x, y.z - player.obj.position.z)).slice(0, 2)) { const v = new THREE.Vector3(a.x, a.y + 1, a.z).project(camera); const cx = (v.x + 1) / 2 * innerWidth, cy = (1 - v.y) / 2 * innerHeight; const d0 = DIALOGUE && DIALOGUE.id; document.getElementById('toast').classList.remove('show'); tap(cx, cy); out.push([a.p.id, soc96Locked(), CHAT ? CHAT.p.id : null, document.getElementById('toast').classList.contains('show') ? document.getElementById('tt').textContent : null, d0, DIALOGUE && DIALOGUE.id]); if (CHAT) chatClose(); } return out; })()")
            for o in (r2 or []):
                key = (s['step'], o[1], bool(o[2] or o[3]), o[4] != o[5])
                if key not in seen: seen[key] = [s['t'], o]; print('tap', s['t'], s['step'], 'locked' if o[1] else 'open', o)
                if o[1] and (o[2] or o[3]): print('  PROBLEM: a card while locked', o)
                if o[4] != o[5]: print('  PROBLEM: the conversation panel changed on a tap', o)
        if trig and tapped < 3 and k % 4 == 0:
            tapped += 1; n0 = len(g.ev('window.__said'))
            print('BEFORE', s); print('TAP', who, g.page.evaluate('([s, m]) => window.__sc(s)(m)', [TAP, who]))
            for j in range(6):
                g.step(30); print('   ', g.ev(ST))
            if tapped == 1: g.shot(f'tap_{when}_{who}.png')
            g.ev("typeof chatClose === 'function' && CHAT && chatClose()")
        if s['step'] in ('servery',) and when in ('hand','walk','bunk'): break
        if s['step'] in (None,) or (s['step'] in ('tomas','night') and k % 2): break
    print('END', g.ev(ST))
    for x in g.ev('window.__said'):
        if x[1] in ('bunk','device', 'toMess', 'stow'): print('  said', x)
    print('errors', [e for e in g.errors if 'GPU stall' not in e][:5])
    g.close()
