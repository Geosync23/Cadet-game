# Handover: TR1, the trailer maker (2026-12-01, for lead 52)

**Role:** make the 60-second trailer "One day aboard the Wren" (plans/trailer-plan.md on claude/lead-52). The game is never changed.
**Branch:** `claude/trailer` (from claude/staging-fable-review cf5706ff). **Build filmed:** 0.99.92-review, starship-cadet.html sha256 d6b9ce81...a1c0.

## Where things stand
- **Cut 2 is delivered:** `plans/trailer/starship-cadet-trailer.mp4` (1920 x 1080, 30 fps, 1800 frames, H.264 + AAC, about 24 MB), `plans/trailer/contact-sheet.jpg`. Cut 1 is kept as `starship-cadet-trailer-cut1.mp4`.
- Cut 2 answers the user's three notes on cut 1: a tighter opening with a new shot (the mess on the arrival evening, behind Zeke), sound that never drops out, and the song re-ordered so it is under way at once.
- Waiting for the user's word on cut 2. The storyboard (landscape, approved) is `plans/trailer/storyboard.html`; the first upright one is in `plans/trailer/upright/`.

## The decisions that stand (the user, through lead 52)
Landscape. The Sunday swap meet as the fourth tradition. Lights out in Bunk 1. The cadet is Robin. The game's own title song only; cuts on its bar lines; about -16 LUFS, peaks under -1 dB. Only the game's place-and-time card stays on screen (plus its own bubbles, name tags and story cards), and only on Day 1 shots.

## How to make it again (all in tools/trailer/, README in plans/trailer/)
1. Once: `mkdir -p /tmp/cadet-work/three && cd /tmp/cadet-work/three && npm pack three@0.128.0 && tar xzf three-0.128.0.tgz`
2. Shots: `node tools/trailer/film.js arrive|work|evening|thu|sun|tour` (run them side by side; about 2 to 4 s a frame when several run). Frames land in /tmp/cadet-work/film/<shot>/. `TR_ONLY=lathe,repair node tools/trailer/film.js work` re-films only those shots.
3. `node tools/trailer/title.js` (the terminal stills), `node tools/trailer/words.js` (the lines and the closing card).
4. The song: `TR_NOLOOP=1 TR_BARS=2,3,6,7,8,9,10,11,6,8,9,10,11,12,13,14,15 node tools/trailer/song.js /tmp/cadet-work/song/title-arr.wav 63 0`
5. `TR_TOUR_SKIP=10 bash tools/trailer/cut.sh` (the cut list is in its header; default crf 24).
/tmp/cadet-work does not survive a new container: everything there is re-made by the steps above (about 40 minutes).

## Cut 2's cut list (seconds)
0.0 terminal awake, slow push-in | 1.0 shuttle bay, Zeke mid-stride | 2.83 the mess on the arrival evening behind Zeke | 5.47 Bunk 1 dawn (4x) | 9.1 walk into the mess | 12.73 briefing | 15.77 clock in | 18.2 job board | 20.0 lathe | 23.63 repair | 27.27 dinner | 30.9 gift | 34.53 call home | 38.17 Last Light | 41.83 quiz | 43.63 swap meet | 45.47 the Line | 49.1 common room | 52.0 lights out (4x) | 56.37 title card.
Words (frames): b1 40-158, b2 172-374, b3 606-810, b4 826-1137 (top, right of the place card), b5 1153-1360 (top), b6 1481-1683.
Song: 17 of its own bars, bar lines at 1.8 s + 3.636 s each. Order (the song's bars 1 to 16): 3 4 7 8 | 9 10 11 12 (melody, 12.7 to 27.3 s) | 7 | 9 10 11 12 (melody again, 30.9 to 45.5 s) | 13 14 15 16 (the close, ending at 60.0 s).

## Gotchas
- **Dev mode leaves marks:** a gold edge on the place card, plus `#devPoint` ("Tap your device") and `#actBar` ("Eating · 12 min") poking out from behind it. lib.js's CLEAN hides them; check the card's corner at full size after any new shot. The storyboard stills still show the gold edge.
- **Sound:** make the sound track on its own and join it to the finished picture (cut.sh does). A single ffmpeg graph doing picture and sound together lost the sound after 20 s. The song's own code fades each play-through out over its last 4 s and its quiet bars have near-silent rests that AAC rounds to true silence: song.js with TR_BARS re-sets the level and gives a 2.5 s ending. Always run `silencedetect=noise=-45dB:d=0.15` on the final file.
- **Words:** laid onto the frames by bake_words.py (exact). ffmpeg overlays with fades came out 2.4 s late.
- **Filming:** page fades are off (bubbles and cards pop in). `TRL.near(id)` works only on that person's deck. Needs are topped up (`g.full()`) so no hunger warnings. The first-week story stays on when the arrival evening is skipped with `skipTo`. The arrival tour needs the lift taken for Zeke (film.js `tour`).
- A stage server that evals code over HTTP was refused by the permission system: drive the game from plain node scripts.

## Loose ends, if the user asks
Soft fades on bubbles and cards; the Line shot is busy (two game cards); the lathe is half hidden; dawn and lights-out are gentle even at 4x; the terminal's boot lines do not type on; sharper picture (crf 21) is about 32 MB.
