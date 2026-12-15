#!/usr/bin/env python3
# mg_check.py <game.html>: the minigame version's windows (section 15m, MINIGAME_ON).
#   off in a check's browser unless ?mg is in the address (so every other check plays the game as before);
#   with it on: a repair opens its window, the progress bar hides, a tip waits, the activity cannot end while you play,
#   winning collapses the window and the usual bar (or the job's end) follows, Skip gives the plain bar back,
#   and every game in MG.GAMES opens, draws and takes a press without an error.
#   The lesson steps with their own cards (F to I): tuning's turn, a round's look, tracing's reading and the burst pipe's
#   valve each open their window; winning gives what the old card gave; Skip gives the old card (or its answer) back.
#   Demo mode (J, K): watching a lesson's teacher the game plays itself (your press does nothing, it solves itself, it
#   closes); in a lesson with no watching the demo comes first, then your turn.
import sys, json, re, time, pathlib
exec(open(__file__.replace('mg_check.py', 'cadet_test.py')).read().split("a, shots = run(")[0])
SRC = sys.argv[1]
ARROWS = re.search(r'ARROWS_ON = """(.*?)"""', pathlib.Path(__file__).with_name('interactions_check.py').read_text(), re.S).group(1)
fails = []
def check(c, msg):
    if not c: fails.append(msg); print('  FAIL', msg)
    return bool(c)
JOB = r"""(kind => { if (ACT) actEnd(true); const was = myJob(); if (was) { if (was.workDone && typeof turnInJob === 'function') turnInJob(was.id); else dropJob(was.id); } SHIP.player.carry = []; SHIP.player.work = null;
  const id = jobReserve(kind, SHIP.time.day, Math.max(0, SHIP.time.min - 1), 3); if (!id || !claimJob(id)) return null;
  const mw = myWork(), j = mw.j, m = machineById(j.machine); mw.w.fitted = j.parts.slice(); mw.w.seen = true; goToDeck(m.deck);
  return [id, j.parts, m.deck, j.kind]; })"""
START = "(() => { actStart('job', panelPlace(myJob().machine), { title: 'Check' }); return !!ACT; })()"
ST = "(() => ({ act: ACT ? [ACT.kind, ACT.phase, Math.round(ACT.done * 10) / 10, Math.round(ACT.def.mins * 10) / 10, !!ACT.o.repair] : null, mg: MG.state(), bar: (p => p && p.title)(actProgress()), cv: (e => !!e && !e.hidden)(document.getElementById('mgCv')), tip: (e => !!e && !e.hidden)(document.getElementById('devTip')), done: (j => !!j && !!j.workDone)(myJob()) }))()"
with sync_playwright() as pw:
    g = Game(pw, SRC, 390, 780)
    def at_machine(kind):
        j = g.ev(JOB + f"({json.dumps(kind)})"); g.step(5)
        if not check(j, f'setup: no reserved {kind} job'): return None
        g.ev(START)
        for k in range(120):
            g.step(10)
            if g.ev("!!ACT && ACT.phase === 'do' && !!ACT.o.repair"): break
        return j
    print('mg_check on', SRC)
    check(g.ev("MINIGAME_ON === true && typeof MG === 'object' && Object.keys(MG.GAMES).length") == 36, 'the switch is on and all 36 games are there')
    check(g.ev("MG.live()") is False, "a check's browser without ?mg: the minigames are off")
    g.ev(ARROWS); g.ev("SHIP.device.settings.tips = true; setShipNow(2 * 1440 + 600); typeof machinesNow === 'function' && machinesNow()"); g.step(5)
    # A. off: the game as before
    j = at_machine('lights'); s = g.ev(ST); print('  off:', j, s)
    check(s['act'] and s['act'][1] == 'do' and s['bar'] == 'Repairing' and s['mg'] is None and not s['cv'], f'off: a repair shows its bar and no window ({s})')
    # B. on: the window, the bar hidden, a tip held, the end held
    g.ev("URL_FLAGS.set('mg', '1')"); check(g.ev("MG.live()") is True, 'with ?mg the minigames are live')
    j = at_machine('oven'); g.step(3); s = g.ev(ST); print('  on:', j, s)
    ok = check(s['mg'] and not s['mg']['won'] and s['cv'] and s['bar'] is None, f'on: a repair opens its window and hides the bar ({s})')
    if ok:
        check(' · ' in s['mg']['title'] and s['mg']['hint'], f"on: the window is titled for the machine and the part, with a hint ({s['mg']})")
        r = s['mg']['rect']; check(r and r['w'] <= 380 and r['y'] + r['h'] <= 780 and r['y'] > 250, f'on: the window sits in the lower part of a phone screen ({r})')
        # a speech bubble from someone standing behind the window sits above it
        lim = g.ev("MG.top()"); g.ev("bubbleSay(player, 'A test line from behind the window.', 6)"); g.step(8)
        bb = g.ev("(e => e ? (r => [Math.round(r.top), Math.round(r.bottom), getComputedStyle(e.parentNode).display])(e.getBoundingClientRect()) : null)(document.querySelector('.bub'))"); print('  bubble:', bb, 'limit', lim, 'window top', r['y'])
        check(lim and lim < r['y'] and bb and bb[1] <= r['y'] - 30 and bb[0] >= 0, f'on: a speech bubble behind the window is lifted clear of it ({bb}, limit {lim}, window {r["y"]})')
        g.ev("tipShow('t:mgcheck', 'A test tip.')"); g.step(3); check(not g.ev(ST)['tip'], 'on: a tip waits while the window is up')
        g.ev("ACT.done = ACT.def.mins + 5"); g.step(30); s = g.ev(ST)
        check(s['act'] and s['act'][1] == 'do' and s['mg'] and not s['done'], f'on: the job cannot end while you are still playing ({s})')
        g.ev("MG.win()"); time.sleep(1.1); g.step(40); s = g.ev(ST); print('  won late:', s)
        check(s['mg'] is None and not s['cv'], f'won: the window collapses ({s})')
        check(s['done'] or s['act'] is None or s['act'][1] != 'do', f'won after the bar ran out: the job ends at once ({s})')
        check(s['tip'], f'won: the tip that waited shows ({s})')
    # C. won early: the usual bar for what is left
    j = at_machine('washer'); g.step(3); s = g.ev(ST)
    if check(s['mg'], f'early: the window opens ({s})'):
        g.ev("MG.win()"); time.sleep(1.1); g.step(35); s = g.ev(ST); print("  won early:", s)
        check(s['mg'] is None and s['bar'] == 'Repairing' and s['act'] and s['act'][1] == 'do', f'won early: the window collapses and the usual bar shows the rest ({s})')
        g.ev("ACT.done = ACT.def.mins"); g.step(40); s = g.ev(ST); check(s['done'] or s['act'] is None or s['act'][1] != 'do', f'won early: the job ends when its bar does ({s})')
    # D. Skip: the plain bar
    j = at_machine('range'); g.step(3); s = g.ev(ST)
    if check(s['mg'], f'skip: the window opens ({s})'):
        r = s['mg']['rect']; g.page.mouse.click(r['x'] + r['w'] - 40, r['y'] + 17); g.step(4); s = g.ev(ST); print('  skipped:', s)
        check(s['mg'] is None and s['bar'] == 'Repairing' and s['act'] and s['act'][1] == 'do', f'Skip: the window goes and the plain bar carries on ({s})')
    # E. every game opens, draws and takes a press
    j = at_machine('chiller'); g.step(3)
    if check(g.ev("!!ACT && ACT.phase === 'do'"), 'every game: setup'):
        g.ev("ACT.def.mins = 99999"); bad = []
        for name in g.ev("Object.keys(MG.GAMES)"):
            n0 = len(g.errors); ok = g.ev(f"MG.force({json.dumps(name)})"); g.step(4); s = g.ev("MG.state()")
            if not (ok and s and s['rect'] and s['hint']): bad.append(f'{name}: did not open ({s})'); continue
            r = s['rect']; cx, cy = r['x'] + r['w'] / 2, r['y'] + r['h'] * .55
            g.page.mouse.move(cx, cy); g.page.mouse.down(); g.page.mouse.move(cx + 40, cy + 25, steps=3); g.step(3); g.page.mouse.up(); g.step(3)
            s = g.ev("MG.state()"); w = g.ev("!!player && !!ACT && ACT.phase === 'do'")
            if not s: bad.append(f'{name}: closed itself after a press')
            if not w: bad.append(f'{name}: a press in the window reached the game and ended the activity')
            if len(g.errors) > n0: bad.append(f'{name}: {g.errors[n0:][:2]}')
        print(f'  every game: {len(bad)} problems'); [print('   ', b) for b in bad[:12]]
        check(not bad, f'every game opens, draws and takes a press ({len(bad)} problems: {bad[:3]})')
        g.ev("MG.skip()")
    # F. Settings' "Minigames only once": off by default; on, a kind finished once opens no window again
    st = g.ev("[SHIP.device.settings.mgOnce === true, (SHIP.device.settings.mgDone || []).slice()]"); print('  setting:', st)
    check(st[0] is False and 'pumpPip' in st[1] or 'relayPip' in st[1], f'the games you finish are remembered, and the setting starts off ({st})')
    j = at_machine('again'); g.step(3); s = g.ev(ST); name = g.ev("MG.state() && MG.state().title")
    if check(s['mg'], f'only once, off: the window still opens ({s})'):
        g.ev("MG.win()"); time.sleep(1.1); g.step(35); g.ev("SHIP.device.settings.mgOnce = true")
        j = at_machine('again'); g.step(3); s = g.ev(ST); print('  only once, on:', s)
        check(s['mg'] is None and s['bar'] == 'Repairing', f'only once, on: a kind done before is just the bar ({s})')
        check(g.ev("(() => { const v = DEVICE_APPS.get('settings').view(); return JSON.stringify(v).includes('Minigames only once'); })()"), 'Settings lists the choice')
    g.ev("SHIP.device.settings.mgOnce = false")
    # ---- the lesson steps (workStep cards) ----
    MK = r"""(mk => { if (ACT) actEnd(true); if (DEV.choose) devChosen(-1); let was = myJob(); if (was) { if (was.workDone && typeof turnInJob === 'function') turnInJob(was.id); else dropJob(was.id); }
      was = myJob(); if (was) { was.status = 'done'; was.doneBy = 'you'; was.doneAt = shipNow(); }
      SHIP.player.carry = []; SHIP.player.work = null; SHIP.player.wsteps = []; if (SHIP.works) SHIP.works.cur = null;
      const j = mk(); if (!j) return null; SHIP.jobs = SHIP.jobs.filter(x => x === j || x.id !== j.id); if (!SHIP.jobs.includes(j)) SHIP.jobs.push(j); MACH_REV++;
      if (!claimJob(j.id)) { j.claimedBy = 'you'; j.status = 'claimed'; j.start = shipNow(); }
      goToDeck(j.deck); return j.id; })"""
    STEPK = "(k => { const j = myJob(); return !!j && workStep(j, jobStops(j)[k], k); })"
    ST2 = """(() => ({ act: ACT ? [ACT.kind, ACT.phase, ACT.o.how || null] : null, mg: MG.state(), card: !!DEV.choose, bar: (p => p && p.title)(actProgress()),
      job: (j => j ? { id: j.id, done: !!j.workDone, steps: (j.stepsDone || []).slice(), res: j.res || null } : null)(myJob()), ws: SHIP.player.wsteps.length }))()"""
    def mg(on): g.ev("URL_FLAGS.set('mg', '1')" if on else "URL_FLAGS.delete('mg')")
    def at_step(mk, k='0', label=''):
        j = g.ev(MK + f"({mk})"); g.step(5)
        if not check(j, f'{label}: setup, no job'): return None
        kk = g.ev(k) if isinstance(k, str) and not k.isdigit() else int(k)
        if not check(isinstance(kk, int) and kk >= 0 and g.ev(STEPK + f"({kk})"), f'{label}: setup, the step did not start (stop {kk})'): return None
        return kk if wait_do(label) else None
    def wait_do(label):
        for _ in range(150):
            g.step(10)
            if g.ev("!!ACT && ACT.kind === 'workStep' && ACT.phase === 'do'"): g.step(4); return True
        return check(False, f'{label}: setup, never got to the step')
    def win():
        g.ev("MG.win()"); time.sleep(.1); g.step(34)
    def skip_click(s):
        r = s['mg']['rect']; g.page.mouse.click(r['x'] + r['w'] - 40, r['y'] + 17); g.step(4)
    # F. tuning's turn (Day 4): the knob game stands in for the minus / plus card
    TUNE = "() => { tuneSet(%s, %d); return tuneJob(%s, shipNow()); }"
    TR = "(id => ({ drift: tuneDrift(id), job: (j => j ? { done: !!j.workDone, steps: (j.stepsDone || []).slice(), res: j.res || null } : null)(myJob()), ws: SHIP.player.wsteps.length, act: ACT ? ACT.phase : null, card: !!DEV.choose, mg: MG.state() }))"
    mg(False)
    if at_step(TUNE % ("'3-oven-1'", 2, "'3-oven-1'"), '0', 'tune, old card') is not None:
        s = g.ev(ST2); check(s['card'] and s['mg'] is None, f'tune, off: the minus / plus card as before ({s})')
        g.ev("devChosen(0)"); g.step(6); g.ev("devChosen(0)"); g.step(12); old = g.ev(TR + "('3-oven-1')"); print('  tune, old card:', old)
        check(old['drift'] == 0 and old['job'] and old['job']['done'], f'tune, off: two presses of minus settle it ({old})')
        mg(True)
        if at_step(TUNE % ("'3-oven-2'", 2, "'3-oven-2'"), '0', 'tune, game') is not None:
            s = g.ev(ST2); print('  tune, game:', s['mg'] and s['mg']['title'], '| card', s['card'])
            if check(s['mg'] and 'Tune it' in s['mg']['title'] and not s['card'], f'tune: the knob game opens in place of the card ({s})'):
                g.step(40); s = g.ev(ST2); check(s['mg'] and not s['card'] and s['act'] and s['act'][1] == 'do', f'tune: the card stays away while you play ({s})')
                win(); new = g.ev(TR + "('3-oven-2')"); print('  tune, won:', new)
                check(new['mg'] is None and not new['card'], f'tune, won: the window goes and no card follows ({new})')
                check(new['drift'] == old['drift'] and new['job'] == old['job'] and new['ws'] == old['ws'], f'tune, won: the same result as the card (drift 0, the stop done with value 0, no step left over): {new} against {old}')
        if at_step(TUNE % ("'3-oven-1'", -2, "'3-oven-1'"), '0', 'tune, skip') is not None:
            s = g.ev(ST2)
            if check(s['mg'], f'tune, skip: the window opens ({s})'):
                skip_click(s); g.step(6); s = g.ev(ST2); check(s['mg'] is None and s['card'], f'tune, Skip: the minus / plus card comes back ({s})')
                g.ev("devChosen(1)"); g.step(6); g.ev("devChosen(1)"); g.step(12); r = g.ev(TR + "('3-oven-1')"); check(r['drift'] == 0 and r['job'] and r['job']['done'], f'tune, Skip: the card works as before ({r})')
    # G. a round's look (Day 2): the panel game over the look, then the same marks card
    ROUND = "() => roundJob(SHIP.time.day, Math.max(0, SHIP.time.min - 1), {})"
    MSTOP = "(n => { const j = myJob(), ks = j.route.map((id, k) => [id, k]).filter(([id, k]) => !roundSpot(id).check && !(j.stepsDone || []).includes(k)).map(x => x[1]); return ks.length > n ? ks[n] : -1; })"
    mg(True); k = at_step(ROUND, MSTOP + "(0)", 'round, parked')
    if k is not None:
        g.ev("actEnd(true)"); g.ev(f"(k => {{ SHIP.machines[myJob().route[k]].state = 'worn'; }})({k})"); g.step(3)
        if check(g.ev(STEPK + f"({k})") and wait_do('round, panel'), 'round, panel: the stop starts'):
            s = g.ev(ST2); gl = (s['mg'] or {}).get('glance') or {}
            if check(s['mg'] and 'Round' in s['mg']['title'] and not s['card'] and gl.get('state') == 'worn' and len(gl.get('bs') or []) == 2, f'round: the panel with two answers, its needles the machine ({s})'):
                g.ev("ACT.done = ACT.def.mins + 5"); g.step(20); s = g.ev(ST2); check(s['mg'] and not s['card'] and s['act'] and s['act'][1] == 'do', f'round, panel: it waits for your answer ({s})')
                b = gl['bs'][1]; g.page.mouse.click(b['x'], b['y']); g.step(40); s = g.ev(ST2)
                check(s['mg'] is None and not s['card'] and s['job'] and k in s['job']['steps'] and (s['job']['res'] or {}).get(str(k), {}).get('pick') == 'worn', f'round, panel: "Something\'s off" on a worn machine marks it worn, no card ({s})')
            g.ev(f"(k => {{ SHIP.machines[myJob().route[k]].state = 'healthy'; }})({k})")
    g.ev("URL_FLAGS.set('mgrounds', '1')"); k = at_step(ROUND, MSTOP + "(0)", 'round, game')
    if k is not None:
        s = g.ev(ST2); print('  round, game:', s['mg'] and s['mg']['title'], '| stop', k)
        if check(s['mg'] and 'Round' in s['mg']['title'] and s['bar'] is None and not s['card'], f'round: a look at a machine opens the panel game ({s})'):
            g.ev("ACT.done = ACT.def.mins + 5"); g.step(20); s = g.ev(ST2); check(s['mg'] and s['act'] and s['act'][1] == 'do' and not s['card'], f'round: the look does not end while you play ({s})')
            win(); s = g.ev(ST2); check(s['mg'] is None and s['card'], f'round, won: the marks card follows, as after a look ({s})')
            g.ev("devChosen(0)"); g.step(8); s = g.ev(ST2); check(s['job'] and k in s['job']['steps'] and (s['job']['res'] or {}).get(str(k), {}).get('pick') == 'fine', f'round, won: the stop is marked as the card says ({s})')
        mg(False); k2 = at_step(ROUND, MSTOP + "(0)", 'round, old')
        if check(k2 is not None, 'round, old: a machine stop starts'):
            s = g.ev(ST2); check(s['mg'] is None and s['bar'] == 'Looking', f'round, off: the plain look ({s})')
            g.ev("ACT.done = ACT.def.mins"); g.step(20); s = g.ev(ST2); check(s['card'], f'round, off: the marks card ({s})'); g.ev("devChosen(0)"); g.step(8)
            s = g.ev(ST2); check(s['job'] and k2 in s['job']['steps'] and (s['job']['res'] or {}).get(str(k2), {}).get('pick') == 'fine', f'round, off: marked ({s})')
        mg(True); k3 = g.ev(MSTOP + "(0)")
        if check(k3 >= 0 and g.ev(STEPK + f"({k3})") and wait_do('round, skip'), 'round, skip: another machine stop starts'):
            s = g.ev(ST2)
            if check(s['mg'], f'round, skip: the window opens ({s})'):
                skip_click(s); s = g.ev(ST2); check(s['mg'] is None and s['bar'] == 'Looking' and not s['card'], f'round, Skip: the plain look carries on ({s})')
                g.ev("ACT.done = ACT.def.mins"); g.step(20); s = g.ev(ST2); check(s['card'], f'round, Skip: the marks card ({s})'); g.ev("devChosen(0)"); g.step(8)
        # H. tracing's reading (Day 12): the gauge game over the pipe kit's look; its end is the reading, as ever (a stand-in for traceRead counts the calls)
        READ = """(() => { const j = myJob(), id = j.route.find(x => !roundSpot(x).check), pid = panelPlace(id), spot = placeSpot(pid);
          if (!window.__tr) { window.__tr = []; window.__trWas = traceRead; traceRead = (jj, x) => { window.__tr.push([jj.id, x]); return false; }; }
          const ok = workStep(j, { step: 'read', places: [pid], deck: j.deck, how: 'look', opts: { secs: 3, title: 'Pipe kit' } }, TRACE_READ_K, spot); if (ACT && ACT.kind === 'workStep') ACT.o.read = id; return ok; })()"""
        if check(g.ev("typeof traceRead === 'function' && typeof TRACE_READ_K === 'number'") and g.ev(READ) and wait_do('reading'), 'reading: setup'):
            s = g.ev(ST2); print('  reading:', s['mg'] and s['mg']['title'])
            if check(s['mg'] and 'Tracing' in s['mg']['title'] and s['bar'] is None, f'reading: the pipe kit look opens the gauge game ({s})'):
                g.ev("ACT.done = ACT.def.mins + 5"); g.step(20); check(g.ev("window.__tr.length") == 0 and g.ev(ST2)['mg'], 'reading: no reading is taken while you play')
                win(); g.step(20); s = g.ev(ST2); n = g.ev("window.__tr.length"); check(s['mg'] is None and n == 1 and not s['card'], f'reading, won: the reading is taken once, as at the end of a look ({n} readings, {s})')
            g.ev("ACT && actEnd(true)"); mg(False)
            if check(g.ev(READ) and wait_do('reading, old'), 'reading, old: setup'):
                g.ev("ACT.done = ACT.def.mins"); g.step(20); check(g.ev("window.__tr.length") == 2 and g.ev(ST2)['mg'] is None, 'reading, off: the plain look gives its reading')
        g.ev("if (window.__trWas) { traceRead = window.__trWas; window.__trWas = null; }"); mg(True)
    # I. making it safe (Day 8): the burst pipe's valve. You pick the valve on the card as ever; then you shut it by hand; then the pick counts
    INC = "() => incJob('burst', %d, shipNow() + %d, {})"
    SAFE = "(() => jobStops(myJob()).findIndex(s => s.step === 'safe' || s.tag === 'safe'))()"
    NV = "(() => ((DECKS[myJob().deck] || {}).valveLine || [1, 2, 3]).length)()"
    IR = "(k => (j => ({ steps: (j.stepsDone || []).slice(), pick: ((j.res || {})[k] || {}).pick || null }))(myJob()))"
    mg(False); k = at_step(INC % (4, 0), SAFE, 'valve, old')
    if k is not None:
        n = g.ev(NV); s = g.ev(ST2); check(s['card'] and s['mg'] is None, f'valve, off: the "which valve" card ({s})')
        g.ev(f"devChosen({n - 1})"); g.step(8); old = g.ev(IR + f"({k})"); print('  valve, old card:', old); check(k in old['steps'] and old['pick'], f'valve, off: the right valve makes it safe ({old})')
        mg(True); k = at_step(INC % (4, 120), SAFE, 'valve, game')
        if k is not None:
            s = g.ev(ST2); check(s['card'] and s['mg'] is None, f'valve: the card comes first, no window yet ({s})')
            g.ev(f"devChosen({n - 1})"); g.step(6); s = g.ev(ST2); r = g.ev(IR + f"({k})"); print('  valve, game:', s['mg'] and s['mg']['title'], r)
            if check(s['mg'] and 'Shut it off' in s['mg']['title'] and not s['card'] and k not in r['steps'], f'valve: after the pick the wheel game opens, the stop not done yet ({s}, {r})'):
                g.step(40); s = g.ev(ST2); check(s['mg'] and not s['card'] and s['act'] and s['act'][1] == 'do', f'valve: the card does not come back while you play ({s})')
                win(); s = g.ev(ST2); new = g.ev(IR + f"({k})"); check(s['mg'] is None and new == old, f'valve, won: the same result as the card alone: {new} against {old} ({s})')
        k = at_step(INC % (4, 240), SAFE, 'valve, skip')
        if k is not None:
            g.ev("devChosen(0)"); g.step(6); s = g.ev(ST2)
            if check(s['mg'], f'valve, skip: the window opens after a pick ({s})'):
                skip_click(s); g.step(8); s = g.ev(ST2); r = g.ev(IR + f"({k})"); check(s['mg'] is None and k not in r['steps'], f'valve, Skip on the wrong valve: the answer counts at once, and it was wrong ({s}, {r})')
                g.ev("ACT && actEnd(true)"); g.step(3)
                if check(g.ev(STEPK + f"({k})") and wait_do('valve, again'), 'valve, again: the stop starts again'):
                    g.ev(f"devChosen({n - 1})"); g.step(8); s = g.ev(ST2); r = g.ev(IR + f"({k})"); check(s['mg'] is None and k in r['steps'], f'valve: the second pick is answered at once, no second game ({s}, {r})')
    # ---- demo mode ----
    # J. watching the teacher's turn of a lesson (Tuning with Calder): the game plays itself
    WATCH = """(id => { if (ACT) actEnd(true); if (DEV.choose) devChosen(-1); const was = myJob(); if (was) dropJob(was.id); SHIP.player.wsteps = [];
      const now = shipNow(), W = worksInit(now), row = ladderRow(id), c = W.cur = { id, st: 'ask', d: worksDay(now), by: row.by[0], occ: null, j: null, w: 0 };
      const ok = trainWatch(row, c, now, false), j = SHIP.jobs.find(x => x.id === c.j), sp = j && trainSpot(j); if (!ok || !sp) return [ok, c.st, c.j, null];
      goToDeck(sp.deck); const pl = j.machine && placeSpot(panelPlace(j.machine)), p = pl && cellPos(...pl.walk); if (p) player.obj.position.set(p.x, 0, p.z); c.w = 3;
      return [ok, c.st, c.j, trainNear(sp), player.here()]; })"""
    LS = "(() => (c => c ? [c.id, c.st, c.w] : null)(SHIP.works && SHIP.works.cur))()"
    mg(True); w = g.ev(WATCH + "('m5')"); print('  demo, watch m5:', w)
    if check(w and w[0] and w[1] == 'watch' and w[3], f'demo: setup, watching Calder tune ({w})'):
        g.step(3); s = g.ev("MG.state()"); print('  demo:', s)
        if check(s and s['demo'] == 'm5' and s['standing'] and s['rect'], f'demo: a window opens while you watch, with no activity of yours ({s})'):
            who = g.ev("guideWho(SHIP.works.cur.by)")
            check(s['title'].startswith(who + ' shows you: ') and g.ev("ACT === null"), f"demo: it is titled for the teacher ({s['title']!r}, teacher {who!r})")
            g.step(3); s = g.ev("MG.state()"); check(s and s['hint'].startswith('Watch ' + who), f"demo: the hint says to watch ({s and s['hint']!r})")
            lim = g.ev("MG.top()"); r = s['rect']; g.ev("bubbleSay(player, 'Watch the machine, not the dial.', 6)"); g.step(8)
            bb = g.ev("(e => e ? (r => [Math.round(r.top), Math.round(r.bottom)])(e.getBoundingClientRect()) : null)(document.querySelector('.bub'))")
            check(lim and lim < r['y'] and bb and bb[1] <= r['y'] - 30, f'demo: a speech bubble behind the window is lifted clear of it ({bb}, limit {lim}, window {r["y"]})')
            here = g.ev("player.here()"); cx, cy = r['x'] + r['w'] * .28, r['y'] + 32 + (r['h'] - 38) * .79   # a drag across the first knob
            g.page.mouse.move(cx, cy); g.page.mouse.down(); g.page.mouse.move(cx + 60, cy - 60, steps=4); g.step(3); g.page.mouse.up(); g.step(3)
            s2 = g.ev("MG.state()"); check(s2 and not s2['won'] and g.ev("ACT === null") and g.ev("player.here()") == here and g.ev("!player.path.length"), f'demo: your press does nothing, in the window or in the game behind it ({s2})')
            n0 = len(g.errors); won = False; fing = set(); t0 = time.time()
            while time.time() - t0 < 60:
                g.step(2); time.sleep(.03); s2 = g.ev("MG.state()")
                if not s2: break
                if s2['finger']: fing.add((s2['finger']['x'] // 8, s2['finger']['y'] // 8, s2['finger']['down']))
                won = won or s2['won']
                if s2['won'] and 'Your turn next' not in s2['hint']: check(False, f"demo, solved: the hint says your turn is next ({s2['hint']!r})"); break
            print(f'  demo: solved {won}, closed {s2 is None}, {len(fing)} finger places, {time.time() - t0:.1f} s')
            check(won and s2 is None and len(g.errors) == n0, f'demo: it solves itself without an error and closes (solved {won}, state {s2}, errors {g.errors[n0:][:2]})')
            check(len(fing) >= 8 and any(f[2] for f in fing) and any(not f[2] for f in fing), f'demo: the fingertip moves and presses ({len(fing)} places)')
            g.step(20); check(g.ev("MG.state()") is None and g.ev(LS)[1] in ('watch', 'do'), f'demo: once shown it does not open again the same day ({g.ev(LS)})')
        # Skip closes a watched demo; the lesson ending closes one
        w = g.ev("(c => { c.d += 50; return c.d; })(SHIP.works.cur)"); g.step(3); s = g.ev("MG.state()")
        if check(s and s['demo'] == 'm5', f'demo, skip: a fresh one opens ({s})'):
            skip_click({'mg': s}); check(g.ev("MG.state()") is None, 'demo: Skip puts it away')
        g.ev("(c => { c.d += 50; })(SHIP.works.cur)"); g.step(3)
        if check(g.ev("(s => !!s && s.demo === 'm5')(MG.state())"), 'demo, lesson over: a fresh one opens'):
            g.ev("SHIP.works.cur.st = 'again'"); g.step(2); check(g.ev("MG.state()") is None, 'demo: it closes when the watching ends another way')
        g.ev("SHIP.works.cur = null")
    # K. a lesson with no watching (Rounds, Zeke): the first panel of your training round plays itself, then it is your turn
    LESSON = "(id => { const W = worksInit(shipNow()), j = myJob(); W.cur = { id, st: 'do', d: worksDay(shipNow()), by: ladderRow(id).by[0], occ: null, j: j.id, w: 0 }; j.train = id; return W.cur.by; })"
    j = g.ev(MK + f"({ROUND})"); g.step(5)
    if check(j, 'demo first: setup, a round'):
        by = g.ev(LESSON + "('m1')"); k = g.ev(MSTOP + "(0)"); who = g.ev(f"guideWho({json.dumps(by)})")
        if check(k >= 0 and g.ev(STEPK + f"({k})") and wait_do('demo first'), 'demo first: the look starts'):
            s = g.ev(ST2); print('  demo first:', s['mg'])
            if check(s['mg'] and s['mg']['demo'] == 'm1' and s['mg']['then'] and not s['mg']['standing'] and s['mg']['title'].startswith(who + ' shows you: '), f'demo first: the lesson\'s first panel opens as {who} showing you ({s})'):
                g.ev("ACT.done = ACT.def.mins + 5"); n0 = len(g.errors); t0 = time.time(); turn = None
                while time.time() - t0 < 60:
                    g.step(2); time.sleep(.03); s = g.ev(ST2)
                    if not s['mg'] or not s['mg']['demo']: turn = s; break
                print(f'  demo first: your turn after {time.time() - t0:.1f} s:', turn and turn['mg'])
                if check(turn and turn['mg'] and not turn['mg']['won'] and 'Round' in turn['mg']['title'] and turn['act'] and turn['act'][1] == 'do' and not turn['card'] and len(g.errors) == n0, f'demo first: then the same game opens for you, the look still held ({turn}, errors {g.errors[n0:][:2]})'):
                    win(); s = g.ev(ST2); check(s['mg'] is None and s['card'], f'demo first: your turn won, the marks card follows ({s})'); g.ev("devChosen(0)"); g.step(8)
                k = g.ev(MSTOP + "(0)")
                if check(k >= 0 and g.ev(STEPK + f"({k})") and wait_do('demo once'), 'demo once: the next look starts'):
                    s = g.ev(ST2); check(s['mg'] and not s['mg']['demo'], f'demo first: only once; the next panel is yours straight away ({s})'); g.ev("MG.skip()"); g.ev("ACT && actEnd(true)")
                g.ev("SHIP.works.cur.d += 50"); k = g.ev(MSTOP + "(0)")
                if check(k >= 0 and g.ev(STEPK + f"({k})") and wait_do('demo skip'), 'demo first, skip: the next look starts'):
                    s = g.ev(ST2)
                    if check(s['mg'] and s['mg']['demo'] == 'm1', f'demo first, skip: a fresh demo ({s})'):
                        skip_click(s); s = g.ev(ST2); check(s['mg'] and not s['mg']['demo'] and 'Round' in s['mg']['title'], f'demo first: Skip goes straight to your turn ({s})')
        g.ev("MG.skip(); if (ACT) actEnd(true); if (DEV.choose) devChosen(-1); SHIP.works.cur = null")
    g.ev("URL_FLAGS.delete('mgrounds')")
    check(g.ev("Object.keys(MG.LESSON).every(id => { const f = MG.LESSON[id][1]; return typeof MG.GAMES[MG.LESSON[id][0]] === 'function' && typeof f === 'function'; })"), 'every lesson with a demo names a game')
    check(not g.errors, f'page errors: {g.errors[:3]}')
    g.close()
print('MG CHECK ' + ('OK' if not fails else f'FAILED ({len(fails)})'))
sys.exit(1 if fails else 0)
