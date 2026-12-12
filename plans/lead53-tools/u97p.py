import sys, pathlib, json
exec(pathlib.Path('/tmp/claude-0/s/159500384578/scratchpad/u/cadet_test.py').read_text().split("a, shots = run(")[0])
with sync_playwright() as pw:
    g = Game(pw, sys.argv[1], w=390, h=844)
    g.ev('CLOTHES_ON = true'); g.ev('newGameStart(true)'); g.step(5)
    g.page.fill('form input[maxlength="24"]', 'Sam'); g.page.click('form button'); g.step(5)
    g.ev("introFlagSet('intro.device'); SHIP.device.booted = true")
    st = lambda: g.ev("JSON.stringify({ t: clockText().slice(-5), d: SHIP.time.day, seen: Object.keys(SHIP.device.tipsSeen).filter(k => /trk|trad|need97|devwork/.test(k)), q: TIP_Q.map(x => x.id), glow: trkBtn.classList.contains('trkglow'), point: !!document.getElementById('trkPoint'), low: document.body.classList.contains('tiplow'), tip: (r => r ? [Math.round(r.top), Math.round(r.bottom)] : null)(pointTip()), goal: IX_GOAL && IX_GOAL.label })")
    clear = "(() => { if (DEV.choose) { const b = [...document.querySelectorAll('button')].find(x => /not now|close|later/i.test(x.textContent) && x.offsetWidth); if (b) b.click(); } })()"
    g.ev("skipTo(introAbs(0, 19*60+50))"); g.step(60); g.ev(clear); g.step(20)
    g.ev("skipTo(introAbs(0, 20*60+35))")
    for k in range(30):
        g.step(30); g.ev(clear); g.ev("while (TIP_Q.length && !/trk/.test(TIP_Q[0].id)) tipDone()")
        if g.ev("!!SHIP.device.tipsSeen['t:n0trk1']"): break
    g.ev("while (TIP_Q.length && !/trk/.test(TIP_Q[0].id)) tipDone()"); g.step(30)
    print('NIGHT', st()); print('  text', g.ev("JSON.stringify(TIP_Q.map(x => x.text))")); g.shot('u97_night.png')
    g.ev('trkOpen()'); g.step(30); g.shot('u97_night_open.png'); print('  opened', st()); g.ev('trkClose()'); g.ev('tipDone()'); g.step(40); print('  after', st())
    g.ev("skipTo(introAbs(1, 7*60+50))"); g.ev("SHIP.player.needs.hunger = 85")
    for k in range(40):
        g.step(30); g.ev(clear)
        if g.ev("!!SHIP.device.tipsSeen['t:d1trk']"): break
        g.ev("while (TIP_Q.length && !/trk/.test(TIP_Q[0].id)) tipDone()")
    g.step(30); print('MORNING', st()); print('  text', g.ev("JSON.stringify(TIP_Q.map(x => x.text))")); g.shot('u97_d1.png')
    g.ev('tipDone()'); g.step(40); print('  card 2', st(), g.ev("JSON.stringify(TIP_Q.map(x => x.text))")); g.ev('tipDone()'); g.step(40); print('  after cards', st())
    g.ev('trkOpen()'); g.step(30); print('  opened', st()); g.ev('trkClose()')
    # day 2 reminder
    g.ev("skipTo(introAbs(2, 6*60+30))"); g.ev("SHIP.player.needs.hunger = 85; POP.tip = POP.card = POP.warn = -1e9")
    for k in range(60):
        g.step(30); g.ev(clear)
        if g.ev("!!SHIP.device.tipsSeen['t:997trk']"): break
        g.ev("while (TIP_Q.length && !/997trk/.test(TIP_Q[0].id)) tipDone()")
    g.step(40); print('DAY 2', st(), g.ev("JSON.stringify(TIP_Q.map(x => x.text))")); g.shot('u97_d2.png')
    g.ev('trkOpen()'); g.step(30); print('  opened', st(), g.ev("SHIP.intro.done['d2trk:open']")); g.ev('trkClose()')
    g.ev('tipDone()'); g.ev('clearGoal()'); g.step(20)
    # needs: open the list and tap Fun, twice
    g.ev("while (TIP_Q.length) tipDone()")
    r = g.ev("(() => { const el = needStrip(); if (SHIP.player.stripFold) stripFold(false); el.classList.add('open'); STRIP_SIG = ''; return true; })()"); g.step(20); g.shot('u97_needs.png')
    for k in ('hygiene', 'energy', 'hygiene'):
        g.ev("needStrip().classList.add('open')"); g.step(5)
        g.ev("needStrip().querySelector('.ns[data-k=%s]').click()" % k); g.step(20)
        print('NEED tap', k, g.ev("JSON.stringify({ goal: IX_GOAL && IX_GOAL.label, ng: NEED_GOAL, toast: document.getElementById('tx').textContent, open: needStrip().classList.contains('open') })"))
    g.step(120); print('  still there after 120 frames:', g.ev("IX_GOAL && IX_GOAL.label"))
    g.ev("needStrip().classList.add('open')"); g.ev("needStrip().querySelector('.ns[data-k=energy]').click()"); g.step(10); print('  energy again:', g.ev("JSON.stringify([IX_GOAL && IX_GOAL.label, document.getElementById('tx').textContent])"))
    # the need tip
    g.ev("SHIP.player.needs.leisure = 40; POP.tip = POP.card = POP.warn = -1e9")
    for k in range(30):
        g.step(30); g.ev(clear)
        if g.ev("!!SHIP.device.tipsSeen['t:need97']"): break
    print('NEED TIP', st(), g.ev("JSON.stringify(TIP_Q.map(x => x.text))")); g.shot('u97_needtip.png'); g.ev("while (TIP_Q.length) tipDone()")
    print('errors', [e for e in g.errors if 'GPU stall' not in e][:5])
    g.close()
