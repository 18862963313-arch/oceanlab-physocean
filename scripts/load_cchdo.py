"""Load CCHDO GO-SHIP CF NetCDF profiles (Tier B)."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np
import xarray as xr


@dataclass
class CchdoProfile:
    expocode: str
    station: float
    latitude: float
    longitude: float
    pressure: np.ndarray  # dbar
    temperature: np.ndarray  # °C in situ
    salinity: np.ndarray  # PSU
    oxygen: np.ndarray | None = None  # µmol/kg
    time: str | None = None


def _good_qc(values: np.ndarray, qc: np.ndarray | None, good: set[int | str] = frozenset({1, 2, 3, "1", "2", "3"})) -> np.ndarray:
    valid = np.isfinite(values)
    if qc is None:
        return valid
    qc_arr = np.asarray(qc)
    # CCHDO/WOD often store QC as float32 (2.0, 3.0)
    if np.issubdtype(qc_arr.dtype, np.floating):
        good_nums = {float(g) for g in good if str(g).replace(".", "", 1).isdigit()}
        return valid & np.isin(qc_arr.astype(float), list(good_nums))
    qc_str = np.array([str(v).strip().strip("'\"").split(".")[0] if str(v) != "nan" else "nan" for v in qc_arr.ravel()])
    qc_str = qc_str.reshape(qc_arr.shape)
    good_str = {str(g).split(".")[0] for g in good}
    return valid & np.isin(qc_str, list(good_str))


def load_cchdo_profiles(nc_path: str | Path, expocode: str | None = None) -> list[CchdoProfile]:
    path = Path(nc_path)
    if not path.exists():
        raise FileNotFoundError(path)
    profiles: list[CchdoProfile] = []
    with xr.open_dataset(path) as ds:
        code = str(expocode or ds.attrs.get("expocode", ds.attrs.get("EXPOCODE", "unknown")))
        n_prof = ds.sizes.get("N_PROF", 0)
        for i in range(n_prof):
            pres = ds["pressure"].isel(N_PROF=i).values.astype(float)
            temp = ds["ctd_temperature"].isel(N_PROF=i).values.astype(float)
            sal = ds["ctd_salinity"].isel(N_PROF=i).values.astype(float)
            temp_qc = ds["ctd_temperature_qc"].isel(N_PROF=i).values if "ctd_temperature_qc" in ds else None
            sal_qc = ds["ctd_salinity_qc"].isel(N_PROF=i).values if "ctd_salinity_qc" in ds else None
            pres_qc = ds["pressure_qc"].isel(N_PROF=i).values if "pressure_qc" in ds else None
            valid = _good_qc(temp, temp_qc) & _good_qc(sal, sal_qc) & _good_qc(pres, pres_qc)
            if not np.any(valid):
                continue
            order = np.argsort(pres[valid])
            p = pres[valid][order]
            t = temp[valid][order]
            s = sal[valid][order]
            o2 = None
            if "ctd_oxygen" in ds:
                ox = ds["ctd_oxygen"].isel(N_PROF=i).values.astype(float)
                ox_qc = ds["ctd_oxygen_qc"].isel(N_PROF=i).values if "ctd_oxygen_qc" in ds else None
                ox_ok = _good_qc(ox, ox_qc) & valid
                if np.any(ox_ok):
                    o2 = ox[valid][order]
                    # align length: oxygen may be sparse; interpolate onto p grid
                    ox_src = ox[ox_ok]
                    p_src = pres[ox_ok]
                    if ox_src.size >= 2:
                        o2 = np.interp(p, p_src, ox_src, left=np.nan, right=np.nan)
            station = float(ds["station"].isel(N_PROF=i).values) if "station" in ds else float(i)
            lat = float(ds["latitude"].isel(N_PROF=i).values)
            lon = float(ds["longitude"].isel(N_PROF=i).values)
            profiles.append(
                CchdoProfile(
                    expocode=code,
                    station=station,
                    latitude=lat,
                    longitude=lon,
                    pressure=p,
                    temperature=t,
                    salinity=s,
                    oxygen=o2,
                )
            )
    if not profiles:
        raise ValueError(f"No usable CCHDO profiles in {path}")
    return profiles
