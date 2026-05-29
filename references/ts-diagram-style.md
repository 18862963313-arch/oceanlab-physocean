# T-S Diagram Style — `ts-diagram`

Standards for **θ–S** (or T–S) diagrams with **TEOS-10 density contours**.

**Chart IDs:** `ts-diagram`, `ts-diagram-t-s`, `ts-spice`, `ts-density-only`  
**Script:** `plot_ts_diagram.py` ✅  
**Default journal:** `jpo-ams`

---

## When to use

- Water-mass identification (mode water, SACW, AAIW, etc.)
- Front mixing lines between end-member casts
- Hero panel when claim is **water-mass type or mixing**, not along-track structure

---

## Axes

| Axis | Standard | Notes |
|------|----------|-------|
| X | Absolute Salinity (g kg⁻¹) or Practical Salinity (PSU) | Prefer SA for TEOS-10 papers |
| Y | Conservative Temperature θ (°C) | Prefer over in situ T for JPO |

Legacy WOD plots may use T–S — state in caption if reproducing historical comparison.

---

## Density contours

```python
from derived_gsw import sigma0_grid
# SA_grid, CT_grid, sigma0 = sigma0_grid(sa_lim, ct_lim, n=80)
ax.contour(SA_grid, CT_grid, sigma0, levels=levels,
           colors="#4D4D4D", linewidths=0.6, zorder=1)
```

| Contour set | Typical levels (kg m⁻³) |
|-------------|---------------------------|
| σ₀ | 24, 25, 26, 27, 28 (region-dependent) |
| σ_θ | State ref pressure (e.g. 0 dbar vs 1000 dbar) |

Label **one or two** contours sparingly; avoid cluttering entire diagram.

**Never** fill σ with rainbow on θ–S — lines only.

---

## Multiple casts

| N casts | Style |
|---------|-------|
| 1–6 | Distinct colors from `DEFAULT_SERIES_COLORS`, linewidth 1.2 |
| 7–15 | Same + thin alpha 0.85 |
| >15 | Consider density-colored dots by depth or subset stations |

Mark surface / deepest point only if pedagogical — not every cast.

---

## Water-mass annotations

Use sparingly: small italic text near mode water core (e.g. "STMW").  
Require obs-contract justification — do not label without hydrographic support.

---

## Figure size

| Type | figsize |
|------|---------|
| Single θ–S | (3.3, 2.8) — `jpo_single` |
| θ–S in composite | Match sibling panels |

---

## Instrument note (mandatory)

| Source | Caption phrase |
|--------|----------------|
| Argo | "Argo profiling floats" |
| Ship CTD | "Shipboard CTD casts, cruise …" |
| Mixed | Forbidden without explicit separation |

---

## Caption checklist

- [ ] θ vs T stated
- [ ] σ₀ or σ_θ + gsw
- [ ] N profiles / dates / region
- [ ] Argo vs ship

---

## Related

- `section-style.md` — when along-track structure is hero
- `design-theory.md` — TEOS-10 semantics
- `anti-patterns.md` — θ/T mix, jet on σ
