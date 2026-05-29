"""Load Argo-like NetCDF into normalized profile records."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np
import xarray as xr


@dataclass
class ArgoProfile:
    platform_number: int | float
    cycle_number: int | float
    latitude: float
    longitude: float
    pres: np.ndarray  # dbar
    temp: np.ndarray  # in situ °C
    psal: np.ndarray  # PSU
    time: str | None = None


VAR_ALIASES = {
    "pres": ("pres", "PRES", "pressure"),
    "temp": ("temp", "TEMP", "temperature"),
    "psal": ("psal", "PSAL", "salinity"),
    "pres_qc": ("pres_qc", "PRES_QC"),
    "temp_qc": ("temp_qc", "TEMP_QC"),
    "psal_qc": ("psal_qc", "PSAL_QC"),
    "latitude": ("latitude", "LATITUDE"),
    "longitude": ("longitude", "LONGITUDE"),
    "platform_number": ("platform_number", "PLATFORM_NUMBER"),
    "cycle_number": ("cycle_number", "CYCLE_NUMBER"),
    "time": ("time", "TIME"),
}


def _pick_var(ds: xr.Dataset, key: str) -> xr.DataArray | None:
    for name in VAR_ALIASES[key]:
        if name in ds:
            return ds[name]
        if name.upper() in ds:
            return ds[name.upper()]
        if name.lower() in ds:
            return ds[name.lower()]
    return None


def _require_var(ds: xr.Dataset, key: str) -> xr.DataArray:
    var = _pick_var(ds, key)
    if var is None:
        raise ValueError(f"Missing required variable for {key}; dims={dict(ds.dims)}")
    return var


def _normalize_qc_values(qc: np.ndarray) -> np.ndarray:
    flat = np.asarray(qc).ravel()
    cleaned = [str(v).strip().strip("'\"") for v in flat]
    return np.asarray(cleaned, dtype=str).reshape(np.asarray(qc).shape)


def _good_qc(values: np.ndarray, qc: np.ndarray | None, good: set[int | str]) -> np.ndarray:
    if qc is None:
        return np.ones(values.shape, dtype=bool)
    qc_arr = _normalize_qc_values(np.asarray(qc))
    good_str = {str(g) for g in good}
    if qc_arr.dtype.kind in ("U", "S") or qc_arr.dtype == object:
        return np.isin(qc_arr, list(good_str))
    good_nums = [g for g in good if isinstance(g, (int, float, np.integer, np.floating))]
    if not good_nums:
        good_nums = [1]
    return np.isin(qc_arr.astype(float), good_nums)


def _mask_profile(
    pres: np.ndarray,
    temp: np.ndarray,
    psal: np.ndarray,
    pres_qc: np.ndarray | None,
    temp_qc: np.ndarray | None,
    psal_qc: np.ndarray | None,
    qc_good_only: bool,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    valid = np.isfinite(pres) & np.isfinite(temp) & np.isfinite(psal)
    if qc_good_only:
        good = {1, "1"}
        valid &= _good_qc(temp, temp_qc, good)
        valid &= _good_qc(psal, psal_qc, good)
        valid &= _good_qc(pres, pres_qc, good)
    if not np.any(valid):
        return pres[:0], temp[:0], psal[:0]
    order = np.argsort(pres[valid])
    p = pres[valid][order]
    t = temp[valid][order]
    s = psal[valid][order]
    return p, t, s


def _profiles_from_grid(ds: xr.Dataset, qc_good_only: bool) -> list[ArgoProfile]:
    profiles: list[ArgoProfile] = []
    n_prof = ds.sizes.get("N_PROF", 0)
    pres_da = _require_var(ds, "pres")
    temp_da = _require_var(ds, "temp")
    psal_da = _require_var(ds, "psal")
    pres_qc_da = _pick_var(ds, "pres_qc")
    temp_qc_da = _pick_var(ds, "temp_qc")
    psal_qc_da = _pick_var(ds, "psal_qc")
    plat = _require_var(ds, "platform_number")
    cycle = _require_var(ds, "cycle_number")
    lat = _require_var(ds, "latitude")
    lon = _require_var(ds, "longitude")

    for i in range(n_prof):
        pres = pres_da.isel(N_PROF=i).values.astype(float)
        temp = temp_da.isel(N_PROF=i).values.astype(float)
        psal = psal_da.isel(N_PROF=i).values.astype(float)
        pres_qc = pres_qc_da.isel(N_PROF=i).values if pres_qc_da is not None else None
        temp_qc = temp_qc_da.isel(N_PROF=i).values if temp_qc_da is not None else None
        psal_qc = psal_qc_da.isel(N_PROF=i).values if psal_qc_da is not None else None
        pres, temp, psal = _mask_profile(pres, temp, psal, pres_qc, temp_qc, psal_qc, qc_good_only)
        if pres.size < 3:
            continue
        profiles.append(
            ArgoProfile(
                platform_number=float(plat.isel(N_PROF=i).values),
                cycle_number=float(cycle.isel(N_PROF=i).values),
                latitude=float(lat.isel(N_PROF=i).values),
                longitude=float(lon.isel(N_PROF=i).values),
                pres=pres,
                temp=temp,
                psal=psal,
            )
        )
    return profiles


def _profile_keys(platform: np.ndarray, cycle: np.ndarray) -> np.ndarray:
    plat = np.asarray(platform, dtype=str)
    cyc = np.asarray(cycle, dtype=str)
    return np.char.add(np.char.add(plat, "::"), cyc)


def _profiles_from_table(ds: xr.Dataset, qc_good_only: bool) -> list[ArgoProfile]:
    pres = _require_var(ds, "pres").values.astype(float)
    temp = _require_var(ds, "temp").values.astype(float)
    psal = _require_var(ds, "psal").values.astype(float)
    lat = _require_var(ds, "latitude").values.astype(float)
    lon = _require_var(ds, "longitude").values.astype(float)
    platform = _require_var(ds, "platform_number").values
    cycle = _require_var(ds, "cycle_number").values
    pres_qc_da = _pick_var(ds, "pres_qc")
    temp_qc_da = _pick_var(ds, "temp_qc")
    psal_qc_da = _pick_var(ds, "psal_qc")
    pres_qc = pres_qc_da.values if pres_qc_da is not None else None
    temp_qc = temp_qc_da.values if temp_qc_da is not None else None
    psal_qc = psal_qc_da.values if psal_qc_da is not None else None

    profiles: list[ArgoProfile] = []
    keys = _profile_keys(platform, cycle)
    for key in np.unique(keys):
        idx = keys == key
        p, t, s = _mask_profile(
            pres[idx],
            temp[idx],
            psal[idx],
            pres_qc[idx] if pres_qc is not None else None,
            temp_qc[idx] if temp_qc is not None else None,
            psal_qc[idx] if psal_qc is not None else None,
            qc_good_only,
        )
        if p.size < 3:
            continue
        plat_val = platform[idx][0]
        cyc_val = cycle[idx][0]
        try:
            plat_num = float(plat_val)
        except (TypeError, ValueError):
            plat_num = float(str(plat_val))
        profiles.append(
            ArgoProfile(
                platform_number=plat_num,
                cycle_number=float(cyc_val),
                latitude=float(np.nanmedian(lat[idx])),
                longitude=float(np.nanmedian(lon[idx])),
                pres=p,
                temp=t,
                psal=s,
            )
        )
    return profiles


def load_argo_profiles(nc_path: str | Path, qc_good_only: bool = True) -> list[ArgoProfile]:
    path = Path(nc_path)
    if not path.exists():
        raise FileNotFoundError(path)
    with xr.open_dataset(path) as ds:
        if "N_PROF" in ds.dims and "N_LEVELS" in ds.dims:
            profiles = _profiles_from_grid(ds, qc_good_only)
        else:
            profiles = _profiles_from_table(ds, qc_good_only)
    if not profiles:
        raise ValueError(f"No usable profiles in {path}")
    return profiles
