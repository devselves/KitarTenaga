---
name: check-app
description: Test the Kitar Tenaga bin app in a real browser. Use after any change to submission/app.
---

# Check the bin app

The test needs Playwright with Chromium. If it is not installed, install it outside this repository and set `PLAYWRIGHT` to its folder.

```
PLAYWRIGHT=/path/to/node_modules/playwright node submission/app/test/check.js
```

It takes about 20 seconds and exits with an error if anything fails. It checks every bin level, the points for each, the slider, "Play again", the lid sensor limits, the keyboard, reduced motion and automatic play.

It does not check how the app looks or sounds. Open `submission/app/index.html` and check both. Useful addresses: `?auto` plays by itself, `?t=8.6` freezes one moment.
