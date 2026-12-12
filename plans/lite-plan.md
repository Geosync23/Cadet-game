# Starship Cadet Lite: the plan and the pitch

Written 2026-12-12 by the performance engineer brought on for this question. Read from the game as it stands on
branch `claude/u97` (build 0.99.97-review) and from the project's earlier speed studies. Nothing was run for this plan:
the machine was busy with a long test round, so every number below comes from records the team already has, and I say
which. No game code was changed.

Two rules from the owner run through every page of this plan:

- **The gameplay stays exactly the same.** Same days, same jobs, same crew behaviour, same saves.
- **The crew and the crowds stay the same size.** Sixty-seven people at Sunday dinner means sixty-seven people.

Everything else (how sharp the picture is, how many pictures a second, shadows, effects, sound quality, memory) is
open for trade.

---

## 1. The pitch

**What it is.** Starship Cadet Lite is the same game, drawn more gently. The ship, the crew, the days and the
stories are untouched. What changes is how hard the game makes the phone work to show them.

**Who it is for.** Two groups. First, people with a good phone who play for a long time and feel it get hot, the
picture get choppy and the sound start to crackle. That is the owner's own case. Second, people with a weaker phone,
where the full game is choppy from the first minute.

**What stays exactly the same.** Every rule, every schedule, every job, every event, every conversation. The same
number of crew in every room. Saves work the same way. The part of the game that decides what happens does not know
whether it is being drawn in full or in Lite.

**What it gives up.** Smoothness of motion (30 pictures a second instead of up to 120), some sharpness of the 3D
ship (text, buttons, Mail and the device stay fully sharp), softer or simpler shadows, plainer surfaces in the
deeper Lite levels, a slightly plainer sound, and the frosted-glass look of the buttons.

**The honest expected gain.** The game today asks the phone for a full, sharp, shadowed picture at every screen
refresh and never rests. On a 120 Hz phone, a 30-a-second cap alone asks for a quarter of the pictures. Drawing each
one a little less sharp removes about 44% of the dots in it. Together that is roughly one seventh of today's drawing
work per second on a 120 Hz phone, and a bit over a quarter on a 60 Hz phone. That figure is arithmetic on the work
the game asks for. It is not a temperature. I expect a phone that stays clearly cooler and keeps its sound clean for
much longer, but **nobody has yet measured heat on a real phone**, so I will not promise "no heat" or a number of
degrees. Section 5 says how we find out, and it takes about an hour of the owner's time.

**My recommendation in one line.** Do not make a second copy of the game. Build a "Battery saver" mode inside the one
game, and publish "Starship Cadet Lite" as the same file with that mode switched on from the start. One game to fix,
one set of saves, and the gameplay is identical because it is the same code.

---

## 2. What is making phones hot today

A phone gets hot when its processor and its graphics chip work hard without a break. When it gets too hot it slows
both down on purpose to protect itself. Then the same game takes longer per picture, the pictures come further
apart, and the sound, which needs a steady share of the processor, starts to break up. Closing and reopening the game
does not help, because the phone is still hot. Only a rest does. This matches what the owner describes.

How sure each finding is: **Measured** means it is in the team's existing records. **Read from code** means I can
see the game doing it, but its cost on a phone has not been measured. **Guess** means it is likely but needs a
measurement before anyone builds on it.

### Finding 1. The game draws a full picture at every screen refresh, and never rests

On a 60 Hz phone that is 60 pictures a second. On a 120 Hz phone (most high-end phones now, including the owner's)
it is 120. It does this when you stand still, when the game is paused, when the device covers most of the screen,
and under the title screen. This is the biggest single cause of heat, and it is why a higher-end phone can suffer
more: its faster screen asks for twice the work.

- How sure: **read from code** for the behaviour. **Measured** for the fix: the earlier study checked that a cap of
  60 draws exactly half the frames on a 120 Hz screen (600 of 1,200 in ten seconds) with ship time unchanged.
- For engineers: `loop()` ends with `requestAnimationFrame(...)` unconditionally (starship-cadet.html line 81233);
  `renderer.render` runs every frame (81231), including when `run` is false (pause, line 81118: "the view still
  draws"). A cap exists but is off: `PF_CAP_ON` / `PF_CAP`, lines 73816-73823, preview word `#pfcap` or
  `#pfcap-30`. It wraps only the main loop; eight small side loops keep their own `requestAnimationFrame` at full
  rate (lines 12521, 13920, 13937, 17822, 18670, 18701, 59449, 64094).

### Finding 2. Every picture has a lot of dots, and each dot is expensive

The 3D ship is drawn at up to 2 screen dots for every layout dot, with edge smoothing on. On a normal phone that is
about 1.3 million dots a picture; on the owner's phone unfolded, about 3.4 million. Every dot is coloured with the
most realistic (and most costly) kind of surface the graphics library offers, lit by the sun, a sky light and two
lamps, checked against a soft shadow, then put through a film-style colour curve.

- How sure: **measured** in the test browser (which has no real graphics chip, so it compares options but is not a
  phone's time): drawing at 1.5 instead of 2 cut the drawing work by 22 to 33% in three busy scenes at phone size and
  28 to 41% on the unfolded screen (plans/perf-0996.md). The cost of the realistic surfaces on a phone: **guess**.
- For engineers: `setPixelRatio(Math.min(devicePixelRatio, 2))` line 434; `antialias: !PF_NOAA` line 433;
  `ACESFilmicToneMapping` line 437; `std()` makes `MeshStandardMaterial` (line 682), as are `CHAR_MAT` (71976) and
  `CROWD_MAT` (72914); `LAMP_SLOTS = 2` point lights (1080); preview words `#pfpr` (1.5) and `#pfaa` (no smoothing).

### Finding 3. Shadows mean most things are drawn twice, every picture

The shadow picture is a large one (2048 by 2048), it is the soft kind, and it is redrawn for every single frame even
when nothing that casts a shadow has moved. Everything that casts a shadow, including every crew member, is drawn
once for the shadow and once for the screen.

- How sure: **measured**: at Sunday dinner the picture takes 171 drawing commands but the graphics chip receives
  313 once the shadow pass is counted (perf_check.json, recorded 2026-12-11). **Measured, with a warning:** in the
  test browser a half-size shadow picture saved only 1 to 11% and plain instead of soft shadows 0 to 2%. Turning
  shadows off altogether, or redrawing them less often, has **not been measured**.
- For engineers: lines 439-440 (`shadowMap.enabled`, `PCFSoftShadowMap`), 9665 (`mapSize 2048`), `placeSun` 9672.
  There is already a Shadows button in the HUD (`#shad`, lines 303 and 75612-75617), but its choice is not saved.
  `#pfsh` previews a 1024 map.

### Finding 4. A full room is a very large number of triangles

Each crew member in a crowd is built from about 4,100 small triangles up close and 2,100 further away, and is drawn
twice (see finding 3). At Sunday dinner with 67 crew the phone draws about 584,000 triangles per picture. An empty
room is 39,000 to 60,000. At 120 pictures a second that is about 70 million triangles a second. This is the cost of
the crowd, and the answer is **not** fewer people. It is simpler people at a distance, and a cheaper shadow under
each one.

- How sure: **measured** (perf_check.json: "Sunday dinner, the mess 18:30": tris 584 thousand, crew 67; DEV_NOTES
  "Crowd rendering": "the count isn't the limit; triangles are").
- For engineers: `CROWD_DETAIL` three levels (line 72302), `CROWD_FAR = 9`, `CROWD_MANY = 70`, `CROWD_FAR2 = 16`
  (72304-72305). The coarsest level (about 1,100 triangles) is only used with more than 70 people on a deck. Up to
  `FULL_MAX = 3` nearby story crew use full bodies of about 15,000 triangles (74790).

### Finding 5. Nothing piles up inside the game. The "worse over time" is the heat itself

The earlier study looked hard for a leak (something that grows the longer you play) and found none: 40 ship days in
one sitting, 12 ship hours of unbroken play, and a late save reloaded all ran at the same speed as Day 1. Memory,
the number of objects, timers and sound were flat. The latest recorded check agrees. So the slow-down over time is
the phone warming up and throttling, not the game getting heavier.

Two things then make it feel "weird" once the phone is throttled:

- When the game falls below 20 pictures a second, it stops keeping up with real time and runs in slow motion (the
  ship's clock and walking both slow down). **Read from code.**
- A few moments in the ship's calendar do a big job in one go: every ship midnight, and when a ship-wide event
  starts or ends. On a desktop these are single stalls of 49 to 386 thousandths of a second. On a hot, throttled
  phone they could be a freeze of a second or more, with a gap in the sound. **Measured on a desktop, on build
  0.99.5; the phone figure is a guess.**

- How sure about "no leak": **measured**, but on build 0.99.5 (2026-11-01). The latest record (0.99.94,
  2026-12-11) only covers a short week-of-play check: 470 to 472 geometries, memory 93 MB, flat. A long-session
  check on today's build is on the list in section 5.
- For engineers: plans/perf-0996.md "The numbers"; perf_check.json `long` and `trip`; `dt = Math.min(clock.getDelta(),
  .05)` at line 81117 feeds `tickShip(dt)` (9829-9833), so under 20 fps ship time runs slow; stalls in
  `shipDay` / `schedBuild` / `evChanged` (plans/perf-options.md section 5).

### Finding 6. The sound is made live, note by note, and it shares the same hot processor

All the music and effects are generated while you play rather than played back from recordings. That is about 900
small sound parts made every minute, an echo effect that is costly, and up to twelve murmuring voices in the mess.
On a desktop the sound uses 8 to 13% of one processor core. A phone is several times slower, and a hot phone slower
again. When the sound cannot be made in time, you hear crackle and drop-outs. I believe this is the "clipping" the
owner hears. It is not the volume being too loud: the limiter was measured at zero. It is the sound starving.

- How sure: **measured** (the sound seat's study for 0.99.5, DEV_NOTES line 2590: "the remaining dropout risk is
  CPU"). That it is the cause of what the owner hears: **likely, to be confirmed** in the heat test.
- For engineers: section 27, `SND`; `createConvolver` with a 1.8 s stereo impulse (lines 78292-78308); compressor
  78303; `voicesAt` up to 12 (78867); the loops are scheduled from the main loop with a 0.35 s look-ahead
  (`S.frame`, line 80144), so a long frame also delays sound. `SND_BUF_ON` (bigger buffer) and `SND_LONG` are
  already on.

### Finding 7. The frosted-glass buttons are re-blurred every picture (smaller)

The HUD panel, every round button, the toast and the needs strip blur whatever is behind them. Behind them is a 3D
picture that changes every frame, so the phone redoes each blur every frame.

- How sure: **guess** on the size of the cost. **Read from code** that it happens.
- For engineers: `backdrop-filter: blur(6px)` on `.hud`, `button`, `.toast` (CSS lines 15, 22, 37), `#needStrip`
  (15207), and `blur(10px)` at 55933 and 56269.

### Finding 8. The game's own thinking is already lean (so there is little to win there)

Earlier passes cut this well. The game's own code takes 0.3 to 2.4 thousandths of a second per picture on a desktop
(most at dinner with 67 crew), so perhaps 2 to 12 on a mid phone. That is comfortable at 30 or 60 pictures a second.
It only becomes a squeeze at 120. This matters for the plan: **there is no need to touch the simulation at all**,
which is how we keep the gameplay identical.

- How sure: **measured** on a desktop (perf_check.json `js`); the phone figure uses the team's usual "4 to 5 times
  slower" rule of thumb, which is an estimate.

### For weaker phones only: size and memory

The game file is 8.9 MB, it holds about 93 MB of working memory after visiting the decks, and opens in a little over
3 seconds on a desktop (so perhaps 10 to 15 on a weak phone: **guess**). None of this causes heat, but on a weak
phone with little memory it can cause a slow start or the browser closing the page. It is Stage 3 material.

---

## 3. The options

"Gain" is my judgement of how much heat and choppiness it removes: large, medium or small. "Work" is how much
building and testing. "Where" says whether it belongs in a Battery saver setting in the normal game, only in Lite, or
for everyone because nobody would see the difference. **None of these touches the rules of the game or the number
of people.**

| # | Option | What the player notices | Gain, and why | Work | Risk | Where |
|---|---|---|---|---|---|---|
| 1 | **30 pictures a second** (today: 60 or 120) | Movement and camera turns are a little less silky. Still pictures look the same. Most phone games run at 30 or 60 | **Large.** A quarter of the drawing on a 120 Hz phone, half on a 60 Hz one. Processor work drops the same way | Small. Already built as a preview (`#pfcap-30`); needs the side loops included and a setting | Low. The game already runs at different rates on different phones | Battery saver (and on in Lite) |
| 2 | **Softer 3D picture** (draw at 1.5, or 1.25, instead of 2) | The ship very slightly softer. All text, buttons, Mail and the device stay sharp, because they are not part of the 3D picture | **Large.** 44% fewer dots at 1.5; about 60% fewer at 1.25. Measured 22 to 41% less drawing work at 1.5 in the test browser | Small. 1.5 is already built as a preview (`#pfpr`); needs to be changeable while playing | Low | Battery saver; Lite goes lower |
| 3 | **Rest when nothing needs drawing**: no redrawing while paused; a slow rate under the title screen; a slower rate or a smaller drawn area while the device covers the screen | Nothing while paused (a still picture is a still picture). Under the device, the strip of ship above it moves less smoothly | **Medium.** Depends on how much time is spent paused or in the device. A paused game would cost almost nothing, so a pause really cools the phone | Small for pause and title. Medium for the device | Low for pause. Medium under the device (time still runs there, so the picture must stay honest) | Everyone for pause and title; Battery saver for the device |
| 4 | **Cheaper shadows**, in steps: (a) redraw the shadows every second or third picture; (b) a half-size shadow picture; (c) no real shadows, a soft dark patch under each person instead | (a) barely visible; (b) slightly blockier shadow edges; (c) clearly plainer: furniture no longer casts shadows | **Medium, to be measured.** Off altogether nearly halves the drawing commands and triangles in a busy room. (b) alone measured small | (a) small to medium; (b) built as a preview (`#pfsh`); (c) medium | (a) low to medium (a shadow could trail a fast mover); (c) low | (a), (b) Battery saver; (c) Lite |
| 5 | **Simpler crew at a distance** (same number of people): the less detailed body from nearer the camera, the coarsest body in any busy room, and crowd members stop casting full shadows | People further from you look slightly simpler; small parts like badges vanish at a distance | **Medium in busy rooms**, where the heat is worst. Small in quiet ones | Medium. The three detail levels already exist; this changes when each is used | Low to medium. Must be checked by eye in the big events | Battery saver (mild) and Lite (stronger) |
| 6 | **Plainer surfaces** (a simpler lighting recipe for walls, furniture and people) | Flatter, less glossy materials; highlights go. Colours would need a tuning pass to stay cosy | **Medium to large on weak graphics chips. Guess, needs measuring** | Medium to large | Medium. Every picture changes, so it needs a full look-over deck by deck | Lite only |
| 7 | **No edge smoothing** | Stair-steps on slanted edges. Worse when combined with a softer picture | **Unknown on phones** (large in the test browser, but phones do this cheaply) | Small (built as `#pfaa`), but needs a reload to change | Low | Lite only, and only if measured to help |
| 8 | **Solid buttons instead of frosted glass** | Buttons and the HUD panel lose the blur behind them | **Small to medium. Guess** | Small | Low | Battery saver |
| 9 | **Lighter sound**: a cheaper echo, fewer overlapping voices in the mess murmur, a cap on how many sounds play at once, and a lower sound resolution | Slightly drier, slightly duller sound. The murmur of a full mess is a little thinner (the people are all still there) | **Small for heat, medium for the crackle**, because it gives the sound more room on a busy processor | Small to medium | Low to medium. The sound was tuned with care; the owner should hear before and after | Battery saver |
| 10 | **Automatic step-down**: the game notices when pictures start arriving late and lowers sharpness, then the frame rate, by itself; and steps back up when the phone recovers | Usually nothing. Occasionally the picture softens a little during a long session | **Medium.** Catches the heat before it becomes choppiness | Medium | Medium. It must not flip back and forth | Stage 2; a third choice in the setting ("Auto") |
| 11 | **Spread out the calendar's big jobs** (midnight planning, event start and end) over many frames | Nothing, except that the short freezes go away | **Small for heat, medium for "things get weird"** | Medium to large; belongs to the simulation's owners | Medium. Must be proved to give exactly the same plans | Everyone (no visible change) |
| 12 | **Fewer ambient extras**: dust motes, steam wisps, the device's screen flicker | Slightly less atmosphere | **Small** | Small | Low | Lite only |
| 13 | **Smaller and faster to open** (smaller textures, less kept in memory) | A quicker start on weak phones; slightly blurrier surfaces close up | **None for heat.** Helps weak phones start and stay open. Needs measuring | Medium to large | Medium | Lite only (Stage 3) |

**Ruled out, because they would change the game:** fewer crew, smaller crowds, updating the crew's lives less
often, or simplifying what happens on other decks. The game's own thinking is already cheap (finding 8), so there is
nothing worth risking there.

---

## 4. Recommendation

### One game with a Battery saver, plus a Lite link made from the same file

I recommend **both, but as one game, not two**:

1. **A "Battery saver" setting inside the normal game** (Settings on the device: Off, On, and later Auto). It is
   saved on the phone like the sound setting, not in the game save. Off is today's picture exactly.
2. **"Starship Cadet Lite" as a second link to the same game file** with Battery saver switched on from the first
   start and the deeper Lite-only cuts (options 4c, 6, 7, 12, 13) enabled. It is produced from the main game by a
   switch, not kept by hand as a separate file.

Why not a truly separate Lite file: the game is about 81,000 lines and changes daily. A second copy would need every
fix made twice and every test round run twice, and the two would drift apart. That drift is exactly how gameplay
stops being "the same". With one file and a switch, the part of the game that decides what happens is literally the
same code in both.

Why a setting in the normal game as well: the owner's own phone is a high-end one and needs this too. People should
not have to pick the "weak phone" version to stop their good phone getting hot.

### Stage 0: find out, before building anything (about an hour of the owner's time)

- **What happens:** the heat test in section 5, using the preview words that already exist. Two sessions: the game
  as it is, and the game with `#pfcap-30.pfpr` added to the link (30 pictures a second and the softer picture).
- **Decision for the owner:** none yet. The result tells us whether Stage 1 is enough for the owner's phone or
  whether Stage 2 is needed straight away.

### Stage 1: the safe quick wins (Battery saver, first version)

- **What gets built:** the Settings row; 30 pictures a second for all the game's loops (option 1); the softer picture
  at 1.5 (option 2); no redrawing while paused and a slow rate under the title (option 3, for everyone); solid
  buttons (option 8); the Shadows button's choice remembered; shadows at half size and redrawn less often
  (options 4a and 4b) if the measurements say they help.
- **How it is tested:**
  - With Battery saver off, the picture test must come out identical to the build before. This proves the normal
    game is untouched.
  - A new check: run the same ship days with Battery saver off and on and compare a fingerprint of the simulation
    (where every crew member is, what they are doing, the clock, the game's random sequence). They must match. This
    is the proof that the gameplay is identical, and it is rerun on every build.
  - The full round of checks, as for any change.
  - **The owner's heat test on a real phone** (section 5), saver off against saver on.
- **Decisions for the owner:** Is 30 pictures a second acceptable to look at? (It can be tried today with
  `#pfcap-30`.) Should Battery saver be off or on by default in the normal game? What should the setting be called?

### Stage 2: the crowd, the sound and the automatic mode

- **What gets built:** simpler crew at a distance and cheaper crowd shadows (option 5); lighter sound (option 9);
  savings while the device is open (rest of option 3); the automatic step-down (option 10); the softer picture going
  down to 1.25 if needed.
- **How it is tested:** as Stage 1, plus a by-eye look at the biggest gatherings (Sunday dinner, the Captain's
  address, quiz night, the Line supper) with before and after pictures for the owner; the sound check plus a
  listening page for the owner (before and after); the heat test again, this time 60 minutes including a busy dinner.
- **Decisions for the owner:** approve the look of the simpler distant crew; approve the lighter sound by ear;
  choose whether Auto becomes the default.

### Stage 3: the Lite link for weak phones

- **What gets built:** the Lite-only cuts: soft patches instead of real shadows (4c), plainer surfaces (6), no edge
  smoothing if it measures well (7), fewer ambient extras (12), smaller and faster to open (13); the calendar's big
  jobs spread out (11), which benefits both versions; the Lite link published separately.
- **How it is tested:** as before, plus a deck-by-deck look-over for the owner, because every picture changes; and
  it needs **a real weak phone** to test on. The test machines cannot stand in for one. If the owner or a friend has
  an older or cheaper phone, that phone becomes the target.
- **Decisions for the owner:** which weak phone is the target; how plain is too plain (from side-by-side pictures);
  whether Lite and the main game should be able to pass a save between them (today each link keeps its own saves; the
  "Download my save" feature could carry one across).

Each stage follows the project's usual way of working: stop, publish a playable build, show pictures, report the
test results, and wait for the owner's sign-off before the next.

---

## 5. What must be measured before committing

### The owner's heat test (only a real phone can do this)

Do it twice, on different days or after the phone has fully cooled: once with the normal game, once with the saver
(for Stage 0: the same link with `#pfcap-30.pfpr` on the end).

1. Start with a cool phone: not charging, not just used for something heavy, case on or off but the same both times,
   screen brightness the same both times. Note the battery percentage.
2. Open the game with the Dev link. Open the Dev panel, Speed tab. Go somewhere busy (the mess at a meal is best).
3. Take a screenshot of the Speed card at the start, then at 15, 30 and 45 minutes. Keep playing normally in between.
4. Each time, note in a word or two: how warm the back of the phone feels (cool, warm, hot, too hot to hold
   comfortably), and whether the sound has crackled.
5. At the end, note the battery percentage again. The battery used is the best simple stand-in for heat.

What to look at on the Speed card: "Frames ... a second" and "Game code a frame". If frames per second fall over the
45 minutes while game code stays about the same, the phone is throttling from heat (what I expect). If game code
per frame climbs steadily too, something in the game is growing after all and the plan needs a new first step.
The very first screenshot also tells us whether the owner's phone really runs the game at 120 pictures a second.

### Measurements for the team, once the machine is free

1. **A long-session check on today's build** (the last deep one was on 0.99.5): 40 ship days and several real hours,
   watching memory, object counts, page elements, timers and sound parts. Confirms there is still no leak.
2. **Drawing work for each option on today's build** in the busiest scenes, one option at a time and together: 30
   and 60 cap, sharpness 1.5 / 1.25 / 1.0, shadows half-size / every other frame / off, coarse crowd, no crowd
   shadows. (Test-browser figures: good for ranking options, not for promising phone results.)
3. **Shadows off and blur off on a real phone**, read from the Speed card: the test browser cannot judge either.
4. **The sound's share of the processor** with each lighter-sound step, using the sound seat's existing probes.
5. **The calendar stalls on today's build**: are the midnight and event-start freezes still there, and how long?
6. **Opening time and memory on a real weak phone**, read from the Speed card's "Opening" line.

### Open questions for the owner

1. Which phones should "weaker phones" mean? A model or two, or "any phone from the last five years", sets how deep
   Stage 3 has to go.
2. Does the heat come on both with the phone folded and unfolded? Unfolded draws about two and a half times the
   dots, so the saver may need to be stronger there.
3. Do you usually play while charging? Charging adds its own heat and would change the test.
4. Is 30 pictures a second acceptable to you? If it feels too choppy when turning the camera, 60 on your phone is
   still half of today's work, and we lean harder on the other options.
5. Should Battery saver be something the player turns on, or should the game switch it on by itself when it notices
   the phone struggling (with a note saying so)?
6. Is a slightly plainer sound acceptable in Battery saver, given it is the best defence against the crackle?
7. Do you want Lite as a separate link with its own name, or is a setting inside the one game enough for now?
8. Earlier (2026-10-21) you said "don't change the look of the game", and on 2026-11-01 you parked the four speed
   options. I have read this request as lifting that for a saver mode and for Lite only, with the normal game's
   look untouched when the saver is off. Please confirm.

### What I am unsure about

- **How much cooler, in real terms.** All the gains above are in "work asked of the phone". How that turns into
  temperature, and how long before throttling starts, differs by phone and is not known until the heat test is done.
- **Whether the owner's phone really runs the game at 120.** If its browser already holds it to 60, the cap gives
  half the benefit I describe and the softer picture matters more.
- **The cost of shadows, frosted buttons and realistic surfaces on a real phone.** The test machines have no real
  graphics chip, so these three are informed guesses until measured on a phone.
- **Whether the crackle is entirely the processor running out of time.** The evidence points that way, but it has
  not been confirmed on the owner's phone.
- **Anything added since build 0.99.5** has only had the short leak check, not the long one.
