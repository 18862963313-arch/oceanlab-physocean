# Rose Diagram Style — Wind, Current & Wave Roses

**Chart IDs:** `wind-rose`, `current-rose`, `wave-rose`, `rose-occurrence`, `rose-scatter-wd-ws`  
**Family:** F · Directional statistics  
**Journals:** JGR-Oceans, JPO (process/climatology), coastal engineering memos, L&O process papers

---

## What is a rose diagram?

A **rose diagram** (玫瑰图 / wind rose) displays **how often** each direction occurs, optionally **stacked by speed bins**. It is the standard summary for:

- **Wind:** NDBC buoy, ship met, ERA5 (Tier C — label reanalysis)
- **Current:** ADCP surface cell, mooring near-surface
- **Waves:** buoy Hs vs mean wave direction

It answers: *“What is the directional climatology, and how is magnitude distributed by sector?”*  
(Wind: **from** direction; current & waves: **toward** direction — see table below.)

---

## Meteorological vs oceanographic convention

| Variable | Direction convention | Standard |
|----------|---------------------|----------|
| **Wind** (`wind-rose`) | **From** which direction wind **comes** | WMO / meteorological |
| **Current** (`current-rose`) | **Toward** which direction water **flows** | Oceanographic default (ADCP manuals) |
| **Waves** (`wave-rose`) | **Toward** which direction waves **propagate** | Buoy spectral peak direction |

State explicitly in caption if you use a non-default convention (e.g. current **from** direction).

---

## Wind rose (`wind-rose`)

**Hero use:** seasonal or campaign wind climatology; validation of forcing representativeness.

### Polar layout (all roses)

| Item | Default |
|------|---------|
| Polar zero | **North up** (0° at top) |
| Angle | Clockwise positive (0° N, 90° E) |
| Speed bins | 4–6 bins + calm (< threshold) |

### Wind speed bin example (m s⁻¹)

| Bin | Color (sequential) |
|-----|-------------------|
| 0–2 | light blue |
| 2–5 | `#1A6B8A` |
| 5–8 | `#16A085` |
| 8–11 | `#F39C12` |
| >11 | `#C0392B` |

### matplotlib pattern (stacked polar bars)

```python
import numpy as np
import matplotlib.pyplot as plt

def plot_wind_rose(direction_deg, speed_ms, speed_bins, ax=None):
    """direction_deg, speed_ms: 1D arrays; speed_bins: edges e.g. [0,2,5,8,11,99]"""
    n_dir = 16  # 22.5° sectors
    dir_bins = np.linspace(0, 360, n_dir + 1)
    theta = np.deg2rad((dir_bins[:-1] + dir_bins[1:]) / 2)
    width = np.deg2rad(360 / n_dir)

    if ax is None:
        fig, ax = plt.subplots(subplot_kw=dict(projection="polar"), figsize=(3.5, 3.5))
    ax.set_theta_zero_location("N")
    ax.set_theta_direction(-1)  # clockwise

    bottom = np.zeros(n_dir)
    colors = ["#B4C0E4", "#1A6B8A", "#16A085", "#F39C12", "#C0392B"]
    for i in range(len(speed_bins) - 1):
        lo, hi = speed_bins[i], speed_bins[i + 1]
        mask = (speed_ms >= lo) & (speed_ms < hi)
        counts = np.histogram(direction_deg[mask] % 360, bins=dir_bins)[0]
        counts = counts / counts.sum() * 100 if counts.sum() else counts
        ax.bar(theta, counts, width=width, bottom=bottom, color=colors[i % len(colors)],
               edgecolor="white", linewidth=0.4, label=f"{lo}–{hi} m s$^{{-1}}$")
        bottom += counts

    ax.set_ylabel("")  # use legend for speed
    ax.legend(loc="upper left", bbox_to_anchor=(1.05, 1.0), fontsize=6, frameon=False)
    return ax
```

### Caption checklist

- [ ] Station / buoy ID or region box
- [ ] Time period (e.g. DJF 2010–2020)
- [ ] Direction convention (from)
- [ ] N samples or % of time
- [ ] In-situ vs ERA5

---

## Current rose (`current-rose`)

Same layout as wind rose; speed bins often smaller (e.g. 0–0.1, 0.1–0.3, 0.3–0.5, 0.5–1 m s⁻¹).

**Direction:** plot **toward** (flow direction) unless obs-contract specifies **from**.

**Typical source:** ADCP top bin, mooring at 10 m.

Caption: instrument depth, tidal filter (if applied), spring-neap subset if relevant.

---

## Wave rose (`wave-rose`)

Bins by **significant wave height** vs **peak/mean direction**.

Often alongside `wave-spectrum` (family **H**) — rose = climatology; spectrum = event/process.

---

## Occurrence rose (`rose-occurrence`)

Direction frequency only (single color). Use when speed magnitude is secondary or shown elsewhere.

---

## Cartesian alternative (`rose-scatter-wd-ws`)

2D histogram of direction vs speed — useful when polar layout is too small in GRL panels.

---

## When to use rose vs stick vs time series

| Question | Chart |
|----------|-------|
| Climatological direction/speed mix | **Rose** |
| Event evolution hour-by-hour | **Stick** or `met-timeseries` |
| Monthly mean speed only | Time series / bar — not rose |

Do not put rose + identical WD/WS time series in same figure without distinct roles.

---

## Anti-patterns

- Using rose for **<30 samples** without caveat
- Mixing ship-relative and earth-relative directions
- ERA5 rose labeled as buoy observation
- Too many speed bins (>7) in 3.3 in panel

---

## Related

- `met-timeseries-style.md` — sticks and traces
- `vector-field-style.md` — stick plots
- `wave-style.md` — wave spectra
- `data-sources/met-buoy-era5.md`
