# Full round on 0.99.101-minigame (lead 54, 2026-12-14)

Build: claude/minigame at d45d15fb, game file sha256 116091a388a0bd8a... (the file behind minigame preview Version 4 and the app, versionCode 99109). Old build: 0.99.100-review. Switches-off copy: 42 switches off. Started 7:39 AM Eastern, finished 11:25 AM Eastern, one machine, three lanes then the one-at-a-time checks.

## Result: clean. No new failures; no game change needed.

107 checks ran: 99 passed, 8 did not, all 8 on the known-old list.

The checks that failed in the first round on the earlier build (sha faf5eb62) all pass here inside the round: intro (Torres with you on the shadow shift), interactions (washer tap, calibrate wording, device tip), mech (label wording), arrows step6, plus pin_check and mg_check.

## Not passed, all known old

| Check | What | Why it is old |
| --- | --- | --- |
| day14 | Theo stuck, deck 7 | backlog, same on earlier rounds |
| ctl_G4, ctl_nights, ctl_nights_old | controller "Sleep until 16:45" not reached | fails on the old build too |
| title, title_old | reduced motion: the plain fade | fails on the old build too |
| ctl_promo3_old | crash | old build only |
| cadet_vs_old | DIFFERENCES FOUND | expected for a build with changes; switches-off copy vs old is ALL IDENTICAL |

## Not covered

Nobody has played this build by hand; the app was checked by its package details and signature, not on a real phone. The training demos (claude/minigame-train) are not in this build.

## Every row

| ctl_G2 | exit 0 | 1244 s | CONTROLLER CHECK OK | skipped 59 | fail-lines 0 |
| intro | exit 0 | 1486 s | OK | skipped 0 | fail-lines 0 |
| interactions | exit 0 | 1769 s | INTERACTIONS CHECK OK | skipped 0 | fail-lines 0 |
| ctl_G3 | exit 0 | 1086 s | CONTROLLER CHECK OK | skipped 0 | fail-lines 0 |
| interactions_old | exit 0 | 1755 s | INTERACTIONS CHECK OK | skipped 0 | fail-lines 0 |
| ctl_G1 | exit 0 | 976 s | CONTROLLER CHECK OK | skipped 0 | fail-lines 0 |
| device | exit 0 | 94 s | device_check: OK | skipped 0 | fail-lines 0 |
| arrows_default | exit 0 | 1730 s | ARROWS CHECK OK | skipped 0 | fail-lines 0 |
| devmode | exit 0 | 914 s | DEVMODE CHECK OK | skipped 0 | fail-lines 0 |
| events | exit 0 | 837 s | EVENTS CHECK OK | skipped 0 | fail-lines 0 |
| arrows_endstay | exit 0 | 1071 s | ARROWS CHECK OK | skipped 0 | fail-lines 0 |
| bubble | exit 0 | 256 s | BUBBLE CHECK OK | skipped 0 | fail-lines 0 |
| appt | exit 0 | 501 s | APPT CHECK OK | skipped 0 | fail-lines 4 |
| mech | exit 0 | 539 s | MECH CHECK OK | skipped 0 | fail-lines 0 |
| arrows_endgo | exit 0 | 812 s | ARROWS CHECK OK | skipped 0 | fail-lines 0 |
| robust | exit 0 | 413 s | ROBUST CHECK OK (413 s) | skipped 0 | fail-lines 0 |
| p926 | exit 0 | 521 s | P926 CHECK OK | skipped 0 | fail-lines 0 |
| frp | exit 0 | 475 s | frp_check: OK | skipped 0 | fail-lines 0 |
| day0 | exit 0 | 170 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| player | exit 0 | 363 s | PLAYER CHECK OK | skipped 1 | fail-lines 0 |
| arrows_step6 | exit 0 | 719 s | ARROWS CHECK OK | skipped 0 | fail-lines 0 |
| day2 | exit 0 | 166 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day1 | exit 0 | 170 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day3 | exit 0 | 168 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day4 | exit 0 | 163 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day5 | exit 0 | 171 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day6 | exit 0 | 169 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day7 | exit 0 | 177 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day8 | exit 0 | 175 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day9 | exit 0 | 177 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day10 | exit 0 | 174 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day11 | exit 0 | 169 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day12 | exit 0 | 174 s | DAY CHECK OK | skipped 1 | fail-lines 0 |
| day13 | exit 0 | 189 s | DAY CHECK OK | skipped 1 | fail-lines 0 |
| day14 | exit 1 | 195 s | DAY CHECK FAILED | skipped 0 | fail-lines 2 |
| day15 | exit 0 | 192 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day16 | exit 0 | 195 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day17 | exit 0 | 192 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day18 | exit 0 | 198 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day19 | exit 0 | 199 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day20 | exit 0 | 205 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day21 | exit 0 | 200 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day22 | exit 0 | 188 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day23 | exit 0 | 189 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day24 | exit 0 | 185 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day25 | exit 0 | 197 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day26 | exit 0 | 195 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day27 | exit 0 | 213 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| ctl_G4 | exit 1 | 273 s | CONTROLLER CHECK FAILED | skipped 0 | fail-lines 3 |
| gfx | exit 0 | 68 s | GFX CHECK OK | skipped 3 | fail-lines 0 |
| mg | exit 0 | 152 s | MG CHECK OK | skipped 1 | fail-lines 0 |
| arrows_step5 | exit 0 | 453 s | ARROWS CHECK OK | skipped 0 | fail-lines 0 |
| pin | exit 0 | 43 s | PIN CHECK OK | skipped 0 | fail-lines 0 |
| fresh_walk | exit 0 | 574 s |  | skipped 0 | fail-lines 0 |
| bigevents | exit 0 | 180 s | BIGEVENTS CHECK OK | skipped 0 | fail-lines 0 |
| stories | exit 0 | 327 s | STORIES CHECK OK | skipped 78 | fail-lines 0 |
| ctl_promo3 | exit 0 | 86 s | CONTROLLER CHECK OK | skipped 0 | fail-lines 0 |
| ctl_promo3_old | exit 1 | 50 s |  | skipped 0 | fail-lines 0 |
| weekend | exit 0 | 500 s | WEEKEND CHECK OK | skipped 0 | fail-lines 0 |
| arrows_pointer | exit 0 | 105 s | arrows_pointer_check: OK | skipped 0 | fail-lines 0 |
| title_old | exit 1 | 430 s | TITLE CHECK FAILED | skipped 0 | fail-lines 2 |
| saves | exit 0 | 187 s | SAVES CHECK OK | skipped 0 | fail-lines 0 |
| ctl_nights | exit 1 | 128 s | CONTROLLER CHECK FAILED | skipped 0 | fail-lines 3 |
| title | exit 1 | 417 s | TITLE CHECK FAILED | skipped 0 | fail-lines 2 |
| ctl_nights_old | exit 1 | 136 s | CONTROLLER CHECK FAILED | skipped 0 | fail-lines 3 |
| career | exit 0 | 140 s | CAREER CHECK OK | skipped 0 | fail-lines 0 |
| dev_arrow | exit 0 | 192 s | DEV ARROW CHECK OK | skipped 0 | fail-lines 0 |
| tiles | exit 0 | 98 s | ALL OK | skipped 0 | fail-lines 0 |
| disc | exit 0 | 271 s | ALL OK | skipped 0 | fail-lines 0 |
| puzzle | exit 0 | 100 s | PUZZLE CHECK OK | skipped 0 | fail-lines 0 |
| fridays | exit 0 | 1009 s | FRIDAYS CHECK OK | skipped 0 | fail-lines 0 |
| join | exit 0 | 261 s | JOIN CHECK OK | skipped 0 | fail-lines 0 |
| food_1_7 | exit 0 | 58 s | FOOD CHECK OK | skipped 1 | fail-lines 0 |
| food_11_4 | exit 0 | 69 s | FOOD CHECK OK | skipped 1 | fail-lines 0 |
| ending | exit 0 | 111 s | ENDING CHECK OK | skipped 0 | fail-lines 0 |
| doornav | exit 0 | 47 s | DOORNAV CHECK OK | skipped 0 | fail-lines 0 |
| cadet_vs_old | exit 1 | 40 s | DIFFERENCES FOUND | skipped 0 | fail-lines 0 |
| cadet_off_vs_old | exit 0 | 40 s | ALL IDENTICAL | skipped 0 | fail-lines 0 |
| simprobe | exit 0 | 14 s |  | skipped 0 | fail-lines 0 |
| intro_dinner | exit 0 | 128 s | OK | skipped 0 | fail-lines 0 |
| drill | exit 0 | 93 s | DRILL PROBE OK | skipped 0 | fail-lines 0 |
| clothes | exit 0 | 66 s | ALL OK | skipped 0 | fail-lines 0 |
| promo_beats | exit 0 | 75 s | PROMO BEATS CHECK OK | skipped 0 | fail-lines 0 |
| p5retry_break | exit 0 | 62 s | RV31 P5 BREAK OK | skipped 0 | fail-lines 0 |
| pf_f1_old_new | exit 0 | 25 s | PF F1 SAME FAILED | skipped 0 | fail-lines 1 |
| arrows_d | exit 0 | 67 s | arrows_d_check: OK | skipped 0 | fail-lines 0 |
| pf_f1_old_arroff | exit 0 | 25 s | PF F1 SAME OK | skipped 0 | fail-lines 0 |
| intro_firsts | exit 0 | 44 s | OK | skipped 0 | fail-lines 0 |
| fixtap_probe | exit 0 | 26 s | FIX TAP PROBE OK | skipped 0 | fail-lines 0 |
| fixtap_reach | exit 0 | 15 s |  | skipped 0 | fail-lines 0 |
| fixtap_click | exit 0 | 43 s |  | skipped 0 | fail-lines 0 |
| path | exit 0 | 77 s | PATH CHECK OK | skipped 0 | fail-lines 0 |
| tp9991 | exit 0 | 36 s | tp9991 probe: OK | skipped 0 | fail-lines 0 |
| machine | exit 0 | 53 s | MACHINE CHECK OK | skipped 0 | fail-lines 0 |
| talk | exit 0 | 29 s | TALK CHECK OK | skipped 0 | fail-lines 0 |
| arrows_f | exit 0 | 19 s | arrows_f_check: OK | skipped 0 | fail-lines 0 |
| cr2 | exit 0 | 117 s | CR2 CHECK OK | skipped 0 | fail-lines 0 |
| social | exit 0 | 29 s | SOCIAL CHECK OK | skipped 0 | fail-lines 0 |
| p5retry_probe | exit 0 | 16 s | P5 RETRY PROBE OK | skipped 0 | fail-lines 0 |
| lines | exit 0 | 4 s | lines_check: PASS (0 errors, 126 warnings) | skipped 0 | fail-lines 0 |
| arc | exit 0 | 18 s | ARC CHECK OK | skipped 0 | fail-lines 0 |
| cr1 | exit 0 | 8 s | CR1 CHECK OK | skipped 0 | fail-lines 0 |
| one_byte | exit 0 | 2 s |  | skipped 0 | fail-lines 0 |
| promo_sight | exit 0 | 13 s | PROMO SIGHT CHECK OK | skipped 0 | fail-lines 0 |
LANES_DONE
| sound | exit 0 | 411 s | SOUND CHECK OK | skipped 0 | fail-lines 0 |
| lines_day | exit 0 | 229 s | lines_check --day: PASS (0 errors) | skipped 0 | fail-lines 0 |
| perf | exit 0 | 2756 s | PERF CHECK OK (2 skipped: switch not in this build; 1 waiting: not built yet) | skipped 1 | fail-lines 0 |
ALONE_DONE
