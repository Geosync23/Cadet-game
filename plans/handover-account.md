# Starship Cadet: handing the project to another account

First written by lead 46 (2026-10-30); updated by lead 48 (2026-11-01) and lead 49 after that move; **brought up to
date by lead 52 on 2026-12-11** at the user's request ("Please prepare the files and the project for transfer to
another account once again"). This page is the starting point for whoever (or whichever Claude account) picks the
project up next. Everything that matters lives in this GitHub repository; nothing important lives only in a chat.

## A. Where things stand (2026-12-11)

- **Live game: 0.99.91.** `main` = `claude/integration` = commit `cdd9efd`; game file `starship-cadet.html` sha256
  `b321a4ec9f15ac692f342b4339991a1c7d4011f9a083eaa3cde8b79fae7495f3`. Keep `main` and `claude/integration` equal.
- **Review version: 0.99.92-review**, separate on purpose. Branch `claude/staging-fable-review` (game commit
  `c4999dae`, sha256 `d6b9ce81a5254ab089f07afad01ed20edbd05e38d12a6043092f0578f9efa1c0`): 0.99.91 plus 21 reviewed
  fixes, full round of six passed (`plans/round-fable.md` there). **Not adopted into main**: the user wants to play it
  first. Steps to adopt it: `plans/handover-bm29.md` on that branch.
- **Review update 2 (0.99.93-review): PAUSED by the user.** Plan and the user's 18 answers: `plans/patch-review2.md`
  (claude/lead-52). Work in progress on `claude/r2-w1`, `claude/r2-w2`, `claude/r2-w3`. Details:
  `plans/handover-lead52.md`.
- **Trailer (60 s, landscape):** branch `claude/trailer`; cut 3 is `plans/trailer/starship-cadet-trailer.mp4`,
  waiting for the user's verdict. Earlier cuts and a spare are beside it.
- **Repository:** `Geosync23/Cadet-game` on GitHub. About 625 branches; the ones that matter are named on this page
  and in `plans/handover-lead52.md`.
- **Rules that have not changed:** every game change runs the full round of six before it is published
  (`plans/testing-guide.md`); every update is a 0.99.x; 1.0 is only the user's own playtest notes; each publish needs
  the user's OK.

## B. The links on the account being left (they keep working; another account cannot update them)

| Link | What | Holds |
|---|---|---|
| https://claude.ai/artifact/2Uyqpm6jS9dvUW4ML7mb5H | Playtest (slug 0c01401d-1612-4e1c-a69a-5df090589360) | 0.99.91 |
| https://claude.ai/artifact/JftiS793gzEPhKRekatcon | Dev (slug 8f197d97-106b-4f75-83f3-37b6695372ad) | 0.99.91 |
| https://claude.ai/artifact/WCna9m9EcZVxVgFZC3vNwn | Starship Cadet Review (slug ec7e497e-90b4-4157-8067-bae2662e48a5) | 0.99.92-review |
| https://claude.ai/artifact/4nh7HAToSuc84AjeQ1G62w | Starship Cadet Review Dev (slug 1eac9a6c-9154-49e7-b3c3-04d29864a71c) | 0.99.92-review |
| https://claude.ai/artifact/RtaryhDaBFcQx9Jz2biFmn | Review questions (answered; copy in plans/review-questions.html) | page only |
| https://claude.ai/artifact/9wDJuaqwdB79et19wrMh1Y | Trailer storyboard (approved; copy in plans/trailer/storyboard.html) | page only |
| https://claude.ai/artifact/6daNCLCJAcsLCZn27CEthq | the user's "current save" Dev link (0.92.2), on a still older account | never publish over it |

## C. What changes with a new account

- **A page belongs to the account that published it.** The new account publishes NEW links: Playtest and Dev from
  `claude/integration` (0.99.91), and, if the user still wants the review version to play, Review and Review Dev from
  `claude/staging-fable-review` (0.99.92-review). Recipe: `tools/publish/build.py` and `phone.js` on
  `claude/publish-pub3`; the review titles and the exact steps are in `plans/handover-lead52.md` ("Publish recipe").
  Check: building the same game file gives the same sha256 as the old pages (Review play c96229d8...4d73, Review Dev
  0eaa9f6d...a1dd; Playtest dcb4ca9f...1237, Dev 9f508138...384d). Each new page needs the downloads capability
  declared, or Download my save will not work.
- **Saves live in the browser, per link.** A new link starts with no save. Before switching, on every link you play:
  open your device, **Saves, Download my save**. On the new link: **Saves, Load a save file**.
- **No helper session can be reached from another account.** Each left a handover note (section E); hire fresh ones.
- **Scheduled check-ins do not move.** Lead 52's is switched off.
- **Videos and pictures** sent in chat stay in the old chat. The trailer files are in the repository on
  `claude/trailer` (plans/trailer/), so nothing is lost.

## D. How a new account picks it up (step by step)

1. On the new claude.ai account, connect GitHub and make sure it can reach `Geosync23/Cadet-game` (the GitHub owner
   installs the Claude GitHub app on the repository for that account).
2. Start ONE Claude Code session on the repository as the lead, from claude.ai/code. **Use the first message in
   `plans/first-prompt-lead53.md`** (it carries the user's first job: the automatic sit-down in the arrival dinner
   scene with Calder). The shorter message below is the same without that job:
   *"You are lead 53 for Starship Cadet, on a new account. Read CLAUDE.md, then plans/handover-account.md and
   plans/handover-lead52.md on branch claude/lead-52, then the bottom of TEAM.md on claude/lead-52. Make your branch
   claude/lead-53 from claude/lead-52 and add a TEAM.md line saying you have started. No helper sessions from the old
   account can be reached: hire fresh ones from their handover notes when work resumes. Do not start any work yet:
   first tell me in plain words where things stand and ask me what to do next. Plain language, no emojis, times in US
   Eastern."*
3. First jobs for the new lead, only when the user says so: publish new Playtest and Dev links (0.99.91) and, if
   wanted, new Review links (0.99.92-review); give the user the links; the user loads their saved games there.
4. Then the user's open decisions (end of `plans/handover-lead52.md`): adopt the review version or not; resume review
   update 2 or not; the trailer's cut 3.
5. CLAUDE.md names the user's "current save" link (6daN). Ask the user whether it should name a new one after the move.

## E. Where everything is written down

- `CLAUDE.md`: the project rules (read first, every session). `DEV_NOTES.md`: how the build works, the rules that keep
  it working, testing, "Next". `design-doc.md`: what the game is.
- `plans/testing-guide.md`: the full round. `plans/round-fable.md` (claude/staging-fable-review): the latest round, the
  whole round on one page, with the usage-saving rules.
- `plans/build-table.md`, `plans/backlog.md`: newest copies are on `claude/staging-fable-review`.
- `TEAM.md` (bottom, on `claude/lead-52`): the running log of who did what and every user decision, with times.
- The review: `plans/review-fable-code.md` (claude/fable-review-code), `plans/review-fable-play.md`
  (claude/fable-review-play), `plans/review-rv37.md` (claude/review-rv37).
- The user's answers and the paused update: `plans/patch-review2.md` (claude/lead-52), `plans/pay-plan.md`
  (claude/r2-w3).
- The trailer: `plans/trailer-plan.md` (claude/lead-52); everything else on `claude/trailer`.
- Handover notes from the latest seats:
  - lead: `plans/handover-lead52.md` (claude/lead-52); before it `plans/handover-lead51.md`
  - build master: `plans/handover-bm29.md` (claude/staging-fable-review)
  - reviewer: `plans/handover-rv37.md` (claude/review-rv37)
  - review builders: `plans/handover-fr1.md` (claude/fable-review-code), `plans/handover-fr2.md` (claude/fable-review-play)
  - update 2 builders: `plans/handover-r2-w1.md`, `-r2-w2.md`, `-r2-w3.md` on claude/r2-w1, -w2, -w3 (asked for on
    2026-12-11; if one is missing, the seat's state is in plans/handover-lead52.md)
  - trailer: `plans/handover-tr1.md` and `plans/handover-tr2.md` (claude/trailer)
  - check runners: `plans/checks-fable-rN.md` on claude/checks-fable-rN for N = 1, 2, 3, 4, 6 (share 5 was the build
    master's and is in `plans/round-fable.md`); the runners' own notes are `plans/handover-rN.md` on
    claude/checks-09991-rN
  - publisher: `plans/handover-publisher-3.md` (claude/publish-pub3)

## F. Before switching: what the user does

1. **Download your saves** from every link you play on (Playtest, Dev, Review, Review Dev, and the old current-save
   link if it still matters): device, Saves, Download my save.
2. **Save the trailer file** from the chat if you want it on your device now (it is also in the repository).
3. On GitHub, give the new account access to `Geosync23/Cadet-game`.
4. Nothing else is needed on the old account: all the work is pushed to GitHub.

---

# Earlier versions of this page (history, kept for reference)

## (2026-11-01) 0. NEW ACCOUNT (lead 49, 2026-11-01): the links to use now

| Link | What | Current |
|---|---|---|
| https://claude.ai/artifact/2Uyqpm6jS9dvUW4ML7mb5H | Playtest (slug 0c01401d-1612-4e1c-a69a-5df090589360) | 0.99.5, version 1793497402-6c35, {downloads} |
| https://claude.ai/artifact/JftiS793gzEPhKRekatcon | Dev (slug 8f197d97-106b-4f75-83f3-37b6695372ad) | 0.99.5, version 1793497409-d6cc, {downloads} |

Built by lead 49 with PUB3's recipe (tools/publish on claude/publish-pub3) from claude/integration 6475bb30 (game 93aed54f...5164);
the pages' sha256 match PUB3's 0.99.5 pages exactly (Playtest ef59535b...4e67, Dev 6d51b921...ef53). Scan clean; 390x844 phone
test PASS on both, 0 console errors. The CqUG/Sm86 links below now belong to the previous account: never publish over them.
Gotcha: publish_files only attaches files inside the working folder (copy them in, publish, delete the copy); a new page then
needs declare_capabilities {downloads: {}} for Download my save.

## 1. Where things stand (0.99.5, live since ~9:13 PM ET, Oct 31)

- **Latest release:** 0.99.5 (the user's 19-note playtest patch). `claude/integration` = `main` = commit `6475bb30`
  (game file `starship-cadet.html` sha256 `93aed54fa9296e75c308ae199cbac32465c776c650161fe41bf22535839a5164`).
  Keep `claude/integration` and `main` equal: after each release, fast-forward both to the published commit.
- **Repository:** GitHub now names it `Geosync23/Cadet-game` (the old `geosync23/cadet-game` address redirects).
- **The road to 1.0 (the user's rules):** every update now is a 0.99.x; **1.0 is only the user's own playtest notes**.
  Each publish needs the user's OK unless they say otherwise for that one release.
- **Every game change runs the full round of checks before it is published** (`plans/testing-guide.md`). The round
  used for 0.99.5 is `plans/round-0995.md` (five shares: four runners + the build master; about 2.5-3 hours).
- **Next 0.99.x backlog** (`plans/backlog.md`, and the list in `plans/handover-lead48.md`): first P5-1 (the first
  Senior Officer "follow the line" puzzle can be skipped for good if the line reads low at that moment; old, both
  builds), then JB2-2 (the gym locker job's marker sits on a treadmill), JB2-3 (fewer repairs since 0.99.5, so
  puzzles come a little less often: ask the user whether to raise the rate), TB5-1, RV29-1, PL2-1/PL2-2, TB3-1/TB3-2,
  TB4-1, BM22-1..3, JB2-1, CT5-1..3.
- **Open, not started (the user decides):** a read-only code review for waste and inefficiency.

## 2. The live links (claude.ai artifacts) and what changes with a new account

On the CURRENT account (the one that ran leads 46-48):

| Link | What | Current |
|---|---|---|
| https://claude.ai/artifact/CqUGjQXerhSKxuu4umhK41 | Playtest | Version 2 = 0.99.5 |
| https://claude.ai/artifact/Sm86UjQMH1NmBj5ybNnB2b | Dev (Dev mode on) | Version 2 = 0.99.5 |

On the OLDER account (before 0.99.4; never publish over these):

| Link | What | Current |
|---|---|---|
| https://claude.ai/artifact/7hQ14AcwZHCi5EvL1AKiMU | old Playtest | 0.99.3 |
| https://claude.ai/artifact/KEyaHvon6ZaVHHFRdAe18m | old Dev | 0.99.3 |
| https://claude.ai/artifact/6daNCLCJAcsLCZn27CEthq | the user's "current save" Dev link (0.92.2, Version 11) | never publish over it unless the user says so |
| https://claude.ai/artifact/YaJsaCgvpb3QXvcgestTSt | 0.99.1 on its own link | Version 1 |

**Important for an account change:**
- A page belongs to the account that published it. **A different account cannot update it** (unless the owner shares
  it with edit access). So the new account publishes **new** Playtest and Dev links from `claude/integration`, using
  the publisher steps in `plans/handover-publisher-3.md` (branch `claude/publish-pub3`).
- **Saves live in the browser, per link.** A new link starts with no save. Before switching, open each link you play
  on and use **Saves > Download my save**; on the new link use **Saves > Load a save file**. Do it for every link
  whose save you want to keep (CqUG, Sm86, and the old 6daN "current save" link if it still matters).
- The old pages keep working after the switch (they stay on the account that made them); they just can't be updated.

## 3. How a new account picks it up (step by step)

1. Connect GitHub on the new claude.ai account and make sure it can reach the repository `Geosync23/Cadet-game`
   (the GitHub owner adds the account, or installs the Claude GitHub app on the repository).
2. Start one Claude Code session on the repository as the **lead** (from claude.ai/code, not from another session).
   Give it this first message:
   *"You are lead 49 for Starship Cadet, on a new account. Read CLAUDE.md, then plans/handover-account.md and
   plans/handover-lead48.md on branch claude/lead-48, then the bottom of TEAM.md on claude/lead-48. Make your branch
   claude/lead-49 from claude/lead-48. No helper sessions from the old account can be reached: hire fresh ones from
   their handover notes. Publish new Playtest and Dev links from claude/integration when the user says so."*
3. The new lead hires its own helpers (build master, reviewers, check runners, publisher). **None of the helper
   sessions listed in TEAM.md can be reached from another account**, but each left a handover note (section 4).
4. First thing from the new account: publish new Playtest and Dev links of 0.99.5 from `claude/integration`, give the
   user the links, and the user loads their downloaded saves there.
5. CLAUDE.md names the user's "current save" Dev link (6daN, old account). Once the user has moved their save to a
   new link, ask whether CLAUDE.md should name the new one instead.

## 4. Where everything is written down

- `CLAUDE.md`: the project rules (read first, every session).
- `DEV_NOTES.md`: how the build works, the rules that keep it working, testing, and "Next".
- `design-doc.md`: what the game is (single source of truth for the design).
- `plans/testing-guide.md`: the full round and how runners run their shares; `plans/round-0995.md`: the last round.
- `plans/build-table.md`: every build, with what was in it and the test results. `plans/backlog.md`: open items.
- `plans/patch-0995.md` (claude/lead-47 and later): the user's 19 playtest notes and who did what.
- `TEAM.md` (bottom, on `claude/lead-48`): the running log of who did what and every user decision, with times.
- Handover notes from the latest seats:
  - lead: `plans/handover-lead48.md` (claude/lead-48); before it `plans/handover-lead47.md`
  - build master: `plans/handover-bm23.md` (claude/handover-bm23)
  - publisher: `plans/handover-publisher-3.md` (claude/publish-pub3)
  - reviewers: `plans/handover-rv30.md` (claude/review-rv30), `plans/handover-rv29.md` (claude/review-rv29)
  - check runners' results for 0.99.5: `plans/checks-0995-r1.md` .. `-r4.md` (claude/checks-0995-r1 .. r4)
  - the 0.99.5 builders (ST1, SW4, SD5, CT5, OB2, JB2, PL2, TB3, TB4, TB5, TR1): `plans/handover-<seat>.md` on their
    branches (listed in plans/handover-lead47.md)

## 5. Before switching: what the user does

- **Download your saves** from every link you play on (section 2).
- The hourly lead check-in (a scheduled task on this account) is switched off; it does not move to a new account.
- Nothing else is needed on the old account: all the work is pushed to GitHub.
