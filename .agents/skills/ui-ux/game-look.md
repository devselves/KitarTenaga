# Game look: texture, effects and sound

**Locked on 23 December 2026.** `submission/app/index.html` is the approved version. Do not change these without the team's yes.

**Style:** flat, bold shapes with clean edges, like a cut-paper game. No photo textures, no realistic fire, no plastic 3D, no outlines, no drop shadows. Everything is drawn in code, so there are no image files.

| Part | Approved look |
|---|---|
| **Waste** | Three flat layers with slow waves: teal 15%, mint 29%, green 56% of the height. The colours are decoration, not food types |
| **Levels** | Top edge at 874 empty, 500 half, 215 full, 62 overfilled, on an 844-high screen |
| **Bubbles** | About 6 normally, up to 18 when overfilled. Soft white; orange near the brim when overfilled |
| **Overfilled** | Top layer turns orange and keeps heaving. It never settles |
| **Drop** | The layers melt into one round drop that keeps its three colours, then glows white from inside |
| **Embers** | 26 gold and mint dots pulled into the drop |
| **Burst** | White flash of about 0.1 s, a wobbling gold circle that fills the screen, 22 dark and teal streaks |
| **Shake** | Small tremble while charging, one kick of 13 px at the burst, gone in 0.4 s |
| **Flame** | Three nested flames, each made of three curling tongues: dark outside, teal, then mint to white. Never orange, because gas burns blue-green |
| **Sparks** | 9 dark and teal dots drifting up |
| **Number** | Counts up and lands with the only bounce in the app |
| **Sound** | Rising whoosh, soft low boom, a burn that fades out. Made in code, starts only after the slide |

**Timing from the slide:** melt 0.2 s, charge 1.1 s, burst 2.6 s, number from 3.0 s, buttons by 3.9 s.

New screens reuse these shapes. The host's small bins use the same three layers.
