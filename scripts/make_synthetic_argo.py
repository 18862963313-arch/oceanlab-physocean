#!/usr/bin/env python3
"""Create a small synthetic Argo-like NetCDF for offline demos (no network)."""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import xarray as xr


def make_synthetic(out: Path, n_profiles: int = 8, n_levels: int = 40) -> Path:
    rng = np.random.default_rng(42)
    pres = np.linspace(5, 800, n_levels)
    profiles = []

    for i in range(n_profiles):
        lat = 25.5 + rng.uniform(0, 4.5)
        lon = 130.5 + rng.uniform(0, 4.5)
        temp = 24 - 0.02 * pres + rng.normal(0, 0.05, n_levels)
        psal = 34.2 + 0.001 * pres + rng.normal(0, 0.02, n_levels)
        profiles.append(
            {
                "platform_number": 6900000 + i,
                "cycle_number": 10 + i,
                "latitude": lat,
                "longitude": lon,
                "PRES": pres,
                "TEMP": temp,
                "PSAL": psal,
                "PRES_QC": np.ones(n_levels, dtype=np.int8),
                "TEMP_QC": np.ones(n_levels, dtype=np.int8),
                "PSAL_QC": np.ones(n_levels, dtype=np.int8),
            }
        )

    ds = xr.Dataset(
        {
            "PRES": (("N_PROF", "N_LEVELS"), [p["PRES"] for p in profiles]),
            "TEMP": (("N_PROF", "N_LEVELS"), [p["TEMP"] for p in profiles]),
            "PSAL": (("N_PROF", "N_LEVELS"), [p["PSAL"] for p in profiles]),
            "PRES_QC": (("N_PROF", "N_LEVELS"), [p["PRES_QC"] for p in profiles]),
            "TEMP_QC": (("N_PROF", "N_LEVELS"), [p["TEMP_QC"] for p in profiles]),
            "PSAL_QC": (("N_PROF", "N_LEVELS"), [p["PSAL_QC"] for p in profiles]),
        },
        coords={
            "platform_number": ("N_PROF", [p["platform_number"] for p in profiles]),
            "cycle_number": ("N_PROF", [p["cycle_number"] for p in profiles]),
            "latitude": ("N_PROF", [p["latitude"] for p in profiles]),
            "longitude": ("N_PROF", [p["longitude"] for p in profiles]),
        },
        attrs={
            "title": "Synthetic Argo-like profiles for oceanlab-physocean offline demo",
            "source": "synthetic — NOT for publication without relabeling",
            "region": "25-30N, 130-135E (approximate)",
        },
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    ds.to_netcdf(out)
    return out


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument(
        "--out",
        type=Path,
        default=Path("demo-data/synthetic_cruise/argo_like_synthetic.nc"),
    )
    args = p.parse_args()
    path = make_synthetic(args.out)
    print(f"Wrote {path} ({path.stat().st_size / 1024:.1f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
