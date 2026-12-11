# Handover: TR2, the trailer maker after TR1 (2026-12-11, for lead 52)

**Role:** the 60-second trailer "One day aboard the Wren" (plan: plans/trailer-plan.md on claude/lead-52). The game is never changed.
**Branch:** `claude/trailer`. **Build filmed:** claude/staging-fable-review c4999dae, starship-cadet.html sha256 d6b9ce81...a1c0.
Read `plans/handover-tr1.md` first (decisions that stand, gotchas), then `plans/trailer/README.md`.

## Where things stand
**Cut 3 final is `plans/trailer/starship-cadet-trailer.mp4` at commit 58920c0f, waiting for the user's verdict.** 1920 x 1080, 30 fps, 1800 frames = 60.000 s, H.264 yuv420p with faststart, AAC stereo, 23.7 MB.

## Which file is which (plans/trailer/)
- `starship-cadet-trailer.mp4`: cut 3 final. Cut 2 with one shot swapped: 9.1 to 12.73 s is the Deck 4 washroom (was the walk into the mess at breakfast).
- `starship-cadet-trailer-cut3-plaza.mp4`: a spare. Cut 3, but the arrival at 2.83 s is the Deck 3 lift plaza behind Zeke, not the mess. Not chosen (the user likes the mess early).
- `starship-cadet-trailer-cut2.mp4`: cut 2. `starship-cadet-trailer-cut1.mp4`: cut 1.
- `contact-sheet.jpg`: cut 3, one frame a second. `stills/cut3-morning-washroom.jpg`, `stills/spare-arrival-lift-plaza.jpg`.

## Cut 3's cut list (seconds)
0.0 terminal awake | 1.0 shuttle bay, Zeke | 2.83 the mess on the arrival evening behind Zeke | 5.47 Bunk 1 dawn | 9.1 Deck 4 washroom, 06:35 (new) | 12.73 briefing | 15.77 clock in | 18.2 job board | 20.0 lathe | 23.63 repair | 27.27 dinner in the mess | 30.9 gift | 34.53 call home | 38.17 Last Light | 41.83 quiz | 43.63 swap meet | 45.47 the Line | 49.1 common room | 52.0 lights out | 56.37 title card.
Words (frames): b1 40-158, b2 172-374, b3 606-810, b4 826-1137, b5 1153-1360, b6 1481-1683.

## The user's notes so far
- On cut 1 (through lead 52; TR1's note has the detail): the first scene was too long, add a shot; the music cut in and out; the song started slow.
- On cut 2: "We're close. But we see the mess hall twice. Take the 2nd shot out replace with something else." Then: "I like it appearing early though." So the arrival mess shot stays, the breakfast walk went.

## Kit on a fresh machine
node with playwright and its Chromium (already in the cloud container), ffmpeg, python3 with Pillow, and three.js r128 served locally:
`mkdir -p /tmp/cadet-work/three && cd /tmp/cadet-work/three && npm pack three@0.128.0 && tar xzf three-0.128.0.tgz`
/tmp/cadet-work does not survive a new container. Check the game file's sha256 before filming.

## Re-making
- **One shot swapped into the current cut (minutes):** film it (`node tools/trailer/film.js <part>`, about 3 minutes for 130 frames alone), put its frames in with `tools/trailer/cut3.sh` as the model: it splits the old cut at its key frames (every shot starts on one), copies the untouched pieces and the whole sound track, and re-makes only the changed shot, words included. Then compare frame by frame with the old cut (the commands are in README "Cut 3"): only the swapped frames may differ.
- **Cut 3's own shot:** `node tools/trailer/film.js wash; node tools/trailer/words.js; bash tools/trailer/cut3.sh` (about 5 minutes). `TR_PLAZA=1` with `film.js plaza` makes the spare.
- **The whole cut from nothing (about 40 minutes):** handover-tr1.md "How to make it again" (film.js arrive|work|evening|thu|sun|tour side by side, title.js, words.js, song.js, cut.sh), which gives cut 2; then cut3.sh on top.
- New in film.js: `cap` takes `off: [x, y]`, the framing shifted by that share of the screen, to keep a neighbouring room out of shot. `tools/trailer/scout.js tour|morning` takes small pictures for choosing places (`TR_SPOTS='[[deck,"room letter",minute],...]'`).

## The sound track
The game's own title song, made by `song.js` from the game's music code. 17 bars, in the song's own bar numbers: 3 4 7 8 | 9 10 11 12 | 7 | 9 10 11 12 | 13 14 15 16. Bar lines at 1.8 s + 3.636 s each; the last bar ends at 60.0 s.
`TR_NOLOOP=1 TR_BARS=2,3,6,7,8,9,10,11,6,8,9,10,11,12,13,14,15 node tools/trailer/song.js /tmp/cadet-work/song/title-arr.wav 63 0` (TR_BARS counts from 0), then cut.sh trims the first 1.936 s, raises it 7 dB with a limiter and joins it to the finished picture as one track. Cut 3 copies cut 2's track unchanged. Always finish with `silencedetect=noise=-45dB:d=0.15`: no lines.

## Gotchas (besides TR1's)
- The game's speech bubbles fade in and out in its own code: look at the last frames of a shot for a half-faded bubble (the plaza shot had to end before Zeke's line about the mess).
- ffmpeg `-start_number` on the frame folders misled me once; check single frames by file name.
- Cross-session messages can arrive late; read notifications before the final join.

## Ideas not yet done
- If the user wants the mess only once after all: the plaza spare is ready.
- The washroom shot: Robin stands at the basin for its second half (movement is the crewmate); a corner of the next bunk room shows at the right.
- The lounge hosts three events (Last Light, quiz, the Line); other places for one of them were not tried.
- TR1's list still open: soft fades on the cut's own words are in, but bubbles and cards pop; the Line shot is busy; the lathe is half hidden; dawn and lights out are gentle; the terminal's boot lines do not type on; a sharper picture (crf 21) is about 32 MB, over the 25 MB limit.

## Open question for the user
Is cut 3 the one, or is there another note?
