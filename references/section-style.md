# Section Style — Hydrographic Sections

Standards for **distance (or latitude) × depth** fields: temperature, salinity, density, oxygen.

**Chart IDs:** `section-temperature`, `section-salinity`, `section-density`, `section-oxygen`, `section-multi`, `hovmoller-*`  
**Script:** `plot_section.py` (planned)  
**Default journal:** `jpo-ams`, `jgr-oceans`

---

## When to use

- **Hero panel** for fronts, thermocline tilt, water-mass boundaries along a transect
- GO-SHIP / repeat hydrography papers
- Process studies with repeated occupations

**Not ideal for:** scattered Argo floats without along-track geometry (see caption warning).

---

## Axes

| Axis | Convention |
|------|------------|
| X | Distance along transect (km), or latitude/longitude with direction noted |
| Y | Depth (m) or pressure (dbar), **positive down** |
| Color | Field value with colorbar + **units** |

```python
pcm = ax.pcolormesh(dist_km, depth, field, shading="auto", cmap="viridis")
ax.invert_yaxis()
cbar = fig.colorbar(pcm, ax=ax, pad=0.02)
cbar.set_label("Conservative temperature (°C)")
```

Contour lines optional for θ/S on dense grids — use thin black at 0.5–1 pt.

---

## Along-track distance

For ship CTD stations ordered along cruise track:

1. Sort casts by along-track coordinate
2. Compute cumulative distance (great-circle or survey line)
3. Interpolate vertically per cast, then horizontally onto regular grid

Document in figure-contract:

- Interpolation: **linear** preferred for publication
- Horizontal resolution (km)
- Vertical levels (m)
- Bottom mask: no fill below deepest observation at each horizontal node

---

## Colormaps

| Variable | cmap | Limits |
|----------|------|--------|
| θ, T | `viridis`, `cividis` | Data-driven; clip 1–99 percentile if outliers |
| S | `viridis` | Same |
| σ_θ, σ₀ | `viridis` or `RdBu_r` for anomaly | Anomaly → symmetric about 0 |
| O₂ | `viridis` | Watch hypoxia threshold if ecologically relevant |

**Forbidden:** `jet`, `rainbow`.

---

## Multi-section stacks (GO-SHIP)

Vertical stack of 2–3 panels (θ, S, σ) sharing x and y:

```python
fig, axes = plt.subplots(3, 1, figsize=(3.3, 6.5), sharex=True, sharey=True)
```

Align colorbars or use separate if units differ. Panel labels **a**, **b**, **c**.

---

## Hovmöller variants

| ID | X axis | Use |
|----|--------|-----|
| `hovmoller-depth-time` | Time (UTC) | Mooring |
| `hovmoller-distance-time` | Time or occupation # | Repeat sections |

Same depth-down rule; time increases left-to-right.

---

## Argo composite sections (caution)

If ordering floats by longitude/latitude to pseudo-section:

Caption **must** include:

> "Composite from irregularly spaced Argo profiles; not a synoptic hydrographic section."

Prefer ship CTD (WOD/CCHDO) or `synthetic_cruise` for section demos.

---

## Figure sizes

| Layout | figsize |
|--------|---------|
| Single section | (3.3, 3.8) |
| Triple stack | (3.3, 6.5) |
| Double-column wide | (7.0, 3.8) |

---

## Caption checklist

- [ ] Cruise / line name or region
- [ ] N stations, date range
- [ ] Interpolation one-liner
- [ ] Variable units on colorbar
- [ ] Ship vs float composite

---

## Related

- `ts-diagram-style.md` — validation water-mass panel
- `velocity-section-style.md` — u, v sections
- `common-patterns.md` — section-led layouts
