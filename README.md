# Xolution Arena Rush
**Original offline reflex mini-game for event booths | APPXOLUTION | v0.1**

A 45-second, nine-tile reaction challenge with shape matching, escalating difficulty, score streaks, accuracy, reaction statistics, clean player reset and a local leaderboard. Mouse, touch or numeric keyboard controls. No account, paid API, external assets, network or tracking. All symbols and interface styling are original (basic geometric glyphs).

## Run

Public demo: https://micky9020.github.io/xolution-arena-rush/

Open index.html in a current browser. For same-origin leaderboard synchronization across windows, run `python -m http.server 8000` in this directory and visit http://localhost:8000. The leaderboard button opens a separate display; place it on a second monitor if desired. It uses browser localStorage on the same origin/profile. The leaderboard is casual booth entertainment, not a tamper-proof competitive ranking. If storage is blocked, it persists only for the session.

## Gameplay
Click Start Challenge, optionally using an eight-character anonymous call sign. Each wave has a displayed target and several distinct decoys. Correct hits score based on remaining wave time and streak; a wrong active tile costs 35 points (minimum zero); expired waves break streak. Three phases progressively shorten response windows. Accuracy counts correct hits versus hits, errors and expired waves. All players receive the same seeded stream of symbols/positions; pace still depends on elapsed time. Press 1–9 or tap/click the active tile. The timer is based on performance.now(), so the run ends after 45 seconds including backgrounding. Next Player resets the gameplay without erasing the leaderboard.

## Contest status as of 2026-12-31
Cloud9 x JetBrains — Sky's The Limit Hackathon 2026 (Event Mini Game). Individual registration confirmed; project not officially submitted.
Organizer: https://cloud9.devpost.com/
Category requirements: https://cloud9.devpost.com/details/submission-specifics
Due: 2027-01-12 14:00 Peru (UTC−05:00).

The prototype is designed to meet the short-session, simple controls, clean reset and offline leaderboard objectives. It was initially developed with ChatGPT and tested with 11 JavaScript VM checks using DOM/storage stubs; a real browser QA run was subsequently completed on the public deployment. See [BROWSER_QA.md](BROWSER_QA.md). **Actual JetBrains IDE usage is pending**; do not describe this prototype as a completed qualifying submission until meaningful development and validation in a JetBrains tool has been performed and documented. No JetBrains-generated project metadata has been fabricated. GRID data is optional; none is used.

Next: install/open the free core features of PyCharm (or another eligible JetBrains IDE), carry out a genuine improvement and test it, retain authentic IDE evidence, update the methodology, publish the final demo and submit for judging. No paid plans or paid tools.


**Browser gameplay demo (published 2026-12-31):** https://youtu.be/ylBkPrqhiFw

This video documents the current browser-tested prototype; it is not evidence of JetBrains IDE use or official contest submission.
