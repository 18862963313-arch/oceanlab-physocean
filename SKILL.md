---
name: oceanlab-physocean
description: >-
  Publication-grade physical oceanography observation workflow for Python (pandas, xarray,
  matplotlib, gsw). First public branch of the OceanLab Figure family. Use when creating or
  auditing CTD profiles, T-S diagrams, hydrographic sections, cruise multi-panels, or journal-ready
  SVG/PDF exports for JPO, JGR-Oceans, GRL, or L&O. Includes Argo ERDDAP subset download (Ifremer)
  when user provides bbox and dates, or plotting from user-supplied CTD/csv/nc. Trigger on "CTD",
  "T-S", "温盐断面", "θ-S", "gsw", "TEOS-10", "物理海洋图", "JPO figure", "Argo profile", "混合层",
  or cruise obs-contract. Before plotting, collect user intake, write obs-contract + figure-contract,
  then export. Not for ROMS/FVCOM model output, offshore wind screening, or GEBCO bathymetry
  (use oceanlab-seafloor via oceanlab-figure router). Family routing: OCEANLAB-FIGURE-FAMILY.md.
---

# OceanLab Physical Oceanography Skill

**Family:** [OceanLab Figure](../OCEANLAB-FIGURE-FAMILY.md) · **分支：物理海洋观测** · **★ 家族首发**  
**Router:** [`oceanlab-figure`](../oceanlab-figure/SKILL.md) — users install only the router; agent loads this branch when routing to physocean.

Guide for **observation-based physical ocean figures** that survive JPO/JGR review — TEOS-10
correct, QC traceable, depth axes downward, no silent data drops.

Default journal profile: **`jpo-ams`** (*Journal of Physical Oceanography* / AMS).  
See `references/journal-profiles/jpo-ams.md`.

**Sibling branch:** **`oceanlab-seafloor`** (海底地形地貌 · GEBCO / 测线 · 待发布) — use for bathymetry
and survey-track context maps only; composite Fig.1 可合并两 Skill 产出。

## First move: dual contract before plotting

**Do not write plotting code until both contracts exist.**

1. **Obs-contract** — data, instruments, depth/T/θ convention, QC policy, source files.  
   Template: `references/obs-contract.md`
2. **Figure-contract** — core conclusion, panel map, evidence hierarchy, export.  
   Template: `references/figure-contract.md`

Then run QA against `references/qa-contract.md`.

## User intake

| Step | Ask | Default if silent |
|------|-----|-------------------|
| 1 | Target journal / profile? | `jpo-ams` |
| 2 | Figure type + **one-sentence core claim**? | Infer → confirm |
| 3 | Local files or **open data**? | See data-sources tier |
| 4 | Format (cn / csv / nc)? | Column map via `references/data-formats/` |
| 5 | Depth: dbar or m, positive down? | Positive down |
| 6 | T vs θ; σ_θ or σ_0? | State in caption |
| 7 | QC: flag-only or flag-and-drop? | **flag-only** |
| 8 | Export SVG + PDF + contracts? | Yes |

### Open data quick path (Tier A — Argo)

Full flow: `references/data-sources/argo-erddap.md`  
Demo bbox: `references/data-sources/demo-regions.md`

| Step | Ask | Default |
|------|-----|---------|
| Region | West / East / South / North, date range | NW Pacific demo box |
| Instrument note | Argo float ≠ ship CTD | Must appear in caption |
| Output | `.nc` path for downstream plots | `data/argo_subset.nc` |

```
User bbox + dates (or local .nc)
        ↓
[no local file] scripts/download_argo_box.py  →  data/argo_subset.nc
        ↓
derived_gsw + plot_ctd_profile / plot_ts_diagram / plot_section  (Phase 1 rollout)
        ↓
SVG + PDF + output.md (obs + figure contract + Argo citation)
```

Tier B (WOD, GO-SHIP, PANGAEA): agent guides portal download; user returns local path.  
Tier C (ERA5): reanalysis only — **never label as in-situ** (`met-buoy-era5.md`).

## Figure type atlas (routing)

**Start here:** `references/chart-types.md` — **v3 · 12 families · 101 chart IDs** (DPO/GO-SHIP audited).

| Fam | Examples | Style doc | Scripts |
|-----|----------|-----------|---------|
| A | `ctd-profile`, `profile-oxygen` | `ctd-profile-style.md` | ✅ `plot_ctd_profile.py` |
| B | `ts-diagram`, `ts-spice` | `ts-diagram-style.md` | ✅ `plot_ts_diagram.py` |
| C | `section-*`, `hovmoller-*` | `section-style.md` | `plot_section.py` planned |
| D | `met-timeseries`, `sea-level-ts` | `met-timeseries-style.md` | Phase 2 |
| **E** | **`wind-rose`, `current-rose`, `wave-rose`** | **`rose-diagram-style.md`** | Phase 2 |
| F | `stick-plot-*`, `tidal-ellipse` | `vector-field-style.md` | Phase 2 |
| G | `spectrum-1d`, `wave-spectrum` | `spectra-style.md`, `wave-style.md` | Phase 2 |
| H | `mld-profile`, `n2-profile` | `stratification-style.md` | Phase 2 |
| I | `cruise-multipanel`, `goship-grid` | `cruise-composite-style.md` | Phase 2 |
| J | `qc-overlay`, `station-map-context` | `qc-style.md` | Phase 2 / figure skill |

**Archetypes:** include `directional-led` (rose), `vector-led`, `spectral-led`.  
**Gallery:** `demo-run/atlas-gallery/index.html`

## Non-negotiable rules

- **gsw / TEOS-10** for density — no hand-rolled EOS-80 unless user explicitly requests.
- **Depth axis increases downward** — `invert_yaxis()` on profile/section panels.
- **No `jet`** — use `viridis`, `cividis`, or sensible sequential/diverging maps.
- **Default QC: flag, do not silently drop** — document in caption or `qc_summary.md`.
- **Instrument honesty** — Argo float vs ship CTD vs ERA5 must match obs-contract.

Read `references/anti-patterns.md` before delivery.

## Scripts (Phase 1)

| Script | Purpose |
|--------|---------|
| `download_argo_box.py` | Tier A Argo subset → NetCDF |
| `load_obs.py` | Load Argo NetCDF profiles + QC |
| `derived_gsw.py` | SA, CT, σ₀ via gsw |
| `plot_ctd_profile.py` | CT/SA/σ₀ vs pressure |
| `plot_ts_diagram.py` | θ–S + σ₀ contours |
| `run_argo_demo.py` | Download + plot + output.md |
| `make_synthetic_argo.py` | Offline demo NetCDF |
| `plot_section.py` | Distance × depth field (planned) |
| `export_bundle.py` | SVG/PDF + output.md (planned) |

## Public data sources

Overview: `references/data-sources/index.md`

| Tier | Source | MVP |
|------|--------|-----|
| A | Argo (Ifremer ERDDAP) | `download_argo_box.py` |
| B | WOD, GO-SHIP/CCHDO, PANGAEA | Agent-guided |
| C | ERA5 | Caption: reanalysis |

## Style and export

See `references/design-theory.md` and `references/api.md`.

```python
import matplotlib.pyplot as plt
plt.style.use("styles/oceanlab-jpo.mplstyle")
```

Export: SVG (`svg.fonttype=none`) + PDF (`pdf.fonttype=42`). Panel labels: **a**, **b**, **c**.

## Journal profiles

| Profile | File |
|---------|------|
| JPO (default) | `references/journal-profiles/jpo-ams.md` |
| JGR-Oceans | `references/journal-profiles/jgr-oceans.md` |
| GRL | `references/journal-profiles/grl-aguf.md` |
| L&O | `references/journal-profiles/aslo-lo.md` |

## Related skills

| Skill | Use for |
|-------|---------|
| `oceanlab-seafloor` | GEBCO bathymetry, survey track maps |
| `offshore-wind-metocean-assessment` | ERA5/CMEMS engineering screening |
| `nature-figure` | General figure-contract patterns (adapted here) |

## Eval

Benchmark prompts in `evals/evals.json` (when added). Default demo region in `demo-regions.md`.
