# Device redesign audit (22 apps to 9)

Read-only audit of `/home/user/u101` (build `0.99.101-review`, commit `1b0e1b36`). Nothing in the game, the content or the checks was changed, and no browser or check was run. Line numbers are for `starship-cadet.html` unless a file is named.

How to read the wording tables:
- **Must** = the text names an app that will no longer exist under that name, or tells the player to open it.
- **Optional** = the old word still reads sensibly if the new app keeps a part with that name (for example a "Mail" part inside Inbox, a "Roster" list inside People, a "Fault notes" tab inside Work).
- **Keep** = no change needed; listed so nobody has to re-check it.
- Words under `content/` are baked into the game by `content_gen.py` (generated blocks, lines 23190 to 46563). Edit the `content/` file and re-run it; the baked copy is not counted separately. Where the game file also carries an inline fallback copy of the same words, both are listed.
- Length rules respected in the suggestions: tips at most 200 characters, bubbles at most 60.

## Summary

| Section | What | Count |
|---|---|---|
| A | Player-facing wordings that must change | 81 (44 only in the game file, 37 in `content/`, of which about 12 also have an inline fallback copy in the game file) |
| A | Optional or doubtful wordings | 24 table rows, about 45 lines |
| B | Lines in the game file that name an app id | about 238 lines, 29 app ids |
| B | Of those, lines outside the apps' own pages that reach in by id (an estimate) | about 75 |
| C | Saved fields keyed by an app id | none (see C: the save needs no conversion) |
| D | Check-script lines that open, read or name a device app | 380 lines in 25 files (126 in `device_check.py`, 62 in `controller_check.py`) |
| D | Of those, lines likely to need a real edit | about 150 to 190 |
| E | Docs to update | 3 places in `design-doc.md`, 4 headings in `DEV_NOTES.md`, about 12 plan files |
| F | Features lost if built exactly as listed | 14 (listed in F2) |

Rough size: a large job, about the size of a deck. Six to nine build turns if the old app ids are kept as hidden pages behind the nine new tiles (recommended, see F1); noticeably more if the ids are renamed.

---

## G. Where can the player see the ship's traditions at a glance today?

Asked to be answered first. There are nine places; only the Calendar shows a whole week.

| # | Where | Exact text template | When it appears | Code |
|---|---|---|---|---|
| 1 | **Home page line** | `Today aboard` + (`, N traditions` when more than one) + `: ` + each as `<title> at HH:MM` or `<title> (on now, until HH:MM)`, joined by `, `, then `.` | Whenever the device is on Home and at least one of today's traditions has not ended. Example: "Today aboard, 2 traditions: Sunrise stretch at 06:30, Tiles night at 19:30." | 12994 |
| 2 | **Calendar app** (to be removed) | A row per day for 7 days: `<Today / Tomorrow / Weekday, Day N>` + ` · <weekday>` (first two days) + ` · N tradition(s)` + ` · <season> begins`; a time bar 06:00 to 24:00 with a block per tradition; then each tradition as `HH:MM  <title>` with sub-line `<where>` + ` · same time as <other>` + ` · reminder` / ` · no reminder` / ` · remind me, even on shift`, and a `Remind me` / `Don't` button | Always, the only week view. Each morning at 06:00 the Calendar tile gets a badge if anything is on today | 13041 to 13076, badge 12358 |
| 3 | **Schedule app** | Rows `HH:MM  <title>` with the place underneath, mixed in time order with meals, shift and appointments | Today and tomorrow only (another day only through Calendar's "See the day") | 13016 to 13032 |
| 4 | **Schedule tracker** (the HUD button's panel, and the app of the same name) | Under the heading `On and coming up`: `<title>` with `Now` or `HH:MM` and the place; tap for an arrow | The rest of today and tomorrow until noon | 18063 to 18079, 18152 |
| 5 | **Evening-before Mail** | Subject `Ship tradition: <name>, <Weekday> HH:MM` from the tradition's host; or, when several are on the next day, one Mail from `The Dugnad` with subject `Ship traditions tomorrow: <name> HH:MM; <name> HH:MM` | 18:00 the evening before each tradition (`EV_MAIL_AT = 1080`) | 48068 to 48088 |
| 6 | **Sunday week-ahead Mail** | Subject `This week aboard`, from Oduya. Body: an opening line, then for each day `<Weekday>` and `<trad>, HH:MM, <place>.` for the non-weekly ones and birthdays, then one closing line about the weekly ones | Sundays at 18:00, from the first Sunday a full week after you arrive | 48106 to 48135, words in `content/traditions/this-week-aboard.mail` |
| 7 | **News feed posts** | `Today aboard: <name> at HH:MM.` (source "Traditions", at most two) and a bank line the evening before | 06:00 for today's, 18:00 for tomorrow's | 14566 to 14572 |
| 8 | **Heads-up strip** on the main screen | `<title> starts in N min` with the place and a `Go there` button, then `<title> is starting` | 15, 30 or 60 minutes before (the setting), and at the start; a quiet Calendar badge instead while on shift | 12403 to 12443 |
| 9 | **"Ideas for tonight"** on Home | `Ideas for tonight` then `<trad> at <time>.` | 17:00 to 23:00 on Days 1 to 14 | 16162 to 16166 |

Also: the tip `t:eve-trad` on Day 3's evening ("Several traditions on tonight ... Pick one in the Calendar.", 14415) and Zeke's lines point at the Calendar.

**What this means for the redesign:** with the Calendar gone, the new Today "Schedule" (a row of 7 days) becomes the only week view, so it has to carry the count per day and the per-tradition reminder switch. If the Home page also drops "other status lines", places 1 and 9 go too, and the at-a-glance answer for *today* becomes: open Today, or tap the HUD tracker.

---

## A. Player-facing wording, grouped by old app

### A1. The first-open tip, the boot screen and Zeke's hand-over (name several apps at once)

| # | Where | Current text | Names | Need | Suggested text |
|---|---|---|---|---|---|
| 1 | 12513 (tip id `device`) | Your device: Schedule and Calendar for your day, Maps to find your way, Jobs to track your work, Mail and Memos, Needs for how you feel. | Schedule, Calendar, Maps, Jobs, Mail, Memos, Needs | Must | Your device: Today for your day, Map to find your way, Work for your jobs, Inbox for mail and news, Me for how you feel. |
| 2 | 12951 (boot screen) | Your day, your mail, the ship and its people, in one place. Settling in lists what to learn this week. | Settling in | Must | Your day, your mail, the ship and its people, in one place. Today has a Settling in list of what to learn this week. |
| 3 | `content/lines/torres-zeke.lines:966` (flag `walk.hand`); inline copy 58730 | Mail, Schedule, the Map, your Needs. The lot. Don't lose it. | Mail, Schedule, Map, Needs | Must | Today, the Map, your Inbox. The lot. Don't lose it. |
| 4 | `content/meetings/introDevice.meet:10` | torres-zeke: Mail, Schedule, the Map, your Needs. The lot. Don't lose it. | same | Must | Today, the Map, your Inbox. The lot. Don't lose it. |
| 5 | `content/meetings/introDevice.meet:7` (gist); inline copy 58510 | Torres handed you your device: Mail, your Schedule, the Map and your Needs. | same | Must | Torres handed you your device: Today, the Map, your Inbox and Me. |
| 6 | 58982 (old stand-in script) | And this is yours: your device. Schedule, the Map, Mail, the lot. Don't lose it. | Schedule, Map, Mail | Must | And this is yours: your device. Today, the Map, your Inbox, the lot. Don't lose it. |
| 7 | `content/lines/torres-zeke.lines:873` (`mail.zeke.cabin`, a Mail body) | Everything I didn't say \| Your device has the lot: Mail, Schedule, Calendar, the Map and your Needs. Breakfast's from seven ... | Mail, Schedule, Calendar, Map, Needs | Must | Everything I didn't say \| Your device has the lot: Today, the Map, your Inbox and Me. Breakfast's from seven ... (rest unchanged) |
| 8 | `content/lines/torres-zeke.lines:768` (flag `walk.follow.25`) | Your device has the lot. Jobs, Mail, Calendar, people. | Jobs, Mail, Calendar | Must | Your device has the lot. Today, Work, Inbox, People. |
| 9 | `content/lines/torres-zeke.lines:969`; inline 58731 | The Roster's in there. Every name aboard. Mine's best. | Roster | Optional | People's in there. Every name aboard. Mine's best. |
| 10 | 14405 (tip `t:devwork`) and `content/banks/tips.lines:35` (`tip.device`) | While a long job's bar fills, you can open your device: check your Schedule, Mail or Schedule tracker. The work carries on. | Schedule, Mail, Schedule tracker app | Must | While a long job's bar fills, you can open your device: check Today or your Inbox. The work carries on. |
| 11 | `content/banks/tips.lines:63` (`tip.devjob97`); inline 60015 | This one takes a while. Good time to open your device and see what it can do. | none | Keep | |

### A2. Schedule (the app) to Today

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 12 | 14419 (tip `t:a-sched`, shown on first opening the app) | Your day at a glance: meals, your shift, anything booked. Tap an entry and the marker shows the way. | Must (and its trigger, see B) | Today: your day and the week ahead. Tap a row and the arrow shows the way. Appointments are here too. |
| 13 | `content/banks/career.lines:11` (`career.tip.leave`) | Need a day? Book leave in Schedule on your device, by 08:30 that day at the latest. | Must | Need a day? Book leave in Today on your device, at the foot of the Schedule, by 08:30 that day at the latest. |
| 14 | 56086 (chat answer) | Check the Schedule on your device. There's always something. | Must | Check Today on your device. There's always something. |
| 15 | 13652 (Settings) | Heads-ups before things on your Schedule start (your appointments always remind you) | Optional (Schedule is still the name of the part) | Heads-ups before things in Today start (your appointments always remind you) |
| 16 | `content/banks/tips.lines:26` (`tip.d1.trk.3`); inline 60006 | A heads-up appears 15 minutes before each thing on your Schedule. You can change how early, or switch heads-ups off, in Settings on your device. | Keep | |
| 17 | 13022 button | Back to today | Keep or drop with the 7-day row | |
| 18 | 13029 button | Take this day as leave (N left) / Cancel this leave | Keep (moves to the foot of Today) | |
| 19 | 13027 line | Clocked in HH:MM · out HH:MM | Keep (moves to the foot of Today) | |
| 20 | `content/meetings/careerChief.meet:23` | Need a day? Book leave on your device. | Keep | |
| 21 | `content/meetings/introSoloJob.meet:14` | Progress talks: any time. Book one on your device. I'll keep it. | Keep | |

### A3. Calendar to Today

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 22 | 14412 (tip `t:offshift`) and `content/banks/hobby.lines:120` (`tip.offshift`) | Off shift. Your evening is yours: call home from the booths on Deck 3, go to a ship tradition (Calendar), talk a while with someone, or try a hobby. | Must | ... go to a ship tradition (Today), talk a while with someone, or try a hobby. |
| 23 | 14415 (tip `t:eve-trad`) | Several traditions on tonight, and you can't go to them all. Pick one in the Calendar. | Must | Several traditions on tonight, and you can't go to them all. Pick one in Today. |
| 24 | `content/banks/hobby.lines:129` (`tip.eve.trad`) | {n} traditions on tonight. You can't go to them all, so pick one. They're on your Calendar. | Must | {n} traditions on tonight. You can't go to them all, so pick one. They're in Today on your device. |
| 25 | 14420 (tip `t:a-cal`) | The weeks ahead: days off, traditions, birthdays and appointments. | Must (the app is gone: drop, or fold into #12) | (dropped) |
| 26 | `content/banks/tips.lines:108` (`tip.wait101.d`); inline 60748 | Another long job. Your device is in your pocket: look through the Calendar for what is on this week, or catch up on your Mail. | Must | Another long job. Your device is in your pocket: look through Today for what is on this week, or catch up on your Inbox. |
| 27 | `content/lines/torres-zeke.lines:758` (flag `walk.follow.20`) | Always something on in the evening. Check your Calendar. | Must | Always something on in the evening. Check Today. |
| 28 | `content/banks/one-week-aboard.lines:29` (`week1.zeke.trad.none`) | No traditions yet? Check your Calendar. There's one most evenings. Drag me along. | Must | No traditions yet? Check Today. There's one most evenings. Drag me along. |
| 29 | `content/traditions/this-week-aboard.mail:29` and the inline copy `WEEK_MAIL` at 48110 (events_check compares the two) | The week ahead, all in one place. Mark the ones you like on your Calendar. | Must | The week ahead, all in one place. Set a reminder for the ones you like in Today. |
| 30 | same file `:52`, and 48110 | And all the usual weekly ones: the Calendar has them. | Must | And all the usual weekly ones: Today has them. |
| 31 | same file `:53`, and 48110 | Plus the usual weekly ones. They're on your Calendar. | Must | Plus the usual weekly ones. They're in Today. |
| 32 | same file `:57`, and 48110 | A quiet week: just the usual weekly ones, on your Calendar. | Must | A quiet week: just the usual weekly ones, in Today. |
| 33 | `content/meetings/train.m3d.calder.meet:9` | It rotates. Fire, pressure, power. Your Calendar says which. | Must | It rotates. Fire, pressure, power. Today says which. |
| 34 | 13056 buttons | See the day / Make an appointment | Must (the buttons go; their jobs move into Today's day rows) | |
| 35 | 13072 heading | Heads-ups before things start (also in Settings) | Must (decide: keep the switch in Today, or Settings only) | Heads-ups before things start (also in Settings) |
| 36 | 13055 sub-line | Tap to plan this day | Must | Tap to see this day |
| 37 | 13065 to 13066 | reminder / no reminder / remind me, even on shift; buttons Remind me / Don't / Don't remind me | Keep (moves to Today; note it is three states, not an on/off switch) | |
| 38 | Toast title "Calendar" (built from the app's title at 12890) for the notices sent by 53271, 68303, 81445 | Calendar | Must (the title becomes whatever app the notice is sent to) | Today |
| 39 | `content/traditions/rec-chiefs-talk.trad:35` (crew chatter) | Chiefs' talks every two weeks. I've marked mine on the Calendar. | Optional | Chiefs' talks every two weeks. I've set a reminder for mine. |
| 40 | `content/lines/vance.lines:82`, `content/lines/rina.lines:194`, `content/arcs/rina.arc:54` | "Put it in your calendar." / "still in the calendar" / "It's in the calendar." | Doubtful: lower-case, ordinary word. Keep | |
| 41 | 5745, 7459 | Calendar (a paper wall calendar you can look at) | Keep (an object in the world, not the app) | |

### A4. Schedule tracker app (removed; the HUD button and panel stay)

Every tip that says "the target button under your needs" or "the glowing button" is about the HUD button and stays true. Only texts that send the player to the device for it need a change.

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 42 | 14405 / `tips.lines:35` | (see #10: "... or Schedule tracker") | Must | (see #10) |
| 43 | 18632 (`career.tip.clock.first`, inline only: no key in `content/`) | Clock in first: the time clock's in the Works bay, by the tea corner. Your shift starts at 09:00; Tracked shows you the way. | Must (old name "Tracked") | ... Your shift starts at 09:00; the Schedule tracker shows you the way. |
| 44 | 76798 (lift panel tag in Dev mode's deck list) | → Tracked | Optional (16797 already says "→ Schedule tracker") | → Schedule tracker |
| 45 | `content/meetings/firstLightCocoa.meet:17` | Track what matters. Tap it on your device and an arrow takes you there. Saved me years. | Keep (true of Today's rows) | |
| 46 | 17779 | Track it on your device; the marker shows the way. | Keep (the Track button moves to Work) | |
| 47 | `tips.lines:13, 17, 22, 24, 49, 52, 57, 67`; `tp997.lines:11`; inline 59994 to 60013, 17133; 68555; 331, 333 (HUD button and panel); 16797; 79109 (controller: "Schedule tracker") | all name the HUD tracker | Keep | |
| 48 | 18155 (app view) | Tap one to follow the arrow there. Tap it again to stop. | Keep (same words on the HUD panel, 333) | |

### A5. Appointments to Today (its "Appointments" part)

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 49 | `content/banks/tips.lines:99` (`tip.dev101.d`); inline 60741 | Enjoy someone's company? In Appointments on your device you can ask them to meet up: pick who, when and where, and they will tell you if they can make it. | Must | Enjoy someone's company? In Today on your device, under Appointments, you can ask them to meet up: pick who, when and where, and they will say if they can make it. |
| 50 | 55473 (a crew invitation, said as a bubble) | <name> tonight. Come with me? It's in your Appointments. | Must | <name> tonight. Come with me? It's in Today. |
| 51 | 56938 (fallback when the device has no such app) | Appointments come with the new device. Soon. | Doubtful: can no longer be reached. Keep or delete | |
| 52 | 13518, 13515 | New appointment (button and page title) | Keep | |
| 53 | 13522, 13527, 13531; 53613, 53615 | Invitations / Coming up / Earlier (native list); Booked / What for? (the second system) | Must: the agreed new headings are Invitations, Waiting, Booked, Earlier. "Coming up" becomes "Booked"; "What for?" has no home in the approved list (see F2) | |
| 54 | 13509 button | Pick on the map | Keep (jumps to Map and back) | |
| 55 | 13529 button | Cancel it | Keep | |
| 56 | 53603 (heading inside Record) | Appointments kept | Keep (moves to Me, "My story") | |
| 57 | Badge notices 53541, 53693, 55246, 55567 | "<name> has invited you: <title>." / "Cruz will meet you at your bed: ..." / "<name> has invited you (along)." / "<name> is coming over at HH:MM." | Keep the words; they are badge-only today (no toast) | |

### A6. Settling in to Today

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 58 | 12951 | (see #2) | Must | (see #2) |
| 59 | `content/banks/news.lines:353` (`news.notice`) | Settling in? Your device has a Settling-in list. Tick things off at your own pace. | Optional | Settling in? Today on your device has a Settling-in list. Tick things off at your own pace. |
| 60 | 13004 (Home line) | Settling in: N of M done. | Decide (a Home status line that "may go") | |
| 61 | 12978, 12984 | "N of M done. Nothing here is required: people will show you as the week goes on." / "I know my way around" / "Tap again to end the welcome" | Keep | |
| 62 | 12972 (toast, title from the app) | Settling in: Follow the marker: <label>. | Keep the words; the title becomes "Today" | |

### A7. Jobs to Work

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 63 | `content/lines/torres-zeke.lines:189` (flag `walk.job.take`) | That one's ours. It's on your device now, under Jobs. | Must | That one's ours. It's on your device now, under Work. |
| 64 | 58586 (inline stand-in) | That one's ours. Lamp junction on Four. Your device has it under Jobs. | Must | That one's ours. Lamp junction on Four. Your device has it under Work. |
| 65 | 56934 (chat, after you accept a favour) | (It's in your Jobs.) | Must | (It's in Work on your device.) |
| 66 | 14422 (tip `t:a-jobs`) | Your job and its steps. The board in the Works bay has the rest. | Must (trigger; the words can stay as Work's first-open tip) | Work: your job and its steps, your training and your log. The board in the Works bay has the rest. |
| 67 | 13106, 13113 | "You take jobs at the job board ..." / "Nothing on the board. Enjoy it while it lasts." / buttons Track, Tracking, Show me the board | Keep | |
| 68 | 14693 (welcome text) | take jobs from the job board in the Works bay on Deck 5 (your device keeps track of them) ... | Keep | |

### A8. Works (the app and its tabs) to Work

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 69 | `content/works/works.lines:6` (`works.app.title`: the tile, the page title and the title of the "Works reputation" toasts at 18533, 18536) | Works | Must | Work |
| 70 | 18520 (pointer label on the tile) | Your Works app | Must | Work |
| 71 | 65944 (`case.point.app`, inline only) | Works: a head-scratcher | Must | Work: a head-scratcher |
| 72 | `content/works/m18.lines:80` (`sd.needbook`) | This needs the power off. Book a shutdown first: Works app, Shutdowns. | Must | This needs the power off. Book a shutdown first: Work, Shutdowns. |
| 73 | `content/works/m18.lines:113` (`m18.trained`) | Shutdowns: you can book them now. Works app, Shutdowns tab. | Must | Shutdowns: you can book them now. Work, Shutdowns tab. |
| 74 | `content/meetings/train.m18.calder.meet:10` | Your device. Works app. There's a new tab now. Shutdowns. | Must | Your device. Work. There's a new tab now. Shutdowns. |
| 75 | `content/works/m24.lines:9` | Tonight you lead the coil swap. Pick your team: Works, the Team tab. | Must | Tonight you lead the coil swap. Pick your team: Work, the Team tab. |
| 76 | 72509 (`end.page.notice`, inline only) | A last page in the Works app: your four weeks. | Must | A last page in Work: your four weeks. |
| 77 | 17841 (`case.goal.call`, inline only; an arrow label) | Make your next call in Fault notes (your device) | Optional | Make your next call in Fault notes (Work, on your device) |
| 78 | `content/meetings/train.p3.calder.meet:11`, `train.p3.halloran-emeka.meet:10`, `train.p3.torres-zeke.meet:9` | Open Fault notes. Three suspects. ... | Optional (true if the tab keeps its name) | |
| 79 | `content/works/cases.lines:143` | Taken. It's in your Fault notes, under the Chief's. | Optional | |
| 80 | 65318, 65373, 66877 | "... Fault notes has the suspects." / "... on Fault notes." / "Fault notes: your first head-scratcher" | Optional | |
| 81 | Tab titles: `works.lines:8, 10, 12` (Training, Work log, Tools), `cases.lines:6` (Fault notes), `m18.lines:22` (Shutdowns), `m24.lines:74` (Team), 72615 (Your career), 82008 (Home, the ending) | | Keep | |

### A9. Record to Work (job history) and Me ("My story")

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 82 | `content/lines/torres-zeke.lines:214` (flag `walk.job.turnin`) | Have a look. Device, then Record. It's under Reputation. | Must | Have a look. Device, then Me. It's under Reputation. |
| 83 | `content/lines/torres-zeke.lines:770` | Your Record keeps what you've done. It adds up, honestly. | Must | Your Work log keeps what you've done. It adds up, honestly. |
| 84 | 58591 (inline stand-in) | Your first one in the Record. Right: lunch, then you lead. | Must | Your first one in the log. Right: lunch, then you lead. |
| 85 | `content/meetings/introSoloJob.meet:13`; inline 59001 | Every job you finish goes in your Record. So does every job you leave half done. I read the Record. | Optional ("your record" also works as an ordinary word) | Every job you finish goes in your log. So does every job you leave half done. I read the log. |
| 86 | `content/meetings/introSoloJob.meet:8` (gist) | ... Every job goes in your Record. Book a progress talk any time. | Optional | ... Every job goes in your Work log. ... |
| 87 | 58668 (Calder's Mail) | Everything on your list, done. Noted on your Record. | Doubtful: reads as the ordinary word. Keep | |
| 88 | `content/banks/event-ionStorm.lines:63`, `event-veyliVessel.lines:467`, `content/meetings/careerCaptain.meet:6, 10`, `content/ending/offer.lines:30` | "noted on your record" / "It goes on your record today." / "Your record went a long way up." | Doubtful: lower-case, ordinary word. Keep | |
| 89 | 13317 to 13318 (page words) | Works technician, tier N. / Jobs on the recent record: N. / No jobs on your record yet. Take one at the job board in the Works bay. | Keep (move with the job list into Work) | |
| 90 | 13322 to 13329 | Reputation / Known for: ... / What people said / "The Chief's view and your road to certification will show here." | Keep (move into Me) | |
| 91 | 55394 (badge notice) | Reputation: <Dept>, <word>. | Keep; decide which tile gets the badge | |

### A10. Relationships (tile "People") and Roster to People

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 92 | `content/banks/tips.lines:97` (`tip.dev101.c`); inline 60740 | Relationships on your device remembers everyone you have met and what you have learned about them. Tap a name, then Where are they? to go and find them. | Must | People on your device remembers everyone you have met and what you have learned about them. Tap a name, then Where are they? to go and find them. |
| 93 | `content/banks/tips.lines:106` (`tip.wait101.c`); inline 60747 | Plenty of time on this job. A good moment to open Relationships on your device and read up on the people you have met. | Must | Plenty of time on this job. A good moment to open People on your device and read up on those you have met. |
| 94 | 56567, 56575, 13341 (page title) | Relationships | Must | People |
| 95 | 14423 (tip `t:a-crew`) | Everyone you've met, and how well you know them. | Must (trigger; words can stay) | People: everyone you've met and how well you know them, and the whole crew list. |
| 96 | `content/lines/torres-zeke.lines:612` | I'm on Deck 6 all morning. Find me on the Roster. | Optional | I'm on Deck 6 all morning. Find me under People. |
| 97 | `content/lines/torres-zeke.lines:614` | Stuck? Tap my name on the Roster. I'll come up. | Optional | Stuck? Tap my name in People. I'll come up. |
| 98 | `content/lines/torres-zeke.lines:917`; `content/works/step3.lines:232, 245`; inline 65854, 65857 | "And check they were in. The Roster knows." / "The Roster knows which." / "Then check the Roster: were they?" / "the Roster says where people really were" | Optional (fine if the full crew list inside People is still headed "Roster") | "... People knows." / "... check People: were they?" |
| 99 | 56573 buttons | Where are they? / Meet up / Back | Keep (Where are they? now stays inside People; Meet up jumps to Today) | |
| 100 | 13232 to 13233 (`roster.tab.all`, `roster.tab.known` in `content/banks/talk.lines:174, 177`) | Everyone / People I know | Must decide: "People I know" duplicates the Relationships list once the two are one app | |
| 101 | 13213 (toast, title from the app) | Roster: Follow the marker to <room>. | Keep the words; the title becomes "People" | |
| 102 | `content/lines/vance.lines:99, 239, 376` | "That's on the roster" (birthdays) | Doubtful: lower-case, the ship's roster. Keep | |

### A11. Maps to Map

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 103 | 14427 (tip `t:lift`) | Seven decks, one lift. Maps on your device shows where you are and what's on every deck. | Must | Seven decks, one lift. The Map on your device shows where you are and what's on every deck. |
| 104 | 14421 (tip `t:a-maps`) | Every deck, room by room. Tap a room to put the marker on it. | Must (trigger; words can stay) | Every deck, room by room. Tap a room to put the marker on it. Quick places are at the top. |
| 105 | 13096 (`trace.how`, inline only) | Find where it starts: tap the machines on {line} with the pipe kit to read the flow. The Maps app marks them. | Must | ... The Map on your device marks them. |
| 106 | `content/meetings/train.m9.calder.meet:12` | Open your Maps. The water line. Recycler to pumps to valves to your shower. | Must | Open your Map. The water line. Recycler to pumps to valves to your shower. |
| 107 | 13125, 13175 (page title) | Maps | Must | Map |
| 108 | 13135 (toast, title from the app) | Maps: Follow the marker to the <room>. | Keep the words; title becomes "Map" | |
| 109 | 18055 to 18057, 18684 (the tracker's Places) | The job board / Your bunk / The call booths / Nearest bathroom | Keep (also shown in Map) | |

### A12. Mail, News feed and Memos to Inbox

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 110 | 14439 (tip `t:mail`) | New mail. Read it in Mail on your device. Ship traditions are announced the evening before. | Must | New mail. Read it in your Inbox on your device. Ship traditions are announced the evening before. |
| 111 | `content/banks/tips.lines:95` (`tip.dev101.b`); inline 60739 | Wondering what everyone is up to? News feed on your device has posts from all around the ship, galley to bridge, and shows how her systems are holding up. | Must | Wondering what everyone is up to? Ship news, in your Inbox, has posts from all around the ship, galley to bridge, and shows how her systems are holding up. |
| 112 | `content/banks/tips.lines:102` (`tip.wait101.a`); inline 60745 | This job takes a while. No need to stand and wait: open your device and see what is new in the News feed. The work carries on. | Must | This job takes a while. No need to stand and wait: open your device and see what is new in Ship news. The work carries on. |
| 113 | 14432 (tip `t:fault`) | A blinking light means a machine is struggling. Faults become jobs on the Works board. The News feed on your device shows how she's holding up. | Must | ... Ship news, in your Inbox, shows how she's holding up. |
| 114 | 13589 (toast after "Remember this", title from the app "Memos") | Saved to your memos. | Must | Saved to your notes. |
| 115 | 13280 | No memos yet. Write one, or tap "Remember this" on a message. | Must | No notes yet. Write one, or tap "Remember this" on a message. |
| 116 | 13277, 13279 | New memo (page title and button) | Must | New note |
| 117 | 13285 button | Pin to Home / Unpin | Keep, but only if Home keeps the pinned line (see F2) | |
| 118 | 13298, 13311 (page title) | News feed | Must | Ship news |
| 119 | 13303 | No news yet. Posts from around the ship turn up here through the day. | Keep | |
| 120 | `content/banks/fridays.lines:11` (`fri.missed`); inline 54655 | You missed the Captain's address. Her words are in your Mail. | Optional | You missed the Captain's address. Her words are in your Inbox. |
| 121 | `content/banks/event-ionStorm.lines:56` | ... There's a commendation in your Mail. | Optional | ... There's a commendation in your Inbox. |
| 122 | `content/banks/talk.lines:364`; `content/talkpack/pool-news.talk:113`; `content/themes/family.arc:12` | "Check your Mail." / "Do you keep up with your Mail?" / "I keep checking my Mail." | Optional (mail as a thing; reads fine) | |
| 123 | 14685 (toast) | N new messages. Open your device to read them. | Keep | |
| 124 | 13600 button | Remember this | Keep | |
| 125 | 14111 (`tp997.mail.all`) | Mark all as read | Keep (but see F1 item 6: it is patched onto the app by id) | |
| 126 | `content/addresses/friday-d5.address:19`, `friday-d12.address:26`, postcard-night lines, `content/banks/career.lines:155` | "They get this by Mail" / "outside Mail" / "the mail run" / "Proper Mail." | Doubtful: the ship's mail service. Keep | |

### A13. Needs, Pockets and Wallet to Me

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 127 | 14450 (tip `t:bonus`) | Needs kept high give bonuses: well rested, you work faster. The Needs app shows what's helping and what isn't. | Must | Needs kept high give bonuses: well rested, you work faster. Me, on your device, shows what's helping and what isn't. |
| 128 | `content/meetings/introHealth.meet:10` | Needs. Food, energy, hygiene, social, fitness, bathroom. They're on your device, in the Needs app. | Must | Needs. Food, energy, hygiene, social, fitness, bathroom. They're on your device, under Me. |
| 129 | `content/meetings/introHealth.meet:7` (gist) | Rina's health check: your six needs are in the Needs app. ... | Must | Rina's health check: your six needs are under Me on your device. ... |
| 130 | 14424 (tip `t:a-needs`) | What each need is doing for you right now: ▲ helping, ▼ holding you back. | Must (trigger; words can stay) | |
| 131 | `content/banks/tp997.lines:51` (`tp997.pockets.paid`); inline 17152 | You pay {n} credits for {item}. It's in your Pockets, on your device, for later. / ... open Pockets on your device to have it when you like. | Must | You pay {n} credits for {item}. It's in your pockets: open Me on your device to have it when you like. |
| 132 | `content/banks/tp997.lines:27` (`tp997.pockets.title`: page title and toast title) | Pockets | Keep as the name of the part inside Me | |
| 133 | `content/lines/ishikawa-orla.lines:194` (flag `beat.d3-store.2`) | It's all credits. Your wallet's on your device. | Must | It's all credits. They're on your device, under Me. |
| 134 | `content/lines/ishikawa-orla.lines:21` | Wallet there, tap here. That's all. I'll show you again if you like. I don't mind. | Optional | Device there, tap here. That's all. I'll show you again if you like. I don't mind. |
| 135 | 13661, 13668 (page title) | Wallet | Must | Carrying |
| 136 | 13663 | N credits. In your locker: ... / Your locker is empty. | Keep | |
| 137 | `tips.lines:60, 90` (`tip.need97`, `tip.needs101`); 15365, 16392, 60147, 60177 | "Tap Needs to open the list ..." / "your Needs panel ..." | Keep (the HUD needs panel, not the app) | |
| 138 | 330, 15318 (the Device button's screen-reader label) | Your device: the time and your needs | Keep | |

### A14. Hobbies and Tiles to Free time

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 139 | 14259 (need warning) | You're restless. Try a hobby (the Hobbies app on your device), a tradition, or a game of Tiles. | Must | You're restless. Try a hobby (Free time on your device), a tradition, or a game of Tiles. |
| 140 | 14414 (tip `t:eve-hobby`) | Hobbies fill your Leisure. Open Hobbies on your device to read, write, play a game or watch a film, anywhere you sit or stand still. | Must | Hobbies fill your Leisure. Open Free time on your device to read, write, play a game or watch a film, anywhere you sit or stand still. |
| 141 | 16170 (`ideas.hobby` fallback; the baked key `hobby.lines:144` says "Try a hobby: {hobby}") | Try {hobby}: open Hobbies on your device. | Must (fallback only) | Try {hobby}: open Free time on your device. |
| 142 | `content/banks/tips.lines:93` (`tip.dev101.a`); inline 60738 | Your device is good company, too. Open Music to choose what plays as you go about your day, or Hobbies to read a few pages or watch a film in a quiet moment. | Must | Your device is good company, too. Open Music to choose what plays as you go about your day, or Free time to read a few pages or watch a film in a quiet moment. |
| 143 | 14418 (tip `t:a-hobbies`) and `content/banks/hobby.lines:117` (`tip.hobby`) | Hobbies fill your Leisure. Read, write, play games or watch a film on your device anywhere. Drawing, knitting and puzzles need supplies from the crew store on Deck 3; Zeke might teach you to knit. | Must (trigger; the words stay true) | |
| 144 | 16176, 16184 (page title), 16186 (toast title) | Hobbies / Hobbies: Stand still or sit down first. | Must | Free time |
| 145 | 16179 (page lead-in) | Hobbies fill your Leisure: about 30 minutes for a good boost. Walk away to stop; you keep what you got. | Decide: "heading removed" should not remove this explanation | |
| 146 | 16183 heading | With your own things | Must (flat list: heading goes) | |
| 147 | 14308 | All work lately. Try a hobby on your device, go to a tradition, or play a game of Tiles. | Keep | |
| 148 | `content/banks/hobby.lines:126` | Try a hobby tonight: your device has Read, Write, Play games and Watch a film. ... | Keep | |
| 149 | 61333 onwards (Tiles page), 61418 (toast "Tiles: Your game with <name> is waiting. ...") | Tiles | Keep | |

### A15. Music (stays)

| # | Where | Current text | Need |
|---|---|---|---|
| 150 | `tips.lines:93, 104`; 60738, 60746 | "Open Music ..." / "open Music on your device and pick something to work to." | Keep |
| 151 | 81155 to 81164 | Music is off / Volume / What plays / Ship schedule / Choose a track / "Sound is off in Settings." | Keep |

### A16. Settings, Saves and Controller

| # | Where | Current text | Need | Suggested text |
|---|---|---|---|---|
| 152 | 9954 (pop-up) | A new game has started instead. The old save is kept: open your device, then Saves, to download it. | Must | ... open your device, then Settings, then Saves, to download it. |
| 153 | 9956 (pop-up) | The game can't save in this browser right now (its storage is full or switched off). To keep your game, open your device, then Saves, then Download my save. | Must | ... open your device, then Settings, then Saves, then Download my save. |
| 154 | 82095 (title screen; built from the app id in capitals) | > SAVES OPEN ONCE YOUR DEVICE IS ISSUED / > SETTINGS OPEN ONCE YOUR DEVICE IS ISSUED | Keep while the page id stays `saves` (see F1) | |
| 155 | title buttons (`tiSaves`, `tiSet`) | SAVES / SETTINGS | Keep | |
| 156 | 13622 | Your save: export it to a file to keep it or move it to another phone or a new version, and import it again from there. (buttons Export my save / Import a save) | Keep; add a "Saves" button beside them now that the tile is gone | |
| 157 | 13640 | The rest of the settings are on your device, once you have it aboard. | Keep | |
| 158 | 14441 (tip `t:headsup`) | Heads-ups tell you what's coming. Set how early, or turn them off, in your device's Settings. | Keep | |
| 159 | `tips.lines:26, 52, 67` | "... in Settings on your device." | Keep | |
| 160 | 79161 | Controller / Controller settings (button, shown once a controller has been seen) | Keep | |
| 161 | 13856 | With a controller: Download and Load open your phone's or browser's own screens, which may need a tap. | Keep | |
| 162 | 81762 (`end.saves.btn`) | Go back to before the goodbye | Keep | |

### A17. Home page and shell

| # | Where | Current text | Need |
|---|---|---|---|
| 163 | 339, 12810 | Your device (heading on Home) | Keep |
| 164 | 340 | Back / Home / Close (screen-reader labels "Back", "Home screen", "Close your device") | Keep; decide what Back does on a sub-page (F1 item 4) |
| 165 | 13907, 13909 (pointer labels) | Open your device / Back to your apps | Keep |
| 166 | 12819 (each tile's screen-reader label) | "<title>, N new" | Keep (follows the new titles automatically) |
| 167 | 12989 to 13008 (Home lines) | clock; `Season: <name>, week N of 13.`; the outfit line; now and next; `Today aboard ...`; the ship status line; the activity or needs line; `Carrying: ...`; the hover cart line; `Your job: N of M parts fitted ...`; up to two need notes; `Settling in: N of M done.`; the pinned memo; `Ideas for tonight` | Decide line by line (F2) |
| 168 | 15313 (toasts) | "No device yet: Torres hands you your device at your bunk, Bunk 1 on Deck 4." / "Your device: One moment: Zeke is still handing it over." | Keep |
| 169 | 58715 | He hands you your device. It's yours now: tap it any time. | Keep |

### A18. For the developer only (Dev mode panel; not seen by players)

77200, 77245, 77450, 77482, 77732 to 77735, 78233, 78284 mention "Mail", "the Settling-in list" and "the Works app's history". Update 77735 ("the Works app's history") to "Work's history" for tidiness; the rest read fine.

**Counts for A:** Must = 81 distinct wordings (rows 1 to 8, 10, 12 to 14, 22 to 36, 38, 43, 49, 50, 53, 63 to 66, 69 to 76, 82 to 84, 92 to 95, 100, 103 to 107, 110 to 116, 118, 127 to 131, 133, 135, 139 to 144, 146, 152, 153; rows 42 and 58 repeat rows 10 and 2). 37 of them live in `content/` (about 12 of those also have an inline fallback copy in the game file, to change in step); 44 are only in the game file. Optional or doubtful = 24 rows (9, 15, 39, 40, 44, 51, 59, 77 to 80, 85 to 88, 96 to 98, 102, 120 to 122, 126, 134), about 45 lines in all.

---

## B. Code that depends on app ids

The registry: `DEVICE_APPS` (12220), `deviceApp()` (12457), `deviceDo()` (12462), `deviceNotify()` (12476), `deviceShow()` (12504), the home grid (12814 to 12823, each tile `button.app[data-app=<id>]`), the shim `device.addSection/open/show` (12933 to 12945).

### B1. The 29 registered ids

| id | Title (tile) | Order | Line | Hidden when | New home |
|---|---|---|---|---|---|
| boot | Crew device | -1 | 12948 | always (first switch-on only) | stays a hidden page |
| home | Home | 0 | 12988 | not a tile | Home |
| tracked | Schedule tracker | 1 | 18152 | never | removed (HUD panel stays) |
| settle | Settling in (Settling) | 5 | 12966 | no intro, or list all done | Today |
| schedule | Schedule | 10 | 13016 | never | Today |
| appointments | Appointments (Appts) | 12 | 13442 | never | Today |
| calendar | Calendar | 15 | 13041 | never | removed (into Today) |
| needs | Needs | 20 | 13564 | never | Me |
| pockets | Pockets | 21 | 17167 | only registered with `TP997.n33` | Me |
| maps | Maps | 25 | 13125 | never | Map |
| jobs | Jobs | 30 | 13080 | never | Work |
| works | Works | 31 | 63052 | until `SHIP.works` exists (Day 1 evening) | Work |
| faultnotes | Fault notes (Faults) | 32 | 65437 | only registered if the Works tabs do not exist (in practice never) | Work tab |
| scanner | Scanner | 33 | 64185 | always (opened by looking a machine over) | stays a hidden page |
| oldcases | Old mysteries | 33 | 66490 | always (opened from the world) | stays a hidden page |
| pipekit | Pipe kit | 34 | 64339 | always | stays a hidden page |
| mail | Mail | 40 | 13582 | never | Inbox |
| memos | Memos | 45 | 13262 | never | Inbox ("Notes") |
| hobbies | Hobbies | 46 | 16176 | never | Free time |
| music | Music | 47 | 81177 | never | Music |
| crew | Relationships (People) | 50 | 13341 shell, 56567 real | never | People |
| roster | Roster | 52 | 13205 | never | People |
| ship | News feed | 60 | 13298 | never | Inbox ("Ship news") |
| record | Record | 70 | 13315 | never | Work and Me |
| tiles | Tiles | 75 | 61333 | never | Free time |
| wallet | Wallet | 90 | 13661 | never | Me ("Carrying") |
| saves | Saves | 98 | 13860 | only registered with save slots on and not `?nosave` | Settings page |
| settings | Settings | 99 | 13625 | never | Settings |
| padsettings | Controller | 99.5 | 79199 | always (opened from Settings) | Settings page |

### B2. Code sites per old id

Counts are lines outside the generated blocks that name the id (in an action `{ app: 'id' }`, `deviceShow('id')`, `deviceNotify`, `DEV.notes.id`, `DEV.app === 'id'`, `DEVICE_APPS.get/has('id')`, a tip trigger or a pointer).

| id | Lines | Where and what |
|---|---|---|
| appointments | 33 | 13442 to 13533 the app (22 action buttons: new, cancel, who, adding, day, time, where, map, ask, some, later, accept, decline, drop); 13056 Calendar's "Make an appointment" (`{ app: 'appointments', day }`); 13124 to 13143 Maps hands a picked room back (`mapFor === 'appointments'`, `deviceShow('appointments')` twice); 13450 opens Maps for "Pick on the map"; 13488 `DEVICE_APPS.get('appointments').act('ask')`; 53611, 53615 the second system's buttons (`x:yes`, `x:no`, `x:ask`); badge notices 53541, 53693, 55246, 55567; 56573 People's "Meet up" (`{ app: 'appointments', with }`); 56937 the chat card's meet-up (`deviceDo({ app: 'appointments', with: p.id })`); 60741 the Day 7 tip checks the app exists |
| works | 23 | 63052 to 63057 the app and its tab router (`do: 'tab'`, `open` with `tab`); 63046 tab buttons; 63050 `worksTabShow(id)`; 18520 to 18534 the pointers to the Work log and Training tabs; 65048 `caseApp()` picks `'works'`; 65942 to 65944 the pointer to Fault notes; 66865 opens Works on the faults tab; 70839, 70871 Shutdowns buttons; 70953 `worksTabShow('shut')`; 72181 to 72213 the Team tab's pointer and buttons; urgent notices (toast title "Works") 68625, 68666, 68678, 68712, 68760, 68915, 82028 |
| settings | 16 | 13625 to 13657 the app (phosphor, fx, tips, quiet, doors, heads, ahead, everyday, teach, newgame, jump100); 74810, 74824 the live graphics line (`DEV.app !== 'settings'`); 79161 the Controller button (`{ app: 'settings', do: 'open', arg: 'padsettings' }`); 79178, 79218 back from the Controller page; 81188, 81190 sound buttons; 12505 to 12506 the title-screen gate; 12514 graphics shown |
| saves | 13 | 13860 registration; 13843 to 13855 its buttons; 13621 to 13623 Settings' Export and Import buttons (`{ app: 'saves', do: 'download' / 'load' }`); 12505 title gate; 78799 the controller's first focus (`DEV.app === 'saves'`); 81762 the ending's "go back" button; 81821 the ending opens Saves (`deviceDo({ app: 'saves' })`); 82089 to 82095 the title screen |
| calendar | 13 | 13041 to 13076 the app (remind, on, ahead, day); badges set directly: `DEV.notes.calendar` at 12358 (each morning) and 12418 (a tradition while on shift); notices 53271 (traditions), 68303, 81445 (events); 14420 tip trigger |
| home | 12 | 12221 default; 12892, 12894 the Device, Back and Home buttons; 12938, 12940 the shim; 12952 the boot screen's Start; 13908 to 13909 the pointer; 78879 the controller's Back; 12509 unknown id falls back to Home |
| mail | 11 | 13582 to 13602 the app (read, play, remember); 14109 to 14112 "Mark all as read" patched onto the app by id; 58788 the hand-over opens Zeke's Mail (`deviceShow('mail')`); 12796 to 12799 the Device button's badge and light count unread mail only |
| maps | 10 | 13125 to 13176 the app (deck, pick, go, clear, meet, unmeet, person, who); 13135 notice; 13450 opened from Appointments; 79272 the controller names the deck buttons (`DEV.app === 'maps'`); 14421 tip trigger |
| music | 9 | 81177 registration; 81159 to 81162 buttons; 81126 live refresh (`DEV.app === 'music'`); 60738 the Day 3 tip checks the app exists |
| crew | 8 | 13341, 56567 the two registrations; 56573 to 56578 buttons; 54916 badge notice on a new tier; 14423 tip trigger; 60740 the Day 5 tip checks the app exists |
| roster | 8 | 13205 to 13250 the app (pick, tab, go, open with `who`); 13128 to 13129 Maps passes a person on to the Roster; 13213 notice; 56573 "Where are they?" |
| settle | 6 | 12966 to 12985 the app (go, end); 12972 notice; 13003 Home reads `DEVICE_APPS.get('settle')` for its line |
| schedule | 6 | 13016 to 13032 the app (today, leave, open with `day`); 12452 a tap on the heads-up strip opens it; 13056 Calendar's "See the day"; 14419 tip trigger |
| memos | 6 | 13262 to 13288 the app (new, save, cancel, open, pin, delete); 13589 Mail's "Remember this" notice |
| tiles | 6 | 61333 the app; 61133, 61418, 61449 open it for a game; 61338 the teach button; 78955 the controller's board mode (`DEV.app === 'tiles'`) |
| scanner | 6 | 64185 registration; 64143 buttons; 64183 opened by a look-over; 65932 to 65938 its pointer |
| record | 5 | 13315 the app; badge set directly `DEV.notes.record = 1` at 55871, 55875, 62923 (a job turned in); notice 55394 (reputation) |
| jobs | 4 | 13080 to 13115 the app (track, board); 12477 a notice to `jobs` plays the "job posted" sound (nothing sends one today); 12474 quiet-off-shift list; 22174 the old `device.addSection('jobs', ...)` (does nothing while the native app exists; see F1 item 5); 14422 tip trigger |
| ship | 4 | 13298 the app; 12474 quiet-off-shift list; 60739 the Day 4 tip checks the app exists |
| needs | 3 | 13564 the app; 13540 the bars blink only while `DEV.app === 'needs'`; 14424 tip trigger |
| hobbies | 3 | 16176 the app; 16180 start buttons; 14418 tip trigger |
| pockets | 3 | 17167 the app; 17172, 17175 Eat and Drink |
| oldcases | 3 | 66490 registration; 66461 buttons; 66473 opened from the world |
| padsettings | 3 | 79199 registration; 79178, 79183 the controller's own handling; 12505 title gate |
| tracked | 2 | 18152 the app; 18161 its rows |
| faultnotes | 2 | 65437 registration (fallback); 66865 fallback open |
| pipekit | 2 | 64339 registration; 64312 opened from the world |
| wallet | 1 | 13661 the app |
| boot | 1 | 12948; shown by 12508 |

### B3. Badges and notices

- A tile's badge = the app's own `badge()` plus `DEV.notes[id]` (12485). `DEV.notes[id]` is cleared when that id is shown (12511).
- Own badges: `mail` (unread, 13582), `appointments` (invitations waiting, 13443), `works` (sum of its tabs, 63053: Fault notes, Shutdowns, Team), `faultnotes`.
- Notices by `deviceNotify`: settle, maps, roster, memos (urgent, each a "Follow the marker" or "Saved" toast, then cleared at once); calendar (3 urgent); appointments (4, badge only); crew (1, badge only); record (1, badge only); works (7 urgent and 2 through `caseApp()`).
- Set directly: `DEV.notes.calendar` (12358, 12418), `DEV.notes.record` (55871, 55875, 62923), `delete DEV.notes.mail` (14112).
- **The toast's title is the app's title** (12890): today "Calendar", "Works", "Maps", "Roster", "Memos", "Settling in". After the redesign it is the title of whatever id the notice names. A notice to an id that no longer exists is titled "Your device" and its badge lands on nothing.
- "Quiet off shift" (12474): `DEV_WORK_APPS = jobs, ship, record` are the ids whose urgent notices are muted off shift. `works`, the id that actually sends the work notices, is not in it.

### B4. Works tabs (`worksTabAdd`, 63003)

| Tab id | Title | Order | Line | Shown when | Badge |
|---|---|---|---|---|---|
| training | Training | 10 | 63019 | always | none |
| log | Work log | 20 | 63034 | always | none |
| tools | Tools | 30 | 63040 | always | none |
| faults | Fault notes | 40 | 65436 | registered at load (content appears once a case kind opens) | `CASE_BADGE` |
| shut | Shutdowns | 40 | 70924 | only with `P5_M18` | shutdown jobs not yet booked |
| team | Team | 45 | 72245 | only with the night-3 coil swap on | 1 while a team is still to pick |
| career | Your career | 90 | 72615 | only once the career question is answered | none |
| home | Home | 90 | 82008 | the ending, if you stay | none |

The Work app would then hold Jobs + up to 8 tabs + the job history. That is a lot of buttons across one row on a phone.

### B5. Tips, arrows and pointers aimed at a tile or button

- `tileFor(app)` (13882) finds `#devBody .apps button.app[data-app="<id>"]`. `pointApp` / `pointToApp` (13908 to 13910) ring the Device button, then the tile, then a button inside. Users: 18520 (`'works'`, tabs `log` and `training`), 65944 (`caseApp()`, tab `faults`), 72181 to 72183 (Team tab buttons), 65932 to 65938 (the scanner's Fetch button). If `works` stops being a tile, these rings have nothing to sit on.
- `buttonFor({ app, do, arg })` (13883) finds a button by its exact action. Any action whose `app` is renamed stops matching.
- App-open tips (14418 to 14424): `t:a-hobbies`, `t:a-sched`, `t:a-cal`, `t:a-maps`, `t:a-jobs`, `t:a-crew`, `t:a-needs` fire the first time `DEV.app` equals that id (14478, 14483).
- The first-week device tips (60737 to 60741): each names the id it is about (`music`, `ship`, `crew`, `appointments`); line 60775 **silently marks the tip as seen and never shows it if that id is not registered**.
- The heads-up strip: a tap opens `schedule` (12452).
- No tutorial step waits for a particular app to be opened. The hand-over opens `mail` itself (58788) and waits 45 real seconds or until the device closes (`INTRO_HAND_READ`).

### B6. Title screen, controller, Dev mode

- Title screen: `titleDevice('saves' | 'settings')` (82089 to 82095) calls `deviceShow(id)`; `deviceShow` (12505) lets only `settings`, `padsettings` and `saves` open while the title is up; `body.tiDev #devHome` hides the Home key (12237).
- Controller: `PAD_FIRST.device` (78799) lands on Back when `DEV.app === 'saves'`; `PAD_BACK.device` (78879) goes Home from any app; `padOwn` (79178) sends B on the Controller page back to Settings; `PAD_NAMES` (79272) reads Maps' deck buttons aloud as "Deck 4" when `DEV.app === 'maps'`; `padTlOn` (78955) needs `DEV.app === 'tiles'`; `PAD_SET_ACTS` (79109) lists "Your device" and "Schedule tracker".
- Dev mode: no shortcut opens an app by id. Its panel text mentions Mail, the Settling-in list and the Works app (A18).

---

## C. Saved state that names apps

**Good news: nothing in the save is keyed by an app id, so old saves need no conversion.** The last app open (`DEV.app`) and the badge counts (`DEV.notes`) live only in memory and are reset on load and on a new game (12446).

| Saved field | What it holds | Written | Read | Needs a carry-over? |
|---|---|---|---|---|
| `save.device.settings` | `phosphor`, `fx`, `tips`, `quiet`, `teach`, `doors` | 12247 | 12225 to 12238; the title screen reads it at 375 | No |
| `save.device.calendarRemind` | `on`, `ahead` (15, 30, 60), `morning`, `everyday`, `per` (a true or false per tradition kind: the reminder choice), `heard` (the last 80 heads-ups shown) | 12247 | 12227 to 12241 | No. The name says "calendar" but it is internal; keep it |
| `save.device.memos` | up to 50 notes: `id`, `title`, `text`, `at`, `pinned` | 12247 | 12229 | No (still "memos" inside; only the label changes to Notes) |
| `save.device.appts` | up to 60 appointments and invitations | 12247 | 12232 | No |
| `save.ship.apptx` | the second appointment system: offers, bookings, declined, the garden bed | 53730 | section 18 | No |
| `save.ship.occasions` | summons, the Captain's table, progress talks | 50109 | 12290 | No |
| `save.device.tipsSeen` | tip ids already shown, including `device`, `t:a-sched`, `t:a-cal`, `t:a-maps`, `t:a-jobs`, `t:a-crew`, `t:a-needs`, `t:a-hobbies`, `t:dev101a` to `d`, `t:wait101a` to `d` | 12247 | 12231 | No conversion, but a choice: new tips need **new ids**, or a player with an old save never gets the new device explained. One extra one-time tip for saves that already saw `device` ("Your device has been tidied: nine apps now ...") is worth adding |
| `save.device.pointsSeen` | how often each pointer ring has shown (`p:works:log`, `p:works:training`, `p:case:open`, `p:scan`, ...) | 12247 | 12236 | No (keyed by pointer id) |
| `save.device.booted` | the first switch-on has happened | 12247 | 12237 | No |
| `save.intro.settle` | Settling-in items ticked, by item id | 58693 | 12960 | No |
| `save.intro.done['dev101:day']`, `['wait101:*']` | pacing of the device tips | 58693 | 60772 to 60800 | No |
| `save.guide.seen` | arrow and reputation-word counters | 18364 | section 15b | No |
| `save.player.track` | whether your job is tracked | 17804 | Jobs, the tracker | No |
| `save.pad` | controller settings | 79146 | 79123 | No |
| `save.tiles`, `save.player.hobbies`, `save.player.pack`, `save.mail`, `save.news` | the apps' own data | their sections | | No |

localStorage keys tied to the device: `starship-cadet-save` and its slot keys (`slotKey(n)`, `SAVE_BASE + '-slot'`, `'-new'`, `SAVE_KEY + '-bad'`, `'-bad-2'`), `starship-cadet-gfx` (Graphics in Settings), `starship-cadet-sound` (Sound in Settings and the Music app's choices, under `prefs.music`), `starship-cadet-arrived`. None names an app.

---

## D. Checks that would break

Counted by code patterns (`data-app`, `deviceShow(`, `deviceDo(`, `device.open/show(`, `DEV.app`, `DEV.notes`, `DEVICE_APPS`, `app: '...'`, `deviceApps(`, `worksTabShow`, `WORKS_TAB`, `#devBody`, the tracker panel, `calendarRemind`): **380 lines in 25 files.**

| File | Lines | Line numbers |
|---|---|---|
| `device_check.py` | 126 | 69 to 647 (most of the file). Ids used: home 28, appointments 19, mail 12, maps 10, settings 8, wallet 6, jobs 5, roster 4, calendar 4, settle 3, memos 3, schedule 2, needs 2, ship 1, record 1 |
| `controller_check.py` | 62 | 388, 442, 664, 803, 1313 to 1326, 2018, 2079 to 2089, 2162 to 2165, 2423 to 2510, 2593, 2594, 2661, 2692 to 2737, 3024 to 3033, 3211, 3228, 3471, 3516, 3604, 3650, 3938. Ids: padsettings 15, works 7, saves 2, mail 2, faultnotes 2, settings 1, home 1 |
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
- `events_check.py` compares the inline `WEEK_MAIL` (48110) with `content/traditions/this-week-aboard.mail`; change both together (A rows 29 to 32).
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

### F1. Structural risks (code)

1. **Decide first: rename the ids, or keep them as pages.** About 238 lines in the game and 166 check lines open or name apps by id. The cheapest safe build keeps every old id registered as a hidden *page* and adds the new hub tiles (`today`, `work`, `people`, `map`, `inbox`, `me`, `freetime`) on top, exactly as `padsettings` already hangs off `settings`. That needs one small new idea, a parent for each page, used in four places: the badge roll-up (12485), the toast title (12890), `tileFor` (13882) and the Back button (item 4).
2. **Badges and toast titles go wrong silently.** A notice to an id with no tile leaves a badge nobody can see, and its toast is titled with the old page name. Seven ids receive notices or direct badges today (calendar, appointments, crew, record, works, plus the self-clearing settle, maps, roster, memos).
3. **Pointer rings lose their target.** `pointToApp('works', ...)` rings the Works tile; with Works a part of Work, the ring must go to the Work tile, then the part, then the tab (three steps, not two).
4. **Back always goes Home** (12894; controller 78879). Inside merged apps the player will expect Back to return to the hub (Saves back to Settings, a note back to Inbox). Only the Controller page handles this today (79178), and only for the controller's B button.
5. **A stray "Jobs" tile can appear.** Line 22174 still calls the old `device.addSection('jobs', 'Jobs', ...)`. It is ignored only because a native app with id `jobs` exists (12935). Remove the native `jobs` id and the old section registers itself as a new tile. Delete 22174 in the same turn.
6. **"Mark all as read" is patched onto the Mail app by id** (14109: `DEVICE_APPS.get('mail')`; it returns quietly if that id is missing). Lose the id, lose the button, with no error.
7. **Four first-week tips vanish silently** if `ship`, `crew` or `appointments` stop being registered (60775 marks them seen without showing them).
8. **The needs bars stop blinking** unless 13540 (`DEV.app !== 'needs'`) follows the move to Me. The live graphics line (74810, `settings`), live "Now playing" (81126, `music`), the Tiles board's controller mode (78955) and Maps' spoken deck names (79272) have the same shape.
9. **The title screen is tied to the ids `settings`, `saves`, `padsettings`** (12505 the gate, 82089 the buttons, 82095 the "SAVES OPEN ONCE YOUR DEVICE IS ISSUED" line built from the id, 78799 the controller's first focus, 81821 the ending). Keep `saves` as a real page id and only remove its tile.
10. **Quiet off shift** mutes urgent notices for the ids jobs, ship and record (12474). After the merge, Inbox mixes personal mail with ship news and Me mixes needs with reputation. The rule needs restating per notice, not per app. (Oddity: the list never included `works`, the id that actually sends the urgent work notices, so the setting does very little today.)
11. **Work gets crowded:** Jobs, up to eight tabs (B4) and the job history in one app, with three tabs that have badges. Needs a layout decision for a phone.
12. **The first-open tip per app** (`t:a-*`) is keyed to seven old ids; with nine apps there should be nine new tips with new ids (see C).
13. **The Home page is redrawn only when its text or badges change** (12804). Fewer tiles means the badge roll-up must be part of that comparison, or badges will look stuck.

### F2. Features that would be lost if built exactly as listed (the user's rule: nothing is lost)

| # | Feature today | Only reachable from | Why the approved list loses it |
|---|---|---|---|
| 1 | **Reminder choice with three states** per tradition: the default reminder, "Don't", and "Remind me, even on shift" (13044, 13065) | Calendar | "Each tradition keeps its reminder switch" reads as on/off. The third state (remind me even while working) would go |
| 2 | **The season**: "Season: <name>, week N of 13." and "<season> begins" on the day it turns | Calendar and a Home line | Calendar is removed and Home's other lines "may go"; it would then be shown nowhere |
| 3 | **The day's time bar** (blocks from 06:00 to midnight) and the **"same time as <other>"** clash note | Calendar | Not in the Today description |
| 4 | **Booking leave up to six days ahead** (Calendar, tap a day, "See the day", then the leave button) | Calendar into Schedule | Schedule alone shows today and tomorrow; the 7-day row must offer leave on every workday it shows |
| 5 | **"Make an appointment" for a chosen day** (opens the form on that day, after shift) | Calendar | Not in the list; Today's day row can keep it |
| 6 | **A crew story's booked crescendo** shown on its day (`storyCalRows`, 13069) and the "· booked, with <names>" mark on a tradition you are going to (`apptCalRows`) | Calendar only | Must be carried into Today's rows; they are not in the Schedule's own list today |
| 7 | **"What for?"**: the list of the nine special appointments you can ask for (an hour in another department, Teach me your thing, the big scope, Midnight feast ...), 53614 to 53615 | Appointments | The approved parts are Invitations, New appointment, Waiting, Booked, Earlier. "What for?" needs a home (inside New appointment is the natural one) |
| 8 | **The tracker's "Your job" row and the "Clock in / Clock out" row** (`clockTrkItem`, 18067) | Tracker app and HUD panel | Stay on the HUD panel, so not lost, but Map gets only the quick places: worth saying so |
| 9 | **Ship systems bars and "Around you" notes** at the foot of the News feed (13304 to 13310) | News feed | "Ship news" inside Inbox does not obviously include ship health; two tips tell the player it is there (A rows 111, 113). Keep it in Ship news or move it to Work, and reword to match |
| 10 | **The pinned memo on Home** ("Pin to Home", 13005 to 13006) | Memos and Home | Goes if Home keeps only the clock, now and next and one needs line |
| 11 | **Other Home lines**: the outfit line (asked for "at the top", 0.92.6 note 17), "Today aboard, N traditions" (the at-a-glance answer in G), the ship status line during a ship-wide event (12995), Carrying, the hover cart's next step, "Your job: N of M parts fitted", the need notes, "Settling in: N of M done", "Ideas for tonight" (first two weeks) | Home | "Other status lines may go": each needs a yes or no. The event status line and the cart's next step are instructions, not decoration |
| 12 | **Hobby guidance**: the lead-in ("about 30 minutes for a good boost. Walk away to stop"), "Stand still or sit down to start one.", and under each hobby you do not own how to get it ("Needles and wool at the crew store ... Zeke might teach you") | Hobbies | "Heading removed" and "one flat list". Note the list mixes two kinds: Read, Write, Play games and Watch a film start from the device; Draw, Knit, Puzzle, Stars and Garden cannot be started there (they are information rows), and Tiles opens a page. A flat list of ten equal-looking rows would mislead |
| 13 | **Roster's "People I know" tab** (Friends, Acquaintances, Met with counts; "Met" lists people below acquaintance, whom Relationships does not show) and its "Left the Dugnad" list | Roster | Merging with Relationships invites dropping the tab; the "Met" group and "Left the Dugnad" exist nowhere else |
| 14 | **Record's other parts**: reputation by department, "Known for", "What people said", ship-wide events lived through (`eventRecord`), the transfer offer and your answer (`endRecord`), "Appointments kept", and the "Free time" hobby summary | Record | "The rest of Record (My story)" covers them if every block moves; list them in the brief so none is dropped. The reputation badge (55394) and the turn-in badge (55871) must each be given a tile |

### F3. Oddities found on the way

- **Two appointment systems in one page.** The native one (`SHIP.device.appts`: New appointment, Invitations with Accept and Decline, Coming up with Cancel it, Earlier) and the second one (`apptViewX` / `apptActX`, saved in `ship.apptx`: invitations with their own Accept and Decline, Booked, What for?). Today the second system's invitations are drawn above, with no heading, and its "Booked" list sits above the native "Coming up". Its bookings reach the Schedule as traditions (kind `appt-...`), the native ones as appointments. The redesign is the moment to draw one Invitations list and one Booked list.
- **"Waiting" does not exist today.** When you ask someone, they answer at once (yes, a later time, or no: 13467 to 13482). Nothing waits. Either "Waiting" means invitations you have not answered (already "Invitations"), or the answer would have to become delayed, which is a design change, not a tidy-up.
- **Ship-booked appointments are already pre-accepted** (`apptAdd`, status yes, 13425) and already show in the Schedule; they have no Cancel button (13529).
- **Schedule rows cannot be tapped today**, although the tip `t:a-sched` says "Tap an entry and the marker shows the way". Only the tracker does that, and only for today (tomorrow's rows answer "That's tomorrow: track it on the day", 18093). A 7-day Today in which every row leads the arrow needs a rule for future days.
- **Hidden pages that are not among the nine and should simply stay hidden pages:** `boot`, `scanner`, `pipekit`, `oldcases`, `padsettings` (and `faultnotes`, which is only registered if the Works tabs are missing, so in practice never; `controller_check.py` and `puzzle_check.py` still mention it 12 times).
- **The crew app is registered twice** (a shell at 13341, the real one at 56567).
- **Conditional tiles today:** Settling in (until the list is done), Works (from Day 1's evening), Pockets (`TP997.n33`), Saves (save slots on, not `?nosave`). With nine fixed tiles these become parts that appear inside an app; Today, Work and Me each need to look right both with and without them.
- **Unused words:** `content/banks/calendar.lines` (`cal.count`, `cal.one`, `cal.none`, `cal.same`, `cal.member`, `cal.title`) is baked in but nothing reads those keys. Free for Today to use, or delete.
- **A mismatch in the leave rule:** the tip says "by 08:30 that day" (`career.lines:11`), the code comment at 13028 says 07:30. Worth a look while the wording is open.
- **The Device button's badge and blinking light count unread mail only** (12796 to 12799), never the other apps' badges.

---

## What this audit did not cover

- Nothing was run: no browser, no check, no screenshot. Every statement is from reading the files.
- The generated blocks (lines 23190 to 46563) were not read directly; their sources in `content/` were searched instead (829 files, by case-sensitive and case-insensitive patterns for the app names, "device", "app" and common phrasings). A line that refers to an app only by an unusual paraphrase could have been missed.
- `content/` comment lines and writers' notes were not listed one by one.
- Check scripts were counted by pattern and sampled, not read end to end; the "150 to 190 real edits" figure is an estimate.
- `plans/` files were listed by search, not read.
- The layout of the nine new apps on a phone (how many rows of buttons fit) was not assessed.
- Whether crew stories and the second appointment system's bookings already reach the Schedule's own list in every case was read from the code paths named above, not tested.
