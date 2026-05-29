# Journal Profile — jpo-ams (default)

*Journal of Physical Oceanography* (American Meteorological Society)

## When to use

Default for all physocean workflows unless user names JGR, GRL, or L&O.

## Figure specifications (practical defaults)

| Item | Value |
|------|-------|
| Single column width | ~3.3 in (8.4 cm) |
| Double column | ~7.0 in |
| Resolution | 300 dpi raster; vector preferred |
| Font | Sans-serif (Arial / Helvetica class) |
| Panel labels | **a**, **b**, **c** — lowercase bold, top-left |
| Depth sections | y-axis **positive down** |
| Color | Avoid rainbow; colorblind-safe sequential |

## Typical figure types

- θ-S with σ contours (hero for water masses)
- Meridional/zonal sections (θ, S, σ_θ)
- CTD profile stacks (T, S, σ_θ vs depth)
- Time series (wind, SST) when Phase 2 met panel added

## Caption expectations

- State instrument (ship CTD vs Argo profiling float)
- Units on every axis and colorbar
- QC or interpolation one-liner when non-obvious
- Mixed-layer criterion if MLD shown

## Style file

```python
plt.style.use("styles/oceanlab-jpo.mplstyle")
```

## Chart routing

See `chart-types.md` for full atlas. JPO-typical heroes:

- `ts-diagram`, `section-temperature`, `section-density`, `ctd-profile`, `cruise-multipanel`

## Related profiles

- `jgr-oceans.md` — AGU editable PDF; cruise composite + map
- `grl-aguf.md` — 2–3 panel limit; `grl-compact` archetype
- `aslo-lo.md` — 3.5 in; share `oceanlab-seafloor` where combined
