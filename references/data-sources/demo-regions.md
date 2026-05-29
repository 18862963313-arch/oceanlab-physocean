# Demo Regions — Evals & Default Downloads

Single source of truth for skill-creator evals and README quick start.  
Change bbox here only; update README + SCHEME if defaults move.

## Primary — Argo NW Pacific (Tier A default)

| Field | Value |
|-------|-------|
| Name | `argo_nwpacific` |
| West / East / South / North | 130, 135, 25, 30 (°E/°N) |
| Time start / end | 2020-01-01, 2023-12-31 |
| Source | Ifremer ERDDAP `ArgoFloats` |
| Output file | `demo-data/argo_nwpacific_subset.nc` |
| Use | T-S, profiles, irregular section demos |

**Caption note:** Argo profiling floats; irregular spacing — not a synoptic ship survey.

## Synthetic fallback (no network)

| Field | Value |
|-------|-------|
| Path | `demo-data/synthetic_cruise/` |
| Use | Unit tests, offline eval |
| Label | Must say **synthetic** in output |

## Phase 2 — Met buoy (optional)

Match basin to Argo demo when testing NDBC:

- Search NDBC stations near 130–135°E, 25–30°N
- Dataset: `cwwcNDBCMet` (see `met-buoy-era5.md`)

Not part of Phase 1 MVP evals.

## Changing region

If user needs South China Sea or Kuroshio demo for articles:

1. Confirm bbox + dates with user
2. Update this file + run `download_argo_box.py`
3. Document new bbox in obs-contract and output.md citation block

Do not change eval assertions silently without updating `evals/evals.json`.
