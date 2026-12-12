import sys, pathlib, json, re, time
src = pathlib.Path('/tmp/claude-0/s/159500384578/scratchpad/u/intro_check.py').read_text()
WALK_TICK = re.search(r'WALK_TICK = r"""(.*?)"""', src, re.S).group(1).replace("if (DIALOGUE) { const l = DIALOGUE.queue[DIALOGUE.i]; if (l && l.choice) dialogueChoose(1); else dialogueNext(); act = 'talk'; }", "if (DIALOGUE) { act = 'talk'; }")
exec(pathlib.Path('/tmp/claude-0/s/159500384578/scratchpad/u/cadet_test.py').read_text().split("a, shots = run(")[0])
ST = "JSON.stringify({ t: clockText().slice(-5), step: SHIP.intro.step, dlg: DIALOGUE && DIALOGUE.id, cls: (document.getElementById('devDlg') || {}).className, box: SHIP.intro.done['dlg97:box'], pt: (document.getElementById('dlg97Point') || {}).textContent || null, btn: (b => b ? b.textContent : null)(document.querySelector('#devDlg .act')) })"
with sync_playwright() as pw:
    g = Game(pw, sys.argv[1], w=390, h=844)
    g.ev("(() => { window.__said = []; const old = bubbleSay; bubbleSay = function (h, text, s) { window.__said.push([clockText().slice(-5), SHIP.intro.step, text.slice(0, 50)]); return old.apply(this, arguments); }; return true; })()")
    g.ev('CLOTHES_ON = true'); g.ev('newGameStart(true)'); g.step(5)
    g.page.fill('form input[maxlength="24"]', 'Sam'); g.page.click('form button'); g.step(5)
    for k in range(500):
        g.step(20); g.page.evaluate('([s, m]) => window.__sc(s)(m)', [WALK_TICK, 'follow'])
        if g.ev('!!DIALOGUE'): break
    time.sleep(1); g.step(5); print('first box', g.ev(ST))
    for j in range(9):
        g.step(200); print('   ', g.ev("JSON.stringify([clockText().slice(-5), SHIP.time.min, DIALOGUE && DIALOGUE.id, INTRO_UI.dlg97 && INTRO_UI.dlg97.slice(0, 3), SHIP.intro.step, INTRO_UI.meet.map(x => x.id)])"))
    print('30 s of play later (box must still be up, clock held)', g.ev(ST)); raise SystemExit
    DV = "JSON.stringify({ t: clockText().slice(-5), step: SHIP.intro.step, given: introFlag('intro.device'), locked: deviceLocked(), glow: document.getElementById('devBtn').classList.contains('devglow'), open: DEV.open, hs: SHIP.intro.done['hand:start'], he: SHIP.intro.done['hand:end'], label: document.querySelector('#devBtn span').textContent, goal: IX_GOAL && IX_GOAL.label, dlg: DIALOGUE && DIALOGUE.id })"
    WT2 = WALK_TICK
    seen = set()
    for k in range(900):
        g.step(20)
        if g.ev('!!DIALOGUE'): g.ev('(() => { const l = DIALOGUE.queue[DIALOGUE.i]; if (l && l.choice) dialogueChoose(1); else dialogueNext(); })()')
        r = g.page.evaluate('([s, m]) => window.__sc(s)(m)', [WT2.replace("if ((window.__handRead = (window.__handRead || 0) + 1) > 3) deviceClose();", "window.__handRead = (window.__handRead || 0) + 1; if (window.__handRead === 2) window.__tapLocked = 1; if (window.__handRead > 6) deviceClose();"), 'follow'])
        d = json.loads(g.ev(DV)); key = (d['given'], d['locked'], d['glow'], d['open'], d.get('he') is not None, d['step'])
        if key not in seen: seen.add(key); print('  ', d)
        if d['step'] in ('servery', 'table'): break
    print('said in the cabin:', len([x for x in g.ev('window.__said') if x[1] in ('device', 'toMess')]))
    print('errors', [e for e in g.errors if 'GPU stall' not in e][:5])
    g.close()
