# Stratification Style — N², Turner Angle, Stability

**Chart IDs:** `n2-profile`, `turner-angle-profile`, `density-stability-section`, `dynamic-height-profile`  
**Family:** H · Stratification & derived

---

## Brunt–Väisälä frequency (`n2-profile`)

N² vs depth from CTD (gsw):

```python
import gsw
N2, p_mid = gsw.Nsquared(sa, ct, pres, axis=0)
```

Log scale often used for N²; mark mixed layer base.

---

## Turner angle (`turner-angle-profile`)

Tu vs depth for double-diffusive regime classification.

Caption: cite threshold conventions (e.g. Tu < −45° salt fingering).

---

## N² section (`density-stability-section`)

Along-track N² field — mixing hotspot papers.

Same interpolation ethics as `section-style.md`.

---

## Dynamic height profile (`dynamic-height-profile`)

Geostrophic context along section — observation-derived from hydrography.

State reference level (e.g. 1000 dbar); not satellite altimetry unless labeled product.

---

## Related

- `mld-style.md` — mixed layer
- `ts-diagram-style.md` — `ts-turner`
- `ctd-profile-style.md`
