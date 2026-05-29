# Spectra Style — Phase 2

Standards for **1D and rotary power spectra** (currents, SSH, moorings).

**Chart IDs:** `spectrum-1d`, `rotary-spectrum`  
**Script:** Phase 2  
**Default journal:** `jpo-ams`

---

## When to use

- Identify inertial, tidal, or internal wave peaks
- Support process claims about variability band

---

## Axes

| Plot | X | Y |
|------|---|---|
| PSD | Frequency (cpd or Hz) | Power (log scale often) |
| Rotary | Frequency | CW / CCW power |

Use `loglog` or `semilogy` — label units on y (e.g. (m s⁻¹)² cpd⁻¹).

---

## Conventions

- Show confidence interval or segment averaging N in caption
- Mark f-inertial, M2 if relevant (thin vertical lines, labeled)
- No arbitrary smoothing without window length stated

---

## Related

- `velocity-section-style.md`
- `met-timeseries-style.md` — time domain counterpart
