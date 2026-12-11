# Handover: W2, builder of review update 2 pieces B, C, D and G (for lead 52)

Written 2026-12-11 by W2 while paused (the project is moving to another account). A fresh session taking this role reads this first, then `plans/patch-review2.md` on claude/lead-52.

## Role, branch, builds
- Role: build pieces B (R2_SHADOW_ON), C (R2_MEALS_ON), D (R2_CLOCK_ON) and G (design-doc) of review update 2. Lead: 52.
- Branch: `claude/r2-w2`, made from `claude/staging-fable-review` at cf5706ff (game d6b9ce81...a1c0, label 0.99.92-review, review switches on).
- Work-in-progress commit: 36c9f703 (plus this note). Game sha256 with the three switches off: 44a350422038823d05a1adbbf8e108522c3de66fb01c7165834cc44a616957ef.
- The build label is untouched. All three switches are `var R2_..._ON = false;`, declared together at the end of the Interactions engineer slot (section 15b), with their helpers and a comment block each.

## What is built
**B, R2_SHADOW_ON: built and seen working.** Chief Calder's job (Day 1's shadow job, reserved slot 1; Day 2's first solo job, slot 3; only while the arrival week runs) is named as hers:
- a gold banner over its row, "CHIEF CALDER'S JOB FOR TODAY", and its line "Chief Calder's job for today: take this one first";
- the board's heading: "Chief Calder's job for today is at the top, marked in gold. Take that one first."; holding another job: "Chief Calder's job for today is waiting. Finish or drop this one, then take hers."; before hers is up: "Chief Calder's job for today goes up at 09:00." (Day 1) or "Chief Calder has a job for you today: she gives it to you in her office at 08:45." (Day 2);
- the arrow "Chief Calder's job for today: the job board" (section 21's Day 1 arrow, the training arrow and the shift's board arrow); the panel pointer "Chief Calder's job: take it";
- on Day 1 the board's arrow comes back for the shadow job after another job was taken first (one clause in section 21's `introArrowWant`).
- No job is hidden or held back. Pictures: `plans/review2-shots/B-before-*.png` and `B-after-*.png`.

**C, R2_MEALS_ON: code in, never run.** `r2MealsTick()` is asked once a ship minute from `guideTick`. Days 1-7, two level-4 queue entries pointing at the servery on Deck 3: "Breakfast first: the servery, Deck 3" from 07:00 to 08:30, and "Dinner: the servery, Deck 3" from clock-out (a day off or a shift never clocked into: from 17:00) until 15 minutes before serving ends. Only inside the serving window (`FOOD.open` to `galleyServeEnd`); nothing while you queue, hold a tray, eat or sleep; ends when a tray was taken in that window or Food is 75 or more. Not saved.

**D, R2_CLOCK_ON: code in, never run.** `r2ClockBar()`, `r2ClockFree(id)`, `r2ClockWords()`. On a duty day, until you clock in (and until the day shift's end), the board shows no Take it, your rows end "after you clock in", the heading says why, `ixBoard.take` refuses with a pop-up, the device's Jobs list (section 17's `jobsSection`) has no Take it, and a held job's arrow is hidden in `ixJobStep`. A tip (id `r2clock`) shows once when the board is opened early. Left alone: days off and weekends, after the shift's end, a night shift you are clocked in for, and training or test jobs held for you. `claimJob` is unchanged.

## Not done
- C and D: no run at all, no before/after pictures for D.
- D's tip words still use the long board wording. The lead asked for a short tip (below).
- B's banner capitals: the lead's condition is not checked yet (below).
- check_fast on this commit; cadet_test with all three off (only B alone was compared).
- Build-table rows (one per piece), a DEV_NOTES section, a `frp_check`-style check or parts for the three switches.
- Piece G, not started: in `design-doc.md` the first promotion is on Day 9 (replace "about 2 ship weeks"), and the questions the user answered (the list of 18 in `plans/patch-review2.md`) move out of Open questions into the sections they belong to.
- The lead asked for one commit per piece. The work-in-progress commit holds B, C and D together; `/tmp` copies are gone, so split it by hand or agree one commit with the lead.

## The approved plan and the lead's answers
- C: breakfast arrow until 08:30, then Clock in. Yes (as built).
- D: hide a held job's arrow before clock-in on a duty day; the job stays in Tracked, finishable and paid. Yes (as built).
- D: days off and weekends stay as today, jobs takeable. Yes (as built); the lead tells the user.
- D, to change: the tip is short on a phone. Heading "Clock in first"; body "Jobs open once you've clocked in. The time clock opens at 08:00." before 08:00, or "The time clock is by the tea corner." from 08:00. Keep the fuller words on the board's heading.
- B, to check: keep the banner in capitals only if the board already uses capitals elsewhere; otherwise "Chief Calder's job for today".

## Checks
- Passed: names_check on 36c9f703's game. cadet_test ALL IDENTICAL against d6b9ce81 with B alone in the file, switch off (before one pointer label was shortened and before C and D went in: run it again).
- Stopped half way, no result: intro_check, interactions_check and arrows_pointer_check on a copy with R2_SHADOW_ON on.
- Never run: everything for C and D.

## How to finish and test
1. Set up: `pip install playwright numpy pillow`; three r128 and acorn 8.12.1 by `npm pack` into `/tmp/cadet-work/three` and `/tmp/cadet-work/acorn`; `export CADET_CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome` (the default path does not start). Keep a copy of the base game (`git show cf5706ff:starship-cadet.html`).
2. Make the two wording changes above, then `node names_check.js`, `python3 lines_check.py`, and `python3 cadet_test.py BASE.html starship-cadet.html` (must say ALL IDENTICAL).
3. Switched-on copies: `sed 's/var R2_SHADOW_ON = false;/var R2_SHADOW_ON = true;/'` and the same for the other two. On them run intro_check, interactions_check, arrows_pointer_check, arrows_check (clockin, shift, and `week guide`), arrows_d_check, arrows_f_check, day_check for Days 1, 2, 3 and 7, frp_check parts food and tray (C must live with them), and for D also career_check, promo_beats_check, cr1_check, cr2_check, dev_arrow_check, controller_check and device_check.
4. List every check that presses Take it before clock-in with D on (candidates: arrows_check, arrows_d_check, arrows_pointer_check, career_check, controller_check, cr1_check, device_check, interactions_check, intro_check, mech_check, player_check, promo_beats_check). Checks that call `claimJob` directly are not affected. Any check-side change keeps the old meaning with the switch off.
5. Pictures for D (before and after, the board opened at 06:30 and at 08:10 on Day 2), `git add -f` (png is ignored).
6. Build-table rows, DEV_NOTES, piece G, `bash check_fast.sh`, commit, push, and send the lead the commit, the game sha256 (off) and what was run. A fresh reviewer reviews.

## Gotchas
- The game file is about 8.8 MB: never read it whole. Edit with `plans/review-fable-probes/ed.py FILE EDITS.json` (each old string must match exactly once).
- Four cores: no more than two browser checks at once.
- Day 1's arrows are section 21's direct arrows; a direct arrow stays over every queue entry above level 1, so C's meal arrows only show when no direct arrow is up.
- The base game has no board arrow before clock-in. FR2's "arrow from 06:00" was a held job's "Turn it in" plus the walker pressing Take it. D's bar is what stops it.
- The Day 2 solo job sits on the board unmarked ("asked for you") until Calder's meeting is over; B's heading says so and does not mark it early.
- In a state reached by skipping the clock, section 21 can leave a "Zeke Torres" arrow up; judge B's arrow in a played or `arrows_check`-style run, not a skipped one.
- Small edits sit in other seats' sections for their owners to review: section 17 (`jobsSection`, one condition) and section 21 (`introArrowWant` and `introArrowTick`, one clause each).

## Open questions
- For the lead: one commit per piece, or one commit for B, C and D as they stand?
- For the user, through the lead: with D on, should Day 1's shadow job also wait for clock-in? As built it is exempt, so no career step can jam.
- C counts "you have eaten" from a tray taken in the meal's window or Food at 75 or more. A grab-shelf snack does not count. Say if it should.
