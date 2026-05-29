# Met & Time Series Style — `met-timeseries`

Standards for **surface forcing and mooring time series** (Phase 2 scripts).

**Chart IDs:** `met-timeseries`, `met-wind-stick`, `sst-timeseries`, `sea-level-ts`, `mooring-ts`  
**Script:** `plot_met_timeseries.py` (Phase 2), `download_ndbc_met.py` (Phase 2)  
**Default journal:** `jpo-ams`, `jgr-oceans`, `grl-aguf`

---

## When to use

- Context / forcing panel in cruise composite
- Event study (storm, upwelling, heat wave)
- **Not hero** unless paper claim is purely atmospheric/ocean surface variability

---

## Time axis

| Rule | Detail |
|------|--------|
| Timezone | **UTC** default; state if local |
| Format | ISO or `matplotlib.dates` auto |
| Gaps | Leave broken lines or shaded gaps — **no fake interpolation** across outages |

---

## Variables & units

| Variable | Axis label | Source tier |
|----------|------------|-------------|
| Wind speed | m s⁻¹ | NDBC buoy (in-situ) |
| Wind direction | degrees | stick plot or quiver |
| SLP | hPa | buoy |
| Air temperature | °C | buoy |
| SST | °C | buoy or **label satellite/reanalysis** |
| Sea level | m | tide gauge |

**ERA5 / reanalysis:** Tier C — obs-contract + caption must say **reanalysis, not measurement**.

---

## Wind stick plot

```python
# u, v or speed/dir → stick segments at regular time intervals
# Color by speed; scale bar for reference speed
```

Label buoy ID and anemometer height if known (NDBC metadata).

---

## Multi-panel met layout

```python
fig, axes = plt.subplots(3, 1, figsize=(3.3, 4.5), sharex=True)
# a: wind, b: SLP, c: SST
```

`sharex=True`; panel labels **a**, **b**, **c**.

---

## Coupling with CTD / cruise

Only combine met + ocean panels when:

- Overlapping time window documented
- No implied colocation unless same platform/buoy

Otherwise separate figures or state "no temporal overlap".

---

## Figure sizes

| Layout | figsize |
|--------|---------|
| 2-panel | (3.3, 3.0) |
| 3-panel | (3.3, 4.5) |
| GRL single TS | (3.3, 2.2) |

---

## Caption checklist

- [ ] Platform ID (buoy, station)
- [ ] UTC
- [ ] In-situ vs reanalysis
- [ ] Gap / QC note if data missing

---

## Related

- **`rose-diagram-style.md`** — wind/current/wave **rose** (climatological direction×speed)
- `data-sources/met-buoy-era5.md` — Tier A/B/C sources
- `cruise-composite-style.md` — forcing as panel e
- `anti-patterns.md` — ERA5 as obs
