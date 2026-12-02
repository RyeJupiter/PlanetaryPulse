---
project_id: loess-001
name: "Loess Plateau Restoration"
center: [36.0000, 109.2500]
intervention_start: 1999-01
compare_from: 2017
modules: [locate, change, control, water_structures, dry_season_green, report]
generated_by: build_prompts.py (do not hand-edit)
---
# Planet AI prompts: Loess Plateau Restoration

Tags: landscape-restoration,soil-conservation,china,watershed,documentary

> **Note:** Management started in 1999-01, before Planet's archive (January 2017 in the Planet AI app). Prompts ask about trends since then, not before vs after. The Landsat/Sentinel pipeline provides the real baseline.

> **Note:** This project covers a large area (35,000 km²). Choose one village, sub-catchment or property to ask about, and record which one in the run file.

Save each answer to `runs/loess-001/<YYYY-MM-DD>_<module>.md` using `runs/_TEMPLATE.md`.

## locate (v1)

```
Find Loess Plateau Restoration near 36.0000, 109.2500 (35,000 km²). Show me the area. Can you see where the managed land ends and the surrounding land begins? Describe the boundary and any visible features: fences, terraces, ponds, tree lines, paddock patterns.
Answer with a table: date or date range | what you see | where (describe it or give coordinates) | imagery used (product and dates) | confidence (high/medium/low) | how this could be wrong.
If the imagery can't answer the question, say so plainly. Don't guess.
Then attach before/after images for the clearest change.
```

## change (v1)

```
At Loess Plateau Restoration (36.0000, 109.2500), how has vegetation changed from 2017 to now? Compare the same season each year: the wettest month and the driest month, separately. Is the change steady, stepwise, or does it follow rainfall from year to year?
Answer with a table: date or date range | what you see | where (describe it or give coordinates) | imagery used (product and dates) | confidence (high/medium/low) | how this could be wrong.
If the imagery can't answer the question, say so plainly. Don't guess.
Then attach before/after images for the clearest change.
```

## control (v1)

```
Find 2-3 nearby areas within about 10 km of Loess Plateau Restoration (36.0000, 109.2500) with similar terrain, soils and land use that are NOT under the same management. From 2017 to now, did they change the same way as Loess Plateau Restoration, or differently? If Loess Plateau Restoration looks greener, is it greener in every year or only in wet years?
Answer with a table: date or date range | what you see | where (describe it or give coordinates) | imagery used (product and dates) | confidence (high/medium/low) | how this could be wrong.
If the imagery can't answer the question, say so plainly. Don't guess.
Then attach before/after images for the clearest change.
```

## water_structures (v1)

```
At Loess Plateau Restoration (36.0000, 109.2500), can you see water-harvesting structures (terraces, swales, ponds or check dams)? When did each first appear? After rain, does water or green vegetation persist longer behind or below them than on nearby slopes without structures?
Answer with a table: date or date range | what you see | where (describe it or give coordinates) | imagery used (product and dates) | confidence (high/medium/low) | how this could be wrong.
If the imagery can't answer the question, say so plainly. Don't guess.
Then attach before/after images for the clearest change.
```

## dry_season_green (v1)

```
At Loess Plateau Restoration (36.0000, 109.2500), in the driest month of each year since 2017, how much green vegetation or open water remains along drainages, channels and low spots? Compare with similar drainages nearby that have no restoration work.
Answer with a table: date or date range | what you see | where (describe it or give coordinates) | imagery used (product and dates) | confidence (high/medium/low) | how this could be wrong.
If the imagery can't answer the question, say so plainly. Don't guess.
Then attach before/after images for the clearest change.
```

## report (v1)

```
Write a short shareable report on Loess Plateau Restoration (36.0000, 109.2500) covering what changed since 2017 and how it compares with nearby similar land. Include before/after images. Keep observations separate from interpretation, and list the limits of what imagery alone can show.
```
