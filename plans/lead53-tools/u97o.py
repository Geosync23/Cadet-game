import sys, pathlib, json
exec(pathlib.Path('/tmp/claude-0/s/159500384578/scratchpad/u/cadet_test.py').read_text().split("a, shots = run(")[0])
with sync_playwright() as pw:
    g = Game(pw, sys.argv[1], w=390, h=844)
    g.step(30); g.ev("tipShow('x97', TRK97_N0[0])"); g.step(10); g.ev('trkOpen()'); g.step(20); g.shot('/tmp/claude-0/s/159500384578/scratchpad/probe/u97_open2.png')
    print(g.ev("JSON.stringify([trkEl.getBoundingClientRect().bottom, pointTip().top, trkEl.style.maxHeight])"))
    g.ev('tipDone()'); g.step(10); print(g.ev("JSON.stringify([trkEl.style.maxHeight, trkEl.getBoundingClientRect().bottom])"))
    g.close()
