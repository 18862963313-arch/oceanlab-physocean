# ADCP & Mooring — Phase 2 (Tier B)

**Status:** documented for roadmap; **not MVP scripted**.

## ADCP (current profiles)

| Source | Access |
|--------|--------|
| NCEI archive | https://www.ncei.noaa.gov/ (search "ADCP") |
| Project-specific | User-provided NetCDF (CF conventions) |

**Figure types (Phase 2):** velocity section, stick plot, depth-mean time series.

**Variables:** u, v, w (m/s); depth (m); quality flags.

## Mooring T/S

| Program | URL |
|---------|-----|
| TAO | https://www.pmel.noaa.gov/tao/ |
| PIRATA | https://www.pirata.org/ |
| CMEMS in-situ | Copernicus Marine (account may be required) |

ERDDAP mirrors exist for some products — treat as Tier B until scripted.

## User intake (when Phase 2 live)

- Instrument type: hull-mounted / lowered ADCP / mooring  
- Bin mapping, blanking distance, magnetic variation corrected?  
- Depth reference (transducer depth)

## MVP stance

If user requests ADCP in Phase 1:

> ADCP plotting is Phase 2. Provide CSV/NetCDF and we plot from user file using generic `load_obs.py`, or use Argo/WOD for CTD demo.
