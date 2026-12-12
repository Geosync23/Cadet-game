import sys, pathlib, json
exec(pathlib.Path('/tmp/claude-0/s/159500384578/scratchpad/u/cadet_test.py').read_text().split("a, shots = run(")[0])
with sync_playwright() as pw:
    g = Game(pw, sys.argv[1], w=390, h=844)
    g.step(30)
    print('need row', g.ev("(() => { const r = TEACH.find(x => x[0] === 't:need97'); return JSON.stringify([!!r, r && r[1]({ d: 2, n: { hunger: 80, energy: 45 } }), r && r[1]({ d: 2, n: { hunger: 80, energy: 75 } }), r && r[2]()]); })()"))
    # the device tip, three times: force a long work act
    out = []
    for d in (1, 1, 2, 2, 3, 4):
        r = g.ev("(() => { SHIP.time.day = %d; const keep = ACT; ACT = { phase: 'do', kind: [...WORK_ACTS][0], def: { mins: 12 }, done: 1 }; let ok; try { ok = tp997DevWork(performance.now()); } finally { ACT = keep; } const q = TIP_Q.map(x => x.id + ': ' + x.text); while (TIP_Q.length) tipDone(); return JSON.stringify([%d, ok, q]); })()" % (d, d))
        out.append(r)
    for o in out: print('devwork', o[:260])
    print('errors', [e for e in g.errors if 'GPU stall' not in e][:5])
    g.close()
