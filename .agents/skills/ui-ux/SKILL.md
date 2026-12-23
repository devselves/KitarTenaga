---
name: ui-ux
description: Kitar Tenaga design guide. Use before designing, changing or reviewing any screen, for colours, text, motion, sound and user flow.
---

# UI and UX guide

**The idea:** your waste fills the screen, then becomes a flame. The user is a kitchen worker with wet hands, in a hurry, looking from a metre away.

**Locked on 23 December 2026:** the product decisions in `AGENTS.md`, the colours, text and motion rules below, and the effects in `game-look.md`. If a task needs one of them changed, stop and ask the team. New screens are allowed when they follow these rules.

## Before you design

Answer these in one line each. If you cannot, do not draw yet.

1. Who is looking, and what do they need right now?
2. What is the one thing to notice?
3. What is the one thing to do?

## Screen rules

- One main thing and one action per screen. If a picture says it, remove the words.
- Never ask the user to type or to do the same step twice.
- Show what happens next after every action.
- Every screen needs its empty, normal, problem and offline states.
- Do not make it look like a dashboard: no rows of cards, no charts without a decision behind them.

## The main flow

Bin fills > slide to send > pickup tracking > host weighs > flame and points > month of points

No points appear before the host has weighed the food. The host sees every bin and collects the fullest first.

## Colour

| Name | Value | Use |
|---|---|---|
| Background | `#0E1F1C` | Dark screens, and all text on bright colours |
| Panel | `#16302B` | Cards, slider track |
| Line | `#2A4A43` | Dividers only, never text |
| Text | `#DFF5EA` | Main text on dark |
| Muted | `#9DBFB2` | Second-level text on dark |
| Green | `#6FD08C` | Live, good, main action |
| Gold | `#F5D36B` | Points only |
| Orange | `#FF9A4D` | A problem only |
| Mint, Teal | `#C4EFD1`, `#3FA79C` | Waste layers and flame |

Each colour has one meaning. On green, gold, orange, mint or teal, use the dark background colour for text: light text on green has a contrast of only 1.7 to 1, while dark text has 9 to 1. Aim for at least 4.5 to 1. Never use colour alone: overfilled also heaves and bubbles.

## Text

- Space Grotesk Bold for big numbers and titles. Inter for everything else.
- Sizes in use: 80 for the main number, 28 for titles, 17 for normal text, 13 for small notes. Nothing important at 13.
- Plain words, short labels, a verb on every action: "Slide: send it".

## Touch

- Main actions are at least 60 high and sit near the bottom, within thumb reach.
- Use a slide for anything that sends a truck, so a wet hand cannot trigger it by accident. Everything must also work with a keyboard.

## Motion and sound

- Interface movement takes 150 to 250 ms, fast at the start and gentle at the end.
- The flame is the exception, because it is the reward. Order: charge, core, burst, shake, sound, embers, number. Only the number bounces.
- Move and fade things. Do not animate width or height.
- With reduced motion on, skip the shake and the flight and show the result.
- Sound starts only after the user acts, and no message depends on it.

## Review before showing anyone

- [ ] Can someone say what to do within three seconds, without help?
- [ ] Is there one main thing, and does each colour keep its meaning?
- [ ] Does any text overlap, wrap badly or touch an edge at 390 x 844?
- [ ] Do the numbers agree on every screen?
- [ ] Do the empty, problem and offline states exist?
- [ ] Does it work with a keyboard and with reduced motion?
- [ ] Are examples and estimates marked?

## Known gaps

- No kitchen worker has tried it yet. That matters more than another redesign.
- Overfilled shows no "swap the bin" sign. Test whether people understand it first.
- The bin app has no offline or sensor failure state.
- Set-up, offline, delivery check and payment designs are in an older style.

When you borrow a pattern from another app, copy how it works, not how it looks.
