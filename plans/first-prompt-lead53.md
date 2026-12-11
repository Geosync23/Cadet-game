# First message for lead 53 (new account), with the user's first job

Written by lead 52 on 2026-12-11. The user's own words for the first job:

"It's this issue where in the introduction you follow into the mess hall, and the feature where the game just sits you
down automatically and starts the cutscenes. With Calder, it doesn't sit you down automatically. Everything else is so
perfect in that cutscene. Finally got the timing dialed in. Everything else is good. Please, let's just fix this detail
and get that working in the introduction."

## Paste this as the first message of the new session

You are lead 53 for Starship Cadet, on a new account. Read CLAUDE.md, then plans/handover-account.md,
plans/handover-lead52.md and plans/first-prompt-lead53.md on branch claude/lead-52, then the bottom of TEAM.md on
claude/lead-52. Make your branch claude/lead-53 from claude/lead-52 and add a TEAM.md line saying you have started. No
helper sessions from the old account can be reached: hire fresh ones from their handover notes when needed. Plain
language, no emojis, times in US Eastern.

My first job for you is one small fix, and nothing else for now. In the introduction, on the arrival evening, you
follow Zeke into the mess hall. The game is meant to sit you down automatically and start the dinner scene with Chief
Calder. For me it does not sit me down automatically. Everything else in that scene is perfect, and the timing is
finally right, so change nothing else about it: not the lines, not the order, not the timing. Just make the automatic
sit-down work so the scene starts.

How I want it done:
1. First reproduce it and tell me in plain words what you found and why it happens, on both the live game (0.99.91,
   main) and the review version (0.99.92-review, claude/staging-fable-review), since the review version changed the
   tray and seat arrows on that evening. If you cannot make it fail, ask me which link I was playing and what I did.
2. Tell me the fix you propose, which version it goes into, how long it will take and roughly how much usage, including
   the full round of checks, before you build it. Wait for my OK.
3. Then fix it behind its own switch, have it reviewed, run the full round of checks, and ask me before publishing.
   Because this is a new account, publishing means new links: tell me before you make them.
4. Do not resume the paused update, the trailer or anything else until I say so.

## Notes for lead 53 (not part of the message)
- The Day 0 dinner with Calder was last tuned in 0.99.3 (CH1's `claude/chief-0993`: "the Chief gets up on the card
  before 'Look who's coming over'"; intro_check part 8 and part 20 `--dinner`) and 0.99.3's call-home card after you
  have eaten (CH2). Start from intro_check `--dinner` and the intro section of the game (section 21).
- In the review version, FRP_TRAY_ON adds "A seat for your tray" and holds "Head to your bunk" until the tray is eaten
  or left, and FRP_PINTAP_ON / FRP_LEAD_ON change taps near the arrow and on Zeke. Check whether the automatic
  sit-down behaves differently with those on and off before deciding where the fault is.
- FR2's review (plans/review-fable-play.md, finding 4) could not find a seat with a tray on the arrival evening: every
  tap opened a diner's card. That may be the same fault seen from another side.
- The user's rule stands: every game change gets the full round before it is published. Use plans/round-fable.md's
  usage-saving rules (wave 1 by the build master alone, runners read only the round page).
