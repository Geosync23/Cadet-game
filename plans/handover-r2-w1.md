# Handover: W1, builder of review update 2 pieces A and F (for lead 52)

Written 2026-12-11, work PAUSED on the user's word (the project is moving to another account). A successor reads
this, then plans/patch-review2.md (claude/lead-52) and DEV_NOTES "Review update 2, pieces A and F".

## Role, branch, builds
- **Role:** W1, hired by lead 52. Pieces A (`R2_THEO_ON`) and F (`R2_QUIET_ON`) of review update 2.
- **Branch:** `claude/r2-w1`, from `claude/staging-fable-review` (tip cf5706ff, game d6b9ce81...a1c0, label 0.99.92-review).
- **Commit with the work:** 9b790ef6 (marked work in progress). This note is the commit after it; the game is unchanged.
- **Game sha256, both switches off:** 8f14ad6821d64301398960df4c5bc34f469feb3c82e1552159fe57ae91f32d98.
- Build label not touched. Both switches are declared with FR1's review switches at the end of section 1, `const NAME = false;`.

## Piece A, R2_THEO_ON (backlog R6-1)
- **Cause:** Winner Stays On (GAMES997's note 44, section 18's `wsoWhere`) sends the next challenger to the gate bench
  `7-stand-28` for the 20 minutes before their game. That bench is also an ordinary audience seat in the day's plans.
  On Day 14 Captain Marrow's plan has her on it 12:26-15:28; a stand seat has no "next seat" rule (not in `ALT_SEAT`),
  so each challenger stood on its walk-to tile until their game. Theo is only the one day_check names: on paper 10 of
  Day 14's 13 challengers did the same.
- **Built:** new name `WSO_BENCH`; with the switch on `wsoCourt(d)` adds `out.bench` (`[id, from, to]`: who the day's
  plans seat on the bench, read from `planDay` only); `wsoWhere` sends the challenger to the bench only when nobody
  else's plan has it in those 20 minutes, otherwise they stay in their own seat until the game.
- **On paper, switch on:** Days 7 and 21: all 12 challengers still use the bench (no change). Day 14: 3 use it, 10 stay seated.

## Piece F, R2_QUIET_ON (the user's answer 13; needs LOOP_GUARD_ON)
- **Built, section 12, between `loopCard` and `loop`:** `r2Quiet(e)` (a failed frame: written to the console once per
  kind, counted in `R2_ERRS`, no card), `r2Good()`, `r2Errors()` (the list `{ kind, where, n, day, min }` for a Dev
  panel or the Saves app later; no screen yet; not saved), `r2Kind(e)`. `loopGuard` calls them when the switch is on.
- **The card** (FR1's `loopCard`, unchanged) only for a true freeze: nothing but failed frames for `R2_FREEZE_MS`
  (10000 real ms); one gap between frames counts `R2_GAP_MS` (250) at most, so a hidden tab is not a freeze.
  `R2_FREEZE_CARD = false` turns the card off altogether. `R2_KINDS` 12 kinds, then one row "Other errors".
- **My own addition, for the reviewer and the user to judge:** if frames come good while the card is up (`R2_BACK` = 60
  in a row), the card goes away and can come back on a second freeze.
- **robust_check.py:** new part `quiet` (19 points); the `loop` part now builds with R2_QUIET_ON off (it proves A1 alone).

## Checks
- **Passed:** cadet_test, switches off, against d6b9ce81: ALL IDENTICAL. names_check OK. content_gen --check up to
  date. lines_check PASS. day_check with A on: Day 14 OK (deck 7 worst stuck 0.0), Days 10 and 13 OK.
  robust_check `quiet`: 19 of 19 ok.
- **Run before my last edit to the check, so run again:** robust_check `loop` (passed on the game as committed, but
  with the check as it was before `QUIET_OFF` was added).
- **Stopped by the pause:** day_check Days 15, 20, 21 with A on (no result).
- **Never run:** `bash check_fast.sh` (the branch was pushed without it, only because of the pause); the whole
  robust_check; day_check 7 with A on; cadet_test with the two switches on; the full round.

## How to finish and test
```
export CADET_CHROME=/opt/pw-browsers/chromium     # CADET_WORK needs three/ and acorn/ (DEV_NOTES "Testing"); pip install playwright numpy pillow
sed 's/^const R2_THEO_ON = false;/const R2_THEO_ON = true; /' starship-cadet.html > theo_on.html
python3 day_check.py theo_on.html 14              # and 15, 20, 21, 7; each in its own CADET_WORK if side by side
python3 robust_check.py starship-cadet.html       # whole; or: quiet loop
git show cf5706ff:starship-cadet.html > base.html && python3 cadet_test.py base.html starship-cadet.html   # ALL IDENTICAL
bash check_fast.sh
```
Then: send lead 52 the commit, the off sha256 and what was run; a fresh reviewer reviews; owner checks for the small
edits in sections 1, 12 and 18.

## Gotchas
- The base has had tools/one_byte.py run on it: keep new game text in plain ASCII.
- day_check takes about 8 minutes a day; three side by side on 4 cores is fine, each with its own CADET_WORK.
- In robust_check a frame is 1/30 of a (virtual) real second: 300 frames are the ten seconds of a freeze.
- On a build with R2_QUIET_ON switched on, FR1's "20 bad frames of the last 120" card never shows: that is intended.
- plans/backlog.md row R6-1 is still open: close it when piece A is switched on.

## Open questions for the user (through the lead)
1. The freeze card: keep it for a true freeze (as built), or no card at all (`R2_FREEZE_CARD = false`)?
2. Should the card go away by itself when the game recovers (as built), or stay until Reload?
3. Where should the error list be shown later: a Dev panel, the Saves app, or nowhere?
