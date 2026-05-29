# Station Map Style — `station-map-context`

Spatial **context panels** for cruise figures — **implemented in `oceanlab-seafloor`**, not duplicated here.

**Chart ID:** `station-map-context`  
**Skill:** `oceanlab-seafloor` (GEBCO, cartopy, survey tracks)

---

## When to use

Panel **a** in cruise composite: show cast locations, cruise track, study region.

Physocean **does not** bundle bathymetry plotting — call oceanlab-seafloor workflow:

1. User intake: region bbox, GEBCO or local bathy
2. Overlay CTD cast markers (lat/lon from obs-contract)
3. Optional: section line connecting stations in order

---

## Overlay conventions

| Element | Style |
|---------|-------|
| Cast marker | Filled circle, `PALETTE["series_red"]`, size 20–40 pt |
| Track line | Solid grey between stations in section order |
| Section line | Bold dashed along transect |
| Label | Station ID at first/last cast only if ≤10 stations |

Pass cast coordinates from `load_obs.py` or user CSV.

---

## Coupling example (conceptual)

```python
# Panel a: oceanlab-seafloor — bathymetry + coast
# Panel b–d: oceanlab-physocean — section, T-S, profile
```

Document in figure-contract which skill owns each panel.

---

## Caption

- Cruise name / leg
- Map projection (if non-obvious)
- GEBCO version if bathymetry shown (figure skill citation)

---

## Related

- `oceanlab-seafloor` — `survey-map`, `bathymetry` chart types
- `cruise-composite-style.md` — panel order
- `chart-types.md` — routing
