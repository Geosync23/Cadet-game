# lead 53's full round, alone: every check of plans/round-fable.md's table, 3 lanes, then the alone ones in turn
import subprocess, threading, time, os, re, sys, queue, pathlib
S = '/tmp/claude-0/s/159500384578/scratchpad'; W = S + '/u'; B = 'starship-cadet.html'; L = S + '/round/logs'; P = S + '/round'
OLD = P + '/base96.html'; ARROFF = P + '/u97_off.html'; P5OFF = P + '/p5_off.html'; FIXOFF = P + '/fix_off.html'; BOTHOFF = P + '/both_off.html'; TPOFF = P + '/tp_off.html'
G1 = "idle save calls touch walk pick lift door day games unplug odd"
G2 = "shut off quiet base deck pick1 panels api lists tiles disc screens marks touch3 drop settings a11y firstuse cards clock devpad edge savesland sound saves words"
G3 = "m19 m20 s5cases s6cases vessel ending m21 m24 team m23 deck6 promo4 promo3"
G4 = "nights mentor props jobs2 beam court"
J = [  # name, seconds guessed, command
 ('interactions', 2300, f'python3 interactions_check.py {B}'),
 ('ctl_G2', 2400, f'python3 controller_check.py {B} {G2}'), ('ctl_G3', 2300, f'python3 controller_check.py {B} {G3}'),
 ('ctl_G1', 1400, f'python3 controller_check.py {B} {G1}'), ('ctl_G4', 400, f'python3 controller_check.py {B} {G4}'),
 ('arrows_default', 1800, f'python3 arrows_check.py {B}'), ('arrows_step5', 310, f'python3 arrows_check.py {B} step5'),
 ('arrows_step6', 530, f'python3 arrows_check.py {B} step6 asis teachoff track skiptea'), ('arrows_endstay', 850, f'python3 arrows_check.py {B} endstay'),
 ('arrows_endgo', 600, f'python3 arrows_check.py {B} endgo'), ('arrows_pointer', 260, f'python3 arrows_pointer_check.py {B}'),
 ('arrows_d', 80, f'python3 arrows_d_check.py {B}'), ('arrows_f', 40, f'python3 arrows_f_check.py {B}'),
 ('intro', 2500, f'python3 intro_check.py {B}'), ('intro_dinner', 120, f'python3 intro_check.py {B} --dinner'), ('intro_firsts', 60, f'python3 intro_check.py {B} --firsts'),
 ('events', 850, f'python3 events_check.py {B}'), ('cadet_vs_old', 120, f'python3 cadet_test.py {OLD} {B}'), ('cadet_off_vs_old', 120, f'python3 cadet_test.py {OLD} {ARROFF}'),
 ('robust', 560, f'python3 robust_check.py {B}'), ('frp', 490, f'python3 frp_check.py {B}'), ('lines', 20, f'python3 lines_check.py {B}'),
 ('player', 420, f'python3 player_check.py {B}'), ('bubble', 750, f'python3 bubble_check.py {B}'), ('puzzle', 170, f'python3 puzzle_check.py {B}'),
 ('social', 40, f'python3 social_check.py {B}'), ('talk', 50, f'python3 talk_check.py {B}'), ('p5retry_probe', 40, f'python3 p5retry_probe.py {P5OFF}'),
 ('path', 60, f'python3 path_check.py {B}'), ('arc', 30, f'python3 arc_check.py {B}'),
 ('pf_f1_old_new', 70, f'python3 plans/rv31-probes/pf_f1_same.py {OLD} {B} 10'), ('pf_f1_old_arroff', 70, f'python3 plans/rv31-probes/pf_f1_same.py {OLD} {ARROFF} 10'),
 ('promo_sight', 20, f'python3 promo_sight_check.py {B}'), ('ending', 150, f'python3 ending_check.py {B}'), ('devmode', 870, f'python3 devmode_check.py {B}'), ('dev_arrow', 180, f'python3 dev_arrow_check.py {B}'),
 ('career', 180, f'python3 career_check.py {B}'), ('appt', 750, f'python3 appt_check.py {B}'), ('saves', 230, f'python3 saves_check.py {B}'), ('title', 200, f'python3 title_check.py {B}'),
 ('fixtap_probe', 60, f'python3 fixtap_probe.py {FIXOFF}'), ('fixtap_reach', 60, f'python3 plans/rv31-probes/fixtap_reach.py {B}'), ('fixtap_click', 60, f'python3 plans/rv31-probes/fixtap_click.py {FIXOFF} {B}'),
 ('cr1', 15, f'python3 cr1_check.py {B}'), ('p926', 560, f'python3 p926_check.py {B}'), ('fresh_walk', 350, f'python3 plans/rv32-probes/fresh_walk.py {B} 3 {P}/fw-0994r.json'),
 ('one_byte', 5, f'python3 tools/one_byte.py --check {B}'), ('cr2', 60, f'python3 cr2_check.py {B}'), ('drill', 120, f'python3 plans/tb7-probes/drill.py {B}'),
 ('tp9991', 60, f'python3 plans/tp2-probes/tp9991_probe.py {TPOFF}'), ('simprobe', 120, f'python3 plans/ev2-probes/simprobe.py {B}'),
 ('machine', 60, f'python3 machine_check.py {B}'), ('mech', 600, f'python3 mech_check.py {B}'), ('bigevents', 300, f'python3 bigevents_check.py {B}'),
 ('fridays', 240, f'python3 fridays_check.py {B}'), ('disc', 180, f'python3 disc_check.py {B}'), ('tiles', 180, f'python3 tiles_check.py {B}'), ('join', 180, f'python3 join_check.py {B}'),
 ('food_1_7', 150, f'python3 food_check.py {B} 1 7'), ('food_11_4', 150, f'python3 food_check.py {B} 11 4'), ('clothes', 120, f'python3 clothes_check.py {B}'),
 ('stories', 300, f'python3 stories_check.py {B} 36'), ('promo_beats', 120, f'python3 promo_beats_check.py {B}'), ('weekend', 300, f'python3 weekend_check.py {B}'),
 ('p5retry_break', 120, f'python3 plans/rv31-probes/p5retry_break.py {BOTHOFF} {B}'),
 ('device', 900, f'python3 device_check.py {B}'), ('title_old', 300, f'python3 title_check.py {OLD}'),
 ('ctl_promo3', 300, f'python3 controller_check.py {B} promo3'), ('ctl_promo3_old', 300, f'python3 controller_check.py {OLD} promo3'),
 ('ctl_nights', 200, f'python3 controller_check.py {B} nights'), ('ctl_nights_old', 200, f'python3 controller_check.py {OLD} nights'),
 ('interactions_old', 2300, f'python3 interactions_check.py {OLD}'),
] + [(f'day{d}', 420, f'python3 day_check.py {B} {d}') for d in range(28)]
ALONE = [('sound', f'python3 sound_check.py {B}'), ('lines_day', f'python3 lines_check.py {B} --day'), ('perf', f'python3 perf_check.py {B} {OLD}')]
only = set(sys.argv[2:]) if len(sys.argv) > 2 else None
lock = threading.Lock()
def run(name, cmd, lane):
    w = f'{S}/round/work-{lane}'; os.makedirs(w + '/test', exist_ok=True)
    for k in ('three', 'acorn'):
        if not os.path.exists(f'{w}/{k}'): os.symlink(f'{S}/work/{k}', f'{w}/{k}')
    env = dict(os.environ, CADET_WORK=w, CADET_CHROME='/opt/pw-browsers/chromium'); t0 = time.time()
    with open(f'{L}/{name}.log', 'w') as f: rc = subprocess.call(cmd, shell=True, cwd=W, env=env, stdout=f, stderr=subprocess.STDOUT)
    txt = open(f'{L}/{name}.log', errors='replace').read()
    last = [l for l in txt.split('\n') if re.search(r'OK|FAIL|PASS|IDENTICAL|DIFFERENCES', l)]
    with lock: open(f'{P}/summary.md', 'a').write(f"| {name} | exit {rc} | {int(time.time() - t0)} s | {(last[-1] if last else '').strip()[:140]} | skipped {txt.count('skipped')} | fail-lines {len(re.findall('FAIL', txt))} |\n")
if sys.argv[1] == 'lanes':
    q = queue.Queue()
    for j in sorted(J, key=lambda x: -x[1]):
        if only is None or j[0] in only: q.put(j)
    def worker(i):
        while True:
            try: n, _, c = q.get_nowait()
            except queue.Empty: return
            run(n, c, i)
    ts = [threading.Thread(target=worker, args=(i,)) for i in range(3)]
    [t.start() for t in ts]; [t.join() for t in ts]
    open(f'{P}/summary.md', 'a').write('LANES_DONE\n')
else:
    for n, c in ALONE:
        if only is None or n in only: run(n, c, 'alone')
    open(f'{P}/summary.md', 'a').write('ALONE_DONE\n')
