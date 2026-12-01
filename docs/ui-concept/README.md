# EarthPulse UI concept (Regeneration Impact Report)

Design concept from 2026-12-01. **All numbers and project names are illustrative sample data, not real results.**

Live canvas (private to Rye unless shared): https://claude.ai/artifact/VL96mGhejoXvL48J4FjDJj

| File | Screen |
|---|---|
| `Main.dc.html` | 1 · Explore: project list, map layers, time slider, project preview |
| `Report.dc.html` | 2 · Regeneration Impact Report: short answer, impact cards with sources, project vs control chart / effect view, before-after swipe, trust checks + placebo test, data sources, methods, limits, bigger picture |
| `Watershed.dc.html` | 3 · Watershed tier: detectability check first, then baseflow and storm-peak results or recommended alternatives |
| `canvas.json` | Canvas layout index |

Positioning: "Local action. Local results. Checked from space." Evidence that regenerating land measurably changes how it holds water and heat, verified with independent public satellite data (NASA, USGS, ESA) anyone can re-check.

Notes:
- These are Design-canvas component files (`.dc.html`). They load `./support.js` from the canvas runtime, so they don't render standalone in a browser. Use them as the reference spec for the React build in `web/` (overhaul plan section 6) or open the live canvas above.
- The overhaul plan is `docs/overhaul-plan.md`.
