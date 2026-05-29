# Cruise Composite Style — `cruise-multipanel`

Standards for **multi-panel observation figures** (typical paper Figure 1).

**Chart IDs:** `cruise-multipanel`, `grl-compact`, `quantitative-grid`  
**Script:** `plot_cruise_multipanel.py` (Phase 2)  
**Default journal:** `jpo-ams`, `jgr-oceans`, `aslo-lo`

---

## Purpose

One figure = **one scientific story** with evidence hierarchy:

1. **Context** — where (map + stations)
2. **Hero** — section OR θ–S (pick one as visual anchor)
3. **Validation** — second variable or end-member profiles
4. **Forcing** — met TS (optional, Phase 2)

See `common-patterns.md` for GridSpec templates.

---

## Default panel map (JPO survey paper)

| Panel | Type | Chart ID | Skill |
|-------|------|----------|-------|
| a | Station map + track | `station-map-context` | `oceanlab-seafloor` |
| b | θ or σ section | `section-temperature` | physocean |
| c | θ–S | `ts-diagram` | physocean |
| d | Representative CTD | `ctd-profile` | physocean (optional) |

Drop panel d if redundant with b+c.

---

## GRL compact (`grl-aguf`)

| Constraint | Value |
|------------|-------|
| Max panels | 2–3 |
| Width | ~3.3 in single column |
| Hero | One section OR one θ–S — not both full-size unless essential |

See `journal-profiles/grl-aguf.md`.

---

## L&O composite (`aslo-lo`)

| Constraint | Value |
|------------|-------|
| Width | 3.5 in single / 7.16 in double |
| Style | Share `oceanlab-seafloor` L&O rcParams where possible |

---

## Alignment rules

- Shared depth axes across section panels
- Colorbars aligned when same variable
- Panel labels lowercase bold, consistent fontsize
- One coherent cast color key across θ–S and profiles

---

## Figure-contract (required)

```text
Figure archetype:     cruise-composite
Evidence hierarchy:
  hero:               (e.g. meridional θ section shows uplifted thermocline)
  validation:         (θ–S shows Pacific water mass intrusion)
  context:            (station map, cruise track)
Panel map: a / b / c [/ d]
```

---

## Export

Double-column width ~7.0 in for JPO; export SVG + PDF bundle via `export_bundle.py` (planned).

---

## Related

- `figure-contract.md` — template
- `station-map-style.md` — coupling with oceanlab-seafloor
- `chart-types.md` — all chart IDs
