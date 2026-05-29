# Public Data Sources — Overview

Open-data policy for `oceanlab-physocean`: **prefer reproducible, citable, programmatic access** for demos and evals; never block on paid or login-only sources unless the user provides files.

## Tier model

| Tier | Meaning | MVP |
|------|---------|-----|
| **A — Scripted** | Bundled `scripts/download_*.py` or documented ERDDAP URL template | **Argo (Ifremer ERDDAP)** |
| **B — Agent-guided** | Web portal + email/async; agent gives exact steps | WODselect, GO-SHIP, PANGAEA |
| **C — Complement only** | Reanalysis / model — label as **not in-situ** in caption | ERA5, CMEMS analysis |

**Rule:** Figures for **JPO/JGR** using open data must state **instrument type** (e.g. Argo float vs ship CTD) and **processing level** in caption / obs-contract.

## By observation type

| Type | Primary open source | Tier | Detail doc |
|------|---------------------|------|------------|
| CTD-like profiles (T, S, P) | **Argo GDAC / ERDDAP** | A | `argo-erddap.md` |
| Ship CTD / bottle casts | **WOD (NCEI)** | B | `wod-ncei.md` |
| Repeat hydrography cruises | **GO-SHIP** | B | `goship-pangaea.md` |
| Meteorology (buoy) | **NDBC via ERDDAP** | A/B | `met-buoy-era5.md` |
| Meteorology (gridded) | **ERA5 (CDS)** | C | `met-buoy-era5.md` |
| ADCP currents | NCEI / project archives | B | `adcp-mooring.md` |
| Mooring T/S | PIRATA, TAO, CMEMS in-situ | B | `adcp-mooring.md` |

**Atlas gallery (12 families):** see `atlas-gallery-sources.md` — Argo + CCHDO P18 + NDBC 46012.

## Default demo region (evals & synthetic fallback)

For skill-creator evals without user data:

| Demo | Region | Source |
|------|--------|--------|
| **Argo box** | 25–30°N, 130–135°E (NW Pacific) | Ifremer ERDDAP `ArgoFloats` |
| **Met buoy** | NDBC station in same basin (if reachable) | `cwwcNDBCMet` |
| **Synthetic cruise** | `demo-data/synthetic_cruise/` | No network |

Change demo bbox only in one place (`references/data-sources/demo-regions.md`).

## What to ask the user (data intake)

| Step | Question |
|------|----------|
| 1 | 已有本地文件，还是从公开库拉？ |
| 2 | 观测类型：Argo / 船测 CTD / 气象 / ADCP？ |
| 3 | 区域 + 时间窗 |
| 4 | 若公开数据：接受 **Argo** 作 CTD 演示，还是必须 **WOD 船测**？ |
| 5 | 气象：实测 buoy 还是 ERA5（须在 caption 标明）？ |

## Citation pattern (all sources)

Every deliverable `output.md` must include:

```text
Dataset:
Provider:
Access URL / API:
Retrieval date:
Spatial/temporal subset:
Variables used:
License / terms:
Limitation note:
```

## Network reliability (China)

| Source | Typical reachability | Fallback |
|--------|---------------------|----------|
| Ifremer ERDDAP | Often OK | User local `.nc`; synthetic |
| NOAA ERDDAP (NDBC) | Variable | Manual CSV from NDBC website |
| WODselect | Variable | Email async; user uploads |
| CDS ERA5 | Needs API key + network | User provides CSV |

Do **not** silently substitute synthetic data for publication runs without labeling.

## Related skills

- `oceanlab-seafloor` → `gebco-download.md` (bathymetry only)
- `offshore-wind-metocean-assessment` → `data-sources.md` (reanalysis / CMEMS for engineering)
