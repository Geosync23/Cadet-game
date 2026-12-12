# Starship Cadet: the Graphics setting check (section 12b, GFX1, 0.99.100; plans/lite-plan.md part 4)
# Run:  CADET_WORK=... CADET_CHROME=/opt/pw-browsers/chromium python3 gfx_check.py BUILD.html     (about 4 minutes)
# Uses cadet_test.py's Game (?nosave&debug, the stepped clock). Checks:
#   the start: High, no limit, the reader off, nothing made, nothing written
#   the device's full Settings list and the first-run short list: Graphics, Frame rate limit, Show frame rate at the top
#   the reader: no chip until Show frame rate is on; its words once a second; taps pass through; the live line in Settings
#   the frame rate limit: "30" draws every 2nd frame on a 60 Hz clock, every 4th on 120, every 3rd on 90; "60" halves
#     120 and leaves 60 and 90 alone; "Screen's own rate" skips nothing; it goes by time, so a screen that has become
#     slower than it measured, or frames that each run longer than the limit's interval, are never slowed further;
#     the frame after a resize is always drawn
#   the shadow picture: redrawn every drawn frame on High and Medium, every second drawn frame on Low (every drawn
#     frame while a limit is skipping frames), at once after a level switch, a resize and a deck change
#   a Settings view alone (the device closed) changes nothing
#   each level on a 3x phone screen: sharpness, the shadow picture's size, the class on <body>, the frosted glass
#   Low then High: every lever back (sharpness, the shadow picture's size and kind, redrawn every frame, who casts, no
#     class), and a picture of Sunday dinner after the round trip is the same, pixel for pixel, as one that never left High
#   stored on the phone: the level, the limit and the reader survive a reload; with ?nosave nothing is read or written
#   no console errors
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'cadet_test.py')).read().split("a, shots = run(")[0])
BUILD = sys.argv[1]
OUT = pathlib.Path(os.environ.get('GFX_SHOTS') or (WORK / 'gfx')); OUT.mkdir(parents=True, exist_ok=True)
pc = open(os.path.join(HERE, 'perf_check.py')).read()
SCENE_JS = pc.split('SCENE_JS = r"""')[1].split('"""')[0]; GL_JS = pc.split('GL_JS = r"""')[1].split('"""')[0]
DINNER = {'name': 'Sunday dinner, the mess 18:30', 'day': 7, 'time': '18:30', 'deck': 3, 'room': r'^Mess'}
D60, D120, D90 = 1000 / 60, 1000 / 120, 1000 / 90
KEY = 'starship-cadet-gfx'

fails = []
def check(ok, what):
    print(('ok   ' if ok else 'FAIL ') + what, flush=True)
    if not ok: fails.append(what)

def phone(g, query='?nosave&debug', dsf=3):
    # the harness opens at 1x: a 3x screen like a phone's, 390 x 844 (as plans/lite-probes/shadows.py)
    g.page.close(); g.page = g.b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=dsf)
    g.page.on('console', lambda m: m.type in ('error', 'warning') and not (m.type == 'warning' and 'GL Driver Message' in m.text) and g.errors.append(f'{m.type}: {m.text}'))
    g.page.on('pageerror', lambda e: g.errors.append(f'pageerror: {e}'))
    g.page.route(re.compile(r'.*three\.min\.js'), lambda r: r.fulfill(body=THREE, content_type='application/javascript'))
    g.page.add_init_script(INIT); load(g, query)
def load(g, query):
    g.page.goto('file://' + str(g.tmp) + query)
    g.page.add_style_tag(content='#toast,.nf{opacity:0!important} #needFx,#devHu,#devTip,#needPop,#needStrip{display:none!important} *,*::before,*::after{transition:none!important;animation:none!important}')
    g.page.wait_for_function('window.__sc !== undefined', timeout=90000); g.ev(SKIP_SWITCH)

# counts the pictures the main loop draws, and how many of them redraw the shadow picture (three's own test for it)
COUNT = """(() => { const rr = renderer.render; window.__n = window.__sh = 0; window.__last = null;
  renderer.render = function (s, c) { const sm = renderer.shadowMap; window.__last = !!(sm.enabled && (sm.autoUpdate || sm.needsUpdate)); window.__n++; if (window.__last) window.__sh++;
    if (window.__skip) sm.needsUpdate = false;           // the harness draws nothing on a skipped frame, so three never takes the request back: done here, as three does
    return rr.call(renderer, s, c); }; })()"""
ROWS = "[...document.querySelectorAll('#devBody p, #devBody button')].filter(e => e.offsetParent).map(e => e.textContent.trim())"
TOP = ['Graphics', 'Low', 'Medium', 'High', None, 'Frame rate limit', "Screen's own rate", '60 a second', '30 a second', 'Show frame rate', 'On', 'Off']
LEVERS = """JSON.stringify({ level: GFX.level, limit: gfxLimit(), pr: renderer.getPixelRatio(), cw: renderer.domElement.width, map: sun.shadow.mapSize.x,
  soft: renderer.shadowMap.type === THREE.PCFSoftShadowMap, on: renderer.shadowMap.enabled, auto: renderer.shadowMap.autoUpdate, cls: document.body.className.split(' ').filter(c => /^gfx/.test(c)).join(' '),
  cast: (() => { let n = 0; scene.traverse(o => { if (o.castShadow) n++; }); return n; })(), kids: scene.children.length,
  hud: getComputedStyle(document.querySelector('.hud')).backdropFilter, btn: getComputedStyle(document.getElementById('rot')).backdropFilter, toast: getComputedStyle(document.getElementById('toast')).backdropFilter })"""

with sync_playwright() as pw:
    g = Game(pw, BUILD); E = g.ev
    def drawn(n, dt):
        return E(f"(() => {{ window.__n = window.__sh = 0; const s = GFX.skipped; window.__skip = true; window.__step({n}, {dt}); window.__skip = false; return [window.__n, window.__sh, GFX.skipped - s]; }})()")
    def rate(dt):                                         # the stepped clock becomes a screen of another rate: measured afresh
        E("gfxScreenChanged()"); g.step(60, dt); return E("GFX.hz")

    print('the start:')
    g.step(5, D60)
    st = json.loads(E("JSON.stringify([GFX.level, gfxLimit(), GFX.fps, GFX.orig, GFX.busy, GFX.every, GFX.meas, GFX.shN, !!document.getElementById('gfxFps'), document.body.className.includes('gfx'), renderer.shadowMap.autoUpdate, sun.shadow.mapSize.x, localStorage.getItem(GFX_KEY)])"))
    check(st == ['high', 'native', False, None, False, 1, None, 1, False, False, True, 2048, None], f'High, no limit, the reader off, nothing made or measured, nothing stored: {st}')

    E("deviceView('settings')"); g.step(3, D60)
    check(E("[GFX.live, GFX.busy, GFX.want, GFX.meas, GFX.again]") == [False, False, False, None, False], 'a Settings view with the device closed changes nothing (no line, no measurement)')

    print('the device\'s Settings:')
    E("deviceShow('settings')"); g.step(3, D60); rows = E(ROWS)
    check([r if t is not None else None for r, t in zip(rows, TOP)] == TOP, f'the three rows are at the top of the full list: {rows[:13]}')
    check('Screen colour' in rows and 'Tips' in rows and rows.index('Screen colour') > 11, 'the rest of the full list follows')
    g.step(150, D60); live = E("document.querySelector('#devBody p.gfxlive').textContent")
    check(re.fullmatch(r'\d+ fps · slowest \d+ ms\. Screen: about 60 Hz · High', live) is not None and live.startswith('60 fps · slowest 17 ms'), f'the live line under Graphics: {live!r}')
    E("deviceDo({ app: 'settings', do: 'gfx', arg: 'medium' })"); g.step(2, D60)
    lv = E("[GFX.level, document.querySelector('#devBody p.gfxlive').textContent, " + ROWS + ".length]")
    check(lv[0] == 'medium' and lv[1].endswith('Medium') and lv[2] == len(rows), f'a tap on Medium sets it and the line says so: {lv}')
    E("deviceDo({ app: 'settings', do: 'gfx', arg: 'high' }); deviceClose()"); g.step(80, D60)
    check(E("[GFX.live, GFX.busy, GFX.level]") == [False, False, 'high'], 'Settings closed: the line rests and the loop does nothing for it')

    print('the reader:')
    E("gfxSetReader(true)"); chip = E("(() => { const c = document.getElementById('gfxFps'), s = getComputedStyle(c); return [!c.hidden, s.pointerEvents, s.backdropFilter, c.offsetWidth, c.offsetHeight]; })()")
    check(chip[:3] == [True, 'none', 'none'], f'Show frame rate on: the chip is there, taps pass through, no blur: {chip}')
    g.step(130, D60); tx = E("(() => { const c = document.getElementById('gfxFps'); return [c.textContent, c.offsetWidth, c.offsetHeight]; })()")
    check(tx[0] == '60 fps · slowest 17 ms' and tx[1:] == chip[3:], f'its words, in a chip that keeps its size: {tx}')
    E("gfxSetReader(false)"); g.step(3, D60)
    check(E("[document.getElementById('gfxFps').hidden, GFX.busy, localStorage.getItem(GFX_KEY)]") == [True, False, None], 'off again: hidden, the loop does nothing for it, nothing stored under ?nosave')

    print('the frame rate limit:')
    E(COUNT)
    check(drawn(60, D60) == [60, 60, 0] and E("GFX.every") == 1, "Screen's own rate: every frame drawn, none skipped")
    E("gfxSetLimit(30)"); g.step(60, D60); d = drawn(60, D60)
    check(E("[GFX.hz, GFX.every]") == [60, 2] and d[0] == 30 and d[2] == 30, f'30 on a 60 Hz clock: every 2nd frame: {d}')
    d = drawn(30, 1000 / 30); check(E("[GFX.hz, GFX.every]") == [60, 2] and d[0] == 30 and d[2] == 0, f'30, and the screen has become half as fast as it measured (a stale rate): the drawn rate does not fall below 30, nothing skipped: {d}')
    d = drawn(30, 40); check(d[0] == 30 and d[2] == 0, f'30, and every frame takes 40 ms (longer than the limit\'s 33): no frame is made to wait: {d}')
    g.step(2, D60); E("window.__n = 0; dispatchEvent(new Event('resize'))"); E(f"window.__skip = true; window.__step(1, {D60}); window.__skip = false")
    hzr = rate(D60); check(E("window.__n") >= 1 and hzr == 60, 'a resize with the limit on: the very next screen frame is drawn (no blank frame)')
    E("gfxSetLimit(60)"); d = drawn(60, D60); check(d[0] == 60 and E("GFX.every") == 1, f'60 on a 60 Hz clock: left alone: {d}')
    hz = rate(D120); d = drawn(120, D120); check(hz == 120 and d[0] == 60, f'60 on a 120 Hz clock: every 2nd frame: about {hz} Hz, {d}')
    E("gfxSetLimit(30)"); d = drawn(120, D120); check(d[0] == 30 and E("GFX.every") == 4, f'30 on a 120 Hz clock: every 4th frame: {d}')
    hz = rate(D90); d = drawn(90, D90); check(hz == 90 and d[0] == 30 and E("GFX.every") == 3, f'30 on a 90 Hz clock: every 3rd frame: about {hz} Hz, {d}')
    E("gfxSetLimit(60)"); d = drawn(90, D90); check(d[0] == 90, f'60 on a 90 Hz clock: left alone: {d}')
    E("gfxSetLimit('native')"); d = drawn(90, D90); check(d == [90, 90, 0], f"back to Screen's own rate: nothing skipped: {d}")
    hz = rate(D60)

    print('the shadow picture:')
    d = drawn(40, D60); check(hz == 60 and d[:2] == [40, 40], f'High: redrawn every frame: {d}')
    E("gfxSet('medium')"); d = drawn(40, D60); check(d[:2] == [40, 40] and E("renderer.shadowMap.autoUpdate") is True, f'Medium: redrawn every frame: {d}')
    E("gfxSet('low')"); d = drawn(40, D60); la = E("[renderer.shadowMap.autoUpdate, gfxLimit(), GFX.every]")
    check(d[0] == 40 and d[1] in (20, 21) and la == [False, 'native', 1], f'Low: redrawn on every second drawn frame (the limit stays as the player set it): {d} {la}')
    E(GL_JS); gl = []
    for k in range(4): E("window.__gl = 0"); E(f"window.__step(1, {D60})"); gl.append([E("window.__gl"), E("window.__last")])
    check(gl[0][1] != gl[1][1] and gl[0][1] == gl[2][1] and gl[1][1] == gl[3][1] and all((a[0] > b[0]) == a[1] for a, b in zip(gl, gl[1:])), f'Low: the drawing commands sent, frame by frame, show it: {gl}')
    sun = lambda: E("[sun.position.x, sun.position.z, SHADOW_K]")
    E("player.steer = { x: .8, z: .6, k: 1 }"); hold = []
    for k in range(6): s0 = sun(); E(f"window.__skip = true; window.__step(1, {D60}); window.__skip = false"); hold.append([E("window.__last"), s0 != sun()])
    E("player.steer = null")
    check(all(not m for l, m in hold if not l) and any(m for l, m in hold), f'Low: walking, the sun moves only on the frames that redraw the shadow picture: {hold}')
    E("gfxSetLimit(30)"); g.step(4, D60); d = drawn(60, D60); check(d[0] == 30 and d[1] == 30, f'Low with the limit at 30 skipping frames: the shadow picture is redrawn on every drawn frame (the two halvings are not stacked): {d}')
    E("gfxSetLimit('native')"); g.step(4, D60)
    def held():                                           # step until the next frame would be one that keeps the old shadow picture
        for k in range(4):
            if E("GFX.shK") == 0 and E("window.__last") is True: return
            E(f"window.__skip = true; window.__step(1, {D60}); window.__skip = false")
    held(); E("dispatchEvent(new Event('resize'))"); E(f"window.__skip = true; window.__step(1, {D60}); window.__skip = false"); check(E("window.__last") is True, 'Low: redrawn at once after a resize')
    held(); E("goToDeck(deckDef.num === 4 ? 3 : 4)"); E(f"window.__skip = true; window.__step(1, {D60}); window.__skip = false"); check(E("window.__last") is True, 'Low: redrawn at once after a deck change')
    E("gfxSet('high')"); g.step(3, D60); E("gfxSet('low'); window.__sh = 0"); g.step(1, D60)       # one frame really drawn
    sw = E("[window.__last, window.__sh, sun.shadow.map && sun.shadow.map.width, renderer.shadowMap.needsUpdate]")
    check(sw == [True, 1, 1024, False], f'High to Low: the first frame drawn redraws the shadow picture, at 1024: {sw}')
    g.step(1, D60); check(E("[window.__last, window.__sh]") == [False, 1], 'and the frame after it keeps that picture')
    E("gfxSet('high')"); d = drawn(40, D60)
    check(d[:2] == [40, 40] and E("[renderer.shadowMap.autoUpdate, GFX.shN, sun.shadow.mapSize.x]") == [True, 1, 2048], f'Low then High: redrawn every frame again: {d}')
    errs1 = list(g.errors)

    print('each level on a 3x phone screen, and the round trip (Sunday dinner):')
    def dinner():
        phone(g); r = g.page.evaluate("s => window.__sc(s)(" + json.dumps(DINNER) + ")", SCENE_JS)
        g.ev("camera.zoom = 1.5; camera.updateProjectionMatrix()"); return r
    dinner(); g.step(180); g.shot(str(OUT / 'trip-never.png')); crew = g.ev("crowd.stats().people")
    r = dinner(); g.step(120); h0 = json.loads(g.ev(LEVERS))
    check(h0['pr'] == 2 and h0['cw'] == 780 and h0['map'] == 2048 and h0['soft'] and h0['auto'] and h0['cls'] == '' and 'blur' in h0['hud'] and 'blur' in h0['btn'], f"High ({r.get('room')}, {crew} people): sharpness 2, a 2048 soft shadow picture, frosted glass: {h0}")
    g.ev("gfxSet('medium')"); g.step(15); m = json.loads(g.ev(LEVERS))
    check(m['pr'] == 1.7 and m['cw'] == 663 and m['map'] == 1024 and m['soft'] and m['auto'] and m['limit'] == 'native' and m['cls'] == 'gfx-med', f"Medium: sharpness 1.7, a 1024 soft shadow picture, no limit: {m['pr']} {m['cw']} {m['map']} {m['cls']}")
    check('blur' in m['hud'] and 'blur' in m['toast'] and m['btn'] == 'none', f"Medium: frosted glass kept on the HUD panel and the toast, plain on buttons: {m['hud']} {m['toast']} {m['btn']}")
    check(g.ev("sun.shadow.map && sun.shadow.map.width") == 1024, 'Medium: the shadow picture drawn is 1024')
    g.ev("gfxSet('low')"); g.step(15); l = json.loads(g.ev(LEVERS))
    check(l['pr'] == 1.25 and l['cw'] == 487 and l['map'] == 1024 and l['soft'] and not l['auto'] and l['limit'] == 60 and l['cls'] == 'gfx-low', f"Low: sharpness 1.25, a 1024 soft shadow picture redrawn when asked, the limit 60: {l['pr']} {l['cw']} {l['map']} {l['auto']} {l['limit']} {l['cls']}")
    check(l['hud'] == 'none' and l['toast'] == 'none' and l['btn'] == 'none', f"Low: plain glass everywhere: {l['hud']} {l['toast']} {l['btn']}")
    check(l['cast'] == h0['cast'] and m['cast'] == h0['cast'] and l['kids'] == h0['kids'], f"people cast shadows at every level and nothing is added to the scene: {h0['cast']} {m['cast']} {l['cast']}; {h0['kids']} {l['kids']}")
    hud = g.ev("(() => { const r = document.querySelector('.hud').getBoundingClientRect(), s = getComputedStyle(document.querySelector('.hud')); return [r.width, r.height, s.fontSize]; })()")
    g.ev("gfxSet('high')"); g.step(30); h1 = json.loads(g.ev(LEVERS))
    check(h1 == h0, f'Low then High: every lever is back: {[k for k in h0 if h0[k] != h1[k]]}')
    check(g.ev("GFX.skipped") == 0 and g.ev("sun.shadow.map && sun.shadow.map.width") == 2048 and hud == g.ev("(() => { const r = document.querySelector('.hud').getBoundingClientRect(), s = getComputedStyle(document.querySelector('.hud')); return [r.width, r.height, s.fontSize]; })()"), 'the shadow picture drawn is 2048 again; the HUD kept its size throughout')
    g.shot(str(OUT / 'trip-back.png'))
    A = np.array(Image.open(OUT / 'trip-never.png').convert('RGB')).astype(int); B = np.array(Image.open(OUT / 'trip-back.png').convert('RGB')).astype(int)
    dd = np.abs(A - B).max(axis=2) if A.shape == B.shape else None
    nd = None if dd is None else int((dd > 0).sum()); mx = None if dd is None else int(dd.max())
    # the same, dot for dot. The software renderer here sometimes rounds a few dozen dots one level differently from run to
    # run of the same build (cadet_test allows any number of those): here at most 100 dots, each by one level, and it says so
    check(dd is not None and (nd == 0 or (mx == 1 and nd <= 100)), f'the picture after High, Medium, Low, High (no limit skipping: the clock steps at 30 a second, so Low\'s 60 skips nothing) against one that never left High: {nd} differing dots' + ('' if nd == 0 else f' (each by {mx} level: renderer noise, not counted as a change)'))

    print('stored on the phone:')
    phone(g, '?title'); g.step(3)
    first = g.ev("[TITLE.on, !SAVED, GFX.level, gfxLimit(), GFX.fps, renderer.getPixelRatio()]")
    check(first == [True, True, 'high', 'native', False, 2], f'a first visit: the title, no save, High: {first}')
    g.ev("deviceShow('settings')"); g.step(3); rows = g.ev(ROWS)
    check([r if t is not None else None for r, t in zip(rows, TOP)] == TOP and 'Sound' in rows and 'Tips' not in rows, f'the three rows are at the top of the first-run list: {rows[:13]}')
    g.ev("deviceDo({ app: 'settings', do: 'gfx', arg: 'low' }); deviceDo({ app: 'settings', do: 'gfxlimit', arg: 30 }); deviceDo({ app: 'settings', do: 'gfxfps', arg: true })"); g.step(3)
    raw = g.ev(f"localStorage.getItem('{KEY}')"); sv = g.ev("Object.keys(localStorage).filter(k => /^starship-cadet/.test(k) && !/gfx|sound/.test(k)).map(k => (localStorage.getItem(k) || '').includes('gfx'))")
    check(raw == '{"level":"low","limit":30,"fps":true}' and not any(sv), f'the choices go under their own key, not in a save: {raw}')
    load(g, '?title'); g.step(3)
    back = g.ev("[GFX.level, gfxLimit(), GFX.fps, renderer.getPixelRatio(), sun.shadow.mapSize.x, renderer.shadowMap.autoUpdate, document.body.classList.contains('gfx-low'), !!document.getElementById('gfxFps') && !document.getElementById('gfxFps').hidden]")
    check(back == ['low', 30, True, 1.25, 1024, False, True, True], f'after a reload: Low, 30 and the reader, set before the first picture: {back}')
    load(g, '?nosave&debug'); g.step(3)
    ns = g.ev("[GFX.level, gfxLimit(), GFX.fps, renderer.getPixelRatio(), !!document.getElementById('gfxFps'), GFX.orig]")
    g.ev("gfxSet('medium'); gfxSetLimit(60); gfxSetReader(true)"); g.step(3)
    check(ns == ['high', 'native', False, 2, False, None] and g.ev(f"localStorage.getItem('{KEY}')") == raw, f'?nosave: nothing read (High) and nothing written: {ns}')
    g.ev("localStorage.clear()")

    errs = errs1 + list(g.errors)
    check(not errs, f'no console errors: {errs[:4]}')
    g.close()

print('\n' + ('GFX CHECK OK' if not fails else f'GFX CHECK: {len(fails)} FAILED'))
for f in fails: print('  FAIL', f[:200])
sys.exit(1 if fails else 0)
