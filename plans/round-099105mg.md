# Full round on 0.99.105-minigame (Dec 15, lead 54)

Build: `claude/minigame` at 1f66bb1f, sha256 3b5d1ca5b555805b13d46ca7c84784f36ab876b88f516ce57d8aa30fa167fc63.
Run in two parts on the same frozen file: the machine restarted about 5:00 PM Eastern with 49 checks done; the other 55 and the three alone checks were then run with `round.py lanes <names>` and `round.py alone`. Finished about 6:35 PM Eastern.

Result: 107 rows. Nothing new failed. Not OK, all known old or expected:
- day14 (Theo stuck, deck 7); ctl_G4, ctl_nights, ctl_nights_old ("Sleep until 16:45"); title, title_old (reduced motion); ctl_promo3_old (crash on the old build).
- cadet_vs_old DIFFERENCES FOUND and pf_f1_old_new FAILED: expected with the new switches on; the switches-off copy is the same as the old build (pf_f1_old_arroff OK).
- appt prints its 4 planted FAIL lines and exits 0.

Earlier the same day the round's intro_check caught three faults in the tour clock (0.99.103 and 0.99.104); see DEV_NOTES. Lesson for the machine: with nothing watched it sleeps and kills the round; keep a tracked background job running (2 h limit), and use `round.py lanes <names>` to run what is left.

| check | exit | time | last line | skipped | fail lines |
|---|---|---|---|---|---|
| ctl_G2 | exit 0 | 1254 s | CONTROLLER CHECK OK | skipped 59 | fail-lines 0 |
| intro | exit 0 | 1622 s | OK | skipped 0 | fail-lines 0 |
| interactions | exit 0 | 1773 s | INTERACTIONS CHECK OK | skipped 0 | fail-lines 0 |
| ctl_G3 | exit 0 | 1101 s | CONTROLLER CHECK OK | skipped 0 | fail-lines 0 |
| ctl_G1 | exit 0 | 1000 s | CONTROLLER CHECK OK | skipped 0 | fail-lines 0 |
| interactions_old | exit 0 | 1820 s | INTERACTIONS CHECK OK | skipped 0 | fail-lines 0 |
| device | exit 0 | 92 s | device_check: OK | skipped 0 | fail-lines 0 |
| arrows_default | exit 0 | 1825 s | ARROWS CHECK OK | skipped 0 | fail-lines 0 |
| devmode | exit 0 | 884 s | DEVMODE CHECK OK | skipped 0 | fail-lines 0 |
| events | exit 0 | 803 s | EVENTS CHECK OK | skipped 0 | fail-lines 0 |
| arrows_endstay | exit 0 | 1069 s | ARROWS CHECK OK | skipped 0 | fail-lines 0 |
| bubble | exit 0 | 243 s | BUBBLE CHECK OK | skipped 0 | fail-lines 0 |
| appt | exit 0 | 440 s | APPT CHECK OK | skipped 0 | fail-lines 4 |
| mech | exit 0 | 479 s | MECH CHECK OK | skipped 0 | fail-lines 0 |
| robust | exit 0 | 383 s | ROBUST CHECK OK (383 s) | skipped 0 | fail-lines 0 |
| arrows_endgo | exit 0 | 743 s | ARROWS CHECK OK | skipped 0 | fail-lines 0 |
| p926 | exit 0 | 536 s | P926 CHECK OK | skipped 0 | fail-lines 0 |
| frp | exit 0 | 474 s | frp_check: OK | skipped 0 | fail-lines 0 |
| day0 | exit 0 | 163 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| player | exit 0 | 340 s | PLAYER CHECK OK | skipped 1 | fail-lines 0 |
| arrows_step6 | exit 0 | 708 s | ARROWS CHECK OK | skipped 0 | fail-lines 0 |
| day1 | exit 0 | 164 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day2 | exit 0 | 165 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day3 | exit 0 | 166 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day4 | exit 0 | 155 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day5 | exit 0 | 164 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day6 | exit 0 | 165 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day7 | exit 0 | 163 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day8 | exit 0 | 162 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day9 | exit 0 | 167 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day10 | exit 0 | 165 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day11 | exit 0 | 165 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day12 | exit 0 | 165 s | DAY CHECK OK | skipped 1 | fail-lines 0 |
| day13 | exit 0 | 160 s | DAY CHECK OK | skipped 1 | fail-lines 0 |
| day14 | exit 1 | 169 s | DAY CHECK FAILED | skipped 0 | fail-lines 2 |
| day15 | exit 0 | 171 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day16 | exit 0 | 185 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day17 | exit 0 | 188 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day18 | exit 0 | 186 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day19 | exit 0 | 187 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day20 | exit 0 | 196 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day21 | exit 0 | 189 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day22 | exit 0 | 176 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day23 | exit 0 | 174 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day24 | exit 0 | 170 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day25 | exit 0 | 166 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day26 | exit 0 | 171 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| day27 | exit 0 | 175 s | DAY CHECK OK | skipped 0 | fail-lines 0 |
| ctl_G4 | exit 1 | 214 s | CONTROLLER CHECK FAILED | skipped 0 | fail-lines 3 |
| gfx | exit 0 | 68 s | GFX CHECK OK | skipped 3 | fail-lines 0 |
| arrows_step5 | exit 0 | 397 s | ARROWS CHECK OK | skipped 0 | fail-lines 0 |
| pin | exit 0 | 35 s | PIN CHECK OK | skipped 0 | fail-lines 0 |
| fresh_walk | exit 0 | 472 s |  | skipped 0 | fail-lines 0 |
| bigevents | exit 0 | 142 s | BIGEVENTS CHECK OK | skipped 0 | fail-lines 0 |
| mg | exit 0 | 565 s | MG CHECK OK | skipped 1 | fail-lines 0 |
| stories | exit 0 | 254 s | STORIES CHECK OK | skipped 78 | fail-lines 0 |
| ctl_promo3 | exit 0 | 73 s | CONTROLLER CHECK OK | skipped 0 | fail-lines 0 |
| ctl_promo3_old | exit 1 | 46 s |  | skipped 0 | fail-lines 0 |
| arrows_pointer | exit 0 | 92 s | arrows_pointer_check: OK | skipped 0 | fail-lines 0 |
| weekend | exit 0 | 420 s | WEEKEND CHECK OK | skipped 0 | fail-lines 0 |
| title_old | exit 1 | 373 s | TITLE CHECK FAILED | skipped 0 | fail-lines 2 |
| saves | exit 0 | 165 s | SAVES CHECK OK | skipped 0 | fail-lines 0 |
| ctl_nights | exit 1 | 122 s | CONTROLLER CHECK FAILED | skipped 0 | fail-lines 3 |
| title | exit 1 | 374 s | TITLE CHECK FAILED | skipped 0 | fail-lines 2 |
| ctl_nights_old | exit 1 | 116 s | CONTROLLER CHECK FAILED | skipped 0 | fail-lines 3 |
| career | exit 0 | 120 s | CAREER CHECK OK | skipped 0 | fail-lines 0 |
| dev_arrow | exit 0 | 162 s | DEV ARROW CHECK OK | skipped 0 | fail-lines 0 |
| tiles | exit 0 | 83 s | ALL OK | skipped 0 | fail-lines 0 |
| disc | exit 0 | 231 s | ALL OK | skipped 0 | fail-lines 0 |
| fridays | exit 0 | 895 s | FRIDAYS CHECK OK | skipped 0 | fail-lines 0 |
| puzzle | exit 0 | 97 s | PUZZLE CHECK OK | skipped 0 | fail-lines 0 |
| join | exit 0 | 241 s | JOIN CHECK OK | skipped 0 | fail-lines 0 |
| food_1_7 | exit 0 | 57 s | FOOD CHECK OK | skipped 1 | fail-lines 0 |
| food_11_4 | exit 0 | 65 s | FOOD CHECK OK | skipped 1 | fail-lines 0 |
| ending | exit 0 | 106 s | ENDING CHECK OK | skipped 0 | fail-lines 0 |
| doornav | exit 0 | 44 s | DOORNAV CHECK OK | skipped 0 | fail-lines 0 |
| cadet_vs_old | exit 1 | 39 s | DIFFERENCES FOUND | skipped 0 | fail-lines 0 |
| cadet_off_vs_old | exit 0 | 39 s | ALL IDENTICAL | skipped 0 | fail-lines 0 |
| simprobe | exit 0 | 14 s |  | skipped 0 | fail-lines 0 |
| intro_dinner | exit 0 | 135 s | OK | skipped 0 | fail-lines 0 |
| drill | exit 0 | 92 s | DRILL PROBE OK | skipped 0 | fail-lines 0 |
| clothes | exit 0 | 66 s | ALL OK | skipped 0 | fail-lines 0 |
| promo_beats | exit 0 | 74 s | PROMO BEATS CHECK OK | skipped 0 | fail-lines 0 |
| p5retry_break | exit 0 | 59 s | RV31 P5 BREAK OK | skipped 0 | fail-lines 0 |
| pf_f1_old_new | exit 0 | 26 s | PF F1 SAME FAILED | skipped 0 | fail-lines 1 |
| pf_f1_old_arroff | exit 0 | 26 s | PF F1 SAME OK | skipped 0 | fail-lines 0 |
| arrows_d | exit 0 | 67 s | arrows_d_check: OK | skipped 0 | fail-lines 0 |
| intro_firsts | exit 0 | 49 s | OK | skipped 0 | fail-lines 0 |
| fixtap_probe | exit 0 | 31 s | FIX TAP PROBE OK | skipped 0 | fail-lines 0 |
| fixtap_reach | exit 0 | 18 s |  | skipped 0 | fail-lines 0 |
| fixtap_click | exit 0 | 47 s |  | skipped 0 | fail-lines 0 |
| path | exit 0 | 87 s | PATH CHECK OK | skipped 0 | fail-lines 0 |
| tp9991 | exit 0 | 40 s | tp9991 probe: OK | skipped 0 | fail-lines 0 |
| machine | exit 0 | 57 s | MACHINE CHECK OK | skipped 0 | fail-lines 0 |
| talk | exit 0 | 31 s | TALK CHECK OK | skipped 0 | fail-lines 0 |
| arrows_f | exit 0 | 20 s | arrows_f_check: OK | skipped 0 | fail-lines 0 |
| cr2 | exit 0 | 125 s | CR2 CHECK OK | skipped 0 | fail-lines 0 |
| p5retry_probe | exit 0 | 17 s | P5 RETRY PROBE OK | skipped 0 | fail-lines 0 |
| lines | exit 0 | 4 s | lines_check: PASS (0 errors, 126 warnings) | skipped 0 | fail-lines 0 |
| social | exit 0 | 30 s | SOCIAL CHECK OK | skipped 0 | fail-lines 0 |
| arc | exit 0 | 19 s | ARC CHECK OK | skipped 0 | fail-lines 0 |
| cr1 | exit 0 | 8 s | CR1 CHECK OK | skipped 0 | fail-lines 0 |
| one_byte | exit 0 | 2 s |  | skipped 0 | fail-lines 0 |
| promo_sight | exit 0 | 13 s | PROMO SIGHT CHECK OK | skipped 0 | fail-lines 0 |
| sound | exit 0 | 407 s | SOUND CHECK OK | skipped 0 | fail-lines 0 |
| lines_day | exit 0 | 232 s | lines_check --day: PASS (0 errors) | skipped 0 | fail-lines 0 |
| perf | exit 0 | 2558 s | PERF CHECK OK (2 skipped: switch not in this build; 1 waiting: not built yet) | skipped 1 | fail-lines 0 |
