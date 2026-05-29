# Vector Field Style — Sticks, Quiver, Tidal Ellipses

**Chart IDs:** `stick-plot-time`, `stick-plot-depth`, `vector-map-surface`, `vector-section`, `velocity-profile`, `tidal-ellipse`, `progressive-vector`  
**Family:** F · Vectors & ADCP

BAMS guidance: subsample vectors; provide **reference arrow**; avoid saturated quiver grids.

---

## Stick plot vs time (`stick-plot-time`)

**Use:** tidal bursts, inertial events, storm response (common in JPO process papers).

- x: time (UTC)
- y: optional speed trace; sticks at regular intervals
- Stick direction = vector direction; length ∝ speed (or uniform length + color = speed)

Caption: ADCP depth cell or wind anemometer height; 10 m vs 3 m matters.

---

## Stick plot vs depth (`stick-plot-depth`)

Snapshot of u,v vs depth at one timestamp — shear structure.

Pair with `velocity-profile` line plot if needed (redundant if same data — pick one).

---

## Vector section (`vector-section`)

Along-track distance (x) × depth (y) with quiver (u,v).

Subsample every N bins horizontally and vertically.  
Reference quiver key: e.g. “0.5 m s⁻¹”.

---

## Surface quiver map (`vector-map-surface`)

Lat/lon quiver — often combined with SLA or SST background.

**Coupling:** geostrophic currents from altimetry → label product; ship ADCP → label cruise.

May delegate basemap to `oceanlab-seafloor`.

---

## Velocity profile (`velocity-profile`)

u, v vs depth — Ekmann spiral papers, shear metrics.

Use same depth-down convention as CTD.

---

## Tidal ellipse (`tidal-ellipse`)

Major/minor axis vs depth for M2, K1, etc. from harmonic analysis.

Caption: analysis window, constituents shown, variance explained.

---

## Progressive vector diagram (`progressive-vector`)

Integrated displacement from u,v time series — Lagrangian context.

Phase 3; state time step and depth average.

---

## Related

- `rose-diagram-style.md` — directional climatology
- `velocity-section-style.md` — speed sections
- `section-style.md` — colocated scalars
