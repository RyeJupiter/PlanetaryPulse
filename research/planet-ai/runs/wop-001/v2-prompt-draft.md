---
project_id: wop-001
status: SENT 2026-12-02 as job mgtY6lsdYl1nZMPqgm9S (see 2026-12-02_deep-research-v2.md)
builds_on: 2026-12-02_deep-research.md (null result; proxy fields, wrong centre)
parcel_source: parcels.md (Early County qPublic, 2026-12-02)
---

# Deep Research v2 prompt: White Oak Pastures (draft)

Changes from v1: real parcel locations instead of a guessed point; a pre-1995 Landsat baseline; outcomes chosen for what regenerative grazing should change (bare ground, drought dry-down, rain response, paddock patchiness) rather than average greenness; PRISM instead of CHIRPS; tree plantings excluded up front; a ground-truth check against WOP's published soil-carbon study.

```
Re-run a satellite event-study of White Oak Pastures (WOP), Bluffton, Early County, Georgia, using the property's actual tax parcels instead of a guessed point. A previous run found no detectable difference between WOP pasture and conventional pasture, but it searched around 31.64, -84.88 (about 16 km north of the farm), used ~270 ha of auto-detected fields that may belong to neighbours, and measured mainly average NDVI. Fix those problems.

1. Study area (Early County Tax Assessor, qPublic, Dec 2026; assessment data, not a survey). WOP-owned parcels, centroid and acreage:
• 0054 002: 31.49428, -84.85402, 424 ac (Land Lots 14/15/26/27, 5th Land District)
• 0054 026: 31.49293, -84.86529, 198 ac (LL 26/27, 5th LD)
• 0054 001: 31.49976, -84.86034, 82 ac (LL 27, 5th LD)
• 0046 021: 31.45811, -84.82136, 52 ac (LL 356, 4th LD)
• plus small parcels at 22172–22775 US Hwy 27 (farm store and headquarters)
Total ~777 ac (~315 ha); WOP reports ~3,000 ac, so the rest is leased or held under other names and is NOT in this treated set. Delineate fields only within ~1 km of these centroids, use parcel acreage to sanity-check extents, and list every field you treat as WOP with its coordinates and area. Exclude tree plantings, pine stands, ponds, buildings and the processing facilities (check with Sentinel-2 winter NDVI and PlanetScope).

2. Timeline and events. Chemical inputs stopped ~1995 (event 1); rotational multi-species grazing (cattle, sheep, goats, pigs, poultry) began ~2010 (event 2). Use Landsat 5/7/8/9 from 1985 so event 1 has a ~10-year pre-period. Report both events separately.

3. Comparison groups (10–40 km away, outside Early County's Bluffton area; matched on soils, slope and pre-1995 land use):
a) Conventional permanent pasture or hayfields (primary comparison).
b) Fields that stayed row crop (cotton, peanuts) through 2026.
Try SSURGO via USDA Soil Data Access or gSSURGO first; fall back to SoilGrids only if both fail, and say so. Show a balance table (soil, slope, field size, pre-period NDVI) for WOP vs each group.

4. Outcomes chosen for what regenerative grazing should change:
• Fractional bare ground (not just NDVI) in winter (Dec–Feb) and late summer (Aug–Sep).
• Drought dry-down: in each drought (1986, 1990, 2000, 2007, 2011–2012, the 2016 fall drought, the 2019 flash drought, and any since), how fast NDVI/NDMI fall and LST rises from the last good rain, and how fast fields recover after it ends.
• Rain response: green-up speed (days to half-recovery) after the first ≥25 mm rain following a dry spell.
• Within-field patchiness from PlanetScope (3 m, 2017+): the spatial variance of NDVI within each field over a season. Rotational grazing should leave a shifting mosaic of grazed and rested paddocks; continuous grazing should look more uniform. Show example image pairs.
• Sentinel-1 only as a supporting indicator; say plainly if it can't separate the groups.

5. Methods. Event-study and difference-in-differences with field and year fixed effects; joint pre-trend tests; a placebo test using fake event years; permutation inference across fields. Use PRISM daily precipitation and temperature (CHIRPS missed the 2019 flash drought) to flag years where weather alone explains differences.

6. Ground truth. Search for White Oak Pastures' published soil-carbon and life-cycle assessments (for example the 2019 Quantis study and any later soil sampling). Report what they measured, where and when, and whether the satellite results point the same way. Don't treat those studies as satellite-verifiable; say what imagery can and can't show.

Deliver an HTML report with: a map of the treated fields and comparison fields; a field table (field | area | parcel | land use history | confidence); annual tables per group; event-study charts for both events; a drought table; example PlanetScope patchiness images with dates; and for every finding a confidence rating and "how this could be wrong". Keep the primary question (WOP pasture vs conventional pasture) separate from the row-crop conversion story.
```

## Before running
- Decide whether to look up the remaining ~2,000 acres first (deed search on GSCCCA, or ask WOP). With only ~315 ha the treated set is still a fraction of the farm, but every field in it is WOP's.
- Check the drought list against the US Drought Monitor (2000+) and Georgia state climatologist records; the pre-2000 years above are from memory and should be confirmed or left to the tool.
