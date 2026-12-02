---
project_id: btc-001   # Barton Creek Greenbelt (bcr-001 is Bridge Creek, OR); no projects/ file yet
module: Planet AI Deep Research (custom attribution prompt, not from build_prompts.py)
template_version: custom
run_date: 2026-12-02
tool: Planet AI Deep Research
tool_version: BETA
sub_area: Barton Creek Greenbelt, Austin TX, Loop 360 to Zilker (~30.26, -97.80)
job_url: https://ai.planet.com/deep-research/VVCl5OeKUURTbUqKbFmE
report: private/2026-12-02_deep-research.pdf (personal education only, not for reuse; see private/NOTICE.md)
images: []
---

Status: **complete** (36 min; final title "Barton Creek Hydrology Attribution Study"; model shown as Claude).

## Prompt (exactly as sent, copied from the job page)

```
Investigate whether the Barton Creek Greenbelt in Austin, Texas (roughly Loop 360 to Zilker Park, ~30.26, -97.80) now goes dry more often, earlier, and for longer than in the past, and determine which causes explain the change. Treat three reaches separately: (a) upper Barton Creek in the Hill Country contributing zone (Dripping Springs to SH 71), fed by runoff and Trinity Aquifer springs; (b) the greenbelt over the Edwards Aquifer recharge zone; (c) Barton Springs (Barton Springs segment of the Edwards Aquifer).

1. Flow record: Find USGS gauges on Barton Creek (SH 71 / Oak Hill, Lost Creek, Loop 360, above Barton Springs) and the Barton Springs discharge gauge. For each gauge and each year in the record, compute number of zero-flow days, date of first zero flow after spring, longest dry run, baseflow index, annual flow, and flow-duration percentiles (Q10, Q50, Q90), and show trends.

2. Rainfall and heat: Use PRISM or local NOAA stations (Camp Mabry, Dripping Springs) for annual and seasonal rainfall, temperature, and potential evapotranspiration. Fit a rainfall-to-flow relationship for the early record (e.g., pre-2000), check whether recent years produce less flow or more dry days for the same rainfall, report residuals by decade, and flag major droughts (1950s if covered, 2008-09, 2011, 2022-2024, and any since).

3. Development: Measure impervious cover and land-cover change in the Barton Creek watershed above the greenbelt using NLCD (2001-2021+), Dynamic World, Sentinel-2, and PlanetScope, focusing on Dripping Springs, Bee Cave, US 290 / SH 71 corridors, and Belterra. Note large wastewater land-application permits or direct discharges upstream, and test whether flow behavior (storm peaks, recession, baseflow) shifts with development.

4. Groundwater: Find water-level records for Trinity Aquifer wells (northern Hays, western Travis counties) and Barton Springs Edwards wells (TWDB, BSEACD) plus permitted and reported pumping over time (BSEACD, Hays Trinity GCD, TWDB). Assess whether Trinity levels are falling beyond drought effects and whether Barton Springs flow at a given rainfall is lower than before.

5. Comparison streams (same metrics and years): Onion Creek, Bull Creek (Austin), Pedernales River near Johnson City, Llano River, Blanco River at Wimberley / Jacob's Well, and San Marcos and Comal Springs. Separate regional drought from local development/pumping.

6. Imagery check: Using PlanetScope (2017 onward) and Sentinel-2, map standing water in Twin Falls, Sculpture Falls, and Campbell's Hole and green riparian cover along the channel in late summer each year, and state whether the pools are large enough to detect reliably.

Deliver: a table per gauge per year, charts of dry days and flow-versus-rainfall residuals over time, a stream comparison table, and a ranked attribution (rainfall/drought, heat/evaporation, development, Trinity pumping, Edwards pumping, natural recharge-zone losses) with confidence levels and how each could be wrong. Note any short or missing records plainly.
```

## Answer

Full report: `private/2026-12-02_deep-research.pdf` (personal education only, not for reuse; see private/NOTICE.md). The job's closing summary, paraphrased:

**Headline: the greenbelt at Loop 360 has always been dry most of the year; recent extremes are mostly drought. Barton Springs is the one place with a clear new low.**

- **Recharge zone (Loop 360 gauge):** zero flow on 225 days/yr (1977–99) vs 251 days/yr (2013–2026), not statistically significant; longest dry run hasn't lengthened. More years dry by 1 April: 9 of 14 since 2013 vs 10 of 23 before 2000.
- **Upper creek (SH 71):** zero-flow days fell from ~35/yr before 2000 to 0 since 2013, and the low-flow floor rose. Cause unconfirmed (effluent or development runoff possible).
- **Barton Springs:** days at or below 23 cfs rose from 18/yr (1979–99) to 68/yr (2013–2026). 2025 had the lowest annual mean in the record, 17.3 cfs.
- **Rainfall vs flow:** with the observed Dripping Springs 6 E gauge, flow per unit rain since 2013 matches the 1985–99 baseline. Rain in 2022–25 was ~29% below normal there; Camp Mabry shows a small extra deficit. ERA5 rejected (~940 mm for 2022 vs 469 mm observed).
- **Ranked attribution:** 1) rainfall/drought deficit, high; 2) recharge-zone losses, high as a standing cause but not a trend; 3) heat/evaporation, medium-low; 4) Edwards pumping, low-medium; 5) Trinity pumping, low; 6) development, low (impervious cover doubled 2.2% → 4.4%, still small).
- **Comparison streams:** Onion Creek, Bull Creek, Pedernales and Jacob's Well also have more zero-flow days. Comal and Barton Springs both fell to ~0.42–0.44 of earlier mean flow in 2022–25, so the decline is regional.
- **Imagery:** the pools (Twin Falls, Sculpture Falls, Campbell's Hole) aren't reliably detectable in 3 m PlanetScope mosaics (narrow, under canopy). Water-index pool mapping not completed.
- **Not completed:** pumping volumes; Trinity well level trends (retrieved USGS wells are mostly Edwards and end before 2000); wastewater permit volumes; storm-peak/recession test; 1950s drought (Barton Springs daily record starts 1978). Groundwater, pumping and wastewater statements come from search summaries of district pages and are flagged unchecked. Pool locations are geocoder estimates.

## Claims pulled out → claims.csv

- btc-001-C1 to C5

## My notes

Watch: whether it finds the real USGS gauges and their record lengths; whether groundwater/pumping data (TWDB, BSEACD) is actually retrieved or only described; whether the pool-detection claim respects PlanetScope's ~3 m pixels.
