# OceanLab physocean — Argo demo output

Generated: 2026-05-28 03:22 UTC

## Obs-contract (summary)

- Observation type: Argo profiling float (CTD-like T/S/P)
- Region & dates: 25.0–30.0°N, 130.0–135.0°E, 2020-01-01 to 2023-12-31
- Depth convention: pressure positive down (dbar)
- Temperature: in situ T → Conservative Temperature via gsw
- Salinity: Practical Salinity → Absolute Salinity via gsw
- Density: TEOS-10 σ₀ via gsw
- QC policy: QC=1 only (default)
- Data source mode: user-supplied

## Figure-contract (summary)

- Core conclusion: Water-mass structure in the demo box from Argo θ–S and a representative profile
- Target journal/profile: jpo-ams
- Panels: θ–S with σ₀ contours; CT/SA/σ₀ vs pressure

## Dataset citation

Dataset: Argo GDAC (Ifremer ERDDAP ArgoFloats) — or synthetic fallback
Provider: Ifremer / Argo GDAC
Access URL / API: https://erddap.ifremer.fr/erddap/tabledap/ArgoFloats
Retrieval date: 2026-05-28
Spatial/temporal subset: 130.0–135.0°E, 25.0–30.0°N, 2020-01-01 to 2023-12-31
Input file: `demo-data/argo_nwpacific_subset.nc`
License / terms: https://doi.org/10.17882/42182
Limitation note: Argo floats; irregular spacing; not ship CTD.

## Figures

- `demo-run/figures/argo_ts_diagram.svg`
- `demo-run/figures/argo_ts_diagram.pdf`
- `demo-run/figures/argo_ctd_profile.svg`
- `demo-run/figures/argo_ctd_profile.pdf`

## Caption draft

θ–S diagram (Conservative Temperature vs Absolute Salinity) with σ₀ isopycnals (kg m⁻³)
for Argo profiling floats in the study region. Right: representative float profile of
CT, SA, and σ₀ versus pressure (dbar). TEOS-10 via gsw; QC flag 1 only.
