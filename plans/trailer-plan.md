# Trailer: "One day aboard the Wren" (60 seconds)

The user asked for a 60-second trailer (2026-12-01), was pitched this plan, and said "Go" with the lead's recommendations.

## Decisions (the user's "Go")
- Shape: LANDSCAPE, 1920 x 1080, 30 frames a second, 60.0 seconds (the user changed this from upright on 2026-12-01, after the first Go).
- Build to film: the review version 0.99.92-review (claude/staging-fable-review, game commit c4999dae, sha256 d6b9ce81...a1c0).
- Angle: one ship day from the wake-up to lights out, real game footage only, short lines of text in the game's voice, no voice-over.
- Music: the game's own title song across the whole minute.
- Closing line: "Nobody's saving the galaxy. Somebody's fixing the oven."

## The 60 seconds
| Time | Shots | Words on screen |
|---|---|---|
| 0-6 s | Title terminal wakes; the shuttle docks; Zeke waiting | CSV Wren. Day 1. |
| 6-14 s | Bunk at 06:00, wardrobe, walk to breakfast in the mess | You're the new cadet. |
| 14-26 s | Clocking in, Calder's briefing, the job board, a repair with Zeke shadowing, the lathe | Learn the ship. One job at a time. |
| 26-38 s | The crew: dinner at the long table, a speech bubble, a gift, the call home to Mum | Sixty people live here. Get to know them. |
| 38-50 s | Traditions: the Last Light at the bow windows, the Line oath, Quiz night, Winner Stays On | Every week, something worth turning up for. |
| 50-56 s | Evening: the hobby corner, your cabin, lights out | Nobody's saving the galaxy. Somebody's fixing the oven. |
| 56-60 s | Title card | Starship Cadet. A cozy life aboard the CSV Wren. |

## Steps
1. Storyboard of still frames (one or two per shot, at the trailer's shape, with the words laid over) -> the user approves or changes shots.
2. Two feasibility tests, reported with the storyboard: recording the title song from the game to a sound file; filming smoothly frame by frame without a graphics chip.
3. Full cut -> the user reviews -> changes -> final file.
The game is not changed; no round of checks. Tools and footage scripts live in tools/trailer/; the video file is a deliverable, not a game file.
