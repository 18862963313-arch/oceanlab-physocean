# Journal Profile — jgr-oceans

*Journal of Geophysical Research: Oceans* (AGU)

## When to use

User targets JGR-Oceans or AGU family; process-oriented oceanography with geographic context.

## Figure specifications

| Item | Value |
|------|-------|
| Single column | ~3.3 in (85 mm) |
| Double column | ~7.0 in (178 mm) |
| Font | Sans-serif; editable text in PDF |
| Depth | y positive **down** |
| Export | PDF with embedded fonts (`pdf.fonttype=42`); SVG for revision |

## Typical figure mix

- Cruise composite: **map (figure skill) + section hero + θ–S validation**
- Geographic bathymetry context encouraged — coordinate with `oceanlab-seafloor`
- Avoid rainbow colormaps (AGU accessibility guidance)

## Caption expectations

- Data availability statement alignment (AGU policy)
- Instrument + dataset DOI when using open data (Argo, WOD, CCHDO)
- Processing: interpolation, gsw version if non-obvious

## Style

Same base as JPO: `styles/oceanlab-jpo.mplstyle` with AGU size checks.

## Related

- `jpo-ams.md` — default sibling profile
- `cruise-composite-style.md` — preferred archetype
