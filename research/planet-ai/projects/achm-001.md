---
project_id: achm-001
name: "Africa Centre for Holistic Management"
center: [-19.2300, 29.7300]
intervention_start: 2005-01
compare_from: 2017
modules: [locate, change, control, bare_ground, report]
generated_by: build_prompts.py (do not hand-edit)
---
# Planet AI prompts: Africa Centre for Holistic Management

Tags: holistic-management,regenerative-grazing,zimbabwe,savanna,soil-restoration

> **Note:** Management started in 2005-01, before Planet's archive (January 2017 in the Planet AI app). Prompts ask about trends since then, not before vs after. The Landsat/Sentinel pipeline provides the real baseline.

Save each answer to `runs/achm-001/<YYYY-MM-DD>_<module>.md` using `runs/_TEMPLATE.md`.

## locate (v1)

```
Find Africa Centre for Holistic Management near -19.2300, 29.7300 (3,200 ha). Show me the area. Can you see where the managed land ends and the surrounding land begins? Describe the boundary and any visible features: fences, terraces, ponds, tree lines, paddock patterns.
Answer with a table: date or date range | what you see | where (describe it or give coordinates) | imagery used (product and dates) | confidence (high/medium/low) | how this could be wrong.
If the imagery can't answer the question, say so plainly. Don't guess.
Then attach before/after images for the clearest change.
```

## change (v1)

```
At Africa Centre for Holistic Management (-19.2300, 29.7300), how has vegetation changed from 2017 to now? Compare the same season each year: the wettest month and the driest month, separately. Is the change steady, stepwise, or does it follow rainfall from year to year?
Answer with a table: date or date range | what you see | where (describe it or give coordinates) | imagery used (product and dates) | confidence (high/medium/low) | how this could be wrong.
If the imagery can't answer the question, say so plainly. Don't guess.
Then attach before/after images for the clearest change.
```

## control (v1)

```
Find 2-3 nearby areas within about 10 km of Africa Centre for Holistic Management (-19.2300, 29.7300) with similar terrain, soils and land use that are NOT under the same management. From 2017 to now, did they change the same way as Africa Centre for Holistic Management, or differently? If Africa Centre for Holistic Management looks greener, is it greener in every year or only in wet years?
Answer with a table: date or date range | what you see | where (describe it or give coordinates) | imagery used (product and dates) | confidence (high/medium/low) | how this could be wrong.
If the imagery can't answer the question, say so plainly. Don't guess.
Then attach before/after images for the clearest change.
```

## bare_ground (v1)

```
At Africa Centre for Holistic Management (-19.2300, 29.7300), how has the amount of bare ground changed since 2017? Can you see rotational grazing (paddocks grazed at different times, or a moving herd)? Compare with neighboring rangeland or pasture.
Answer with a table: date or date range | what you see | where (describe it or give coordinates) | imagery used (product and dates) | confidence (high/medium/low) | how this could be wrong.
If the imagery can't answer the question, say so plainly. Don't guess.
Then attach before/after images for the clearest change.
```

## report (v1)

```
Write a short shareable report on Africa Centre for Holistic Management (-19.2300, 29.7300) covering what changed since 2017 and how it compares with nearby similar land. Include before/after images. Keep observations separate from interpretation, and list the limits of what imagery alone can show.
```
