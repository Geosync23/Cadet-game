# A lighter Starship Cadet: analysis and plan (second version)

Written 2026-12-12 by the performance engineer brought on for this question, revised the same day after the owner's
decisions. Read from the game on branch `claude/u97` (build 0.99.97-review; every line number below is from that
copy of `starship-cadet.html`) and from the project's earlier speed studies. **Nothing was run for this plan**: the
machine was busy with a long test round. Every number comes from a record the team already has, and each one says
which record. No game code was changed.

This document is in the order the owner asked for: **analyse first, then plan, then build**, with a reviewer
checking the analysis before any planning is trusted. Part 2 is the analysis, written so a reviewer can check each
claim. Parts 3 and 4 are what could be done. Part 5 is the order of work. Part 6 is what to measure.

## 0. The owner's decisions (2026-12-12) and what changed in this version

| # | Decision | What it changed here |
|---|---|---|
| 1 | One game, no second file. The lighter drawing is a switch in Settings ("Light mode" as a working name) | The separate "Lite link" is gone. Part 4 proposes a final name |
| 2 | Light mode aims for **60 pictures a second**. 60 is the floor to aim at, not 30 | Part 4 is rebuilt around holding 60 by lowering the cost of each picture. 30 survives only as an optional extra, argued in 4.4 |
| 3 | The normal game must look **exactly** as it does now. Only behind-the-scenes work is allowed there | New Part 3: every idea for the normal mode that changes no pixel, with how that would be proved |
| 4 | No phone heat test for now | The old "Stage 0" is replaced by measurements the team can take itself (Part 6). The phone test is kept as an optional later confirmation |
| 5 | Analyse, then plan, then build; a reviewer checks the analysis | Part 2 is a list of numbered claims, each with its line numbers or its record, and a checklist for the reviewer |
| 6 | (For context) On a first run with no save, the title screen's Settings will be cut down to what is needed before playing | 4.5 says where the Light mode switch should live so it works there |

Two rules run through everything, in both modes:

- **The gameplay stays exactly the same.** Same days, jobs, crew behaviour and saves.
- **The crew and the crowds stay the same size.** Sixty-seven people at Sunday dinner means sixty-seven people.

---

## 1. The pitch, in brief

**The normal game stays as it is.** Not one dot of the picture changes unless the player flips the new switch.
Behind the scenes there is a short list of honest savings (Part 3), but I have to say plainly: earlier passes
already took most of what can be had without touching the picture. In ordinary play the normal game will run about
as warm as it does today, unless the owner decides that holding a 120 Hz screen to 60 pictures a second counts as
"the same picture" (question 1 in Part 7). That one choice is worth more than everything else in Part 3 together.

**The new switch makes each picture cheaper, and aims to hold 60.** With it on, the 3D ship is drawn a little less
sharp, shadows are simpler, distant crew are simpler (never fewer), the frosted-glass buttons become plain, and on
fast screens the game stops at 60 pictures a second instead of 120. The game plays identically, because the part
that decides what happens is untouched and is the same code.

**The honest expected gain.** On a 120 Hz phone, 60 instead of 120 halves the pictures drawn. Drawing at 1.5
instead of 2 removes about 44% of the dots in each. Together that is a little over a quarter of today's drawing
work per second on such a phone, before shadows, crowd detail and glass are counted. On a 60 Hz phone the saving is
the 44% and whatever the other items add. These are sums on the work the game asks for, not temperatures. No heat
has been measured on a real phone, so no degrees are promised.

---

## 2. The analysis: what the game does today

How to read this part. Each claim has a number (C1, C2, ...), what it says, the evidence, and how sure it is:

- **Measured**: in an existing record. The record is named.
- **Read from code**: the game can be seen doing it at the lines given, but its cost on a phone is not measured.
- **Guess**: likely, but needs a measurement before anyone builds on it.

All measured drawing figures come from a test browser with no real graphics chip ("software graphics"). They are
good for ranking one option against another. They are not a phone's times.

### 2.1 How often a picture is drawn

**C1. The game draws a full picture at every screen refresh, without exception.** 60 a second on a 60 Hz phone,
120 on a 120 Hz phone. *Read from code:* `loop()` always draws (`renderer.render`, line 81231) and always asks for
the next frame (line 81233).

**C2. It also draws at full rate while paused.** *Read from code:* line 81118 ("nothing moves and ship time stands
still; the view still draws"). The pause card is a see-through dark layer over the live picture (`pauseSet`, line
14474, `background:rgba(6,14,18,.55)`).

**C3. While paused the picture is not actually still.** The stars keep drifting and fans keep turning. *Read from
code:* the star drift at lines 81199-81205 uses the frame's time step and is not inside the `if (run)` test; the
spinning parts at line 81212 likewise. (Dust, at 81207, does stop.)

**C4. It draws at full rate under the title screen, where none of it can be seen.** *Read from code:* the title is
an opaque layer over the whole page (`#title{position:fixed;inset:0;z-index:70;background:var(--bezel)}`, CSS line
246; `--bezel:#1b1f24`, line 83). `titleHold()` freezes the ship (`freezeSync`, line 9814) but the loop still draws.

**C5. It draws the whole screen while the device covers two thirds of it.** On a phone held upright the device is
an opaque sheet over the bottom 66% of the screen. *Read from code:* `.device{... background:var(--bezel) ...
left:0;right:0;bottom:0;height:66vh;border-radius:24px 24px 0 0}` (CSS lines 86-87). Ship time keeps running while
it is open (the device is not in `freezeSync`'s list, line 9814), so the visible third must stay live. On wide
screens the device is a side panel with a gap round it (`.device.wide`, line 89), so this does not apply there.

**C6. A cap on pictures per second is already built, and off.** *Read from code:* `PF_CAP_ON` / `PF_CAP`, lines
73816-73823, switched on only by the preview word `#pfcap` (60) or `#pfcap-30`. *Measured:* with the cap at 60 on a
120 Hz test clock, 600 of 1,200 frames were drawn in ten seconds and ship time was unchanged (plans/perf-0996.md,
"Visual trade-offs" table; script `plans/perf-0996-probes/captest2.py`).

**C7. The cap covers only the main loop. Nine smaller loops each ask for their own frame at full rate.** *Read from
code:* `deviceFrameStep` (12521), `pointWatchStep` (13920), `tipClear` (13937), `putFrame` (17406), `ixFrame`
(17822), `guideTick` (18262, only while it has work), `recFrame` (18670), `trkFrame` (18701, which does its work
only every 400 ms), `clothesFrame` (59449), `roofFrame` (64094). Several of these carry small pieces of game logic
(a chore's stop finishing in `ixFrame`, needs gains in `recFrame`), so they must keep running in step with the main
loop whatever is done.

**C8. A scene with nobody walking is still never the same picture twice.** So "do not redraw when nothing changed"
has almost nothing to catch during play. *Read from code:* stars drift every frame (81199-81205); dust floats
(81207-81211); glows breathe (`PULSES`, 81214); steam rises (81215); every standing person sways slightly
(`animateRig`, lines 72176-72179, `Math.sin(t * 1.7)` and `Math.sin(t * .45)` on the hips, for the player too);
wall screens are repainted ten times a second (81217, `drawScreen` 649-669); the night light eases all day
(81192).

**C9. Below 20 pictures a second the game itself slows down.** *Read from code:* the frame's time step is capped
at one twentieth of a second (`Math.min(clock.getDelta(), .05)`, line 81117) and the ship's clock advances by that
step (`tickShip`, line 9833). At 60 or 30 this never happens. On a badly throttled phone it would feel like slow
motion.

### 2.2 What each picture costs

**C10. The 3D picture is drawn at up to 2 screen dots per layout dot, with edge smoothing.** *Read from code:*
`setPixelRatio(Math.min(devicePixelRatio, 2))` line 434; `antialias: !PF_NOAA` line 433. *Measured:* drawing at 1.5
instead cut drawing work 22%, 26% and 33% in three busy scenes at phone size, and 28%, 41% and 35% at the unfolded
size (plans/perf-0996.md, "Visual trade-offs" table and section 6; script `vis.py`).

**C11. Every surface uses the most realistic, most costly lighting recipe the graphics library has.** *Read from
code:* `std()` returns `MeshStandardMaterial` (line 682); so do the people (`CHAR_MAT` 71976, `CROWD_MAT` 72914).
Lights: a sky light and a sun (9661-9662) plus two lamps per deck (`LAMP_SLOTS = 2`, line 1080). A film-style
colour curve on every dot (`ACESFilmicToneMapping`, line 437). The cost of this on a phone: *guess.*

**C12. Shadows: a 2048 by 2048 soft shadow picture, redrawn for every frame.** *Read from code:* lines 439-440 and
9665. *Measured:* at Sunday dinner the picture is 171 drawing commands, but 313 reach the graphics chip once the
shadow pass is counted (perf_check.json, recorded 2026-12-11 on 0.99.94, scene "Sunday dinner, the mess 18:30",
`calls` 171, `gl` 313). *Measured:* a 1024 shadow picture saved 5%, 6% and 1%; plain instead of soft shadows 0 to
2% (plans/perf-0996.md). *Not measured:* shadows off, or redrawn less often.

**C13. The shadows of still things are already drawn cheaply.** An earlier pass replaced every still shadow-caster
with a few simple stand-ins. *Record:* plans/handover-performance.md, build 0.27.25 ("Shadow pass from 260-650
draws to about 30-60"). *Read from code:* the stand-ins are shown only to the shadow pass (line 3241-3245).

**C14. A shadow picture can almost never be reused as it is.** It changes whenever something that casts a shadow
moves or the sun moves. Every standing person sways (C8), and you are always in the picture. The sun follows the
camera, in whole steps of the shadow picture's grid (`placeSun`, lines 9672-9683). So during play there is no frame
where the whole shadow picture is the same as the last one. *Read from code.*

**C15. A busy room is a very large number of triangles.** *Measured:* 584 thousand per picture at Sunday dinner
with 67 crew; 39 to 60 thousand in the empty arrival rooms (perf_check.json, `tris`). Each crowd member is about
4,100 triangles near and 2,100 far (DEV_NOTES "Crowd rendering (0.20.x)"), drawn once for the picture and once for
the shadow. *Read from code:* three detail levels (`CROWD_DETAIL`, line 72302); the far level from 9 tiles
(`CROWD_FAR`, 72304); the coarsest level (about 1,100 triangles) only with more than 70 people on a deck
(`CROWD_MANY`, `CROWD_FAR2`, 72305). Up to three nearby story crew use full bodies (`FULL_MAX = 3`, 74790; about
15,000 triangles each per DEV_NOTES).

**C16. Still furniture is joined into deck-wide pieces, one per material.** *Read from a code comment* (line
73779: "mergeMeshes (4b) merges a deck's still furniture into one mesh per material"). If so, furniture far off
screen is still sent to the graphics chip each frame. How many of the triangles sent are off screen: *not measured.*

**C17. The frosted-glass panels blur the live picture behind them.** *Read from code:* `backdrop-filter:blur(6px)`
on the HUD panel, every button and the toast (CSS lines 15, 22, 37), the needs strip (15207), and `blur(10px)` at
55933 and 56269. The cost on a phone: *guess.*

### 2.3 The game's own thinking

**C18. The game's code per picture is small.** *Measured:* 0.3 to 2.4 thousandths of a second on a desktop, the
most at Sunday dinner (perf_check.json, `js`). The team's rule of thumb is that a mid phone is 4 to 5 times slower
(perf_check.py line 14), so perhaps 1.5 to 12. That rule is an estimate.

**C19. The obvious savings there have already been taken.** *Records:* people off screen are posed only every
tenth frame (build 0.27.27: crowd posing at Sunday dinner 1.07 to 0.41 ms; `CROWD_POSE_EVERY`, line 72307, used at
72964). Things that never move no longer have their positions recomputed (0.27.26). The main loop's per-frame
waste objects were removed (0.27.30-0.27.32; line 81124's note: "about 600 a frame"). A later pass looked again at
busy frames and parked it as too small: "at most ~0.15-0.2 ms of 2.4" (plans/handover-opt-render.md, item 7). Crew
on other decks are worked out "on paper", not animated (`updateDeckCrew`, line 75377, handles the deck you are on).

**C20. A few small per-frame leftovers remain.** *Read from code:* a new vector each frame in `placeSun` (9680);
two small functions made each frame (81147, 81175); `for ... of` loops over dust, glows and lamps (81207, 81214,
9698); a text key built each frame in `tallSync` (3246-3248); a two-item list each frame in `ixFrame` (17828);
`tipClear` looks up two page elements by name every frame (13939). Each is tiny.

**C21. Some moments in the calendar do a big job in a single frame.** *Measured (desktop, build 0.99.5):* every
ship midnight 49-114 ms; when a ship-wide event starts or ends 290-386 ms; other re-plans 50-107 ms
(plans/perf-0996.md, "Stalls that come with the calendar"; scripts `hitch.py`, `hitch2.py`). *Read from code,
today's build:* the cause is still there: `shipDay` throws away every stored day plan when an event changes
(`SHIP_DAYS.clear()`, line 11573). Whether the timings are the same today: *to be re-measured.*

### 2.4 Growth over a long session

**C22. Nothing piles up.** *Measured (build 0.99.5):* over 40 ship days in one sitting, 12 unbroken ship hours, and
a late save reloaded: game code per frame, worst frames, memory after clean-up, object counts, page elements,
timers, listeners and sound were all flat (plans/perf-0996.md, "The numbers" 1 to 4; scripts `long.py`, `long2.py`,
`realtime.py`, `reload.py`, `realclock.py`). *Measured (0.99.94):* the shorter standing check is flat too: 470 to
472 geometries, 41 textures, 93 MB (perf_check.json, `long` and `trip`). The deep version has **not** been rerun on
builds after 0.99.5.

**C23. So "worse the longer I play" is the phone warming and slowing itself, not the game getting heavier.** This
is a conclusion from C1, C10-C15 and C22, not a measurement. It has never been confirmed on a real phone.

### 2.5 Sound

**C24. All sound is made live, part by part.** *Measured:* about 900 small sound parts are made each minute and
finish; 9 to 65 are playing at any moment (plans/perf-0996.md, "The numbers" 4). *Read from code:* each short sound
builds its own little chain, for example `tone()` and `noise()` (lines 78328-78350).

**C25. Finished sound parts cost nothing once they end, and sound memory does not grow.** *Measured:* DEV_NOTES
line 2590 (the sound study for 0.99.5: "finished one-shot chains left to the garbage collector cost no render time
after they end"; all flat over 30 minutes; scripts `plans/sd5-probes/zombie.py`, `long_audio2.py`).

**C26. The sound's steady cost is real, and it is what breaks up on a hot phone.** *Measured:* on a desktop core
the hum takes 8%, with music 13%, with the mess at the rush 13% (DEV_NOTES line 2590; script `cost.py`). The same
note concludes "the remaining dropout risk is CPU". The limiter was measured at 0 dB of reduction, so the crackle is
not loudness. That this is what the owner hears as "clipping": *likely, not confirmed.*

**C27. The mess murmur keeps twelve voice chains running however many are heard.** *Read from code:* one
`voice2` chain (an always-running tone, two filters, a panner) is started for every entry in `VOICES` (line 78923),
and `voicesAt(n)` (78867) only decides which of them are allowed to speak. Whether stopping the unheard ones saves
measurable time: *not measured.*

**C28. The echo is a costly kind.** *Read from code:* a convolution echo with a 1.8 second stereo tail (lines
78292-78296, 78307). Its share of C26's cost: *not measured.*

### 2.6 What the picture test can and cannot prove

**C29. The picture test already skips drawing most frames, and the game does not mind.** `cadet_test.py` steps the
game by hand and draws only the last frame of each step (lines 23, 32, 82-87). So the game's state does not depend
on every frame being drawn. This is what makes "skip a drawing nobody can see" safe in principle.

**C30. The picture test compares whole-page screenshots at desktop size with a hand-stepped clock.** It can prove
"the picture is the same" for anything visible in its shots. It cannot see how smooth motion is, and it does not
open the device at phone size. Some proofs in Part 3 need one or two shots added.

### 2.7 Checklist for the reviewer

1. Open each line number in C1-C8 and confirm the code says what is claimed, especially C3 (stars and fans under
   pause), C5 (the sheet is opaque and edge to edge), C7 (the list of loops is complete: search
   `requestAnimationFrame(`), and C8 (nothing else would make a still scene truly still).
2. Check C12, C15, C18 and C22's second half against perf_check.json. Check C6, C10, C21 and C22's first half
   against plans/perf-0996.md. Check C24-C26 against DEV_NOTES line 2590.
3. Challenge C14 and C16, which rest on reading alone. C16 rests on a comment, not on the merge code itself.
4. Challenge C23. It is an inference. Is there any other explanation the records do not rule out?
5. Confirm nothing in Part 3 changes what the simulation decides, and nothing in Part 4 does either.

---

## 3. The normal mode: what can be done without changing one pixel

The owner expected there might be little left here, and said that would be an acceptable answer. **For heat during
ordinary play, that is the answer.** While you are walking round the ship with the screen in view, the cost is the
drawing itself (C10-C15), and every lever on drawing changes the picture. The game's own thinking is already lean
(C18, C19). What is left falls into three groups: moments when a drawing cannot be seen, freezes, and small tidying.

"Proved by" says how each would be shown to be pixel-identical. The standard proof is the project's own:
`cadet_test.py OLD NEW` must report ALL IDENTICAL.

### 3.1 The one large item, which needs the owner's ruling

**N1. Hold 120 Hz screens to 60 pictures a second.**
- What: on a 60 Hz phone, nothing changes at all. On a 120 Hz phone the game draws 60 pictures a second.
- Is it identical? **Every picture drawn is exactly the same picture.** There are half as many of them, so motion
  and camera turns are a little less silky on a fast screen. It changes smoothness, not the image. Whether that
  counts as "visually identical" is the owner's call, and I list it as question 1, not as a given.
- Proved by: cadet_test ALL IDENTICAL (its clock is hand-stepped, so it cannot even see the cap); `captest2.py`
  for the frame count.
- Gain: **large** on 120 Hz phones (half the drawing and half the game's thinking per second; C6). None on 60 Hz.
- Risk: low. Effort: small (built; it should be widened to the nine side loops, C7).
- Confidence: high that it halves the work on a 120 Hz screen. Not known: whether the owner's phone runs the game
  at 120 at all.

### 3.2 Drawings nobody can see

**N2. With the device open on a phone, draw only the strip of ship that shows above it.**
- What: tell the graphics chip to colour only the top part of the screen while the opaque sheet hides the rest (C5).
- Is it identical? Yes for every visible dot, provided the drawn area reaches a little under the sheet's rounded top
  corners and the full picture is drawn again on the frame the device closes.
- Proved by: a new pair of shots in cadet_test (or device_check) at 390 by 844 with the device open: old and new
  page screenshots identical; and a shot on the first frame after closing.
- Gain: **medium, only while the device is open**: up to about two thirds of the per-dot work. The shadow pass and
  the triangle work are not reduced. Mail, Schedule, Needs and Settings all live in the device, so this is real
  playing time.
- Risk: low to medium (the camera already shifts while the sheet is open, `deviceFrameStep` 12520-12530; the two
  must agree). Effort: small to medium. Confidence: medium (the saving depends on dots being the main cost on phones,
  which C10 supports but a phone has not confirmed).

**N3. Do not draw under the title screen.**
- Is it identical? Yes: the title is opaque and covers everything (C4). The first picture must still be drawn before
  the title lifts (the loading bar waits for it, `titleStep`, line 80979).
- Proved by: title_check's shots identical; cadet_test identical.
- Gain: **small** overall (a short time), but it stops the phone warming up before play even starts.
- Risk: low. Effort: small. Confidence: high.

**N4. While paused, stop drawing.**
- Is it identical? **Not quite, and this needs the owner's yes.** Today the stars keep drifting and fans keep
  turning behind the dimmed pause card (C3). If drawing stops, they hold still until Resume. Everything else under a
  pause is already still. I would call it more correct (the card says "The ship waits for you"), but it is a
  visible difference, so it is question 2.
- Proved by: cadet_test identical (it does not pause); a new shot proving the first frame after Resume is identical
  to today's.
- Gain: **large while paused, none otherwise.** A pause would cost the phone almost nothing, so pausing becomes a
  real way to let it cool.
- Risk: low. Effort: small. Confidence: high.

### 3.3 Freezes

**N5. Spread the calendar's big jobs over many frames** (midnight planning; an event starting or ending; C21).
- Is it identical? Yes for pixels, and it must also be identical for the plans themselves. The plans are worked out
  from fixed inputs, so making them early or in pieces should give the same plans.
- Proved by: cadet_test identical; day_check, events_check and food_check unchanged; and a direct proof in the style
  of `fxverify.py`: every plan made in pieces compared with the plan made in one go, zero differences.
- Gain: **none for heat. It removes the short freezes**, which matter more on a hot phone and can cause a gap in
  the sound.
- Risk: medium (it is inside the simulation's planning, the one place where "gameplay identical" must be proved,
  not assumed). Effort: medium to large; it belongs to the simulation's owners. Confidence: high that the freezes
  exist (measured on 0.99.5; the cause is still in today's code).

### 3.4 Shadows

**N6. Reuse the shadow picture when nothing changed.** *Finding: there is nothing to reuse during play* (C14).
People sway, so their shadows change every frame. The only time the shadow picture is truly unchanged is under a
pause, which N4 covers better. Gain: none. Not proposed.

**N7. Keep the still furniture's shadows, and redraw only the movers' shadows on top.**
- What: while the sun has not stepped (you are standing still or the camera has settled), the still part of the
  shadow picture is the same as last frame. Keep it, and each frame add only people, doors and carts.
- Is it identical? In principle yes: the same depths end up in the shadow picture. In practice it needs a custom
  shadow pass inside the graphics library (the pass is already wrapped once, line 3241), and "identical" would have
  to be proved dot for dot.
- Proved by: cadet_test identical, including its shots while walking and turning (the kept part must be thrown away
  correctly whenever the sun steps).
- Gain: **unknown, possibly small.** The still part is already down to 30-60 cheap draws (C13). Measure the split
  first (M5).
- Risk: medium to high. Effort: large. Confidence: low. **Do not build without the measurement.**

### 3.5 Sending less that is off screen

**N8. Split the deck-wide furniture pieces so parts off screen are not sent** (C16).
- Is it identical? The same triangles land on the same dots. Drawing order inside a material changes, which is safe
  for solid surfaces under the project's "no coplanar surfaces" rule; see-through pieces would be left as they are.
- Proved by: cadet_test identical on every deck.
- Gain: **unknown.** It trades fewer triangles for more drawing commands, and the busy rooms are already close to
  the 450-command budget (perf_check.json: up to 311 in the wide phone view). Measure first (M6).
- Risk: medium. Effort: medium. Confidence: low.

### 3.6 Sound, made the same with less

**N9. Stop the mess-murmur voices that are not being heard** (C27).
- Is it the same? Same sound to the ear (the voices are random each time anyway, so no two runs are sample for
  sample alike). No pixels involved.
- Proved by: sound_check; `mess_rec.py` recordings before and after at 0, 1, 3, 24 and 39 crew, levels matching;
  `cost.py` for the saving.
- Gain: **small for heat; possibly useful against crackle** in a half-full mess. Unmeasured.
- Risk: low to medium (the sound was tuned with care). Effort: small to medium. Confidence: low to medium.

**N10. Fewer sound parts for the same short sounds** (the "900 a minute", C24).
- Finding: the earlier study already showed that finished parts cost the sound nothing (C25). Making fewer would
  save a little tidying-up work on the main processor, not the sound's own time. Gain: **small.** Effort: medium.
  Confidence: medium that it is small. Not worth doing on its own.
- The sound's real steady costs (the echo, the number of voices, C26-C28) can only be cut by changing how it
  sounds. That belongs in Light mode (L8), not here.

### 3.7 Small tidying

**N11. One frame scheduler for the nine side loops; skip each while its subject is hidden** (C7).
- Is it identical? Yes, if they keep their present order. Proved by: cadet_test, interactions_check, clothes_check
  and bubble_check unchanged.
- Gain: **very small** on its own. Its real value is that any cap (N1, or Light mode's) then applies to everything
  evenly. Risk: low to medium (order). Effort: small to medium. Confidence: high.

**N12. Remove the remaining per-frame leftovers** (C20) and skip repainting wall screens when none is in view
(81217). Identical; proved by cadet_test. Gain: **very small** (an earlier pass measured the whole remaining
opportunity at under a tenth of the frame's code, C19). Effort: small. Confidence: high that it is small.

### 3.8 Ranked, with confidence

| Rank | Item | Gain | When it helps | Confidence | Needs the owner? |
|---|---|---|---|---|---|
| 1 | N1 60 on 120 Hz screens | Large | All play, 120 Hz phones only | High | **Yes: does it count as identical?** |
| 2 | N2 draw only the visible strip under the device | Medium | While the device is open, phones held upright | Medium | No |
| 3 | N4 no drawing while paused | Large, but only while paused | Paused | High | **Yes: stars and fans hold still under pause** |
| 4 | N5 calendar freezes spread out | No heat; removes freezes | Midnight, event start and end | High they exist | No |
| 5 | N9 unheard murmur voices stopped | Small | In the mess | Low to medium | No (the sound seat should hear it) |
| 6 | N3 no drawing under the title | Small | At start-up | High | No |
| 7 | N7 keep still shadows | Unknown | Standing still | Low | No; measure first |
| 8 | N8 split furniture pieces | Unknown | Zoomed in | Low | No; measure first |
| 9 | N11, N12, N10 tidying | Very small | Always | High that it is small | No |
| - | N6 reuse whole shadow picture | None | - | High | - |

**Plainly:** without N1, the normal mode will not run noticeably cooler while you are actually playing. N2, N3 and
N4 give the phone rests; N5 removes freezes; the remainder is housekeeping. Earlier passes are why: plans/perf-p4-plan.md
(shadow stand-ins, still things frozen, posing only who is on screen), plans/opt-plan.html and
plans/handover-opt-render.md (shaders kept, deck builds, "lighter busy frames: parked, measured small"), and
plans/perf-0996.md (no leak; one calendar stall fixed).

---

## 4. Light mode: holding 60 with a cheaper picture

Everything in this part happens **only when the player turns the switch on**. With it off, none of it runs.

### 4.1 What "hold 60" needs

A picture every sixtieth of a second leaves 16.7 thousandths of a second for everything.

- **The graphics chip's share** is the big one and the one heat comes from. It is cut by fewer dots (L2), cheaper
  dots (L3, L6, L7) and fewer triangles (L3, L4).
- **The processor's share** is the game's code (perhaps up to 12 on a mid phone at Sunday dinner, C18) plus the
  graphics library's own work for each drawing command (313 at dinner, C12; its cost on a phone is not measured, see
  M3). On a weak phone at a big gathering this side could be the limit, and the only Light-mode lever on it is fewer
  drawing commands: no shadow pass takes 313 down to 171.
- Where a phone still cannot hold 60, the owner's rule applies: it dips, and that is allowed.

### 4.2 The options inside Light mode

| # | Option | What the player notices | Gain, and why | Work | Risk |
|---|---|---|---|---|---|
| L1 | **Stop at 60** on faster screens | Motion a little less silky on a 120 Hz phone. Nothing on a 60 Hz phone | **Large on 120 Hz** (half the pictures, C6). None on 60 Hz | Small (built; widen to the side loops) | Low |
| L2 | **Softer 3D picture**: draw at 1.5 instead of 2 | The ship very slightly softer. Text, buttons, Mail and the device stay sharp (they are not part of the 3D picture) | **Large.** 44% fewer dots; measured 22-41% less drawing work (C10) | Small (built as a preview; needs to change live) | Low |
| L3 | **Simpler shadows**, in steps to be chosen from measurements: half-size; redrawn every second picture; or a soft dark patch under each person with no cast shadows | Half-size: slightly blockier edges. Every second picture: barely visible. Patches: clearly plainer, furniture casts no shadow | **Medium to large, to be measured.** Patches remove the whole second drawing of the scene: nearly half the commands and triangles in a busy room (C12, C15) | Small to medium | Low to medium |
| L4 | **Simpler crew at a distance** (same number of people): the lighter body from nearer the camera, the coarsest body in any busy room | People further off look slightly simpler; tiny parts such as badges vanish at a distance | **Medium in busy rooms**, where it is hottest (C15) | Medium (the three levels exist; this changes when each is used) | Low to medium; check by eye at the big events |
| L5 | **Plain buttons instead of frosted glass** | Buttons and the HUD panel lose the blur behind them | **Small to medium. Guess** (C17) | Small | Low |
| L6 | **Automatic sharpness**: if pictures start arriving late, step the 3D sharpness down (1.5, then 1.25, then 1.0) and back up when there is room | Usually nothing. Under strain the ship softens a little instead of stuttering | **Medium.** This is the lever that actually holds 60 | Medium | Medium (it must not flip back and forth) |
| L7 | **Plainer surfaces** (a simpler lighting recipe) | Flatter, less glossy materials. Colours need a tuning pass to stay cosy | **Medium to large on weak chips. Guess** (C11) | Medium to large | Medium (every picture changes; deck-by-deck look-over) |
| L8 | **Lighter sound**: a cheaper echo, fewer murmur voices at once, a lower cap on overlapping sounds | Slightly drier sound; a full mess a little thinner (everyone is still there) | **Small for heat; medium against crackle** (C26-C28) | Small to medium | Low to medium; the owner should hear before and after |
| L9 | **No edge smoothing** | Stair-steps on slanted edges, worse with a softer picture | **Unknown on phones** (C10's source measured it large in software but warns phones do this cheaply) | Small, but needs a reload | Low |
| L10 | **Fewer ambient extras** (dust, steam) | A little less atmosphere | **Small** | Small | Low |

Ruled out in both modes, because they would change the game: fewer crew, smaller crowds, updating the crew's lives
less often, simplifying what happens on other decks.

### 4.3 Stages for Light mode

- **Light 1 (the safe core):** the switch; L1; L2 at 1.5; L5; the HUD Shadows button's choice remembered; L3's
  gentlest step that the measurements support.
- **Light 2 (holding 60 under strain):** L6; L4; L3's stronger step if needed; L8.
- **Light 3 (weak phones):** L7; L9 and L10 only if measured to help. This stage needs a real weak phone to judge.

### 4.4 Is there still a case for 30?

Not as the target. The owner has set 60, and the stages above are built to hold it.

One honest case remains for 30 as a separate, optional extra that is off unless the player chooses it: it is the
only lever that halves **both** the graphics chip's work and the processor's work together, with no further loss of
picture quality. On a phone that cannot reach 60 even at Light mode's lowest settings, a steady 30 looks and feels
better than a rate that wobbles between 35 and 55. And for someone on a long journey with no charger, it roughly
halves the remaining draw. If kept, it should be its own line under the Light mode switch (for example "Longest
battery: 30 pictures a second"), never switched on by the game itself. If the owner would rather not have it at
all, nothing else in this plan depends on it. Question 4.

### 4.5 The switch: its name and where it lives

**The name.** "Light mode" will be read by many people as a bright colour theme (as in "light mode / dark mode").
I suggest **"Lighter graphics"**, with one line under it: "Keeps your phone cooler and the battery longer. The game
plays the same." Alternatives: "Cool running", "Battery saver". Question 5.

**Where it lives.**

- **Stored on the phone, not in the game save**, under its own key, the way the sound's On/Off and Volume are
  (`S.prefs`, lines 80086-80091, key separate from the save). Then it exists before any save does, survives a new
  game, and is the same for all three save slots.
- **Read at the very start of the page**, before the picture is set up. The page already reads storage that early
  for the title screen (the `ls` helper, line 361), and the drawing is set up just after (lines 432-440). Reading
  it there means even things that can only be chosen at start-up (edge smoothing, L9) can follow the switch.
- **Shown in two places, one stored value:** in the title screen's cut-down Settings on a first run (decision 6),
  and in the device's Settings (`deviceApp({ id: 'settings' ...`, line 13538) once the player has the device.
  Sound On/Off and Volume are the other obvious "before you play" settings for that cut-down page.
- **Changing it mid-game** should take effect at once for everything that can change live (rate, sharpness,
  shadows, glass, crowd detail, sound) and say "applies next time you open the game" for anything that cannot.

### 4.6 How Light mode is proved not to change the game

1. **Switch off: pixel-identical.** `cadet_test.py OLD NEW` ALL IDENTICAL, as for any change.
2. **Switch on: the same game.** A new check runs the same ship days with the switch off and on and compares a
   fingerprint of the simulation: where every crew member is, what they are doing, the clock, and the game's random
   sequence. They must match exactly. An earlier engineer used this method for the crowd (plans/handover-performance.md,
   0.27.27, "a fingerprint of crew positions, poses and `R()` matches across builds").
3. **Switch on: looked at.** Every picture differs by design, so the owner sees before-and-after pictures of the
   busiest scenes before each Light stage is accepted.
4. **The full round of checks**, as for any change.

---

## 5. The order of work

1. **Review of this analysis.** A reviewer works through 2.7. Claims that fail are corrected before anything else.
2. **Measure** (Part 6), once the machine is free. No building. The results replace every "guess" and "unknown"
   above with a number, and decide the open choices (which shadow step, whether N7 and N8 are worth anything).
3. **Plan.** A short build plan from the measured results, for the owner's sign-off, with the answers to Part 7.
4. **Build, normal mode first** (pixel-identical work: N2, N3, N11, and N1 and N4 if the owner says yes; N5 with the
   simulation's owners). Each piece: cadet_test ALL IDENTICAL, the full round, then review.
5. **Build Light 1, then Light 2, then Light 3**, each one stopping for the owner's review with a playable build,
   before-and-after pictures and the test results, as the project always does.
6. **Optional, whenever the owner wishes:** the phone heat test (6.3) to confirm the real-world gain.

---

## 6. What to measure

### 6.1 Rules for measuring

One script at a time, never alongside a test round (perf_check's own notes: load and timing figures jump when
other checks run). All on build 0.99.97 or its successor, with the build's sha256 written beside every result.
Results go in one file, `plans/lite-measure.md`.

### 6.2 The list for when the machine is free

| # | What | Script | Scenes and settings | Numbers to record | Decides |
|---|---|---|---|---|---|
| M1 | Today's baseline | `perf_check.py NEW.html` | All its scenes and views | `calls`, `gl`, `tris`, `js`, `crew` per scene; `load`; `long`; `trip` | The starting line for everything |
| M2 | Still no leak on today's build | `plans/perf-0996-probes/long.py BUILD 40 OUT.json`, `long2.py BUILD 40 OUT.json`, `realtime.py BUILD 12 OUT.json`, `reload.py` with a late save | 40 ship days; 12 unbroken ship hours in the mess; a late save reloaded | Game code per frame, worst frames, memory after clean-up, geometries, textures, scene objects, page elements, timers, listeners, save size, on days 1, 10, 20, 30, 40 | Whether C22 still holds (last deep run was 0.99.5) |
| M3 | The processor's cost of drawing | A small new probe beside `perf_check.py` (time spent inside `renderer.render`, picture not waited for) | Sunday dinner, quiz night, the Line supper, the storm party; portrait and trifold-open; shadows on and off | Milliseconds inside `renderer.render` per frame, with `gl` | 4.1: whether drawing commands limit 60 on weak phones |
| M4 | Drawing work per Light option | `plans/perf-0996-probes/vis.py BUILD OUTDIR variants twice`, extended with new variants | Sunday dinner (67 crew), the Captain's address (48), quiz night (55); phone 390 by 844 at 3x, folded, unfolded. Variants: today; sharpness 1.5, 1.25, 1.0; shadow 1024; shadows every second frame; shadows off; coarse crowd; far crowd from 5 tiles; crowd casting no shadows; plain surfaces (a quick trial swap); glass off; and the Light 1 and Light 2 sets together | Drawing work (median of 7) and the before/after pictures for each | Which steps go into Light 1, 2, 3 |
| M5 | What the shadow pass is made of | A small new probe: count commands and triangles in the shadow pass by kind | The same three scenes, and an empty room | Shadow-pass draws and triangles: stand-ins, crowd, full bodies, doors, other | Whether N7 is worth anything; how much L3 and L4 can save |
| M6 | How much is sent but off screen | A small new probe: per drawn piece, triangles inside and outside the view | Each deck by the lift and in its busiest room, usual zoom 1.5 and widest 0.7 | Triangles sent, triangles in view, per material piece | Whether N8 is worth anything |
| M7 | Frame cap behaviour | `plans/perf-0996-probes/captest2.py BUILD`, extended to count the nine side loops | A 120 Hz test clock, 10 seconds, cap 60 | Main-loop frames and each side loop's calls | N1, L1, N11 |
| M8 | Calendar freezes on today's build | `plans/perf-0996-probes/hitch.py BUILD 13 7 OUT.json` and `hitch2.py` | Days 13 to 19 in real time (covers the diplomatic visit) | Every frame over 25 ms: when, how long, which function | Whether N5 is still needed and how big |
| M9 | The sound's cost, part by part | `plans/sd5-probes/cost.py BUILD 2`, plus `long_audio2.py BUILD 20` | Hum; plus music; plus the mess at the rush; then again with the echo bypassed, and with only the heard murmur voices running | Sound-thread processor share per part; dropouts; late starts | N9, L8 |
| M10 | The device-open saving | `vis.py` with a variant that draws only the top 34% | Phone portrait, device open, the mess and the junior common room | Drawing work, full against strip | N2 |
| M11 | Frosted glass | Cannot be measured in the test browser | - | - | L5 stays a guess until a phone reading (6.3) |

Roughly half a day of machine time in total, in pieces. M3, M5, M6 and the extensions to M4, M7 and M10 are small
new measuring scripts (not game changes) and would live in `plans/lite-probes/`.

### 6.3 Optional later: the phone heat test

Not needed to start. It is the only way to turn "work saved" into "cooler phone", and the only way to settle the
guesses on glass, surfaces and shadows on a real graphics chip. When the owner chooses: a cool phone, not charging,
same brightness; the Dev link, Dev panel, Speed tab; a busy place; a screenshot of the Speed card at the start and
at 15, 30 and 45 minutes; a note of how warm the phone feels and whether the sound crackled; the battery percentage
at start and end. Once with the switch off, once with it on, on different days. If "Frames a second" falls while
"Game code a frame" stays level, the phone is throttling from heat (C23). The first screenshot also shows whether
the phone really runs the game at 120.

---

## 7. Questions for the owner

1. **Does holding a 120 Hz screen to 60 pictures a second count as "visually identical" for the normal mode?**
   Every picture is the same; there are half as many, so motion is slightly less silky on fast screens only. If
   yes, it is the largest normal-mode saving by far (N1). If no, it lives only inside the new switch (L1).
2. **While paused, may the stars and fans hold still?** Today they keep moving behind the dimmed pause card. If
   they may stop, a paused game costs the phone almost nothing (N4).
3. **Shadows inside the new switch: how plain is acceptable?** Softer shadows, or soft dark patches under people
   with no furniture shadows? Pictures of each will come with the measurements.
4. **Do you want the optional "30 pictures a second" extra kept** as a separate line the player can choose (4.4),
   or left out altogether?
5. **The name:** "Lighter graphics" (my suggestion), "Light mode", "Cool running", "Battery saver", or another?
6. **Is a slightly plainer sound acceptable inside the switch** (L8)? It is the best defence against the crackle.
7. **Which phones should "weaker phones" mean?** A model or two sets how far Light 3 has to go, and that stage
   needs one such phone to judge it on.

## 8. What I am unsure about

- **How work saved turns into a cooler phone.** Unknown until a phone is measured (6.3).
- **Whether the owner's phone runs the game at 120.** If its browser already holds 60, N1 and L1 give nothing there
  and sharpness, shadows and crowd detail carry the whole gain.
- **The cost of realistic surfaces, frosted glass and shadows on a real graphics chip** (C11, C17, C12). The test
  browser cannot judge them well.
- **Whether the crackle is entirely the processor running short** (C26). The records point that way; it has not
  been confirmed on the phone.
- **C16** rests on a code comment; I did not trace the merge code itself. M6 settles it.
- **C14 and N7.** I am confident whole-picture reuse never applies during play. Whether keeping only the still part
  is worth its difficulty I cannot say without M5.
- **Whether a mid or weak phone can hold 60 at Sunday dinner even with everything in Light 2.** The processor side
  (4.1) may be the limit, and it is estimated, not measured.
- **Anything added after build 0.99.5** has only had the short leak check (C22). M2 closes that.
