# Obs-Contract — Physical Ocean Observations

Write this **before** loading data or plotting. Every field should be defensible in methods or caption.

## Required template

```text
Core scientific claim:
Observation type:             CTD | TS | section | met | ADCP | cruise-composite
Cruise or experiment ID:
Region & dates:
Instruments & calibration:    (CTD model, cal date, sensor heights)
Depth convention:             positive down (m or dbar) — MUST state
Temperature:                  in situ T | potential θ — MUST state
Salinity standard:            PSS-78 / gsw SA
Density:                      TEOS-10 (gsw) — sigma0 | sigma_theta
QC policy:                    flag-only | flag-and-drop (default: flag-only)
Mixed-layer criterion:        Δσ_θ = 0.03 kg/m³ or user-defined
Source files:
Open data tier:               A Argo | B WOD/GO-SHIP | C ERA5 | local
Dataset citation block:       (from data-sources/index.md)
Reviewer risk:
```

## Open-data honesty

| Source | Must state in contract + caption |
|--------|----------------------------------|
| Argo | Profiling **float**, not ship CTD |
| WOD / GO-SHIP | Ship cruise ID, dataset code |
| NDBC | Buoy ID, UTC |
| ERA5 | **Reanalysis — not in-situ** |

## QC defaults

- Prefer **flag-only** unless user requests drop.
- If dropping flagged points, log counts in `qc_summary.md`.
- Argo: document QC flag filter (e.g. QC=1 only).

## Depth and temperature

- Profiles and sections: **depth increases downward** on the plot.
- Never mix in situ T and θ on the same axis without labeling.
- σ_θ requires reference pressure — state 0 dbar or surface.
