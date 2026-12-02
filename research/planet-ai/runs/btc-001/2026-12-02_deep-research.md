---
project_id: btc-001   # Barton Creek Greenbelt (bcr-001 is Bridge Creek, OR); no projects/ file yet
module: Planet AI Deep Research (custom attribution prompt, not from build_prompts.py)
template_version: custom
run_date: 2026-12-02
tool: Planet AI Deep Research
tool_version: BETA
sub_area: Barton Creek Greenbelt, Austin TX, Loop 360 to Zilker (~30.26, -97.80)
job_url: https://ai.planet.com/deep-research/VVCl5OeKUURTbUqKbFmE
report: private/2026-12-02_deep-research.pdf (gitignored: distribution needs Planet's consent)
images: []
---

Status: **running** (job page title "Barton Creek Greenbelt Drying Trends"; model shown as Claude).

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

## Answer (verbatim, never edited)

pending

## Claims pulled out → claims.csv

- pending

## My notes

Watch: whether it finds the real USGS gauges and their record lengths; whether groundwater/pumping data (TWDB, BSEACD) is actually retrieved or only described; whether the pool-detection claim respects PlanetScope's ~3 m pixels.
