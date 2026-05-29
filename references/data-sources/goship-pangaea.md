# GO-SHIP & PANGAEA — Repeat Hydrography (Tier B)

**Use for:** high-quality **ship-based** sections (JPO/GRL classic figures), teaching water-mass analysis.

## GO-SHIP

| Resource | URL |
|----------|-----|
| GO-SHIP | https://goship.org/ |
| CCHDO (CLIVAR data) | https://cchdo.ucsd.edu/ |

CCHDO provides discrete CTD/bottle data by cruise — **NetCDF/CSV** downloads per expedition.

**Workflow:**

1. User selects cruise (e.g. line I05, P02) on CCHDO  
2. Download CTD NetCDF or bottle CSV  
3. Local path → physocean plotting pipeline  
4. obs-contract: cruise ID, leg, stations, GO-SHIP line name  

**Ideal for:** meridional sections, θ-S with multiple water masses, JPO-style figures.

## PANGAEA

| Resource | URL |
|----------|-----|
| PANGAEA | https://www.pangaea.de/ |

Earth & environmental data archive — many cruise datasets with DOI.

**Workflow:** search cruise → download tab-delimited → column mapping via `csv-columns.md`.

## Why Tier B only

- No single unified API like GEBCO subset  
- Cruise-specific formats  
- Agent guides download; user confirms license (usually open for research)

## Citation

Use dataset DOI from CCHDO or PANGAEA record in `output.md`.

## vs Argo

| | GO-SHIP / CCHDO | Argo |
|--|-----------------|------|
| Platform | Ship CTD | Profiling float |
| Section geometry | Along line | Irregular |
| JPO figure match | ★★★★★ | ★★★ (needs care) |
| Automation | Manual | ERDDAP Tier A |
