---
project_id: iwc-001
module: Planet AI Deep Research (launched from the 2026-12-02_change run)
run_date: 2026-12-02
tool: Planet AI Deep Research
tool_version: BETA
sub_area: Velu village, Koregaon taluka, Satara (17.5779, 74.2575)
report: private/2026-12-02_deep-research.pdf (gitignored: the report says distribution needs Planet's consent)
---

## What it did

Planet AI ran a full analysis, not just image reading:
- **Structures:** dated by eye from PlanetScope monthly mosaics.
- **Indices:** Sentinel-2 monthly composites in Google Earth Engine, using L1C top-of-atmosphere data from 2017.
  - Index: NDVI, NDMI, MNDWI.
  - Area: cropland pixels only (ESA WorldCover 2021), within a 2.5 km radius of each village centre.
- **Rainfall:** CHIRPS.
- **Villages:** Velu plus three comparison villages (Chimangaon, Tadavale, Ambavade), 17–25 km north.
  - It correctly left out neighbouring Jaigaon, which also won a 2016 prize.
- **Seasons:** for 2017–2026, post-monsoon, winter and dry season.

## Headline (paraphrased)

**Velu has visible structures, but its satellite greenness shows no consistent advantage over the comparison villages.**

- **Structures:**
  - A percolation tank and farm ponds east of the village appear between February 2017 and February 2018.
  - There are contour-trench-like lines on the eastern ridge (moderate confidence).
  - A nala has check-bund crossings.
- **Greenness:**
  - Velu's cropland NDVI is below the comparison mean in all 10 winters and all 10 dry seasons.
  - The winter gap ranges from about −0.07 to −0.02, with no trend.
- **Dry-season surface water:**
  - Velu holds more than Chimangaon and Ambavade in 8 of 10 years, but only 0–4 ha in most years.
  - Tadavale passes Velu from 2024 as its farm ponds multiply.
- **Weak-monsoon test:** after weak monsoons, Velu's gap is no better than after strong ones, so there's no sign of buffering.
- **The comparison villages aren't untreated:** farm ponds spread in all three.
- **The report's own confidence ratings:**
  - Structures: medium-high.
  - Water advantage: low.
  - Greener crops: not supported.
  - Rainfall attribution: medium.

## My review

### What it did well
- Its design is close to what overhaul plan section 5 specifies:
  - restricted to cropland;
  - three seasons;
  - comparison villages;
  - rainfall attribution;
  - a weak-year test;
  - a confidence rating per question;
  - a candid section on limits.
- It reported a null result plainly instead of finding the story the prompt hinted at.
- It flagged its own confounders:
  - farm ponds in the comparison villages;
  - Velu's hillier terrain;
  - the change-percentage badge being unreliable because brightness differs between mosaics.

### Problems (to test in our pipeline)
1. **There's no before period, so the comparison is a level comparison, not a difference-in-differences.**
   - The works date from 2016, so 2017 is already after them.
   - A persistent negative gap may only reflect terrain: 58% of Velu's area is cropland versus 66–68% for the comparison villages, and Velu is rockier.
   - The real test is whether the gap narrowed relative to *before 2016*. Landsat 2010–2015, and Sentinel-2 from mid-2015, can supply that baseline; Planet AI's archive can't.
2. **The comparison villages are probably also treated.**
   - Koregaon was one of the three pilot talukas for the 2016 Water Cup, and all three comparison villages are in Koregaon.
   - The report says it couldn't verify their Water Cup status.
   - Better comparison villages would come from a taluka that wasn't in the pilot and is matched on terrain, rainfall and cropland share, using Water Cup participation lists.
3. **The comparison villages are 17–25 km away**, which is less local than "neighbouring" suggests. Matching on terrain should come before distance.
4. **It analyses circles around village centres, not village boundaries.** The 2.5 km circles include hillsides, which matters for the water metric. Village boundaries from the 2011 Census or Survey of India would be better.
5. **The rainfall explanation is internally inconsistent.**
   - The 36 ha Velu water spike in 2021 is put down to 170 mm of April–May rain.
   - But 2025 had 266 mm, and Velu showed only 3.3 ha.
   - Likely causes are a cloud or shadow artifact, flooded fields, or a real reservoir event. Check the actual scenes.
6. **One season is mismatched in time.**
   - The text says winter 2026 (January–March) was weakest "after the dry 2026 monsoon".
   - But January–March 2026 comes before the 2026 monsoon; it follows the near-normal 2025 one.
   - The tables themselves seem fine; the error is in the explanatory text.
7. **The data is uneven.**
   - It used L1C top-of-atmosphere data with simple cloud masking.
   - January–May 2017 has only 2–5 usable scenes.
   - Ponds under about 0.1 ha are too small to detect.
8. **Greenness may be the wrong outcome.** Watershed work aims at groundwater and well levels, and a second crop season, more than at average NDVI. Better outcome measures:
   - the area irrigated in the winter season;
   - how long wells last into the dry season (from village or CGWB well records);
   - GRACE, which is far too coarse for one village, so this would mean a region of villages.

## Claims pulled out → claims.csv
- **C5:** The tank and ponds east of Velu first appear between February 2017 and February 2018.
- **C6:** Velu's winter cropland NDVI is below the mean of the three comparison villages in all 10 years, with no trend.
- **C7:** Velu's dry-season surface water exceeds two comparison villages in 8 of 10 years, at 0–4 ha.
- **C8:** There's no weak-monsoon buffering signal at Velu.
- **C9:** The 2021 Velu water spike (36 ha) was rainfall-driven. Suspect: see problem 5.

## What this means for EarthPulse
- **This is the honest "find out, not prove" result.** One well-known winning village shows no measurable advantage in greenness at 10 m against nearby villages that may also have been treated.
  - That doesn't show the Water Cup failed.
  - It shows that greenness at the village scale is a hard test, and that the design needs a pre-2016 baseline and clean comparison villages.
- **Planet AI is better than I expected.** It works as a fast first-pass analyst (about 15 minutes per site), and its output is close to the right method.
  - But it can't be published without Planet's consent.
  - Its runs aren't reproducible.
  - It doesn't reach the pre-2017 data a baseline needs.
  - Use it to scout and to set hypotheses. EarthPulse's own pipeline repeats the analysis with a Landsat baseline and better comparison villages.
- **Next steps:**
  1. Get the 2016–2019 Water Cup participation and winner lists by village.
  2. Run Velu again in our pipeline with a 2010–2015 Landsat baseline, village boundaries, and comparison villages from a non-pilot taluka.
  3. Find well-level data.
