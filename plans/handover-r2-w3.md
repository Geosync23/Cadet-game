# Handover: W3 (piece E, pay and things to buy, R2_PAY_ON)

Written 2026-12-11 for a fresh session, because the project is moving to another account. Work is PAUSED by the user
(2026-11-15). Do not build until the lead says resume.

## Role, branch, state
- Role: W3 under lead 52. Piece E of plans/patch-review2.md (on claude/lead-52): pay by the job's length and parts, and
  more to buy.
- Branch: claude/r2-w3, from claude/staging-fable-review at cf5706ff (game 0.99.92-review, sha256 d6b9ce81...).
- On the branch: plans/pay-plan.md (commit 37d21dc7) and this note. **No game change has been made.** Nothing half done.

## What the user approved
plans/pay-plan.md, approved by the user through lead 52 on 2026-11-15 with "Go with recommended for all". That means:
1. Pay stays at about today's level; new things are priced in tens and hundreds.
2. Every kind of job pays by one rule: **4 + 2 per five minutes of work + 2 per part fetched + 6 if a part is made.**
   Not paid: the Wednesday drill, favours for crew, training lessons.
3. All pay arrives at turn-in at the board. The amount shows on the job's card beforehand and in the turn-in message.
4. **First build (approved):** the pay rule; better gifts at the store (20 to 35); better hobby kits (40 each: paints,
   fine wool, big jigsaw); a sixth set of clothes (60); three store-bought cabin things (40 to 90); a round at the bar
   (8); "Saving for" in the Wallet.
5. **Second build (NOT approved to build yet):** the ukulele at 250 as the big thing to save for, a parcel home (50,
   needs the writer), biscuits for the Works tea corner (15), a second cabin shelf (120). The off-duty jumper (80) is
   later or never.

Lead 52's build rules: behind R2_PAY_ON, off on the branch (off = cadet_test ALL IDENTICAL against d6b9ce81); split
into R2_PAY_ON and R2_SHOP_ON if one switch is too coarse; small exact-string edits; words through content/; no build
number change; build-table rows; design-doc money paragraphs in the same commit; old saves load cleanly (new wallet
fields default); prices in one table and pay in one table. Tell W2 before touching the job board's draw or take code
(W2 builds R2_CLOCK_ON and board words in section 15b on claude/r2-w2).

## What I learned from the code (line numbers at cf5706ff)
- `JOB_PAY = 15` at 14577 (section 15). `CREDITS_FRESH = 40` at 14049. No other income.
- 15 is paid in three places:
  - 16067, section 15: a machine job finished by the plain "Repairing" hold (service, repair, overhaul, and chores on a
    machine: calibrate, fault, filter, seal).
  - 16344, section 15: a cart run, when the cart is docked.
  - 17585, section 15b, `ixBoard.turnIn`: `j.kind === 'chore' && !j.machine` only.
- Unpaid today: every kind registered with `jobKindAdd` (tune, rounds, haul, stocktake, incident, leak, rewire, nozzle,
  team, the drills, fcase, conduitrun, arraycal, m23...). They are done stop by stop (`jobStepDone`, section 15's
  `workStep`), which never pays, and turn-in pays chores only.
- Confirmed in live play for tuning: taken, done and turned in through `ixBoard.turnIn`, credits 100 -> 100; lamp,
  delivery, fix, round and vent chores each 15. The other registered kinds were read from the code, not each played.
- Minutes: machine jobs use `jobMins(j)` (15528), which is `jobCapMins(j)` (22587: service 12, repair 22, overhaul 32,
  plus a tenth per tier, 40 at most) times your career speed-up. Chores and registered kinds: the sum of their stops'
  `mins` (`kindStops(j)` or `j.stops`). Parts: `j.parts`. A made part: `j.make` (`makeMins`, 15545).
- Spending: `STORE` at 14569 (rows are [name, price, gain, gift name]); `storePick` at 14578 picks ONE thing per shelf
  per visit, in turn; paying at 14921 and the Pockets path near 16952; hobby kits `HOBBIES` at 15799 (`hobbyHas`,
  `hobbyGive` 15816); bar `BAR_PRICE = 2` at 15825, paid at 15843.
- Reusable systems: gifts `SOC_GIFTS` 54647 (points by the crew member's taste, `GIFT_PTS`); cabin `CABIN_SPOTS`,
  `CABIN_FITS`, `CABIN_LOOK` 63347 (four spots; things made in the workshop, `TINKER_LIST` 63162); clothes
  `CLOTHES_FULL = 5` at 58875; the Wallet app at 13564 (`deviceApp({ id: 'wallet' })`); the job card `jobCard` 21943.
- Words: short interface words live in content/banks/*.lines (`== key` then `- text`), baked by content_gen.py and read
  with `careerText(key)`; see `tp997Words` (16945) for the pattern with a fallback.

## How I would build it
1. Pay (R2_PAY_ON): one table (`base 4, per5 2, part 2, make 6`, and the list of unpaid kinds) and one function
   `jobPay(j)` in a slot, using the job's standard minutes (`jobCapMins`, or the stops' minutes), never your sped-up
   time. With the switch on: the two section 15 payments pay nothing and drop "+15 credits" from their messages;
   `ixBoard.turnIn` pays `jobPay(j)` for every kind and says the amount; `jobCard` adds "Pays N". Check how side jobs
   (the team job) complete, since they may not pass through `ixBoard.turnIn`.
2. Shop (R2_SHOP_ON): one price table. Gifts: new `STORE` and `SOC_GIFTS` rows. Hobby kits: a second kit per hobby,
   offered after the first, more leisure per sitting. Clothes: `CLOTHES_FULL` read through a function. Cabin: three new
   things in `CABIN_FITS` and `CABIN_LOOK` (colours through `col()`, no coplanar faces). Bar: a "round" choice beside
   the drinks. Wallet: a "Saving for" pick, saved with a default so old saves load.
3. Tests: player_check, interactions_check, clothes_check, saves_check, the career and promotion checks, machine_check,
   day_check Days 1 to 3, check_fast, cadet_test with the switches off, then the full round of six. Re-measure the
   income table with the switch on.

## Gotchas
- **The store shows one thing per shelf per visit.** Ten more rows on the display shelf would make a particular thing
  hard to find. The first build probably needs a way to choose (the bar's drink chooser is the nearest thing to reuse).
  This was not in the plan's build sizes.
- interactions_check line 268 expects credits to rise at turn-in for chores; with pay moved to turn-in for all kinds,
  checks that expect pay at the machine (section 15) will need the switch-on case added, not the old case removed.
- A made part is only known when the shelf is empty, so the card's "Pays N" can be 6 lower than what turn-in pays. Say
  so in the turn-in message.
- "Training lessons" unpaid: I meant jobs carrying `j.train`. I did not count how many of a normal week's jobs carry it.
  If it is many, the income table changes; check before building, and ask the lead if it is more than a few a week.
- The arrow-follower's income (about 1,000 a week) is an estimate from the review's numbers, not measured.
- Setup in a fresh container: `pip install playwright numpy pillow`, three.js r128 into /tmp/cadet-work/three,
  `CADET_CHROME=/opt/pw-browsers/chromium` (plans/testing-guide.md section 2).
- How I measured: tools/jobs_measure.py with the shift's first hour changed from 8 to 9 and each job's parts and
  finish step added to its record (my copies were in a scratch folder and are gone; the change is three small edits).

## Open questions
- For the lead: does W2's R2_CLOCK_ON change `ixBoard` in ways that clash with paying at turn-in? Agree the order of
  merging with W2.
- For the user, only if the gotcha above holds: may the store counter offer a short list to choose from for the bigger
  things, instead of one thing per visit? My recommendation: yes.
- Second build: not approved to build; ask again after the first build is played.
