# Common Patterns — Physocean Multi-Panel Layouts

Reusable layout and anti-redundancy patterns for cruise and process figures.
Adapted from nature-figure multi-panel logic for **observation physics**.

---

## Anti-redundancy checklist

Before adding a panel, ask: *If I remove this panel, can the reader still infer the same conclusion from the others?*

| Trap | Bad example | Fix |
|------|-------------|-----|
| Same field twice | θ section + θ profile at one station only | Keep section OR profile, not both unless different stations |
| T-S + S section only | Redundant if S section mirrors T-S water mass | Add validation: O₂ section or MLD |
| Absolute + absolute | Stacked T-S curves + table of same T,S | Replace table with σ contour or MLD |
| Map without casts | GEBCO only, no station dots | Add cast locations or track |

---

## Pattern 1 — Cruise Figure 1 (JPO default)

**Archetype:** `cruise-composite`  
**Evidence:** context → hero section → validation T-S

```
┌─────────────┬─────────────┐
│             │  b section  │
│  a map      │   (hero)    │
│  (context)  ├─────────────┤
│             │  c θ–S      │
└─────────────┴─────────────┘
```

```python
from matplotlib import gridspec

fig = plt.figure(figsize=(7.0, 4.5))
gs = gridspec.GridSpec(2, 2, width_ratios=[1.0, 1.2], height_ratios=[1, 1])
ax_map = fig.add_subplot(gs[:, 0], projection=ccrs.PlateCarree())  # oceanlab-seafloor
ax_sec = fig.add_subplot(gs[0, 1])
ax_ts  = fig.add_subplot(gs[1, 1])
```

Map panel: call `oceanlab-seafloor` helpers or user-provided basemap.  
Section: `section-style.md`. T-S: `ts-diagram-style.md`.

---

## Pattern 2 — T-S led (water-mass paper)

**Archetype:** `ts-led`

```
┌──────────────────────────┐
│  a θ–S (hero, large)     │
├────────────┬─────────────┤
│ b profile  │ c profile   │
│  cast A    │  cast B     │
└────────────┴─────────────┘
```

Hero θ–S spans full width; profiles are **end-member** casts only (2–4), not all stations.

---

## Pattern 3 — Section-led (GO-SHIP style)

**Archetype:** `section-led`

```
┌────────────┬────────────┐
│ a θ sect   │ b S sect   │
├────────────┴────────────┤
│ c σ_θ sect (hero)       │
└─────────────────────────┘
```

Align colorbars for θ and S if same cruise; σ section often uses narrower diverging limits.

---

## Pattern 4 — GRL compact (≤3 panels)

**Archetype:** `grl-compact`  
**Profile:** `grl-aguf.md` — max information, min panels

```
┌────────────┬────────────┐
│ a section  │ b θ–S      │
│  (hero)    │ (validation│
└────────────┴────────────┘
```

Optional inset map (small) inside panel a — do not add fourth full panel without justification.

---

## Pattern 5 — QC validation overlay

**Archetype:** `validation-overlay`

Same profile twice:  
- Panel a: all points, bad QC flagged red  
- Panel b: QC=1 only  

Or single panel with `scatter` for bad flags. Caption states flag policy.

---

## Pattern 6 — Shared colorbar

When two section panels share variable and range:

```python
from matplotlib import gridspec
gs = gridspec.GridSpec(1, 3, width_ratios=[1, 1, 0.05])
ax1 = fig.add_subplot(gs[0, 0])
ax2 = fig.add_subplot(gs[0, 1])
cax = fig.add_subplot(gs[0, 2])
# one colorbar on cax after both pcolormesh share norm
```

---

## Pattern 7 — Met + ocean (Phase 2)

**Only when temporal overlap exists**

```
┌──────────────────────────┐
│ a wind / SLP (met)       │
├──────────────────────────┤
│ b SST or surface θ       │
└──────────────────────────┘
```

Share x-axis (time UTC). Mark gaps — no interpolation across instrument outages.

---

## Legend placement

- θ–S with ≤6 casts: direct labels at surface point preferred over legend
- >6 casts: thin legend outside axes, `frameon=False`
- Sections: colorbar right, label with units

---

## Related

- `figure-contract.md` — define panel map before GridSpec
- `cruise-composite-style.md` — caption and evidence order
- `chart-types.md` — chart ID routing
