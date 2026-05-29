# Wave Style — Spectra & Sea State

**Chart IDs:** `wave-spectrum`, `wave-directional-spectrum`, `wave-height-ts`  
**Family:** G · Spectra & waves

---

## Wave height time series (`wave-height-ts`)

Hs, Tp (and optionally direction) vs time from buoy or ship.

Same UTC/gap rules as `met-timeseries-style.md`.

---

## Wave spectrum (`wave-spectrum`)

E(f) vs frequency (Hz or rad s⁻¹) — log-log common.

Caption: buoy ID, spectral method (FFT length, DOF), storm date.

---

## Directional wave spectrum (`wave-directional-spectrum`)

E(f, θ) contour or polar slice — swell vs wind-sea separation.

Phase 3; document partitioning method if shown.

---

## Relation to wave rose

| Chart | Question |
|-------|----------|
| `wave-rose` | Climatological direction × Hs bins |
| `wave-spectrum` | Energy vs frequency for one period |
| `wave-height-ts` | Hs evolution during event |

---

## Related

- `rose-diagram-style.md` — `wave-rose`
- `spectra-style.md` — current PSD (different physics)
- `met-timeseries-style.md`
