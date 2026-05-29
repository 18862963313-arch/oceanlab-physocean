# CTD Profile Style — `ctd-profile`

Publication standards for **vertical hydrographic profiles** (T, S, σ, O₂, etc. vs depth/pressure).

**Chart IDs:** `ctd-profile`, `ctd-multi-property`, `ctd-stack`, `profile-anomaly`  
**Script:** `plot_ctd_profile.py` ✅  
**Default journal:** `jpo-ams`

---

## When to use

- Single cast structure (thermocline, halocline, near-bottom layer)
- Validation panel in cruise composite
- QC demonstration overlay

**Hero panel when:** core claim is vertical structure at one (or few) locations.

---

## Axis conventions

| Axis | Rule |
|------|------|
| Y | Pressure (dbar) or depth (m), **positive down** → `invert_yaxis()` |
| X | Property with SI units; label fully |

Typical multi-panel layout (shared y):

| Panel | X label | Color |
|-------|---------|-------|
| 1 | Conservative Temperature (°C) or in situ T | `#1A6B8A` |
| 2 | Absolute Salinity (g kg⁻¹) or PSU | `#16A085` |
| 3 | σ₀ (kg m⁻³) | `#C0392B` |
| 4 | O₂ (µmol kg⁻¹) | optional Phase 2 |

Use `sharey=True` across panels; hide y labels on inner panels except leftmost.

---

## TEOS-10

```python
import gsw
SA = gsw.SA_from_SP(psal, pres, lon, lat)
CT = gsw.CT_from_t(SA, temp, pres)
sigma0 = gsw.sigma0(SA, CT)
```

Caption: state whether temperature axis is **in situ T** or **Conservative Temperature**.

---

## QC overlay (optional)

| Mode | Plot |
|------|------|
| flag-only | Grey X on bad QC points |
| flag-and-drop | Document N removed; do not plot bad points |

Default obs-contract: flag-only. Current demo script filters QC=1 — note in caption.

---

## Figure sizes

| Layout | figsize |
|--------|---------|
| Triple property (T, S, σ) | (3.3, 4.2) — `jpo_triple` |
| Single property | (2.4, 3.5) |

---

## Caption checklist

- [ ] Instrument: ship CTD vs Argo profiling float
- [ ] Platform/cast ID or float WMO + cycle
- [ ] Depth axis units (dbar vs m)
- [ ] TEOS-10 for σ
- [ ] QC policy one line

---

## Anti-patterns

- Depth axis upward
- σ from non-gsw formula
- Three panels with different depth ranges without reason
- jet colormap (N/A for line profiles, but avoid for property scatter on profile)

---

## Related

- `ts-diagram-style.md` — water-mass context
- `mld-style.md` — mixed-layer marker on σ panel
- `qc-style.md` — flag semantics
