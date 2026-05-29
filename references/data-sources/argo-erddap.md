# Argo — Primary Open CTD Profile Source (Tier A)

**Use for:** `ctd-profile`, `ts-diagram`, `section` (multi-float), MVP demos, skill evals.

Argo floats provide temperature, salinity, and pressure — ideal for TEOS-10 (`gsw`) workflows. **Not ship CTD** — state "Argo profiling float" in caption.

## Official endpoints

| Service | URL | Notes |
|---------|-----|-------|
| Ifremer ERDDAP | https://erddap.ifremer.fr/erddap/tabledap/ArgoFloats.html | **Default** for subsetting |
| Argo data management | https://www.argodatamgt.org/DataAccess.html | GDAC, ADS web UI |
| GDAC HTTPS | https://data-argo.ifremer.fr/ | Full profile files |
| argopy docs | https://argopy.readthedocs.io/ | Python client |

## User intake (download path)

| Field | Example |
|-------|---------|
| West / East / South / North | `130, 135, 25, 30` |
| Time start / end | `2020-01-01`, `2023-12-31` |
| Depth range (optional) | `0, 1000` dbar |
| Variables | `pres`, `temp`, `psal` (Ifremer ERDDAP lowercase) |

## Programmatic access (planned script)

**Script:** `scripts/download_argo_box.py` (Phase 1 MVP)

**Preferred stack:** `argopy` → xarray → NetCDF

```python
from argopy import DataFetcher

f = DataFetcher(src="erddap", ds="phy")
ds = f.region([130, 135, 25, 30, 0, 1000, "2020-01-01", "2023-12-31"]).to_xarray()
ds.to_netcdf("data/argo_nwpacific_subset.nc")
```

**Fallback — ERDDAP tabledap URL** (no argopy):

```
https://erddap.ifremer.fr/erddap/tabledap/ArgoFloats.nc?
  latitude,longitude,time,platform_number,cycle_number,pres,temp,psal
  &latitude>=25&latitude<=30&longitude>=130&longitude<=135
  &time>=2020-01-01T00:00:00Z&time<=2023-12-31T23:59:59Z
```

(URL-encode; verify variable names on ERDDAP form before batch use.)

## Mapping to obs-contract

| Argo field | physocean convention |
|------------|---------------------|
| `PRES` (dbar) | depth axis (≈ m for practical plots) |
| `TEMP` (°C) | in situ T unless user requests θ |
| `PSAL` | Practical Salinity → `gsw` SA |
| QC flags | Prefer `TEMP_QC`, `PSAL_QC` == 1; document filter |

## QC notes

- Apply Argo QC flags when present; default keep QC=1 only for publication demos
- Do not treat float profiles as synoptic **survey section** without along-track distance logic
- For **true cruise section**, use WOD ship CTD or user files (`wod-ncei.md`)

## Citation

> Argo (2024). Argo float data and metadata from Global Data Assembly Centre (Argo GDAC). SEANOE. https://doi.org/10.17882/42182

Add retrieval date and bbox in `output.md`.

## Limitations

- Float spacing is irregular — section plots need interpolation + reviewer-risk note
- BGC-Argo requires separate dataset (`bgc` in argopy)
- ERDDAP timeout → retry or user supplies `.nc`
