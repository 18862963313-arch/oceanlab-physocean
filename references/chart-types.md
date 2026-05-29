# Chart Types — Physical Oceanography Figure Atlas (v3 · authoritative)

**Scope:** observation-based figures for *JPO*, *JGR: Oceans*, *GRL*, *Limnology & Oceanography*, *Deep-Sea Research*, and **GO-SHIP / repeat hydrography** — aligned with DPO textbook figure classes (JOA examples: [Ch.4 sections](https://joa.ucsd.edu/dpo/dpo_joa_examples/chapter_4/index.html), [Ch.7 circulation maps](https://joa.ucsd.edu/dpo/dpo_joa_examples/chapter_7/index.html)).

**Not in scope:** numerical model output (ROMS/FVCOM/HYCOM), Taylor diagrams, GEBCO-only maps → see boundaries below.

**Before plotting:** `obs-contract.md` + `figure-contract.md`.

---

## How to read this index

| Column | Meaning |
|--------|---------|
| **Chart ID** | Stable routing ID for figure-contract |
| **DPO / tradition** | Closest textbook or community convention |
| **Primary data** | Instrument or product class |
| **Skill** | `physocean` · `figure` · `both` · `Tier C` |

**Count:** **12 families · 101 chart IDs** (v3 audit 2026-05-28; machine-counted, no duplicates).

---

## Skill boundaries (avoid duplicate or wrong skill)

| Content | Owner | physocean role |
|---------|-------|----------------|
| GEBCO bathymetry, generic survey-track map | **`oceanlab-seafloor`** | Station overlay spec only (`station-map-style.md`) |
| ERA5/CMEMS **gridded** reanalysis fields | **`offshore-wind-metocean`** or Tier C | Caption: not in-situ; never as CTD |
| Satellite **gridded** SSH/SSS without in-situ colocation | Tier C / **`oceanlab-seafloor`** | Optional context panel with product label |
| Ship CTD, bottle, ADCP, mooring, buoy **in-situ** | **`oceanlab-physocean`** | Full pipeline |
| Dynamic topography from **hydrographic** obs | **`oceanlab-physocean`** | From CTD/bottle + gsw |
| ROMS/FVCOM/ NEMO fields | **None** | Out of scope |

---

## Family overview

| Fam | Name | IDs | Style doc |
|-----|------|-----|-----------|
| **A** | Vertical profiles | 9 | `ctd-profile-style.md` |
| **B** | T–S & water-mass diagrams | 8 | `ts-diagram-style.md` |
| **C** | Vertical sections | 14 | `section-style.md` |
| **D** | Hovmöller & temporal stacks | 5 | `section-style.md` |
| **E** | Time series & surface forcing | 11 | `met-timeseries-style.md` |
| **F** | Directional roses & sector stats | 5 | `rose-diagram-style.md` |
| **G** | Vectors, ADCP & tidal kinematics | 10 | `vector-field-style.md` |
| **H** | Spectra, waves & harmonic analysis | 8 | `spectra-style.md`, `wave-style.md` |
| **I** | Stratification & derived scalars | 8 | `stratification-style.md` |
| **J** | Biogeochemical & tracer fields | 7 | `biogeochem-tracer-style.md` |
| **K** | Cruise & multi-panel composites | 8 | `cruise-composite-style.md` |
| **L** | Maps, QC & auxiliary | 8 | `qc-style.md`, `surface-property-style.md`, `station-map-style.md` |

---

## A. Vertical profiles (`profile-*`, `ctd-*`)

**Axes:** property vs pressure (dbar) or depth (m); **y increases downward** (`invert_yaxis`).

| Chart ID | Name | DPO / tradition | Primary data | Script |
|----------|------|-----------------|--------------|--------|
| `ctd-profile` | CT, SA, σ₀ (or σ_θ) vs P | §4.2–4.4 CTD cast | Ship CTD, Argo | ✅ `plot_ctd_profile.py` |
| `ctd-multi-property` | T, S, σ, O₂, fl, turbidity stack | GO-SHIP cast panel | CTD + sensors | planned |
| `ctd-stack` | One property, many casts | Inter-station compare | CTD | planned |
| `bottle-profile` | Discrete bottle samples vs depth | §4.6 nutrients | Niskin/rosette | Phase 2 |
| `profile-oxygen` | O₂ vs depth | §4.5 | CTD O₂, Winkler | Phase 2 |
| `profile-salinity-spike` | S vs depth + spike flags | QC methods | CTD | Phase 2 |
| `profile-anomaly` | Δθ, ΔS, Δσ vs depth | Process/eddy | CTD − climatology | Phase 2 |
| `profile-ekman-spiral` | u, v vs depth (Ekman spiral) | §7 Ekman | ADCP, LADCP | Phase 2 |
| `profile-updown-pair` | Up- vs downcast overlay | Pump/ hysteresis check | CTD | manual |

**Accuracy notes:**
- Argo: label **profiling float**, not ship CTD.
- σ_θ requires **reference pressure** in caption (often 0 dbar for σ₀, surface ref for σ_θ).
- Prefer **Conservative Temperature θ** (gsw CT) on axes unless reproducing legacy WOD T–S.

---

## B. T–S & water-mass diagrams (`ts-*`)

| Chart ID | Name | DPO / tradition | Primary data | Script |
|----------|------|-----------------|--------------|--------|
| `ts-diagram` | θ–SA + σ contours | §4.3.6 volumetric T–S | CTD, bottle, Argo | ✅ `plot_ts_diagram.py` |
| `ts-diagram-t-s` | In situ T–S (legacy) | Historical WOD/JOA | WOD, old cruises | manual |
| `ts-spice` | θ–SA + spice τ contours | Mixing diagnostics | CTD (gsw) | Phase 2 |
| `ts-turner` | S vs Turner angle Tu | § double diffusion | CTD | Phase 2 |
| `ts-core-scatter` | θ_core, S_core vs location | Mode water indices | CTD/bottle | Phase 2 |
| `ts-envelope` | θ–S envelope + casts | Water-mass bounds | Multi-cast | manual |
| `ts-float-composite` | Many Argo casts (not section) | Basin water masses | Argo | manual |
| `ts-isopycnal-outcrop` | θ–S with outcrop lines | Subduction papers | CTD + context | Phase 3 |

**Rules:** σ from **gsw** only; never mix θ and in situ T on same diagram without labeling.

---

## C. Vertical sections (`section-*`)

**Axes:** distance, latitude, longitude, or station index (x) × depth (y, **down**).

| Chart ID | Name | DPO / tradition | Primary data | Script |
|----------|------|-----------------|--------------|--------|
| `section-filled` | pcolormesh / contourf field | JOA vertical section | Ship CTD line | `plot_section.py` |
| `section-contour` | Line contours only | Classic JOA print | Ship CTD | manual |
| `section-temperature` | θ or T section | §4.2.6 | CTD, XBT | planned |
| `section-salinity` | S section | §4.3 | CTD | planned |
| `section-density` | σ_θ or σ₀ section | §4.4 | CTD (gsw) | planned |
| `section-potential-vorticity` | PV section | Subduction / ventilation | CTD (derived) | Phase 3 |
| `section-anomaly` | Δθ, ΔS, Δσ section | Process vs climatology | CTD − ref | Phase 2 |
| `section-meridional` | Latitude × depth | WOA A16-style | Climatology or cruise | manual |
| `section-zonal` | Longitude × depth | Basin zonal slice | Climatology or cruise | manual |
| `section-oblique` | Distance along arbitrary track | Process cruise | CTD + GPS | manual |
| `section-multi` | θ + S + σ vertical stack | GO-SHIP Figure 1 | Repeat line | Phase 2 |
| `section-velocity` | speed, u, or v section | ADCP cross-track | Ship ADCP | Phase 2 |
| `section-backscatter` | Acoustic backscatter | Microstructure proxy | ADCP, echosounder | Phase 3 |
| `section-float-composite` | Argo ordered by lon/lat | ⚠️ not synoptic transect | Argo | manual |

**Interpolation (mandatory in caption):** method, horizontal/vertical resolution, bottom mask.  
**Ship transect ≠ Argo composite** — latter needs explicit limitation statement.

---

## D. Hovmöller & temporal stacks (`hovmoller-*`)

| Chart ID | Name | DPO / tradition | Primary data | Script |
|----------|------|-----------------|--------------|--------|
| `hovmoller-depth-time` | property(time, depth) | Mooring, process float | Mooring, MLF | Phase 2 |
| `hovmoller-distance-time` | property(time, distance) | Repeat occupations | Repeat CTD | Phase 2 |
| `hovmoller-shelf` | Shallow zoom time–depth | Coastal process | Mooring | Phase 2 |
| `section-time-stack` | Sequential sections by time | Cruise time evolution | Repeat CTD | Phase 3 |
| `latitude-time` | Property at fixed depth vs time/lat | Basin variability | Argo/mooring | Phase 3 |

---

## E. Time series & surface forcing (`met-*`, `mooring-*`, `sea-level-*`)

| Chart ID | Name | DPO / tradition | Primary data | Script |
|----------|------|-----------------|--------------|--------|
| `met-timeseries` | Wind speed, SLP, air T | §7 forcing | NDBC buoy | Phase 2 |
| `met-wind-components` | u10, v10 vs time | Vector decomposition | Buoy, ERA5† | Phase 2 |
| `met-wind-stick` | Sticks + speed trace | SPURS Fig. 2–4 | Buoy | Phase 2 |
| `met-buoyancy-flux` | Q, E-P, net heat flux | Boundary layer | Flux products† | Phase 2 |
| `sst-timeseries` | In-situ SST | Air–sea | Buoy, drifter | Phase 2 |
| `sea-level-ts` | Tide gauge / in-situ SSH | Coastal | Gauge | Phase 2 |
| `mooring-ts` | T, S at fixed depth(s) | Variability | T/S mooring | Phase 2 |
| `mooring-velocity-ts` | u, v or speed at depth | Current events | ADCP mooring | Phase 2 |
| `wave-height-ts` | Hs, Tp vs time | Storm sea state | Buoy | Phase 2 |
| `wave-period-ts` | Tp, Tz vs time | Sea state | Buoy | Phase 2 |
| `precipitation-ts` | Rain rate vs time | SPURS freshwater | IMERG†, rain gauge | Phase 2 |

† Tier C if reanalysis — **must label in caption**.

---

## F. Directional roses & sector statistics (`rose-*`)

Polar **stacked bar** or bar-polar summaries of **direction × speed** (or Hs).

| Chart ID | Name | Convention | Primary data | Script |
|----------|------|------------|--------------|--------|
| `wind-rose` | Wind speed vs direction | WMO: direction **from** | NDBC, ship met | Phase 2 |
| `current-rose` | Current speed vs direction | Oceanographic **toward** (flow direction); state in caption if **from** | ADCP, mooring, drifter | Phase 2 |
| `wave-rose` | Hs vs wave direction | Buoy spectral peak dir | Wave buoy | Phase 2 |
| `rose-occurrence` | Direction frequency only | Climatology | Any directional | Phase 2 |
| `rose-scatter-wd-ws` | WD vs WS 2D histogram | GRL compact alternative | Buoy | manual |

See **`rose-diagram-style.md`**. Roses summarize **climatology or campaign window** — not hour-by-hour evolution (use sticks/TS).

---

## G. Vectors, ADCP & tidal kinematics (`vector-*`, `stick-*`, `adcp-*`)

| Chart ID | Name | DPO / tradition | Primary data | Script |
|----------|------|-----------------|--------------|--------|
| `stick-plot-time` | Sticks vs time | Process event | ADCP, wind | Phase 2 |
| `stick-plot-depth` | Sticks vs depth (snapshot) | Shear | ADCP | Phase 2 |
| `velocity-profile` | u, v vs depth | §7 shear | ADCP, LADCP | Phase 2 |
| `velocity-shear-profile` | du/dz vs depth | Mixing | ADCP | Phase 2 |
| `vector-section` | Quiver on distance×depth | Ship ADCP section | ADCP | Phase 2 |
| `vector-map-surface` | Quiver on lat/lon | Snapshot circulation | ADCP, drifter | both |
| `vector-map-depth-mean` | Depth-mean quiver map | Gyre context | ADCP composite | Phase 3 |
| `tidal-ellipse` | M2, K1 ellipse vs depth | Tidal analysis | ADCP mooring | Phase 2 |
| `tidal-constituent-bar` | Major constituent amplitudes | Harmonic summary | ADCP | Phase 3 |
| `progressive-vector` | PVD displacement | Lagrangian | u,v series | Phase 3 |

BAMS 2014: subsample quivers; show **reference vector**; avoid saturated grids.

---

## H. Spectra, waves & harmonic analysis (`spectrum-*`, `wave-*`)

| Chart ID | Name | Typical use | Primary data | Script |
|----------|------|-------------|--------------|--------|
| `spectrum-1d` | PSD vs frequency | Internal wave, NI | Mooring ADCP | Phase 2 |
| `rotary-spectrum` | CW / CCW power vs f | Tidal/NI partition | Mooring | Phase 2 |
| `coherence-spectrum` | Coherence vs f | Pairwise moorings | Two time series | Phase 3 |
| `cross-spectrum` | Co-spectrum / phase | Coupling | Two series | Phase 3 |
| `wave-spectrum` | E(f) | Sea state | Buoy | Phase 2 |
| `wave-directional-spectrum` | E(f, θ) | Swell/wind-sea split | Buoy | Phase 3 |
| `wavelet-scalogram` | Time–frequency | Event isolation | Mooring | Phase 3 |
| `harmonic-constituent-table` | Amplitude/phase table | Tidal methods supplement | ADCP/gauge | manual |

---

## I. Stratification & derived scalars (`strat-*`, `mld-*`, `dyn-*`)

| Chart ID | Name | DPO / tradition | Primary data | Script |
|----------|------|-----------------|--------------|--------|
| `mld-profile` | MLD on σ_θ profile | §4.2.2 mixed layer | CTD | Phase 2 |
| `mld-along-track` | MLD vs distance/time | Spatial MLD | CTD line | Phase 2 |
| `mld-map` | MLD on lat/lon | Basin context | Obs surface | Phase 3 |
| `n2-profile` | N² vs depth | Stability | CTD (gsw) | Phase 2 |
| `n2-section` | N² section | Mixing hotspot | CTD line | Phase 2 |
| `turner-angle-profile` | Tu vs depth | Double diffusion | CTD | Phase 2 |
| `dynamic-height-section` | Dynamic height vs distance | §7 geostrophy | Hydro section | Phase 3 |
| `geopotential-anomaly-section` | δ vs depth/section | Circulation | CTD/bottle | Phase 3 |

**Default MLD:** Δσ_θ = 0.03 kg m⁻³ — state in obs-contract if different.

---

## J. Biogeochemical & tracer fields (`tracer-*`, `bgc-*`)

DPO §4.5–4.8: O₂, nutrients, CFC, age tracers, optics.

| Chart ID | Name | DPO / tradition | Primary data | Script |
|----------|------|-----------------|--------------|--------|
| `section-oxygen` | O₂ section | §4.5 | CTD O₂, bottle | Phase 2 |
| `section-nutrient-no3` | NO₃ section | §4.6 | Bottle/CTD | Phase 2 |
| `section-nutrient-po4` | PO₄ section | §4.6 | Bottle | Phase 2 |
| `section-nutrient-si` | Si section | §4.6 | Bottle | Phase 2 |
| `section-cfc` | CFC section | §4.7 age | Bottle | Phase 2 |
| `section-dissolved-inorganic` | DIC/TA section | BGC cruises | Bottle | Phase 3 |
| `profile-tracer` | Tracer vs depth | Ventilation | Bottle | Phase 2 |

See **`biogeochem-tracer-style.md`**.

---

## K. Cruise & multi-panel composites (`cruise-*`, `goship-*`, `process-*`)

| Chart ID | Name | Typical use | Skill |
|----------|------|-------------|-------|
| `cruise-multipanel` | Map + section + θ–S (+ profile) | Paper Fig. 1 | both |
| `goship-grid` | 2×2 or 1×4 sections (θ,S,σ,O₂) | Repeat hydrography | physocean |
| `process-multipanel` | Forcing + Hovmöller + profile | SPURS-style | physocean |
| `grl-compact` | ≤3 high-density panels | GRL letter | physocean |
| `comparison-multipanel` | Region A vs B or before/after | Validation | physocean |
| `method-validation` | Obs vs secondary sensor | Sensor compare | physocean |
| `schematic-data-composite` | Schematic + data panel | Concept + obs | manual |
| `supplement-grid` | Extended multi-section supplement | GO-SHIP SI | physocean |

Evidence order: context → hero → validation → forcing (`common-patterns.md`).

---

## L. Maps, QC & auxiliary (`qc-*`, `map-*`, `aux-*`)

| Chart ID | Name | Typical use | Skill |
|----------|------|-------------|-------|
| `station-map-context` | Casts + cruise track | Context | **figure** (+ physocean spec) |
| `surface-property-map` | Surface θ, S at stations | DPO §4.2.1 | both |
| `dynamic-topography-map` | SSH/dynamic height from hydro | DPO §7 | physocean |
| `property-map-gridded-obs` | Objective analysis from casts | Basin map | Tier C label if OA |
| `qc-overlay` | QC flags on profile/T-S | Transparency | physocean |
| `qc-summary-bar` | Flag counts | Supplement | physocean |
| `qc-cast-table` | Per-cast QC summary | Methods | physocean |
| `cruise-inventory-timeline` | Cast times vs station | Logistics | manual |

---

## Exhaustive checklist (101 IDs · all families)

Every chart ID in families A–L is in scope unless marked ✗ in the **Out of scope** block at the bottom.

### A · Vertical profiles (9)

| Chart ID | ✓ |
|----------|---|
| `ctd-profile`, `ctd-multi-property`, `ctd-stack` | ✓ |
| `bottle-profile`, `profile-oxygen`, `profile-salinity-spike` | ✓ |
| `profile-anomaly`, `profile-ekman-spiral`, `profile-updown-pair` | ✓ |

### B · T–S & water-mass (8)

| Chart ID | ✓ |
|----------|---|
| `ts-diagram`, `ts-diagram-t-s`, `ts-spice`, `ts-turner` | ✓ |
| `ts-core-scatter`, `ts-envelope`, `ts-float-composite`, `ts-isopycnal-outcrop` | ✓ |

### C · Vertical sections (14)

| Chart ID | ✓ |
|----------|---|
| `section-filled`, `section-contour`, `section-temperature`, `section-salinity` | ✓ |
| `section-density`, `section-potential-vorticity`, `section-anomaly` | ✓ |
| `section-meridional`, `section-zonal`, `section-oblique`, `section-multi` | ✓ |
| `section-velocity`, `section-backscatter`, `section-float-composite` | ✓ |

### D · Hovmöller & stacks (5)

| Chart ID | ✓ |
|----------|---|
| `hovmoller-depth-time`, `hovmoller-distance-time`, `hovmoller-shelf` | ✓ |
| `section-time-stack`, `latitude-time` | ✓ |

### E · Time series & forcing (11)

| Chart ID | ✓ |
|----------|---|
| `met-timeseries`, `met-wind-components`, `met-wind-stick`, `met-buoyancy-flux` | ✓ |
| `sst-timeseries`, `sea-level-ts`, `mooring-ts`, `mooring-velocity-ts` | ✓ |
| `wave-height-ts`, `wave-period-ts`, `precipitation-ts` | ✓ |

### F · Roses & direction (5)

| Chart ID | ✓ |
|----------|---|
| `wind-rose`, `current-rose`, `wave-rose` | ✓ |
| `rose-occurrence`, `rose-scatter-wd-ws` | ✓ |

### G · Vectors & ADCP (10)

| Chart ID | ✓ |
|----------|---|
| `stick-plot-time`, `stick-plot-depth`, `velocity-profile`, `velocity-shear-profile` | ✓ |
| `vector-section`, `vector-map-surface`, `vector-map-depth-mean` | ✓ |
| `tidal-ellipse`, `tidal-constituent-bar`, `progressive-vector` | ✓ |

### H · Spectra & waves (8)

| Chart ID | ✓ |
|----------|---|
| `spectrum-1d`, `rotary-spectrum`, `coherence-spectrum`, `cross-spectrum` | ✓ |
| `wave-spectrum`, `wave-directional-spectrum`, `wavelet-scalogram` | ✓ |
| `harmonic-constituent-table` | ✓ |

### I · Stratification & derived (8)

| Chart ID | ✓ |
|----------|---|
| `mld-profile`, `mld-along-track`, `mld-map`, `n2-profile`, `n2-section` | ✓ |
| `turner-angle-profile`, `dynamic-height-section`, `geopotential-anomaly-section` | ✓ |

### J · BGC & tracers (7)

| Chart ID | ✓ |
|----------|---|
| `section-oxygen`, `section-nutrient-no3`, `section-nutrient-po4`, `section-nutrient-si` | ✓ |
| `section-cfc`, `section-dissolved-inorganic`, `profile-tracer` | ✓ |

### K · Cruise composites (8)

| Chart ID | ✓ |
|----------|---|
| `cruise-multipanel`, `goship-grid`, `process-multipanel`, `grl-compact` | ✓ |
| `comparison-multipanel`, `method-validation`, `schematic-data-composite`, `supplement-grid` | ✓ |

### L · Maps, QC & auxiliary (8)

| Chart ID | ✓ |
|----------|---|
| `station-map-context`, `surface-property-map`, `dynamic-topography-map` | ✓ |
| `property-map-gridded-obs`, `qc-overlay`, `qc-summary-bar`, `qc-cast-table` | ✓ |
| `cruise-inventory-timeline` | ✓ |

### Out of scope (not chart IDs)

| Figure type | ✓ |
|-------------|---|
| **Taylor diagram** | ✗ model validation |
| **ROMS/FVCOM/NEMO fields** | ✗ numerical model output |
| **GEBCO-only bathy map** | ✗ → `oceanlab-seafloor` |

---

## Figure archetypes

| Archetype | Hero IDs |
|-----------|----------|
| `profile-led` | `ctd-profile`, `profile-anomaly` |
| `ts-led` | `ts-diagram`, `ts-spice` |
| `section-led` | `section-filled`, `section-multi` |
| `hovmoller-led` | `hovmoller-depth-time` |
| `timeseries-led` | `met-timeseries`, `mooring-ts` |
| `directional-led` | `wind-rose`, `current-rose` |
| `vector-led` | `vector-section`, `stick-plot-time` |
| `spectral-led` | `spectrum-1d`, `rotary-spectrum` |
| `tracer-led` | `section-oxygen`, `section-cfc` |
| `cruise-composite` | `cruise-multipanel`, `goship-grid` |
| `process-multipanel` | `process-multipanel` |
| `validation-overlay` | `qc-overlay`, `method-validation` |

---

## Journal routing (accurate summary)

| Journal | Dominant observation figures |
|---------|------------------------------|
| **JPO** | sections, T-S, profiles, spectra, process Hovmöller |
| **JGR-Oceans** | composites + ADCP; coastal roses/sticks common |
| **GRL** | 1–2 panels: section OR T-S + compact TS/stick |
| **L&O** | cruise composites, BGC sections, lake/estuary CTD |
| **GO-SHIP** | `goship-grid`, multi-section, bottle tracers |
| **DSR** | sections, tracer, deep profiles |

---

## Script status

| Phase | Scripts |
|-------|---------|
| **1 ✅** | `plot_ctd_profile.py`, `plot_ts_diagram.py` |
| **1 planned** | `plot_section.py` |
| **2** | `plot_wind_rose.py`, `plot_met_timeseries.py`, `plot_cruise_multipanel.py`, `qc_ctd.py` |
| **3** | specialized tracers, wavelet, PVD |

---

## Style doc index

| File | Covers |
|------|--------|
| `ctd-profile-style.md` | A |
| `ts-diagram-style.md` | B |
| `section-style.md` | C, D |
| `met-timeseries-style.md` | E (time series part) |
| `rose-diagram-style.md` | F |
| `vector-field-style.md` | G |
| `spectra-style.md`, `wave-style.md` | H |
| `stratification-style.md`, `mld-style.md` | I |
| `biogeochem-tracer-style.md` | J |
| `cruise-composite-style.md` | K |
| `qc-style.md`, `surface-property-style.md`, `station-map-style.md` | L |
| `design-theory.md`, `api.md`, `common-patterns.md` | All |

---

*v3 · 101 chart IDs (A:9 B:8 C:14 D:5 E:11 F:5 G:10 H:8 I:8 J:7 K:8 L:8) · audited against DPO Ch.4–7 + GO-SHIP + JPO practice*
