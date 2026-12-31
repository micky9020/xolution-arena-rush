# Browser validation — Xolution Arena Rush v0.1

**Date:** 2026-12-31 (Peru, UTC−05:00)  
**Public demo:** https://micky9020.github.io/xolution-arena-rush/  
**Method:** a real Chrome browser session, with automated tile selections through the visible game UI. This was not a human-player score or an esports benchmark.

| Check | Result |
|---|---|
| Public deployment loads | Pass |
| Start button and optional call sign | Pass |
| Warm up → Rush → Overdrive | Pass |
| Final timer reaches 0 | Pass |
| Score and accuracy update | Pass |
| Final result | 12,871 points |
| Hits / wrong selections / expired signals | 54 / 0 / 17 |
| Accuracy / mean response | 76% / 361 ms |
| Local leaderboard saves QA-APPX | Pass |
| Next player resets timer and score | Pass |
| Previous score persists after restart | Pass |

The 11 prior JavaScript logic checks also passed; this run adds actual browser evidence. No claim is made that the browser test verifies offline operation or sustained multi-device operation.

## Competition compliance
The project is a draft for Category 3 (Event Mini Game). Authentic JetBrains tooling is still required and has not yet been used. A public YouTube demo and completed Devpost entry also remain pending. Do not claim an official submission has occurred. The demo video is a montage of real browser captures, not a continuous screen recording.
