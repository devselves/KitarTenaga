# Kitar Tenaga: business impact and competitors

Researched 11 Dec 2026. Figures come from search-result summaries unless marked otherwise; vendor figures are the vendors' own claims. Estimates and scenarios are labelled as such and are not forecasts.

## 1. Who and how many (Johor)

| Figure | Value | Source and caveat |
|---|---|---|
| Food and beverage establishments in Johor | 15,727 in 2022, 11.5% of Malaysia's 136,453 | DOSM Economic Census 2023 (reference year 2022). No 2025 or 2026 Johor count found |
| Event catering establishments, Malaysia | 16,208 (11.9% of all F&B) | DOSM, same census |
| Event catering establishments, Johor | **About 1,860 (estimate)** | Our estimate: applies Johor's 11.5% share of all F&B to catering. Not a published figure |
| Food share of waste sent to Johor landfills | About 40% | Johor state assembly answer, reported November 2024 |
| Food waste sent to Johor landfills | 3,223 tonnes a day in the first week of Ramadan 2025 (4,559 in 2024) | One week only; not a yearly average |

The users who benefit most are sites above the break-even volume (roughly 180 to 325 kg of food waste a day at a RM250,000 digester quote, commercial LPG and a 7-year payback). How many Johor sites are above it is unknown: no source gives food waste per site.

## 2. Impact per site and at scale

Per site (the fictional 400 kg-a-day caterer in `submission/draft.md`):

| | Low (forecast − 30%) | Ceiling |
|---|---|---|
| Saving per year at commercial LPG (RM70) | about RM44,000 | about RM78,600 |
| Saving per year at subsidised LPG (RM26) | about RM16,400 | about RM29,200 |
| Food waste kept out of landfill | 146 tonnes a year | 146 tonnes a year |
| Emissions avoided (Walker et al. 2017 factor, 0.741 kg CO2e per kg treated) | about 108 tonnes CO2e a year | same |

The emissions factor comes from a small London plant. Its abstract says most of the saving came from avoiding on-site fossil fuel use, followed by diverting food waste from landfill. Malaysia's fuel and landfill mix differ, so treat the factor as indicative (screenshot: `evidence/05b`).

Scenario, not a forecast: 50 shared sites at 400 kg a day.

| | Value |
|---|---|
| Food waste diverted | 20 tonnes a day, about 0.6% of the Ramadan 2025 figure for Johor landfills |
| LPG savings at RM70 | about RM2.2 million to RM3.9 million a year |
| Emissions avoided (London factor) | about 5,400 tonnes CO2e a year |

## 3. Competitors and alternatives

| Group | Who | What they do | Overlap with Kitar Tenaga | Gap we fill |
|---|---|---|---|---|
| AI food-waste tracking | Winnow (bought Singapore's Lumitics, July 2026; Skift reports its scales at Accor, Hilton, Marriott and Mandarin hotels; use at Hilton Kuala Lumpur came from a search summary and is not confirmed), Leanpath (Sodexo's WasteWatch in Malaysia; FAO lists about USD 1,200 a month) | Cameras and scales measure kitchen waste to cut it | Same "photograph the bin" step and same customers (hotels, caterers) | They reduce waste but do not turn what is left into energy, and they do not cover Malaysian schemes or financing. **Strongest possible new entrant**: they already have the camera and the customers |
| On-site food-waste machines | CH Green (Kuala Lumpur, Cowtech CTM-100, 100 kg a day, liquid fertiliser and biogas; older paper, check current), Zwaste (stations and digesters for hotels, malls, offices; base not confirmed), Power Knot (aerobic, no biogas; Singapore mall) | Sell hardware | They compete for the same budget. Many "food-waste digesters" are aerobic and make no energy | We are vendor-neutral and compare aerobic, biogas and no-machine paths. Suppliers can be partners, not rivals |
| Fertiliser from microbes | MAEKO (Malaysia: composting machines from above RM2,000 to RM100,000 and above by size **in October 2014**, no current price found, 30 litres to 5 tonnes a day, compost in 12–24 hours, rental offered; older interview said RM30,000 and above; no electricity figures found), Glomus Ecology (Malaysia, rapid thermophilic digestion; one Trellis article, not checked further), Biomax (Singapore, thermophilic digester, food waste to fertiliser in 24 hours, used in Singapore hotels), bokashi bins with effective microorganisms (lactic acid bacteria and yeast; Bernama report, no company named), Sunway Resort composting | Bacteria break food waste into compost or liquid fertiliser | **Closest substitute.** Same waste, same customers, often faster and smaller than a biogas digester | They make fertiliser, not energy. Rapid thermophilic machines are heated and stirred, so they most likely use electricity rather than produce it (not confirmed for each brand). A biogas digester also gives fertiliser (digestate), but whether energy plus fertiliser beats a composter is **untested**: it needs a composter price at 400 kg a day and a ringgit value for digestate, neither found yet. A composter is likely far cheaper than the RM250,000 digester quote, so below break-even the app should recommend one |
| Other uses of the same waste | Black soldier fly: Entomal (central plant for 15 t a day, fundraising), IFT (planned Johor Bahru factory, 20 t a day; status unconfirmed), a Rawang farm collecting restaurant bins weekly; composting at Pavilion malls | Turn food waste into feed or compost | **Competition for the feedstock.** A collector that takes waste cheaply makes a digester harder to justify | Honest advice: when energy does not pay, the app should point to these outlets |
| Solar calculators and marketplaces | Trexon (TNB bill to savings, SME packages; its commercial page already explains the GITA change from 1 January 2027 and links GTFS 5.0 and CRESS guides), GetSolar, UOB U-Solar (bank's partner installers), Solarvest Powervest (RE fintech, 2022), SurgePV (installer software) | Solar only, usually run by a seller | Same "upload your TNB bill" start | They cover solar only, and most sell the system they recommend. **Trexon already keeps its policy text current**, so a policy watch alone is not a differentiator against it. We add biogas, GET, used-oil and composter paths, and we do not sell the system |
| Engineering calculators | BiogasWorld calculator, US EPA CoEAT (Excel), Calculover, Strathclyde calculator | Size digesters and estimate gas | Same formulas | Built for engineers and large plants; no Malaysian prices, schemes or financing |
| Utility and government | TNB (GET; TNB Research food-waste biogas pilot; anaerobic digestion facility in Kajang since 2018, fed by nearby hotels and eateries), SEDA, MGTC (MyHIJAU, GITA) | Run the schemes and pilots | Their own pages and calculators | Partners and data sources. Risk: TNB could launch its own advisor |
| Doing nothing | Every kitchen on subsidised LPG with a council bin | — | The real default | Hardest to beat when LPG is subsidised; savings fall about 2.7 times |

## 4. What this means for the pitch

- **Position:** the only vendor-neutral advisor we found that combines food-waste energy maths, Malaysian scheme and financing rules, and a comparison against non-energy outlets, for kitchen staff rather than engineers. "Only one we found" is not proof none exists.
- **Moat is thin.** Formulas are public and easy to copy, and at least one solar seller (Trexon) already keeps Malaysian policy text current. What is harder to copy: vendor neutrality across waste and energy paths, a network of supplier quotes, and the pooling of neighbouring sites.
- **Energy stays the headline.** Count digestate (the liquid left after biogas) as a co-product of the biogas path, and make a composting machine the fallback the app recommends when a site is below break-even. Digestate's ringgit value is not yet sourced.
- **The composter is the biggest threat to the biogas case.** MAEKO quoted prices from above RM2,000 (in 2014; no current price found), makes compost in a day, and rents machines. A judge who knows it will ask why a kitchen should pay RM250,000 for a digester. The answer must be the LPG saving, which only holds at high volume and commercial LPG prices.
- **Pooling is an operations job, not only an app feature.** Someone must run the shared digester, collect waste and handle digestate. Name who in the pilot (the caterer itself is the simplest answer).
- **Revenue, unproven, in order of realism:**
  1. Referral fees from digester suppliers, solar providers and used-oil collectors. Risk: it undermines neutrality, so disclose it on screen.
  2. A subscription for caterers and food-court operators. The only price anchor found is Leanpath at about USD 1,200 a month for full kitchen tracking, which sets a ceiling, not our price.
  3. A licence for local councils to coordinate pooling and report landfill diversion.
- **Seed funding fit:** the RM10,000 prize pays only salaries and tools. The pilot must be the web app plus one caterer, with hardware bought by the caterer or a supplier, not by us.

## 5. Similar systems on the market and the positioning (searched 14 Dec 2026)

Three web searches. "Not found" below means not found in these searches plus the earlier competitor research; it is not proof that none exists. Product figures are vendor claims unless stated.

| Piece of the idea | Existing product or tool | What it does |
|---|---|---|
| Home digester: food waste to cooking gas and liquid fertiliser | HomeBiogas | About 6 litres of food waste a day; vendor claims 2 to 3 hours of cooking gas and 5 to 10 litres of fertiliser a day; about US$975 to 995 with stove. Our model gives 23 to 42 minutes per kg, so 2.3 to 4.2 hours for 6 kg, which is consistent |
| Home digester, Malaysian | BioKu (a UiTM paper) | Similar home system; price and availability not checked |
| Solar pump, raised tank, gravity drip irrigation | SunCulture, AgroSolar, Irri-Hub (mostly Kenya) | Pump by day into a tank, water by gravity; SunCulture also injects fertiliser into the drip line |
| Digester sizing and feasibility before construction | FEAAD (2026, for farmers), EPA CoEAT (2010, wastewater plants), a University of Turin online advisor (2014), academic MATLAB and Aspen tools | Model one site's digester before it is built |

What was not found: a tool for a small food business (caterer, food court) with Malaysian prices and schemes; one fed by the kitchen's own measured waste by type; one that shows its forecast error beside published plants; one that compares biogas against non-biogas paths with nothing to sell; and one that sites a shared digester by clustering neighbouring sites.

Positioning decided on 14 Dec 2026: "Kitar Tenaga measures what each kitchen's food waste is worth, then finds the neighbours that make a shared digester pay." The cluster map is the headline and the virtual pilot is what makes each pin's number trustworthy. "Simulate before you buy" alone is not unique. Say "existing tools are built for farms and treatment plants, in other countries' prices; we found none for a Johor kitchen", never "first" or "only".

If a judge asks "why not buy a HomeBiogas?": it suits a household's 6 litres a day; the example caterer has 400 kg and needs to know the size and whether it pays before buying from anyone.

Open risks of the cluster map: SWCorp rules on moving food waste between premises are unchecked (a licensed collector may be needed); no agreement between sites or split of savings is designed; no lender has confirmed it accepts such a record; the map is empty until one real cluster signs up, so the pilot should start with one food court and its neighbours.

## Sources

- DOSM Economic Census 2023, food and beverage services: https://www.dosm.gov.my/portal-main/release-content/economic-census-2023-food-and-beverage-services-sector
- The Star, 136,453 F&B premises in 2022: https://www.thestar.com.my/business/business-news/2024/08/05/136453-fb-services-premises-with-rm99bil-gross-output-value-operating-in-2022---dosm
- The Star, food waste 40% of Johor landfill waste: https://www.thestar.com.my/news/nation/2024/11/27/food-waste-accounts-for-40-of-waste-sent-to-johor-landfills-state-assembly-hears
- NST, Johor 3,223 tonnes a day in Ramadan 2025: https://www.nst.com.my/amp/news/nation/2025/03/1188170/johor-dumps-3223-tonnes-food-waste-landfill-sites-daily-during-ramadan
- e27, Winnow buys Lumitics: https://e27.co/winnow-buys-lumitics-as-hotel-kitchens-turn-to-ai-to-cut-food-waste-20260716/
- Skift, AI food waste trackers in hotels: https://skift.com/2025/12/08/ai-food-waste-trackers-help-hotels-avoid-tons-of-co%e2%82%82-emissions/
- NewsHub Asia, Hilton Malaysia Green Ramadan with Winnow: https://www.newshubasia.com/economy/hilton-malaysia-rolls-out-ai-powered-green-ramadan-initiative-to-cut-food-waste/green-ramadan-2025_-winnows-ai-powered-food-waste-tracking-system-provides-real-time-insights-into-food-waste
- FAO Agritech Observatory, Leanpath: https://agritechobservatory.review.fao.org/ar/leanpath
- Bernama, businesses turning food waste into solutions (Sodexo WasteWatch): https://bernama.com/en/bfokus/news.php?id=2564494
- Zero-waste.biz, Zwaste: https://zero-waste.biz/?p=2713
- Power Knot: https://powerknot.com/?p=19966
- UPM paper naming CH Green and the Cowtech CTM-100: https://core.ac.uk/download/153826511.pdf
- Entomal (Malaysiakini): https://www.malaysiakini.com/announcement/690887
- The Edge, Closing the loop (BSF): https://www3.theedgemarkets.com/article/cover-story-closing-loop
- MAEKO, The Edge, 20 Oct 2014 (prices above RM2,000 to RM100,000 and above; screenshot `evidence/13a`): https://www.theedgemarkets.com/article/maeko%C2%A0aims-tie-property-developers-city-councils
- MAEKO, MRANTI listing (MW series): https://mranti.my/csa-2/maeko-food-waste-composting-machine-mw-series
- MAEKO company profile (UKM): https://www.ukm.my/ukmkarier/wp-content/uploads/2021/03/MAEKO-Company-Profile.pdf
- Biomax thermophilic digester at a Singapore hotel (Futures Centre): https://www.thefuturescentre.org/?p=2867
- A*STAR, food waste to fertiliser in 24 hours: https://www.a-star.edu.sg/topics/innovates/latest-research-tech/a-star-works-with-local-company-to-turn-food-waste-into-fertiliser-in-24-hours
- Trellis, Malaysian firm turning waste into fortune: https://trellis.net/article/malaysia-firm-turn-waste-fortune/
- The Star, turning food waste into fertiliser (2023): https://www.thestar.com.my/metro/metro-news/2023/12/22/turning-food-waste-into-fertiliser
- Trexon SME solar: https://trexon.my/solutions/sme
- UOB U-Solar Malaysia: https://www.uob.com.sg/sustainable-solutions/green-finance/u-series/u-solar/my/business.page
- Solarvest Powervest: https://www.businesstoday.com.my/2022/08/25/solarvest-launches-first-malaysian-re-fintech-platform/
- US EPA CoEAT FAQ: https://archive.epa.gov/region9/organics/web/html/coeat-faq.html
- Calculover biogas yield: https://calculover.com/environment/energy/biogas-yield/
- The Star, From bin to biogas (TNB Research): https://www.thestar.com.my/esg/2026/06/26/from-bin-to-biogas
- [Engineering for Change: HomeBiogas](https://www.engineeringforchange.org/solutions/product/homebiogas/)
- [Waste Dive: HomeBiogas consumer digester](https://www.wastedive.com/news/homebiogas-introduces-anaerobic-digestion-to-consumer-level/409910/)
- [UiTM: BioKu](https://ir.uitm.edu.my/id/eprint/151004/)
- [Engineering for Change: SunCulture drip irrigation kit](https://www.engineeringforchange.org/solutions/product/sunculture-drip-irrigation-kit/)
- [Engineering for Change: AgroSolar irrigation system](https://www.engineeringforchange.org/solutions/product/agrosolar-irrigation-system/)
- [BioCycle: FEAAD tool (July 2026)](https://www.biocycle.net/?p=57801)
- [EPA: CoEAT FAQ](https://archive.epa.gov/region9/organics/web/html/coeat-faq.html)
- [University of Turin: online advisor for sizing anaerobic digestion plants](https://iris.unito.it/retrieve/e27ce42a-ab74-2581-e053-d805fe0acbaa/14.An%20on-line%20advisor%20for%20sizing%20and%20economic%20analysis%20of%20anaerobic%20digestion%20plants.pdf)
