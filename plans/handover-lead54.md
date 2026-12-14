# Handover: lead 54 (written Dec 13, early morning Eastern)

Read CLAUDE.md, this note, then TEAM.md (last entries). Lead 53's note (plans/handover-lead53.md) still holds for anything not repeated here.

## Role, branches, builds
- Lead. Notes on `claude/lead-54` (this worktree, /home/user/Cadet-game). Never push to main or integration. Never `git add -A`. No pull request unless asked. All helpers Fable 5.2.
- The work in hand is **0.99.101-review** on `claude/u101` (worktree /home/user/u101, branched from `claude/gfx` = 0.99.100-review). Head when this was written: `93eeef21` (pushed), plus one branch still out: `claude/u101-eve` (worktree /home/user/u101-eve).
- Published: the two Review links are still 0.99.100-review (Version 6 each). The graphics preview link https://claude.ai/artifact/46rzcnzJNK9nVYcYNRJuQT is at Version 12 = 0.99.101-review up to `93eeef21`, with the preview-only reset button (that button never goes to the Review links).
- An Android app was built from `93eeef21` at the user's explicit request (before checks, their choice) and sent to them. It is now one change behind.

## What 0.99.101 holds (each behind its own switch, 30 so far)
EATTALK101, TRAY101, BED101, DLGLIST101, TRKSEE101, NIGHTWASH101, BEDARROW101, BEDGAP101, LIGHT101, BDAY101, BDAY101_LATE, FLOATSKIP101, LIFTTAP101, DOORNAV101, TOLIFT101, TOURLIFT101, SUNHU101, NEEDSTIP101, DEVTIPS101, WAITTIP101, BUBLIFT101, BARGLOW101, PANELPICK101, SAVEIO101, FOODARROW101, CAMTIP101, FOODTIP101, FITTIP101, SHOWERTIP101, OPTTIP101.
In plain words: first-evening tips spaced out; Last Light moved to the Chart room Thursday 19:30; Tamsin's birthday Wednesday Day 3 at 21:00 after Brennan's tasting table, Float hour skips that Wednesday; tapping a lift from anywhere walks you there, through doors, to the panel you tapped ("To the lift: ..."); the lift cannot be used on the welcome tour until Zeke mentions it; no Sunday long table heads-up on the first night; first-week tips (needs reminder Day 2, device tips Days 3 to 5, long-task reminder); speech bubbles lifted clear of the lift panel; the progress bar glows the first few times; Export / Import a save in Settings (also on the short Settings page before the device); the tray arrow stays until you have food; camera tip moved out of the first meal; fitness, shower and "events are optional" tips; reworded Zeke and games lines (no "tap me").
New check: `doornav_check.py` (in round.py as job `doornav`).

## Still out: claude/u101-eve (tips engineer, agent id aabf19264d7aca96e)
From the user's last notes (Dec 12 late): 
1. `FOODTIPLATE101_ON`: no dinner tip during the welcome tour; it comes once, on the Name on the Beam day, after that event, a little way into that dinner; shorter.
2. `TIPLOW101_ON`: tip cards in the lower part of the screen, never over a speech bubble or the goal arrow.
3. `BEDSTICK101_ON`: the bunk arrow must not vanish after the call home; keep the "when you've had a look around" wording.
When it reports: merge into claude/u101, `names_check`, `content_gen --check`, `lines_check`, load test (S/u101/load.py), refresh the preview (Version 13), then freeze and run the round.

## The full round
- The user's rule: ONE full round on all the work, and not before all the work is done. A round was started on frozen `93eeef21` (sha256 0228953...) and stopped by the lead about 50 minutes in when the new notes arrived. Partial rows (S/round/summary-101-partial.md): intro, arrows_default, device_check, ctl_G1, ctl_G2 OK; interactions and interactions_old only the known old failure; ctl_G3 the known promo3 crash.
- To run: from S/round, `prep.sh` (freezes /home/user/u101 HEAD into S/u, writes u101_off.html by turning every `\w*101\w*_ON = true` false: check the count matches the number of switches), then `setsid nohup bash -c "python3 round.py lanes > lanes.out 2>&1; python3 round.py alone > alone.out 2>&1" &`. Rows in S/round/summary.md; done when ALONE_DONE is in alone.out; about 3.5 hours. Background waiters die after 2 hours: restart the waiter, never the round. OLD = S/base100.html.
- 4 cores: at most 3 browser checks at once, nothing else with a browser during a round.
- Known old failures, record and move on: day_check 14 (Theo stuck); interactions "a tap on someone standing in front of the glow..."; title_check "reduced motion: the plain fade"; controller nights "Sleep until 16:45" (ctl_G4, ctl_nights) and the promo3 crash (ctl_G3, ctl_promo3); sound_check stall flake.
- After a clean round: results to plans/round-099101r.md; publish to Review https://claude.ai/artifact/HuvcfMhoua1e596nMSB2PG and Review Dev https://claude.ai/artifact/YVu8ReSTKLRABoP2NLmRaC (read each first; title replaced; Dev page gets the DEV script; no reset button). Never publish over the user's current-save Dev link.
- S is the scratchpad (/tmp/claude-0/s/297528472606/scratchpad). It does not survive a new container: a fresh session must rebuild round.py and prep.sh from plans/testing-guide.md and lead 53's note.

## Android app
- Only when the user asks, each time. Worktree /home/user/aapp (origin/claude/android-app), SDK /home/user/asdk/sdk. The signing key lives ONLY in the private repo Geosync23/cadet-game-keys; the old key (certificate 71ffc28a...) was exposed and is retired, never use it. Current key certificate begins 245440aa. Key files copied into aapp/android/ are gitignored: never commit them.
- Build: `python3 make_assets.py <game.html> three.min.js`, then `gradle assembleRelease -PgameVersion=<v> -PgameCode=<n>` online. gameCode must rise each release (last: 99101).
- The app the user has is 0.99.101-review from `93eeef21`; they will want it rebuilt after u101-eve merges (use gameCode 99102 or keep the version and raise the code).

## Loose ends on claude/u101 (docs, do before freezing or without touching the game file)
- Build-table row for 0.99.101 in plans/build-table.md / DEV_NOTES.
- DEV_NOTES paragraphs for the lead's switches: BEDGAP101, FLOATSKIP101, TOLIFT101, SUNHU101, BUBLIFT101, BARGLOW101, SAVEIO101.
- Stale comments the reviewer found: near line 47739 ("Float hour, 21:30, stays"), near 49529 / 49596 (birthday "19:00"); DEV_NOTES BDAY101_LATE paragraph says Float hour runs alongside.
- `doornav_check.py` is missing from CLAUDE.md's file list, plans/testing-guide.md, tools/affected.py, plans/opt-cover/cov_run.sh.
- TEMPORARY `JUMP100_ON` is still in the build.

## Standing rules added this stretch
- **At most two workers at a time** (the user, 2026-12-13: "You and two workers", confirmed as two helpers in total). Queue the rest.
- Tell the user about any change that could affect existing saves before it ships. Known: saves that straddle this update can miss Tamsin's party or Sato's address once.
- The user considers the game feature complete: polish only.
- No emojis, plain language, US Eastern times.

## Open questions for the user
- When to remove JUMP100_ON.
- Camera tip now lands Day 1 about 11:00 during the shift: move it before the shift?
- Zeke waits up to about 165 seconds at the lift if the player runs ahead; a short pause after "Four, please"; the spine ladder is not held on the tour.
- Days 3 to 5 carry two tips each; Day 2's hobby tip follows the needs reminder at 17:30.
- One leftover lift-panel tap that opens no deck list.
- A "library of old saves" check for save compatibility (later job).
- Older: frame-rate numbers per Graphics level, Low's shadow lag, shuttle Tern rename, Dugnad lines, what "tontey" meant.
- Still owed: performance measurements to plans/lite-measure.md; device clean-up plan. Paused: update 2, the trailer, main/integration.

## Update, Dec 13 about 2:30 AM Eastern
- The second full round (frozen 1b0e1b36, sha256 ad51b2a7...) was stopped by the lead about 90 minutes in: device_check failed (TIPLOW101: the first-open tip card sits over the device's Record tile and blocks the tap), and ctl_G3 showed three m19 failures ("the ring never named it") not on the known-old list. Partial rows: S/round/summary-101b-partial.md.
- Running (the two allowed): tips engineer on the tip card fix (claude/u101-eve); nav engineer on the m19 question (claude/u101-nav).
- Stopped, to resume two at a time (each is resumable with SendMessage, work may be uncommitted in its worktree):
  1. Removals for 0.99.101 (agent a77335714203dcf8a, worktree /home/user/u102, branch claude/u102): shadows button, crew button (NOSHADBTN101_ON, NOCREWBTN101_ON) and the Jump to the Last Light setting out; a save that used the jump keeps `SHIP.flags['jump100.ex']`.
  2. Device redesign audit, read-only (agent a3b3910b4fc0ad722): writes plans/device-redesign-audit.md.
  3. Device redesign builder (agent aeea80766424aa8ba, worktree /home/user/dev9, branch claude/device9, switch DEVICE9_ON): 22 apps to 9; step 1 is the foundation and Today. NOT to be merged anywhere until the audit is done and the user has seen it. Mock-up the user approved: https://claude.ai/artifact/Hw6J54qL4ZxLKJPyC3VR2o (copy in /home/user/dev9/plans/device-redesign-mock.html). The user asked for the "Today aboard" traditions line to stay on Home.
- Then: merge the fixes and removals into claude/u101, preview Version 14, new app (gameCode 99103), ONE full round.
- Redesign changes from the user after the builder was briefed (tell the builder and the audit when they resume; the mock in /home/user/dev9/plans/ is already updated): (1) Settling in is NOT folded into Today: it stays its own app, renamed (proposed "Welcome aboard"; the user offered "welcome tour / welcome package"), says on opening that it goes away once you have settled in, and does. (2) People keeps its tile name; its two buttons are "People I know" and "Full crew roster" (not "Everyone"). (3) The Needs page inside Me keeps the full colour scheme it has now (NEED_COL per need, amber when low, icons). (4) The "Today aboard, N traditions" line stays on Home. (5) On the home grid, Welcome aboard comes second, straight after Today. (6) Home must keep telling you how you are: the needs and effect notes (e.g. needing the bathroom) and the outfit line (e.g. clothes dirty), exactly as today (the user, Dec 13: "if it doesn't, it should"). (7) Welcome aboard opens with a friendly welcome ("Welcome aboard. This app is here to help you settle into your new life on the Dugnad..."), and only then says none of it is required and that it goes away once you know your way around. (8) The user went to bed Dec 13 about 3 AM Eastern with this instruction: finish fixes and removals, finish the audit, build the redesign from the audit using your judgement, merge all, then build an APK, refresh the preview, and start ONE full round. So the redesign IS to be merged once built and the audit is done.

## Update, Dec 13 about 1 PM Eastern
- The helper account hit its Fable limit (resets Dec 19, 3 AM Eastern). No helpers can run until then unless the user allows another model. The user asked for careful usage: scripts only, short replies.
- All of this is merged on claude/u101, head c073f6d4 (pushed): tip fix and DEVWAIT101_ON (tips wait while the device is open unless on the DEVTIP101 list), NOSHADBTN101_ON / NOCREWBTN101_ON, the Jump setting deleted, controller_check m19 fix, and **the device redesign, DEVICE9_ON** (claude/device9, built by the device engineer from plans/device-redesign-audit.md; old app ids kept as hidden pages behind 9 hubs plus Welcome aboard). Build number still 0.99.101-review.
- Lead's own checks on the redesign (S/d9/summary.txt): cadet off ALL IDENTICAL, device, appt, saves, events, intro, interactions, clothes, controller a11y/firstuse/cards/edge, day 3 OK; career, player, frp OK after the lead updated those three check files; title only the known old failure. An older save (made on the pre-redesign build, Day 3, a reminder choice set) loads in the redesign with no errors (S/d9/sv/).
- Frozen build sha256 d4938209...; prep.sh now also turns DEVICE9_ON off (37 switches). Preview link at Version 14. App: S/StarshipCadet-0.99.101-review-c.apk (gameCode 99103, current key), sent to the user.
- **The full round started 12:57 PM Eastern Dec 13** on that frozen build; about 3.5 hours. Then plans/round-099101r.md and, if clean, the two Review links.
- Not done on the redesign: the user has not yet reviewed it in play; the builder's own report never arrived (cut off), so its judgement calls are only in DEV_NOTES ("Device redesign: nine apps") and design-doc.md.

## Update, Dec 13 about 5 PM Eastern
- The full round on 0.99.101-review (frozen d4938209, claude/u101 c073f6d4) finished 4:02 PM Eastern: clean for the game. Results and the six check fixes are in `plans/round-099101r.md` on claude/u101 (head 20824114; controller_check.py and machine_check.py changed, the game file did not).
- The Review links are still on 0.99.100 (Version 6). Not published: the redesign, the later tip changes and the removals have had no reviewer pass (helpers blocked until Dec 19, 3 AM Eastern). Waiting for the user's word on whether to publish without it.
- **The user, Dec 13 about 5 PM Eastern: the "every change gets a reviewer" rule is removed** (now in CLAUDE.md "How we work"). Reviewers only when the user agrees, case by case. So the Review links were published after the clean round.
- Review links published Dec 13 about 5:15 PM Eastern: both Version 7 = 0.99.101-review (frozen d4938209; no reset button; Dev page has the DEV script). Next: the user plays it on a phone.
- **The user, Dec 13 evening: Fable is available again (weekly reset used), but the lead keeps working alone.** No helpers unless the user asks; no major team changes planned.

## Update, Dec 14: repair minigame tests (the user's ask)
- The user is rethinking "no mini-games" (design-doc line 19 still says none; not changed yet, this is only a test). Asked for test minigames for the first repair jobs in several presentations and styles.
- Built as a separate page, nothing in the game: https://claude.ai/artifact/Ss3ZVmHXGGJQjm7xxeYsv1 (Version 1). Source without the backdrop picture: `plans/minigame-tests-src.html` (replace `__BG__` with a data: URI of a 390x844 game screenshot; scratch build script was in the session's scratchpad).
- Eight tests: fan belt (picture-in-picture detailed, full-screen cartoon, in-world ring), light relays (picture-in-picture detailed, cartoon wires, device-screen circuit puzzle), oven tune (picture-in-picture oscilloscope, cartoon hold-the-heat). Waiting for the user's picks before anything is designed into the game.
- Dec 14 later: the user likes all the picture-in-picture ones; asked for ten more where they make sense (hauling needs none). Version 2 of the page adds ten picture-in-picture tests: oven element, oven door seal, galley plant grease filter, washer pump, grow light lamp, air scrubber filter, chiller recharge, water filter bowl, main fan bearing, rounds panel. All open without errors; only the first fan belt one was played to the end by script.
- Dec 14 late: minigame page Version 3 = 71 tests (every hands-on job of weeks 1 and 2, picture-in-picture). The user's timing rule and the full analysis are in `plans/minigame-analysis.md`. Next: the user plays; then lengthen repairs to their 37 s, and discuss the after-week-2 table before building more. Not in the game; design-doc line 19 unchanged.
- Dec 14, the user's decision: the HYBRID (minigame first, then the normal progress bar runs out whatever time is left, with the "check your device" tip). Written in `plans/minigame-analysis.md`. Page Version 4 = 78 tests incl. weeks 3 and 4 and the leftover bar. Still not in the game; design-doc not yet changed (do both together when integration starts).

## Update, Dec 14 about 12:30 AM Eastern: THE MINIGAME VERSION (a parallel version, the user's words: "equally as important, not reduced")
- Branch `claude/minigame` (worktree /home/user/mg), head 56232547, build 0.99.101-minigame, frozen sha256 3064da54... (scratch `frozen-mg.html`). Section 15m, switch MINIGAME_ON; how it hooks in is in that branch's DEV_NOTES. New check mg_check.py (OK). cadet_test vs 0.99.101-review: ALL IDENTICAL (minigames are off in a check's browser unless ?mg).
- Preview (its own link, never the main preview): https://claude.ai/artifact/A7SGtNyoBueZonbij2TC4x (Version 1). App: `StarshipCadet-0.99.101-minigame.apk` sent (app id app.starshipcadet.minigame, name "Cadet Minigames", gameCode 99105, current key; installs beside the main app). The Android build now takes -PappId and -PappLabel.
- Full round started 12:27 AM Eastern on the frozen build (prep.sh now freezes /home/user/mg and turns MINIGAME_ON off too; round.py has an `mg` job). Results to go in plans/round-099101mg.md on claude/minigame.
- The user's two notes after the build started: (1) speech bubbles must show above the window: DONE in this build; (2) training days should SHOW the minigame playing itself, then "your turn": NOT built yet; needs the lesson steps (tuning, rounds, making it safe, tracing) hooked to minigames first. The user allowed ONE Fable 5.2 helper for this work.
- Main version (claude/u101, Review links Version 7) is untouched.
- Dec 14, later the same night: the first round was stopped (the user asked for more before it). Added on claude/minigame (head 3186cb44, frozen sha256 09245a75...): JOBPIN101_ON (arrow pin on the machine, "Tap to repair", pin_check.py OK for all 26 Tier 1 machines), ZEKEWAIT101_ON (Zeke at the ramp foot when you sign). App rebuilt (gameCode 99106) and sent; preview Version 2. THE ROUND RESTARTED at 12:38 AM Eastern by the container's clock on this build (40 switches off in the off copy; round.py now has `mg` and `pin` jobs).
- One Fable helper (agent, branch claude/minigame-train in /home/user/mg2, from claude/minigame 56232547) is building: lesson steps hooked to minigames (tuning, rounds, tracing, making it safe) and training demos (the minigame plays itself, then your turn). It must not run a browser until the round's alone.out says ALONE_DONE. Its work needs merging onto 3186cb44 (it does not have the pin and Zeke commits) and its own round.
- Dec 14, 1:09 AM Eastern (container clock): the round was stopped again for more notes and RESTARTED on claude/minigame cbc35b75, frozen sha256 faf5eb62... (42 switches off in the off copy). Added: DEVTIPJOB101_ON (first device tip at the first repair, not the lathe), Settings "Minigames only once" (settings.mgOnce / mgDone), CLOCKFWD101_ON (safety net; the user's report that the arrow does not move to the job board when you clocked in before Zeke's "First, clock in" was NOT reproduced: ask the user where they were and what the arrow showed). App: gameCode 99108, app id app.starshipcadet.minigame, name "Starship Cadet" (the user wants the name unchanged). Preview Version 3.

## Update, Dec 14, about 4:50 AM Eastern
- The round on the first minigame build (faf5eb62) was stopped at the user's request after it showed new failures (intro: Torres; interactions: washer tap, wording, tip; mech: wording; arrows step6 crash, a one-off). Days 0 to 24 had passed (14 known old).
- Fixed on claude/minigame, head d45d15fb (file sha256 starts 116091a388a0bd8a, frozen at scratchpad frozen-mg.html): Zeke at the ramp by plan (no hand-move), dn101 tap box only for doorway arrows, a tap on the arrow's thing starts the job, device tip rule in TEACH's older row; checks updated (interactions_check, mech_check). Details in DEV_NOTES "The minigame version".
- Rerun OK on the final file: intro, interactions, mech, mg, pin, arrows step6; cadet_test vs 0.99.101-review ALL IDENTICAL. The full round has NOT been rerun on this file.
- Published: minigame preview Version 4 (https://claude.ai/artifact/A7SGtNyoBueZonbij2TC4x); app sent, gameCode 99109, app.starshipcadet.minigame, label Starship Cadet.
- Helper's training demos: branch claude/minigame-train, commit 47211c48 (based on 56232547), never run in a browser; helper idle. Next: rebase onto d45d15fb, run mg_check (parts F to K are new), then checks.
- Scratch tools for single-step tracing: scratchpad bis/ (wash.py, zk.py, d/ with traced copies of checks).
