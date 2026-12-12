# Handover: lead 53 to lead 54 (2026-12-12, about 1:35 AM Eastern)

Read CLAUDE.md first, then this note, then the last ten entries of TEAM.md (branch claude/lead-53), then DEV_NOTES.md
on claude/u97. Lead 53 handed over because its memory was getting full, not because anything is wrong.

## Role, branches, builds
- Role: lead. Branch for TEAM.md and lead notes: claude/lead-53 (make claude/lead-54 from it and carry on there).
- The game line the user plays is the REVIEW line, on this account's two Review links (nothing else is published here):
  - Review https://claude.ai/artifact/HuvcfMhoua1e596nMSB2PG (slug 88f5ef98-ce87-47ae-9e4c-9afe3865b08f), live version
    1797057012-1488 = 0.99.97-review.
  - Review Dev https://claude.ai/artifact/YVu8ReSTKLRABoP2NLmRaC (slug ff143fc1-cc7b-4173-b4d7-adc83d94f355), live
    version 1797057015-9b04 = 0.99.97-review.
- 0.99.97-review = branch claude/u97, game sha256 52165e14aebbf7981d881ab7075f33e4f7ad5c6d8f8be05796b266825ae46ee1,
  round record plans/round-0997r.md there. Chain: claude/arr-review (0.99.94) -> claude/trk-0995 (0.99.95) ->
  claude/soc-0996 (0.99.96, never published alone) -> claude/u97 (0.99.97). Start the next version from claude/u97.
- main / integration (0.99.91, the live game) are untouched and not published on this account. Do not touch them.

## The user's standing rules (all still in force)
- Plain language, no jargon, no emojis; times in US Eastern. The user is new to git and Claude Code.
- Process for game changes: explain or reproduce, propose and wait for the OK, build each change behind its own switch
  (`const NAME = true;`, all off = cadet_test ALL IDENTICAL to the build before), have it reviewed, run the FULL round,
  then publish to the two Review links only. Never publish over the "current save" Dev link in CLAUDE.md.
- Helpers: every helper must be Fable 5.2 (`model: fable`). On 2026-12-11 the user allowed up to two at a time "for the
  next few hours", not past midnight Eastern; later approved "an engineer or two, or an engineer and a reviewer" for the
  performance work, and said that for that work the lead need not consult at each step so long as the order is: analyse
  thoroughly, review, plan, then build. Use judgement and keep it modest.
- Android: NO APK unless the user asks each time. The signing key lives in the PRIVATE repo Geosync23/cadet-game-keys
  (never in the public game repo; an older key was exposed and is retired). App project: branch claude/android-app
  (merging a game branch into it wants to delete android/: keep android-app's side).
- Paused until the user says: review update 2 (plans/handover-lead52.md), the trailer, main/integration.

## What is approved and waiting to be built: 0.99.98-review ("Yes good plan", 2026-12-12)
1. Day 1 morning: Sunrise stretch keeps its time. With the change-your-clothes reminder, a second card says to use the
   washroom first, with a one-time "Go to the washrooms" button that sets the arrow there (like the Schedule's Go there).
   Later on Day 1, at a calm moment, a shower card with the same kind of button.
2. Low needs in the first few days: the FIRST THREE TIMES each need gets low, the message carries a button ("Go to the
   restroom", "Go to the mess", "Go to your bunk"...): one tap sets the arrow; the arrow you had before (a job, the
   Schedule) is remembered and comes back once you have used the place. After that, as today (NEED97_ON's tap on a need
   still works). Lead 53 had not yet read how the low-need messages are built (needPop, the toast with "Follow the
   marker", near `function needGoal`): if a button cannot sit on that message cleanly, go back to the user first.
3. With NO save file, the title/main menu's Settings is cut down to what is needed before playing (the Graphics
   setting and any performance options); gameplay preferences only in the device once you have it. Find out what the
   title's Settings holds today (titleDevice, near line 81000 on claude/u97) and propose the exact list to the user.
   Also check every tip for a setting's value stated as fixed (the user's example: the 15-minute heads-up).
4. From 0.99.97's late review: the HUD device button still reads "No device yet" during the hand-over (deviceLockLook,
   near line 15173): give it other words while introFlag('intro.device') is set.
Also noted by reviewers and left: after joining, a tradition's leader stays un-chattable to the event's end even on long
events (the user's rule taken literally); the arrow tap walks only (no auto-use); the beam ceremony still waits for you
with no limit (only the wait for a job step is capped at 12 minutes).

## Performance: the Graphics setting (the user's decisions, 2026-12-11/12)
- ONE game. A "Graphics" setting: Low / Medium / High, stored on the phone (not in the save), in the first-run main menu
  and in the device's Settings, switching LIVE during play. High = the game exactly as today (same picture, same
  performance targets, NO frame cap added); only pixel-identical, behind-the-scenes work there. Low aims at 60 frames
  a second with visual cost reduced; Medium right down the middle. A frame-rate reader under the setting and in a
  corner of the screen. Optional 30 limit kept as the player's choice. Sound identical at every level. Stars and fans
  may hold still while paused. Low's target phones: about 2-3 to 5 years old. Shadows on Low/Medium: "whatever has the
  least visual impact", and the user wants to SEE EXAMPLE PICTURES before choosing.
- The plan: plans/lite-plan.md (third version, c3589ef6) and its review plans/lite-plan-review.md, both on branch
  claude/lite-plan. Stages A1 (High items needing only proofs: H12, H1, H7, H2, H6, H8, H13), A2 (after M5, M6, M8,
  M13), B (the setting, the reader, first levers; after M1, M4, M7, S1, S2), C (after M3 and one phone reading P1).
- NEXT STEP THERE: the measurements and the shadow picture set S1 (for the user), one at a time on a quiet machine,
  results to plans/lite-measure.md; then build. Nothing has been measured or built yet. Note the reviewer's finds: the
  old frame cap (PF_CAP_ON) is dead under LOOP_GUARD_ON and must be rebuilt; the crowd is never culled off screen.
- On the docket, not started, plan first: a clean-up of the device ("redundant... mess and muck... not clear").

## How to test (this container's lessons)
- Env: `CADET_CHROME=/opt/pw-browsers/chromium`, `CADET_WORK=<a folder holding three/package/build/three.min.js and
  acorn/>` (npm three@0.128.0 and acorn; each parallel lane needs its own copy of the folder).
- The machine has 4 cores: at most 3 browser checks at once, and NOTHING else with a browser while a round runs (an
  overload restarted the container on 2026-12-11 and lost a round). Helpers must not run browsers during a round.
- The full round: plans/lead53-tools/round.py (edit S, W, OLD, ARROFF at its top; `python3 round.py lanes <names>`,
  then `python3 round.py alone`; rows land in summary.md, logs in logs/). About 2.5 to 3 hours alone. cadet_test (OLD
  vs all-switches-off must be ALL IDENTICAL), names_check, content_gen --check and one_byte are run by hand.
- Known old failures here (same on the old build; record them, do not chase): day_check 14 (Theo stuck, R6-1);
  interactions_check "a tap on someone standing in front of the glow..."; title_check "reduced motion: the plain fade";
  controller_check nights ("Sleep until 16:45") and its crash at promo3.
- Replay scripts kept in plans/lead53-tools/: n0.py and u97p.py (first night, first morning, Day 2 tips), tap.py
  (tapping people through the arrival), dlg97.py (the cabin box and the hand-over), phone.js (phone-size test of a
  published page: make a test copy with `window.__sc = src => eval(src);` inserted before the last `})();`).
- Publishing: build the two pages with tools/publish/build.py from branch claude/publish-pub3 (titles changed to
  "Starship Cadet Review" and "Starship Cadet Review Dev"), in a temporary _pub/ folder inside the repo checkout
  (delete it after), then publish_files with the slug and the live version above as base_version.
- Background waits die after two hours: restart the waiter. `sleep` chains are blocked: use a background until-loop.

## Gotchas
- Never `git add -A` in a worktree with stray folders (that is how the old signing key got committed). Add by name.
- A `const` switch is in its dead zone until its line runs: declare it above anything that reads it at load.
- The test harness runs on a stepped clock: real-time timers (setInterval, performance.now waits) barely advance in it.
- Tip cards: 200 characters at most (lines_check). Words live in content/ and are baked by content_gen.py.
- Speech bubbles must stay above the HUD's top-left buttons (controller_check "marks"): do not raise those buttons.

## Open questions for the user
- Performance, once pictures exist: the shadow look for Medium and Low; the sharpness figures; whether Medium holds
  fast screens to 60 by default; where the frame-rate reader sits.
- 0.99.98: the exact list of what stays in the first-run Settings.
- Older, from lead 52: adopt the review line into main; resume update 2; the trailer's cut 3; the "current save" link
  in CLAUDE.md belongs to the old account.
