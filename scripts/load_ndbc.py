"""Load NDBC standard meteorological buoy files (Tier A/B)."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

import gzip
import numpy as np


@dataclass
class NdbcRecord:
    time: np.ndarray  # datetime64[ns]
    wdir_deg: np.ndarray  # from, degrees
    wspd_ms: np.ndarray
    wvht_m: np.ndarray | None = None
    mwd_deg: np.ndarray | None = None  # wave direction
    pres_hpa: np.ndarray | None = None


MISSING = {99.0, 999.0, 9999.0}


def _parse_float(token: str) -> float:
    try:
        val = float(token)
    except ValueError:
        return np.nan
    return np.nan if val in MISSING else val


def load_ndbc_stdmet(path: str | Path) -> NdbcRecord:
    p = Path(path)
    opener = gzip.open if p.suffix == ".gz" else open
    times: list[np.datetime64] = []
    wdir: list[float] = []
    wspd: list[float] = []
    wvht: list[float] = []
    mwd: list[float] = []
    pres: list[float] = []

    with opener(p, "rt", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if not line.strip() or line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) < 8:
                continue
            yy, mo, dy, hr, mn = map(int, parts[:5])
            dt = datetime(yy, mo, dy, hr, mn, tzinfo=timezone.utc)
            wd = _parse_float(parts[5])
            ws = _parse_float(parts[6])
            wh = _parse_float(parts[8]) if len(parts) > 8 else np.nan
            mw = _parse_float(parts[11]) if len(parts) > 11 else np.nan
            pr = _parse_float(parts[12]) if len(parts) > 12 else np.nan
            if not np.isfinite(wd) or not np.isfinite(ws):
                continue
            times.append(np.datetime64(dt.replace(tzinfo=None)))
            wdir.append(wd)
            wspd.append(ws)
            wvht.append(wh)
            mwd.append(mw)
            pres.append(pr)

    if not times:
        raise ValueError(f"No usable rows in NDBC file {p}")

    return NdbcRecord(
        time=np.asarray(times),
        wdir_deg=np.asarray(wdir),
        wspd_ms=np.asarray(wspd),
        wvht_m=np.asarray(wvht),
        mwd_deg=np.asarray(mwd),
        pres_hpa=np.asarray(pres),
    )


def wind_uv_from_ndbc(wdir_from_deg: np.ndarray, wspd_ms: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Meteorological 'from' direction → east/north components (m s⁻¹)."""
    rad = np.deg2rad(wdir_from_deg)
    u = -wspd_ms * np.sin(rad)
    v = -wspd_ms * np.cos(rad)
    return u, v
