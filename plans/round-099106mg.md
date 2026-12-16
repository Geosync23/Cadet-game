# Full round on 0.99.106-minigame (Dec 16, 12:54 AM to 4:32 AM Eastern)

Game file sha256 f0cc3ac67b67848319851aae9177f80480516ddbfa113891bb32043366cc8889 (commit 29d7a063). 107 rows. Run in two parts (the waiter's time limit); the second part ran the 54 checks not yet done.

New failure: mech (m21 parts order). Cause: the test counted the net change on the Stores shelf over four days, and with the assigned shadowing hour on, a crew job used one filter from the shelf in those days. The same line fails with the duty off in another ship state, so it is the test, not the game. mech_check.py now counts what arrives. Rerun on the same game file: MECH CHECK OK.

Known-old or expected rows: day14, ctl_G4, ctl_nights, ctl_nights_old, title, title_old, ctl_promo3_old, cadet_vs_old, pf_f1_old_new, appt's 4 planted lines.

| check | exit | time | last line | skipped | fail lines |
|---|---|---|---|---|---|
| ctl_G2 | exit 0 | 1160 s | CONTROLLER CHECK OK | skipped 59 | fail-lines 0 |
| intro | exit 0 | 1497 s | OK | skipped 0 | fail-lines 0 |
| interactions | exit 0 | 1633 s | INTERACTIONS CHECK OK | skipped 0 | fail-lines 0 |
| ctl_G3 | exit 0 | 1005 s | CONTROLLER CHECK OK | skipped 0 | fail-lines 0 |
| ctl_G1 | exit 0 | 893 s | CONTROLLER CHECK OK | skipped 0 | fail-lines 0 |
| interactions_old | exit 0 | 1624 s | INTERACTIONS CHECK OK | skipped 0 | fail-lines 0 |
| device | exit 0 | 87 s | device_check: OK | skipped 0 | fail-lines 0 |
| arrows_default | exit 0 | 1544 s | ARROWS CHECK OK | skipped 0 | fail-lines 0 |
| events | exit 0 | 750 s | EVENTS CHECK OK | skipped 0 | fail-lines 0 |
| devmode | exit 0 | 811 s | DEVMODE CHECK OK | skipped 0 | fail-lines 0 |
| arrows_endstay | exit 0 | 921 s | ARROWS CHECK OK | skipped 0 | fail-lines 0 |
| bubble | exit 0 | 234 s | BUBBLE CHECK OK | skipped 0 | fail-lines 0 |
| appt | exit 0 | 433 s | APPT CHECK OK | skipped 0 | fail-lines 4 |
| mech | exit 1 | 470 s | MECH CHECK FAILED | skipped 0 | fail-lines 2 |
| arrows_endgo | exit 0 | 672 s | ARROWS CHECK OK | skipped 0 | fail-lines 0 |
| robust | exit 0 | 374 s | ROBUST CHECK OK (374 s) | skipped 0 | fail-lines 0 |
| p926 | exit 0 | 499 s | P926 CHECK OK | skipped 0 | fail-lines 0 |
| frp | exit 0 | 423 s | frp_check: OK | skipped 0 | fail-lines 0 |
| day0 | exit 0 | 155 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| arrows_step6 | exit 0 | 635 s | ARROWS CHECK OK | skipped 0 | fail-lines 0 |
| player | exit 0 | 317 s | PLAYER CHECK OK | skipped 1 | fail-lines 0 |
| day1 | exit 0 | 158 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day2 | exit 0 | 156 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day3 | exit 0 | 152 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day4 | exit 0 | 145 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day5 | exit 0 | 153 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day6 | exit 0 | 153 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day7 | exit 0 | 154 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day8 | exit 0 | 160 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day9 | exit 0 | 162 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day10 | exit 0 | 160 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day11 | exit 0 | 156 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day12 | exit 0 | 159 s | DAY CHECK OK | skipped 1 | fail-lines 0 |
| day13 | exit 0 | 162 s | DAY CHECK OK | skipped 1 | fail-lines 0 |
| day14 | exit 1 | 167 s | DAY CHECK FAILED | skipped 0 | fail-lines 2 |
| day15 | exit 0 | 171 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day16 | exit 0 | 171 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day17 | exit 0 | 172 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day18 | exit 0 | 168 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day19 | exit 0 | 173 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day20 | exit 0 | 175 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day21 | exit 0 | 177 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day22 | exit 0 | 171 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day23 | exit 0 | 176 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day24 | exit 0 | 177 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day25 | exit 0 | 175 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day26 | exit 0 | 174 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day27 | exit 0 | 181 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| ctl_G4 | exit 1 | 233 s | CONTROLLER CHECK FAILED | skipped 0 | fail-lines 3 |
| gfx | exit 0 | 62 s | GFX CHECK OK | skipped 3 | fail-lines 0 |
| arrows_step5 | exit 0 | 443 s | ARROWS CHECK OK | skipped 0 | fail-lines 0 |
| pin | exit 0 | 36 s | PIN CHECK OK | skipped 0 | fail-lines 0 |
| fresh_walk | exit 0 | 525 s |  | skipped 0 | fail-lines 0 |
| mg | exit 0 | 630 s | MG CHECK OK | skipped 1 | fail-lines 0 |
| bigevents | exit 0 | 157 s | BIGEVENTS CHECK OK | skipped 0 | fail-lines 0 |
| stories | exit 0 | 298 s | STORIES CHECK OK | skipped 78 | fail-lines 0 |
| ctl_promo3 | exit 0 | 87 s | CONTROLLER CHECK OK | skipped 0 | fail-lines 0 |
| ctl_promo3_old | exit 1 | 50 s |  | skipped 0 | fail-lines 0 |
| arrows_pointer | exit 0 | 102 s | arrows_pointer_check: OK | skipped 0 | fail-lines 0 |
| title_old | exit 1 | 430 s | TITLE CHECK FAILED | skipped 0 | fail-lines 2 |
| weekend | exit 0 | 477 s | WEEKEND CHECK OK | skipped 0 | fail-lines 0 |
| saves | exit 0 | 160 s | SAVES CHECK OK | skipped 0 | fail-lines 0 |
| ctl_nights | exit 1 | 118 s | CONTROLLER CHECK FAILED | skipped 0 | fail-lines 3 |
| ctl_nights_old | exit 1 | 116 s | CONTROLLER CHECK FAILED | skipped 0 | fail-lines 3 |
| title | exit 1 | 359 s | TITLE CHECK FAILED | skipped 0 | fail-lines 2 |
| career | exit 0 | 127 s | CAREER CHECK OK | skipped 0 | fail-lines 0 |
| dev_arrow | exit 0 | 176 s | DEV ARROW CHECK OK | skipped 0 | fail-lines 0 |
| tiles | exit 0 | 85 s | ALL OK | skipped 0 | fail-lines 0 |
| disc | exit 0 | 243 s | ALL OK | skipped 0 | fail-lines 0 |
| puzzle | exit 0 | 96 s | PUZZLE CHECK OK | skipped 0 | fail-lines 0 |
| fridays | exit 0 | 884 s | FRIDAYS CHECK OK | skipped 0 | fail-lines 0 |
| join | exit 0 | 250 s | JOIN CHECK OK | skipped 0 | fail-lines 0 |
| food_1_7 | exit 0 | 55 s | FOOD CHECK OK | skipped 1 | fail-lines 0 |
| ending | exit 0 | 104 s | ENDING CHECK OK | skipped 0 | fail-lines 0 |
| food_11_4 | exit 0 | 64 s | FOOD CHECK OK | skipped 1 | fail-lines 0 |
| cadet_vs_old | exit 1 | 41 s | DIFFERENCES FOUND | skipped 0 | fail-lines 0 |
| doornav | exit 0 | 46 s | DOORNAV CHECK OK | skipped 0 | fail-lines 0 |
| cadet_off_vs_old | exit 0 | 40 s | ALL IDENTICAL | skipped 0 | fail-lines 0 |
| simprobe | exit 0 | 14 s |  | skipped 0 | fail-lines 0 |
| intro_dinner | exit 0 | 138 s | OK | skipped 0 | fail-lines 0 |
| drill | exit 0 | 97 s | DRILL PROBE OK | skipped 0 | fail-lines 0 |
| clothes | exit 0 | 70 s | ALL OK | skipped 0 | fail-lines 0 |
| promo_beats | exit 0 | 79 s | PROMO BEATS CHECK OK | skipped 0 | fail-lines 0 |
| p5retry_break | exit 0 | 61 s | RV31 P5 BREAK OK | skipped 0 | fail-lines 0 |
| pf_f1_old_new | exit 0 | 25 s | PF F1 SAME FAILED | skipped 0 | fail-lines 1 |
| pf_f1_old_arroff | exit 0 | 27 s | PF F1 SAME OK | skipped 0 | fail-lines 0 |
| arrows_d | exit 0 | 69 s | arrows_d_check: OK | skipped 0 | fail-lines 0 |
| intro_firsts | exit 0 | 50 s | OK | skipped 0 | fail-lines 0 |
| fixtap_probe | exit 0 | 29 s | FIX TAP PROBE OK | skipped 0 | fail-lines 0 |
| fixtap_reach | exit 0 | 16 s |  | skipped 0 | fail-lines 0 |
| fixtap_click | exit 0 | 46 s |  | skipped 0 | fail-lines 0 |
| path | exit 0 | 84 s | PATH CHECK OK | skipped 0 | fail-lines 0 |
| tp9991 | exit 0 | 41 s | tp9991 probe: OK | skipped 0 | fail-lines 0 |
| machine | exit 0 | 63 s | MACHINE CHECK OK | skipped 0 | fail-lines 0 |
| talk | exit 0 | 34 s | TALK CHECK OK | skipped 0 | fail-lines 0 |
| arrows_f | exit 0 | 21 s | arrows_f_check: OK | skipped 0 | fail-lines 0 |
| cr2 | exit 0 | 132 s | CR2 CHECK OK | skipped 0 | fail-lines 0 |
| social | exit 0 | 32 s | SOCIAL CHECK OK | skipped 0 | fail-lines 0 |
| p5retry_probe | exit 0 | 18 s | P5 RETRY PROBE OK | skipped 0 | fail-lines 0 |
| lines | exit 0 | 4 s | lines_check: PASS (0 errors, 126 warnings) | skipped 0 | fail-lines 0 |
| arc | exit 0 | 20 s | ARC CHECK OK | skipped 0 | fail-lines 0 |
| one_byte | exit 0 | 2 s |  | skipped 0 | fail-lines 0 |
| cr1 | exit 0 | 8 s | CR1 CHECK OK | skipped 0 | fail-lines 0 |
| promo_sight | exit 0 | 13 s | PROMO SIGHT CHECK OK | skipped 0 | fail-lines 0 |
| sound | exit 0 | 405 s | SOUND CHECK OK | skipped 0 | fail-lines 0 |
| lines_day | exit 0 | 224 s | lines_check --day: PASS (0 errors) | skipped 0 | fail-lines 0 |
| perf | exit 0 | 2734 s | PERF CHECK OK (2 skipped: switch not in this build; 1 waiting: not built yet) | skipped 1 | fail-lines 0 |
