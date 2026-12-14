# Repair minigames: what exists, timing, and what comes after week 2 (lead 54, 2026-12-14)

Prototype page (not in the game): https://claude.ai/artifact/Ss3ZVmHXGGJQjm7xxeYsv1 (Version 3). Source: `plans/minigame-tests-src.html`.
The user likes the picture-in-picture, detailed style. Design-doc line 19 ("No mini-games standing in for the job") is NOT changed yet.

## The rule the user set (2026-12-14)
A minigame must take about as long as the hold-to-work bar it replaces, so jobs per ship day do not change.

## What the game allots today (section 15 jobMins, section 17 jobCapMins; 0.6 ship minutes a real second)
| Job | Ship minutes | Real seconds |
|---|---|---|
| Tier 1 service | 12 | 20 |
| Tier 1 repair | 22 | 37 |
| Tier 1 overhaul | 32 | 53 |
| Tier 2 | a tenth more | 22 / 40 / 59 |
| After 5 jobs on that machine kind | x0.8 | 16 / 29 |
| After 15 | x0.65 | 13 / 24 |
| Chore: lamp / vent | 15 / 20 | 25 / 33 |
| Round: each look | 5 | 8 |
| Tracing: read | 5 | 8 |
| Tune | 1 | about 2 |
| Needs bonuses and penalties | plus or minus 5 to 15% | |
**DECIDED (the user, 2026-12-14): the hybrid.** The minigames stay as designed (not padded out). When you finish one, it is checked against the time the job's progress bar takes today: if time is left, the ordinary progress bar shows and runs out the rest, and that is when the tip comes up ("Longer jobs are a good time to check your device"). Finish slower than the bar and there is no wait. So the progress bars stay, as long as they are now, but only appear after you beat them in the minigame; jobs per day do not change. The prototype page shows this (Version 5). **How it looks (the user, 2026-12-14, corrected the same day): exactly as now.** The minigame window collapses and the game's existing activity bar (#actBar: the small bar under the needs strip, as for eating, working out and working today) shows the rest; no new wait screen. The existing tips (e.g. tips.lines "This one takes a while. Good time to open your device and see what it can do.") keep their own triggers but never fire during a minigame: they fire after it, when you finished early. The skill speed-up and needs bonuses keep shortening the bar as now.

Earlier recommendation (superseded where it differs): the ship clock is charged exactly the same minutes as now whatever the player does (so the balance and every check stay as they are); each minigame is sized so a normal play lands near its real seconds; the skill speed-up shows as fewer steps (fewer bolts, wider green zones). Prototype services are about right; prototype repairs are about half their 37 s and need an open-up and a test step each.

## Weeks 1 and 2: covered
Every Tier 1 machine and fault part (element, seal, fan belt, relay, filter, bearing, compressor, sensor card, pump, valve, breaker, lamp, cable, cell, drift), the chores (lamp, vent, calibrate, round, tripped breaker, jammed cart, small repair, burst joint), what is taught (rounds Day 2, tuning Day 4, scanner Day 5, machine shop, making it safe Day 8), and Officer work from about Day 9 (scrubber, air plant, fan, recycler, filter bank, UV, heating, manifold, oxygen cells; swap the filters, pressure seal; team jobs Day 11; tracing, leak hunting, tool upkeep Day 12; irrigation Day 13).
No minigame by design: hauling and manifest runs, deliveries, stocktake, the logbook, the Wednesday drill (now a talk), fetching parts.

## Existing mechanics a minigame touches (first two weeks)
- Diagnosis by part: the job names a cause; the wrong part gives a "still..." line. Minigame is chosen by machine and the part in your hand, so this is kept.
- Scan first (from Day 5): "Look it over" before the part is named. The scanner minigame IS that step.
- Tuning: today a card with a dial stepped to zero ("watch the machine, not the dial"). The knob minigame replaces the card; decide whether to keep the "watch the machine" words.
- Making it safe / burst joint: today valve and panel steps in the corridor. The minigame replaces the hold at each.
- Tracing (Day 12): today you walk junction to junction and read each. Keep the walk; the minigame is the reading at each stop.
- Head-scratcher cases (Day 5 "What's been tried?", Day 12 "When does it happen?"): deduction from clues in the world. Leave as they are.

## After week 2 (to present before building anything)
| Day | What arrives | How it plays now | Suggestion |
|---|---|---|---|
| 15 | Case: Who saw what? | Deduction from crew accounts | Keep, no minigame |
| 17 | Rewiring (tester) | Choose and test steps | Good fit: a wiring minigame could replace it |
| 17 | Power and relays (Tier 3) | Test conduit runs | Good fit: tester probe minigame |
| 18 | Shutdowns | Planning screen on the device: pick an hour, warn crew, keep-on choices | Planning, not hands: keep; review for being convoluted |
| 18 | The lift roof | A climb and work on the roof | One minigame at the top |
| 19 | The sensor array | Calibration rig steps | Good fit (like tuning) |
| 22 | Night shift, engine work, the reactor (Tier 4) | Side jobs at night | Minigames per task |
| 22 | Monday briefing | A meeting | None |
| 24 | Leading a team | Team tab: pick people, book a slot, call each step | Keep the planning; a minigame for calling the steps is possible |
| 26 | Mentoring | Basil's day with you | None |

## Weeks 3 and 4: built in the prototype (the user, 2026-12-14: "build them where they make sense")
Rewiring (follow the chart), power and relays (probe for the break), the lift roof (centre the car), the sensor array (stack the returns), engine work (lower the coil), the reactor (pumps on their marks), leading a team (call the steps when both are ready). No minigame: shutdown planning, the briefings, mentoring, the cases.
