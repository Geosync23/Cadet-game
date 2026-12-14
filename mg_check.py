#!/usr/bin/env python3
# mg_check.py <game.html>: the minigame version's windows (section 15m, MINIGAME_ON).
#   off in a check's browser unless ?mg is in the address (so every other check plays the game as before);
#   with it on: a repair opens its window, the progress bar hides, a tip waits, the activity cannot end while you play,
#   winning collapses the window and the usual bar (or the job's end) follows, Skip gives the plain bar back,
#   and every game in MG.GAMES opens, draws and takes a press without an error.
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
    check(not g.errors, f'page errors: {g.errors[:3]}')
    g.close()
print('MG CHECK ' + ('OK' if not fails else f'FAILED ({len(fails)})'))
sys.exit(1 if fails else 0)
