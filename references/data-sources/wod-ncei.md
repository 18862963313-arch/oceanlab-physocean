# World Ocean Database (WOD) — Ship CTD & Bottle (Tier B)

**Use for:** publication figures that require **ship-based CTD** or historical hydrography — not Argo floats.

## Portal

| Resource | URL |
|----------|-----|
| WOD product page | https://www.ncei.noaa.gov/products/world-ocean-database |
| **WODselect** (subset) | https://www.ncei.noaa.gov/access/world-ocean-database-select/ |

## Dataset types relevant to physocean

| WOD code | Content |
|----------|---------|
| **CTD** | High-resolution CTD |
| **OSD** | Bottle + low-res CTD |
| **PFL** | Profiling floats (overlaps Argo) |
| **MRB** | Moored buoys (TAO/PIRATA) |

For JPO-style **cruise section**, prefer **CTD** or **OSD** with cruise accession filter.

## User intake

| Field | Required |
|-------|----------|
| Geographic box | lat/lon |
| Date range | year/month |
| Dataset | CTD (default) |
| Output format | **NetCDF** (CF ragged array) or CSV |
| Cruise / accession | Optional NODC accession # |

WODselect is **async**: user receives email with download link — agent cannot assume instant file.

## Agent workflow (no bundled script in MVP)

1. Build WODselect criteria with user  
2. User submits WODselect → downloads NetCDF/CSV  
3. User provides local path → `load_obs.py` ingests  
4. Document accession, QC flags, and WOD dataset code in obs-contract  

## Variable mapping (typical)

| WOD | physocean |
|-----|-----------|
| Depth (m) or pressure | depth axis (confirm units) |
| Temperature | °C |
| Salinity | PSU |

Read WOD NetCDF ragged-array layout — use NCEI sample readers or xarray with `odc`/`wod` community tools if needed.

## Citation

> Boyer, T.P. et al. World Ocean Database 2023. NOAA National Centers for Environmental Information. https://www.ncei.noaa.gov/products/world-ocean-database

## Limitations

- No stable REST API like GEBCO subset — **not Tier A** for MVP automation  
- QC flag handling differs from Argo  
- Section plots need cruise ID grouping — ask user for cruise metadata
