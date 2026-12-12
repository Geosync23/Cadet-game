# Round for 0.99.97-review (lead 53 with helper W1, 2026-12-12)

Candidate: branch claude/u97, game sha256 52165e14aebbf7981d881ab7075f33e4f7ad5c6d8f8be05796b266825ae46ee1.
OLD: 0.99.96-review (claude/soc-0996), sha256 6b076864973e0916248c36ff5cf8342d983a0596cedc2800b7ad32bd6efad9b5.
It carries 0.99.96-review (SOC96_ON, LIFT96_HIT_ON), whose own round was lost at 12 of 95 to a container restart.
Run by the lead alone, three checks at a time, then sound_check, lines_check --day and perf_check alone
(runner: plans/lead53-tools/round.py on claude/lead-53).

## How it went
1. Two Fable 5.2 reviews by reading: the main diff (ten confirmed findings, all fixed) and the three late switches
   (no blocker; two small fixes taken, one left: the HUD button reads "No device yet" during the hand-over).
2. Rounds started and stopped: (a) stopped ten minutes in to add DLG97_ON, DLG97_HOLD_ON, DEV97_LATE_ON; (b) stopped
   at controller_check marks ("a layer like the speech bubbles' does not cover the marks"): a review fix had raised
   #devBtn / #trkBtn / #needStrip to z-index 3; undone, only the edge arrow itself takes the walk tap; (c) the full
   round on the final file.
3. Two checks asserted the old behaviour and were updated (game unchanged), then rerun alone and passed:
   intro_check #8 (Zeke's new call to the beam is not one of his end-of-day lines) and frp_check ("beside him, a tap
   is his usual card": on the arrival evening a tap now opens nothing).

## Results on the final file
OK: 88 of 95 in the round, plus intro_check (whole) and frp_check on the rerun; sound_check, lines_check,
lines_check --day, perf_check (PERF CHECK OK, first run), controller groups 1 and 2, device, robust, player, all
arrows variants, events, mech, machine, bigevents, fridays, disc, tiles, join, food, clothes, stories, promo_beats,
weekend, cr1, cr2, p926, appt, saves, career, bubble, puzzle, social, talk, promo_sight, ending, devmode, dev_arrow,
path, arc, drill, tp9991, p5retry, fixtap, pf_f1_same, simprobe, intro --dinner and --firsts, day_check 0 to 27
except 14. Outside the runner: cadet_test OLD vs all fifteen 0.99.97 switches off ALL IDENTICAL; OLD vs candidate
differs only by the red arrow tip (about 29 px in 11 shots); names_check, content_gen --check, one_byte OK.

## Not OK, and the same on OLD in this container
- day_check 14: Theo stuck 20 ship minutes on Deck 7 (known, R6-1).
- interactions_check: "a tap on someone standing in front of the glow talks to them, not the shelf ([])".
- title_check: "reduced motion: the plain fade".
- controller_check group 4, nights: "Sleep until 16:45" not reached or not slept by pad.
- controller_check group 3: crashes at promo3, "Cannot read properties of null (reading 'hidden')".
