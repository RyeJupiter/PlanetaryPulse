---
project_id: wop-001
module: Planet AI Deep Research (custom event-study / DiD prompt, not from build_prompts.py)
template_version: custom
run_date: 2026-12-02
tool: Planet AI Deep Research
tool_version: BETA
sub_area: White Oak Pastures, Bluffton, Early County, GA (31.64, -84.88)
job_url: https://ai.planet.com/deep-research/sfI5muiQz6S8vrjdFLpY
report: private/2026-12-02_deep-research.pdf (see private/NOTICE.md: personal education only, not for reuse)
images: []
---

Status: **complete** (~30 min; final title "White Oak Pastures Regenerative Land Analysis"; model shown as Claude).

## Prompt (exactly as sent, copied from the job page)

```
Run a multi-year event-study and difference-in-differences analysis of White Oak Pastures (WOP) in Bluffton, Early County, Georgia (around 31.64, -84.88, ~3,000 acres), where chemical inputs stopped around 1995, rotational multi-species grazing began around 2010, and neighboring row-crop fields (mostly cotton and peanuts) were acquired and converted to permanent pasture over time.

1. Parcels & conversion dates: Using Landsat (1990–2026) and Sentinel-2 (2015–2026) in Google Earth Engine, delineate WOP's fields and estimate the conversion year for each from row crop (bare soil in winter, summer crop cycle) to permanent pasture (year-round cover). Produce a table: field | approx. area | conversion year | evidence | confidence.

2. Matched comparison groups (within ~30 km of WOP): Match on SSURGO soils, slope, and pre-conversion land use to select:
a) Control group A: fields that remained row crops through 2026.
b) Control group B: long-term conventional pasture or hayfields (not row crops, not WOP).

3. Annual outcomes (before and after each field's conversion year, event-study / difference-in-differences):
• NDVI and share of bare ground in winter (Dec–Feb) and late summer (Aug–Sep).
• Landsat land surface temperature (LST) on clear summer days as a dryness/water proxy.
• Sentinel-1 backscatter soil moisture change detection (2015 onward), noting where field-scale reliability is limited.
• Drought years (2007, 2011–2012, 2019, and any other major drought years in the record): test whether WOP pasture stays greener or cooler than conventional pasture.

4. Pre-trends: Check whether WOP fields and both comparison groups followed parallel paths prior to conversion.

5. Rainfall: Use CHIRPS or PRISM to flag years where rainfall alone explains observed differences.

Report the regenerative-vs-conventional-pasture difference separately from the row-crop-to-pasture difference, with the former as the primary question. Include annual tables per group, confidence levels, and "how this could be wrong" / resolution caveats for each finding.
```

## Research plan (as shown by the job, ~1 min in)

1. Test GEE access; define WOP AOI & delineation approach (CDL-based fields)
2. Delineate fields + conversion years (Landsat/CDL/S2)
3. Build control groups A and B (30 km, soils/slope matched)
4. Annual outcomes NDVI/bare/LST/S1, CHIRPS
5. Event-study, DiD, pre-trends, drought tests
6. Planet imagery verification of fields (before/after)
7. Charts/maps
8. Generate final HTML report

Progress notes (paraphrased): at ~16 min it had built field datasets, hit an Earth Engine payload-size limit on the 1995 data and split the time series into parallel tasks, and was starting the precipitation script.

## Answer

Full report: `private/2026-12-02_deep-research.pdf`. The job's closing summary, paraphrased:

**Headline: null result.** No detectable difference between regenerative pasture near WOP and matched conventional pasture, and pre-conversion trends weren't parallel, so even the null is weak.

- **Parcels are proxies:** no parcel boundaries, so "WOP fields" are satellite-derived segments inside two 4.5 km areas: one around the supplied point (31.64, −84.88), one around the Bluffton farm-store address (31.5207, −84.866), ~13 km south. Some fields are likely neighbours'; analysed fields cover ~270 ha vs ~1,200 ha (3,000 ac) in the brief.
- **Fields:** 19 persistent pasture (120 ha) + 18 row-crop-to-pasture (150 ha). Controls matched >6 km away, within 30 km: A = persistent row crop, B = conventional pasture/hay, C = conventional fields that also converted to grass (added by the tool). Conversion years 1996–2020, confidence Low/Medium, none High.
- **Primary (regen vs conventional pasture, event 2010):** winter NDVI +0.013 ± 0.011, late-summer +0.017 ± 0.013, LST −0.30 ± 0.24 K. None distinguishable from zero; joint pre-trend tests reject at 5%.
- **Converted vs conventionally converted:** WOP-area fields ~0.08 lower winter NDVI (pre-trend borderline, p = 0.10).
- **Row crop → pasture (secondary):** winter NDVI ~+0.20, winter bare ground −47 pp. Landsat part partly circular (conversion year picked from it); Sentinel-2 agrees.
- **Drought (2011, 2012, 2019):** not reliably greener or cooler; 2011 alone ~+0.04 NDVI.
- **Rainfall:** explains <6% of year-to-year variation in the gap; CHIRPS misses the 2019 flash drought; PRISM not used.
- **Sentinel-1:** too noisy at field scale (within-field year-to-year variation ~0.08 exceeds any group gap).
- **Corrections/limits:** first pass counted 27 young tree plantings as pasture conversions (removed; also removed a spurious −2 K cooling). SSURGO returned 403, so soils matched on SoilGrids 250 m + slope. Pre-2017 conversions rest on Landsat alone.
- **Assets listed by the job:** HTML report, wop_proxy_fields.csv, annual_group_means.csv, event_study_coefficients.csv (not downloaded).

## Claims pulled out → claims.csv

- wop-001-C1 to C5

## My notes

Watch: does it use CDL (Cropland Data Layer, 2008+) for conversion dating, which can't see the 1990s; whether controls are really soil/slope matched; whether the 1995 payload error left gaps in early years.
