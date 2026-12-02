---
project_id: iwc-001
module: Planet AI Deep Research v2 (strengthened DiD follow-up to 2026-12-02_deep-research)
template_version: custom
run_date: 2026-12-02
tool: Planet AI Deep Research
tool_version: BETA
sub_area: Velu village, Koregaon taluka, Satara (17.578, 74.258)
job_url: https://ai.planet.com/deep-research/tmwE4aNCbFyNLWCmtZRp
report: private/2026-12-02_deep-research-v2.pdf (personal education only, not for reuse; see private/NOTICE.md)
images: []
---

Status: **complete** (job duration shown 1h 1m; model shown as Claude).

## Prompt (exactly as sent, copied from the job page)

```
Conduct a strengthened difference-in-differences watershed, vegetation, and soil moisture analysis (2010–2026) for Velu village (Koregaon taluka, Satara district, Maharashtra, India; ~17.578°N, 74.258°E) to evaluate the impact of the 2016 Paani Foundation Water Cup:

1. Untreated Comparison Villages (3–5 villages): Select 3–5 new control villages from Satara talukas that never participated in the Paani Foundation Water Cup (e.g., eastern Khandala or eastern Phaltan, avoiding Koregaon, Khatav, and Man). Match them to Velu on CHIRPS annual rainfall, terrain slope, cropland share, and distance to the nearest river. Exclude villages in canal command areas (such as the Nira canal in Phaltan). Check and flag whether each selected village participated in Maharashtra's Jalyukt Shivar Abhiyan (2015–2019) if public records are available.

2. Pre-2016 Baseline & Difference-in-Differences (DiD): Using Landsat 7/8 (2010–2015) and Sentinel-2 (mid-2015–2026) in Google Earth Engine, establish a pre-2016 baseline for Velu and the new comparison villages. Check whether Velu and the comparison villages had parallel trends before 2016. Report the difference-in-differences (change in the Velu-minus-comparison gap from pre-2016 to post-2017) rather than only post-2017 level gaps.

3. Soil Moisture & Groundwater Indicators:
• Evaluate what Sentinel-1 SAR backscatter change detection (10–20 m), Landsat Land Surface Temperature (LST) as a dry-season dryness proxy, NDMI, and Planet's Soil Water Content product (noting it is not available in this app) can and cannot resolve at village scale.
• Compute the best 1–2 indicators (e.g., NDMI and Landsat LST or Sentinel-1 backscatter) in Google Earth Engine for Velu and the comparison villages for post-monsoon (Oct–Nov) and dry season (Apr–May) each year from 2015 to 2026.
• Search for and list public groundwater observation well records (Maharashtra GSDA or CGWB) near Velu and the comparison villages.

4. Two Checks on the Previous Report:
• Inspect the 2021 March–May Sentinel-2 / PlanetScope scenes at Velu to determine whether the 36 ha surface-water spike was caused by cloud shadow, flooded fields, or a real reservoir.
• Correct the monsoon-season attribution: clarify that each winter (Jan–Mar) and dry season (Apr–May) follows the previous calendar year's June–September monsoon (e.g., Jan–Mar 2026 follows the 2025 monsoon, not the 2026 monsoon).

Format the HTML report with tables per village per year, confidence ratings (high/medium/low), and "how this could be wrong" notes for each finding.
```

## Answer

Full report not yet saved (PDF download pending). The job's closing summary, paraphrased:

**Headline: Velu's Water Cup effect can't be detected against five untreated villages.**

- **Controls:** Aradgaon, Adarki Bk, Taradgaon, Mirgaon, Wathar Nimbalkar (eastern Khandala/Phaltan). Jinti and Dhuldev rejected (high dry-season NDVI suggests canal irrigation).
- **Match quality:** poor. Velu is wetter (877 mm vs 650–790 mm) and hillier (3.0° vs 1.8–2.4° slope).
- **Control purity unverified:** no village-level Water Cup or Jalyukt Shivar list found; sources disagreed on whether Phaltan and Khandala took part. Every control flagged "unknown".
- **DiD:** pooled change in the Velu-minus-controls gap is −0.021 NDVI (dry season) and −0.018 (post-monsoon). NDMI and LST changes also small. None passes a permutation test across the six villages (p 0.17–0.67).
- **Parallel trends:** hold for post-monsoon indices, fail for dry-season NDVI (p = 0.04).
- **Data span:** only Landsat covers 2010–2026. Sentinel-2/Sentinel-1 have no usable Velu data before late 2015. Planet mosaics start 2017 (imagery pairs April 2017 vs April 2025).
- **2021 water spike:** cloud shadow, not a reservoir. Clear Sentinel-2 dates show 4–7 ha of water within 3 km; the 42–167 ha spikes fall only on shadow-contaminated dates. (Used a 3 km circle; couldn't recover the earlier report's exact area.)
- **Monsoon attribution:** corrected; tables include a column for the preceding monsoon.
- **Groundwater wells:** no well records retrieved; names India-WRIS and GSDA as sources. Did not invent a list.
- **Imagery notes:** Wathar Nimbalkar farm-pond notes are machine-assisted, low confidence.
- **Not done:** used 1.5 km circles (no village boundaries); did not compute Planet Soil Water Content (unavailable in app).

## Claims pulled out → claims.csv

- iwc-001-C10 to C12 (from the closing summary; check against the PDF). Note the PDF cover shows the dry-season DiD as p = 0.03 with the pre-trend violated, while the summary gives permutation p 0.17–0.67; check which test each refers to.

## My notes

Consistent with v1 (no clear Velu advantage). Weak points: control villages are drier and flatter than Velu, participation status unknown, and dry-season NDVI fails the pre-trend test, so a null result here is not strong evidence of no effect.
