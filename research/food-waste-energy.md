# Food waste to energy: what is proven, and what the weak points showed

Researched 10 Dec 2026 for the FRJ Innovation Challenge entry (problem statement 2, renewable energy adoption by Johor businesses).

**Status of the evidence.** Most figures come from search-result summaries, not full papers. The Walker et al. 2017 and Banks et al. 2011 figures are confirmed from their abstracts (University of Sheffield repository and FAO AGRIS); their full texts returned HTTP 403 from the Southampton repository. Walker's full text was later read from the White Rose accepted version (see section 5, which corrects the "best case": the feed was only about half catering waste and the yield exceeds the theoretical ceiling); Banks's full text was not read. The Walker plant was heated: its abstract says it "used 49% less heat energy by being housed in a greenhouse" (screenshot `evidence/05b`), so its yield comes from a heated digester. Whether Banks's 405 kWh is electricity or total energy remains unverified; the abstract calls it "potential recoverable energy". Open the primary source before any number goes into the 100-word problem or 250-word solution. Figures marked "to cite" are standard reference values not looked up in this session.

## 1. Headline finding: the economics

- A fictional restaurant with 15 kg of food waste a day would save about **RM47 to RM128 a month** (conservative default) and at best about RM234 a month. The best case needs both the best field yield and the RM70 commercial LPG price, and small food businesses may still be on subsidised LPG at RM26.
- The only digester prices found are **RM200,000 to RM450,000** for a commercial biodigester system (size not stated, UiTM study) and **RM4.56 million** for a whole public digester hub at an Ampang food court.
- At those prices **a single restaurant never pays back** (RM1,500 to RM2,800 a year in savings). A shared digester at a site with hundreds of kilograms a day might (see section 4, illustrative only).
- So the engine must output a **break-even kg per day**, and tell kitchens below it that a digester is not worth it, sending them to the Green Electricity Tariff (GET) and used-cooking-oil sales instead.

## 2. Which conversion routes are proven

| Route | Proven? | Key figure (from search summaries) | Use in the app |
|---|---|---|---|
| Anaerobic digestion (AD) to biogas, burned as cooking gas | Yes. AD is mature and used at industrial scale worldwide | Lab tests: 0.27 to 0.64 m³ methane per kg volatile solids (review). School canteen, Tanzania: 426 L gas per kg volatile solids (Gyalpo 2010). Micro-scale plant in Camley Street Natural Park, London: 4,574 kg of commercial food waste (collected by cargo bicycle) over 319 days in 2014 gave 1,008 m³ biogas at 60.6% methane, i.e. 0.134 m³ methane per kg wet waste and an average feed of about 14 kg a day (Walker 2017, abstract; heating unverified). Reported carbon reduction: 0.741 kg CO2eq per kg of waste treated | Core method. This is **heat**, not electricity |
| AD to electricity | Yes, at full scale | UK full-scale plant fed mainly with household kitchen waste, monitored 426 days: "potential recoverable energy was 405 kWh" per tonne of input; biogas 642 m³ per tonne volatile solids at about 62% methane (Banks et al. 2011, abstract; whether 405 kWh is electricity or total energy is unverified) | Large waste producers only |
| Used cooking oil to biodiesel | Yes, industrial | Lab yields 89% to 97.5%; product can meet EN 14214 (at least 96.5% methyl ester) | Sell the oil to a collector (RM1 to RM3 per kg reported; MPOB reference price portal since March 2026). DIY biodiesel blocked: methanol and lye are hazardous |
| Burning or incinerating food waste | The technology works; food waste is a poor fuel | Net heating value about 4 MJ/kg, against 36 MJ/kg for plastic (VALORGAS) | Never recommend. Open burning is prohibited under the Environmental Quality Act 1974, section 29A (to cite) |
| Pyrolysis, hydrothermal carbonisation, hydrothermal gasification | Readiness not confirmed by the search; reviews describe them as promising | None for small scale | Roadmap only |
| Microbial fuel or electrolysis cells | Readiness not confirmed by the search | None | Leave out |
| Dark fermentation (hydrogen) | Low technology readiness (review) | None | Leave out |

Field findings that matter for the pitch:

- Six small food-waste digesters (1 to 25 m³) were found unlikely to meet all of a household's gas needs; a backup fuel is required (Lou, Nair and Ho). Biogas is a partial LPG replacement, and households are the wrong target.
- A prefab home unit takes 6 to 8 L of food waste a day plus an equal volume of water (manufacturer figures), so roughly twice the feed volume leaves as liquid digestate. A shop-lot needs space and a use for it.
- Warmth helps: Johor's 27 to 32 °C suits digestion. One dissertation estimates 5 °C more could roughly double small-digester output (single source, indicative).

## 3. Weak points checked

| Weak point | What the research found | Effect on the plan |
|---|---|---|
| Daily food waste of a typical small food business | No published kg per day per outlet for Malaysia. One study: 84.75 kg per week of plate waste (about 12 kg a day), restaurant type unstated | Open. Label the persona figure as an assumption, or weigh one day of waste at two or three Johor eateries (no personal data) |
| Real methane yield against Buswell theory | Lab 0.27 to 0.64 m³ per kg volatile solids; field 0.134 m³ per kg wet from a London plant fed about 14 kg a day of commercial food waste (heating unverified) | Default to the low end; show theory, lab and field side by side |
| Food waste composition inputs | Malaysian food waste: moisture 65.9% to 71.5%, crude fat 13.1% to 20.2%. Carbon-to-nitrogen ratio conflicts (4.45 to 15.45 in one study, 20 to 25 in another) | The ratio depends on the mix, which is where "compare and advise" helps. The table needs more sources |
| LPG savings | From 1 May 2025 eateries were told to use the commercial 14 kg cylinder (RM70) instead of the subsidised one (RM26). In August 2025 the Cabinet let micro and small food businesses keep subsidised LPG. An undated report mentions a RM14 rise for commercial cylinders. No 2026 rule confirmed | The persona must be a business paying commercial LPG: a caterer, central kitchen, food court or factory canteen |
| Fallback without a roof | GET is open to all TNB consumers. No Malaysian rule found on Solar ATAP for tenants; landlord consent assumed | Fallback: GET. Solar ATAP only with the landlord's consent |
| Financing for a small digester | GITA lists biogas under the Project route (business projects). Own-use equipment goes through the Asset route and must be listed in MyHIJAU. Applications close 31 Dec 2026; a Budget 2027 revision is reported. GTFS 5.0 also ends 31 Dec 2026 | **No confirmed financing route for a small digester.** Update 11 Dec: Budget 2027 (9 Oct 2026) extends GITA to 31 Dec 2030 under new tiers from 1 Jan 2027; solar and integrated waste management leave the GITA Project route, while specified assets may still qualify under GITA Assets (The Star, MIDA). No GTFS extension past 31 Dec 2026 found. A live example for the policy-watch screen |
| Central food-waste plant in Johor | Correction: the Tex Cycle plant at Bukit Pasir is a 3.5 MW plant fed with palm oil mill effluent, not food waste. No food-waste plant in Johor confirmed | Drop the "send to a central plant" branch |

## 4. Worked examples (fictional, illustrative)

Assumptions: net heating values methane 35.9 MJ/Nm³ (8,570 kcal/Nm³) and LPG 46.0 MJ/kg (10,997 kcal/kg, "LPG (average)"), from Engineering ToolBox, screenshots `evidence/16a` and `16b` (figures computed earlier with 35.8 MJ/m³ move by under 1%); same burner efficiency for biogas and LPG; 30% solids and 90% volatile share for the low case.

**Single restaurant, 15 kg a day (an assumption):**

| | Default (lab, lowest yield) | Best case (field, Walker 2017) |
|---|---|---|
| Methane per day | 1.1 m³ | 2.0 m³ |
| Heat per day | 39 MJ (about 11 kWh of heat) | 72 MJ (about 20 kWh of heat) |
| LPG equivalent per month | 25 kg, about 1.8 cylinders | 47 kg, about 3.3 cylinders |
| Saving per month, commercial LPG at RM70 | about RM128 | about RM234 |
| Saving per month, subsidised LPG at RM26 | about RM47 | about RM87 |

**Shared site, 450 kg a day (for example 30 stalls at 15 kg each; an assumption):**

| | Default | Best case |
|---|---|---|
| LPG equivalent per month | about 55 cylinders | about 100 cylinders |
| Saving per year at RM70 | about RM46,000 | about RM84,000 |
| Simple payback on RM200,000 to RM450,000 | about 2.4 to 9.8 years across the two cases and price range | |

The payback line combines a price of unknown size with assumed waste volumes. It shows the direction (shared sites can pay back, single kitchens cannot), not a figure to quote.

## 5. Backtest of the model against published plants (run 11 Dec 2026)

Walker et al. 2017 was read in full (accepted version, White Rose). Table 1 and section 3 give what the abstract does not:

| Item | Value |
|---|---|
| Digester | 2 m³, mixed, heated by an internal hot-water exchanger (average 80 W), 35.7 °C, housed in a greenhouse |
| Feed | 14.3 kg a day wet, 3.22 kg a day volatile solids (22.5% of wet weight) |
| What the feed was | Not food waste alone: catering waste "over 52%", waste oats 17%, plus apple pomace, café waste, tea leaves and soaked paper bin liners |
| Loading | Average 1.6 kg VS per m³ per day (about 2.2 from day 235); retention time 127 days |
| Yield | 220 m³ biogas per tonne fresh matter at 60.6% methane; 595.5 m³ CH₄ per tonne VS |
| Instability | Ammonia rose and volatile fatty acids followed once the feed became mainly food waste (from day 294); fixed with trace elements (Mo, Ni, W, Se, Co) |
| Plant's own energy use | About 70 W electricity and 80 W heat, against about 19 kWh a day of methane |
| Digestate | "demand for the digestate was limited and caused issues throughout the testing period" |
| Economics | "not favourable"; the plant needed grant funding |

Backtest. The Buswell equation was run on the paper's own average elemental composition (49.0% C, 6.2% H, 34.8% O, 2.92% N of total solids; the paper's sentence lists H and O in the other order, which cannot be right, so this reading is ours). That gives a ceiling of 0.527 m³ CH₄ per kg VS.

| Plant | Measured (m³ CH₄ per kg VS) | Share of the Buswell ceiling | Model at 80% of ceiling (0.422) |
|---|---|---|---|
| Walker 2017, London, 2 m³ | 0.596 | 113% | 29% too low |
| Banks 2011, UK, full scale (642 m³ biogas per tonne VS at 62% methane) | 0.398 | 75% | 6% too high |

What this means:

- **Walker's reported yield is above the theoretical maximum.** Likely reasons (ours, not the paper's): the feed sat in an acidic pre-digester, where volatile acids are lost when solids are dried, so VS is under-measured; and the paper does not say the gas volume was corrected to standard conditions. Treat 0.134 m³ per kg wet as an upper bound, not as a "field-proven best case" for kitchen waste.
- **With two plants the model's error is roughly ±30%.** The Banks comparison uses Walker's elemental composition, because Banks's was not read. Two plants are not a validation.
- **The 80% factor is our assumption**, not a sourced degradability.
- Sizing rule that follows: digester volume = VS per day ÷ loading. For the 400 kg-a-day example (106 kg VS a day from the per-type dry matter): about 66 m³ at 1.6 and 48 m³ at 2.2 kg VS per m³ per day. These are the loadings Walker's plant ran at, not proven limits.

**Worked example recomputed on 12 Dec 2026.** The 400 kg-a-day example now comes from this model alone: dry matter by type gives 106 kg VS a day, the forecast (80% of the ceiling) gives 45 m³ of methane and about 75 cylinders a month, and the range shown is 52 (forecast minus 30%) to 94 (ceiling). Digester size is 48 to 66 m³. The earlier 49 to 90 range in section 4 used a flat yield per wet kilogram and is superseded; `submission/draft.md` section 5 has the full table.

Per-type methane yields were not found. Al-Wahaibi et al. 2020 (Sci Rep 10:15719) gives dry matter per food type (rice 37.8%, fruit and vegetables 19.6%, bread 77.2%, meat 43.1%, mixed food 25.5 to 27.5%) and protein, fat and carbohydrate shares, but its gas figures are 24-hour and 21-day tests per gram of dry matter, not methane potential per kg VS. The simulation therefore builds each waste type's ceiling from its composition with the Buswell equation, not from a per-type yield table.

## 6. What the gas can be used for, and household limits (worked 12 to 14 Dec 2026)

These are our own estimates from the model and standard physics. The efficiencies and the electricity tariff are assumptions, not sourced figures.

| Use of the biogas | Energy kept | Verdict for a caterer |
|---|---|---|
| Burn on a stove | Nearly all | Best: replaces LPG directly |
| Engine and generator | About 25% as electricity (the figure Walker's paper assumed) | Works, poor value at this size |
| Engine and generator with the waste heat used for hot water | About 75% | Only where the site needs a lot of hot water |
| Upgrade to pure methane for vehicles | High | Needs an upgrading plant; large sites only |
| Steam engine | About 5 to 10% | Not sensible |

Example caterer, 44.8 m³ of methane a day: about 75 LPG cylinders a month (about RM5,250 at RM70), or about 3,400 kWh of electricity a month (about RM1,500 at an assumed RM0.45 per kWh, roughly 11% of a 30,000 kWh bill). Cooking gas is worth about three times more than electricity from the same methane, so the entry leads with cooking gas and covers electricity through the Green Electricity Tariff and Solar ATAP paths.

Household, 1 kg a day: 0.08 to 0.14 m³ of methane, or 0.8 to 1.4 kWh of heat. Through a small generator at 20 to 25% that is 0.16 to 0.35 kWh of electricity a day, about 1 to 3% of a home's use, and the gas would need cleaning and storage. One solar panel of about 550 W gives roughly 1.5 to 2 kWh a day. A household generator is therefore not part of the product. A solar pump for a small garden needs about 0.04 kWh to lift 1,000 litres by 5 m (35% pump efficiency assumed), so a 50 W panel covers it; this is proven technology sold as kits and is outside the entry.

Not an emergency tool: a digester takes about three weeks to start, is fixed in place and stores about a day of gas. At most the pitch can say a kitchen that makes its own gas is less exposed to LPG price and supply shocks. Whether Johor floods disrupt LPG deliveries was not checked.

Chains through animals or water lose most of the energy (an animal keeps roughly 10% of what it eats), so they are not energy routes.

## Sources

- Walker et al. 2017, Waste Management 61:258-268, doi:10.1016/j.wasman.2017.01.036 (abstract read via the Sheffield repository; Southampton PDF returned 403): https://eprints.whiterose.ac.uk/112403/
- Banks et al. 2011, Bioresource Technology 102(2):612-620, doi:10.1016/j.biortech.2010.08.005 (abstract read via FAO AGRIS; Southampton PDF returned 403): https://agris.fao.org/search/en/records/65df67980f3e94b9e5d83948
- Gyalpo 2010, school canteen digester (Eawag): https://www.eawag.ch/fileadmin/Domain1/Abteilungen/sandec/publikationen/SWM/Anaerobic_Digestion/Gyalpo_2010.pdf
- Lou, Nair and Ho, field performance of small digesters (Murdoch): https://researchportal.murdoch.edu.au/esploro/outputs/journalArticle/Field-performance-of-small-scale-anaerobic/991005542849507891
- Food waste methane yield review: https://pmc.ncbi.nlm.nih.gov/articles/PMC7515879
- Food waste biodegradability (UCL): https://discovery-pp.ucl.ac.uk/id/eprint/1563505/1/Borrion_BT_Biodegradability_Li%20et%20al.pdf
- VALORGAS deliverable, heating value of food waste: https://valorgas.soton.ac.uk/Deliverables/VALORGAS_241334_D2-6_rev[0]_130814.pdf
- Review of food-waste energy routes: https://mdpi.com/1996-1073/17/13/3191
- Dark fermentation with electrolysis cells (2025): https://pubs.rsc.org/en/content/articlepdf/2025/se/d5se00571j
- HomeBiogas specifications (Engineering for Change): https://www.engineeringforchange.org/solutions/product/homebiogas/
- UiTM study, biodigester cost in Malaysia: https://ir.uitm.edu.my/109931/1/109931.pdf
- Ampang food court digester hub (The Star, 2021): https://www.thestar.com.my/metro/metro-news/2021/04/08/new-ampang-food-court-to-house-anaerobic-digester-hub
- Used cooking oil biodiesel yields: https://inis.iaea.org/records/ng700-ys331
- MPOB used cooking oil price portal: https://mpob.gov.my/2026/03/mpob-portals-used-cooking-oil-price-guide-as-primary-reference-boosting-the-circular-economy-and-global-demand-for-sustainable-fuels/
- Used cooking oil collectors and prices: https://says.com/my/amp/lifestyle/places-you-can-recycle-your-used-cooking-oil
- Malaysian food waste characteristics (Sains Malaysiana 2010): https://www.ukm.my/jsm/english_journals/vol39num5_2010/vol39num5_2010pg717-724.html
- Malaysian restaurant food waste (JSSM 2023): https://jssm.umt.edu.my/wp-content/uploads/2024/03/4-JSSM-Volume-18-Number-11-November-2023-FINAL.pdf
- Commercial LPG for eateries (The Star, Jun 2025): https://www.thestar.com.my/news/nation/2025/06/04/its-a-gas-tronomic-issue
- LPG subsidy kept for small food businesses (The Star, Aug 2025): https://www.thestar.com.my/news/nation/2025/08/13/lpg-subsidy-to-stay-for-small-food-businesses
- Green Electricity Tariff (TNB): https://www.tnb.com.my/get
- GITA (MGTC): https://www.mgtc.gov.my/services/green-investment-tax-allowance-gita/
- Budget 2027 energy transition incentives (The Star, 9 Oct 2026): https://www.thestar.com.my/news/nation/2026/10/09/budget-2027-incentives-investments-for-energy-transition-unveiled
- MIDA, revised GITA under Budget 2027: https://www.mida.gov.my/?p=233425
- GTFS 5.0 (KPMG Budget 2026): https://assets.kpmg.com/content/dam/kpmg/my/pdf/budget2026-tl-malaysias-commitment-to-green-growth.pdf
- Tex Cycle Bukit Pasir biogas plant: https://naturalgasworld.com/tex-cycle-green-lagoon-launch-biogas-power-plant-in-johor-117804
- Walker et al. 2017, accepted version (full text read): https://eprints.whiterose.ac.uk/id/eprint/112403/8/Walker%20et%20al_2017_WM_Author%20copy%20%281%29.pdf
- Al-Wahaibi et al. 2020, Sci Rep 10:15719: https://pmc.ncbi.nlm.nih.gov/articles/PMC7515879
- Li et al., food waste organic composition and methane (UCL; cites Cho et al. 1995, 294 to 482 mL CH₄ per g VS for cooked meat, boiled rice, cabbage and mixed food waste; per-type values not read): https://discovery-pp.ucl.ac.uk/id/eprint/1563460/1/Borrion_BT_Organic%20Composition_Li%20et%20al.pdf
