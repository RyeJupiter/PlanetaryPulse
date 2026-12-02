---
project_id: wop-001
module: Planet AI Deep Research v2 (parcel-based re-run)
template_version: custom
run_date: 2026-12-02
tool: Planet AI Deep Research
tool_version: BETA
sub_area: WOP tax parcels south of Bluffton (centre ~31.494, -84.858); see parcels.md
job_url: https://ai.planet.com/deep-research/mgtY6lsdYl1nZMPqgm9S
report: private/2026-12-02_deep-research-v2.pdf (personal education only, not for reuse; see private/NOTICE.md)
images: []
---

Status: **complete** (1h 18m; final title "White Oak Pastures Satellite Grazing Study"; model shown as Claude).

## Prompt (exactly as sent)

Identical to the fenced prompt in `v2-prompt-draft.md` (sent unchanged).

## Answer

Full report: `private/2026-12-02_deep-research-v2.pdf`. The job's closing summary, paraphrased:

**Headline: no robust regenerative signal in WOP's parcel-based fields vs conventional pasture; several results point the other way.**

- **Bare ground, 2010 event:** late-summer bare-ground index ~0.10 higher at WOP than matched pasture (permutation p = 0.003); winter +0.05 (p = 0.04). Robust to weather controls, dropping weather-flagged years, and dropping small fields. Driven mostly by conventional pasture falling to WOP's already-low level, not WOP getting worse; WOP was already lower in 1985–94.
- **1995 event:** NDVI gains can't be attributed to it. WOP and pasture were diverging before 1995 (parallel trends fail); placebo years 1990 and 1992 give effects as large as 1995.
- **Drought and rain:** of 12 usable drought episodes, WOP browned faster in 3, slower in 1, indistinguishable in 8 (1986, 1990, 2012 had no usable WOP scenes). Green-up after rain ~4 days faster after 2010 vs before (p = 0.015), low-to-medium confidence.
- **Patchiness:** within-field PlanetScope NDVI variability same as pasture (p = 0.96). Sentinel-1 can't separate the groups.
- **Row crop:** WOP fields already looked unlike row crop in 1985–94, so no cropland-to-pasture conversion shows within these polygons.
- **Ground truth:** Rowntree et al. 2020 (soil chronosequence sampled spring 2018) reports 2.29 Mg C/ha/yr, but sampled fields aren't geolocated. Satellite agreement is weak: higher winter NDVI and faster green-up are compatible; bare ground and patchiness show no benefit. Quantis PDF retrieved but unreadable; no Quantis figures used.
- **Treated area:** ~55 ha core (157 ha classified pasture) of ~315 ha parcel acreage. No parcel polygons, so no field is proven WOP-owned; field W09 likely includes neighbours' land.
- **Soils:** SSURGO blocked ("Access denied") again; SoilGrids fallback. Balance table shows WOP has lower clay than comparison fields.
- **Weather:** PRISM in Earth Engine ends 30 Dec 2020; GRIDMET used for 2021–26 (tracked PRISM closely 2010–20).
- **Bare-ground index:** uncalibrated heuristic; can't tell bare soil from trampled litter at 30 m.

## Claims pulled out → claims.csv

- wop-001-C6 to C10

## My notes

v1 vs v2: moving to the real parcels didn't produce a positive signal; the primary NDVI result is still null and pre-trends still fail. The one "significant" result (higher relative bare ground after 2010) is an uncalibrated index that can't separate trampled litter from bare soil, which is exactly what high-density rotational grazing leaves behind, so it may be measuring the grazing method rather than degradation. Next lever is not another prompt: get real parcel polygons (county GIS office or Regrid), and get the Rowntree 2020 sample locations from the authors.
