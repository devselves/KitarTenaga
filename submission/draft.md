# FRJ Innovation Challenge: submission draft (v3, 14 Dec 2026)

Problem statement 2: Renewable Energy Adoption Pathway (Green Economy).
Working name: **Kitar Tenaga** ("cycle energy"). Name not yet checked for existing use.

Positioning (decided 14 Dec): Kitar Tenaga measures what each kitchen's food waste is worth as cooking gas, then finds the neighbours that make a shared digester pay. The cluster map is the headline; the virtual pilot is what makes each pin's number trustworthy. Short line: "One kitchen is too small. We find the neighbours." Say "we found no tool that does this for a Johor kitchen", never "first": sizing tools exist for farms and treatment plants abroad (see `research/business-and-competitors.md`, section 5).

Everything in brackets [ ] must be filled in or checked before submitting. Sources for every figure are in `research/food-waste-energy.md`.

---

## 1. The problem in our own words (limit 100 words)

<!-- PROBLEM START -->
Who: Johor's caterers, food courts and factory canteens, among 15,727 food and beverage establishments (2022).

Problem: they throw away kitchen waste daily while buying fossil cooking gas; commercial LPG cost RM70 per 14 kg cylinder in 2025, against RM26 subsidised. Biogas is proven, but an owner cannot tell whether their volume justifies a digester, which renewable option suits them instead, or how to pay under changing rules.

Impact: unsolved, they keep paying for fossil gas, food stays about 40% of Johor's landfill waste, releasing methane, and the GTFS 5.0 green loan guarantee closes by 31 December 2026.
<!-- PROBLEM END -->

## 1b. Why does this happen? (limit 80 words)

<!-- WHY START -->
The obvious cause is cost. The deeper cause is that nobody can show an owner the answer before they pay. Food waste differs in every kitchen, so the only proof is a lab test or the digester itself. Those offering advice sell a machine or a solar system. Renewable tools and schemes focus on electricity and rooftops, not cooking gas. Subsidised LPG hides what the waste is worth, and one kitchen alone is too small, with nobody coordinating neighbours.
<!-- WHY END -->

## 2. Our solution (limit 250 words)

<!-- SOLUTION START -->
Kitar Tenaga shows a Johor food business what its food waste is worth as cooking gas, and finds the neighbours that make a shared digester pay. A virtual pilot simulates a digester on the kitchen's own waste before anyone buys.

Waste diary: for seven days, a scale under each sorted bin sends each weight and a photo to the app. Nobody types; bills are read from photos.

The Lab simulates: code, not the AI, runs published formulas. Published data per waste type feed the Buswell equation, which sets the ceiling; kinetics give daily gas for thirty days.

Report: digester size, break even volume, cylinders and ringgit saved. Example: 400 kg a day replaces about 52 to 94 cylinders a month; the range reflects the model's tested error.

Cluster map: every diary becomes a pin. The map groups kitchens and households until their combined waste passes break even, and shows where the shared digester should sit. Points: each kilogram a neighbour sends earns points, redeemed like credit card cashback and paid from the gas savings.

Other paths: Green Electricity Tariff, Solar ATAP, selling used oil, composting. Each path shows how it is paid for: savings, a green loan, GITA, or "no scheme confirmed".

Safety rules block indoor gas storage, burning and homemade biodiesel.

It needs no site, lab or special data. It screens before a lab test or purchase, never replacing one. Pilot: one Johor food court cluster and one digester supplier, plus TNB and the council.
<!-- SOLUTION END -->

## 3. Team roles (form field: "What does each member bring to the team?", one line per member)

<!-- ROLES START -->
Irfan: technical lead. Builds the simulation engine, the Lab formulas and the mockup data, and built the handheld device the bin scale design is based on.
Celine: AI engineer. Designs and builds how the AI explains each result in plain language, while the code does the calculating.
Iman: analyst. Researches the market, policies and financing schemes, and checks every figure against its source.
<!-- ROLES END -->

Kitar3D is not mentioned anywhere in the entry (decided 14 Dec). Roles confirmed by the team on 14 Dec: Irfan technical lead, Celine AI engineer, Iman analyst. The wording after each title is ours; adjust it if it does not match what each person did.

Why we care (team's own words, 14 Dec; used in section E of the video): waste never gets solved because people see it as unimportant, and we want to make it matter.

## 4. AI tools used (named in the form)

- Claude (Anthropic), through Claude Code: research, drafting and code.
- [Add every other tool actually used, for example the image or video tools used for the mockup and video.]

## 5. Persona and example data (all fictional)

Use these in the mockup and video. Every name below is invented; say "example" on screen.

| Item | Value |
|---|---|
| Site | Dapur Sri Kenari Katering, a central kitchen in Pasir Gudang cooking for three factory canteens (fictional). At 400 kg a day she passes break-even alone; her pin sits on the map outside the cluster |
| Map cluster | A food court at 150 kg a day, run by one operator who would host the digester, with a canteen (60 kg), a restoran (45 kg), a kopitiam (25 kg) and 40 homes (40 kg) nearby. All fictional. Alone its payback is 10.6 years; with the canteen and restoran it passes the 7-year target at 255 kg (6.9 years after cashback); with all four it reaches 320 kg and 5.7 years |
| User | Kak Ros, the owner; Siti, a kitchen helper who sorts the waste into the three bins (fictional) |
| Food waste | 400 kg a day on average from the kitchen (430, 410, 440, 420, 460, 460 and 180 on the half-day Sunday). Used cooking oil is logged separately and not fed to the digester |
| Cooking gas | About 120 cylinders' worth (14 kg) a month. Savings can never exceed this |
| Electricity | TNB bill of about 30,000 kWh a month (example) for cold rooms and kitchen equipment |
| Supplier quote for a digester | RM250,000 (example; the only Malaysian prices found were RM200,000 to RM450,000, size not stated) |

What the Lab shows. All figures come from one model, the same one the mockup runs (recomputed 12 Dec 2026; script: `submission/model.py`):

- Diary mix: 120 kg rice and noodles, 220 kg vegetables and fruit, 60 kg meat and fish a day.
- Dry matter by type (37.8%, 19.6%, 43.1%; Al-Wahaibi et al. 2020, Table 1) gives 114 kg dry matter; at 93% organic (assumption) that is 106 kg of volatile solids (VS) a day.
- Buswell ceiling 0.527 m³ CH₄ per kg VS (from Walker's measured composition; assumed the same for every type). Forecast = 80% of the ceiling (our factor).
- Net heating values: methane 35.88 MJ/Nm³, LPG 46.04 MJ/kg (`evidence/16a`, `16b`). Same burner efficiency assumed.
- Range shown = forecast minus 30% (the backtest error) up to the theoretical ceiling.

| | Low (forecast − 30%) | Forecast | Ceiling |
|---|---|---|---|
| Methane per day | 31 m³ | 45 m³ | 56 m³ |
| LPG replaced per month | about 52 cylinders | about 75 | about 94 |
| Saving per year, commercial LPG at RM70 | about RM44,000 | about RM62,900 | about RM78,600 |
| Simple payback on RM250,000 at RM70 | 5.7 years | 4.0 years | 3.2 years |
| Saving per year, subsidised LPG at RM26 | about RM16,400 | about RM23,400 | about RM29,200 |
| Simple payback on RM250,000 at RM26 | 15.3 years | 10.7 years | 8.6 years |

These replace the earlier 49 to 90 range, which used a flat yield per wet kilogram and could not be reproduced by the Lab's own formula.

Break-even: with a RM250,000 quote, commercial LPG and a 7-year payback target, a digester needs roughly 180 to 325 kg of food waste a day (227 kg at the forecast). A single stall at 15 kg a day is far below that, so the app sends it to the cluster map, the Green Electricity Tariff and used-oil sales.

Electricity path (GET): the premium and whether subscribers avoid the monthly fuel surcharge (AFA) come from a secondary source (3 sen/kWh premium for a 3-year subscription; AFA of 3.59 sen/kWh in July 2026). Take the current rate from TNB's GET page before putting any ringgit figure on screen.

Digester size: 106 kg VS a day gives about 48 to 66 m³ at the loadings Walker's plant ran (2.2 and 1.6 kg VS per m³ per day). The simulation uses a 54 m³ tank, so the 460 kg days trip the overfeeding warning and Sunday trips the half-day warning (no longer shown in the mockup).

Backtest behind the 52 to 94 range. It is no longer shown in the mockup (an owner wants the answer, not the error analysis) and is said in one sentence of the video narration (details in `research/food-waste-energy.md`, section 5):

| Plant | Measured, m³ CH₄ per kg VS | Model forecast (80% of the Buswell ceiling) | Error |
|---|---|---|---|
| Walker 2017, London, 2 m³ | 0.596 | 0.422 | 29% too low |
| Banks 2011, UK, full scale | 0.398 | 0.422 | 6% too high |

Say "within about 30% on two published plants", never "validated". Walker's figure is above the theoretical ceiling, so it is an upper bound.

Household example (fictional): Puan Aini, a family of four in a terrace house nearby, about 1 kg of food waste a day. Result: 0.08 to 0.14 m³ of methane, about 25 to 40 minutes on one burner (assumes a 2 kW burner, not sourced), worth 11 to 20 sen at subsidised LPG. Verdict: not worth a digester; join a cluster on the map. 400 such households equal the caterer's 400 kg.

Limits to state honestly in the video: these figures leave out running costs (maintenance, labour), the digestate that has to be handled, and the electricity used by the plant, so the real break-even is higher.

## 6. Mockup screens (two, built)

**Live web version (built and deployed 14 Dec, evening): https://kitar-tenaga.nazrijz336.workers.dev** This is the one to record. It is a five-step, end-to-end flow beside a real OpenStreetMap street map of Pasir Gudang (1 Measure: seven days of scale readings, the food court alone is too small; 2 Pool: tap neighbours until the shared digester pays back; 3 Points: what each neighbour earns and what the host keeps; 4 Pay: gas savings, green loan guarantee, tax allowance, and the other paths; 5 Start: neighbours confirm, lab test, two quotes, loan and council approval, install and start-up, then the daily loop of sort, weigh, collect, digest, cook, points). Each step ends in a "Next" button. It runs as one static page on Cloudflare Workers (source: `submission/web/public/index.html`, config `submission/web/wrangler.jsonc`; redeploy with `wrangler deploy` from `submission/web`). It is public: anyone with the link can open it. Tested live in a browser by clicking through all five steps: map tiles load, tapping two neighbours moves the payback from 10.6 to 6.9 years, step 3 shows RM315 cashback against RM3,025 kept, and step 4 shows 17 days. The order of step 5 is our proposed process, not one confirmed with a supplier, bank or council.

**Daily app (added 14 Dec, late):** a sixth screen, reached from "Open the daily app" at the end of step 5 or the "Daily app" link in the header, shows the product in daily use. Member view (the factory canteen): cashback this month with points ticking up, live readings from three bin scales with nothing typed, where today's waste goes (digester with kilograms and pickup time, used oil to a collector, non-digestible items to general waste), and 14 days of stored history. Host view (the food court): digester intake today against the 255 kg it needs, intake by member, gas made, cashback owed, and a next action naming which neighbours to invite. Every reading is generated by a timer: the scale device is not built, nothing is stored on a server, no cashback is paid and the routes are examples. The page says "A simulated day".

**Welcome page (added 14 Dec, late):** the site now opens on a welcome page: the headline "Johor buries its own cooking gas.", a two-sentence problem statement, six evidence cards that each link to their source (40% of Johor landfill waste is food; 15,727 food and beverage businesses; RM70 against RM26 a cylinder; up to 97.3 kg of food wasted per person a year; 1,008 m³ of biogas from 4,574 kg at Walker's London plant; GTFS 5.0 closing 31 Dec 2026), why it is not solved, and what Kitar Tenaga does. Five of the six figures have screenshots in `evidence/` (03a, 11a, 01a, 05a, 07a); the 97.3 kg figure was read from The Star but has no screenshot. "See what Johor could gain" opens the Johor view; "The problem" in the panel header reopens the page. Links with `?step=`, `?level=` or `?state=` skip it.

**Opening and motion (added 14 Dec, late):** the page opens on the Johor level; the yearly figures count up, the district bubbles pulse, "Zoom in to one kitchen" flies the map from the state to the Pasir Gudang cluster, joined neighbours get animated lines flowing to the host, and a green ring bursts when payback first drops to 7 years or less. Motion is switched off for visitors whose device asks for reduced motion. `?step=1` opens straight on the steps.

**Johor level (added 14 Dec, late):** a fourth map level simulates every household in all ten Johor districts. Inputs: Census 2020 district populations (DOSM, read via citypopulation.de; state total 4,009,670), food waste of up to 97.3 kg a person a year (DOSM, evidence 02), 3.8 people a household (the national Census 2020 average, since Johor's own figure was not found), and our model's 0.187 cylinders a month per kg a day. A slider sets the share of homes taking part. At 100%: about 1,055,000 homes, 1,069 tonnes a day, about 200,000 cylinders a month, about 3,340 shared digesters of 320 kg. At 10%: 107 tonnes, about 20,000 cylinders, 334 digesters. The panel leads with three yearly gains (added 14 Dec, late). At 100%: about RM168 million of cooking gas no longer bought at RM70 a cylinder (RM62 million at the subsidised RM26), 2.4 million cylinders, 390,000 tonnes of food waste kept out of landfill and about 289,000 tonnes of CO2e avoided. At 10%: RM17 million (RM6.2 million), 240,000 cylinders, 39,000 tonnes, about 29,000 tonnes of CO2e. The CO2e factor is 0.741 kg per kg of waste, measured at Walker's UK plant (evidence 05a), so it is one plant's figure and not a Malaysian landfill factor. The ringgit figure is the value of gas replaced, before digester, collection and running costs, and households buy LPG at RM26, so RM70 applies only where the gas replaces commercial LPG. Limits to state: 97.3 kg is DOSM's upper figure, so this is a ceiling; it counts household waste only; no roof or home is plotted, only ten district totals; full participation is not realistic; it assumes all of that waste reaches a digester and all the gas is used. The 1,069 tonnes is about a third of the 3,223 tonnes of food waste a day Johor reported for Ramadan 2025 (evidence 01), which also includes businesses, so the two figures are consistent in scale but not a check of each other.

What it adds over the artifact mockup: a real map with a 1 km circle around the host; three map levels (Cluster: pins; Area: one bubble per area; Council: one total); homes shown only as a group; and stated limits of 100 members a cluster and 1,000 pins a view (the 100-member limit is enforced in code; the 1,000-pin limit is only stated, since the demo has five sites). Every site, area and total is invented and the page says "Example data". The site positions are arbitrary points in Pasir Gudang and do not refer to real businesses. The map needs the OpenStreetMap credit in frame, which the page shows at the bottom right.

Clickable mockup: https://claude.ai/artifact/LHWhWymeMMkHeLZcWBDcZV (private until shared). Two tall phone screens (390 wide) in one flow; press Play on a screen to use it. English only. Rebuilt on the evening of 14 Dec after the team asked for a clear user flow, a focus on points, and only the Map and Paths screens. Both screens were rendered in a browser and checked before publishing. Source: `submission/mockup/gen.py`; the earlier seven-screen version is kept in `submission/mockup/gen.full.py`.

A three-step bar sits at the top of both screens: 1 Find neighbours, 2 Earn points, 3 How to pay.

1. **Map** (file `Pool.dc.html`; steps 1 and 2). Headline "One kitchen is too small. Add the neighbours." A map with the food court (150 kg, hosts the shared digester) and four neighbours (canteen 60 kg, restoran 45 kg, kopitiam 25 kg, 40 homes 40 kg; all fictional). Tap a pin, or its row below, to join it. Three numbers update: kg pooled, cylinders a month, payback after cashback. A verdict line turns green at a 7-year payback. Below: "Neighbours earn points", one row per neighbour with monthly points and cashback (10 points a kg, 100 points = RM1), and what the host pays from its gas savings. Button: "Next: how to pay for it".
2. **Paths** (step 3). "How the shared digester gets paid for": gas savings, the GTFS 5.0 green loan guarantee with its countdown (17 days on 14 Dec; 16 on 15 Dec), and GITA ("rules change 1 Jan 2027, proposed"). Then "If the cluster does not pay": green electricity, rooftop solar, selling used oil, composter. Then "Before anyone buys": lab test, two quotes, council approval, fertiliser outlet.

Numbers on the Map (same model as section 5; payback = RM250,000 over gas savings of RM157.20 a year per kg a day, minus cashback of RM36.50 a year per neighbour kg a day):

| Joined | Pooled | Cylinders a month | Payback after cashback | Cashback a month |
|---|---|---|---|---|
| Food court alone | 150 kg | 28 | 10.6 years | none |
| + canteen | 210 kg | 39 | 8.1 years | RM180 |
| + restoran | 255 kg | 48 | 6.9 years | RM315 |
| + kopitiam and 40 homes | 320 kg | 60 | 5.7 years | RM510 of about RM4,190 gas savings |

What the mockup no longer shows: the waste diary, the 30-day simulation, the tap-a-number Lab, the backtest and the single-kitchen report. They remain part of the product as described in the solution text and in section 5, and the Map's three numbers are their output. If a judge asks to see them, say the mockup shows the user flow and the engine runs behind it.

## 6b. Kitchen device: ESP-Mosaico as a live data feed (designed, not built)

Automation rule (decided 12 Dec 2026): the user never types a weight or any other number. Each waste type has its own bin on its own platform, so the type comes from which bin was weighed and no AI guess or staff confirmation is needed. LPG and TNB use are read once from photos of the bills. The Lab follows the same rule: it reruns every formula whenever a new weight arrives, so no one updates it by hand. Its inputs are of three kinds: live data from the scales (automatic); fixed constants such as heating values and published dry matter (never change); and prices and policy dates, which would be re-fetched from their named sources on a schedule and shown with an "as of" date (not built; no official price feed has been found, so a changed figure must be flagged, not silently applied). The two assumptions (the 80% factor and the kinetics constant) stay fixed until an installed digester sends real gas data, when the model can calibrate itself. A phone-only manual diary remains as the fallback for a site with no device, because the device is not built yet.

Role (decided 12 Dec 2026): the ESP-Mosaico (ESP32-S31, touch screen, Wi-Fi) sends data to the server in real time. Its camera is used only to see conditions: a still image of the bin, so staff or the server can check what is in it (how full, plastic or bones mixed in, spoiled waste). The camera does not identify the waste type or replace the weight; the type comes from which sorted bin is on the platform.

| Need | Design | Status on 12 Dec 2026 |
|---|---|---|
| Weigh the bin | A floor platform with four load cells and an I2C weighing chip (for example NAU7802) on the device's expansion bus | Not built. The bus works from Lua (an I2C scan was verified); no load cell has been wired or calibrated |
| See conditions | The camera module; the server fetches a still with each weight | Verified on our unit (640 × 360 JPEG in about 2.6 s). What counts as a bad condition, and whether a person or the AI flags it, is not decided |
| Know the waste type without typing | One platform per sorted bin (rice and noodles; vegetables and fruit; meat and fish), each with its own ID | Not built. Depends on staff sorting into the right bin; the condition photo is the check |
| Read LPG and TNB use without typing | The AI reads the figures from a photo of each bill, once, and the app shows what it read | Not built or tested. A misread bill gives a wrong payback, so the read value must stay visible |
| Send data in real time | A Lua script on the device serves the latest reading over HTTP and the server polls it every second or two. The firmware has no HTTP client or MQTT module, so the device cannot push | The Mosaico project already runs a live twin feed this way; not tested for weight data |
| Last a kitchen shift | The platform holds a power bank and feeds the device over USB-C | Not measured. Our estimate: roughly 150 to 300 mA, so the 65 mAh cell lasts minutes and a 10,000 mAh bank a day or more |
| Later, on an installed digester | The same feed carries gas flow and temperature from certified meters, so the forecast is checked against real output | Roadmap only |

What the device can and cannot measure (assessed 12 Dec 2026; sensor claims are from general knowledge and not yet sourced):

| Measurement | Caterer | Household | Honest status |
|---|---|---|---|
| Weight | Floor platform per bin | A small countertop scale version | Feasible; not built |
| Bin condition | Camera still | Camera still | Camera verified on our unit |
| Methane | Only once a digester exists: a gas flow meter for volume and an infrared (NDIR) sensor for methane percentage, which is what Walker's plant used | Not applicable: a household has no digester, and a waste bin gives off no methane worth measuring in a day | Roadmap. Cheap hobby gas sensors (MQ type) read parts per million for leak alarms; they cannot measure biogas at around 60% methane and are damaged by its hydrogen sulphide |
| Consistency (how wet or solid the waste is) | Not measurable by this device. The model takes dry matter from published values for each bin's waste type | Same | A true reading needs drying a sample in an oven (a lab test). Do not claim the device measures it |

Limits to state: the stock firmware has no login on its API and exposes the Wi-Fi password, so it runs on a private hotspot until that is fixed; "real time" means a reading every second or two, not a stream; the platform's capacity must be chosen from real bin weights. In the video, do not show or claim live weighing unless it works on camera; otherwise say it is the next build.

## 7. Video plan (3 minutes or less); full script in `video-script.md`

| Section | Time | Beat |
|---|---|---|
| A | 0:00 to 0:35 | Problem and why it happens: Kak Ros's bins beside her LPG cylinders; nobody can show her the answer before she pays. Chalk animation as background |
| B | 0:35 to 1:30 | The Map: tap neighbours until the food court's shared digester pays back within 7 years |
| C | 1:30 to 2:10 | Points rows (cashback for neighbours), then the Paths screen: how to pay, and the other paths. "Households use what they can. The rest powers a kitchen." |
| D | 2:10 to 2:30 | Team and roles |
| E | 2:30 to 2:55 | Why we care and why we are equipped; closing line "One kitchen is too small. Kitar Tenaga finds the neighbours." |

The form's video field also asks why the team wants to solve this and why it is equipped. The script in `video-script.md` covers all four required items and supersedes the timings above.

## 8. Checks before submitting

| Item | Status |
|---|---|
| RM70 commercial LPG price | Screenshot `evidence/01a` (The Star, 4 June 2025); price from May 2025; a later RM14 rise was reported without a date. Confirm the current price on a distributor or KPDN page |
| RM26 subsidised price, and which businesses may still use it | Minister said "we hope to continue" it for micro and small food traders (`evidence/02a`, 13 August 2025); a stated intention, no 2026 rule found |
| 40% food share of Johor landfill waste | Done: `evidence/03a` (The Star, 27 November 2024) |
| GTFS 5.0 ends 31 December 2026 | Done: CGC says until 31 December 2026 or until RM1 billion is approved, whichever is earlier; RM898.6 million left on 30 November 2026 (`evidence/07a`, `07b`) |
| GITA changes from 1 January 2027 | The Star confirms the extension to 2030 in general terms (`evidence/08a`); the solar detail comes only from a seller's page (`09a`) and is "proposed, subject to legislation". The problem text now says "changing rules". Capture the official Budget 2027 tax measures before stating details in the video |
| Heating values behind the cylinder example | Done: methane 35.9 MJ/Nm³ and LPG 46.0 MJ/kg (`evidence/16a`, `16b`). The example assumes the same burner efficiency for biogas and LPG, which is not sourced |
| 15,727 Johor food and beverage establishments | Done: DOSM, reference year 2022 (`evidence/11a`) |
| GET premium and AFA exemption | Secondary source only; confirm on TNB's GET page |
| Moving food waste between premises, and household drop-off | SWCorp rules for Johor not checked; a licensed collector may be required. The whole cluster map depends on it |
| Two example users on the map | Kak Ros (400 kg) passes alone; the food court (150 kg) needs neighbours. Say so in one sentence in the video or viewers will mix them up |
| Who hosts and runs a shared digester | The food court's operator in the example. No agreement between sites, and no split of savings, is designed |
| Similar tools | Sizing tools exist for farms and treatment plants abroad (FEAAD, EPA CoEAT) and home digesters exist (HomeBiogas). None found for a Johor food business with Malaysian prices, or for siting a shared digester from measured kitchen data. Three searches on 14 Dec; not proof that none exists |
| Points system (added 14 Dec) | Works like credit card cashback points: each measured kilogram a neighbour sends earns 10 points, and 100 points redeem as RM1, paid by the host out of its LPG savings. The example rate is RM0.10 a kg against a gross saving of about RM0.43 a kg (RM62,889 a year over 400 kg a day), so the host keeps about three quarters before running costs. The Map's payback is shown after this cashback. Design only. Open questions: whether redeemable points fall under any payment or e-money rule (not checked); redemption in cash or in kind (gas, fertiliser, lower disposal fee); weighting by waste type, since rice gives more gas than vegetables; weight can be faked by adding water or rubbish, so the bin photo is the check; a household's 1 kg earns 10 points, 10 sen a day or about RM3 a month, so its reward is small |
| Cluster map privacy | Show cluster totals only unless a business agrees to be shown. Not designed in detail |
| Cluster map as a case for lenders | No bank or scheme has confirmed it accepts such a record. Say "a measured case to bring to a lender", never "bankable" |
| Backtest | Run on two published plants: 29% too low on Walker, 6% too high on Banks. The 80% factor is our assumption, and Banks's own composition was not read. Do not say "validated" |
| Per-type methane yields | Not found. The model builds each type's ceiling from published composition (Al-Wahaibi et al. 2020) with the Buswell equation |
| Overfeeding warning level | Uses the loading Walker's plant ran at (1.6 to 2.2 kg VS per m³ per day), which is not a proven limit |
| Digestate outlet | Walker's plant struggled to find takers for its digestate. Name an outlet in the pilot plan |
| Burner assumptions | Same efficiency for biogas and LPG, and a 2 kW burner for the cooking-minutes figure: neither is sourced |
| ESP-Mosaico reuse | Built for another hackathon; check that hackathon's terms. Weighing dock and battery life are designs, not tested |
| Kitar3D | Cut from the entry on 14 Dec: not named, shown or reused in the texts, mockup, animation or video. No consent needed as long as that stays true |
| Eligibility | All three members live in Johor or are Johorean, and are 18 or older |

## 9. After the finalist announcement (23 Dec 2026)

- **Live site updated:** the GTFS countdown is replaced by "check first" (GTFS 5.0 closes 31 December 2026; an extension to 2030 is reported by The Star, but new terms are not published). The GITA line now says to confirm with MIDA. Step 2 has a switch between commercial gas (RM70) and subsidised gas (RM26). At RM26 the full 320 kg cluster's payback is about 20 years, so the host must be a kitchen that buys commercial gas.
- **Daily App design:** eight screens in Figma, https://www.figma.com/design/ctSgD1Y79DyTQe1f21ihhP. All names and numbers in it are examples.

### Daily App, waste-to-flame animation (23 Dec 2026)

`submission/app/index.html` is a working local page: the bin fills to 38.4 kg, the user slides to send, the layers gather into a drop, it ignites and the cashback appears. It is drawn in code (WebGL) with sound made in code, and its fonts are stored beside it, so it runs without internet. Weights are simulated and all figures are examples. `?auto` plays it without the slide; `?t=8.6` freezes one moment. It is not deployed. The effect order (charge, core, burst, reaction, sound, aftermath, number) follows a game-effects reel saved in SekerinShotto.

**One system: level in the kitchen, weight at the host.** The bin reports only four levels: empty, half, full, overfilled. Nobody in the kitchen needs an exact weight. The host's scale weighs the load once when it arrives, and that weight sets the cashback. So the system needs one scale at the digester and a simple level sensor (or the condition camera) in each bin. "About 20 kg" and "about 40 kg" are example figures for one bin size and must be set by weighing a real full bin. Keys 0 to 3 stand in for the sensor. No sensor is connected yet.

Knock-on change to make: the entry says the kitchen device weighs waste by type. That line, the section 6b weighing platform and the pitch wording need updating to match.

The level screen carries no words or weights: the height of the waste, its movement and an orange, heaving surface when overfilled show the state. The state is still announced to screen readers.

Figma: section "Daily App v4 (bin level, no numbers)" holds these screens. Screen changes go into Figma first, then code.

**Points only (decided 23 Dec 2026).** The Daily App shows points and no money: 1 kg weighed by the host earns 1 point, points last 12 months, and they are not exchangeable for cash. There is no payout, redemption or partner scheme for now, so no cashback MoU is needed. This replaces the cashback wording for the app; the live site, the submitted text and the video still say cashback (100 points = RM1).

The rules follow Gamuda Land's recycling points (https://gamudaland.com.my/earn-points-for-recycling, read 23 Dec 2026): paper 1 point a kg, 12 months, not cash. That scheme also redeems 100 points for RM1. Kitar Tenaga does not state a redemption value yet, because nothing can be redeemed. The screen shows whole points; the running total should be kept from the exact weight.
