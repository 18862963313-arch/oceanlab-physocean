# Velocity & ADCP Section Style — Phase 2

Standards for **current profiles and velocity sections** (ship ADCP, mooring).

**Chart IDs:** `section-velocity`, `velocity-profile`, `stick-plot`  
**Script:** Phase 2  
**Default journal:** `jpo-ams`, `jgr-oceans`

---

## When to use

- Along-track ADCP section (u, v, speed)
- Vertical shear in boundary current
- Validation of geostrophic velocity vs ADCP (advanced)

---

## Axes

| Plot type | X | Y |
|-----------|---|---|
| Velocity section | Distance (km) | Depth (m), down |
| Profile | u, v (m s⁻¹) | Depth (m), down |

Use diverging colormap for **anomaly** or **across-track** component; sequential for speed.

---

## Conventions

- Arrow / stick direction: meteorological or oceanographic — **state in caption**
- Blank below instrument depth or side-lobe range
- Ship speed contamination — document processing (if applicable)

---

## Caption

- ADCP type, frequency, depth range
- Cruise / mooring ID
- Earth rotation / tidal filter if applied

---

## Related

- `section-style.md` — same grid layout
- `spectra-style.md` — frequency domain
- `data-sources/adcp-mooring.md`
