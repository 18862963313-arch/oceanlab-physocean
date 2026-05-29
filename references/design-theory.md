# Design Theory — Physical Oceanography Figures

Why phys-ocean figures look the way they do in JPO/JGR/L&O — and how to avoid reviewer traps.
Complements `anti-patterns.md` (what not to do) with **positive design rules**.

---

## 1. Scientific logic first

Every figure defends **one core conclusion**. Panels are evidence, not decoration.

| Level | Question | Typical encoding |
|-------|----------|------------------|
| Context | Where / when? | Station map, cruise track (`oceanlab-seafloor`) |
| Hero | What structure? | Section, θ–S, or representative profile |
| Validation | Is it robust? | Second variable, QC overlay, alternate cast |
| Forcing | Why now? | Met time series (Phase 2) |

If two panels show the **same variable in the same space**, merge or replace one (see `common-patterns.md`).

---

## 2. Depth convention (non-negotiable)

Physical oceanography uses **depth or pressure increasing downward** on profile and section panels.

```python
ax.invert_yaxis()  # after plotting vs depth/pressure
ax.set_ylabel("Pressure (dbar)")  # or "Depth (m)"
```

| Axis label | When |
|------------|------|
| Pressure (dbar) | Argo, most CTD |
| Depth (m) | Ship CTD when true depth used |
| Distance (km) or ° along section | Section x-axis |

**Never** plot temperature vs depth with depth increasing upward without explicit reason (e.g. legacy figure reproduction — then state in caption).

---

## 3. Temperature and salinity semantics

| Symbol | Meaning | gsw function |
|--------|---------|--------------|
| In situ T | Sensor temperature | input to `gsw.CT_from_t` |
| θ (theta) | Potential temperature | `gsw.CT_from_t` → Conservative Temperature CT in TEOS-10 |
| S (PSU) | Practical Salinity | → `gsw.SA_from_SP` |
| σ₀ | Sigma0 | `gsw.sigma0(SA, CT)` |
| σ_θ | Sigma theta | `gsw.sigma0` or potential density ref — **state reference pressure** |

**Caption must state:** in situ T vs θ; σ₀ vs σ_θ; reference pressure if not surface.

Do not mix T and θ on the same θ–S diagram without labeling.

---

## 4. Colormap policy

| Variable class | Recommended | Avoid |
|----------------|-------------|-------|
| Temperature sections | `viridis`, `cividis`, `RdYlBu_r` (diverging if anomaly) | `jet`, rainbow |
| Salinity sections | `viridis`, `PuOr` (anomaly) | `jet` |
| Passive tracer / O₂ | Sequential, colorblind-safe | Auto-scale with one outlier |
| T–S density contours | **Lines only** (black/grey), not filled rainbow | Filled σ on θ–S |

Section colorbar: include units; use symmetric limits for **anomalies**; clip outliers at percentiles when needed.

---

## 5. Typography & export (JPO/AMS aligned)

Mandatory rcParams for editable vector text:

```python
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "svg.fonttype": "none",
    "pdf.fonttype": 42,
    "font.size": 8,           # 7–9 pt for single-column JPO
    "axes.spines.right": False,
    "axes.spines.top": False,
    "legend.frameon": False,
})
```

| Output | Priority |
|--------|----------|
| SVG | Primary — editable text |
| PDF | Journal submission |
| PNG 300 dpi | Preview / slides only |

Load bundled style: `styles/oceanlab-jpo.mplstyle`.

---

## 6. Panel labels

Lowercase bold **a**, **b**, **c** at top-left of each axes (`transAxes`):

```python
ax.text(-0.08, 1.04, "a", transform=ax.transAxes,
        fontsize=9, fontweight="bold", va="top", ha="right")
```

Match label size to final print width (3.3 in single column → ~8–9 pt labels).

---

## 7. Section interpolation ethics

Ship sections often use `scipy.interpolate` or `matplotlib.tricontourf` on (distance, depth) grids.

Document in figure-contract / caption:

- Interpolation method (linear, cubic — prefer linear for publication)
- Vertical resolution / number of levels
- Masking of bottom (avoid filling below deepest cast)
- **Argo float sections:** irregular spacing — state "composite, not synoptic survey"

Over-smoothing creates false fronts → major reviewer risk.

---

## 8. Instrument honesty

| Data | Caption language |
|------|------------------|
| Argo float | "Argo profiling float" |
| Ship CTD | "Shipboard CTD", cruise ID |
| Bottle | "Discrete bottle samples" |
| NDBC buoy | Buoy ID, sensor height |
| ERA5 | "**ERA5 reanalysis**; not in-situ" |

---

## 9. Statistics & n

State in caption or figure-contract:

- Number of casts / floats / stations
- Time span of composite
- QC flags applied
- Mixed-layer criterion if MLD shown: e.g. Δσ_θ = 0.03 kg m⁻³

---

## 10. Color palette (semantic)

Use `api.md` `PALETTE` — one **water** sequential family for fields, distinct hues for **multiple casts** on T–S (≤12 profiles; use colorbar or direct labels if fewer).

Reserve red/orange for **QC bad flags** or signed anomalies, not arbitrary series color.

---

## Related

- `chart-types.md` — full type index
- `journal-profiles/jpo-ams.md` — default sizes
- `qa-contract.md` — pre-submission checklist
