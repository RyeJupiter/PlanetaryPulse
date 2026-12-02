# Planet AI research log

Planet AI, launched in late 2026 and in open beta at the time of writing, is a chat-on-a-map app built on Planet's daily imagery archive. You ask in plain language. It finds places, shows change over time with side-by-side views and timelapses, and writes shareable reports with embedded imagery.

This folder holds the questions we ask it for each EarthPulse project, and a record of every answer.

## What it is good for, and what it is not

| Use Planet AI for | Do not use it for |
|---|---|
| **Scouting:** is there visible change at this site, and when did it start? | Numbers in an Impact Report (effect sizes, percentages, confidence intervals) |
| **Dating interventions** that aren't documented, e.g. when terraces, ponds or check dams first appear | Anything a funder or verifier will rely on without an independent check |
| Finding candidate **comparison land** nearby | Baselines before about 2016; the archive doesn't go back further |
| **Before/after images** and narrative for the Field Notes and report pages | Water outcomes such as streamflow and soil moisture. Imagery only shows surface greenness and open water |
| **Cross-checking:** does it see the same story our pipeline measures? | Repeatable results. The same prompt can give different answers on different days |

**Why:**
- Its answers aren't reproducible.
- Planet hasn't published error rates for its search or change detection.
- It doesn't report uncertainty the way the matched-control method does.

So we treat each answer as a **lead** and test it. The report pipeline (overhaul plan, section 5) produces the numbers. Planet AI tells us where to look and gives us the pictures.

If we want Planet to supply measured values instead, the right product is **Planetary Variables**: Crop Biomass at 3 m or 10 m, Soil Water Content, and Land Surface Temperature. These come through the Subscriptions API as dated, versioned time series and would feed the pipeline like any other source. Access options:
- the 30-day Insights Platform trial;
- the Education & Research program, once enrolled in the MSDS (free, about 3,000 km²/month of PlanetScope);
- paid access.

## Layout

```
research/planet-ai/
  README.md              this file
  templates.yaml         prompt modules with {placeholders}
  build_prompts.py       projects.geojson + templates -> projects/<id>.md
  projects/<id>.md       ready-to-paste prompts for each project (generated; don't edit by hand)
  runs/<id>/<date>_<prompt>.md   one file per answer, saved verbatim
  runs/_TEMPLATE.md      copy this for each new run
  claims.csv             one row per claim pulled from a run, with its verification status
```

**Why this structure:**
- **Prompts are generated, not hand-written.**
  - When a project is added to `projects.geojson`, run `python research/planet-ai/build_prompts.py` and it gets a prompt set chosen by its tags (water harvesting, grazing, orchard and so on).
  - Changing a template updates every project.
- **Runs are immutable.** Each run file records:
  - the exact prompt;
  - its template ID and version;
  - the date;
  - the app's version or beta label;
  - the answer, verbatim;
  - links to any screenshots.

  Because the model changes over time, the date and version are what make a run interpretable later.
- **Claims are separate from runs.** `claims.csv` pulls the testable statements out of the answers (for example, "greening along the contour swales from 2019") and tracks each one:

  | Status | Meaning |
  |---|---|
  | `unverified` | Not yet tested against the pipeline |
  | `confirmed` | The pipeline agrees |
  | `contradicted` | The pipeline disagrees |
  | `untestable` | No way to check it |

  This is the useful dataset. Over time it shows how often Planet AI agrees with the measurements, which is a result worth publishing in its own right.

## Workflow

1. Run `python research/planet-ai/build_prompts.py`.
2. Open `projects/<id>.md` and paste prompts into Planet AI in order. Each prompt asks for a fixed table format so answers can be compared.
3. Copy `runs/_TEMPLATE.md` to `runs/<id>/<YYYY-MM-DD>_<prompt-id>.md`. Paste the answer verbatim, and save screenshots next to it.
4. Add one row to `claims.csv` for each testable statement, with status `unverified`.
5. When the pipeline covers the project, update each claim's status and add a note.
6. In the Impact Report, any Planet AI material appears only as a labeled image or observation, for example "Planet AI observation, 2026-12-03, unverified". It is never used as a number.

## Rules

- Never edit a saved answer. If it's wrong, record that in `claims.csv`.
- Re-run a prompt no more than about once per quarter per project, and keep both runs. Differences between runs are data too.
- Follow Planet's terms of use for images and reports. Check the license before putting any Planet imagery on the public site.
