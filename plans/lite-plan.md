# Graphics levels for Starship Cadet: analysis and plan (third version)

Written 2026-12-12 by the performance engineer brought on for this question. This version follows the reviewer's
notes (`plans/lite-plan-review.md`, commit 6de38955) and the owner's final decisions of the same day.

**Nothing was run for this plan.** The machine was busy with a long test round. Every number comes from a record the
team already has, and each one says which. No game code was changed.

**Line numbers** are from `starship-cadet.html` at the head of branch `claude/u97` (commit 57f135d3, build
0.99.97-review, 81,240 lines). The second version's numbers were up to one line early; they are corrected here.

The order is the one the owner asked for: analysis first (Part 2, already reviewed once), then what could be done
(Parts 3 and 4), then the stages (Part 5), then what must be measured and which stage waits on it (Part 6).

## 0. The owner's decisions, and what they changed

| # | Decision (2026-12-12) | Where it lands |
|---|---|---|
| 1 | One game. A setting called **Graphics** with three levels: **Low, Medium, High**. Stored on the phone, not in the save. Reachable from the first-run main menu and from the device's Settings. It must switch **live**, with no reload | 4.1 to 4.4 |
| 2 | **High is the game exactly as today**: same picture, same frame rate (no cap added). Behind-the-scenes work that changes no pixel is welcome if it is real; if there is none, that is fine. Pausing may stop the drawing (stars and fans may hold still) | Part 3 |
| 3 | **Low** aims at 60 pictures a second with the picture made cheaper. The optional 30 is kept as a separate choice for the player | 4.2, 4.5 |
| 4 | **Medium** is right down the middle between High and Low | 4.2 |
| 5 | Shadows on the lower levels: whatever has the least visual impact, and the owner wants to **see examples** | 4.3 and picture set S1 in Part 6 |
| 6 | **Sound stays exactly the same at every level** | 2.5; all sound items are dropped |
| 7 | A **frame-rate reader** under the setting and in a corner of the screen | 4.6 |
| 8 | Low is aimed at phones between about 2-3 and 5 years old | 4.2, Part 7 |

Two rules hold at every level:

- **The gameplay stays exactly the same.** Same days, jobs, crew behaviour and saves.
- **The crew and the crowds stay the same size.** Sixty-seven people at Sunday dinner means sixty-seven people.

---

## 1. In brief

**High stays as it is.** Not one dot changes, and the frame rate is left alone. There is a real but modest list of
behind-the-scenes savings (Part 3). The two that are certain give the phone a rest rather than making play cheaper:
a paused game stops drawing, and with the device open only the visible strip of ship is drawn. Three more might
make busy rooms cheaper to draw with the same picture, but each needs a measurement before anyone can say so. During
ordinary play on High, expect the phone to run about as warm as today.

**Low and Medium make each picture cheaper.** The 3D ship is drawn less sharp, shadows are simpler, distant crew
are simpler (never fewer), and the frosted-glass buttons become plainer. Low also stops at 60 pictures a second on
fast screens. The player can flip between levels while playing and watch a small frame-rate number to see the
effect.

**What can honestly be promised.** Drawing at Low's sharpness is about 61% fewer dots than High on a sharp phone
screen; Medium is about 28% fewer. On a 120 Hz phone Low also draws half as many pictures. Those are sums on the
work asked of the phone. They are not temperatures, and nobody has measured this game on a real phone's graphics
chip. **60 is a reasonable aim and an unproven result**: likely in ordinary rooms on a recent phone, doubtful at
the big gatherings on a mid-range phone, where the limit may be the processor rather than the picture (2.3).

---

## 2. The analysis

Each claim has a number, its evidence and how sure it is. **Measured** = in a named record. **Read from code** =
the game can be seen doing it at the lines given; its cost on a phone is not measured. **Guess** = needs measuring.
"(review: ...)" marks what the reviewer corrected. All measured drawing figures come from a test browser with no
real graphics chip, so they rank options; they are not a phone's times.

### 2.1 How often a picture is drawn

**C1. A full picture is drawn at every screen refresh, without exception.** *Read from code:* `renderer.render`
at 81232; the next frame is asked for at 81234, through `loopGuard` (81095-81102). No branch skips the draw. Only a
hidden tab rests.

**C2. It draws at full rate while paused.** *Read from code:* comment at 81119; the pause card is a see-through
dark layer (`pauseSet`, 14467; card style at 14473, `rgba(6,14,18,.55)`).

**C3. Under pause the picture still moves.** *Read from code:* stars (81200-81207) and spinning parts (81213) use
the frame's time step outside `if (run)`. (review:) also the rec deck's water and sim screens (their clock is real
time, 8903, 9513), and for the first second the camera, wall cutaway, doors and night light finish settling
(81138-81193). Wall screens are repainted ten times a second with an unchanged picture (81218).

**C4. It draws at full rate under the title screen, unseen.** *Read from code:* `#title` is opaque and covers the
page (CSS 246; `--bezel:#1b1f24`, 83); `titleHold` freezes the ship (`freezeSync`, 9813-9814). (review:) for a new
game the ship is set up under the title (81018-81030), and the title closes with a 0.3 second switch-off during
which the ship shows.

**C5. With the device open on an upright phone, the whole screen is drawn though an opaque sheet hides the bottom
two thirds.** *Read from code:* CSS 86-87 (`height:66vh`, opaque, edge to edge, no slide animation). Ship time
keeps running under it. (review:) the side-panel layout is used only when the screen is clearly wider than tall
and at least 720 wide (12717), so the unfolded TriFold held upright also gets the bottom sheet. `66vh` is not
always 66% of the visible height (the browser's address bar), so the sheet's top must be read from the element.

**C6. The frame cap that was built earlier does not work in today's build.** (review: the second version said it
was built and working; that was wrong.) *Read from code:* the cap only catches a frame request whose callback is
`loop` (`cb !== loop`, 73823). Since `LOOP_GUARD_ON = true` (462) the game asks with `loopGuard`, never `loop`
(81100, 81234, 81236), so the test never matches and `#pfcap` does nothing. The "600 of 1,200 frames" measurement
(plans/perf-0996.md) is from build 0.99.5, before the guard. **The same fault breaks the Dev panel's Speed card**
(76849), so its "Frames a second" line cannot be trusted today. And the old cap's rule (a frame once 13.7 ms have
passed) would take a 90 Hz screen to 45 and a 75 Hz screen to 37.5. Any frame limit must be rebuilt, and must go by
the screen's own rate.

**C7. Ten smaller loops run every frame beside the main loop, and nearly all carry game logic.** (review: ten,
not nine.) *Read from code:* `deviceFrameStep` 12520, `pointWatchStep` 13919, `tipClear` 13936, `putFrame` 17405,
`ixFrame` 17821, `guideTick` 18260 (started at 18384, never stops), `recFrame` 18669, `trkFrame` 18700 (works every
400 ms), `clothesFrame` 59448, `roofFrame` 64094. Sometimes running: `pointFrame` 13855, `clockUndoFrame` 16476.
Dev mode only: `dvFrame` 77050. Also two timers (59612, 75871). All ten run before the main loop in each frame, and
game results depend on that order (a chore stop finishing in `ixFrame`, needs gains in `recFrame`, the crate tidy
in `putFrame`).

**C8. A scene with nobody walking is never the same picture twice.** *Read from code:* stars, dust, breathing
glows, steam, wall screens (81200-81218), and every standing or seated person sways (`animateRig`, 72173;
72176-72179). So "do not redraw when nothing changed" has nothing to catch during play. (review: the night light
only moves at dusk and dawn, not all day.)

**C9. Below 20 pictures a second the game itself slows down.** *Read from code:* the time step is capped at a
twentieth of a second (81118) and the ship's clock advances by it (`tickShip`, 9829; 9833).

### 2.2 What each picture costs the graphics chip

**C10. The 3D picture is drawn at up to 2 screen dots per layout dot, with edge smoothing.** *Read from code:*
433-434. *Measured:* drawing at 1.5 cut drawing work 22%, 26%, 33% at phone size and 28%, 41%, 35% unfolded
(plans/perf-0996.md, script `vis.py`). This is the one saving with a basis that does not depend on the machine:
44% fewer dots.

**C11. Most of the picture uses the costliest lighting recipe.** *Read from code:* `std()` 682, `CHAR_MAT` 71977,
`CROWD_MAT` 72915; a sky light and a sun (9661-9662); two lamps a deck (1080); a film-style colour curve (437).
(review: not every surface; screens, posters, labels and glow marks are the plain kind.) Cost on a phone: *guess.*

**C12. Shadows are a 2048 by 2048 soft shadow picture, redrawn every frame.** *Read from code:* 439-440, 9665.
*Measured* (perf_check.json, 2026-12-11, build 0.99.94): Sunday dinner in the upright phone view is 171 drawing
commands for the picture and 313 with the shadow pass. (review:) the worst total in the record is 467 (the storm
party, wide view). *Measured in software:* a 1024 picture saved 5%, 6%, 1%; plain instead of soft 0-2%.

**C13. The shadow pass is 53 to 142 drawing commands, about 40% of the total in a busy room.** (review: the second
version's "30-60" was an old forecast, not a result.) *Measured:* perf_check.json, `gl` minus `calls`: 142 at
Sunday dinner; 72 and 78 in the arrival rooms with no crew. Still things are drawn into it through simpler
stand-ins (3241-3245).

**C14. Soft shadows also cost on every lit dot of the main picture, not only in the second drawing.** (review's
addition.) *Read from code:* `PCFSoftShadowMap` (440) makes each lit dot read the shadow picture several times. The
software test browser is a poor judge of this, so its "plain saved 0-2%" says little about a phone. *Guess:*
possibly large on a phone.

**C15. The whole shadow picture can never be reused during play.** *Read from code:* everyone sways (C8), you are
always inside the shadowed square, and the sun follows the camera in steps (`placeSun`, 9672-9683); while you walk
it steps constantly because the camera eases after you (81141).

**C16. Most of a busy room's triangles are the room, not the crowd.** (review's correction.) *Measured*
(perf_check.json): the mess hall is 432 thousand triangles with 27 crew and 584 thousand with 67. That is about 3.8
thousand per added person, so at Sunday dinner the crowd is roughly 45% and the room roughly 55%. Empty arrival
rooms are 39 to 60 thousand. *Read from code:* crowd detail levels and distances at 72303-72308: the lighter body
from 9 tiles; the coarsest only with more than 70 people on a deck beyond 16 tiles, or (review:) at an event
gathering of more than 40 beyond 12 tiles (72307, 72949). Up to three nearby story crew use full bodies (74791).

**C17. Still furniture is one piece per material for the whole deck, so all of it is sent every frame.** *Read
from code* (review confirmed from the merge code): `mergeMeshes(staticRoot, true)` at 3744; 3265-3320. Each piece
has one boundary round the whole deck, so it is always "in view".

**C18. The crowd is always sent whole, twice.** (review's addition.) *Read from code:* people are grouped in
twelves in order of arrival (72921) and each group is drawn as one piece with one boundary round all its members
(72974-72976). In a spread-out room every group counts as in view. How many people are off screen at the usual
zoom: *not measured.*

**C19. The crowd's bodies use four-joint blending though each part follows one joint.** (review's addition.) *Read
from code:* 72886, 72915. Cost: *unknown.*

**C20. Frosted glass is on every button on the page.** *Read from code:* CSS 15 (HUD panel), 22 (**every
`button`**), 37 (toast), 14992, 15207 (needs strip), 55933, 56269. (review:) only the device's buttons and two
others switch it off, so buttons sitting on opaque panels (the pause card's Resume, the lift list, cards) each
carry a blur nobody can see. Cost on a phone: *guess.*

### 2.3 What each picture costs the processor

**C21. The game's own code per picture is small.** *Measured:* 0.34 to 2.36 thousandths of a second on a desktop
in the upright view, 2.61 worst over all views (perf_check.json, `js`). The team's rule of thumb is that a mid
phone is 4 to 5 times slower (perf_check.py line 14): an estimate.

**C22. But the largest processor cost has never been measured.** (review's correction, and the most important
gap.) The `js` figure is taken with drawing switched off. It leaves out everything the graphics library does on
the processor for each picture: walking about 1,400 scene objects, sorting, 313 to 467 drawing commands, and
sending 67 people's joints. Whether 60 can be held at a big gathering depends on this more than on anything else.
The only lever the lower levels have on it is removing the shadow pass (about 40% of the commands).

**C23. The obvious savings in the game's own code were taken by earlier passes.** *Records:* off-screen people
posed every tenth frame (build 0.27.27; 72308, 72965); still things no longer recomputed (0.27.26); per-frame waste
removed (0.27.30-32); a later look parked the rest as "at most ~0.15-0.2 ms of 2.4" (plans/handover-opt-render.md,
item 7). Crew on other decks are worked out on paper (75378).

**C24. Some per-frame leftovers remain.** *Read from code* (the review found most of these): walls and doors are
rewritten every frame whether or not anything moved (`writeWalls`, 1117-1132; `instChanged`, 1111;
`doorLeavesSync`, 759-764; the cutaway loop, 81150-81178). While a tip card is up, `tipClear` (13936-13968)
measures the page up to three times a frame; `pointFrame` (13848-13854) does the same while a teaching pointer is
up; `ixFrame` writes five or six styles every frame (17830-17855). Small each; a few tenths of a millisecond on a
phone together.

**C25. A few calendar moments do a big job in one frame.** *Measured (desktop, 0.99.5):* midnight 49-114 ms; an
event starting or ending 290-386 ms (plans/perf-0996.md; scripts `hitch.py`, `hitch2.py`). *Read from code:* the
cause is still there (`SHIP_DAYS.clear()`, 11573). (review:) midnight is usually hidden inside the sleep skip; the
event start and end are the ones seen in play.

### 2.4 Growth over a long session

**C26. Nothing has been found that piles up.** *Measured (0.99.5):* 40 ship days, 12 unbroken ship hours and a
late save reloaded were all flat (plans/perf-0996.md). *Measured (0.99.94):* the short standing check is flat: 470
to 472 geometries, 41 textures, 93 MB (perf_check.json). (review's limits:) the deep run is 0.99.5 and every build
to 0.99.97 has come since; it skipped the nights; memory rose 27 to 40.6 MB (explained there as compiled code);
sound was off; and memory held by the graphics chip has never been measured at all.

**C27. So "worse the longer I play" is most likely the phone warming and slowing itself.** An inference, never
confirmed on a phone. (review:) not ruled out: the browser discarding and rebuilding graphics memory, and anything
added since 0.99.5.

### 2.5 Sound

**C28. Sound is left alone.** The owner has decided it stays the same at every level. For the record: the sound's
steady cost is 8 to 13% of a desktop core (DEV_NOTES line 2590); the mess murmur added nothing measurable on top
of the music; and the one remedy that study offered against crackle, a bigger sound buffer, is already on
(`SND_BUF_ON = true`, 78273, used at 80112). I looked for a change that would leave the output exactly the same,
sample for sample, and found none I could prove: nearly every sound uses fresh random numbers each time, so no two
runs match and there is nothing to compare against. **No sound change is proposed at any level.** Lowering the
picture's cost should still help the crackle indirectly, by leaving the processor more room.

### 2.6 What the tests can and cannot prove

**C29. The picture test shows the game runs with frames undrawn; it does not show the result is the same.**
(review's correction.) `cadet_test.py` draws only the last frame of each step (lines 23, 36, 85-87), but both
builds in a comparison skip the same frames. Skipping a draw also skips the library's position update, so anything
that reads positions between draws (a tap's ray) would see old values. Safe where nothing is tapped in the 3D
view.

**C30. The picture test runs at 900 by 760 with one screen dot per layout dot** (cadet_test.py line 56). So it
never exercises a sharper screen, and at that size the device is the side panel, not the bottom sheet. Proofs that
depend on either need extra shots at phone size and at 2 and 3 dots per layout dot.

### 2.7 What switching live involves

**C31. The Shadows button already turns the shadow pass off and on live.** *Read from code:* 75614-75618. It marks
every material to be rebuilt, which is a short stall.

**C32. The camera, the sheet shift and the stars are all tied to the sharpness.** *Read from code:* 71787-71790,
12527, and the star shader's pixel ratio (81206). Changing sharpness live re-makes the picture and shifts the
camera by a fraction of a dot: a small visible hop each time.

**C33. Edge smoothing is chosen once, when the picture is first set up** (433). It cannot be changed without
reloading the page.

---

## 3. High: what can be done without changing one pixel

The owner said that if nothing real is left here, that is fine. The honest position: **two items are certain and
give the phone rests; a handful are small; three could make busy rooms cheaper to draw but are unproven until
measured.** Sound items are gone (decision 6). The frame cap is gone from High (decision 2).

The standard proof is the project's own: `cadet_test.py OLD NEW` reports ALL IDENTICAL. Where that is not enough,
the extra proof is named.

### 3.1 The candidates that survived review, most likely gain first

**H1. A paused game stops drawing.** (Owner: yes, stars and fans may hold still.)
- Gain: large while paused, none otherwise. Pausing becomes a real way to let the phone cool.
- Conditions from the review: only for the pause card, not for every "freeze" (a Lightdisc game also freezes the
  ship and is itself drawn in 3D, 81232). The loop keeps running, because the controller and the sound are read in
  it (81121); only the draw is skipped. Stars, fans, rec-deck water and sim screens are held during the pause, so
  nothing jumps on Resume. A resize, fold or turn while paused draws one picture.
- Honest note: after a pause the star field sits where it was when you paused, so pictures after a pause differ
  from today's by that offset. The owner has accepted this.
- Proof: cadet_test ALL IDENTICAL (it never pauses); a new shot pair showing the picture at Resume equals the
  picture at Pause.
- Risk low. Effort small. Confidence high.

**H2. With the device open on an upright phone, draw only the strip of ship above the sheet.**
- Gain: medium, only while the device is open: up to about two thirds of the per-dot work. Mail, Schedule, Needs
  and Settings live there, so this is real playing time. Triangles and the shadow pass are not reduced.
- Conditions from the review: done by clipping the drawing area, so every dot inside is unchanged. The strip's edge
  comes from the sheet's measured top (not from "66%"), in screen dots, re-read on resize, fold and turn. A full
  picture is drawn on the frame the device closes and on any frame the sheet is not fully up. Confirm the shadow
  pass puts the clipping back as it found it.
- Proof: new shots at 390 by 844 with the device open, at 1, 2 and 3 screen dots per layout dot (C30), old against
  new identical; plus the frame after closing.
- Risk low to medium. Effort small to medium. Confidence medium.

**H3. Do not send crowd members who are off screen.** (From the review.)
- What: group people by where they stand instead of by order of arrival, or skip people outside the view inside a
  group (C18).
- Identical for solid bodies: the same people in view are drawn the same.
- Gain: unknown until measured (M6). In a big room at the usual zoom a good share of the 67 may be off screen, and
  each is sent twice. Possibly the best of the "same picture, less work" items.
- Proof: cadet_test, plus shots in the busiest rooms at the widest zoom and four turns. Regrouping must not happen
  often (it re-sends a group's shapes).
- Risk medium. Effort medium. Confidence low until M6.

**H4. Keep the still furniture's part of the shadow picture; redraw only the movers on top.**
- Identical in principle. Helps only while the camera has stopped moving (C15).
- Gain: unknown, and (review) likely worth more than the second version thought, because most of a busy room's
  triangles are the room (C16) and the shadow pass repeats them.
- Proof: cadet_test including its walking and turning shots; dot-for-dot comparison of the shadow picture itself.
- Risk medium to high. Effort large. Confidence low. **Not to be built without M5 and M13.**

**H5. Spread the calendar's big jobs over several frames** (C25).
- Gain: none for heat. Removes the freezes at an event's start and end.
- Condition from the review: a plan made early is only the same if nothing between then and its due time can change
  it (a job taken, an invitation accepted, a machine failing, an event starting), and if the planner takes nothing
  from the shared random sequence. That has not been checked.
- Proof: every plan made in pieces compared with the plan made in one go, zero differences, over evenings where
  those things happen and across a sleep skip; day_check, events_check and food_check unchanged; cadet_test.
- Risk medium. Effort medium to large (the simulation's owners). Confidence high that the freezes exist.

**H6. Stop rewriting walls and doors on frames where none moved** (C24).
- Identical. Gain: small to medium within the game's own code; a few tenths of a millisecond on a phone.
- Proof: cadet_test (its wall and rotate shots cover this). Risk low. Effort small. Confidence medium.

**H7. Do not draw under the title screen** (C4), and under the opaque shuttle manifest page (58672).
- Gain: small overall, but the phone no longer warms up before play starts.
- Conditions from the review: skip only the draw, keep the loop running so the camera and doors settle unseen. Draw
  again from the moment the title starts to close, and whenever the ship is rebuilt under it. Keep drawing for the
  first few pictures after each deck build, so the one-off stall of preparing the picture stays hidden behind the
  title as it is today.
- Proof: title_check and intro_check shots identical; cadet_test. Risk low. Effort small. Confidence high.

**H8. Take the blur off buttons that sit on opaque panels** (C20).
- Identical: a blur of something that cannot be seen. Not for buttons over the title's moving scan lines.
- Gain: unknown, probably small. Proof: page screenshots of each panel identical. Risk low. Effort small.

**H9. A one-joint path for crowd bodies** (C19).
- Identical in principle (the same sums). Gain unknown (corner work only). Proof: cadet_test with crowds.
- Risk medium. Effort medium. Confidence low.

**H10. Split the deck-wide furniture pieces so off-screen parts are not sent** (C17).
- Identical for solid surfaces. The stand-ins' 10 by 10 tile blocks are a ready-made way to split. Trades fewer
  triangles for more drawing commands, and busy rooms are near the budget already.
- Proof: cadet_test plus shots at the widest zoom and four turns per deck; the fading rooms must keep working.
- Gain unknown (M6). Risk medium. Effort medium. Confidence low.

**H11. Draw the big covered surfaces (floors, far walls) after the furniture.** (From the review.)
- Identical for solid things. Gain: nothing on phones whose chips sort this out themselves (iPhones); possibly
  useful on others. Cannot be judged on the test machines at all. Confidence low; park until a phone can say.

**H12. One frame scheduler for the main loop and the ten side loops.**
- Gain on its own: very small. Its value is as groundwork: it is where the broken `cb !== loop` test is fixed, so
  the frame-rate reader, the Speed card and any frame limit can count frames properly (C6).
- Conditions from the review: keep exactly today's order (side loops first, then the main loop). Do **not** skip a
  loop because its subject is hidden; game logic lives in them. Only their page-measuring parts may be skipped.
- Proof: cadet_test, interactions_check, clothes_check, bubble_check, player_check unchanged.
- Risk low to medium. Effort small to medium. Confidence high.

**H13. Small tidying** (C24): measure the page once instead of every frame while a tip card or pointer is up; the
remaining per-frame leftovers; wall screens not repainted when none is in view (review's condition: keep the
tenth-of-a-second count running and paint the missed picture on the frame a screen comes into view, or it is not
identical). Gain very small. Risk low. Effort small.

### 3.2 Dropped

- **A frame cap on High** (the owner's decision). It lives only in Low, and as the player's own choice (4.5).
- **Reusing the whole shadow picture**: never possible during play (C15).
- **All sound items** (decision 6).

### 3.3 Plainly

H1 and H2 are worth doing and certain. H6, H7, H8, H12 and H13 are safe housekeeping. H3, H4 and H10 are the only
ones that could make ordinary play on High cheaper, and none of them has a number yet. If the measurements say they
are small, the truthful report will be: High got its rests and nothing more, which the owner has said is fine.

---

## 4. The Graphics setting

### 4.1 What the player sees

In Settings, one row: **Graphics: Low / Medium / High**. Under it, two smaller rows: **Frame rate limit** and
**Show frame rate**. High is the default, so nobody's game changes until they choose.

### 4.2 What each level sets

Medium is meant as a true halfway point: each lever that has a middle sits in the middle; each lever that is only
on or off is given to Medium where its loss is hardest to see. Every figure marked * is a proposal to be settled
from pictures (S1, S2) and measurements before building.

| Lever | High (today, unchanged) | Medium | Low |
|---|---|---|---|
| **Sharpness of the 3D ship** (screen dots per layout dot, at most) | 2 | 1.7 * (about 28% fewer dots) | 1.25 * (about 61% fewer dots) |
| Text, buttons, Mail, the device | Full sharpness | Full sharpness | Full sharpness |
| **Edge smoothing** | On | On | On (it cannot change without a reload, C33, and the owner wants live switching) |
| **Shadows: how they look** | Soft, full size, everything casts | The owner's choice from the picture set S1. Proposal *: same soft look, half-size shadow picture | The owner's choice from S1. Proposal *: the room and furniture keep a simpler shadow; people get a soft dark patch under them |
| **Shadows: how often redrawn** | Every picture | Every second picture * | Every second picture * |
| **Surfaces** | Realistic | Realistic | Realistic at first. A plainer recipe only in Stage C, and only if measured to be worth a full look-over |
| **Crew at a distance** (never fewer people) | Lighter body beyond 9 tiles; coarsest only in very big crowds | Lighter body beyond 7 tiles *; coarsest beyond 12 tiles in rooms of more than 40 * | Lighter body beyond 5 tiles *; coarsest beyond 9 tiles in rooms of more than 20 * |
| Story crew close to you (up to three) | Full detail | Full detail | Full detail |
| **Frosted glass** | On | Kept on the HUD panel and the message toast; plain on buttons | Plain everywhere |
| **Frame rate limit (default)** | None | None * (question 2) | 60 on screens that run at about 100 or faster; screens at 60, 75 or 90 are left alone |
| Ambient life (stars, dust, steam, glows) | On | On | On |
| **Sound** | The same | The same | The same |
| **Automatic help under strain** (Stage C) | Never | Never | May lower sharpness to 1.0 while pictures are arriving late, and bring it back when there is room |

On a phone whose screen is already less sharp than a level's figure, that row changes nothing for it.

Target for Low: phones about 2-3 to 5 years old. On those, 60 is the aim in ordinary rooms; at the biggest
gatherings it may dip, which the owner has allowed.

### 4.3 Shadows: the options the owner will see

"Least visual impact" and "most saving" pull in opposite directions, so the choice is made from pictures. Picture
set S1 (Part 6) shows each of these in the same two scenes, side by side:

| Option | What it looks like | What it saves | Switches live? |
|---|---|---|---|
| a. Today's | - | - | - |
| b. Half-size shadow picture | Slightly blockier edges | Little in the test browser (1-6%, C12); unknown on a phone | Yes, at once |
| c. Plain instead of soft | Harder shadow edges | The repeated reads on every lit dot (C14). Possibly large on a phone; unmeasured | Yes, with a short stall (every material is rebuilt) |
| d. Redrawn every second picture | The same in a still picture. Moving shadows update half as often (shown as a short clip) | Half the shadow pass: about a fifth of the drawing commands in a busy room | Yes, at once |
| e. People do not cast | Furniture and room shadowed as today; people have none | The crowd's second drawing | Yes, at once |
| f. Dark patch under each person | As e, with a soft patch grounding each person | As e, for a very small cost | Yes, at once |
| g. Off | No shadows at all | The whole second drawing (about 40% of commands) and all the reads. The only option that also eases the processor (C22) | Yes, with a short stall |

One engineering note on d: on the in-between pictures the sun must hold its position too, or shadows would shimmer
while you walk.

### 4.4 Switching live: what happens when the level flips

The owner's picture of use: "once things start to overheat, you can go in, turn to medium... then switch back to
high if it cools down." So every lever in a level must change during play.

| Lever | Changes live? | What is rebuilt at the flip | What the player sees |
|---|---|---|---|
| Sharpness | Yes | The drawing surface is re-made at the new size (as on a screen resize, 71802) | One tiny hop of the picture (C32) |
| Edge smoothing | **No** | Would need a page reload | So it is the same at every level |
| Shadow picture size | Yes | The shadow picture only | Nothing beyond the new look |
| Soft or plain shadows; shadows on or off | Yes | Every lit material is rebuilt (as the Shadows button does today, C31) | A short stall, about like arriving on a new deck, the first time each kind is used |
| Shadows every second picture | Yes | Nothing | Nothing |
| People casting, or patches | Yes | The patches are made once and reused | Nothing |
| Crew detail distances | Yes | Each crowd group's shapes, once, as people change level (this already happens as you walk) | Nothing |
| Frosted glass | Yes | Nothing (a style switch) | The buttons change at once |
| Frame rate limit | Yes | Nothing | - |
| Plainer surfaces (Stage C) | Yes, but heavy | Every material swapped and rebuilt; in practice the deck is rebuilt | A stall like a lift ride |

Rules that follow:

- **Nothing in any level may need a reload.** That is why edge smoothing stays on everywhere.
- **Back to High must be exactly today's picture.** Every lever returns to its original value, and a check proves
  it: set Low, set High, and the picture test must still report ALL IDENTICAL against a build that never left High.
- **At High, the setting must cost nothing and change nothing**, including the order in which anything is made at
  start-up, so the game's shared random sequence is untouched (the reviewer's caution).
- The automatic step in Low (Stage C) works from real frame times, so it is switched off under the test clock, and
  it steps rarely so the picture does not hop about.

### 4.5 The frame rate limit

A separate row, because the owner wants 30 to remain the player's own choice: **Screen's own rate / 60 / 30.**

- High and Medium default to the screen's own rate. Low defaults to 60.
- The limit goes by the screen (C6): the game measures the screen's rate and draws every picture, every second one
  or every third one, and so on. "60" halves a 120 Hz screen and leaves 60, 75 and 90 Hz screens alone (a 90 Hz
  screen cannot show an even 60). "30" draws every second picture on a 60 Hz screen, every third on 90, every
  fourth on 120.
- The side loops follow the same limit, in the same order as today (H12).
- One honest footnote, from the review: one thing in the game moves by a fixed step per picture, not by time: the
  dust motes (81208-81211). With a limit on, dust on a 120 Hz phone drifts as it does on a 60 Hz phone. Everything
  else goes by the clock. Since the limit never applies on High, High is unaffected.
- The case for keeping 30: it is the only lever that halves the graphics chip's work and the processor's work
  together with no further loss of picture quality, and a steady 30 feels better than a rate that wobbles between
  35 and 55. It is never switched on by the game itself.

### 4.6 The frame-rate reader

**What it shows.** One short line: the pictures drawn per second, averaged over the last second, and the slowest
single picture in that second, for example `58 fps · slowest 24 ms`. Under the Graphics setting it also shows the
screen's own rate and the level, for example `Screen: about 120 Hz · Medium`.

**Where it sits.** On a phone the top-left holds the place, clock and needs; the top-right holds the six round
buttons (two rows, ending about 106 dots down); the right-hand middle holds the "seek" card; the bottom-right holds
the hand buttons; the bottom middle holds messages; tip cards now sit low. The free spot is **the right edge, just
under the six buttons**. The reader goes there: small text on a plain dark chip (no blur), right-aligned, and taps
pass straight through it. Its place is to be confirmed with a screenshot on the smallest phone size and both
TriFold sizes before it is accepted.

**On or off.** A **Show frame rate** switch beside the Graphics setting, off by default, stored on the phone. While
the Graphics page of Settings is open the line under the setting is always live, so the player can try the levels
and watch the number without turning the corner reader on.

**Its own cost.** One count and one comparison per picture. The text is written once a second, into an element of
fixed size so the page does not re-flow. It never measures the page. While paused (H1) it shows `paused`. Under the
automated tests it stays hidden.

**How it knows the screen's rate.** Browsers do not tell a page the screen's rate, so the game times the gaps
between frames. It takes the shortest gap that keeps recurring over a couple of seconds and matches it to the known
rates (60, 72, 75, 90, 120, 144). The best moment is under the title screen, when the game is drawing nothing (H7).
It measures again when the page comes back from the background and when the phone is folded or unfolded, since the
two screens may differ. It is shown as "about", because a phone that is struggling can hide its true rate.

**The Dev Speed card is repaired with it.** The card's frame counting is broken by the same fault as the cap (C6).
Once fixed, and with the screen's rate, the level and the sharpness added to it, **one screenshot of that card from
the owner's phone at each level** answers the questions nothing on the test machines can: does the phone run the
game at 120; what does a picture cost today; how is that split between the game's code, the graphics library's
work on the processor, and the graphics chip. That is a minute of the owner's time, not a heat test.

### 4.7 Where the setting is stored and shown

- **Stored on the phone, not in the save**, under its own key, the way Sound On/Off and Volume are (`S.prefs`,
  80089). So it exists before any save, is the same for all three save slots, and survives a new game.
- **Read at the very start of the page**, where storage is already read for the title (the `ls` helper, 361),
  before the picture is set up (433-440).
- **Shown in two places, one stored value:** the first-run main menu's cut-down Settings (Graphics, Frame rate
  limit, Show frame rate, and Sound), and the device's Settings (13538) once the player has the device.

### 4.8 How the levels are proved not to change the game

1. **High is pixel-identical to the build before:** cadet_test ALL IDENTICAL, and again after a round trip through
   Low and back (4.4).
2. **Medium and Low play the same game:** a new check runs the same ship days at each level and compares a
   fingerprint of the simulation and the shared random sequence. (review:) not poses, which belong to each
   person's own random stream and will differ once crowd detail changes.
3. **A frame limit plays the same game:** the same ship time stepped at 120 with the limit against 60 without it,
   fingerprints equal; and the frame counts on test clocks of 60, 75, 90, 120 and 144.
4. **Medium and Low are looked at:** before-and-after pictures of the busiest scenes for the owner at each stage.
5. **The full round of checks**, as for any change.

---

## 5. The stages

**Stage A: High, pixel-identical.** Nothing visible changes except that a paused game holds still.
- A1 (no measurement needed): H12 the scheduler and the Speed card repair; H1 pause; H7 title; H2 the strip under
  the device; H6 walls and doors; H8 blur on opaque-backed buttons; H13 tidying. Each with its proof from 3.1.
- A2 (each waits on its measurement): H3 off-screen crowd (M6); H10 furniture pieces (M6); H4 still shadows (M5,
  M13); H9 one-joint bodies (M5); H5 calendar freezes (M8). Any that measure small are dropped, and the plan says
  so.
- Owner's decision at the end of A: sign off that High looks and plays as before.

**Stage B: the Graphics setting, the reader, and the first, safest levers.**
- The setting, stored and shown as in 4.7; live switching; the frame rate limit rebuilt to go by the screen; the
  reader and the Show frame rate switch.
- Levers: sharpness; frosted glass; crew detail distances; the shadow option the owner picks from S1, provided it
  is one of the light ones (b, d, e, f).
- Waits on: M1 (baseline), M4 and picture sets S1 and S2 (the owner's choices), M7 (the limit).
- Owner's decisions: the shadow look for Medium and for Low; the sharpness figures, from pictures; whether Medium
  also limits to 60.
- At the end of B the owner can take the one-minute Speed card screenshots (P1), which tell Stage C what is needed.

**Stage C: the deeper levers, after measurement.**
- Plain or no shadows on Low if the lighter options are not enough; the automatic sharpness step on Low; plainer
  surfaces only if M3 and P1 show they are needed and worth a deck-by-deck look-over; H11 if a phone shows it helps.
- Waits on: M3 (the processor's share), P1 (a real phone reading). Without those two, Stage C would be guesswork.
- Owner's decisions: how plain Low may go, from pictures; a phone of the target age to judge it on.

Each stage ends the project's usual way: a playable build, pictures, the test results, and the owner's sign-off
before the next.

---

## 6. What to measure

### 6.1 Rules

One script at a time, never beside a test round. All on the build at the head of `claude/u97` or its successor,
with its sha256 beside every result. Results in `plans/lite-measure.md`. New measuring scripts (not game changes)
in `plans/lite-probes/`.

What the test machines can give: counts that are the same on any machine (commands, triangles, corners, dots
drawn, shares of the shadow pass), and the processor's side. What they cannot give: a phone's graphics times. Do
not trust them for the kind of shadow, surfaces, edge smoothing, glass or draw order.

### 6.2 The list

| # | What | Script | Scenes and settings | Numbers to record | Gates |
|---|---|---|---|---|---|
| M1 | Today's baseline | `perf_check.py NEW.html` | All scenes and views | `calls`, `gl`, `tris`, corner counts, `js`, `crew`; `load`, `long`, `trip` | Everything |
| M2 | Still nothing piling up | `plans/perf-0996-probes/long.py BUILD 40`, `long2.py BUILD 40`, `realtime.py BUILD 12`, `reload.py` | 40 ship days; 12 unbroken ship hours; a late save reloaded | As the 0.99.5 study, plus the graphics library's own memory counts. It cannot see memory held by the chip: say so | Confidence in C26; no stage waits on it |
| M3 | **The processor's cost of drawing** (the biggest gap, C22) | New probe | Sunday dinner, quiz night, the Line supper, the storm party, in their worst views (up to 467 commands); shadows on and off | Time inside the draw call, measured twice: as it is, and with the actual drawing commands stubbed out (the library's pure processor cost). Split into scene walk, shadow pass, picture pass | Stage C; and whether 60 is credible at gatherings |
| M4 | Drawing work per lever | `plans/perf-0996-probes/vis.py`, extended | Sunday dinner, the Captain's address, quiz night; phone, folded, unfolded. Sharpness 1.7, 1.5, 1.25, 1.0; the strip under the device | Drawing work, old and new alternated, at least 15 runs each. Trust only the "fewer dots" rows | Stage B's sharpness figures |
| M5 | What both drawings are made of | New probe (counts only) | The same scenes and an empty room | Commands, triangles and corners **in both passes** by kind: room pieces, stand-ins, crowd, full bodies, doors, other | H4, H9; how much shadows and crew detail can save |
| M6 | How much is sent but off screen | New probe (counts only) | Each deck by the lift and in its busiest room, zoom 1.5 and 0.7 | Per furniture piece **and per crowd group**: sent against in view | H3, H10 |
| M7 | The frame limit | `plans/perf-0996-probes/captest2.py`, extended | Test clocks at 60, 75, 90, 120, 144; limits none, 60, 30; ten seconds | Main-loop frames and each side loop's calls. (On today's build it will report no effect: C6) | Stage B's limit |
| M8 | Calendar freezes today | `plans/perf-0996-probes/hitch.py BUILD 13 7`, `hitch2.py` | Days 13 to 19 | Every frame over 25 ms: when, how long, which function | H5 |
| M10 | The strip under the device | `vis.py` variant | Upright phone, device open, at 1, 2 and 3 dots per layout dot | Drawing work, full against strip | Confirms H2's size (H2's proof does not wait on it) |
| M12 | Page measuring forced inside frames | A browser trace | A tip card up; a teaching pointer up; ordinary play | "Layout" and "style" events per frame | H13 |
| M13 | How often the sun steps | New probe (counts only) | Standing still; walking; turning | Sun steps per second | H4's window |
| M14 | Blurred elements on screen | New probe (counts only) | Ordinary play; each panel open | Elements carrying a blur; how many sit on opaque panels | H8; the glass row in 4.2 |

(M9, the sound's cost, is dropped with the sound items. M11, frosted glass by timing, cannot be measured here.)

### 6.3 Picture sets for the owner

**S1. Shadows, side by side.** Made with `vis.py`, each option switched on by a trial setting in a copy of the
build (the patch option f needs a small trial built into the probe copy).

- Two scenes at phone size (390 by 844 on a 3x screen): **Sunday dinner in the mess** (67 crew) and **the junior
  common room on a quiet evening** (6 crew), each at the usual zoom.
- Seven options, a to g as in 4.3.
- Files: `plans/lite-shadows/dinner-a-today.jpg`, `dinner-b-halfsize.jpg`, `dinner-c-plain.jpg`,
  `dinner-d-everysecond.jpg`, `dinner-e-peoplenone.jpg`, `dinner-f-patches.jpg`, `dinner-g-off.jpg`, and the same
  seven as `quiet-...`. For each, a `...-close.jpg` showing a piece at true size beside today's.
- Option d looks the same in a still, so it also gets a short clip of someone walking past:
  `dinner-d-everysecond.webm` beside `dinner-a-today.webm`.
- One page, `plans/lite-shadows/index.html`, published for the owner: a row per scene, a column per option,
  today's always on the left, each labelled in plain words with what it saves. Tap one to see it full size next to
  today's.

**S2. Sharpness and crew detail.** The same two scenes at sharpness 2, 1.7, 1.5, 1.25 and 1.0, and at the three
crew-detail settings in 4.2, laid out the same way in `plans/lite-levels/`.

### 6.4 The one reading only a phone can give (optional, one minute)

**P1.** After Stage A or B: open the Dev link, the Dev panel, the Speed tab, in the mess at a meal, and take one
screenshot at each Graphics level. No waiting, no heat test. It shows the screen's rate, pictures per second, the
game's code per picture, the graphics library's time, and the level. It decides whether a 60 limit does anything on
the owner's phone and whether 60 at gatherings is realistic. Stage C should not start without it. A team member's
phone attached to a desktop browser could stand in.

**The longer heat test** (a cool phone, 45 minutes, a screenshot every 15) stays available for whenever the owner
wishes. It is the only way to turn "work saved" into "cooler phone".

---

## 7. Questions for the owner

1. **Shadows on Medium and on Low:** to be chosen from picture set S1 when it is ready.
2. **Should Medium limit a fast screen to 60 by default,** or leave the frame rate alone as High does? Left alone,
   Medium is "the same smoothness, cheaper pictures". Limited, it cools a 120 Hz phone much more. The player can
   change it either way.
3. **The sharpness figures** (1.7 for Medium, 1.25 for Low): to be confirmed from picture set S2.
4. **A phone of the target age** (2-3 to 5 years old) to judge Low on in Stage C: is there one to hand?
5. **The reader's corner** (right edge, under the six buttons): acceptable, once shown in a screenshot?

## 8. What I am still unsure about

- **Whether 60 can be held at the big gatherings on a 2-5 year old phone.** The processor's share of drawing has
  never been measured (C22). M3 and P1 settle it.
- **Whether the owner's phone runs the game at 120.** If its browser already holds 60, the limit does nothing
  there and sharpness and shadows carry the whole gain.
- **What soft shadows, realistic surfaces and frosted glass cost on a real graphics chip** (C11, C14, C20). The
  test machines cannot say.
- **Whether H3, H4 and H10 are worth anything.** Each rests on reading alone until M5 and M6.
- **How work saved becomes a cooler phone.** Only a heat test can say.
- **Anything added since build 0.99.5** has only had the short check for things piling up (C26).
- **The proposed figures in 4.2** (tiles, room sizes, 1.7 and 1.25) are starting points for pictures, not results.
