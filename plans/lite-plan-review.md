# Review of plans/lite-plan.md (second version)

Reviewer's notes, 2026-12-12. Read-only: nothing was run (no game, browser, check or probe). Every finding below is
from reading the code and the records, so anything about speed is a reading, not a measurement.

**Which copy I checked against.** The plan says its line numbers are from branch `claude/u97`. I checked against the
head of that branch (57f135d3, build 0.99.97-review, 81,240 lines). The `starship-cadet.html` in this worktree is a
different, 48-line shorter copy (bf425326), so its numbers differ after line 15,170. Against the u97 head, most of
the plan's numbers after about line 72,000 are one line early (for example the draw call is at 81232, not 81231).
One number (N3's "line 80979") is from the worktree copy, not u97 (there it is 81027). None of this changes a
finding. Line numbers in this review are u97 head.

---

## Summary

**Verdict.** The analysis is mostly sound and honest about what is guessed. Of 30 claims, 21 are confirmed, 6 are
confirmed with a correction, 3 are wrong in a way that matters (C6, C13, and the count and one detail in C7). The
main conclusion (the heat is the drawing, not the game's own thinking, and nothing piles up) stands on the evidence
there is. But three things the recommendations rest on need fixing before planning.

**The three most important corrections**

1. **The frame cap does not work in today's build (C6, N1, L1, M7).** The cap only catches a frame request whose
   callback is `loop` (`cb !== loop`, line 73823). Since 2026-11-15 the loop guard is switched on
   (`LOOP_GUARD_ON = true`, line 462), so the game asks for its frames with `loopGuard`, never `loop` (lines 81100,
   81234, 81236). The cap's test never matches, so `#pfcap` does nothing. The "600 of 1,200" measurement is from
   0.99.5, before the guard. The same pattern breaks the Dev panel's Speed card (line 76849), which the optional
   phone test in 6.3 relies on for "Frames a second". And the cap's rule (a frame once 13.7 ms have passed) would
   take a 90 Hz screen to 45 and a 75 Hz screen to 37.5, which breaks the owner's "60, not 30" rule on those
   screens. "Built, small effort" is not true as written.
2. **Where the triangles and the shadow work are (C13, C15).** The "shadow pass about 30-60 draws" figure is the
   forecast from the old plan (perf-p4-plan.md line 33), not a result. Today's record gives the shadow pass 53 to
   142 draws (72 to 78 even in the empty arrival rooms). And the busy rooms' triangles are mostly the room, not the
   crowd: the same mess hall is 432 thousand with 27 crew and 584 thousand with 67. That is about 3.8 thousand per
   added person, so at Sunday dinner the crowd is roughly 45% and the room roughly 55%. This makes simpler distant
   crew (L4) worth less than the plan implies, and makes shadows (L3) and the still part of the shadow pass (N7)
   worth more.
3. **"The game's code is small" leaves out the largest unknown (C18, 4.1).** The `js` figure is measured with
   drawing switched off, so it excludes everything the graphics library does on the processor for each picture:
   walking about 1,400 scene objects, sorting, up to 467 drawing commands (the plan quotes 313, the portrait figure;
   the wide view reaches 467), and sending 67 people's joints. That has never been measured. Whether 60 can be held
   at a big gathering depends on it more than on anything else, and nothing in Light mode except removing the
   shadow pass reduces it.

**The three most promising additions**

1. **Shadows cost on every pixel of the picture too, not only in the second drawing.** With soft shadows, every lit
   dot of every surface reads the shadow picture many times. The plan counts only the shadow pass. Turning shadows
   off or to the plainest kind in Light mode saves both. The software test browser is a poor judge of this, so the
   earlier "plain instead of soft saved 0-2%" should not be trusted for phones. I would rank L3 as the most
   valuable Light option after sharpness.
2. **The crowd is never skipped when off screen, and is posed the expensive way.** People are put into groups of
   twelve in order of arrival (line 72921), each group drawn as one piece with one ball round all its members
   (72974-72976), so in a spread-out room every group is "in view" and all 67 people are sent, twice. Grouping by
   place, or skipping people outside the view inside a group, is a normal-mode candidate that should be
   pixel-identical. The crowd also uses the library's four-joint blending for bodies made of rigid parts.
3. **Get the phone reading without a heat test.** Repair the Speed card, add the screen's refresh rate to it, and
   one screenshot from the owner's phone (one minute, no heat test) settles whether it runs at 120, what a frame
   costs today, and how the processor and the graphics chip share it. That reading decides N1, L1 and whether 60 is
   credible. Nothing the test machines can do stands in for it.

**Claims marked WRONG:** C6 (the cap is built but dead in this build), C13 (the 30-60 figure is a forecast; the
record says otherwise). **Partly wrong:** C7 (ten always-on side loops, not nine; `guideTick` never stops; two
conditional loops and the dev loop are missed), C15 (the coarsest crowd level also applies at an event gathering of
more than 40; and the triangle story, above), C8 (one item), C11 (not every surface), C20 (`tipClear` does much more
than two lookups).

---

## 1. The claims, one by one

| # | Verdict | Notes (line numbers are u97 head) |
|---|---|---|
| C1 | CONFIRMED | `renderer.render` at 81232, next frame asked at 81234 (through `loopGuard`, 81095-81102, which also asks after an error, 81100). No branch skips the draw. A hidden tab gets no frames from the browser, which is the only rest |
| C2 | CONFIRMED | Comment at 81119. Pause card 14473: `inset:0`, `rgba(6,14,18,.55)`, see-through |
| C3 | CONFIRMED, and there is more | Stars 81200-81207 and spinning parts 81213 use `dt` outside `if (run)`. Also moving under pause: rec-deck water and sim screens (their shader clock is `performance.now()`, lines 8903, 9513), and the settling of camera, wall cutaway, doors and night light for the first second (81138-81193, all outside `if (run)`). Wall screens are repainted and re-sent ten times a second under pause with the same picture (81218; `t` is held still) |
| C4 | CONFIRMED | `#title` line 246, opaque `--bezel:#1b1f24` (line 83), z-index 70. `titleHold` in `freezeSync` (9814). Note: for a new game the ship is set up under the title (81018-81030), and the title closes with a 0.3 s switch-off during which the ship shows |
| C5 | CONFIRMED | Lines 86-87; no slide animation on the sheet. Side panel only when `innerWidth > innerHeight * 1.15 && innerWidth >= 720` (12717), so the unfolded TriFold held upright (792 by 1080) also gets the bottom sheet. The sheet is 66vh, which on a phone is not always 66% of the visible height (the address bar), so its top edge must be read from the element, not worked out |
| C6 | **WRONG for this build** | The code is there (73817-73824) and the 0.99.5 measurement is in the record (perf-0996.md line 219). But `cb !== loop` never matches now: the main loop's callback is `loopGuard` (`LOOP_GUARD_ON = true`, line 462, switched on in acb7db8f, 2026-11-15). The cap is dead. Same fault at 76849 (the Dev Speed card's per-frame rows). CANNOT fully prove without running, but the reading is unambiguous |
| C7 | PARTLY WRONG | My count with Grep (33 call sites). **Always on, ten:** `deviceFrameStep` 12520 (device button pulse, camera shift for the sheet), `pointWatchStep` 13919 (teaching-pointer watchers; `POINT_ON = true`), `tipClear` 13936 (keeps a tip card clear of the arrow, buttons and toast), `putFrame` 17405 (the set-down crate: night tidy, its look, the Put down button), `ixFrame` 17821 (chore stops finishing, side gains, the goal arrow, doors on the arrow's way), `guideTick` 18260 (started at load, 18384, and **never stops**: once-a-minute training and shift words, the pop-up queue), `recFrame` 18669 (rec deck chains, needs gains, cup results), `trkFrame` 18700 (does work every 400 ms), `clothesFrame` 59448 (washing, hamper, beats), `roofFrame` 64094 (lift roof ride). **Conditional, missed by the plan:** `pointFrame` 13855 (while a teaching pointer is queued; it measures page elements each frame), `clockUndoFrame` 16476 (while a time-clock Undo is open). **Dev mode only:** `dvFrame` 77050. **One-shots:** title wait 81027-81030, 81074; Tiles scroll 60453, 60464. **Timers:** a 250 ms interval at 59612, another at 75871. The claim that several carry game logic is right, and stronger than stated: nearly all do. All ten run before the main loop in each frame (they were asked for first and re-ask on their first line) |
| C8 | CONFIRMED, one item overstated | All the listed movers are there (72176-72179 sway; 81200-81218). "The night light eases all day" is wrong: `nightT` settles and only moves at dusk and dawn. Does not change the conclusion; water, sim screens and the device's CRT effects add to it |
| C9 | CONFIRMED | 81118 and `tickShip` 9833 |
| C10 | CONFIRMED | Lines 433-434. Figures match perf-0996.md (22/26/33; unfolded 28/41/35). Software graphics |
| C11 | CONFIRMED, wording too strong | `std()` 682, `CROWD_MAT` 72915, sky and sun 9661-9662, `LAMP_SLOTS = 2` 1080, ACES 437. Not every surface: screens, posters, labels, signs and glow marks are the plain unlit kind (about 40 sites from 1033 on). The bulk of the pixels is the costly kind |
| C12 | CONFIRMED | 439-440, 9665. perf_check.json: 171 and 313 at Sunday dinner portrait; record dated 2026-12-11. 1024 map: -5/-6/-1; plain: 0-2%. Note the worst `gl` in the record is 467 (storm party, wide view), above the 450 budget if shadows counted |
| C13 | **WRONG source and number** | The quoted sentence is in perf-p4-plan.md line 33 and is the forecast. handover-performance.md line 76 gives the result as total draws (478 to 312 at Sunday dinner). Today (perf_check.json, `gl` minus `calls`): shadow pass 53 to 142 draws; 142 at Sunday dinner; 72 and 78 in the arrival rooms with no crew. The mechanism (stand-ins shown only to the shadow pass, 3241-3245) is confirmed |
| C14 | CONFIRMED by reading | Sway applies to everyone standing or sitting (72176); the player is always in the shadow square; `placeSun` 9672-9683. While walking the sun steps constantly because the camera target eases after you (81141) |
| C15 | PARTLY WRONG | Figures match (584, 39, 60; DEV_NOTES 1849-1858). Thresholds at 72303-72308. Missed: the coarsest level also applies at an event gathering with more than 40 on the deck, from 12 tiles (`CROWD_GATHER`, 72307, used at 72949). Sunday dinner (67 people, no gathering flag) never uses it, as the plan implies. `FULL_MAX = 3` at 74791. The implied reading that the crowd is the triangle count is not supported: see correction 2 |
| C16 | CONFIRMED from the code itself | `mergeMeshes(staticRoot, true)` at 3744; one piece per material for the whole deck (3265-3320), each with one bounding ball, so it is always "in view". The merged pieces are also unindexed (three corners stored per triangle) |
| C17 | CONFIRMED, list incomplete | Also `#qAsk` (14992). More important: line 22 puts the blur on **every `button` on the page**; only `.device button`, `#seek` and one small fold button turn it off (142, 200, 15218). So buttons on opaque panels (the title menu, the pause card's Resume, the lift list, cards) each carry a blur nobody can see |
| C18 | CONFIRMED as stated; incomplete as used | 0.34 to 2.36 in portrait; 2.61 worst over all views. perf_check.py line 14. The figure excludes all processor work inside `renderer.render` (see correction 3) |
| C19 | CONFIRMED | 72308, 72965; handover-performance.md lines 77-78; handover-opt-render.md row 7; 75378 |
| C20 | CONFIRMED, incomplete | See section 3 for more. `tipClear` (13936-13968) looks up three elements and two class names every frame, and while a tip card is up it measures the page up to three times a frame and runs a selector search (13957) |
| C21 | CONFIRMED | Figures match the record. `SHIP_DAYS.clear()` at 11573 (and about twenty other places at start-up). Note the midnight job is hidden inside the sleep skip for a player who is asleep; the event start and end stalls are the ones seen in play |
| C22 | CONFIRMED, with limits on its age and scope | Record matches. Limits: (a) the deep run is 0.99.5; every build from 0.99.6 to 0.99.97 has come since. (b) "40 ship days" skipped the nights and played one hour on two decks a day. (c) Memory "flat" is generous: the heap went 27 to 40.6 MB, explained there as compiled code. (d) Sound was off; the sound run was 20 minutes. (e) Nothing was ever measured on a graphics chip, so memory held by the chip is not covered. The short check on 0.99.94 (470 to 472, 41, 93 MB) matches |
| C23 | CANNOT TELL FROM READING | A fair inference. Not ruled out by the records: the sound thread running short on a hot phone (which the plan lists), the browser discarding and rebuilding graphics memory, and anything added since 0.99.5 |
| C24 | CONFIRMED | Record matches; `tone` 78329, `noise` 78339 |
| C25 | CONFIRMED | DEV_NOTES 2590 |
| C26 | CONFIRMED, two details missed | The figures are running totals: hum 8%, with music 13%, with the mess at the rush 13%. So the mess murmur added nothing measurable. And the note's remedy, the bigger sound buffer, is **already on** in this build (`SND_BUF_ON = true`, 78273, used at 80112), so that lever is spent |
| C27 | CONFIRMED | `VOICES` 78847, `voicesAt` 78868, twelve chains started at 78924 |
| C28 | CONFIRMED | 78293-78297, 78308 |
| C29 | CONFIRMED, inference weaker than stated | cadet_test.py lines 23, 36, 85-87. Both builds in a comparison skip the same frames, so the test has never compared "drawn every frame" with "skipped". It shows the game runs with frames undrawn, not that the result is the same. Skipping the draw also skips the library's position update for the scene and the joint textures; anything that reads those between draws (a tap's ray, for instance) would see old values. Safe for the title and pause, where nothing is tapped in the 3D view |
| C30 | CONFIRMED | 900 by 760 at a pixel ratio of 1 (line 56). So the test never exercises a pixel ratio above 1, and at that size the device is the side panel, not the sheet |

---

## 2. The normal-mode candidates: are they really pixel-identical?

**N1, hold 120 Hz screens to 60. Mislabelled in three ways.**
- As built it does nothing (C6). It must be rebuilt, not "widened".
- The rule must be about the screen, not a fixed gap: halve only when the screen runs at about 100 or more
  (120 to 60, 144 to 72), and leave 60, 75 and 90 alone. A time gate on a 90 Hz screen gives 45, or uneven steps.
  This needs the screen's rate measured at start (the median gap of the first frames).
- It is not strictly "every picture the same": one thing counts frames, not time. Dust moves a fixed step per frame
  (81208-81211), so on a 120 Hz phone today it drifts twice as far as on a 60 Hz phone, and with the cap it would
  drift as on a 60 Hz phone. Tiny, but it is a visible change on that phone. Everything else I read uses the time
  step. Off-screen crew are posed every tenth frame, which is invisible.
- The proposed proof is empty: cadet_test steps at 30 a second, so the cap never acts, as the plan says. That
  proves only that the switch is harmless when it does nothing. The real proof is a state fingerprint over the
  same ship time stepped at 120 with and without the cap against a run stepped at 60, plus M7.
- iPhones already hold web pages to 60, so N1 gives nothing there. Whether the owner's phone runs the game at 120
  is still unknown and decides the whole item.

**N2, draw only the strip above the device. Identical if done by clipping; the proof needs widening.**
- Clipping the drawing area leaves every dot inside it the same. The shadow pass switches clipping off and the
  library puts it back afterwards (r128), so that should be safe; check it.
- Hazards: the strip's edge must come from the sheet's measured top (66vh is not 66% of the visible height on a
  phone with an address bar), in device pixels, re-read on resize, fold and rotation; a full picture must be drawn
  on the frame the device closes and on any frame the sheet is not fully up.
- Proof: the plan's new shots at 390 by 844 are needed, and also at pixel ratios 2 and 3, because cadet_test only
  ever runs at 1 (C30) and the clip is in device pixels.
- The saving is per-dot work only. A stronger variant narrows the camera to the strip so hidden things are not
  sent at all; that changes the arithmetic of every position and I would not promise it pixel-identical.

**N3, no drawing under the title. Identical, with three conditions the plan does not state.**
- Skip only the draw call. The loop must keep running: under the title the camera, doors, cutaway and night light
  settle (81138-81193); if the loop stopped, the player would watch them settle after the title lifts.
- Draw again from the moment the title starts to close (0.3 s switch-off), and whenever the ship is rebuilt under
  it (new game), not only "the first picture".
- The first pictures compile the shaders and send the textures. Today that stall hides behind the title. Keep
  drawing until the scene has been drawn a few times after each deck build, or the stall moves to the moment the
  title lifts.
- The same idea applies to the other opaque full-screen pages the plan missed: the shuttle manifest (58672, fully
  opaque) and the closing pages (55563, 80708, 94-95% opaque, so not identical there).

**N4, no drawing while paused. Correctly flagged as not identical; narrower than written.**
- It must apply to the pause card only, not to `freezeSync` in general: a Lightdisc game also "freezes" the ship
  and is itself drawn in 3D (`PAUSE.disc`, `DISC.cam`, 81232).
- The loop must keep running: the controller is read in it (81121, needed to press Resume), and the sound.
- If only the draw is skipped, the stars and fans keep advancing unseen and jump on Resume. To avoid the jump they
  must be held during the pause, and then every picture after a pause differs from today's by the star offset.
  Either is fine, but it is a choice, and the "first frame after Resume is identical" proof only fits the first.
- Resize, fold or rotate while paused must draw one picture.

**N5, spread the calendar's big jobs. Pixels identical; the simulation claim needs the hard proof.**
- "The plans are worked out from fixed inputs" is the earlier study's sentence, not something this plan checked.
  The planner's cache is thrown away precisely because inputs change (11573). A plan made early is only the same
  if nothing the player or the ship does between then and its due time can change it (a job taken, an invitation
  accepted, a machine failing, an event starting), and if the planner draws nothing from the shared random
  sequence. The proof must include evenings where those things happen and a sleep skip across the window.
- The proposed proof (plan in pieces compared with plan in one go, zero differences, plus day, events and food
  checks) is the right one.

**N6.** Agreed, nothing to reuse.

**N7, keep the still part of the shadow picture.** Identical in principle. Agreed it is hard and must wait for M5.
But the reason given for "possibly small" is wrong (C13): the still part is not 30-60 cheap draws. Most of a busy
room's triangles are the room, and the stand-ins repeat them in the shadow pass. It may be worth more than the plan
thinks. It only helps while the camera target has stopped moving.

**N8, split the furniture pieces.** Should be identical for solid surfaces (same triangles, and solid drawing does
not depend on order). The shadow pass is unaffected (stand-ins are already split into 10 by 10 tile blocks, which is
a ready-made way to split the picture pieces too). Proof: cadet_test is necessary but not enough, since a wrong
bounding box only shows at some zoom or turn; add shots at the widest zoom and four turns per deck. The fading rooms
rewrite their pieces' draw ranges each time (3246-3255) and must keep working.

**N9, stop unheard murmur voices.** Not pixel work; the sound is random anyway. The record already bounds the gain:
the whole mess scene added nothing measurable at the rush (C26). Expect nothing; do it only if M9 shows otherwise.

**N10.** Agreed, not worth doing alone.

**N11, one scheduler. Identical only under conditions.**
- Order: today every side loop runs before the main loop in each frame. Game results depend on that (a chore stop
  finishing in `ixFrame`, needs gains in `recFrame`, the crate tidy in `putFrame`). The scheduler must keep exactly
  that order, including where the conditional loops land.
- "Skip each while its subject is hidden" is unsafe as a general rule, because these loops are where game logic
  lives. Only the page-measuring parts can be skipped.
- The scheduler is also the right place to fix the `cb !== loop` fault for the cap and the Speed card.

**N12, small leftovers and wall screens.** The leftovers are identical. Skipping the wall-screen repaint is not
automatically identical: when a screen comes back into view it would show an old trace until the next tenth of a
second. To be identical, keep the tenth-of-a-second count running and paint the missed picture, with the time of
the missed tick, on the frame a screen comes into view.

---

## 3. What the analysis missed

Sizes are judgements from reading. "Identical" means I expect cadet_test to stay ALL IDENTICAL.

**A. Shadows are read on every lit dot of the picture.** `PCFSoftShadowMap` (440) makes each dot of every lit
surface read the shadow picture many times. The plan's shadow costs count only the second drawing. Size: possibly
large on a phone; unknown; the software browser's "0-2%" for plain shadows says little about a phone. Not
identical: Light mode only. Changing the shadow kind rebuilds every shader, so it stalls for a moment when switched.

**B. The crowd is always sent whole.** Groups of twelve by arrival order (72921), one ball per group (72974-72976),
so off-screen people are drawn in both passes. Fix: group by place, or cull per person. Identical for solid bodies.
Size: unknown until M6 counts the crowd too; in a big room at the usual zoom a good share of people are off screen.
Regrouping re-sends a group's shapes, so it must not happen often.

**C. Four-joint blending for rigid bodies.** The crowd uses the library's standard skinning (72886, 72915): four
joint lookups per corner, in both passes. If every corner belongs to one joint, a one-joint path gives the same
sums. Identical in principle; prove with cadet_test. Size: unknown, corner work only.

**D. Processor work inside the draw call, never measured.** See correction 3. Not a fix, a gap: M3 must split it
(scene walk, sort, shadow pass, picture pass).

**E. Blur on every button.** Line 22. Removing the blur from buttons whose own background is opaque (the pause
card's Resume, for example) is identical. Buttons over the title's moving scan lines are not safely identical.
Size: unknown; each blurred element makes the phone re-blur the live picture behind it every frame.

**F. Page measuring every frame while a tip card is up.** `tipClear` 13941, 13956-13964 (`getBoundingClientRect`
up to three times, `offsetHeight`, a selector search, an array made), and `pointFrame` while a teaching pointer is
up (13848-13854: two measurements and `elementFromPoint`). `ixFrame` writes five or six styles every frame and
builds a text key and, with a goal on another deck or with a label, a new pattern object (17830, 17838, 17846-17855).
`putFrame` does three element lookups a frame (17419-17425). Identical to tidy (measure once, re-measure on
change). Size: small, but it is forced page layout inside a frame, on the first days of a new game when tips are
common.

**G. Walls and doors rewritten every frame.** `writeWalls` (1117-1132) recomputes every wall, header, post, sill
and pane placement each frame, makes a function, two callbacks and an array, then compares each whole array with a
copy (`instChanged`, 1111). `doorLeavesSync` (759-764) forces every door's positions to be recomputed each frame.
The cutaway loop above them (81150-81178) runs `edges.some(...)` for every wall run and makes one function per void
block per frame. Skipping all of it on frames where no cut value and no door moved is identical. Size: small to
medium among the game's own code; a few tenths of a millisecond on a phone.

**H. Wall screens re-sent ten times a second even when paused, under the title, or on a deck with none in view**
(81218). See N12.

**I. Solid surfaces are drawn in material order, not front to back.** Merging by material means a floor may be
fully lit and then covered by furniture. Giving the big covered surfaces (floors, far walls) a later draw order is
identical for solid things. Size: unknown; nothing on chips that sort this out themselves (iPhones), possibly
useful on others. Cannot be judged in the software browser.

**J. Not found.** I found no ray cast per frame, no `traverse` per frame, no material rebuilt every frame (the
fading rooms set `needsUpdate` only when a room starts or ends its fade, line 81169), and no shadow
setting forcing extra redraws. The simulation's ticks are gated to the ship minute (55850, 62207) or measured small.
I did not read every function the loop calls.

**K. Other notes.**
- The Shadows button's switch (75615) already turns the shadow pass off live; Light mode can reuse it.
- The camera snaps to device pixels (71787-71790), the sheet shift does too (12527) and the star shader uses the
  pixel ratio. A live change of sharpness (L2, L6) reallocates the picture and shifts the camera by a fraction of a
  dot: a small visible hop each time it steps. L6 must step rarely.
- L6 works from real frame times, so it must be off under the test clock or it will make checks flaky.
- The fingerprint check in 4.6 should cover simulation state and the shared random sequence only. Poses belong to
  each person's own random stream and will differ once crowd detail or posing changes.

---

## 4. The measurement list

| # | Does it decide something? | Comments |
|---|---|---|
| M1 | Yes | Fine. Record vertex counts as well as triangles |
| M2 | Yes (C22) | Add the graphics library's own memory counts. Say plainly that it cannot see chip memory |
| M3 | Yes, the most important one | As written it can mislead: in software graphics the draw call's time on the main thread can include waiting on the software renderer. Measure it also with the actual draw commands stubbed out, which gives the library's pure processor cost, independent of the machine's graphics. Split it: scene walk, shadow pass, picture pass. Use the worst view (467 commands), not only portrait |
| M4 | Partly | Trust it for anything that is "fewer dots" (sharpness, the strip). Do not trust it for shadows kind, surfaces, edge smoothing or anything about reads per dot: software graphics prices these very differently from a phone (the earlier study says so for edge smoothing). Add variants: plain and plainest shadow kinds, shadows off, crowd casting no shadows. Median of 7 is thin on a shared machine; alternate old and new |
| M5 | Yes | Counts are the same on any machine: good. Add triangles and corners per kind in **both** passes, so the crowd's and the room's shares are known (correction 2) |
| M6 | Yes | Include crowd groups, not only furniture (finding B) |
| M7 | Yes | Today it would report 1,200 of 1,200 (C6). Add 75, 90 and 144 Hz clocks |
| M8 | Yes | Fine |
| M9 | Yes | Sound cost is independent of graphics: good. The record already suggests the murmur is below what it can resolve |
| M10 | Yes | Software graphics is dot-bound, so it will show a saving; a phone's may differ. Also run at pixel ratio 2 and 3 |
| M11 | No measurement | Agreed it cannot be measured here |

**Missing.**
- The screen's refresh rate and today's frame time on the owner's phone. Everything about N1, L1 and "is 60
  credible" waits on it. It is one screenshot of a repaired Speed card, not a heat test.
- Forced page layout per frame (finding F): a browser trace counts "layout" and "style" events per frame on any
  machine.
- How often the sun steps while standing still (decides N7's window).
- A count of blurred elements on screen in ordinary play (finding E).

**What can stand in for a phone.** Nothing on the test machines can give a phone's graphics times. What can be
had: (1) counts that are the same everywhere (commands, triangles, corners, shadow-pass shares, dots drawn);
(2) the processor side, by stubbing the draw commands and applying the team's 4-5 times rule, itself an estimate;
(3) the game measuring itself on the real phone: the Speed card repaired, with refresh rate, frame-time spread and
time inside the draw call, read from one screenshot per setting using the existing preview words; (4) any team
member's phone attached to a desktop browser's inspector; (5) a hosted real-device service, only with the owner's
agreement since it means sending the build outside.

---

## 5. Is 60 credible, and which Light options matter most

**On the evidence, 60 is a reasonable aim and an unproven result.**

- In ordinary rooms on a recent flagship: plausible. Game code is well under a millisecond on a desktop, and
  commands and triangles are moderate.
- At the big gatherings on a mid-range phone: not shown, and I doubt it. Game code alone is estimated at up to 12
  of the 16.7 ms (C18), and the library's own processor work for 313 to 467 commands and 67 posed people comes on
  top and is unmeasured. The owner's rules rightly forbid touching the crew, so Light mode's only lever on the
  processor is the shadow pass (about 40% of the commands). Expect dips there; the owner has said dips are allowed.
- The deeper question is holding the rate once the phone is hot, when it gives perhaps half to two thirds of its
  cold speed. Lowering the steady load is the right approach, but no reading says how far it must drop.
- So: keep 60 as the target, do not promise it, and make M3 and one phone reading the first things done.

**Which options are likely to matter most, in order.**

1. **L2, softer picture.** The only option with a measured, machine-independent basis (44% fewer dots).
2. **L3, shadows, at the strong step (off, or soft patches).** Undervalued in the plan. It removes the second
   drawing (about 40% of commands, the room's and crowd's triangles a second time) and the shadow reads on every
   lit dot (finding A). It is the only option that helps the processor and the chip together.
3. **L1, stop at 60.** Large if, and only if, the phone runs the game above 100. Needs rebuilding (C6) and a
   screen-aware rule.
4. **L6, automatic sharpness.** The governor that makes "hold 60" mean something. Needs care (finding K).
5. **L5, plain buttons.** Cheap to do, gain unknown; worth including on that basis.
6. **L4, simpler distant crew.** Worth less than stated: the crowd is under half the triangles at Sunday dinner, so
   halving its detail saves perhaps a fifth of the triangles there.
7. **L7, plainer surfaces.** Large effort and a full look-over for an unknown gain. Last, as the plan has it.
8. **L8, L9, L10.** Small. The sound's main defence against crackle is already on (C26).

**One caution on 4.6.** "Switch off: pixel-identical" also needs the switch read at start-up to cost nothing and
change nothing when off, including the order in which anything is created, since shared kit made at load must not
shift the random sequence.
