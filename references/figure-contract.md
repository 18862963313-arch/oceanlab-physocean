# Figure Contract — Physocean

Aligns with `oceanlab-seafloor` / nature-figure logic, extended for observation figures.
Write **after** obs-contract; both must be consistent.

## Required template

```text
Core conclusion:              (one sentence; must match obs claim)
Figure archetype:             profile-led | ts-led | section-led | timeseries-led
                              | cruise-composite | quantitative-grid | validation-overlay
Chart ID(s):                  (from chart-types.md, e.g. section-temperature + ts-diagram)
Target journal/profile:       jpo-ams (default) | jgr-oceans | grl-aguf | aslo-lo
Final size & column:          single ~3.3 in | double ~7 in
Panel map:
  a:
  b:
  c:
Evidence hierarchy:
  hero:
  validation:
  context:
Statistics / n:               casts, bins, smoothing, interpolation note
Export:                       SVG + PDF (+ TIFF 300 dpi if required)
Caption draft:
Source-data note:
Reviewer risk:
```

## Evidence order (cruise composite default)

1. Context — station map or region (often `oceanlab-seafloor`)
2. Hero — section or core T-S
3. Profiles — representative CTD casts (optional)
4. Validation — second variable, MLD, or QC overlay
5. Forcing — met time series (Phase 2)

## Physocean-specific checks

- Does caption distinguish **Argo float** vs **ship CTD**?
- Is section interpolation noted (especially irregular float spacing)?
- Are σ contours from **gsw**, not legacy formulas?
- Depth axes comparable across panels when compared?

See `qa-contract.md` before export.
