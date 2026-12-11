# Handover: lead 52 (session_01GKuymmPLvgySfNEhDYyACj), written 2026-12-11 for a move to another account

Read `plans/handover-account.md` first (the links, what a new account must do), then this. The running log with every
decision and time is the bottom of `TEAM.md` on `claude/lead-52`.

## State in one paragraph
The live game is **0.99.91** (main = claude/integration = cdd9efd, game sha256 b321a4ec...95f3). A separate, fully
tested **review version 0.99.92-review** exists on `claude/staging-fable-review` (game commit c4999dae, sha256
d6b9ce81a5254ab089f07afad01ed20edbd05e38d12a6043092f0578f9efa1c0) and is published on two Review links of the old
account. The user has NOT adopted it into main ("Not yet, I want to play it first"). A second review update
(0.99.93-review) was started from the user's 18 answers and then **PAUSED by the user** (2026-11-15). A 60-second
landscape **trailer** is at cut 3, waiting for the user's verdict. Nothing is running; the hourly check-in is off.

## What lead 52 did
1. **The Fable review** (the user: "Hire 2 Fable 5.2 workers and review the game ... Create a separate version with a
   separate link"). Reports: `plans/review-fable-code.md` (claude/fable-review-code) and `plans/review-fable-play.md`
   (claude/fable-review-play). 21 fixes, each behind its own switch, reviewed by RV37, merged by BM29, full round of six
   (`plans/round-fable.md` on claude/staging-fable-review): all six shares OK. Published 2026-11-15 as two NEW links.
   - FR1's nine (code): LOOP_GUARD_ON, SAVE_KEEP_ON, SAVE_TELL_ON, LIB_SAY_ON, SLEEP_SAFE_ON, LOAD_SAFE_ON,
     EVON_MEMO_ON, WALLS_STILL_ON, SAVE_TAB_ON; plus tools/one_byte.py (run last; about 9 MB less memory).
     TEX_READ_ON is built and stays OFF (the user: leave it off).
   - FR2's twelve (play): FRP_LINE, FOOD, TRAY, PINTAP, LEAD, PANELS, LABEL, BLINK, THANKS, TIPS, SAY, WORDS (_ON).
   - Backlog rows added on staging: R6-1 (Theo stuck Day 14, old), RV37-2 (room arrow tap, old), FR1-3, FR1-4, R4-1,
     R2-1, BM29-1, RV37-1, and FR2's not-built items (panel closing a person's card; Mum/Theo/Tomas line conditions).
2. **The questionnaire**: `plans/review-questions.html`; the user's 18 answers and the plan that follows are in
   `plans/patch-review2.md`.
3. **Review update 2 (PAUSED)**: three builders from claude/staging-fable-review; state below.
4. **The trailer**: `plans/trailer-plan.md`; work on `claude/trailer`; state below.

## Review update 2: where each piece stopped (the user said "Pause work for now")
All switches off on the branches; off must be cadet_test ALL IDENTICAL against d6b9ce81.
- **W1** `claude/r2-w1` 9b790ef6 (WIP, game off 8f14ad68...2d98): A R2_THEO_ON and F R2_QUIET_ON built. A's cause:
  Winner Stays On sends the next challenger to gate bench 7-stand-28, which on Day 14 is also an audience seat with
  Captain Marrow in it. Passed: cadet off, names, content_gen, lines, day_check 14/10/13 with A on, robust quiet + loop.
  NOT run: day_check 15/20/21, check_fast, whole robust_check.
- **W2** `claude/r2-w2` 36c9f703 (WIP, game off 44a35042...): B R2_SHADOW_ON built (cadet off identical; pictures in
  plans/review2-shots), its on-checks stopped mid-run. C R2_MEALS_ON and D R2_CLOCK_ON: code in, never run. Not
  started: check_fast, build-table rows, DEV_NOTES, G (design-doc: promotion on Day 9, answered questions moved).
- **W3** `claude/r2-w3` 37d21dc7: `plans/pay-plan.md` only. The user approved it: "Go with recommended for all"
  (pay 4 + 2 per five minutes + 2 per part fetched + 6 for a made part, every kind except the drill, favours and
  lessons, all paid at turn-in, shown on the card; first build = pay rule, better gifts, better hobby kits, a sixth set
  of clothes, three cabin things, a round at the bar, "Saving for" in the Wallet; second build NOT approved to build
  yet). No game edit made.
- Still open with the user: for F, the lead kept a card ONLY for a true freeze (every frame failing about 10 s); the
  user was asked to confirm and has not answered.
- To finish: resume or re-hire the three builders from their notes (`plans/handover-r2-w1.md`, `-w2.md`, `-w3.md` on
  their branches, if present; otherwise from the lines above and TEAM.md), then a reviewer (`plans/handover-rv37.md` on
  claude/review-rv37), a build master (`plans/handover-bm29.md` on claude/staging-fable-review), the full round, and a
  publish to the Review links only, label 0.99.93-review.

## The trailer
- Branch `claude/trailer`, tip 58920c0f. Final so far: `plans/trailer/starship-cadet-trailer.mp4` = **cut 3**
  (1920 x 1080, 30 fps, 1800 frames = 60.000 s, H.264 + AAC, 23.7 MB). Also kept: `-cut1.mp4`, `-cut2.mp4`,
  `-cut3-plaza.mp4` (spare arrival shot). Storyboard: `plans/trailer/storyboard.html`. How it is made:
  `plans/trailer/README.md`, `tools/trailer/`, `plans/handover-tr1.md` (and `plans/handover-tr2.md` if present).
- The user's notes so far: approved the landscape storyboard; cut 1 "great but the first scene waiting in the ship
  takes way too long add another shot. Also the music cuts in and out. Also the song starts a little slow"; cut 2
  "We're close. But we see the mess hall twice. Take the 2nd shot out replace with something else" and "I like it
  appearing early though". Cut 3 keeps the early mess shot and replaces the breakfast walk with the Deck 4 washroom.
  **No verdict yet on cut 3.**
- Filmed on 0.99.92-review; the game is not changed by trailer work, so no round of checks is needed.

## Seats (old account; none can be reached from another account)
FR1 session_01GKuymmYzraWXg9ELUMmqri, FR2 session_01GKuymj5amgjHqQCKPsVnFs, RV37 session_01GKuymo8n7x4hGZtoPmWXqX,
BM29 session_01GKuymivPt7VEMWm4jUuY4G, runners R1 session_01GKuymidX8V6F2KKDcoZ5LE, R2 session_01GKuymigbASLB86pjcbY5LY,
R3 session_01GKuymjwGjfNXnjezjs87rS, R4 session_01GKuymnZfZ6qmpeytQExvGQ, R6 session_01GKuymjzQWrtt6PCGyfmQUB,
W1 session_01GKuymmd1hGDgECsMrYjd9h, W2 session_01GKuymkc2sspt6i2pCznBXu, W3 session_01GKuymjjDxSWQzHcR7HHm1P,
TR1 session_01GKuymkRqx95tM2YqhXsPpr, TR2 session_01GKuymnuMUiFFUr4bbFqpc3.
Hourly check-in trig_01ETnhcbZhAdp6joKnz2otEW: switched off (it does not move to another account).

## Publish recipe for the review version (worked 2026-11-15)
`tools/publish/build.py` (branch claude/publish-pub3) in a folder with play/ and dev/: `python3 build.py GAME.html`.
For the review pages the titles were then changed to "Starship Cadet Review" and "Starship Cadet Review Dev". Phone
test with tools/publish/phone.js (inject `window.__sc = src => eval(src);` before the last `})();` in test copies;
three@0.128.0 next to it). Publish each as index.html of its own page, then declare the downloads capability on each
(needed for Download my save). Files built from game d6b9ce81: play c96229d8...4d73, dev 0eaa9f6d...a1dd.

## Gotchas learned
- **The account's 5-hour usage limit** stopped every seat for about three hours on Nov 15 (usage_limit_reached). Wake
  the seats after the reset; nothing is lost. A full round is the costliest step: the build master runs the riskiest
  checks alone first (wave 1), runners read only the round page and their own note (not DEV_NOTES), no check twice.
- **Messages cross.** Twice a change of brief reached a busy worker late (the trailer's shape; which mess shot to
  keep). Confirm the commit on origin and look at the result before passing it to the user.
- A publish or other approval request left unanswered while the user is away does not run; ask again when they are
  present.
- Runners' automatic walks (fresh_walk) differ between builds once an arrow changes on Day 0; that is not a fault.
- *.png and large videos: `git add -f`. Keep temporary publish copies out of git (.git/info/exclude).

## The user's FIRST job for the new account (2026-12-11)
One small fix only: in the introduction, following Zeke into the mess on the arrival evening, the game should sit you
down automatically and start the dinner scene with Calder; for the user it does not. Change nothing else in that scene.
The full wording, the message to paste and notes on where to look: `plans/first-prompt-lead53.md`.

## Open questions for the user
1. Adopt 0.99.92-review into the main game? (steps: `plans/handover-bm29.md`)
2. Resume review update 2? And the freeze-only card for piece F: keep it or no card at all?
3. The trailer: is cut 3 final? (spare arrival shot available; louder by 2 to 3 dB is possible)
4. After the move: should CLAUDE.md name a new "current save" link?
