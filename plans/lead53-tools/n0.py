import sys, pathlib, json
exec(pathlib.Path('cadet_test.py').read_text().split("a, shots = run(")[0])
mode = sys.argv[2]
with sync_playwright() as pw:
    g = Game(pw, sys.argv[1], w=390, h=844)
    g.ev('CLOTHES_ON = true'); g.ev('newGameStart(true)'); g.step(5)
    g.page.fill('form input[maxlength="24"]', 'Sam'); g.page.click('form button'); g.step(5)
    g.ev("introFlagSet('intro.device'); SHIP.device.booted = true")
    st = lambda: g.ev("JSON.stringify({ t: clockText().slice(-5), d: SHIP.time.day, free: SHIP.intro.done.free, seen: Object.keys(SHIP.device.tipsSeen).filter(k => /trk|trad/.test(k)), q: TIP_Q.map(x => x.id), glow: trkBtn.classList.contains('trkglow'), btn: !trkBtn.hidden && trkBtn.offsetWidth })")
    clear = "(() => { if (DEV.choose) { const b = [...document.querySelectorAll('button')].find(x => /not now|close|later/i.test(x.textContent) && x.offsetWidth); if (b) b.click(); } })()"
    g.ev("skipTo(introAbs(0, 19*60+50))"); g.step(60); g.ev(clear); g.step(20)
    print('19:50', st())
    if mode == 'call':
        g.ev("SHIP.social.stories.home = SHIP.social.stories.home || JSON.parse(JSON.stringify(HOME_NONE)); SHIP.social.stories.home.call = Math.floor(shipNow() / 1440) + 1"); print('called', g.ev('homeCalledToday()'))
    else:
        g.ev("skipTo(introAbs(0, 20*60+35))")
    for k in range(20):
        g.step(30)
        if g.ev("!!SHIP.device.tipsSeen['t:n0trk1']"): break
    print('after', st()); g.step(20); g.shot('n0_tip1.png')
    print('cards:', g.ev("JSON.stringify(TIP_Q.map(x => x.text))"))
    print('tomorrow in tracker:', g.ev("JSON.stringify((typeof trkItems === 'function' ? trkItems() : []).map(x => [x.title, x.sub || x.when || '']).slice(0, 12))"))
    g.ev("while (TIP_Q.length && !/trk/.test(TIP_Q[0].id)) tipDone()"); g.step(30); print("  n0 showing", g.ev("JSON.stringify(TIP_Q.map(x => x.id))")); g.ev("tipDone()"); g.step(30); print("  n0 showing", g.ev("JSON.stringify(TIP_Q.map(x => x.id))")); g.shot("n0_tip2.png"); g.ev("tipDone()"); g.step(30)
    print('tips done', st())
    g.ev('trkOpen()'); g.step(30); g.shot('n0_trk.png'); print('tracker opened', st(), g.ev("SHIP.intro.done['n0trk:open']")); g.ev('trkClose()'); g.step(20)
    # the first morning
    g.ev("skipTo(introAbs(1, 6*60+10))"); g.step(40)
    print('day 1 schedule:', g.ev("JSON.stringify(trkItems().map(x => [x.title, x.sub || '']).slice(0, 10))"))
    g.ev("skipTo(introAbs(1, 7*60+50))"); g.ev("SHIP.player.needs.hunger = 85")
    for k in range(40):
        g.step(30); g.ev(clear)
        if g.ev("!!SHIP.device.tipsSeen['t:d1trk']"): break
        g.ev("while (TIP_Q.length && !/trk/.test(TIP_Q[0].id)) tipDone()")
    g.step(30); print('morning', st()); print('cards:', g.ev("JSON.stringify(TIP_Q.map(x => x.id + ' | ' + x.text))"))
    
    for i in range(5): g.shot(f'd1_card{i+1}.png'); print('  showing', g.ev('JSON.stringify(TIP_Q.map(x => x.id))')); g.ev('tipDone()'); g.step(25)
    print('after cards', st())
    g.ev('trkOpen()'); g.step(30); print('opened', st()); g.ev('trkClose()')
    print('errors', [e for e in g.errors if 'GPU stall' not in e][:5])
    g.close()
