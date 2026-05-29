# Mixed Layer Depth Style — Phase 2

Standards for **MLD** visualization on profiles and maps.

**Chart IDs:** `mld-profile`, `mld-map`  
**Script:** Phase 2 (`derived_gsw.py` may compute MLD)

---

## Definition (default)

Document in obs-contract:

| Criterion | Default |
|-----------|---------|
| Density threshold | Δσ_θ = 0.03 kg m⁻³ from surface σ_θ |
| Reference | 10 m surface average or shallowest bin |

User may override — must match methods section.

---

## Profile panel

Horizontal line or triangle marker at MLD on σ_θ or θ panel:

```python
ax.axhline(mld_depth, color="#F39C12", ls="--", lw=1.0, label="MLD")
```

Label depth value (m or dbar) once.

---

## Map / along-track

MLD as color field on surface or along-track scatter — sequential cmap, units m.

---

## Caption

- Criterion (Δσ_θ value)
- Reference pressure/depth averaging
- Time span if composite

---

## Related

- `ctd-profile-style.md`
- `obs-contract.md` — MLD criterion field
