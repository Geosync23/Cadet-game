# Device redesign audit (22 apps to 9)

Read-only audit of `/home/user/u101`. Started on build `0.99.101-review` at commit `1b0e1b36`; **all game-file line numbers have been moved to commit `5f7cc3eb`** (the HUD's Shadows and Crew buttons and the "Jump to the Last Light" Settings row removed). Nothing in the game, the content or the checks was changed, and no browser or check was run. Line numbers are for `starship-cadet.html` unless a file is named. If a number is off by a line or two, search for the quoted text.

## The design this audit is written against (as revised by the user after the brief)

Ten tiles while you are new, nine after: **Today**, **Welcome aboard** (was Settling in; its own app, second on the grid, tidies itself away when its list is done), **Work**, **People**, **Map**, **Inbox**, **Me**, **Free time**, **Music**, **Settings**.

- Today = Schedule (7 days) + Appointments. Calendar and the Schedule tracker *app* are removed (the HUD tracker stays).
- Work = Jobs + Works (and its tabs) + the job history from Record.
- People = Relationships + Roster, with two buttons: **People I know** and **Full crew roster**.
- Map = Maps + the tracker's quick places.
- Inbox = Mail + Ship news (was News feed) + Notes (was Memos).
- Me = Needs (keeps today's full colour scheme: each need's own colour, amber when low, the icons) + Pockets + Carrying (was Wallet) + My story (the rest of Record).
- Free time = Hobbies + Tiles as one list.
- Settings = Settings + Saves (a page inside) + Controller.
- Home keeps: the clock, the season, the now and next lines, "Today aboard, N traditions: ...", the needs and effect notes, the outfit line, then the grid.
- Coming soon in the build: tips will wait while the device is open unless the tip is about the device. Section A19 lists those tips.

How to read the wording tables:
- **Must** = the text names an app that will no longer exist under that name, or tells the player to open it.
- **Optional** = the old word still reads sensibly if the new app keeps a part with that name (for example a "Mail" part inside Inbox, a "Roster" list inside People, a "Fault notes" tab inside Work).
- **Keep** = no change needed; listed so nobody has to re-check it.
- Words under `content/` are baked into the game by `content_gen.py` (generated blocks, lines 23191 to 46564). Edit the `content/` file and re-run it; the baked copy is not counted separately. Where the game file also carries an inline fallback copy of the same words, both are listed.
- Length rules respected in the suggestions: tips at most 200 characters, bubbles at most 60.

## Summary

| Section | What | Count |
|---|---|---|
| A | Player-facing wordings that must change | 84 (46 only in the game file, 38 in `content/`, of which about 12 also have an inline fallback copy in the game file) |
| A | Optional or doubtful wordings | 20 table rows, about 35 lines |
| A19 | Tips that are about the device (must still show while it is open) | 9 that only ever show with the device open, 17 more that talk about it |
| B | Lines in the game file that name an app id | about 238 lines, 29 app ids |
| B | Of those, lines outside the apps' own pages that reach in by id (an estimate) | about 75 |
| C | Saved fields keyed by an app id | none (see C: the save needs no conversion) |
| D | Check-script lines that open, read or name a device app | 380 lines in 25 files (126 in `device_check.py`, 62 in `controller_check.py`) |
| D | Of those, lines likely to need a real edit | about 150 to 190 |
| E | Docs to update | 3 places in `design-doc.md`, 4 headings in `DEV_NOTES.md`, about 12 plan files |
| F | Features lost if built exactly as listed | 15 rows in F2: 3 now settled by the user's revision, 12 still need carrying over or a decision |

Rough size: a large job, about the size of a deck. Eight build steps if the old app ids are kept as hidden pages behind the new tiles (recommended; the build order is the last section of this file); noticeably more if the ids are renamed.

---

## G. Where can the player see the ship's traditions at a glance today?

Asked to be answered first. There are nine places; only the Calendar shows a whole week.

| # | Where | Exact text template | When it appears | Code |
|---|---|---|---|---|
| 1 | **Home page line** | `Today aboard` + (`, N traditions` when more than one) + `: ` + each as `<title> at HH:MM` or `<title> (on now, until HH:MM)`, joined by `, `, then `.` | Whenever the device is on Home and at least one of today's traditions has not ended. Example: "Today aboard, 2 traditions: Sunrise stretch at 06:30, Tiles night at 19:30." | 12995 |
| 2 | **Calendar app** (to be removed) | A row per day for 7 days: `<Today / Tomorrow / Weekday, Day N>` + ` · <weekday>` (first two days) + ` · N tradition(s)` + ` · <season> begins`; a time bar 06:00 to 24:00 with a block per tradition; then each tradition as `HH:MM  <title>` with sub-line `<where>` + ` · same time as <other>` + ` · reminder` / ` · no reminder` / ` · remind me, even on shift`, and a `Remind me` / `Don't` button | Always, the only week view. Each morning at 06:00 the Calendar tile gets a badge if anything is on today | 13042 to 13077, badge 12360 |
| 3 | **Schedule app** | Rows `HH:MM  <title>` with the place underneath, mixed in time order with meals, shift and appointments | Today and tomorrow only (another day only through Calendar's "See the day") | 13017 to 13033 |
| 4 | **Schedule tracker** (the HUD button's panel, and the app of the same name) | Under the heading `On and coming up`: `<title>` with `Now` or `HH:MM` and the place; tap for an arrow | The rest of today and tomorrow until noon | 18064 to 18080, 18153 |
| 5 | **Evening-before Mail** | Subject `Ship tradition: <name>, <Weekday> HH:MM` from the tradition's host; or, when several are on the next day, one Mail from `The Dugnad` with subject `Ship traditions tomorrow: <name> HH:MM; <name> HH:MM` | 18:00 the evening before each tradition (`EV_MAIL_AT = 1080`) | 48069 to 48089 |
| 6 | **Sunday week-ahead Mail** | Subject `This week aboard`, from Oduya. Body: an opening line, then for each day `<Weekday>` and `<trad>, HH:MM, <place>.` for the non-weekly ones and birthdays, then one closing line about the weekly ones | Sundays at 18:00, from the first Sunday a full week after you arrive | 48107 to 48136, words in `content/traditions/this-week-aboard.mail` |
| 7 | **News feed posts** | `Today aboard: <name> at HH:MM.` (source "Traditions", at most two) and a bank line the evening before | 06:00 for today's, 18:00 for tomorrow's | 14567 to 14573 |
| 8 | **Heads-up strip** on the main screen | `<title> starts in N min` with the place and a `Go there` button, then `<title> is starting` | 15, 30 or 60 minutes before (the setting), and at the start; a quiet Calendar badge instead while on shift | 12405 to 12445 |
| 9 | **"Ideas for tonight"** on Home | `Ideas for tonight` then `<trad> at <time>.` | 17:00 to 23:00 on Days 1 to 14 | 16163 to 16167 |

Also: the tip `t:eve-trad` on Day 3's evening ("Several traditions on tonight ... Pick one in the Calendar.", 14416) and Zeke's lines point at the Calendar.

**What this means for the redesign (as revised):** the Home line (place 1) stays, so *today* is still answered at a glance on Home. With the Calendar gone, Today's 7-day Schedule becomes the only *week* view, so it has to carry the count per day and the per-tradition reminder choice. Place 9, "Ideas for tonight", is not among the Home lines the user kept and goes unless decided otherwise (F2 row 11). The morning badge that sat on the Calendar tile (12360) must move to the Today tile.

---

## A. Player-facing wording, grouped by old app

### A1. The first-open tip, the boot screen and Zeke's hand-over (name several apps at once)

| # | Where | Current text | Names | Need | Suggested text |
|---|---|---|---|---|---|
| 1 | 12515 (tip id `device`) | Your device: Schedule and Calendar for your day, Maps to find your way, Jobs to track your work, Mail and Memos, Needs for how you feel. | Schedule, Calendar, Maps, Jobs, Mail, Memos, Needs | Must | Your device: Today for your day, Map to find your way, Work for your jobs, Inbox for mail and news, Me for how you feel. |
| 2 | 12952 (boot screen) | Your day, your mail, the ship and its people, in one place. Settling in lists what to learn this week. | Settling in | Must | Your day, your mail, the ship and its people, in one place. Welcome aboard lists what to learn this week. |
| 3 | `content/lines/torres-zeke.lines:966` (flag `walk.hand`); inline copy 58731 | Mail, Schedule, the Map, your Needs. The lot. Don't lose it. | Mail, Schedule, Map, Needs | Must | Today, the Map, your Inbox. The lot. Don't lose it. |
| 4 | `content/meetings/introDevice.meet:10` | torres-zeke: Mail, Schedule, the Map, your Needs. The lot. Don't lose it. | same | Must | Today, the Map, your Inbox. The lot. Don't lose it. |
| 5 | `content/meetings/introDevice.meet:7` (gist); inline copy 58511 | Torres handed you your device: Mail, your Schedule, the Map and your Needs. | same | Must | Torres handed you your device: Today, the Map, your Inbox and Me. |
| 6 | 58983 (old stand-in script) | And this is yours: your device. Schedule, the Map, Mail, the lot. Don't lose it. | Schedule, Map, Mail | Must | And this is yours: your device. Today, the Map, your Inbox, the lot. Don't lose it. |
| 7 | `content/lines/torres-zeke.lines:873` (`mail.zeke.cabin`, a Mail body) | Everything I didn't say \| Your device has the lot: Mail, Schedule, Calendar, the Map and your Needs. Breakfast's from seven ... | Mail, Schedule, Calendar, Map, Needs | Must | Everything I didn't say \| Your device has the lot: Today, the Map, your Inbox and Me. Breakfast's from seven ... (rest unchanged) |
| 8 | `content/lines/torres-zeke.lines:768` (flag `walk.follow.25`) | Your device has the lot. Jobs, Mail, Calendar, people. | Jobs, Mail, Calendar | Must | Your device has the lot. Today, Work, Inbox, People. |
| 9 | `content/lines/torres-zeke.lines:969`; inline 58732 | The Roster's in there. Every name aboard. Mine's best. | Roster | Keep (People has a "Full crew roster" button, so "the Roster" still reads true) | |
| 10 | 14406 (tip `t:devwork`) and `content/banks/tips.lines:35` (`tip.device`) | While a long job's bar fills, you can open your device: check your Schedule, Mail or Schedule tracker. The work carries on. | Schedule, Mail, Schedule tracker app | Must | While a long job's bar fills, you can open your device: check Today or your Inbox. The work carries on. |
| 11 | `content/banks/tips.lines:63` (`tip.devjob97`); inline 60016 | This one takes a while. Good time to open your device and see what it can do. | none | Keep | |

### A2. Schedule (the app) to Today

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 12 | 14420 (tip `t:a-sched`, shown on first opening the app) | Your day at a glance: meals, your shift, anything booked. Tap an entry and the marker shows the way. | Must (and its trigger, see B) | Today: your day and the week ahead. Tap a row and the arrow shows the way. Appointments are here too. |
| 13 | `content/banks/career.lines:11` (`career.tip.leave`) | Need a day? Book leave in Schedule on your device, by 08:30 that day at the latest. | Must | Need a day? Book leave in Today on your device, at the foot of the Schedule, by 08:30 that day at the latest. |
| 14 | 56087 (chat answer) | Check the Schedule on your device. There's always something. | Must | Check Today on your device. There's always something. |
| 15 | 13653 (Settings) | Heads-ups before things on your Schedule start (your appointments always remind you) | Optional (Schedule is still the name of the part) | Heads-ups before things in Today start (your appointments always remind you) |
| 16 | `content/banks/tips.lines:26` (`tip.d1.trk.3`); inline 60007 | A heads-up appears 15 minutes before each thing on your Schedule. You can change how early, or switch heads-ups off, in Settings on your device. | Keep | |
| 17 | 13023 button | Back to today | Keep or drop with the 7-day row | |
| 18 | 13030 button | Take this day as leave (N left) / Cancel this leave | Keep (moves to the foot of Today) | |
| 19 | 13028 line | Clocked in HH:MM · out HH:MM | Keep (moves to the foot of Today) | |
| 20 | `content/meetings/careerChief.meet:23` | Need a day? Book leave on your device. | Keep | |
| 21 | `content/meetings/introSoloJob.meet:14` | Progress talks: any time. Book one on your device. I'll keep it. | Keep | |

### A3. Calendar to Today

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 22 | 14413 (tip `t:offshift`) and `content/banks/hobby.lines:120` (`tip.offshift`) | Off shift. Your evening is yours: call home from the booths on Deck 3, go to a ship tradition (Calendar), talk a while with someone, or try a hobby. | Must | ... go to a ship tradition (Today), talk a while with someone, or try a hobby. |
| 23 | 14416 (tip `t:eve-trad`) | Several traditions on tonight, and you can't go to them all. Pick one in the Calendar. | Must | Several traditions on tonight, and you can't go to them all. Pick one in Today. |
| 24 | `content/banks/hobby.lines:129` (`tip.eve.trad`) | {n} traditions on tonight. You can't go to them all, so pick one. They're on your Calendar. | Must | {n} traditions on tonight. You can't go to them all, so pick one. They're in Today on your device. |
| 25 | 14421 (tip `t:a-cal`) | The weeks ahead: days off, traditions, birthdays and appointments. | Must (the app is gone: drop, or fold into #12) | (dropped) |
| 26 | `content/banks/tips.lines:108` (`tip.wait101.d`); inline 60749 | Another long job. Your device is in your pocket: look through the Calendar for what is on this week, or catch up on your Mail. | Must | Another long job. Your device is in your pocket: look through Today for what is on this week, or catch up on your Inbox. |
| 27 | `content/lines/torres-zeke.lines:758` (flag `walk.follow.20`) | Always something on in the evening. Check your Calendar. | Must | Always something on in the evening. Check Today. |
| 28 | `content/banks/one-week-aboard.lines:29` (`week1.zeke.trad.none`) | No traditions yet? Check your Calendar. There's one most evenings. Drag me along. | Must | No traditions yet? Check Today. There's one most evenings. Drag me along. |
| 29 | `content/traditions/this-week-aboard.mail:29` and the inline copy `WEEK_MAIL` at 48111 (events_check compares the two) | The week ahead, all in one place. Mark the ones you like on your Calendar. | Must | The week ahead, all in one place. Set a reminder for the ones you like in Today. |
| 30 | same file `:52`, and 48111 | And all the usual weekly ones: the Calendar has them. | Must | And all the usual weekly ones: Today has them. |
| 31 | same file `:53`, and 48111 | Plus the usual weekly ones. They're on your Calendar. | Must | Plus the usual weekly ones. They're in Today. |
| 32 | same file `:57`, and 48111 | A quiet week: just the usual weekly ones, on your Calendar. | Must | A quiet week: just the usual weekly ones, in Today. |
| 33 | `content/meetings/train.m3d.calder.meet:9` | It rotates. Fire, pressure, power. Your Calendar says which. | Must | It rotates. Fire, pressure, power. Today says which. |
| 34 | 13057 buttons | See the day / Make an appointment | Must (the buttons go; their jobs move into Today's day rows) | |
| 35 | 13073 heading | Heads-ups before things start (also in Settings) | Must (decide: keep the switch in Today, or Settings only) | Heads-ups before things start (also in Settings) |
| 36 | 13056 sub-line | Tap to plan this day | Must | Tap to see this day |
| 37 | 13066 to 13067 | reminder / no reminder / remind me, even on shift; buttons Remind me / Don't / Don't remind me | Keep (moves to Today; note it is three states, not an on/off switch) | |
| 38 | Toast title "Calendar" (built from the app's title at 12891) for the notices sent by 53272, 68304, 81415 | Calendar | Must (the title becomes whatever app the notice is sent to) | Today |
| 39 | `content/traditions/rec-chiefs-talk.trad:35` (crew chatter) | Chiefs' talks every two weeks. I've marked mine on the Calendar. | Optional | Chiefs' talks every two weeks. I've set a reminder for mine. |
| 40 | `content/lines/vance.lines:82`, `content/lines/rina.lines:194`, `content/arcs/rina.arc:54` | "Put it in your calendar." / "still in the calendar" / "It's in the calendar." | Doubtful: lower-case, ordinary word. Keep | |
| 41 | 5747, 7461 | Calendar (a paper wall calendar you can look at) | Keep (an object in the world, not the app) | |

### A4. Schedule tracker app (removed; the HUD button and panel stay)

Every tip that says "the target button under your needs" or "the glowing button" is about the HUD button and stays true. Only texts that send the player to the device for it need a change.

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 42 | 14406 / `tips.lines:35` | (see #10: "... or Schedule tracker") | Must | (see #10) |
| 43 | 18633 (`career.tip.clock.first`, inline only: no key in `content/`) | Clock in first: the time clock's in the Works bay, by the tea corner. Your shift starts at 09:00; Tracked shows you the way. | Must (old name "Tracked") | ... Your shift starts at 09:00; the Schedule tracker shows you the way. |
| 44 | 76803 (lift panel tag in Dev mode's deck list) | → Tracked | Optional (16798 already says "→ Schedule tracker") | → Schedule tracker |
| 45 | `content/meetings/firstLightCocoa.meet:17` | Track what matters. Tap it on your device and an arrow takes you there. Saved me years. | Keep (true of Today's rows) | |
| 46 | 17780 | Track it on your device; the marker shows the way. | Keep (the Track button moves to Work) | |
| 47 | `tips.lines:13, 17, 22, 24, 49, 52, 57, 67`; `tp997.lines:11`; inline 59995 to 60014, 17134; 68556; 331, 333 (HUD button and panel); 16798; 79079 (controller: "Schedule tracker") | all name the HUD tracker | Keep | |
| 48 | 18156 (app view) | Tap one to follow the arrow there. Tap it again to stop. | Keep (same words on the HUD panel, 333) | |

### A5. Appointments to Today (its "Appointments" part)

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 49 | `content/banks/tips.lines:99` (`tip.dev101.d`); inline 60742 | Enjoy someone's company? In Appointments on your device you can ask them to meet up: pick who, when and where, and they will tell you if they can make it. | Must | Enjoy someone's company? In Today on your device, under Appointments, you can ask them to meet up: pick who, when and where, and they will say if they can make it. |
| 50 | 55474 (a crew invitation, said as a bubble) | <name> tonight. Come with me? It's in your Appointments. | Must | <name> tonight. Come with me? It's in Today. |
| 51 | 56939 (fallback when the device has no such app) | Appointments come with the new device. Soon. | Doubtful: can no longer be reached. Keep or delete | |
| 52 | 13519, 13516 | New appointment (button and page title) | Keep | |
| 53 | 13523, 13528, 13532; 53614, 53616 | Invitations / Coming up / Earlier (native list); Booked / What for? (the second system) | Must: the agreed new headings are Invitations, Waiting, Booked, Earlier. "Coming up" becomes "Booked"; "What for?" has no home in the approved list (see F2) | |
| 54 | 13510 button | Pick on the map | Keep (jumps to Map and back) | |
| 55 | 13530 button | Cancel it | Keep | |
| 56 | 53604 (heading inside Record) | Appointments kept | Keep (moves to Me, "My story") | |
| 57 | Badge notices 53542, 53694, 55247, 55568 | "<name> has invited you: <title>." / "Cruz will meet you at your bed: ..." / "<name> has invited you (along)." / "<name> is coming over at HH:MM." | Keep the words; they are badge-only today (no toast) | |

### A6. Settling in becomes "Welcome aboard" (its own app, second tile, straight after Today)

Revised by the user after the brief: it is **not** folded into Today. The id can stay `settle`; it still hides itself when the list is done.

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 58 | 12952 | (see #2) | Must | (see #2) |
| 58a | 12967 (tile and page title; short tile word "Settling") | Settling in / Settling | Must | Welcome aboard, with the short tile word "Welcome" (the tile is 88 px wide: "Relationships" already overflowed it, and "Welcome aboard" is longer) |
| 58b | 12979 (the page's first line) | N of M done. Nothing here is required: people will show you as the week goes on. | Must | Welcome aboard. This app is here to help you settle into your new life on the Dugnad. Below are a few things worth finding in your first week, and who can show you each one. None of it is required. Once you know your way around, this app tidies itself away. (then, as a second line: N of M done.) |
| 59 | `content/banks/news.lines:353` (`news.notice`) | Settling in? Your device has a Settling-in list. Tick things off at your own pace. | Must | Settling in? Welcome aboard, on your device, has a list. Tick things off at your own pace. |
| 60 | 13005 (Home line) | Settling in: N of M done. | Goes (not among the Home lines the user kept; the tile sits second on the grid, so nothing is lost) | |
| 61 | 12985 | "I know my way around" / "Tap again to end the welcome" | Keep | |
| 62 | 12973 (toast, title from the app) | Settling in: Follow the marker: <label>. | Keep the words; the title becomes "Welcome aboard" | |
| 62a | 59878 (Zeke's Mail, subject), 58669 (Calder's Mail "Settled in") | Settling in \| The rest of what I meant to say ... | Keep (ordinary words, not the app) | |
| 62b | Dev mode text (see A18) | the Settling-in list ticked | Optional | the Welcome aboard list ticked |

### A7. Jobs to Work

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 63 | `content/lines/torres-zeke.lines:189` (flag `walk.job.take`) | That one's ours. It's on your device now, under Jobs. | Must | That one's ours. It's on your device now, under Work. |
| 64 | 58587 (inline stand-in) | That one's ours. Lamp junction on Four. Your device has it under Jobs. | Must | That one's ours. Lamp junction on Four. Your device has it under Work. |
| 65 | 56935 (chat, after you accept a favour) | (It's in your Jobs.) | Must | (It's in Work on your device.) |
| 66 | 14423 (tip `t:a-jobs`) | Your job and its steps. The board in the Works bay has the rest. | Must (trigger; the words can stay as Work's first-open tip) | Work: your job and its steps, your training and your log. The board in the Works bay has the rest. |
| 67 | 13107, 13114 | "You take jobs at the job board ..." / "Nothing on the board. Enjoy it while it lasts." / buttons Track, Tracking, Show me the board | Keep | |
| 68 | 14694 (welcome text) | take jobs from the job board in the Works bay on Deck 5 (your device keeps track of them) ... | Keep | |

### A8. Works (the app and its tabs) to Work

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 69 | `content/works/works.lines:6` (`works.app.title`: the tile, the page title and the title of the "Works reputation" toasts at 18534, 18537) | Works | Must | Work |
| 70 | 18521 (pointer label on the tile) | Your Works app | Must | Work |
| 71 | 65945 (`case.point.app`, inline only) | Works: a head-scratcher | Must | Work: a head-scratcher |
| 72 | `content/works/m18.lines:80` (`sd.needbook`) | This needs the power off. Book a shutdown first: Works app, Shutdowns. | Must | This needs the power off. Book a shutdown first: Work, Shutdowns. |
| 73 | `content/works/m18.lines:113` (`m18.trained`) | Shutdowns: you can book them now. Works app, Shutdowns tab. | Must | Shutdowns: you can book them now. Work, Shutdowns tab. |
| 74 | `content/meetings/train.m18.calder.meet:10` | Your device. Works app. There's a new tab now. Shutdowns. | Must | Your device. Work. There's a new tab now. Shutdowns. |
| 75 | `content/works/m24.lines:9` | Tonight you lead the coil swap. Pick your team: Works, the Team tab. | Must | Tonight you lead the coil swap. Pick your team: Work, the Team tab. |
| 76 | 72510 (`end.page.notice`, inline only) | A last page in the Works app: your four weeks. | Must | A last page in Work: your four weeks. |
| 77 | 17842 (`case.goal.call`, inline only; an arrow label) | Make your next call in Fault notes (your device) | Optional | Make your next call in Fault notes (Work, on your device) |
| 78 | `content/meetings/train.p3.calder.meet:11`, `train.p3.halloran-emeka.meet:10`, `train.p3.torres-zeke.meet:9` | Open Fault notes. Three suspects. ... | Optional (true if the tab keeps its name) | |
| 79 | `content/works/cases.lines:143` | Taken. It's in your Fault notes, under the Chief's. | Optional | |
| 80 | 65319, 65374, 66878 | "... Fault notes has the suspects." / "... on Fault notes." / "Fault notes: your first head-scratcher" | Optional | |
| 81 | Tab titles: `works.lines:8, 10, 12` (Training, Work log, Tools), `cases.lines:6` (Fault notes), `m18.lines:22` (Shutdowns), `m24.lines:74` (Team), 72616 (Your career), 81978 (Home, the ending) | | Keep | |

### A9. Record to Work (job history) and Me ("My story")

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 82 | `content/lines/torres-zeke.lines:214` (flag `walk.job.turnin`) | Have a look. Device, then Record. It's under Reputation. | Must | Have a look. Device, then Me. It's under Reputation. |
| 83 | `content/lines/torres-zeke.lines:770` | Your Record keeps what you've done. It adds up, honestly. | Must | Your Work log keeps what you've done. It adds up, honestly. |
| 84 | 58592 (inline stand-in) | Your first one in the Record. Right: lunch, then you lead. | Must | Your first one in the log. Right: lunch, then you lead. |
| 85 | `content/meetings/introSoloJob.meet:13`; inline 59002 | Every job you finish goes in your Record. So does every job you leave half done. I read the Record. | Optional ("your record" also works as an ordinary word) | Every job you finish goes in your log. So does every job you leave half done. I read the log. |
| 86 | `content/meetings/introSoloJob.meet:8` (gist) | ... Every job goes in your Record. Book a progress talk any time. | Optional | ... Every job goes in your Work log. ... |
| 87 | 58669 (Calder's Mail) | Everything on your list, done. Noted on your Record. | Doubtful: reads as the ordinary word. Keep | |
| 88 | `content/banks/event-ionStorm.lines:63`, `event-veyliVessel.lines:467`, `content/meetings/careerCaptain.meet:6, 10`, `content/ending/offer.lines:30` | "noted on your record" / "It goes on your record today." / "Your record went a long way up." | Doubtful: lower-case, ordinary word. Keep | |
| 89 | 13318 to 13319 (page words) | Works technician, tier N. / Jobs on the recent record: N. / No jobs on your record yet. Take one at the job board in the Works bay. | Keep (move with the job list into Work) | |
| 90 | 13323 to 13330 | Reputation / Known for: ... / What people said / "The Chief's view and your road to certification will show here." | Keep (move into Me) | |
| 91 | 55395 (badge notice) | Reputation: <Dept>, <word>. | Keep; decide which tile gets the badge | |

### A10. Relationships (tile "People") and Roster to People

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 92 | `content/banks/tips.lines:97` (`tip.dev101.c`); inline 60741 | Relationships on your device remembers everyone you have met and what you have learned about them. Tap a name, then Where are they? to go and find them. | Must | People on your device remembers everyone you have met and what you have learned about them. Tap a name, then Where are they? to go and find them. |
| 93 | `content/banks/tips.lines:106` (`tip.wait101.c`); inline 60748 | Plenty of time on this job. A good moment to open Relationships on your device and read up on the people you have met. | Must | Plenty of time on this job. A good moment to open People on your device and read up on those you have met. |
| 94 | 56568, 56576, 13342 (page title) | Relationships | Must | People (tile already says People; the page title follows) |
| 95 | 14424 (tip `t:a-crew`) | Everyone you've met, and how well you know them. | Must (trigger; words can stay) | People: everyone you've met and how well you know them, and the whole crew list. |
| 96 | `content/lines/torres-zeke.lines:612` | I'm on Deck 6 all morning. Find me on the Roster. | Keep or optional ("Full crew roster" keeps the word alive) | I'm on Deck 6 all morning. Find me under People. |
| 97 | `content/lines/torres-zeke.lines:614` | Stuck? Tap my name on the Roster. I'll come up. | Keep or optional | Stuck? Tap my name in People. I'll come up. |
| 98 | `content/lines/torres-zeke.lines:917`; `content/works/step3.lines:232, 245`; inline 65855, 65858 | "And check they were in. The Roster knows." / "The Roster knows which." / "Then check the Roster: were they?" / "the Roster says where people really were" | Keep (the list is now "Full crew roster") | "... People knows." / "... check People: were they?" |
| 99 | 56574 buttons | Where are they? / Meet up / Back | Keep (Where are they? now stays inside People; Meet up jumps to Today) | |
| 100 | 13233 to 13234 (`roster.tab.all`, `roster.tab.known` in `content/banks/talk.lines:174, 177`) | Everyone / People I know | Must (the user's revised wording) | **Full crew roster** / **People I know**: these two become the People app's two buttons. Order: People I know first |
| 101 | 13214 (toast, title from the app) | Roster: Follow the marker to <room>. | Keep the words; the title becomes "People" | |
| 102 | `content/lines/vance.lines:99, 239, 376` | "That's on the roster" (birthdays) | Doubtful: lower-case, the ship's roster. Keep | |

### A11. Maps to Map

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 103 | 14428 (tip `t:lift`) | Seven decks, one lift. Maps on your device shows where you are and what's on every deck. | Must | Seven decks, one lift. The Map on your device shows where you are and what's on every deck. |
| 104 | 14422 (tip `t:a-maps`) | Every deck, room by room. Tap a room to put the marker on it. | Must (trigger; words can stay) | Every deck, room by room. Tap a room to put the marker on it. Quick places are at the top. |
| 105 | 13097 (`trace.how`, inline only) | Find where it starts: tap the machines on {line} with the pipe kit to read the flow. The Maps app marks them. | Must | ... The Map on your device marks them. |
| 106 | `content/meetings/train.m9.calder.meet:12` | Open your Maps. The water line. Recycler to pumps to valves to your shower. | Must | Open your Map. The water line. Recycler to pumps to valves to your shower. |
| 107 | 13126, 13176 (page title) | Maps | Must | Map |
| 108 | 13136 (toast, title from the app) | Maps: Follow the marker to the <room>. | Keep the words; title becomes "Map" | |
| 109 | 18056 to 18058, 18685 (the tracker's Places) | The job board / Your bunk / The call booths / Nearest bathroom | Keep (also shown in Map) | |

### A12. Mail, News feed and Memos to Inbox

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 110 | 14440 (tip `t:mail`) | New mail. Read it in Mail on your device. Ship traditions are announced the evening before. | Must | New mail. Read it in your Inbox on your device. Ship traditions are announced the evening before. |
| 111 | `content/banks/tips.lines:95` (`tip.dev101.b`); inline 60740 | Wondering what everyone is up to? News feed on your device has posts from all around the ship, galley to bridge, and shows how her systems are holding up. | Must | Wondering what everyone is up to? Ship news, in your Inbox, has posts from all around the ship, galley to bridge, and shows how her systems are holding up. |
| 112 | `content/banks/tips.lines:102` (`tip.wait101.a`); inline 60746 | This job takes a while. No need to stand and wait: open your device and see what is new in the News feed. The work carries on. | Must | This job takes a while. No need to stand and wait: open your device and see what is new in Ship news. The work carries on. |
| 113 | 14433 (tip `t:fault`) | A blinking light means a machine is struggling. Faults become jobs on the Works board. The News feed on your device shows how she's holding up. | Must | ... Ship news, in your Inbox, shows how she's holding up. |
| 114 | 13590 (toast after "Remember this", title from the app "Memos") | Saved to your memos. | Must | Saved to your notes. |
| 115 | 13281 | No memos yet. Write one, or tap "Remember this" on a message. | Must | No notes yet. Write one, or tap "Remember this" on a message. |
| 116 | 13278, 13280 | New memo (page title and button) | Must | New note |
| 117 | 13286 button | Pin to Home / Unpin | Must decide: the pinned line is not on the user's kept list for Home, so either the button goes or the line stays (see F2 row 10) | |
| 118 | 13299, 13312 (page title) | News feed | Must | Ship news |
| 119 | 13304 | No news yet. Posts from around the ship turn up here through the day. | Keep | |
| 120 | `content/banks/fridays.lines:11` (`fri.missed`); inline 54656 | You missed the Captain's address. Her words are in your Mail. | Optional | You missed the Captain's address. Her words are in your Inbox. |
| 121 | `content/banks/event-ionStorm.lines:56` | ... There's a commendation in your Mail. | Optional | ... There's a commendation in your Inbox. |
| 122 | `content/banks/talk.lines:364`; `content/talkpack/pool-news.talk:113`; `content/themes/family.arc:12` | "Check your Mail." / "Do you keep up with your Mail?" / "I keep checking my Mail." | Optional (mail as a thing; reads fine) | |
| 123 | 14686 (toast) | N new messages. Open your device to read them. | Keep | |
| 124 | 13601 button | Remember this | Keep | |
| 125 | 14112 (`tp997.mail.all`) | Mark all as read | Keep (but see F1 item 6: it is patched onto the app by id) | |
| 126 | `content/addresses/friday-d5.address:19`, `friday-d12.address:26`, postcard-night lines, `content/banks/career.lines:155` | "They get this by Mail" / "outside Mail" / "the mail run" / "Proper Mail." | Doubtful: the ship's mail service. Keep | |

### A13. Needs, Pockets and Wallet to Me

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 127 | 14451 (tip `t:bonus`) | Needs kept high give bonuses: well rested, you work faster. The Needs app shows what's helping and what isn't. | Must | Needs kept high give bonuses: well rested, you work faster. Me, on your device, shows what's helping and what isn't. |
| 128 | `content/meetings/introHealth.meet:10` | Needs. Food, energy, hygiene, social, fitness, bathroom. They're on your device, in the Needs app. | Must | Needs. Food, energy, hygiene, social, fitness, bathroom. They're on your device, under Me. |
| 129 | `content/meetings/introHealth.meet:7` (gist) | Rina's health check: your six needs are in the Needs app. ... | Must | Rina's health check: your six needs are under Me on your device. ... |
| 130 | 14425 (tip `t:a-needs`) | What each need is doing for you right now: ▲ helping, ▼ holding you back. | Must (trigger; words can stay) | |
| 131 | `content/banks/tp997.lines:51` (`tp997.pockets.paid`); inline 17153 | You pay {n} credits for {item}. It's in your Pockets, on your device, for later. / ... open Pockets on your device to have it when you like. | Must | You pay {n} credits for {item}. It's in your pockets: open Me on your device to have it when you like. |
| 130a | 13543 to 13574 (the Needs page itself) | six bars with each need's icon and colour, amber when low, a blink when one rises, then the effect lines ("Hungry: tasks -15%") and "Walking at N% speed." | Keep exactly (the user: the page inside Me keeps today's full colour scheme). The look comes from `devNeedLook` (13557), `NEED_COL`, `NEED_AMBER`, `NEED_ICON` and the skin's `bars` block (12681) | |
| 132 | `content/banks/tp997.lines:27` (`tp997.pockets.title`: page title and toast title) | Pockets | Keep as the name of the part inside Me | |
| 133 | `content/lines/ishikawa-orla.lines:194` (flag `beat.d3-store.2`) | It's all credits. Your wallet's on your device. | Must | It's all credits. They're on your device, under Me. |
| 134 | `content/lines/ishikawa-orla.lines:21` | Wallet there, tap here. That's all. I'll show you again if you like. I don't mind. | Optional | Device there, tap here. That's all. I'll show you again if you like. I don't mind. |
| 135 | 13662, 13669 (page title) | Wallet | Must | Carrying |
| 136 | 13664 | N credits. In your locker: ... / Your locker is empty. | Keep | |
| 137 | `tips.lines:60, 90` (`tip.need97`, `tip.needs101`); 15366, 16393, 60148, 60178 | "Tap Needs to open the list ..." / "your Needs panel ..." | Keep (the HUD needs panel, not the app) | |
| 138 | 330, 15319 (the Device button's screen-reader label) | Your device: the time and your needs | Keep | |

### A14. Hobbies and Tiles to Free time

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 139 | 14260 (need warning) | You're restless. Try a hobby (the Hobbies app on your device), a tradition, or a game of Tiles. | Must | You're restless. Try a hobby (Free time on your device), a tradition, or a game of Tiles. |
| 140 | 14415 (tip `t:eve-hobby`) | Hobbies fill your Leisure. Open Hobbies on your device to read, write, play a game or watch a film, anywhere you sit or stand still. | Must | Hobbies fill your Leisure. Open Free time on your device to read, write, play a game or watch a film, anywhere you sit or stand still. |
| 141 | 16171 (`ideas.hobby` fallback; the baked key `hobby.lines:144` says "Try a hobby: {hobby}") | Try {hobby}: open Hobbies on your device. | Must (fallback only) | Try {hobby}: open Free time on your device. |
| 142 | `content/banks/tips.lines:93` (`tip.dev101.a`); inline 60739 | Your device is good company, too. Open Music to choose what plays as you go about your day, or Hobbies to read a few pages or watch a film in a quiet moment. | Must | Your device is good company, too. Open Music to choose what plays as you go about your day, or Free time to read a few pages or watch a film in a quiet moment. |
| 143 | 14419 (tip `t:a-hobbies`) and `content/banks/hobby.lines:117` (`tip.hobby`) | Hobbies fill your Leisure. Read, write, play games or watch a film on your device anywhere. Drawing, knitting and puzzles need supplies from the crew store on Deck 3; Zeke might teach you to knit. | Must (trigger; the words stay true) | |
| 144 | 16177, 16185 (page title), 16187 (toast title) | Hobbies / Hobbies: Stand still or sit down first. | Must | Free time |
| 145 | 16180 (page lead-in) | Hobbies fill your Leisure: about 30 minutes for a good boost. Walk away to stop; you keep what you got. | Decide: "heading removed" should not remove this explanation | |
| 146 | 16184 heading | With your own things | Must (flat list: heading goes) | |
| 147 | 14309 | All work lately. Try a hobby on your device, go to a tradition, or play a game of Tiles. | Keep | |
| 148 | `content/banks/hobby.lines:126` | Try a hobby tonight: your device has Read, Write, Play games and Watch a film. ... | Keep | |
| 149 | 61334 onwards (Tiles page), 61419 (toast "Tiles: Your game with <name> is waiting. ...") | Tiles | Keep | |

### A15. Music (stays)

| # | Where | Current text | Need |
|---|---|---|---|
| 150 | `tips.lines:93, 104`; 60739, 60747 | "Open Music ..." / "open Music on your device and pick something to work to." | Keep |
| 151 | 81125 to 81134 | Music is off / Volume / What plays / Ship schedule / Choose a track / "Sound is off in Settings." | Keep |

### A16. Settings, Saves and Controller

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 152 | 9956 (pop-up) | A new game has started instead. The old save is kept: open your device, then Saves, to download it. | Must | ... open your device, then Settings, then Saves, to download it. |
| 153 | 9958 (pop-up) | The game can't save in this browser right now (its storage is full or switched off). To keep your game, open your device, then Saves, then Download my save. | Must | ... open your device, then Settings, then Saves, then Download my save. |
| 154 | 82065 (title screen; built from the app id in capitals) | > SAVES OPEN ONCE YOUR DEVICE IS ISSUED / > SETTINGS OPEN ONCE YOUR DEVICE IS ISSUED | Keep while the page id stays `saves` (see F1) | |
| 155 | title buttons (`tiSaves`, `tiSet`) | SAVES / SETTINGS | Keep | |
| 156 | 13623 | Your save: export it to a file to keep it or move it to another phone or a new version, and import it again from there. (buttons Export my save / Import a save) | Keep; add a "Saves" button beside them now that the tile is gone | |
| 157 | 13641 | The rest of the settings are on your device, once you have it aboard. | Keep | |
| 158 | 14442 (tip `t:headsup`) | Heads-ups tell you what's coming. Set how early, or turn them off, in your device's Settings. | Keep | |
| 159 | `tips.lines:26, 52, 67` | "... in Settings on your device." | Keep | |
| 160 | 79131 | Controller / Controller settings (button, shown once a controller has been seen) | Keep | |
| 161 | 13857 | With a controller: Download and Load open your phone's or browser's own screens, which may need a tap. | Keep | |
| 162 | 81732 (`end.saves.btn`) | Go back to before the goodbye | Keep | |

### A17. Home page and shell

| # | Where | Current text | Need |
|---|---|---|---|
| 163 | 339, 12811 | Your device (heading on Home) | Keep |
| 164 | 340 | Back / Home / Close (screen-reader labels "Back", "Home screen", "Close your device") | Keep; decide what Back does on a sub-page (F1 item 4) |
| 165 | 13908, 13910 (pointer labels) | Open your device / Back to your apps | Keep |
| 166 | 12820 (each tile's screen-reader label) | "<title>, N new" | Keep (follows the new titles automatically) |
| 167 | 12990 to 13009 (Home lines) | **Kept by the user:** the clock; `Season: <name>, week N of 13.`; now and next; `Today aboard, N traditions: ...`; the needs line and the effect notes (for example needing the bathroom); the outfit line (for example clothes need a wash); then the grid. **Not on the kept list:** the ship status line during a ship-wide event (12996); the "what you are doing" line (queue for the servery, "<activity>: N min to go"), which shares one statement with the needs line at 12997 to 12998; `Carrying: ...`; the hover cart line; `Your job: N of M parts fitted ...`; `Settling in: N of M done.`; the pinned memo; `Ideas for tonight` | See F2 rows 10 and 11 |
| 168 | 15314 (toasts) | "No device yet: Torres hands you your device at your bunk, Bunk 1 on Deck 4." / "Your device: One moment: Zeke is still handing it over." | Keep |
| 169 | 58716 | He hands you your device. It's yours now: tap it any time. | Keep |

### A18. For the developer only (Dev mode panel; not seen by players)

77205, 77250, 77420, 77452, 77702 to 77705, 78203, 78254 mention "Mail", "the Settling-in list" and "the Works app's history". Update 77705 ("the Works app's history") to "Work's history" for tidiness; the rest read fine.

### A19. Tips that are about the device (mark these as "device tips" when tips start waiting for the device to close)

**Group 1: they can only show while the device is open. If they wait for it to close they never show at all.**

| Tip id | Line | Shown when | New trigger |
|---|---|---|---|
| `device` | 12515 | the first time the device opens (not from the title screen) | unchanged |
| `t:a-sched` | 14420 | `DEV.app === 'schedule'` | Today |
| `t:a-cal` | 14421 | `DEV.app === 'calendar'` | dropped with the app |
| `t:a-maps` | 14422 | `DEV.app === 'maps'` | Map |
| `t:a-jobs` | 14423 | `DEV.app === 'jobs'` | Work |
| `t:a-crew` | 14424 | `DEV.app === 'crew'` | People |
| `t:a-needs` | 14425 | `DEV.app === 'needs'` | Me |
| `t:a-hobbies` | 14419 | `DEV.app === 'hobbies'` | Free time |
| `career.leave` | 13030 | raised from inside the Schedule page, when a day can be booked as leave | Today |

The rule for the `t:a-` family is at 14484: `id.startsWith('t:a-') !== !!DEV.open` (these only with the device open, every other tip in that table only with it shut).

**Group 2: about the device, but written to show with the device shut** (they invite you to open it). They need no exemption, but they are the ones whose words name apps:

| Tip id | Line | Names |
|---|---|---|
| `t:devwork` (`tip.device`) | 14406 | Schedule, Mail, Schedule tracker |
| `t:devwork2`, `t:devwork3` (`tip.devjob97`) | 60016 | the device |
| `t:dev101a` to `t:dev101d` | 60739 to 60742 | Music and Hobbies; News feed; Relationships; Appointments. Line 60756 already refuses to show them while the device is open |
| `t:wait101a` to `t:wait101d` | 60746 to 60749 | News feed; Music; Relationships; Calendar and Mail |
| `t:mail` | 14440 | Mail |
| `t:hu` | 14442 | Settings |
| `t:lift` | 14428 | Maps |
| `t:fault` | 14433 | News feed |
| the bonus tip | 14451 | the Needs app |
| `t:offshift`, `t:eve-hobby`, `t:eve-trad` | 14413, 14415, 14416 | Calendar; Hobbies; Calendar |

**Not device tips** (they are about the HUD, and should wait like any other tip): every Schedule tracker card (`t:n0trk...`, `t:d1trk...`, `tip.d2.trk97`, `tip.tp997.tracker`), `t:needs101`, `tip.need97`, `t:needs`.

**Counts for A:** Must = 84 distinct wordings (rows 1 to 8, 10, 12 to 14, 22 to 36, 38, 43, 49, 50, 53, 58a, 58b, 59, 63 to 66, 69 to 76, 82 to 84, 92 to 95, 100, 103 to 107, 110 to 116, 118, 127 to 131, 133, 135, 139 to 144, 146, 152, 153; rows 42 and 58 repeat rows 10 and 2). 38 of them live in `content/` (about 12 of those also have an inline fallback copy in the game file, to change in step); 46 are only in the game file. Optional or doubtful = 20 rows (15, 39, 40, 44, 51, 62b, 77 to 80, 85 to 88, 102, 120 to 122, 126, 134), about 35 lines in all.

---

## B. Code that depends on app ids

The registry: `DEVICE_APPS` (12222), `deviceApp()` (12459), `deviceDo()` (12464), `deviceNotify()` (12478), `deviceShow()` (12506), the home grid (12815 to 12824, each tile `button.app[data-app=<id>]`), the shim `device.addSection/open/show` (12934 to 12946).

### B1. The 29 registered ids

| id | Title (tile) | Order | Line | Hidden when | New home |
|---|---|---|---|---|---|
| boot | Crew device | -1 | 12949 | always (first switch-on only) | stays a hidden page |
| home | Home | 0 | 12989 | not a tile | Home |
| tracked | Schedule tracker | 1 | 18153 | never | removed (HUD panel stays) |
| settle | Settling in (Settling) | 5 | 12967 | no intro, or list all done | **stays its own tile**, renamed Welcome aboard, second after Today |
| schedule | Schedule | 10 | 13017 | never | Today |
| appointments | Appointments (Appts) | 12 | 13443 | never | Today |
| calendar | Calendar | 15 | 13042 | never | removed (into Today) |
| needs | Needs | 20 | 13565 | never | Me |
| pockets | Pockets | 21 | 17168 | only registered with `TP997.n33` | Me |
| maps | Maps | 25 | 13126 | never | Map |
| jobs | Jobs | 30 | 13081 | never | Work |
| works | Works | 31 | 63053 | until `SHIP.works` exists (Day 1 evening) | Work |
| faultnotes | Fault notes (Faults) | 32 | 65438 | only registered if the Works tabs do not exist (in practice never) | Work tab |
| scanner | Scanner | 33 | 64186 | always (opened by looking a machine over) | stays a hidden page |
| oldcases | Old mysteries | 33 | 66491 | always (opened from the world) | stays a hidden page |
| pipekit | Pipe kit | 34 | 64340 | always | stays a hidden page |
| mail | Mail | 40 | 13583 | never | Inbox |
| memos | Memos | 45 | 13263 | never | Inbox ("Notes") |
| hobbies | Hobbies | 46 | 16177 | never | Free time |
| music | Music | 47 | 81147 | never | Music |
| crew | Relationships (People) | 50 | 13342 shell, 56568 real | never | People ("People I know") |
| roster | Roster | 52 | 13206 | never | People ("Full crew roster") |
| ship | News feed | 60 | 13299 | never | Inbox ("Ship news") |
| record | Record | 70 | 13316 | never | Work and Me |
| tiles | Tiles | 75 | 61334 | never | Free time |
| wallet | Wallet | 90 | 13662 | never | Me ("Carrying") |
| saves | Saves | 98 | 13861 | only registered with save slots on and not `?nosave` | Settings page |
| settings | Settings | 99 | 13626 | never | Settings |
| padsettings | Controller | 99.5 | 79169 | always (opened from Settings) | Settings page |

### B2. Code sites per old id

Counts are lines outside the generated blocks that name the id (in an action `{ app: 'id' }`, `deviceShow('id')`, `deviceNotify`, `DEV.notes.id`, `DEV.app === 'id'`, `DEVICE_APPS.get/has('id')`, a tip trigger or a pointer).

| id | Lines | Where and what |
|---|---|---|
| appointments | 33 | 13443 to 13534 the app (22 action buttons: new, cancel, who, adding, day, time, where, map, ask, some, later, accept, decline, drop); 13057 Calendar's "Make an appointment" (`{ app: 'appointments', day }`); 13125 to 13144 Maps hands a picked room back (`mapFor === 'appointments'`, `deviceShow('appointments')` twice); 13451 opens Maps for "Pick on the map"; 13489 `DEVICE_APPS.get('appointments').act('ask')`; 53612, 53616 the second system's buttons (`x:yes`, `x:no`, `x:ask`); badge notices 53542, 53694, 55247, 55568; 56574 People's "Meet up" (`{ app: 'appointments', with }`); 56938 the chat card's meet-up (`deviceDo({ app: 'appointments', with: p.id })`); 60742 the Day 7 tip checks the app exists |
| works | 23 | 63053 to 63058 the app and its tab router (`do: 'tab'`, `open` with `tab`); 63047 tab buttons; 63051 `worksTabShow(id)`; 18521 to 18535 the pointers to the Work log and Training tabs; 65049 `caseApp()` picks `'works'`; 65943 to 65945 the pointer to Fault notes; 66866 opens Works on the faults tab; 70840, 70872 Shutdowns buttons; 70954 `worksTabShow('shut')`; 72182 to 72214 the Team tab's pointer and buttons; urgent notices (toast title "Works") 68626, 68667, 68679, 68713, 68761, 68916, 81998 |
| settings | 16 | 13626 to 13658 the app (phosphor, fx, tips, quiet, doors, heads, ahead, everyday, teach, newgame; the temporary jump100 row was removed in `5f7cc3eb`); 74811, 74825 the live graphics line (`DEV.app !== 'settings'`); 79131 the Controller button (`{ app: 'settings', do: 'open', arg: 'padsettings' }`); 79148, 79188 back from the Controller page; 81158, 81160 sound buttons; 12507 to 12508 the title-screen gate; 12516 graphics shown |
| saves | 13 | 13861 registration; 13844 to 13856 its buttons; 13622 to 13624 Settings' Export and Import buttons (`{ app: 'saves', do: 'download' / 'load' }`); 12507 title gate; 78769 the controller's first focus (`DEV.app === 'saves'`); 81732 the ending's "go back" button; 81791 the ending opens Saves (`deviceDo({ app: 'saves' })`); 82059 to 82065 the title screen |
| calendar | 13 | 13042 to 13077 the app (remind, on, ahead, day); badges set directly: `DEV.notes.calendar` at 12360 (each morning) and 12420 (a tradition while on shift); notices 53272 (traditions), 68304, 81415 (events); 14421 tip trigger |
| home | 12 | 12223 default; 12893, 12895 the Device, Back and Home buttons; 12939, 12941 the shim; 12953 the boot screen's Start; 13909 to 13910 the pointer; 78849 the controller's Back; 12511 unknown id falls back to Home |
| mail | 11 | 13583 to 13603 the app (read, play, remember); 14110 to 14113 "Mark all as read" patched onto the app by id; 58789 the hand-over opens Zeke's Mail (`deviceShow('mail')`); 12797 to 12800 the Device button's badge and light count unread mail only |
| maps | 10 | 13126 to 13177 the app (deck, pick, go, clear, meet, unmeet, person, who); 13136 notice; 13451 opened from Appointments; 79242 the controller names the deck buttons (`DEV.app === 'maps'`); 14422 tip trigger |
| music | 9 | 81147 registration; 81129 to 81132 buttons; 81096 live refresh (`DEV.app === 'music'`); 60739 the Day 3 tip checks the app exists |
| crew | 8 | 13342, 56568 the two registrations; 56574 to 56579 buttons; 54917 badge notice on a new tier; 14424 tip trigger; 60741 the Day 5 tip checks the app exists |
| roster | 8 | 13206 to 13251 the app (pick, tab, go, open with `who`); 13129 to 13130 Maps passes a person on to the Roster; 13214 notice; 56574 "Where are they?" |
| settle | 6 | 12967 to 12986 the app (go, end); 12973 notice; 13004 Home reads `DEVICE_APPS.get('settle')` for its line |
| schedule | 6 | 13017 to 13033 the app (today, leave, open with `day`); 12454 a tap on the heads-up strip opens it; 13057 Calendar's "See the day"; 14420 tip trigger |
| memos | 6 | 13263 to 13289 the app (new, save, cancel, open, pin, delete); 13590 Mail's "Remember this" notice |
| tiles | 6 | 61334 the app; 61134, 61419, 61450 open it for a game; 61339 the teach button; 78925 the controller's board mode (`DEV.app === 'tiles'`) |
| scanner | 6 | 64186 registration; 64144 buttons; 64184 opened by a look-over; 65933 to 65939 its pointer |
| record | 5 | 13316 the app; badge set directly `DEV.notes.record = 1` at 55872, 55876, 62924 (a job turned in); notice 55395 (reputation) |
| jobs | 4 | 13081 to 13116 the app (track, board); 12479 a notice to `jobs` plays the "job posted" sound (nothing sends one today); 12476 quiet-off-shift list; 22175 the old `device.addSection('jobs', ...)` (does nothing while the native app exists; see F1 item 5); 14423 tip trigger |
| ship | 4 | 13299 the app; 12476 quiet-off-shift list; 60740 the Day 4 tip checks the app exists |
| needs | 3 | 13565 the app; 13541 the bars blink only while `DEV.app === 'needs'`; 14425 tip trigger |
| hobbies | 3 | 16177 the app; 16181 start buttons; 14419 tip trigger |
| pockets | 3 | 17168 the app; 17173, 17176 Eat and Drink |
| oldcases | 3 | 66491 registration; 66462 buttons; 66474 opened from the world |
| padsettings | 3 | 79169 registration; 79148, 79153 the controller's own handling; 12507 title gate |
| tracked | 2 | 18153 the app; 18162 its rows |
| faultnotes | 2 | 65438 registration (fallback); 66866 fallback open |
| pipekit | 2 | 64340 registration; 64313 opened from the world |
| wallet | 1 | 13662 the app |
| boot | 1 | 12949; shown by 12510 |

### B3. Badges and notices

- A tile's badge = the app's own `badge()` plus `DEV.notes[id]` (12487). `DEV.notes[id]` is cleared when that id is shown (12513).
- Own badges: `mail` (unread, 13583), `appointments` (invitations waiting, 13444), `works` (sum of its tabs, 63054: Fault notes, Shutdowns, Team), `faultnotes`.
- Notices by `deviceNotify`: settle, maps, roster, memos (urgent, each a "Follow the marker" or "Saved" toast, then cleared at once); calendar (3 urgent); appointments (4, badge only); crew (1, badge only); record (1, badge only); works (7 urgent and 2 through `caseApp()`).
- Set directly: `DEV.notes.calendar` (12360, 12420), `DEV.notes.record` (55872, 55876, 62924), `delete DEV.notes.mail` (14113).
- **The toast's title is the app's title** (12891): today "Calendar", "Works", "Maps", "Roster", "Memos", "Settling in". After the redesign it is the title of whatever id the notice names. A notice to an id that no longer exists is titled "Your device" and its badge lands on nothing.
- "Quiet off shift" (12476): `DEV_WORK_APPS = jobs, ship, record` are the ids whose urgent notices are muted off shift. `works`, the id that actually sends the work notices, is not in it.

### B4. Works tabs (`worksTabAdd`, 63004)

| Tab id | Title | Order | Line | Shown when | Badge |
|---|---|---|---|---|---|
| training | Training | 10 | 63020 | always | none |
| log | Work log | 20 | 63035 | always | none |
| tools | Tools | 30 | 63041 | always | none |
| faults | Fault notes | 40 | 65437 | registered at load (content appears once a case kind opens) | `CASE_BADGE` |
| shut | Shutdowns | 40 | 70925 | only with `P5_M18` | shutdown jobs not yet booked |
| team | Team | 45 | 72246 | only with the night-3 coil swap on | 1 while a team is still to pick |
| career | Your career | 90 | 72616 | only once the career question is answered | none |
| home | Home | 90 | 81978 | the ending, if you stay | none |

The Work app would then hold Jobs + up to 8 tabs + the job history. That is a lot of buttons across one row on a phone.

### B5. Tips, arrows and pointers aimed at a tile or button

- `tileFor(app)` (13883) finds `#devBody .apps button.app[data-app="<id>"]`. `pointApp` / `pointToApp` (13909 to 13911) ring the Device button, then the tile, then a button inside. Users: 18521 (`'works'`, tabs `log` and `training`), 65945 (`caseApp()`, tab `faults`), 72182 to 72184 (Team tab buttons), 65933 to 65939 (the scanner's Fetch button). If `works` stops being a tile, these rings have nothing to sit on.
- `buttonFor({ app, do, arg })` (13884) finds a button by its exact action. Any action whose `app` is renamed stops matching.
- App-open tips (14419 to 14425): `t:a-hobbies`, `t:a-sched`, `t:a-cal`, `t:a-maps`, `t:a-jobs`, `t:a-crew`, `t:a-needs` fire the first time `DEV.app` equals that id (14479, 14484).
- The first-week device tips (60738 to 60742): each names the id it is about (`music`, `ship`, `crew`, `appointments`); line 60776 **silently marks the tip as seen and never shows it if that id is not registered**.
- The heads-up strip: a tap opens `schedule` (12454).
- No tutorial step waits for a particular app to be opened. The hand-over opens `mail` itself (58789) and waits 45 real seconds or until the device closes (`INTRO_HAND_READ`).

### B6. Title screen, controller, Dev mode

- Title screen: `titleDevice('saves' | 'settings')` (82059 to 82065) calls `deviceShow(id)`; `deviceShow` (12507) lets only `settings`, `padsettings` and `saves` open while the title is up; `body.tiDev #devHome` hides the Home key (12239).
- Controller: `PAD_FIRST.device` (78769) lands on Back when `DEV.app === 'saves'`; `PAD_BACK.device` (78849) goes Home from any app; `padOwn` (79148) sends B on the Controller page back to Settings; `PAD_NAMES` (79242) reads Maps' deck buttons aloud as "Deck 4" when `DEV.app === 'maps'`; `padTlOn` (78925) needs `DEV.app === 'tiles'`; `PAD_SET_ACTS` (79079) lists "Your device" and "Schedule tracker".
- Dev mode: no shortcut opens an app by id. Its panel text mentions Mail, the Settling-in list and the Works app (A18).

### B7. The parent map (the one new piece of data the build needs)

| New tile (suggested id) | Order on the grid | Its pages (old ids, kept registered, tiles hidden) | Badge shown on the tile |
|---|---|---|---|
| Today (`today`) | 1 | `schedule`, `appointments`, `calendar` (until deleted) | invitations waiting (13444) + `DEV.notes.calendar` + notices to `appointments` |
| Welcome aboard (`settle`, id unchanged) | 2 | none | none |
| Work (`work`) | 3 | `jobs`, `works` (and its tabs), `scanner`, `pipekit`, `oldcases`, `faultnotes` | the Works tabs' badges (63054) + `DEV.notes.record` from a job turned in + notices to `works` |
| People (`people`) | 4 | `crew`, `roster` | notices to `crew` (a new tier) |
| Map (`map`) | 5 | `maps` | none |
| Inbox (`inbox`) | 6 | `mail`, `ship`, `memos` | unread mail (13583) |
| Me (`me`) | 7 | `needs`, `pockets`, `wallet`, `record` (what is left of it) | the reputation notice (55395) |
| Free time (`freetime`) | 8 | `hobbies`, `tiles` | none |
| Music (`music`, unchanged) | 9 | none | none |
| Settings (`settings`, unchanged) | 10 | `saves`, `padsettings` | none |
| not on the grid | | `boot`, `home` | |

`record` is split between Work and Me; if it stays one page, parent it to Me and send the turn-in badge (55872, 55876, 62924) to Work by hand. A simpler alternative for Map and People is to retitle `maps` and rename nothing else, since each has only one or two pages.

---

## C. Saved state that names apps

**Good news: nothing in the save is keyed by an app id, so old saves need no conversion.** The last app open (`DEV.app`) and the badge counts (`DEV.notes`) live only in memory and are reset on load and on a new game (12448).

| Saved field | What it holds | Written | Read | Needs a carry-over? |
|---|---|---|---|---|
| `save.device.settings` | `phosphor`, `fx`, `tips`, `quiet`, `teach`, `doors` | 12249 | 12227 to 12240; the title screen reads it at 375 | No |
| `save.device.calendarRemind` | `on`, `ahead` (15, 30, 60), `morning`, `everyday`, `per` (a true or false per tradition kind: the reminder choice), `heard` (the last 80 heads-ups shown) | 12249 | 12229 to 12243 | No. The name says "calendar" but it is internal; keep it |
| `save.device.memos` | up to 50 notes: `id`, `title`, `text`, `at`, `pinned` | 12249 | 12231 | No (still "memos" inside; only the label changes to Notes) |
| `save.device.appts` | up to 60 appointments and invitations | 12249 | 12234 | No |
| `save.ship.apptx` | the second appointment system: offers, bookings, declined, the garden bed | 53731 | section 18 | No |
| `save.ship.occasions` | summons, the Captain's table, progress talks | 50110 | 12292 | No |
| `save.device.tipsSeen` | tip ids already shown, including `device`, `t:a-sched`, `t:a-cal`, `t:a-maps`, `t:a-jobs`, `t:a-crew`, `t:a-needs`, `t:a-hobbies`, `t:dev101a` to `d`, `t:wait101a` to `d` | 12249 | 12233 | No conversion, but a choice: new tips need **new ids**, or a player with an old save never gets the new device explained. One extra one-time tip for saves that already saw `device` ("Your device has been tidied: nine apps now ...") is worth adding |
| `save.device.pointsSeen` | how often each pointer ring has shown (`p:works:log`, `p:works:training`, `p:case:open`, `p:scan`, ...) | 12249 | 12238 | No (keyed by pointer id) |
| `save.device.booted` | the first switch-on has happened | 12249 | 12239 | No |
| `save.intro.settle` | Settling-in items ticked, by item id | 58694 | 12961 | No |
| `save.intro.done['dev101:day']`, `['wait101:*']` | pacing of the device tips | 58694 | 60773 to 60801 | No |
| `save.guide.seen` | arrow and reputation-word counters | 18365 | section 15b | No |
| `save.player.track` | whether your job is tracked | 17805 | Jobs, the tracker | No |
| `save.pad` | controller settings | 79116 | 79093 | No |
| `save.tiles`, `save.player.hobbies`, `save.player.pack`, `save.mail`, `save.news` | the apps' own data | their sections | | No |

### The carry-over, precisely

Nothing has to be converted. For an old save to behave the same after the redesign the builder must do only this:

1. **Do not rename or reshape any field in the table above.** In particular keep `device.calendarRemind` (with `per` holding true, false or nothing per tradition kind: three states), `device.memos` (with `pinned`), `device.appts`, `ship.apptx`, `device.tipsSeen`, `device.pointsSeen`, `intro.settle`.
2. **`deviceLoad` (12227 to 12243) stays as it is.** It already drops anything it does not know and fills defaults.
3. **New tips get new ids** (suggested: `device2` for the new first-open tip, `t:a-today`, `t:a-work`, `t:a-people`, `t:a-map`, `t:a-inbox`, `t:a-me`, `t:a-free`). Tip ids must be shorter than 40 characters (12233). A player whose save already has `device` seen then gets the new first-open tip once, which is the wanted result: it tells them the device changed.
4. **Old tip ids can stay in the save** and need no clean-up; `t:a-cal` simply never fires again.
5. **The reminder for a tradition keeps its key** (the tradition kind), so choices made in the old Calendar show unchanged in Today.
6. **A pinned memo stays pinned in the save** whatever is decided about Home (F2 row 10); if the Home line goes, nothing else reads `pinned`.
7. **Nothing to do for the user's long playthrough save** (the "current save" Dev link): it holds no app ids. Worth one manual look after the build all the same: open it, check Notes, Appointments, reminder choices, and that Welcome aboard is hidden if its list was finished.

localStorage keys tied to the device: `starship-cadet-save` and its slot keys (`slotKey(n)`, `SAVE_BASE + '-slot'`, `'-new'`, `SAVE_KEY + '-bad'`, `'-bad-2'`), `starship-cadet-gfx` (Graphics in Settings), `starship-cadet-sound` (Sound in Settings and the Music app's choices, under `prefs.music`), `starship-cadet-arrived`. None names an app.

---

## D. Checks that would break

Counted by code patterns (`data-app`, `deviceShow(`, `deviceDo(`, `device.open/show(`, `DEV.app`, `DEV.notes`, `DEVICE_APPS`, `app: '...'`, `deviceApps(`, `worksTabShow`, `WORKS_TAB`, `#devBody`, the tracker panel, `calendarRemind`): **380 lines in 25 files.**

| File | Lines | Line numbers |
|---|---|---|
| `device_check.py` | 126 | 69 to 647 (most of the file). Ids used: home 28, appointments 19, mail 12, maps 10, settings 8, wallet 6, jobs 5, roster 4, calendar 4, settle 3, memos 3, schedule 2, needs 2, ship 1, record 1 |
| `controller_check.py` | 62 | 388, 442, 664, 803, 1313 to 1326, 2018, 2079 to 2089, 2162 to 2165, 2423 to 2510, 2593, 2594, 2661, 2692 to 2737, 3024 to 3033, 3222, 3239, 3482, 3527, 3615, 3661, 3949 (re-counted at `5f7cc3eb`). Ids: padsettings 15, works 7, saves 2, mail 2, faultnotes 2, settings 1, home 1 |
| `puzzle_check.py` | 32 | 39 to 52, 275 to 279, 320, 323, 419, 423, 768, 818, 890, 946 to 954, 1111 to 1116, 1215, 1317 to 1320, 1411 to 1415, 1474, 1475, 1495 (works and faultnotes) |
| `interactions_check.py` | 24 | 1100 to 1115, 1168 to 1191, 1252, 1262, 1382, 1466 to 1489 (the `tracked` app: "the Tracked app opens", its rows) |
| `arrows_pointer_check.py` | 21 | 53, 70 to 72, 81 to 84, 93 to 103, 113, 118, 158, 164, 172 to 175 (6 of them find a tile by `data-app`) |
| `tiles_check.py` | 20 | 110, 128, 134, 135, 149, 170, 217, 226 to 240, 258, 279, 280, 300, 332 |
| `saves_check.py` | 13 | 100, 139 to 146, 191, 193, 220, 261 to 264 |
| `career_check.py` | 10 | 111, 248, 251, 265, 266, 415, 422 (`deviceApps().some(a => a.id === 'works')`), 497, 498, 517 |
| `player_check.py` | 9 | 536, 571, 572, 587, 593, 624, 976, 979, 1119 |
| `gfx_check.py` | 9 | 52, 71 to 83, 171, 173 (Settings) |
| `appt_check.py` | 7 | 91, 104, 261, 286, 365, 366, 368 |
| `title_check.py` | 6 | 192, 201, 203, 212 to 214 |
| `sound_check.py` | 6 | 64, 131, 138 to 141 (Settings and Music) |
| `ending_check.py` | 6 | 105, 138 to 141, 168 (Saves) |
| `arrows_f_check.py` | 5 | 80, 92, 98, 99, 112 |
| `frp_check.py` | 4 | 212, 213, 253, 255 |
| `bigevents_check.py` | 4 | 256, 277, 283, 316 |
| `promo_beats_check.py` | 3 | 106, 243, 627 |
| `arrows_d_check.py` | 3 | 92, 166, 184 |
| `leave_check.py` | 2 | 255, 259 (books leave through the Schedule app) |
| `intro_check.py` | 2 | 82, 354 |
| `arrows_check.py` | 2 | 314, 315 |
| `p926_check.py`, `mech_check.py`, `clothes_check.py`, `bubble_check.py` | 1 each | 91; 871; 76; 97 |

How they reach apps: only 11 lines click a tile (`data-app`: `arrows_pointer_check.py` 6, `device_check.py` 4, `player_check.py` 1); 166 lines call `deviceShow`, `deviceDo` or `device.open` with an id (`device_check.py` 79, `controller_check.py` 23, `puzzle_check.py` 16, `arrows_pointer_check.py` 9, and 11 more files). **If the old ids stay as pages behind the new tiles, the 166 keep working and the real edits fall to about 150 to 190 lines:** the tile clicks, the tile-list assertions (`device_check.py:106 to 126`, which expects needs, jobs, mail and wallet among the tiles), the page-text assertions, the `tracked` app tests in `interactions_check.py`, the Calendar tests in `device_check.py`, and the title-text checks.

Checks that assert on the words in section A (87 lines in 13 files): `device_check.py` 21, `interactions_check.py` 18, `intro_check.py` 12, `controller_check.py` 11, `career_check.py` 6, `promo_beats_check.py` 4, `bigevents_check.py` 4, `player_check.py` 3, `arrows_d_check.py` 3, `arrows_check.py` 3, `arrows_pointer_check.py` 2, `stories_check.py` 1, `doornav_check.py` 1.

Other things the test round relies on:
- `events_check.py` compares the inline `WEEK_MAIL` (48111) with `content/traditions/this-week-aboard.mail`; change both together (A rows 29 to 32).
- `lines_check.py` enforces the length rules on the reworded lines.
- `cadet_test.py` has no app ids, but the Home page and any open-device screenshots change, so its pixel comparison needs a deliberate new baseline for those shots.
- `plans/opt-cover/*.json` (38 files) and `tools/check_map.json` are line-number maps for the quick test picker (`tools/affected.py`). They name no apps, but every one goes stale when section 19 moves; rebuild them with `plans/opt-cover/cov_run.sh` after the build settles.
- `tools/` has no app ids apart from the picker's maps.

---

## E. Docs to update

| File | Where | What it says now |
|---|---|---|
| `design-doc.md` | 707 to 708 | "Still to come: a clean-up of the device (redundant and unclear in places)." Replace with the decision |
| `design-doc.md` | 719 to 744, "Your personal device" | 725 the home screen; **726 "The apps:" lists Schedule, Appointments, Maps, Memos, Mail, Calendar (with the time bar, "today aboard", reminders), Needs, Jobs, Crew, Ship, Record, Wallet, Music**; 727 to 738 Appointments; 739 Maps; 740 Heads-ups; 743 Pockets; 744 Nearest bathroom and Mark all as read |
| `design-doc.md` | 1182 (Answered) | "the apps Schedule, Appointments, Maps, Memos, Mail, Calendar, Needs, Jobs, Crew, Ship, Record and Wallet". Leave as history; add the new answered entry beside it |
| `design-doc.md` | 638, 657, 663, 687, 976, 1124 | tips that name the Schedule tracker, "Music and Hobbies, the News feed, Relationships, Appointments" (687), the People tile and "→ Tracked" (976), the Pockets open question (1124) |
| `DEV_NOTES.md` | headings | 932 "Player needs and the device (section 15 ...)"; 1603 "Your device (section 19, the device engineer, 0.35.x)"; 1623 "Tips, the device and HUD words for 0.99.7"; 578 and 604 Appointments; 1322 and 1572 "Hook register"; 2642 "Music"; plus a new build-table row |
| `plans/` | files that describe the apps | `handover-device.md`, `handover-hud.md`, `handover-tp1.md`, `handover-cl1.md`, `handover-tiles.md`, `pillar3-plan.md`, `pillar3-pitch.md` and `.html`, `pillar4-plan.md` and `.html`, `tips-plan.md`, `controller-audit.md`, `arrows-briefs.md`, `arrows-pillar5-plan.html`, `testing-guide.md`, `owners.md`, `map.md`, `backlog.md`. Handover notes are history: add a line at the top rather than rewriting |
| `content/` | writers' notes | `content/README.md`, `content/keys-0607.md`, `content/voice-bible.md`: any guidance that tells writers which app names crew may say. Comments in `banks/tips.lines`, `banks/tp997.lines`, `works/works.lines`, `ending/ui.lines` name the old apps |
| `CLAUDE.md`, `TEAM.md` | | No app names that need changing |

---

## F. Risks, oddities and what would be lost

### F1. Structural risks (code), each with what to do

1. **Decide first: rename the ids, or keep them as pages. Recommended: keep them.** About 238 lines in the game and 166 check lines open or name apps by id. Keep every old id registered as a hidden *page* (`hidden: () => true`, exactly as `padsettings` hangs off `settings` today) and add the new hub tiles on top. That needs one small new idea, a **parent for each page** (table B7), used in five places: the badge roll-up (`deviceBadge`, 12487), the toast title (12891), `tileFor` and `pointApp` (13883, 13909), the Back button (12895, controller 78849), and the Home page's redraw key (12806 to 12807).
2. **Badges and toast titles go wrong silently.** A notice to an id with no tile leaves a badge nobody can see, and its toast is titled with the old page name ("Calendar", "Works", "Roster", "Memos"). Ids that receive notices or direct badges today: calendar, appointments, crew, record, works, and the self-clearing settle, maps, roster, memos. Fix: the hub's badge = its own + every child's `badge()` + every child's `DEV.notes`; opening the hub must **not** clear a child's count (12513 clears only the id shown), so a child's count clears when that part is looked at; the toast title is the parent's title.
3. **Pointer rings lose their target.** `pointToApp('works', ...)` (18521, 65945) rings the Works *tile*. With Works a part of Work the path must be: Device button, the Work tile, the Works part's button, the tab. `pointApp` should ring `tileFor(parent)` while on Home and treat "open" as `DEV.app === child`. Same for the Team tab (72182 to 72184).
4. **Back always goes Home** (12895; controller B at 78849). Inside merged apps the player expects Back to return to the hub (Saves to Settings, Fault notes to Work). Use the parent map: Back goes to the parent, and from a hub to Home. Exception to keep: from the title screen, Back on Settings or Saves returns to the title (12507), and the Controller page already handles its own B (79148).
5. **A stray "Jobs" tile can appear.** Line 22175 still calls the old `device.addSection('jobs', 'Jobs', jobsSection)`. It is ignored only because a native app with id `jobs` exists (the test is at 12936). If the native `jobs` id is ever removed, the old section registers itself as a new visible tile. Delete 22175 in the first step whatever else is decided.
6. **"Mark all as read" is patched onto the Mail app by id** (14110 to 14113: `DEVICE_APPS.get('mail')`, returning quietly if missing). Keep the id `mail`, and make sure Inbox draws the Mail part by calling that app's (patched) `view`, not a copy of its code.
7. **Four first-week tips vanish silently** if `ship`, `crew` or `appointments` stop being registered: 60776 marks the card as seen without showing it. Keeping the ids as pages avoids this.
8. **Live redraws are tied to `DEV.app`.** The needs bars blink only while `DEV.app === 'needs'` (13541); the live graphics line needs `'settings'` (74811); "Now playing" needs `'music'` (81096); the controller's Tiles board mode needs `'tiles'` (78925); Maps' spoken deck names need `'maps'` (79242). If a hub draws a child's content inline (Me showing the needs bars on its first screen), each of these tests must also accept the hub's id.
9. **The title screen is tied to the ids `settings`, `saves`, `padsettings`**: the gate (12507), the buttons (82059), the "SAVES OPEN ONCE YOUR DEVICE IS ISSUED" line built from the id (82065), the controller's first focus (78769), the ending opening Saves (81791), Settings' Export and Import buttons (13624). Keep `saves` a real page id; only remove its tile and add a "Saves" button in Settings.
10. **Quiet off shift** mutes urgent notices for the ids jobs, ship and record (12476). Nothing sends an urgent notice to any of those three today, and `works`, which sends seven, is not in the list, so the setting does almost nothing now. After the merge decide by notice, not by tile: recommended `DEV_WORK_APPS = jobs, works, ship, record` (child ids), never the hubs Inbox or Me.
11. **Work gets crowded:** Jobs, up to eight tabs (B4) and the job history in one app, three of the tabs with badges. On a phone the tab row will wrap to three lines. Recommended: Work opens on "Your job" (today's Jobs page), with one row of parts (Your job, Training, Work log, Tools, then the conditional tabs), and the Record's job list folded into Work log.
12. **First-open tips per app** (`t:a-*`) are keyed to seven old ids (A19). With pages kept, they still fire when the part is opened. New hub tips need **new ids** (see C).
13. **Home is redrawn only when its text or badges change** (12806 to 12807: the key includes each tile's badge). The rolled-up badge must be what that key reads, or badges look stuck.
14. **Welcome aboard is a tile that disappears.** Its `hidden` rule (12968) stays as it is. The grid must look right with ten tiles and with nine; `order` 5 already puts it second if Today is given an order below 5 (the tracker app at order 1 is removed). The tile word needs a short form: "Welcome aboard" will not fit an 88 px tile (193, `.device .apps`).
15. **Home's needs line and the "what you are doing" line are one statement** (12997 to 12998): it shows either the activity ("In the queue for the servery.", "<activity>: N min to go.") or `needsLine()`. The user kept "the needs and effect notes". Splitting them is needed so the needs line always shows; whether the activity line stays is F2 row 11.

### F2. Features that would be lost if built exactly as listed (the user's rule: nothing is lost)

"Settled" = the user's revision already keeps it. "Carry over" = the builder can keep it without asking. "Decide" = needs the user's word; the default given is the one that loses nothing.

| # | Feature today | Only reachable from | Status | What to do |
|---|---|---|---|---|
| 1 | **Reminder choice with three states** per tradition: the default reminder, "Don't", and "Remind me, even on shift" (13045, 13066 to 13067) | Calendar | Carry over | Keep the same three-step button on each tradition row in Today. Saved in `calendarRemind.per`, unchanged |
| 2 | **The season**: "Season: <name>, week N of 13." and "<season> begins" on the day it turns | Calendar and Home | Settled for Home (the user kept the season line). Carry over the "<season> begins" mark onto Today's day row |
| 3 | **The day's time bar** (blocks from 06:00 to midnight, 13057 to 13061) and the **"same time as <other>"** clash note | Calendar | Decide. Default: keep both in Today under the picked day |
| 4 | **Booking leave up to six days ahead** (Calendar, tap a day, "See the day", then the leave button) | Calendar into Schedule | Carry over | Today's foot (or each day row) must offer leave for every workday of the 7, not only today and tomorrow. `careerCanBook(day)` (13029) already answers per day |
| 5 | **"Make an appointment" for a chosen day** (opens the form on that day, after shift: verb `open` with `day`, 13448) | Calendar | Carry over | A button on Today's picked day |
| 6 | **A crew story's booked crescendo** on its day (`storyCalRows`, 13070) and the "· booked, with <names>" mark on a tradition you are going to (`apptCalRows`, 13679) | Calendar only | Carry over | Add both to Today's day rows; neither is in `devDay` (12303) today |
| 7 | **"What for?"**: the nine special appointments you can ask for (53615 to 53616) | Appointments | Carry over | Put it inside New appointment, or as its own heading after Invitations. It is not in the approved list of parts |
| 8 | **The tracker's "Your job" row and the "Clock in / Clock out" row** (`clockTrkItem`, 18068) | Tracker app and HUD panel | Not lost: both stay on the HUD panel. Map takes only the four quick places |
| 9 | **Ship systems bars and "Around you" notes** at the foot of the News feed (13305 to 13311) | News feed | Decide. Default: keep them at the foot of Ship news, so tips `t:fault` and `t:dev101b` stay true |
| 10 | **The pinned memo on Home** ("Pin to Home", 13006 to 13007) | Memos and Home | Decide. It is not on the user's kept list for Home. Default that loses nothing: keep the one pinned line on Home under the outfit line. Otherwise remove the Pin button too, and say so |
| 11 | **Home lines not on the kept list**: the ship status line during a ship-wide event (12996); the activity line ("In the queue for the servery.", "<activity>: N min to go.", 12997); `Carrying: ...` (13000); the hover cart line with its next step (13001); `Your job: N of M parts fitted` (13002); `Settling in: N of M done.` (13005); `Ideas for tonight` (13008 to 13009, Days 1 to 14, evenings) | Home | Decide, line by line. Where each could live instead: ship status at the top of Today; Carrying and the cart line in Me under Carrying; job progress in Work (the Jobs page already says "Next step"); Settling in needs nothing (its tile is second); Ideas for tonight at the top of Today in the evening. The ship status line and the cart's next step are instructions, so they should not simply vanish |
| 12 | **Hobby guidance**: the lead-in (16180: "about 30 minutes for a good boost. Walk away to stop"), "Stand still or sit down to start one." (16182), and under each hobby you do not own how to get it (16183) | Hobbies | Carry over | Keep the sub-line under each row. The flat list mixes three kinds and should show it: Tiles opens a page; Read, Write, Play games and Watch a film start at once; Draw, Knit, Puzzle, Stars and Garden cannot be started from the device (information rows). Ten equal-looking buttons would mislead |
| 13 | **Roster's groups**: "People I know" (Friends, Acquaintances, Met with counts; "Met" lists people below acquaintance, whom Relationships does not show) and "Left the Dugnad"; and Relationships' "Moved on" list | Roster and Relationships | Settled in name (the two buttons are People I know and Full crew roster). Carry over: there are two different "people I know" lists today. Relationships' rows open what you know about someone (56569 to 56574); Roster's rows show where they are with Go there (13224 to 13229). The merged list must offer both on one person: what you know, Where are they / Go there, and Meet up. Keep the Met group, "Left the Dugnad" and "Moved on" |
| 14 | **Record's other parts**: reputation by department, "Known for", "What people said", ship-wide events lived through (`eventRecord`), the transfer offer and your answer (`endRecord`), "Appointments kept" (`apptRecord`), the "Free time" hobby summary (`hobbyWords`), and the heading line from `worksRecordHead` | Record | Carry over | Job list and `worksRecordHead` to Work; every other block to Me under My story. Give the two badges a home: reputation (55395) on Me, a job turned in (55872, 55876, 62924) on Work |
| 15 | **Calendar's morning badge and the quiet on-shift badge** (`DEV.notes.calendar`, 12360 and 12420) | Calendar tile | Carry over | Point both at the Today tile (through the parent map, or write `DEV.notes.schedule`) |

### F3. Oddities found on the way

- **Two appointment systems in one page.** The native one (`SHIP.device.appts`: New appointment, Invitations with Accept and Decline, Coming up with Cancel it, Earlier) and the second one (`apptViewX` / `apptActX`, 53607 to 53624, saved in `ship.apptx`: invitations with their own Accept and Decline, Booked, What for?). Today the second system's invitations are drawn first, with no heading, and its "Booked" list sits above the native "Coming up". Its bookings reach the Schedule as traditions (kind `appt-...`), the native ones as appointments. The redesign is the moment to draw **one** Invitations list and **one** Booked list from both. Keep both sets of verbs (`accept`, `decline`, `drop` and `x:yes`, `x:no`, `x:ask`): `appt_check.py` and `device_check.py` press them.
- **"Waiting" does not exist today.** When you ask someone, they answer at once (yes, a later time, or no: 13468 to 13483). Nothing waits. Recommended reading that changes no behaviour: "Waiting" = a draft where the person offered another time or only some can come (`apptDraft.later`, `apptDraft.some`), shown with its "OK, HH:MM" and "Just <names>" buttons. If nothing is waiting, the heading is not drawn.
- **Ship-booked appointments are already pre-accepted** (`apptAdd`, status yes, 13426) and already show in the Schedule; they have no Cancel button (13530). Nothing to build.
- **Schedule rows cannot be tapped today**, although the tip `t:a-sched` says "Tap an entry and the marker shows the way". Only the tracker does that (`trkTap`, 18095), and only for today: a row for tomorrow answers "That's tomorrow: track it on the day" (18094). Today's rows should reuse `trkTap` and that same answer for later days.
- **Hidden pages that are not among the tiles and simply stay hidden pages:** `boot`, `scanner`, `pipekit`, `oldcases`, `padsettings`. `faultnotes` is only registered if the Works tabs are missing, so in practice never; `controller_check.py` and `puzzle_check.py` still mention it 12 times.
- **The crew app is registered twice** (a shell at 13342, the real one at 56568).
- **Conditional parts:** Works (from Day 1's evening, 63053), Pockets (`TP997.n33`, 17168), Saves (save slots on, not `?nosave`, 13861). Work must look right before Works exists (Days 0 and 1: only "Your job"), Me with and without Pockets, Settings with and without Saves.
- **Unused words:** `content/banks/calendar.lines` (`cal.count`, `cal.one`, `cal.none`, `cal.same`, `cal.member`, `cal.title`) is baked in but nothing reads those keys. Free for Today to use, or delete.
- **A mismatch in the leave rule:** the tip says "by 08:30 that day" (`career.lines:11`), the code comment at 13029 says 07:30. Worth a look while the wording is open.
- **The Device button's badge and blinking light count unread mail only** (12798 to 12801), never the other apps' badges. Unchanged by the redesign unless asked.
- **Removed since the audit began (`5f7cc3eb`):** the HUD's Shadows and Crew buttons and Settings' "Jump to the Last Light" row. Nothing in this audit depends on them. The three check files changed with that commit (`cadet_test.py`, `controller_check.py`, `interactions_check.py`) have been re-counted in D.

---

## Recommended build order (for a builder working alone)

The principle: **add the new tiles on top of the old pages, never rename an id.** Each step leaves the game playable and the old checks mostly green, so a failure points at the step just taken. Bump the build number, add the build-table row and run the checks named after each step.

**Step 0. Two safety edits, no visible change.**
- Delete the dead `device.addSection('jobs', ...)` at 22175 (F1 item 5).
- Add the parent map (B7) as data only, and make `deviceBadge` (12487), the toast title (12891), `tileFor` / `pointApp` (13883, 13909) and the Back button (12895, 78849) read it. With every parent still empty, nothing changes.
- Must not break: every current check. Run `device_check.py`, `controller_check.py`, `arrows_pointer_check.py`.

**Step 1. Settings takes in Saves and Controller.** Hide the Saves tile (`hidden: () => true`, id kept), add a "Saves" button in Settings beside Export and Import (13624), parent `saves` and `padsettings` to `settings`.
- Must not break: the title screen's SAVES and SETTINGS buttons and the "OPEN ONCE YOUR DEVICE IS ISSUED" line (82059 to 82065); the title gate (12507); the short Settings list before the device is issued (13635); the controller landing on Back in Saves (78769); the ending opening Saves (81791); the pop-ups at 9956 and 9958 (reword: A rows 152, 153).
- Checks: `saves_check.py`, `title_check.py`, `ending_check.py`, `gfx_check.py`, `sound_check.py`, `controller_check.py`.

**Step 2. Free time and Me** (the two simplest hubs).
- Free time: one list (F2 row 12), `hobbies` and `tiles` become pages. Must not break: a Tiles game opening its board (`deviceShow('tiles')` at 61134, 61419, 61450), the controller's board mode (78925), the Hobby button on the main screen (`hobbyPick`, 16189), `hobbyStart` closing the device.
- Me: Needs first, drawn exactly as now (A row 130a), then Pockets, Carrying, My story. Must not break: the needs colours, icons, amber and blink (13541 must accept the Me id if the bars are drawn on Me's first screen); Eat and Drink in Pockets (17173, 17176); keepsakes.
- Checks: `tiles_check.py`, `player_check.py`, `clothes_check.py`, `device_check.py`.

**Step 3. Inbox and People.**
- Inbox: Mail (through the patched app, F1 item 6), Ship news, Notes. Must not break: the hand-over opening Zeke's Mail (`deviceShow('mail')`, 58789: it must land on that Mail, opened); Play on a recorded message; "Remember this" saving a note; "Mark all as read"; the Device button's mail badge and light.
- People: two buttons, People I know and Full crew roster (F2 row 13). Must not break: "Where are they?" and Go there (13211 to 13215), "Meet up" into the appointment form (56574, and the chat card at 56938), Maps handing a person to the roster (13129 to 13130), the new-tier badge (54917).
- Checks: `device_check.py`, `social_check.py`, `intro_check.py`, `frp_check.py`, `talk_check.py`.

**Step 4. Map.** Rename the title, add the four quick places from `TRK_PLACES` (18056 to 18058, 18691) at the top, hiding any a ship-wide event has closed (`eventClosed`, 18078).
- Must not break: "Pick on the map" from an appointment and its way back (`mapFor`, 13451, 13139 to 13144); the traced job's marks (13153); the controller's spoken deck names (79242); the HUD tracker panel (it reads the same `TRK_PLACES`).
- Checks: `device_check.py`, `interactions_check.py`, `appt_check.py`, `doornav_check.py`.

**Step 5. Work.** Your job (Jobs), the Works tabs, the job history. Open on Your job; before `SHIP.works` exists show only that.
- Must not break: every `worksTabShow` and `deviceDo({ app: 'works', do: 'tab' })` caller (63051, 66866, 70954); the pointers to Work log, Training, Fault notes and Team (18521 to 18535, 65943 to 65945, 72182 to 72184), now three steps deep; the seven urgent notices (toast title becomes "Work"); the Track button and `SHIP.player.track`; the scanner, pipe kit and old mysteries pages; the tab badges.
- Checks: `career_check.py` (it asserts `deviceApps().some(a => a.id === 'works')` at 415 and 422: change to the Work tile), `puzzle_check.py`, `mech_check.py`, `machine_check.py`, `promo_beats_check.py`, `promo_sight_check.py`, `arrows_pointer_check.py`, `controller_check.py`.

**Step 6. Today, and Welcome aboard.** The biggest step; do it last so everything it links to already exists.
- Today: the 7-day Schedule (rows lead the arrow through `trkTap`; reminder choice with three states; leave and clock-in at the foot; F2 rows 1 to 7 and 15), then Appointments as one list (F3). Remove the Calendar and tracker-app tiles (keep `calendar` registered as a hidden page until the checks are moved, then delete).
- Welcome aboard: rename, the new opening words (A row 58b), order just after Today.
- Must not break: heads-ups (12405 to 12445) and the strip's tap now opening Today (12454); the HUD tracker button and panel (18105 onwards; untouched); `SHIP.device.calendarRemind` exactly as saved; booking and cancelling leave (`careerBook`); every appointment verb; invitations' badge on the Today tile; the Settling-in list ticking and hiding itself; the boot screen.
- Checks: `device_check.py` (its Calendar, Schedule, Appointments and Settling-in parts need rewriting here), `appt_check.py`, `p926_check.py`, `leave_check.py`, `events_check.py`, `bigevents_check.py`, `interactions_check.py` (1100 to 1115 and 1466 to 1489 test the tracker *app*: move them to the HUD panel), `intro_check.py`, `day_check.py`.

**Step 7. Home, words and tips.**
- Home: keep the clock, season, now and next, Today aboard, the needs line and effect notes, the outfit line; split the needs line from the activity line (F1 item 15); apply the F2 rows 10 and 11 decisions (default: move, do not delete).
- All section A wording: `content/` first, then `python3 content_gen.py`, then the inline copies; `WEEK_MAIL` (48111) in step with `this-week-aboard.mail`.
- Tips: new ids for the new first-open tip and hub tips (C), the A19 device-tip marking, the `t:a-*` triggers.
- Must not break: tip lengths and bubble lengths (`lines_check.py`), `events_check.py`'s comparison of the week Mail, the hand-over scene's lines.
- Checks: `lines_check.py`, `events_check.py`, `intro_check.py`, `bubble_check.py`, `talk_check.py`.

**Step 8. Tidy and prove.** Delete pages nothing opens any more, update `design-doc.md` and `DEV_NOTES.md` (E), rebuild the test picker's maps (`plans/opt-cover/cov_run.sh`), take a new `cadet_test.py` baseline for the shots that show Home or an open device, then the full six-runner round.

Throughout: phone width first (a hub's row of part buttons must fit 320 px), no new draw calls (the device is all page elements), and an old save must load and show the same notes, appointments, reminder choices and tips seen as before (C).

---

## What this audit did not cover

- Nothing was run: no browser, no check, no screenshot. Every statement is from reading the files.
- The generated blocks (lines 23191 to 46564) were not read directly; their sources in `content/` were searched instead (829 files, by case-sensitive and case-insensitive patterns for the app names, "device", "app" and common phrasings). A line that refers to an app only by an unusual paraphrase could have been missed.
- `content/` comment lines and writers' notes were not listed one by one.
- The design was revised by the user after the brief (Welcome aboard, People's two buttons, the Needs colours, the Home lines); sections A, B, C, F and the build order have been brought up to it, section D's counts are unchanged by it.
- Check scripts were counted by pattern and sampled, not read end to end; the "150 to 190 real edits" figure is an estimate.
- `plans/` files were listed by search, not read.
- The layout of the nine new apps on a phone (how many rows of buttons fit) was not assessed.
- Whether crew stories and the second appointment system's bookings already reach the Schedule's own list in every case was read from the code paths named above, not tested.
