# Trailer: storyboard and tests (TR1, 2026-12-01)

Films the review build 0.99.92-review (starship-cadet.html sha256 d6b9ce81...a1c0). The game is not changed: the scripts open a test copy with the checks' eval hook, in a phone-shaped headless browser (960 x 540 at 2x = 1920 x 1080, landscape: the user's change), the camera pulled back with the game's own zoom (TR_ZOOM, 1.15; 0.9 wide), with three.js served locally.

- `storyboard.html`: the storyboard page (self-contained, pictures embedded, notes boxes kept in the browser).
- `stills/`: the 23 chosen frames at 1920 x 1080 with the words laid over.
- `tests/title-song-whole.mp3`, `tests/title-song-as-heard.mp3`: the title song rendered from the game's own music code (60 s each).
- `tests/walk-test.mp4`: 3 seconds of walking at 30 frames a second, filmed frame by frame.

## Scripts (tools/trailer/)
Setup once: `mkdir -p /tmp/cadet-work/three && cd /tmp/cadet-work/three && npm pack three@0.128.0 && tar xzf three-0.128.0.tgz`
- `lib.js`: opens the game (virtual clock, `step` draws every frame, `run` draws only the last). `drive.js`: reaching a moment the way a player does (the game's own arrow via `goalNow`, real taps, `skipTo`, `devmodeMove`), and clean frames (buttons, needs, tips, toasts, arrows and Dev mode hidden; the place-and-time card kept).
- `stills.js day1|thu|sun|cabin|brief`: candidate frames into /tmp/cadet-work/stills/. `title.js`: the title terminal.
- `board.js`: lays the words over the chosen frames and builds storyboard.html (page shell `board-page.html`, notes `board-notes.html`).
- `song.js OUT.wav [seconds] [from]`: the title song through an OfflineAudioContext (`SND.makeMusic`, the game's compressor settings).
- `walk.js [seconds]`: the frame-by-frame filming test, with its evenness numbers.

## How each moment is reached
New game by shuttle (name on the manifest), then the game's own `skipTo` to the minute; the first week's story stays on, so Day 1's briefing, shadow job, dinner with Zeke and the first Thursday and Sunday traditions all play as written. Needs are topped up before each shot so no hunger warnings show. Gotcha: `near('calder')` only works on her deck, so go to the Works bay first.
- `upright/`: the first, upright storyboard and its stills (kept, superseded by the landscape one). `tests/winner-stays-on-wide-try.jpg`: the wide try at Winner Stays On.

## The full cut (TR1, 2026-12-01; cut 2 after the user's notes, cut 1 kept as starship-cadet-trailer-cut1.mp4; see plans/handover-tr1.md)
`starship-cadet-trailer.mp4`: 1920 x 1080, 30 frames a second, 1800 frames (60.0 s), H.264 yuv420p with faststart, AAC stereo; `contact-sheet.jpg`: one frame a second. Made by: `tools/trailer/film.js arrive|work|evening|thu|sun` (the shots, frame by frame, into /tmp/cadet-work/film), `title.js`, `words.js` (the lines and the closing card), `TR_NOLOOP=1 song.js /tmp/cadet-work/song/title-film.wav 59 0`, then `TR_CRF=24 bash tools/trailer/cut.sh` (the cut list is in its header; `bake_words.py` lays each line onto its own frames). `TR_ONLY=lathe,repair film.js work` re-films only those shots. Hidden for filming, besides the storyboard's list: Dev mode's gold edge on the place card, the "Tap your device" pointer (#devPoint) and the activity bar (#actBar), which sat squeezed behind the card.
