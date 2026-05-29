# Journal Profile — aslo-lo

*Limnology and Oceanography* (ASLO / Wiley)

## When to use

User targets L&O or wants alignment with `oceanlab-seafloor` L&O defaults.

## Figure specifications

| Item | Value |
|------|-------|
| Single column | **3.5 in** (89 mm) |
| Double column | 7.16 in (182 mm) |
| Font | Sans-serif, ~8 pt |
| Panel labels | **a**, **b**, **c** lowercase bold |
| Depth | y positive down |

## Typical figure mix

- Cruise multi-panel (map + section + time series) common in L&O
- Share palette with `oceanlab-seafloor` where bathymetry panels included

## Style file

Prefer shared L&O style from `oceanlab-seafloor` when combining skills:

```python
# oceanlab-seafloor: styles/oceanlab-lo.mplstyle
# physocean: may use same or oceanlab-jpo with figsize override to 3.5 in
```

figsize key: `lo_single` = (3.5, 2.8) in `api.md`.

## Caption

- ASLO data policy: source data availability
- Limnological + oceanographic audience — define acronyms once

## Related

- `oceanlab-seafloor/references/journal-profiles/aslo-lo.md`
- `cruise-composite-style.md`
