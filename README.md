# oceanlab-physocean

**OceanLab Figure 家族 · 物理海洋观测分支** · **★ 首发**

Publication-grade **physical oceanography observation figures** for Python (pandas, xarray, matplotlib, **gsw**).

Part of the [OceanLab Figure family](../OCEANLAB-FIGURE-FAMILY.md) — install [`oceanlab-figure`](../oceanlab-figure/) router; complements [`oceanlab-seafloor`](../oceanlab-seafloor/) (GEBCO / 测线，待发布) for map context panels.

**Repository:** https://github.com/18862963313-arch/oceanlab-physocean

**Status:** MVP — figure type atlas + references complete; Argo θ–S / CTD scripts available; **公众号 & GitHub 首发 Skill**。

Design aligned with [nature-figure](https://github.com/Yuan1z0825/nature-skills/tree/main/skills/nature-figure): **dual contract before code**, evidence hierarchy, journal profiles, chart-type atlas.

Default journal profile: **`jpo-ams`**

---

## What it does

- **Obs-contract + figure-contract** before plotting
- **101 chart IDs** across **12 families** (DPO/JOA + GO-SHIP audited index in `chart-types.md` v3)
- TEOS-10 via `gsw`; depth **y-down**; no `jet`
- 4 journal profiles: JPO, JGR-Oceans, GRL, L&O
- Tier A open data: Argo ERDDAP (`download_argo_box.py`) — more sources documented, scripts phased

---

## Chart-type atlas (12 families · 101 IDs · v3)

Full authoritative index: [`references/chart-types.md`](references/chart-types.md) — includes exhaustive checklist vs DPO §4–7.

| Fam | Domain | Style doc |
|-----|--------|-----------|
| A | CTD/bottle profiles, Ekman spiral | `ctd-profile-style.md` |
| B | θ–S, spice, Turner | `ts-diagram-style.md` |
| C | Vertical sections (filled/contour/multi) | `section-style.md` |
| D | Hovmöller, time stacks | `section-style.md` |
| E | Met/mooring/wave time series | `met-timeseries-style.md` |
| F | Wind/current/wave **roses** | `rose-diagram-style.md` |
| G | ADCP vectors, sticks, tidal ellipses | `vector-field-style.md` |
| H | PSD, rotary, wave spectra | `spectra-style.md`, `wave-style.md` |
| I | MLD, N², dynamic height | `stratification-style.md` |
| J | O₂, nutrients, CFC tracers | `biogeochem-tracer-style.md` |
| K | Cruise / GO-SHIP / process composites | `cruise-composite-style.md` |
| L | QC, surface maps, station context | `qc-style.md`, `surface-property-style.md` |

**Preview:** `demo-run/atlas-gallery/index.html` (12 families · **real open data** · see `manifest.json`)

---

## File structure

```
oceanlab-physocean/
├── SKILL.md                     ← workflow trigger (loaded by agent)
├── README.md                    ← this file
├── SCHEME.md                    ← design doc (Chinese)
├── scripts/
│   ├── download_argo_box.py
│   ├── load_obs.py, derived_gsw.py, plot_utils.py
│   ├── plot_ts_diagram.py, plot_ctd_profile.py
│   ├── run_argo_demo.py, make_synthetic_argo.py
│   └── plot_section.py          (planned)
├── styles/oceanlab-jpo.mplstyle
└── references/
    ├── chart-types.md           ← master atlas (start here)
    ├── design-theory.md         ← depth, TEOS-10, export
    ├── api.md                   ← PALETTE, fig sizes, helpers
    ├── common-patterns.md       ← multi-panel layouts
    ├── obs-contract.md, figure-contract.md
    ├── anti-patterns.md, qa-contract.md
    ├── *-style.md               ← per chart family
    ├── journal-profiles/        ← jpo-ams, jgr-oceans, grl-aguf, aslo-lo
    └── data-sources/            ← open data (phased)
```

---

## Quick start — Argo demo

```bash
cd oceanlab-physocean
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/run_argo_demo.py
```

Outputs: θ–S + CTD profile SVG/PDF + `output.md` with contracts.

---

## Workflow (like nature-figure)

1. User intake → target journal, **chart ID**, core claim
2. Write **obs-contract** + **figure-contract**
3. Open matching `*-style.md` + `journal-profiles/*.md`
4. Plot with gsw + `plot_utils.save_pub`
5. QA via `qa-contract.md`

---

## Related skills

| Skill | Role |
|-------|------|
| `oceanlab-seafloor` | GEBCO, survey map, station map panel a |
| `offshore-wind-metocean` | ERA5/CMEMS engineering (not obs figures) |
| `nature-figure` | General figure-contract patterns |

---

## License

MIT — see `LICENSE` (when added).
