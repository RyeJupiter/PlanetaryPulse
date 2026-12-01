# EarthPulse Overhaul: Build Instructions
_v1, 2026-12-01. For Rye and any coding session working in the EarthPulse repo (`C:\Users\Rye\PlanetaryPulse`, github.com/RyeJupiter/PlanetaryPulse)._

## 0. Purpose and outcome

Turn EarthPulse from a static storytelling site with one AppEEARS lookup into a **production satellite data product system with a modern web app**, then add an **ML tillage-detection capstone**.

When done, EarthPulse should demonstrate every skill these postings ask for:
- Muon Space, Software Engineer, IR Data Products (pipelines, latency, orchestration, on-call, xarray/COG/Zarr, Terraform)
- Muon Space, Remote Sensing Data Scientist (derived geospatial products, validation, ML on imagery, ATBDs)
- Regrow-style Geospatial Software Engineer (STAC, PostGIS, FastAPI, Airflow-style orchestration, Docker/Kubernetes)

The ML phase doubles as the UT Austin MSDS capstone.

**The product question:** _For any regeneration project, did the land's water and carbon behavior change compared with similar land nearby that wasn't regenerated, and by how much (with uncertainty)?_

**How to build it:** this plan is executed mostly by AI coding agents under Rye's direction. Section 11 is the agent build protocol (repo files, session routine, acceptance criteria, review, boundaries, what Rye must own personally). Section 12 assesses the deliberately "big-data" choices and gives a scaled-down mode. Read both before starting M0.

**Not in scope (v1):** user accounts or logins; user-uploaded projects; mobile apps; real-time alerts to end users; Kubernetes; multi-region deployment; paid data sources; rewriting the existing 3D story simulations.

---

## 1. Where EarthPulse is today (starting point)

| Area | Current state |
|---|---|
| Hosting | Cloudflare Pages, static HTML at repo root (`index.html`, `explore.html`, `hydro.html`, story pages such as `rain-in-the-valley.html`, `watershed-san-lorenzo.html`) |
| Front end | Hand-written HTML/CSS/vanilla JS in `assets/js`; CesiumJS globe, MapLibre GL 4.7, deck.gl 9 loaded from unpkg |
| Data API | One Cloudflare Pages Function, `functions/api/explore/monthly.js`: calls NASA AppEEARS point sampling, applies QA, returns monthly NDVI/LST medians. Needs Earthdata login |
| Site data | `assets/data/projects.geojson`: 21 tracked regeneration projects (mostly Points, some Polygons; some have `intervention_start`); `public/data/histories` prefetched by `scripts/prefetch-histories.mjs` |
| Science code | `sim/` (Python): Track B hydrology Phase 0 scaffold: watershed delineation, 3DEP DEM, pysheds routing, SSURGO/NLCD curve numbers, PRISM/MRMS precip, water balance (Lyne-Hollick baseflow, SCS-CN), NSE/PBIAS validation, lumped counterfactual. Pilot: White Oak Pastures / Spring Creek (USGS 02357000) |
| Docs | `docs/flood-model-methodology.md` |
| Tests/CI/infra | None |

Keep what works: the story pages, the 3D simulations, the project registry, and the `sim/` hydrology work all carry forward.

---

## 2. Target architecture

```
                 ┌──────────────────────────── AWS (Terraform) ─────────────────────────────┐
 STAC catalogs   │  Orchestrator (Dagster)          S3 bucket                 Postgres+PostGIS │
 (Planetary   ──▶│  ingest → mask → grid →  ──▶  COG / Zarr products  ──▶  projects, stats,   │
 Computer,       │  indices → products → impact   + EarthPulse STAC       runs, QA results    │
 Earth Search,   │  asset checks, schedules, sensors      │                        │           │
 CMR-STAC)       │                                        ▼                        ▼           │
                 │                         TiTiler (map tiles)       FastAPI (JSON API)        │
                 └────────────────────────────────────────┬────────────────────────┬──────────┘
                                                          ▼                        ▼
                                         Web app (Vite + React + TS) on Cloudflare Pages
                                         map, project pages, impact cards, stories, status
```

### Technology choices (with reasons)

| Layer | Choice | Why |
|---|---|---|
| Orchestration | **Dagster** (Python, asset-based) | Asset model fits "data products"; built-in asset checks for QA, schedules, sensors, lineage UI; runs locally and cheaply on ECS; Sylvera uses it. Counts as "Flyte, Airflow, or similar." _Optional learning detour:_ run one flow in Flyte's local sandbox to say you've used it. Avoid self-hosting Flyte or Airflow on Kubernetes (EKS control plane alone ~$73/mo). |
| Array processing | **xarray + rioxarray + Dask**, `odc-stac` or `stackstac` to load STAC items into datacubes | Industry standard; named in Muon/Regrow postings |
| Formats | **COG** per scene/product, **Zarr** datacube per project, NetCDF export, **GeoParquet** for vector stats | Named in postings; cloud-native |
| Catalog | Read: Microsoft **Planetary Computer** STAC (Sentinel-2 L2A, Landsat C2 L2, MODIS, Sentinel-1 RTC, ESA WorldCover, Copernicus DEM), **NASA CMR-STAC** (HLS, SMAP, GPM IMERG). Write: EarthPulse's own static STAC catalog with `pystac` | STAC is the lingua franca; replaces AppEEARS |
| Database | **Postgres + PostGIS** on RDS (smallest instance) | Spatial queries, run history; named in Regrow posting |
| API | **FastAPI** + Pydantic, containerized | Named in Regrow posting; auto OpenAPI docs |
| Tiles | **TiTiler** (dynamic COG tiles) | Standard for serving COGs to MapLibre |
| Compute | **ECS Fargate** for API/TiTiler/Dagster daemon; **AWS Batch on Fargate Spot** (or ECS tasks) for heavy runs | No cluster to babysit; cheap |
| Infra as code | **Terraform** (S3 remote state), one `envs/prod` + `envs/dev` | Named in Muon and Element 84 postings |
| Front end | **Vite + React + TypeScript**, **MapLibre GL** + **deck.gl** (already used), charts with **Observable Plot** or **ECharts**, **Tailwind** or CSS modules, **TanStack Query** for API caching | Modern, fast, typed; keeps current map stack |
| Hosting (web) | Keep **Cloudflare Pages** (already deployed; free) | Don't move what works |
| CI/CD | **GitHub Actions** (repo is on GitHub) | Lint, type-check, tests, build images, Terraform plan, deploy |
| Monitoring | Dagster UI + run-failure alerts (email/Slack), **CloudWatch** alarms, a public **Status** page in the web app | On-call and observability story |
| Testing | **pytest**, golden-file regression tests, **Pandera** schemas for tabular outputs, **Vitest** + **Playwright** for the web | "Tested, reviewed, maintained over time" |

**Monthly cloud budget target: under $50** (RDS t4g.micro ~ $15, Fargate small tasks, S3 a few dollars). Set an AWS Budget alarm at $40 in Terraform.

### Repository layout (monorepo)

```
PlanetaryPulse/
├── web/                     # new React app (Vite + TS)
├── pipeline/                # Dagster project: assets, resources, checks, schedules
│   ├── earthpulse_pipeline/
│   │   ├── assets/          # ingest, masks, indices, products, impact
│   │   ├── checks/          # asset checks (data quality)
│   │   ├── resources/       # STAC clients, S3, Postgres
│   │   └── products/        # product definitions + version registry
│   └── tests/               # unit + golden-file tests
├── api/                     # FastAPI service
├── tiles/                   # TiTiler config / Dockerfile
├── sim/                     # existing hydrology code (kept, gradually tested + wired in)
├── ml/                      # tillage capstone: data prep, training, evaluation, model card
├── infra/                   # Terraform modules + envs
├── docs/
│   ├── atbd/                # one ATBD per product
│   ├── adr/                 # architecture decision records
│   └── runbook.md
├── legacy/                  # current static pages until migrated
└── .github/workflows/
```

Use `uv` (or Poetry) with a lockfile for Python packages, `pnpm` for the web app, and `pre-commit` (ruff, mypy, prettier, eslint).

---

## 3. Data products

Each product gets an ID, a semantic version, an ATBD, QA checks, and STAC metadata (`earthpulse:product`, `earthpulse:version`, `processing:software`, input item IDs).

| ID | Product | Inputs | Resolution / cadence | Coverage |
|---|---|---|---|---|
| **EP-VEG** | NDVI, EVI, NDMI (moisture) | Sentinel-2 L2A + Landsat 8/9 C2 L2 (or HLS v2); MODIS MOD13Q1 for 2000–2016 history | 10–30 m, per scene + monthly composites | Global |
| **EP-LST** | Land-surface temperature | Landsat C2 ST band; MODIS MOD11A2; ECOSTRESS where available | 30–100 m (Landsat), 1 km (MODIS) | Global |
| **EP-ET** | Evapotranspiration | OpenET (US, 30 m monthly); MODIS MOD16A2 elsewhere | 30 m / 500 m | US / Global |
| **EP-SM** | Soil moisture | SMAP L3/L4 (9 km); later: Sentinel-1 downscaled (~100 m) | daily | Global |
| **EP-PRECIP** | Precipitation | GPM IMERG Final; CHIRPS (land, 1981+) | ~10 km / ~5 km, daily | Global |
| **EP-CTX** | Context layers for matching | ESA WorldCover, Copernicus DEM (elevation, slope), soil (SoilGrids; SSURGO in US) | static | Global |
| **EP-IMPACT** | Counterfactual impact estimate per project and variable | EP-VEG/LST/ET/SM/PRECIP + EP-CTX + `intervention_start` | per project | Global |
| **EP-HYDRO** | Watershed water balance (from `sim/`) | USGS NWIS Q, PRISM/IMERG P, SSURGO, DEM | per gauged watershed | US pilots |
| **EP-TILL** | Tillage class + cover crop (capstone) | Sentinel-2 SWIR indices, Sentinel-1 backscatter | per field per season | US Corn Belt first |

### Project geometry upgrade
Several projects are Points. For each, add a reviewed **Polygon** (project boundary) to `projects.geojson` with `boundary_source` and `boundary_confidence`. Point-only projects get a stated buffer (e.g., 500 m) and a "low confidence boundary" flag in the UI. Require `intervention_start` (year-month) for any project that gets EP-IMPACT; projects without it show monitoring only.

---

## 4. Pipeline requirements (engineering)

### 4.1 Ingest
- Query STAC by project polygon (buffered 25 km for control areas) and date range; never hand-download.
- Load with `odc-stac`/`stackstac` into xarray using a fixed per-project grid (UTM, 10 or 30 m) defined once in the project registry.
- Cache raw subsets as Zarr in S3 keyed by (project, collection, date range, grid hash) so reruns are cheap.
- Handle signed URLs (Planetary Computer) and Earthdata auth (CMR-STAC) through Dagster resources; secrets live in AWS Secrets Manager, never in the repo.

### 4.2 Processing stages (each a Dagster asset, partitioned by project and month)
1. **Masking**: Sentinel-2 SCL classes (cloud, shadow, snow, cirrus), Landsat QA_PIXEL bits, MODIS QA. Record masked-pixel fraction per scene.
2. **Harmonization**: apply HLS-style band adjustments (or use HLS directly) so Landsat and Sentinel-2 indices are comparable; document residual bias.
3. **Indices**: NDVI, EVI, NDMI, NDTI; LST conversion (Kelvin to °C, scale factors).
4. **Compositing**: monthly median composites with per-pixel valid-observation count.
5. **Products**: write COGs (internal tiling, overviews, DEFLATE/ZSTD), append to the project Zarr cube, write STAC items.
6. **Stats**: per-project and per-control-region time series to Postgres (and GeoParquet export).
7. **Impact**: run EP-IMPACT when inputs update (section 5).

### 4.3 Data quality (Dagster asset checks; a failing check blocks downstream assets)
- Valid-observation fraction per composite ≥ threshold (default 30%); otherwise mark the month as gap, never fill silently.
- Value ranges: NDVI in [-1, 1]; LST within plausible bounds for the latitude/season; SMAP in [0, 0.6] m³/m³.
- Grid/CRS consistency across all inputs for a project.
- Freshness: newest scene age vs expected revisit (alert if Sentinel-2 data is >20 days stale for a non-cloudy region).
- Drift: monthly value outside the project's own historical 1st–99th percentile flags for review (not failure).
- Schema checks on tabular outputs with Pandera.
- Store every check result in Postgres; surface them on the Status page.

### 4.4 Scheduling and runs
- **Nightly sensor**: look for new STAC items intersecting any active project; launch only the affected partitions.
- **Backfill** command for a project and date range; idempotent (same inputs + same product version = same outputs, byte-identical COGs where practical).
- Every run records: product version, git SHA, input item IDs, runtime per stage, cost estimate.

### 4.5 Performance and cost
Set and publish targets, measure them in CI benchmarks and production:
- **Latency**: new Sentinel-2 scene available → project page updated in **< 30 minutes**.
- **Throughput**: 10 years × 100 km² project backfill in **< 1 hour**.
- **Cost**: dollars per project-year of processing, reported on the Status page.

Profile the slowest stage (`py-spy`, Dask dashboard), fix it (chunking, lazy loading, overviews, avoiding repeated reprojection), and write up the before/after in a Field Notes post. This is the "profiling, parallelization, eliminating fixed overhead" story Muon asks for.

### 4.6 API (FastAPI)
- `GET /projects`, `GET /projects/{id}` (GeoJSON, metadata, boundary confidence)
- `GET /projects/{id}/timeseries?product=EP-VEG&var=ndvi&region=project|control`
- `GET /projects/{id}/impact` (effect sizes, confidence intervals, method version, diagnostics)
- `GET /products`, `GET /products/{id}/versions`
- `GET /status` (last runs, check results, freshness, cost)
- `GET /stac/...` static catalog served from S3/CloudFront
- Pagination, ETag caching, rate limiting, OpenAPI docs published at `/docs`.

### 4.7 Infrastructure (Terraform)
- Modules: `network` (VPC, private subnets, no NAT gateway if avoidable; use VPC endpoints for S3), `storage` (S3 buckets with lifecycle rules), `database` (RDS Postgres + PostGIS), `compute` (ECS cluster, services for API/TiTiler/Dagster, Batch for heavy jobs), `iam` (least privilege per service), `observability` (CloudWatch log groups, alarms, AWS Budget).
- Remote state in S3 with DynamoDB lock. `terraform plan` runs in CI on every PR touching `infra/`; apply on merge to `main` after manual approval.
- Everything tagged `project=earthpulse`, `env=dev|prod`.

### 4.8 CI/CD (GitHub Actions)
- On PR: ruff, mypy, pytest (unit), golden-file tests, small end-to-end pipeline run on a tiny fixture project (1 km², 2 scenes, committed test data under 20 MB), web lint/type-check/Vitest, Playwright smoke test, `terraform fmt/validate/plan`.
- On merge to `main`: build and push Docker images (ECR), deploy ECS services, deploy web to Cloudflare Pages, publish docs.
- Required checks before merge; branch protection on `main`.

### 4.9 Operations
- `docs/runbook.md`: common failures (STAC outage, auth expiry, cloud-covered region, stuck run, DB full) with detection and fix steps.
- Alerts: Dagster run failure → email; check failure on a published product → email; API 5xx rate and latency alarms → email.
- Rye is "on call" for the system: keep a short incident log (`docs/incidents/`) with a written postmortem for any real failure. These make great interview stories.

---

## 5. Science requirements

### 5.1 EP-IMPACT: counterfactual impact estimate
For each project with a boundary and `intervention_start`:
1. **Control pool**: pixels in a 2–25 km ring around the project, excluding other known interventions, water, urban, and different land-cover classes (ESA WorldCover).
2. **Matching**: match each project pixel (or a sample) to control pixels on elevation, slope, aspect, soil, land cover, climate (mean precipitation/temperature), and the **pre-intervention trend** of the outcome variable (at least 3 years before start). Nearest-neighbor or propensity-score matching; document balance (standardized mean differences < 0.1).
3. **Estimate**: difference-in-differences on the matched panel for NDVI, LST, ET, soil moisture: effect = (project after − project before) − (control after − control before), monthly and seasonal.
4. **Uncertainty**: block bootstrap (by year and spatial cluster) for 90% confidence intervals.
5. **Diagnostics** (shown in the UI, not hidden):
   - Pre-trend test (parallel trends before the start date)
   - **Placebo tests**: fake start dates; fake "projects" drawn from the control pool. Real effect should stand out from the placebo distribution.
   - Sensitivity to ring size and matching variables.
6. **Optional**: synthetic control for projects with long pre-periods.
7. **Language rules**: report "associated with" unless diagnostics pass; never claim causation from a failed pre-trend test. Carry over the honest-caveats section from `sim/README.md`.

### 5.2 Validation against ground truth (mini cal/val)
- **Soil moisture**: compare EP-SM with USDA **SCAN** and NOAA **USCRN** stations near US projects (bias, RMSE, unbiased RMSE, correlation).
- **ET**: compare EP-ET with **AmeriFlux** eddy-covariance towers (latent heat → ET) where a tower is within the same land-cover type.
- **Carbon flux (stretch)**: compare vegetation-index trends with AmeriFlux net ecosystem exchange (NEE) at towers on managed grassland/cropland, to discuss how well greenness tracks carbon uptake.
- **Streamflow**: finish the `sim/` baseline gate (NSE/PBIAS/peak error on observed hydrographs) for Spring Creek; publish results as EP-HYDRO v0.1.
- Publish a **validation report** per product version in `docs/validation/` and link it from the UI.

### 5.3 The rainfall question (stretch, research-grade)
Test whether regenerated areas show local changes in ET and surface temperature, and whether any rainfall signal appears downwind in IMERG/CHIRPS. Pre-register the method in a short doc before looking at results. Local rainfall effects are hard to detect at these scales; an honest, well-designed null result is still a strong portfolio piece.

### 5.4 Documentation
- **ATBD** per product in `docs/atbd/` (template: purpose, inputs, algorithm, assumptions, QA, validation, limitations, version history). Muon's Remote Sensing Data Scientist posting asks for ATBDs by name.
- **ADRs** (architecture decision records) for big choices: Dagster vs Airflow/Flyte, RDS vs DuckDB, HLS vs separate Landsat/Sentinel-2.
- Public **Field Notes** posts at each milestone (existing blog).

---

## 6. Modern UI requirements

Build a new React app in `web/`. Keep the current pages working under `legacy/` (served at the same URLs) until each is migrated; story pages and 3D sims can stay as standalone pages linked from the new app.

### 6.1 Information architecture
- **Home**: what EarthPulse is, a live globe/map of tracked projects, three headline findings with links.
- **Explore** (map): all projects; layer picker (NDVI, LST, ET, soil moisture, precipitation, WorldCover); time slider; click a project to open its page. Raster layers come from TiTiler; vectors from the API.
- **Project page**:
  - Header: name, location, practice type, intervention start, boundary confidence.
  - **Impact cards**: for each variable, effect size with 90% CI, a plain-language sentence ("Vegetation greenness rose 0.06 NDVI relative to matched nearby land since 2014; 90% CI 0.03–0.09"), and a diagnostics badge (passed / warning / failed).
  - **Time series chart**: project vs matched control, intervention start marked, gaps shown as gaps (not interpolated), hover tooltips.
  - **Before/after swipe** of true-color and NDVI imagery.
  - **Methods drawer**: matching balance table, placebo distribution plot, links to the ATBD and validation report.
  - **Downloads**: CSV time series, GeoTIFF/COG links, STAC item links, citation text.
- **Products**: one page per product with description, version history, ATBD, validation summary.
- **Status**: last pipeline runs, data freshness per collection, check results, latency and cost metrics. Shows the operations side to recruiters.
- **Stories**: the existing narrative and simulation pages (Rain in the Valley, San Lorenzo watershed, regen-ag pages, hydro physics).
- **About / Contact / Blog** (migrated).

### 6.2 Quality bar
- Responsive (phone through desktop), light and dark themes, keyboard navigable, WCAG 2.1 AA color contrast, colorblind-safe palettes for maps and charts (e.g., viridis/cividis for continuous, tested categorical palette).
- Lighthouse performance ≥ 90 on Home and Project pages; code-split the map and Cesium bundles.
- Every number on screen has units, a date, and a source/version on hover.
- Empty, loading, and error states designed for every view (e.g., "No cloud-free data for this month").
- Typed API client generated from FastAPI's OpenAPI schema.
- Tests: Vitest for components and data formatting; Playwright for "open project page → impact card renders → download CSV."

---

## 7. ML capstone: tillage detection (EP-TILL)

### 7.1 Problem
Classify each field-season as **conventional till / reduced till / no-till**, and detect **winter cover crop presence**, from satellite time series. This is the same problem Regrow's OpTIS system solves at scale, and it connects back to EP-IMPACT: fields that adopt no-till or cover crops become "projects" whose water/carbon behavior can be compared with matched fields.

### 7.2 Region and season
Start with one Corn Belt state with good public label data (e.g., Indiana or Iowa), 2018 onward (Sentinel-2 + Sentinel-1 coverage). Season window: post-harvest fall through spring planting.

### 7.3 Labels (verify availability and license before committing)
- **State roadside tillage transect surveys** (e.g., Indiana's cropland tillage transect, Iowa surveys): point observations of residue/tillage class. Best candidate for field-level labels.
- **CTIC / OpTIS county-level statistics**: for aggregate validation (does the model's county share of no-till match published estimates?).
- **USDA NASS Cropland Data Layer**: crop type per pixel (corn/soy masks, crop rotation features).
- **Field boundaries**: USDA Common Land Units are restricted; use open alternatives (e.g., Fields of The World, or derived boundaries) and document the choice.
- **Cover crops**: published satellite cover-crop maps or survey data for the chosen state as labels or validation.
If field-level labels prove too thin, fall back to: weak labels from established index thresholds (minimum NDTI) refined by a smaller hand-labeled set (label 300–500 fields yourself from imagery with a written labeling protocol and a second-pass agreement check).

### 7.4 Features
- **NDTI** (normalized difference tillage index) = (SWIR1 − SWIR2) / (SWIR1 + SWIR2); **minimum NDTI** in the spring window (a published crop-residue signal).
- Residue indices (e.g., STI), NDVI/EVI time series (cover crop greenness in winter/spring), NDMI.
- **Sentinel-1** VV/VH backscatter and ratio (surface roughness after tillage; works through clouds).
- Soil moisture and precipitation context (wet soil darkens SWIR and confounds residue signals; this is a known failure mode to quantify).
- Crop type and rotation from CDL.

### 7.5 Models (in order)
1. **Baseline**: minimum-NDTI threshold rule (reproduce the published approach).
2. **Gradient boosting** (LightGBM/XGBoost) on engineered time-series features; SHAP for feature importance.
3. **Deep temporal model** on per-field time series (temporal CNN, LTAE, or a pretrained remote sensing foundation model such as Presto), using **TorchGeo** for data handling.
Compare all three on the same splits; ship the simplest one that is within error bars of the best.

### 7.6 Evaluation (no leakage)
- **Spatial cross-validation**: split by county (or spatial blocks), never random pixel splits.
- **Temporal holdout**: train on earlier years, test on the latest year.
- Metrics: per-class precision/recall/F1, macro-F1, confusion matrix, calibration (reliability plot).
- **Aggregate check**: model's county-level no-till share vs CTIC/OpTIS-style statistics (correlation, bias).
- **Error analysis**: performance vs soil moisture at acquisition, cloud gaps, crop type, residue amount; map of errors.
- Write a **model card** (data, intended use, limits, performance by subgroup).

### 7.7 Productionize
- Wrap inference as Dagster assets → EP-TILL COGs + per-field GeoParquet + STAC items; model versioned with weights in S3 and a registry entry (MLflow or a simple versioned manifest).
- UI layer: tillage/cover-crop map with confidence; field popups.
- **Close the loop**: pick fields that switched to no-till/cover crops in year N, match them with fields that didn't, and run EP-IMPACT on ET, LST and soil moisture. That result is the capstone headline: "What happens to water when farms stop tilling?"

### 7.8 Capstone deliverables
Report (paper format), model card, ATBD for EP-TILL, reproducible notebooks plus the production code path, a Field Notes post, and a 10-minute talk/demo.

---

## 8. Milestones and acceptance criteria

| # | Milestone | Duration (part-time, ~8–10 h/week) | Done when |
|---|---|---|---|
| **M0** | Repo restructure + tooling + agent harness | 1–2 weeks | Monorepo layout, `uv`/`pnpm` lockfiles, pre-commit, GitHub Actions running lint + tests on PR; agent files from 11.1 in place (`CLAUDE.md`, `features.json`, `progress.md`, `init.sh`, fixtures, reviewer agent, settings/hooks); current site still deploys unchanged |
| **M1** | Pipeline MVP, local | 3–4 weeks | Dagster runs locally for 3 pilot projects (White Oak Pastures, Loess Plateau, one more with a polygon): STAC ingest → masking → NDVI/LST monthly composites → COG + Zarr + STAC items; asset checks pass/fail correctly; golden-file test in CI |
| **M2** | Cloud deploy (lean profile, section 12.3) | 2–3 weeks | Terraform creates S3, the database (DuckDB/GeoParquet or a small RDS PostGIS, per ADR), API + TiTiler (Lambda or scale-to-zero), scheduled Dagster jobs; nightly sensor processing new scenes; alerts on failure; AWS Budget alarm; runbook v1; monthly cost under $15 |
| **M3** | New web app v1 | 3–4 weeks | Explore map with raster layers from TiTiler; project pages with time series from the API; Status page; Lighthouse ≥ 90; deployed to Cloudflare Pages alongside legacy pages |
| **M4** | Performance pass | 1–2 weeks | Latency, throughput and cost targets measured and published; one profiled-and-fixed bottleneck written up |
| **M5** | Remaining products | 3–4 weeks | EP-ET, EP-SM, EP-PRECIP, EP-CTX live with checks and ATBD drafts |
| **M6** | EP-IMPACT + validation | 4–6 weeks (first MSDS semester) | Matching, DiD, bootstrap CIs, pre-trend and placebo diagnostics in pipeline and UI; validation reports vs SCAN/USCRN and AmeriFlux; EP-HYDRO baseline gate result for Spring Creek |
| **M7** | Tillage capstone | 1–2 semesters | Labels assembled; baseline/GBM/deep models compared with spatial CV; EP-TILL in production; no-till impact analysis; capstone report + model card |

**Job-search checkpoint:** after M2 + M3 (about 2–3 months), EarthPulse already demonstrates the Muon IR Data Products / geospatial data engineer stack. Update the resume then.

---

## 9. What each milestone gives the resume

- **M1–M2**: "Built a STAC-driven satellite data pipeline (Dagster, xarray/Dask, COG/Zarr) on AWS with Terraform, processing Sentinel-2/Landsat/MODIS for 20+ regeneration projects nightly with automated data-quality gates."
- **M3**: "Shipped a React/MapLibre web app serving COG tiles (TiTiler) and a FastAPI backend with typed clients and end-to-end tests."
- **M4**: "Cut scene-to-product latency from X to Y minutes by profiling and re-chunking the processing chain; published per-project processing cost."
- **M6**: "Designed a matched-control difference-in-differences method with placebo diagnostics to estimate regeneration impacts on vegetation, temperature, ET and soil moisture; validated satellite products against SCAN and AmeriFlux ground stations."
- **M7**: "Trained and productionized a tillage/cover-crop classifier from Sentinel-1/2 time series with spatial cross-validation; estimated the water-balance effect of no-till adoption."

---

## 10. Guardrails

- **Scientific honesty**: gaps stay gaps; uncertainty is always shown; diagnostics failures are shown, not hidden. Keep the "Honest caveats" from `sim/README.md` and extend them per product.
- **Secrets**: Earthdata, AWS and Cloudflare credentials only in AWS Secrets Manager / GitHub Actions secrets / Cloudflare env vars. Remove any credential forwarding from the browser once the backend holds service credentials.
- **Costs**: budget alarm in Terraform; scale-to-zero where possible; lifecycle rules on raw caches.
- **Scope**: migrate pages gradually; don't rewrite the 3D simulations; don't build Kubernetes until there is a reason.
- **Licensing**: record the license of every input dataset in its STAC metadata and on product pages; check label-data licenses before publishing derived maps.
- **Commits**: small PRs with tests; `main` always deployable.

---

## 11. Agent build protocol

Sources: Anthropic, "Effective harnesses for long-running agents" and "Harness design for long-running apps"; Claude Code best practices docs; Addy Osmani, "How to write a good spec for AI agents"; GitHub Spec Kit. The core lessons: agents start each session with no memory, declare victory early, mark work done without testing, try to build too much at once, and grade their own work too kindly. Each rule below counters one of those.

### 11.1 Files the repo must have (created in M0)
| File | Purpose |
|---|---|
| `CLAUDE.md` (and `AGENTS.md` symlink/copy for other tools) | Under ~150 lines. Only what an agent can't learn by reading code: exact commands (`uv run pytest pipeline/tests -k <name>`, `pnpm --dir web test`, how to run one test), repo map, the boundaries in 11.6, legacy patterns not to copy (root HTML pages), decisions not visible in code. No ALL-CAPS emphasis. Update it whenever a correction has to be given twice. |
| `docs/overhaul-plan.md` | This document: the "why" and the product spec. Agents read the relevant section, not all of it, per task. |
| `docs/features.json` | The feature list (11.3). The single source of truth for what is done. |
| `docs/progress.md` | Append-only log: date, session goal, what changed, evidence (commands run + results), open issues, next step. |
| `init.sh` (+ `init.ps1`) | One command that installs deps, starts local services (`docker compose up`: Postgres/PostGIS, Dagster, API, TiTiler, web dev server) and runs a smoke test. Agents never have to work out how to run the app. |
| `fixtures/` | Tiny offline test data (1 km² project, 2–3 scenes, < 20 MB) so tests never need network access or credentials. |
| `docs/adr/` | One short ADR per significant decision, written before or with the change. |
| `.claude/agents/reviewer.md` | Read-only reviewer subagent (tools: Read, Grep, Glob, Bash for running tests only). |
| `.claude/settings.json` | Permissions and hooks (11.7). |

### 11.2 Decided vs open
- **Decided (agents must not change without an ADR approved by Rye):** Dagster, xarray/Dask, COG/Zarr/STAC, Postgres+PostGIS, FastAPI, TiTiler, Terraform on AWS, React+TS+MapLibre on Cloudflare Pages, GitHub Actions, the product IDs and the EP-IMPACT method. These are chosen on purpose because they are the skills the target jobs ask for.
- **Open (agent picks, records in an ADR):** chart library (Observable Plot vs ECharts), CSS approach, STAC loader (odc-stac vs stackstac), ORM vs raw SQL, test helpers, internal module structure.
- If an agent believes a decided item is wrong, it stops and writes the case in `docs/progress.md` instead of changing course.

### 11.3 Feature list format
Each milestone is broken into features of roughly one session each (2–4 hours of agent work). Stored as JSON (agents are less likely to rewrite JSON than Markdown):
```json
{
  "id": "M1-07",
  "milestone": "M1",
  "title": "Sentinel-2 cloud/shadow masking asset",
  "depends_on": ["M1-05"],
  "acceptance": [
    "Asset `s2_masked` masks SCL classes 3, 8, 9, 10, 11 (shadow, cloud medium/high, cirrus, snow)",
    "Writes masked-fraction per scene to the `scene_qa` table",
    "Unit test on fixtures/s2_small passes with expected masked fraction 0.42 ± 0.01",
    "Asset check fails when valid fraction < 0.30 and blocks `ndvi_monthly`"
  ],
  "must_not": [
    "No gap filling or interpolation",
    "No network calls in tests"
  ],
  "verify": "uv run pytest pipeline/tests/test_masking.py -v && uv run dagster asset materialize --select s2_masked -m earthpulse_pipeline --partition fixture",
  "passes": false,
  "evidence": ""
}
```
Rules: an agent may only change `passes` and `evidence`. Never delete or weaken an acceptance criterion or a test to make it pass; if a criterion is wrong, flag it in `progress.md` for Rye. `passes: true` requires the `verify` command's output pasted (or summarized with exit codes) in `evidence`. UI features need a Playwright test or screenshot as evidence, not just unit tests.

The first task of each milestone is for an agent to draft that milestone's feature list from sections 3–8; **Rye reviews and edits it before any code is written** (Plan Mode / read-only).

### 11.4 Session routine
**Start:** read `CLAUDE.md`, the tail of `docs/progress.md`, `git log -10`, and `docs/features.json`; run `./init.sh` and confirm the smoke test passes (fix a broken baseline before anything new); pick the highest-priority unblocked feature with `passes: false`; state the plan in 3–6 lines.
**Work:** one feature per session. Write or extend the test first where practical. Keep diffs focused on that feature.
**End:** run the feature's `verify` and the full fast test suite; update `features.json` and `progress.md`; commit on a feature branch with a descriptive message; open a PR. The tree must be left in a clean, runnable state. If the feature isn't finished, say so plainly in `progress.md`, with what's left.
Start a fresh session (or `/clear`) between features. After two failed corrections on the same issue, stop, clear, and rewrite the prompt with what was learned.

### 11.5 Review and evaluation (separate from the builder)
- **Code review:** every PR gets a pass from the read-only reviewer subagent checking the diff against the feature's acceptance and must-not lists, tests, and this plan's guardrails. Tell it to skip style nits and report concrete defects with file:line.
- **UI evaluation:** at the end of each UI milestone, an evaluator agent drives the running app with Playwright like a user and grades it against a rubric with hard thresholds:
  - Functionality (every acceptance flow works; empty/loading/error states present)
  - Data honesty (gaps visible, units/dates/sources on every number, CIs shown)
  - Design quality and originality (coherent visual identity fitting EarthPulse; penalize generic template look: default gradients, card soup, stock hero sections)
  - Craft (alignment, spacing, contrast, responsiveness, keyboard navigation, Lighthouse ≥ 90)
  Any criterion below threshold fails the milestone. Calibrate the evaluator once with an example of a good and a bad screen; read its logs early, since evaluators tend to talk themselves into approving real bugs.
- **Science review:** agents can produce plausible but wrong science. Method changes in EP-IMPACT, validation, or EP-TILL need Rye's sign-off, a written rationale, and a test on synthetic data with a known answer (e.g., inject a +0.05 NDVI effect into fixture data and confirm the estimator recovers it within its CI; confirm placebo runs return ~0).
- **Human gate before merge to `main`:** Rye approves. Deploys and `terraform apply` happen only from `main`.

### 11.6 Boundaries
- **Always:** run tests before claiming done; keep secrets out of the repo; use fixtures in tests; record decisions in ADRs; show evidence.
- **Ask Rye first:** `terraform apply`; anything that creates AWS spend above the budget alarm; deleting S3 data or DB tables; adding a paid service or new cloud provider; changing a decided item (11.2); changing a product's algorithm or version; publishing anything under Rye's name (blog posts, LinkedIn).
- **Never:** commit credentials or `.env`; edit or delete tests/golden files to make them pass; mark a feature passing without evidence; push directly to `main`; fabricate validation numbers or labels; interpolate over data gaps silently.

### 11.7 Deterministic enforcement (don't rely on prompts alone)
- `.claude/settings.json` permissions: deny reading `.env*` and `infra/**/*.tfvars`; ask before `git push`, `terraform apply`, `aws s3 rm`, `wrangler deploy`.
- Hooks: format on edit (ruff/prettier); a Stop hook that runs `ruff check`, `mypy` on changed packages and the fast test suite, and blocks finishing on failure.
- CI required checks and branch protection mirror the same rules, so nothing merges that skips them.
- Unattended or headless runs (`claude -p`) use narrow `--allowedTools`, `--max-turns`, and `--max-budget-usd`, and only ever produce PRs.

### 11.8 Parallel work
Safe to parallelize across separate areas with git worktrees (one agent on `web/`, one on `pipeline/`, one on `infra/`). Never two agents on the same files. Start with two at a time. Cross-area contracts (API schema, STAC metadata fields, table schemas) are defined first in a shared file and changed only by PR.

### 11.9 What Rye must own personally
EarthPulse is a portfolio piece; interviewers will ask Rye to explain and extend it. Building it with agents is itself a strength (Rye's resume already leads with agentic AI development), but only if Rye can defend every part. Rule:
- Rye writes or rewrites by hand: the ADRs, the EP-IMPACT method and its synthetic-data test, the EP-TILL evaluation design and model card, the validation reports' conclusions, and at least one pipeline stage end to end (suggest masking + compositing) and one Terraform module.
- For every other merged feature, Rye can explain what it does, why, and how it's tested, and could rebuild it. If not, ask the agent to walk through it before merging.
- Keep a short "built with agents" note in the README describing the workflow (feature list, reviewer, evaluator, gates). Hiring managers increasingly want exactly this skill.

---

## 12. Scale assessment: production patterns on a small project

Several choices (Dagster, Dask, Zarr, PostGIS on RDS, Terraform with two environments, ECS services, AWS Batch, latency SLOs, a published STAC catalog) are built for larger data than 21 projects. That is intentional: they are what the target jobs use. Here is what it costs and how to keep it honest.

### 12.1 Actual data size
- Monitoring (21 projects, ~100 km² each, 10 m Sentinel-2, a handful of indices, monthly composites, 10 years): about **1–3 GB per project, ~20–60 GB total**, plus temporary raw caches. One laptop could process this; Dask and a cloud orchestrator are not required for it.
- Hydrology (`sim/`): small; a few watersheds of DEMs and daily time series.
- **Tillage capstone is the real big-data job**: one Corn Belt state (Iowa ≈ 145,000 km²) at 10 m is ≈ 1.45 billion pixels per scene date; a season of Sentinel-1 and Sentinel-2 is **terabytes of reads**. Here chunked Dask processing, batch compute, Zarr, and cost tracking are genuinely needed.

### 12.2 Implications
| Choice | Benefit | Cost / risk at this scale | Keep it honest by |
|---|---|---|---|
| Dagster orchestration | Lineage, asset checks, schedules: exactly the "orchestration + data quality" story | Another service to run; learning curve | Run it locally first; in the cloud run only the daemon + scheduled jobs |
| Dask + Zarr | Required for the tillage capstone; named skills | Overhead and debugging complexity on small jobs; can be slower than plain NumPy | Use Dask only where chunks exceed memory; benchmark both ways and write it up |
| Postgres + PostGIS on RDS | Named skill; spatial SQL | ~$15/mo for modest data; backups/upgrades to manage | Start with DuckDB + GeoParquet on S3 in M1; move to PostGIS in M2 behind the same interface; ADR records the trade-off |
| ECS Fargate always-on services (API, TiTiler, Dagster) | Realistic production deployment | ~$30–70/mo if all run 24/7 | Scale API and TiTiler to Lambda (Mangum, TiTiler's Lambda build) or scale-to-zero; run Dagster jobs as scheduled tasks |
| Terraform with dev + prod | Named skill; realistic | Two environments ≈ double cost and drift | One cloud env (prod) + local docker compose as "dev" |
| AWS Batch / Spot | Needed for tillage backfills | Unneeded for monitoring | Add in M7, not M2 |
| Latency / throughput SLOs | Muon-style operations story | Nightly updates are plenty for users | Keep the targets as engineering exercises; don't page yourself at night |
| Published STAC catalog | Interoperability; named skill | Little | Keep |
| Monitoring + on-call | Strong interview stories | Alert fatigue while working full time | Email alerts only, daily digest; incident log for real failures |

**Bottom line:**
- **Cost:** about $40–80/month in full production mode vs under $10/month in a serverless/scale-to-zero mode. Set the AWS Budget alarm before deploying.
- **Time:** the production pieces roughly double the effort of M2–M4 compared with a simple static-plus-functions build; the learning and resume value is the point.
- **Maintenance:** more parts to keep alive while employed. Use scale-to-zero, email digests, and dependency updates via Dependabot to keep upkeep under an hour a week.
- **Perception:** interviewers may ask "isn't this over-engineered for 21 sites?" The right answer, ready in the ADRs: "Yes for monitoring; I built it at production grade on purpose to practice the patterns, measured the overhead, and the tillage capstone (terabytes over a state) is where those patterns pay for themselves. Here's what I'd strip out if this were a small product." That self-awareness is a strength.

### 12.3 Two deployment profiles
- **Lean (default until M6):** docker compose locally; in AWS: S3 + DuckDB/GeoParquet or a single small RDS, API and TiTiler on Lambda, Dagster jobs as scheduled ECS tasks, one environment. Target < $15/mo.
- **Full (M7 tillage runs):** add AWS Batch on Spot with Dask workers for state-scale processing, turned on for the run and torn down after; budget per run estimated in advance and recorded.

---

## Sources for section 11
- Anthropic, [Effective harnesses for long-running agents](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- Anthropic, [Harness design for long-running apps](https://www.anthropic.com/engineering/harness-design-long-running-apps)
- Claude Code docs, [Best practices](https://code.claude.com/docs/en/best-practices)
- Addy Osmani, [How to write a good spec for AI agents](https://addyosmani.com/blog/good-spec/)
- GitHub, [Spec Kit](https://github.github.com/spec-kit/)
