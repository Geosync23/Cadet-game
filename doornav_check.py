# Starship Cadet: the arrow by way of the doorways (DOORNAV101_ON) and the lift's tap under its arrow (LIFTTAP101_ON), 0.99.101.
# At phone size (390 x 844, a touch screen, real touches through page.touchscreen), on Deck 4 of the build as given (both on):
#   A. the arrow: a walk with two doorways (Bunk 1 to a bunk in Bunk 5) points at each doorway in turn, then at the goal; the label
#      keeps the goal's words; a doorway passed stays passed until you are back out and a tile clear; standing still and walking the
#      planned tiles plans nothing again; a goal on another deck: the doorway, then the lift panel; no way there (a locked cabin),
#      the same room, an open hall and a few steps in view: straight at the goal; a door that starts letting you through is seen
#      within about a second; someone in another room: their doorway; the pin over a doorway is not the job's pin.
#   B. the lift: with a goal on another deck, from the west and east lobbies at all four camera turns, a touch on the arrow's
#      point, its pin and three places on its label calls the lift (the car's wall cut away or not); so do the label of the arrow
#      at the screen's edge and over a doorway on the way, the lead arrow's pin and label (stood in for), and a slow finger
#      (300 ms); touches on the far floor walk as before; in the car the floor outside walks you out; with no goal a drawn panel
#      still takes its tap; and once with nothing stood in for: a touch on the pin walks you in and the deck list opens.
#   C. copies with each switch off: the arrow points straight at the goal (nothing planned); the label's middle and the cut-away
#      panel do not call the lift (so part B's touches do tell the two apart).
# What a touch did is read by standing in for enterLift, tapCrew, playerTap, playerGo and approach (they record and do nothing)
# except in the one end-to-end touch. Setup and environment as for cadet_test.py.  Run:  python3 doornav_check.py BUILD.html
import sys, json, pathlib
exec(open(__file__.replace('doornav_check.py', 'cadet_test.py')).read().split("a, shots = run(")[0])
RUN_ID = f'p{os.getpid()}_'
__import__('atexit').register(lambda: [f.unlink(missing_ok=True) for f in (WORK / 'test').glob(f'*_{RUN_ID}*') if f.is_file()])
from playwright.sync_api import sync_playwright

ok = True
def check(cond, msg):
    global ok
    if cond: print('  ok  ', msg)
    else: ok = False; print('  FAIL', msg)
    return cond

class Phone(Game):                                   # the game on a phone: 390 x 844, a touch screen
    def __init__(self, pw, path):
        self.errors = []
        self.b = pw.chromium.launch(executable_path=os.environ.get('CADET_CHROME') or None, args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        ctx = self.b.new_context(viewport={'width': 390, 'height': 844}, has_touch=True, is_mobile=True, device_scale_factor=2)
        self.page = ctx.new_page(); self.cdp = ctx.new_cdp_session(self.page)
        self.page.on('console', lambda m: m.type == 'error' and self.errors.append(f'{m.type}: {m.text}'))
        self.page.on('pageerror', lambda e: self.errors.append(f'pageerror: {e}'))
        self.page.route(re.compile(r'.*three\.min\.js'), lambda r: r.fulfill(body=THREE, content_type='application/javascript'))
        self.page.add_init_script(INIT)
        tmp = self.tmp = WORK / 'test' / f'_run_{os.getpid()}_{next(_RUN_N)}_{pathlib.Path(path).name}'
        tmp.write_text(instrument(pathlib.Path(path).read_text())); _RUN_FILES.append(tmp)
        self.page.goto('file://' + str(tmp) + '?nosave&debug')
        self.page.add_style_tag(content='*,*::before,*::after{transition:none!important;animation:none!important}')
        self.page.wait_for_function('window.__sc !== undefined || window.__err', timeout=60000)
        self.ev(SKIP_SWITCH)
    def quiet(self, n):                              # every frame simulated, none drawn (a touch reads the scene, not the picture)
        self.page.evaluate(f'window.__skip = true; window.__step({n}, {1000 / 30}); window.__skip = false')
    def settle(self, n=150): self.quiet(n); self.step(1)   # the camera catches up; the last frame drawn

NOGUIDE = "(() => { if (typeof GUIDE !== 'undefined' && GUIDE.list) GUIDE.list.slice().forEach(e => guideDrop(e.id)); return 1; })()"
# where ixFrame would draw the arrow for a world point (its own frame: 30 px in at the sides, 130 from the top, 110 from the bottom)
PROJ = r"""((p) => { const v = new THREE.Vector3(p.x, p.y != null ? p.y : 1.2, p.z).project(camera), W2 = innerWidth / 2, H2 = innerHeight / 2, sx = (v.x + 1) * W2, sy = (1 - v.y) * H2;
  const L0 = 30, R0 = innerWidth - 30, T0 = 130, B0 = innerHeight - 110, dx = sx - W2, dy = sy - H2, on = sx >= L0 && sx <= R0 && sy >= T0 && sy <= B0;
  const k = Math.min(dx > 0 ? (R0 - W2) / dx : dx < 0 ? (L0 - W2) / dx : Infinity, dy > 0 ? (B0 - H2) / dy : dy < 0 ? (T0 - H2) / dy : Infinity);
  return { on, x: on ? sx : W2 + dx * k, y: on ? sy : H2 + dy * k }; })"""
ARROW = r"""(() => { const el = document.getElementById('ixGoal'), S = DN101, d = S.doors[S.next] || null, g = goalNow(), here = !!g && g.deck === deckDef.num, P = """ + PROJ + r""";
  const w0 = !g ? null : here ? ixGoalWorld(g) : ixLiftPanel() || { x: LIFT_AT[0], z: LIFT_AT[1] }, r = e => { const b = e.getBoundingClientRect(); return [b.left, b.top, b.right, b.bottom]; };
  const at = (/translate\(([-\d.]+)px, ?([-\d.]+)px/.exec(el.style.transform) || []).slice(1).map(Number), near = p => !!p && Math.hypot(P(p).x - at[0], P(p).y - at[1]) < 1.5;
  return { hidden: el.hidden, at, edge: el.children[0].style.display !== 'none', lab: el.children[2].textContent, labRect: r(el.children[2]), cls: el.className, me: player.here(), room: roomAt(...player.here()),
    doors: S.doors.map(x => x.key), idx: S.doors.map(x => x.i), next: S.next, door: d ? d.key : null, plans: S.plans, full: S.full, atGoal: near(w0), atDoor: near(d), pinFresh: performance.now() - IX_PIN.t < 100, goalOn: !!w0 && P(w0).on }; })()"""
PLACE = "((t) => { const c = cellPos(t[0], t[1]), n = free(t[0], t[1]) && !occupiedBy(player).has(K(t)) ? t : nearestOpen(c.x, c.z, player); player.stop(); player.obj.position.copy(cellPos(...n)); return n; })"
STUBS = r"""(() => {
  window.__log = { taps: 0, tgt: null, ev: [] }; const L = window.__log, R = window.__real = { enterLift, tapCrew, playerTap, playerGo, approach };
  const old = tap; tap = function (x, y) { L.taps++; return old.apply(this, arguments); };
  window.__stub = () => {
    enterLift = function () { L.ev.push('L'); };
    tapCrew = function (cx, cy, who) { const a = who || crewAtScreen(cx, cy); if (!a) return false; L.ev.push('c:' + a.p.id); return true; };
    playerTap = function (it) { L.ev.push('a:' + (it && it.t)); return true; };
    playerGo = function (goal) { if (!goal) return false; L.ev.push('w:' + goal); return true; };
    approach = function () { L.ev.push('i'); };
  };
  window.__unstub = () => { ({ enterLift, tapCrew, playerTap, playerGo, approach } = R); };
  addEventListener('pointerdown', e => { L.tgt = (e.target.id || '') + '<' + e.target.tagName; }, true);
  return true; })()"""
RESET = r"""((s) => { if (!liftEl.hidden) closeLiftPanel(); player.stop(); if (typeof CHAT !== 'undefined' && CHAT) chatClose(); if (typeof trkEl !== 'undefined' && !trkEl.hidden) trkClose(); const ns = document.getElementById('needStrip'); if (ns) ns.classList.remove('open');
  player.obj.position.set(s.x, player.obj.position.y, s.z); window.__log.taps = 0; window.__log.tgt = null; window.__log.ev = []; return true; })"""
LIFTS = r"""(() => { const P = new THREE.Vector3(); return ITEMS.filter(i => i.lift && i.hit).map(i => { i.hit.getWorldPosition(P).project(camera); return { shown: isShown(i.hit), s: [(P.x + 1) / 2 * innerWidth, (1 - P.y) / 2 * innerHeight] }; }); })()"""

def call(g, src, arg): return g.page.evaluate('([s, a]) => window.__sc(s)(a)', [src, arg])
def place(g, tile): return call(g, PLACE, list(tile))
def touch(g, start, x, y, hold=0):
    # one real touch at (x, y) from where `start` put you; what it did: 'L' the lift, 'w' a walk, 'c' someone, 'a'/'i' a thing, 't' nothing of these
    call(g, RESET, start); g.quiet(2)
    if hold:
        g.cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': x, 'y': y}]})
        g.quiet(max(1, round(hold / (1000 / 30))))
        g.cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
    else: g.page.touchscreen.tap(x, y)
    g.quiet(2); st = g.ev("({ ev: window.__log.ev, taps: window.__log.taps, tgt: window.__log.tgt, lift: !liftEl.hidden, hud: typeof trkEl !== 'undefined' && !trkEl.hidden })")
    return ('L' if 'L' in st['ev'] or st['lift'] else 'h' if st['hud'] else st['ev'][0][0] if st['ev'] else 't'), st   # 'h': a button of the HUD took it (the Schedule tracker opened)
def here(g): return g.ev("({ x: player.obj.position.x, z: player.obj.position.z, tile: player.here() })")
def arrow_points(a):
    # the touches that must be the lift's: the arrow's point, its pin (the triangle above the point), and the label's two ends and middle
    l, t, r, b = a['labRect']; x, y = a['at']
    pts = [('label, left end', l + (r - l) * .06, (t + b) / 2), ('label, middle', (l + r) / 2, (t + b) / 2), ('label, right end', l + (r - l) * .94, (t + b) / 2)]
    if not a['edge']: pts = [('the arrow\'s point', x, y), ('the pin', x, y - 19)] + pts
    return [p for p in pts if 2 < p[1] < 388 and 2 < p[2] < 842]

GOAL5 = "setGoal({ deck: 5, place: '5-timeclock-1', label: 'Clock in at the time clock' })"

def part_a(g):
    print('A. The arrow by way of the doorways')
    g.ev(NOGUIDE)
    bunk = g.ev("(DECKS[4].places.find(p => p.room === 'e' && p.type === 'bed') || {}).id")
    if not check(bool(bunk), f'a bunk in Bunk 5 to walk to ({bunk})'): return
    g.ev(f"setGoal({{ deck: 4, place: '{bunk}', label: 'A bunk in Bunk 5' }})")
    at = place(g, (7, 2)); g.settle(); a = g.ev(ARROW)
    print(f"  from Bunk 1 at {at}: the walk crosses {a['doors']} (its tiles: {len(a['full'] or [])}), arrow at {a['at']} {'at the edge' if a['edge'] else 'a pin'}")
    if not check(len(a['doors']) == 2 and a['door'] == a['doors'][0] and a['atDoor'] and not a['atGoal'], f"two doorways on the way, and the arrow stands at the first ({a['door']})"): return
    check(a['lab'] == 'A bunk in Bunk 5', f"the label keeps the goal's words (\"{a['lab']}\")")
    check(not a['pinFresh'] and 'tap' not in a['cls'].split(), 'the pin over a doorway is not the job\'s pin (IX_PIN is not set there)')
    full, idx, plans0 = a['full'], a['idx'], a['plans']
    g.quiet(200); check(g.ev('DN101.plans') == plans0, f'standing still for 200 frames plans nothing again (plans {plans0})')
    seen = []
    for k, t in enumerate(full):
        g.ev(f"player.obj.position.copy(cellPos({t[0]}, {t[1]}))"); g.quiet(4); b = g.ev(ARROW)
        if not seen or seen[-1][1] != b['door']: seen.append((k, b['door'], t))
    print('  walking its tiles:', ', '.join(f"from tile {k} {t}: {d or 'the goal'}" for k, d, t in seen))
    check([d for _, d, _ in seen] == a['doors'] + [None] and [k for k, _, _ in seen] == [0] + idx, 'each doorway leads until you stand beyond it, then the next, then the goal')
    check(g.ev('DN101.plans') == plans0, f'walking the planned tiles plans nothing again (plans {g.ev("DN101.plans")})')
    g.settle(60); b = g.ev(ARROW)
    check(b['door'] is None and (b['atGoal'] or b['edge']) and b['lab'] == 'A bunk in Bunk 5', f"at the end the arrow is on the goal itself ({b['at']})")
    # hysteresis at the first doorway
    k = idx[0]
    def at_tile(n): t = full[n]; g.ev(f"player.obj.position.copy(cellPos({t[0]}, {t[1]}))"); g.quiet(4); return g.ev(ARROW)['door']
    r = [at_tile(k), at_tile(k - 1), at_tile(k - 2), at_tile(k - 1), at_tile(k)]
    check(r == [a['doors'][1], a['doors'][1], a['doors'][0], a['doors'][0], a['doors'][1]], f'a doorway passed stays passed one tile back, and leads again from a tile clear of it ({r})')
    # a few steps from the goal and in view: straight at it
    c = at_tile(max(0, len(full) - 4)); g.settle(60); b = g.ev(ARROW)
    check(b['door'] is None or (b['atGoal'] and b['goalOn']), f"within a few steps of the goal, in view: straight at it (planned doorway {b['door']}, on the goal {b['atGoal']})")
    # another deck: the doorway, then the lift panel
    g.ev(GOAL5); place(g, (7, 2)); g.settle(); a = g.ev(ARROW)
    check(a['doors'] == ['h,8,4'] and a['atDoor'] and a['lab'].replace('To the lift', 'Tap the lift').startswith('Tap the lift: Deck 5'), f"a goal on Deck 5 from Bunk 1: the bunk room's doorway first ({a['doors']}), the label \"{a['lab']}\"")
    place(g, (9, 5)); g.settle(); b = g.ev(ARROW)
    check(b['door'] is None and b['atGoal'] and b['lab'].startswith('Tap the lift: Deck 5') and b['lab'] == a['lab'].replace('To the lift', 'Tap the lift'), f"out in the corridor: straight at the lift panel ({'at the edge' if b['edge'] else 'a pin'} {b['at']})")
    # no way there: a cabin locked to you
    room = g.ev("""(() => { const rooms = new Set(); for (const e of EDGES.values()) if (e.type === 'closed' && edgeBlocks(e, player)) for (const c of edgeTiles(e.key)) { const r = roomAt(...c); if (r && !ROOMS[r].hall) rooms.add(r); }
      const me = player.here(); for (const r of rooms) { const t = (ROOM_TILES[r] || [])[0]; if (t && !findPath(me, t, null, player)) return r; } return null; })()""")
    if check(bool(room), f'a room locked to you on this deck ({room})'):
        g.ev(f"setGoal({{ deck: 4, room: '{room}', label: 'A locked cabin' }})"); g.settle(30); b = g.ev(ARROW)
        check(b['door'] is None and b['atGoal'] and not b['doors'], f"no way there: the arrow straight at it, as before ({b['at']})")
        # its door starts letting you through: seen within about a second, and the arrow goes to a doorway
        key = g.ev(f"(() => {{ for (const e of EDGES.values()) if (e.type === 'closed' && edgeTiles(e.key).some(c => roomAt(...c) === '{room}')) {{ e.type = 'door'; return e.key; }} return null; }})()")
        g.quiet(40); g.step(1); b = g.ev(ARROW)
        check(key in b['doors'] and b['doors'][-1] == key, f"its door ({key}) opened to you: the walk is planned again within 40 frames ({b['doors']})")
        g.ev(f"EDGES.get('{key}').type = 'closed'"); g.quiet(40); b = g.ev(ARROW)
        check(not b['doors'] and b['atGoal'], 'and shut again: straight at it again')
    # the same room, and an open hall (no doors between the corridor and the lift lobby)
    g.ev("setGoal({ deck: 4, at: [14, 5], label: 'Along the corridor' })"); place(g, (4, 5)); g.settle(); b = g.ev(ARROW)
    check(not b['doors'] and b['atGoal'], 'a goal along the same corridor: straight at it')
    g.ev("setGoal({ deck: 4, at: [19, 9], label: 'The lift lobby' })"); g.settle(20); b = g.ev(ARROW)
    check(not b['doors'] and b['atGoal'], 'from the corridor into the open lobby (no door between halls): straight at it')
    # someone in another room: their doorway
    who = g.ev("(() => { const me = roomAt(...player.here()); const a = DECK_CREW.find(c => { const r = roomAt(...cellAt(c.x, c.z)); return r && r !== me && !ROOMS[r].hall && !!findPath(player.here(), cellAt(c.x, c.z), null, player); }); return a ? [a.p.id, roomAt(...cellAt(a.x, a.z))] : null; })()")
    if who:
        g.ev(f"setGoal({{ deck: 4, crew: '{who[0]}', label: 'Someone' }})"); g.settle(20); b = g.ev(ARROW)
        check(len(b['doors']) >= 1 and b['atDoor'], f"someone in another room ({who[0]} in {who[1]}): the arrow at the doorway to them ({b['door']})")
    else: print('  (nobody in another room you can reach just now: the person arrow is not checked)')
    # a need's arrow (your own button) goes the same way
    place(g, (7, 2)); g.ev("clearGoal(); NEED97_MAN = true; try { needGoal('hunger'); if (NEED_GOAL) { NEED_GOAL.manual = true; NEED_GOAL.at97 = performance.now(); } } finally { NEED97_MAN = false; }")
    g.settle(); b = g.ev(ARROW)
    check(not b['hidden'] and b['doors'][:1] == ['h,8,4'] and b['atDoor'], f"a need's arrow (\"{b['lab']}\") from Bunk 1: the doorway first")
    g.ev('needGoalClear(); clearGoal()')

def part_b(g):
    print('B. The lift under its arrow (real touches)')
    g.ev(STUBS); g.ev(NOGUIDE)
    names = {0: 'the opening view', 1: 'turned once', 2: 'turned twice', 3: 'turned three times'}
    cut = 0
    for k in range(4):
        for side, tile in (('west lobby', (19, 9)), ('east lobby', (22, 9))):
            g.ev(GOAL5); at = place(g, tile); g.quiet(150); g.ev(NOGUIDE); g.ev(GOAL5); g.settle(3)
            a = g.ev(ARROW); lifts = g.ev(LIFTS); st = here(g); g.ev('window.__stub()')
            hidden = not any(L['shown'] and abs(L['s'][0] - a['at'][0]) < 2 and abs(L['s'][1] - a['at'][1]) < 2 for L in lifts); cut += hidden
            res = [(n, touch(g, st, x, y)[0]) for n, x, y in arrow_points(a)]
            far = [touch(g, st, x, y)[0] for x, y in ((40, 700), (350, 760))]
            g.ev('window.__unstub()'); call(g, RESET, st)
            check(not a['hidden'] and not a['edge'] and all(c == 'L' for _, c in res) and len(res) >= 4, f"{names[k]}, {side} {at}: the panel {'on a cut-away wall' if hidden else 'drawn'}; " + ', '.join(f'{n} {c}' for n, c in res))
            check('L' not in far, f"  and the far floor is not the lift's ({''.join(far)})")
        g.ev("document.getElementById('rot').onclick()"); g.quiet(90)
    check(cut >= 2, f'the arrow stood over a cut-away panel in {cut} of the 8 (it must be tried)')
    # a slow finger
    g.ev(GOAL5); place(g, (19, 9)); g.quiet(150); g.ev(NOGUIDE); g.ev(GOAL5); g.settle(3); a = g.ev(ARROW); st = here(g); g.ev('window.__stub()')
    c1 = touch(g, st, a['at'][0], a['at'][1], hold=300)[0]; c2, s2 = touch(g, st, (a['labRect'][0] + a['labRect'][2]) / 2, (a['labRect'][1] + a['labRect'][3]) / 2, hold=300); c3, s3 = touch(g, st, 40, 700, hold=300)
    check(c1 == 'L' and c2 == 'L', f'a slow finger (300 ms) on the arrow\'s point and on its label still calls the lift ({c1}{c2})')
    check(c3 != 'L' and s3['taps'] == 0, f'a slow finger on the far floor is a steer, as before (no tap: {s3["taps"]})')
    # someone standing by the panel
    who = g.ev("(() => { const a = DECK_CREW.find(c => !c.settled) || DECK_CREW[0]; if (!a) return null; const c = cellPos(20, 9); a.x = c.x; a.z = c.z; a.path = []; a.settled = true; a.update = () => true; a.h.set({ x: a.x, y: a.y, z: a.z }, a.face, 'stand'); return a.p.id; })()")
    if who:
        # (review) a touch on their own body is theirs (they talk); every other touch on the arrow's point, pin and label is still the lift's
        g.quiet(3); body = g.ev("(() => { const a = DECK_CREW.find(c => c.settled && Math.abs(c.x - cellPos(20, 9).x) < .1 && Math.abs(c.z - cellPos(20, 9).z) < .1); const v = new THREE.Vector3(a.x, a.y + 1, a.z).project(camera); return [(v.x + 1) / 2 * innerWidth, (1 - v.y) / 2 * innerHeight]; })()")
        res = [(n, touch(g, st, x, y)[0], g.ev(f'lift101Body({x}, {y})')) for n, x, y in arrow_points(a)]
        check(all(c == 'L' or on for _, c, on in res) and sum(c == 'L' for _, c, _ in res) >= 2, f'with {who} standing in the car: ' + ', '.join(f"{n} {c}{' (on their body)' if on else ''}" for n, c, on in res))
        cb = touch(g, st, body[0], body[1])[0]
        pan = [L for L in g.ev(LIFTS) if not g.ev(f"lift101Body({L['s'][0]}, {L['s'][1]})") and 2 < L['s'][0] < 388 and 135 < L['s'][1] < 730]
        cp = touch(g, st, pan[0]['s'][0], pan[0]['s'][1])[0] if pan else None
        check(cb == 'c' and cp == 'L', f'a goal on another deck and {who} by the panels: a touch on their body ({round(body[0])}, {round(body[1])}) talks to them ({cb}), a touch on a panel still calls the lift ({cp})')
    g.ev("(() => { const a = DECK_CREW.find(c => c.settled && c.update && Math.abs(c.x - cellPos(20, 9).x) < .1 && Math.abs(c.z - cellPos(20, 9).z) < .1); if (a) { a.x = cellPos(2, 9).x; a.h.set({ x: a.x, y: a.y, z: a.z }, a.face, 'stand'); } })()"); g.quiet(3)   # (they step well away for the rest)
    # the lead arrow of the tour (stood in for: frpLeadGoalIs true): its pin and label are page elements
    g.ev("window.__lead = frpLeadGoalIs; frpLeadGoalIs = () => true"); g.quiet(5); a = g.ev(ARROW)
    res = [(n, ) + touch(g, st, x, y) for n, x, y in arrow_points(a)]
    check('lead' in a['cls'].split() and all(c == 'L' for _, c, _ in res), f"the lead arrow (class '{a['cls']}'): " + ', '.join(f'{n} {c}' for n, c, _ in res))
    check(any(s['taps'] == 0 for _, _, s in res), 'and some of those touches never reached the deck (the arrow\'s own elements took them: lift101Lead answered)')
    g.ev("frpLeadGoalIs = window.__lead"); g.quiet(5)
    # the arrow at the screen's edge, and over a doorway on the way
    place(g, (12, 5)); g.settle(); a = g.ev(ARROW); st = here(g)
    res = [(n, touch(g, st, x, y)[0]) for n, x, y in arrow_points(a)] + [('the edge arrow', touch(g, st, a['at'][0], a['at'][1])[0])]
    check(a['edge'] and all(c == 'L' for _, c in res), 'down the corridor, the arrow at the screen\'s edge: ' + ', '.join(f'{n} {c}' for n, c in res))
    place(g, (7, 2)); g.settle(); a = g.ev(ARROW); st = here(g)
    res = [(n, touch(g, st, x, y)[0]) for n, x, y in arrow_points(a)]
    check(a['door'] == 'h,8,4' and all(c == 'L' for _, c in res), f"in Bunk 1, the arrow over the doorway ({a['door']}): " + ', '.join(f'{n} {c}' for n, c in res))
    # in the car: the floor outside is your way out (a touch on the lift's own doors from inside opens the deck list, as before)
    place(g, (21, 9)); g.settle(); st = here(g)
    outs = g.ev("""(() => { const P = new THREE.Vector3(), near = [], far = []; const mids = ITEMS.filter(i => i.lift && i.hit).map(i => { i.hit.getWorldPosition(P).project(camera); return [(P.x + 1) / 2 * innerWidth, (1 - P.y) / 2 * innerHeight]; });
      for (let y = 250; y < 730; y += 12) for (let x = 12; x < 380; x += 12) { const h = pick(x, y); if (document.elementFromPoint(x, y) !== renderer.domElement || !h || h.object !== floor || roomAt(...cellAt(h.point.x, h.point.z)) === '@' || crewAtScreen(x, y)) continue;
        (mids.some(m => Math.abs(m[0] - x) <= 34 && Math.abs(m[1] - y) <= 34) ? near : far).push([x, y]); }
      return { near: near.slice(0, 4), far: far.slice(0, 3) }; })()""")
    res = [touch(g, st, x, y)[0] for x, y in outs['near'] + outs['far']]
    check(st['tile'][0] in (20, 21) and 'w' in res and 'L' not in res and 'h' not in res, f"standing in the car at {st['tile']}, touches on the floor outside it ({len(outs['near'])} within 34 px of a panel's middle, {len(outs['far'])} further off) walk you out, not the lift ({''.join(res)})")
    # no goal: a drawn panel still takes its own tap
    g.ev('clearGoal(); SHIP.player.track = null'); place(g, (22, 9)); g.quiet(150); g.ev(NOGUIDE); g.ev('clearGoal()'); g.settle(3); st = here(g)
    lifts = [L for L in g.ev(LIFTS) if L['shown'] and 2 < L['s'][0] < 388 and 130 < L['s'][1] < 734]
    if check(g.ev("document.getElementById('ixGoal').hidden") and bool(lifts), 'no arrow up, and a lift panel drawn in view'):
        x, y = lifts[0]['s']; full = [touch(g, st, x + dx, y + dy) for dx, dy in ((0, 0), (-18, 0), (18, 0), (0, -18), (0, 18))]; res = [c for c, _ in full]
        check(all(c == 'L' for c in res), f"touches on and 18 px around the drawn panel's middle call the lift ({''.join(res)})" + ''.join(f' [{c}: {s}]' for c, s in full if c != 'L'))
    g.ev('window.__unstub(); SHIP.player.track = undefined')
    # once with nothing stood in for: the walk and the deck list
    g.ev(GOAL5); place(g, (19, 9)); g.quiet(150); g.ev(NOGUIDE); g.ev(GOAL5); g.settle(3); a = g.ev(ARROW); st = here(g); call(g, RESET, st); g.quiet(2)
    g.page.touchscreen.tap(a['at'][0], a['at'][1] - 19); opened = False
    for _ in range(30):
        g.quiet(10)
        if g.ev('!liftEl.hidden'): opened = True; break
    check(opened, f"nothing stood in for: a touch on the pin from the west lobby walks you in and the deck list opens (you at {g.ev('player.here()')})")
    g.shot('doornav_lift.png'); g.ev('closeLiftPanel()')
    # PANELPICK101_ON: a touch on each of the car's two panels walks you to that panel, not the nearer one
    if g.ev("typeof PANELPICK101_ON !== 'undefined' && PANELPICK101_ON"):
        PAN = r"""(() => { const P = new THREE.Vector3(), T = panelTiles(); return ITEMS.filter(i => i.lift && i.hit).map(i => { i.hit.getWorldPosition(P); const k = Math.hypot(T[1][2] - P.x, T[1][3] - P.z) < Math.hypot(T[0][2] - P.x, T[0][3] - P.z) ? 1 : 0; P.project(camera);
          return { k, tile: [T[k][0], T[k][1]], shown: isShown(i.hit), s: [(P.x + 1) / 2 * innerWidth, (1 - P.y) / 2 * innerHeight] }; }); })()"""
        def walk_to(x, y, start):
            g.ev(f"(() => {{ if (!liftEl.hidden) closeLiftPanel(); if (typeof CHAT !== 'undefined' && CHAT) chatClose(); player.stop(); player.obj.position.copy(cellPos({start[0]}, {start[1]})); }})()"); g.quiet(3)
            g.page.touchscreen.tap(x, y)
            for _ in range(40):
                g.quiet(8)
                if g.ev('!liftEl.hidden'): break
            r = g.ev("({ open: !liftEl.hidden, me: player.here() })"); g.ev("if (!liftEl.hidden) closeLiftPanel(); if (typeof CHAT !== 'undefined' && CHAT) chatClose()"); return r
        got = {0: [], 1: []}; T = g.ev("panelTiles().map(p => [p[0], p[1]])")
        for turn in range(4):
            for start in ((19, 9), (22, 9)):
                g.ev(GOAL5); g.ev(f"player.stop(); player.obj.position.copy(cellPos({start[0]}, {start[1]}))"); g.quiet(120); g.ev(NOGUIDE); g.ev(GOAL5); g.quiet(3)
                for p in g.ev(PAN):
                    x, y = p['s']
                    if not (4 < x < 386 and 135 < y < 730) or g.ev(f'!!crewAtScreen({x}, {y})'): continue   # (someone passing under the finger: not this try)
                    if not p['shown'] and g.ev(f"(() => {{ ndc.set({x} / innerWidth * 2 - 1, -({y} / innerHeight) * 2 + 1); ray.setFromCamera(ndc, camera); return ray.intersectObjects(ITEMS.filter(i => i.lift && i.hit && isShown(i.hit)).map(i => i.hit), false).length > 0; }})()"): continue   # (the drawn panel stands in front of this cut-away one here: the finger is on the drawn one)
                    r = walk_to(x, y, start)
                    if r['open']: got[p['k']].append((turn, start, 'drawn' if p['shown'] else 'cut away', r['me'] == p['tile']))
            g.ev("document.getElementById('rot').onclick()"); g.quiet(60)
        for k in (0, 1):
            check(len(got[k]) >= 2 and all(x[3] for x in got[k]), f"real touches on the panel at {T[k]} from both lobbies and all four turns walk you to that panel ({sum(x[3] for x in got[k])} of {len(got[k])}; cut away in {sum(x[2] == 'cut away' for x in got[k])})")
        # someone standing on the tapped panel's own tile does not send you to the other one; only no way there at all does
        g.ev(GOAL5); g.ev("player.stop(); player.obj.position.copy(cellPos(22, 9))"); g.quiet(120); g.ev(NOGUIDE); g.ev(GOAL5); g.quiet(3)
        dr = [p for p in g.ev(PAN) if 4 < p['s'][0] < 386 and 135 < p['s'][1] < 730]
        if check(bool(dr), 'a lift panel in view from the east lobby'):
            p = dr[0]; other = T[1 - p['k']]
            who = g.ev(f"(() => {{ const a = DECK_CREW.find(c => !c.settled) || DECK_CREW[0]; if (!a) return null; const c = cellPos({p['tile'][0]}, {p['tile'][1]}); a.x = c.x; a.z = c.z; a.path = []; a.settled = true; a.spot = {{ id: 'dn-test', walk: [{p['tile'][0]}, {p['tile'][1]}], onTile: true, pose: 'stand', x: c.x, z: c.z }}; a.update = () => true; a.h.set({{ x: a.x, y: a.y, z: a.z }}, a.face, 'stand'); return [a.p.id, occupiedBy(player).has('{p['tile'][0]},{p['tile'][1]}')]; }})()")
            pin = g.ev(ARROW)['at']; r = walk_to(pin[0], pin[1] - 19, (22, 9))   # the arrow's pin (their body may cover the panel itself)
            check(bool(who) and who[1] and r['open'] and r['me'] == p['tile'], f"with {who and who[0]} standing on the panel's tile {p['tile']} (taken: {who and who[1]}), a touch on the arrow's pin over that panel still walks you up to it (you at {r['me']})")
            g.ev("(() => { const a = DECK_CREW.find(c => c.spot && c.spot.id === 'dn-test'); if (a) { a.spot = null; a.settled = false; a.x = cellPos(2, 9).x; } })()"); g.quiet(3)
            g.ev("player.stop(); player.obj.position.copy(cellPos(22, 9))"); g.quiet(120); pin = g.ev(ARROW)['at']
            g.ev(f"BLOCKED.add('{p['tile'][0]},{p['tile'][1]}')"); r = walk_to(pin[0], pin[1] - 19, (22, 9)); g.ev(f"BLOCKED.delete('{p['tile'][0]},{p['tile'][1]}')")
            check(r['open'] and r['me'] == other, f"with no way at all to the panel's tile (blocked for the test), the same touch walks you to the other panel {other} (you at {r['me']})")

def part_c(pw, path):
    print('C. Each switch off, in a copy')
    src = pathlib.Path(path).read_text()
    off = WORK / 'test' / ('_dn_off_' + RUN_ID + pathlib.Path(path).name); off.write_text(flip(flip(src, 'DOORNAV101_ON', False), 'LIFTTAP101_ON', False))
    g = Phone(pw, str(off)); g.step(30); g.ev(NOGUIDE)
    bunk = g.ev("(DECKS[4].places.find(p => p.room === 'e' && p.type === 'bed') || {}).id")
    g.ev(f"setGoal({{ deck: 4, place: '{bunk}', label: 'A bunk in Bunk 5' }})"); place(g, (7, 2)); g.settle(); a = g.ev(ARROW)
    check(a['atGoal'] and a['plans'] == 0 and not a['doors'], f"DOORNAV101_ON off: from Bunk 1 the arrow is straight at the bunk in Bunk 5 ({a['at']}), nothing planned")
    g.ev(STUBS); g.ev(GOAL5); place(g, (19, 9)); g.quiet(150); g.ev(NOGUIDE); g.ev(GOAL5); g.settle(3); a = g.ev(ARROW); st = here(g); g.ev('window.__stub()')
    res = [(n, touch(g, st, x, y)[0]) for n, x, y in arrow_points(a)]
    check(sum(c == 'L' for _, c in res) < len(res), 'LIFTTAP101_ON off: from the west lobby (the car\'s wall cut away) the same touches do not all call the lift: ' + ', '.join(f'{n} {c}' for n, c in res))
    pe = [e for e in g.errors if 'pageerror' in e]; check(not pe, f'no page errors with both off {pe[:3]}')
    g.close()

def run(path):
    src = pathlib.Path(path).read_text()
    if not check('const DOORNAV101_ON = true;' in src and 'const LIFTTAP101_ON = true;' in src and 'function dn101Aim' in src and 'function lift101At' in src, 'the build has DOORNAV101_ON and LIFTTAP101_ON, both on'): return
    with sync_playwright() as pw:
        g = Phone(pw, path); g.step(30)
        if check(g.ev('deckDef.num') == 4, 'the test game starts on Deck 4'):
            part_a(g); part_b(g)
        pe = [e for e in g.errors if 'pageerror' in e]; check(not pe, f'no page errors {pe[:3]}')
        g.close()
        part_c(pw, path)

run(sys.argv[1] if len(sys.argv) > 1 else 'starship-cadet.html')
print('DOORNAV CHECK OK' if ok else 'DOORNAV CHECK FAILED')
sys.exit(0 if ok else 1)
