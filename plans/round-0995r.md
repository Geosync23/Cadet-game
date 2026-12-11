# Round for 0.99.95-review (lead 53, alone, 2026-12-11)

Candidate: branch claude/trk-0995, game sha256 25fe209ecd61ef3d772ab99941acf75376cf656afff76fb3ea08017c8ffeda1c.
OLD: 0.99.94-review, sha256 cda7233864c3fa0b8f6d27676444fc281cbb779ab7e2f6e8251dd85648c0f85d.
Switch-off file: the candidate with TRK95_ON = false and the label put back to 0.99.94-review.
Run by the lead alone (the user's instruction), three checks at a time, each with its own work folder; sound_check,
lines_check --day and perf_check alone afterwards. The list is plans/round-fable.md's table.

## How it went
1. A Fable 5.2 reviewer read the diff first. Fixed before the round: the morning's follow-up cards could show on a later
   day (now only Day 1 before 09:00); a reload could lose queued cards (now queued one at a time, each after the last has
   left the queue); the morning set could begin too late to finish (must begin by 08:20); the first evening card could
   land on top of another panel (now waits for a clear screen); the switch-off build was not byte-equivalent (restored).
   Left as is, minor: "today and tomorrow" (the tracker lists tomorrow only until noon) and "15 minutes" being the default.
2. One wave on the final file, every check of the table.

## Results
OK: intro (whole, --dinner, --firsts), device, robust, frp, player, lines, lines --day, sound, fresh_walk, cadet_test
OLD vs candidate ALL IDENTICAL, cadet_test OLD vs switch off ALL IDENTICAL, pf_f1_same (both), names_check,
content_gen --check, one_byte, controller groups 1 and 2, arrows (default, step5, step6, endstay, endgo),
arrows_pointer, arrows_d, arrows_f, events, mech, machine, bigevents, fridays, disc, tiles, join, food 1 7 and 11 4,
clothes, stories 36, promo_beats, weekend, cr1, cr2, p926, appt, saves, career, bubble, puzzle, social, talk,
promo_sight, ending, devmode, dev_arrow, path, arc, drill, tp9991, p5retry probe and break, fixtap probe, reach and
click, simprobe, day_check days 0 to 27 except 14, perf_check (PERF CHECK OK, first run).

Probe of the new cards (scratch, not a repo check): first night after the call home, and with no call (20:30): evening
cards 1 then 2, one at a time, button glowing until the tracker is opened; first morning: cards 1 to 5 in order,
t:trad marked, button glowing until opened; no errors.

## Not OK, and the same on OLD in this container (so not from this change)
- day_check 14: Theo stuck 20 ship minutes on Deck 7 (known, R6-1).
- interactions_check: "a tap on someone standing in front of the glow talks to them, not the shelf ([])".
- title_check: "reduced motion: the plain fade".
- controller_check group 4, nights: "Sleep until 16:45" not reached or not slept by pad.
- controller_check group 3: crashes at promo3, "Cannot read properties of null (reading 'hidden')".
