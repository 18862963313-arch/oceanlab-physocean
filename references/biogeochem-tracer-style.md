# Biogeochemical & Tracer Figure Style

**Chart IDs:** `section-oxygen`, `section-nutrient-no3`, `section-nutrient-po4`, `section-nutrient-si`, `section-cfc`, `section-dissolved-inorganic`, `profile-tracer`  
**Family:** J · DPO §4.5–4.8  
**Journals:** GO-SHIP, *L&O*, *DSR*, *JGR: Oceans*

---

## Scope

Observation-based **dissolved** tracers from CTD sensors, bottle/rosette, or calibrated underway systems — not model biogeochemistry fields.

---

## Common variables

| Variable | Typical unit | Source |
|----------|--------------|--------|
| Dissolved O₂ | µmol kg⁻¹ or mL L⁻¹ | CTD O₂, Winkler |
| NO₃, PO₄, Si | µmol kg⁻¹ | Bottle |
| CFC-11, CFC-12 | pmol kg⁻¹ | Bottle |
| SF₆, CCl₄ | pmol kg⁻¹ | Age tracers |
| DIC, TA | µmol kg⁻¹ | Bottle (BGC cruises) |

State **unit and calibration** in obs-contract.

---

## Section figures

Same layout rules as `section-style.md`:

- x: distance, lat, or lon along repeat line  
- y: depth **down**  
- cmap: sequential (viridis/cividis); O₂ sometimes uses diverging for anomalies  

GO-SHIP convention: O₂ section alongside θ, S, σ in multi-panel grids (`goship-grid`).

---

## Profile figures

Discrete bottle depths → `bottle-profile` or `profile-tracer` with **symbol markers** at sample depths (not fake continuous line without interpolation note).

---

## Caption checklist

- [ ] Cruise / line ID (e.g. A16, I05)  
- [ ] Bottle vs CTD sensor  
- [ ] Contamination / detection limit for CFC near surface  
- [ ] Reference to WOCE/GO-SHIP methods if applicable  

---

## Related

- `section-style.md`  
- `ctd-profile-style.md` — `profile-oxygen`  
- `cruise-composite-style.md` — `goship-grid`
