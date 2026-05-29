# Meteorology — Buoy (Tier A/B) & Reanalysis (Tier C)

**Use for:** `met-timeseries` panels; surface forcing context on cruise composites.

## Tier A/B — NDBC buoys (in-situ)

| Resource | URL |
|----------|-----|
| NDBC | https://www.ndbc.noaa.gov/ |
| ERDDAP dataset | `cwwcNDBCMet` on CoastWatch ERDDAP |

Example ERDDAP subset (verify station ID):

```
https://coastwatch.pfeg.noaa.gov/erddap/tabledap/cwwcNDBCMet.csv?
  time,station,longitude,latitude,WD,WSPD,GST,PRES,ATMP,WTMP
  &station="41001"
  &time>=2023-01-01T00:00:00Z&time<=2023-12-31T23:59:59Z
```

**Planned script:** `scripts/download_ndbc_met.py` (station + date range → CSV)

**Caption:** NDBC buoy ID, sensor height, UTC time.

## Tier B — TAO / PIRATA / IOOS

| Resource | ERDDAP |
|----------|--------|
| IOOS ERDDAP | https://erddap.ioos.us/erddap/index.html |
| PMEL TAO | search `pmelTao` datasets |

Use for equatorial / regional met-ocean context — not global default.

## Tier C — ERA5 reanalysis (NOT in-situ)

| Resource | URL |
|----------|-----|
| Copernicus CDS | https://cds.climate.copernicus.eu/ |

Requires **CDS API key** (`cdsapi` Python package). Variables: 10 m wind, 2 m temperature, MSL pressure, precipitation.

**Mandatory labeling in figure caption and obs-contract:**

> ERA5 reanalysis (Copernicus CDS); not direct measurement.

Do **not** present ERA5 as buoy observations.

## User intake

| Question | Options |
|----------|---------|
| Data type | Buoy (in-situ) / ERA5 (reanalysis) / user CSV |
| Station or lat/lon box | NDBC ID or coordinates |
| Time range | ISO dates, timezone UTC |
| Variables | wind speed, air T, SLP, SST |

## Sync with CTD cruise

If user merges met + CTD:

- Require overlapping timestamps or state **no temporal colocation**
- Do not imply co-located air-sea flux without flux product

## Citations

- NDBC: https://www.ndbc.noaa.gov/docs/ndbc_web_data_guide.pdf  
- ERA5: Hersbach et al. (2023) ERA5 hourly data, Copernicus Climate Change Service
