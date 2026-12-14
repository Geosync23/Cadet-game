#!/usr/bin/env python3
# pin_check.py <game.html>: JOBPIN101_ON. For every Tier 1 machine: with its repair in your hands the arrow's label starts
# "Tap to", the pin stands on the machine (within 2.5 m of where you stand to work), and one tap on the pin starts the job.
import sys, json
exec(open(__file__.replace('pin_check.py', 'cadet_test.py')).read().split("a, shots = run(")[0])
fails = []
with sync_playwright() as pw:
    g = Game(pw, sys.argv[1], 390, 800); g.ev("SHIP.device.settings.tips = false; setShipNow(2 * 1440 + 600)"); g.step(5)
    if not g.ev("typeof JOBPIN101_ON !== 'undefined' && JOBPIN101_ON"): print('PIN CHECK OK (not yet: no JOBPIN101_ON in this build)'); sys.exit(0)
    ms = g.ev("machineList().filter(m => !m.stub && m.at && (MACHINE_KINDS[m.kind] || {}).tier === 1).map(m => [m.id, m.deck])")
    for mid, deck in ms:
        g.ev(f"""(() => {{ if (ACT) actEnd(true); for (const j of SHIP.jobs) if (j.claimedBy === 'you') {{ j.status = 'done'; j.claimedBy = null; }} SHIP.player.work = null; SHIP.player.track = undefined; TIP_Q.length = 0; for (const k in SHIP.player.needs) if (typeof SHIP.player.needs[k] === 'number') SHIP.player.needs[k] = 90; if (!SHIP.career && typeof careerInit === 'function') careerInit(); if (SHIP.career) {{ SHIP.career.ci = Math.max(1, Math.floor(shipNow())); SHIP.career.co = 0; }}
          goToDeck({deck}); const t = shipNow(), m = machineById({json.dumps(mid)}), part = MACHINE_KINDS[m.kind].part;
          const j = {{ id: 'pin-' + m.id + '@' + Math.floor(t), machine: m.id, deck: m.deck, room: m.room, kind: 'repair', urgency: 1, posted: t, found: t, claimedBy: 'you', status: 'claimed', start: t, parts: [part], title: 'Repair' }};
          SHIP.jobs.push(j); MACH_REV++; SHIP.player.carry = [part]; const mw = myWork(); if (mw) mw.w.seen = true;
          const sp = placeSpot(panelPlace(m.id)); player.obj.position.copy(cellPos(...sp.walk)); player.stop(); }})()""")
        g.step(50)
        s = g.ev("(() => { const e = document.getElementById('ixGoal'), g = goalNow(), k = e && !e.hidden ? [...e.children].map(c => { const r = c.getBoundingClientRect(); return [c.className, Math.round(r.left + r.width / 2), Math.round(r.top + r.height / 2)]; }) : null, p = g && g.mach ? jobPin101(g.mach) : null, s = g && g.place ? placeSpot(g.place) : null; return { label: g && g.label, pin: k && k.find(c => c[0] === 'ixpin'), off: p && s ? Math.hypot(p.x - s.x, p.z - s.z) : null }; })()")
        why = None
        if not s['label'] or not s['label'].startswith('Tap to repair the '): why = f"label {s['label']!r}"
        elif not s['pin'] or not (0 < s['pin'][1] < 390 and 0 < s['pin'][2] < 800): why = f"the pin is not on the screen ({s['pin']})"
        elif s['off'] is None or s['off'] > 2.5: why = f"the pin is {s['off']} m from the standing spot"
        else:
            g.page.mouse.click(s['pin'][1], s['pin'][2]); st = None
            for q in range(40):
                g.step(10); st = g.ev("ACT ? [ACT.kind, ACT.phase, !!ACT.o.repair] : null")
                if st and st[0] == 'job' and st[1] == 'do': break
            if not (st and st[0] == 'job'): why = f'a tap on the pin did not start the job ({st})'
        print(f"  {mid}: {s['label']} | pin {s['pin'] and s['pin'][1:]} | {'OK' if not why else 'FAIL ' + why}")
        if why: fails.append(f'{mid}: {why}')
    if g.errors: fails.append(f'page errors: {g.errors[:3]}')
    g.close()
print('PIN CHECK ' + ('OK' if not fails else f'FAILED ({len(fails)})'))
sys.exit(1 if fails else 0)
