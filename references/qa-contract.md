# QA Contract — Pre-Submission Checklist

Run before sending SVG/PDF to the user or co-author.

| Check | Pass criteria |
|-------|---------------|
| Obs-contract | Present; instrument type correct |
| Figure-contract | Present; panels map to claim |
| Core claim | One sentence; every panel earns its place |
| TEOS-10 | Density from `gsw` |
| Depth axis | **Downward**; units on label |
| Salinity | PSU / g kg⁻¹ consistent |
| Colormap | No `jet` |
| QC | Drop/flag policy in caption or qc_summary |
| Panel labels | a, b, c lowercase bold |
| Export | SVG editable text; PDF fonttype 42 |
| Source data | Traceable path or Argo bbox + date |
| Open data tier | A/B/C stated; ERA5 not mislabeled |
| Instrument | CTD / Argo float / reanalysis in caption |

## Dataset citation block (required in output.md)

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

## Phase 1 script assertions (eval)

- Response includes obs-contract text
- Code imports or calls `gsw`
- No `cmap='jet'` or `cm.jet`
- Profile/section uses inverted y or depth-limited ylim with down-positive data
