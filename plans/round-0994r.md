# Round for 0.99.94-review (lead 53, alone, 2026-12-11)

Candidate: branch claude/arr-review, game sha256 cda7233864c3fa0b8f6d27676444fc281cbb779ab7e2f6e8251dd85648c0f85d.
OLD: 0.99.92-review, sha256 d6b9ce81a5254ab089f07afad01ed20edbd05e38d12a6043092f0578f9efa1c0.
Run by the lead alone (the user's instruction), three checks at a time, each with its own work folder; sound_check,
lines_check --day and perf_check alone afterwards. The list is plans/round-fable.md's table.

## How it went
1. A Fable 5.2 reviewer read the diff first: six findings (intro_check's tour-count regex could not fail; the servery
   lines could be skipped by coming in through the plaza door; a meal arrow from a heads-up never cleared without a tray;
   Skip-to-Monday games lost the Day 1 tracker tip; sat was marked before you were in the chair; the tracker glow could
   stick if the intro ended mid-glow). All six fixed; the round was restarted on the fixed file (c3025267...).
2. Wave 1 on c3025267: every check of the table. One real catch: lines_check, the new tip tip.d1.tracker was 276
   characters (limit 200). Shortened to 192; game is now cda72338....
3. Wave 2 on cda72338 (the final file), because only the tip's words changed: lines_check, intro_check (whole, --dinner,
   --firsts), device_check, cadet_test (candidate and all-five-switches-off, both against OLD), fresh_walk, robust, frp,
   player, interactions, title, and then sound_check, lines_check --day, perf_check. The rest of the table stands on its
   wave 1 result (c3025267, which differs from the final file only in that tip's text).

## Results
OK on the final file: intro (whole, --dinner, --firsts), device, robust, frp, player, lines, lines --day, sound,
fresh_walk (no one stuck, no errors), cadet_test OLD vs candidate ALL IDENTICAL, cadet_test OLD vs all five switches off
ALL IDENTICAL, names_check, content_gen --check, one_byte.

OK in wave 1: controller groups 1 and 2, arrows (default, step5, step6 asis teachoff track skiptea, endstay, endgo),
arrows_pointer, arrows_d, arrows_f, events, mech, machine, bigevents, fridays, disc, tiles, join, food 1 7 and 11 4,
clothes, stories 36, promo_beats, weekend, cr1, cr2, p926, appt, saves, career, bubble, puzzle, social, talk,
promo_sight, ending, devmode, dev_arrow, path, arc, drill probe, tp9991 probe, p5retry probe and break, fixtap probe,
reach and click, pf_f1_same (OLD vs candidate, and OLD vs switches off), simprobe (ran clean), day_check days 0 to 27
except 14.

Same failure on OLD and on the candidate (so not from this change):
- day_check 14: teague-theo stuck 20 ship minutes on Deck 7 (known, R6-1).
- interactions_check: "a tap on someone standing in front of the glow talks to them, not the shelf ([])": the check
  found no one standing there. Same line on OLD. New to this container; for the backlog.
- title_check: "reduced motion: the plain fade" (known flake R4-1; here it fails every time, on OLD too).
- controller_check nights: "Sleep until 16:45 not reached or not slept by pad". Same on OLD.
- controller_check promo3: the check itself stops with "Cannot read properties of null (reading 'hidden')" at its
  last step. Same on OLD. Group 3's parts before promo3 (m19 m20 s5cases s6cases vessel ending m21 m24 team m23 deck6
  promo4) had passed.
These four are likely this account's container (Chrome 158): cadet_test and controller_check also had to be told to
ignore its "GPU stall due to ReadPixels" console warning.

perf_check: see the note at the end of this file.

## perf_check
First run (after the lanes, alone): 1 problem, "the Line ceremony, bow lounge, portrait-wide: js 0.79 -> 2.02 ms a
frame" (a timing reading; draw calls and triangles the same as OLD; nothing in this change touches that scene).
Second run, alone on a quiet machine: PERF CHECK OK (that scene 1.11 ms new against 1.67 ms old). Memory flat
(470/41/93 after day 1, 472/41/93 after day 8). Taken as noise.

## Verdict
OK to publish as 0.99.94-review once the user says so. Not published.
