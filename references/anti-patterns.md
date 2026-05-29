# Anti-Patterns — Physocean

Fix before delivery. Reviewers spot these immediately.

## Thermodynamics

| Anti-pattern | Fix |
|--------------|-----|
| Hand-written EOS-80 density | **`gsw`** TEOS-10 |
| θ-S plot without stating reference pressure | σ_θ at 0 dbar or document |
| Mixing T and θ on same profile axis | Pick one; label |

## Axes and units

| Anti-pattern | Fix |
|--------------|-----|
| Depth **increasing upward** | `invert_yaxis()` |
| Salinity as "ppt" mixed with PSU | PSS-78 / g kg⁻¹ consistently |
| Unlabeled dbar vs m | State in axis label |

## Colormap

| Anti-pattern | Fix |
|--------------|-----|
| **`jet` / rainbow** sections | `viridis`, `cividis`, or balanced diverging |
| Over-smoothed section hiding noise | Document grid + interpolation |

## QC and data ethics

| Anti-pattern | Fix |
|--------------|-----|
| Silent drop of bad points | Flag-only default; log drops |
| Argo floats plotted as synoptic cruise section without note | Interpolation + reviewer-risk in contract |
| ERA5 labeled as buoy observation | Tier C labeling mandatory |

## Source data

| Anti-pattern | Fix |
|--------------|-----|
| No dataset citation in output | Use `data-sources/index.md` block |
| Synthetic demo passed as publication data | Label synthetic explicitly |
