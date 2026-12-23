# Kitar Tenaga

**One kitchen is too small. We find the neighbours.**

Restaurants and canteens throw away food every day. That food can become cooking gas, but one kitchen rarely has enough to make a digester pay. Kitar Tenaga finds nearby kitchens that can share one digester, shows when each bin is ready, and records what every kitchen sent.

Top 20 finalist, Future Ready Johor Innovation Challenge. Track: Green Economy, Renewable Energy Adoption.

## How it works

1. **Kitchen:** the screen shows the bin filling: empty, half, full or overfilled. Nobody weighs anything.
2. **Pickup:** the kitchen slides to send it.
3. **Host:** the site with the digester weighs the food once, on arrival.
4. **Result:** the food becomes cooking gas for the host, and the kitchen earns 1 point per kg. Points last 12 months and are not exchangeable for cash.

## Try it

- **Website:** https://kitar-tenaga.nazrijz336.workers.dev
- **Bin app:** download this repository and open `submission/app/index.html` in a browser. It works without internet. Press `1` for half, `2` for full, `3` for overfilled or `0` for empty, then drag the slider. Turn the sound on.

The website is an earlier version. It still shows a scale under each bin and cashback in ringgit; the bin app shows the current design.

## What is real and what is not

| Part | Status |
|---|---|
| Website and bin app | Working |
| Energy model | Working. Within about 30% of the results from two published digester plants |
| Bin levels and host weights | Simulated. No sensor or scale is connected yet |
| Kitchens, neighbours and amounts on screen | Examples |
| Digester, pickup service and host partner | Not in place yet |
| Rewards for points | Not available yet |

## What is in this repository

| Folder | Contents |
|---|---|
| `submission/app` | Bin app with the flame animation |
| `submission/web` | Website, hosted on Cloudflare Workers |
| `submission/mockup`, `submission/video` | Earlier mockup and the entry video |
| `submission/draft.md` | Working notes for the entry |
| `research` | Research notes with sources |
| `evidence` | Screenshots of the sources we cite. They belong to their publishers |

Map data © OpenStreetMap contributors.
