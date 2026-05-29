# Atlas Gallery — Authoritative Data Sources (A–L)

One **primary open-data source** per family for `demo-run/atlas-gallery/`.  
Machine-readable copy: `demo-run/atlas-gallery/manifest.json`.

## Download & regenerate

```bash
.venv/bin/python scripts/download_atlas_data.py   # Argo (if missing), CCHDO P18, NDBC 46012
.venv/bin/python scripts/generate_atlas_samples.py
open demo-run/atlas-gallery/index.html
```

## Family → source mapping

| Fam | Chart ID | Tier | Provider | Local file | Notes |
|-----|----------|------|----------|------------|-------|
| **A** | `ctd-profile` | A | Argo GDAC · Ifremer ERDDAP | `demo-data/argo_nwpacific_subset.nc` | NW Pacific box 130–135°E, 25–30°N |
| **B** | `ts-diagram` | A | Argo GDAC | same | gsw θ–SA + σ₀ |
| **C** | `section-filled` | B | CCHDO / GO-SHIP P18 | `demo-data/goship_p18_33RO20161119_ctd.nc` | Ship CTD meridional θ section |
| **D** | `hovmoller-depth-time` | A | Argo GDAC (repeat float) | same Argo file | Platform 2903661; **not mooring** |
| **E** | `met-timeseries` | A/B | NOAA NDBC 46012 | `demo-data/ndbc_46012_2023.txt.gz` | In-situ WSPD + SLP |
| **F** | `wind-rose` | A/B | NOAA NDBC 46012 | same | WDIR **from** + WSPD bins |
| **G** | `stick-plot-time` | A/B | NOAA NDBC 46012 | same | Wind u,v sticks (not ADCP current) |
| **H** | `spectrum-1d` | A/B | NOAA NDBC 46012 | same | PSD of WSPD & WVHT |
| **I** | `mld-profile` | A | Argo + gsw | Argo file | MLD Δσ₀=0.03; `gsw.Nsquared` |
| **J** | `section-oxygen` | B | CCHDO P18 CTD O₂ | CCHDO file | µmol kg⁻¹ |
| **K** | `cruise-multipanel` | B | CCHDO P18 | CCHDO file | Track + section + T–S |
| **L** | `qc-overlay` | A | Argo QC flags | Argo file | Real-time QC summary |

## Citations (copy to output.md)

**Argo:** Argo (2024). https://doi.org/10.17882/42182  
**GO-SHIP / CCHDO:** Cruise expocode 33RO20161119 (P18) — https://cchdo.ucsd.edu/cruise/33RO20161119  
**NDBC:** NOAA National Data Buoy Center station 46012 — https://www.ndbc.noaa.gov/

## Known limitations (must stay in caption)

| Family | Limitation |
|--------|------------|
| C, J, K | P18 is **E Pacific meridional** — not same region as Argo demo box |
| D | Argo float repeats ≠ mooring Hovmöller |
| G | NDBC wind sticks ≠ ADCP current (Phase 2: `adcp-mooring.md`) |
| E–H | NDBC 46012 is **Monterey Bay**; `46012h2023` may be partial-year |

## Phase 2 upgrades (when network/scripts allow)

| Family | Better source |
|--------|---------------|
| D | PMEL TAO / mooring ERDDAP (`taoDaily`) |
| G | Ship ADCP or mooring ADCP (NCEI) |
| H | NDBC spectral wave directory (`swden`) |

See also: `index.md`, `argo-erddap.md`, `goship-pangaea.md`, `met-buoy-era5.md`.
