#!/usr/bin/env python3
"""Download authoritative open datasets for atlas-gallery (skip if cached)."""

from __future__ import annotations

import argparse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "demo-data"

SOURCES = {
    "argo": {
        "url": None,  # use download_argo_box.py
        "dest": DEMO / "argo_nwpacific_subset.nc",
        "doc": "references/data-sources/argo-erddap.md",
    },
    "cchdo_p18": {
        "url": "https://cchdo.ucsd.edu/data/42300/33RO20161119_ctd.nc",
        "dest": DEMO / "goship_p18_33RO20161119_ctd.nc",
        "doc": "references/data-sources/goship-pangaea.md",
    },
    "ndbc_46012": {
        "url": "https://www.ndbc.noaa.gov/data/historical/stdmet/46012h2023.txt.gz",
        "dest": DEMO / "ndbc_46012_2023.txt.gz",
        "doc": "references/data-sources/met-buoy-era5.md",
    },
}


def download(url: str, dest: Path, timeout: int = 600) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "oceanlab-physocean/0.1"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = resp.read()
    dest.write_bytes(data)
    meta = dest.with_suffix(dest.suffix + ".meta.txt")
    meta.write_text(
        f"Retrieval date: {datetime.now(timezone.utc).date().isoformat()}\n"
        f"URL: {url}\n",
        encoding="utf-8",
    )
    return dest


def main() -> int:
    ap = argparse.ArgumentParser(description="Download atlas gallery datasets")
    ap.add_argument("--force", action="store_true", help="Re-download even if file exists")
    ap.add_argument("--only", choices=list(SOURCES.keys()), action="append")
    args = ap.parse_args()

    keys = args.only or list(SOURCES.keys())
    for key in keys:
        spec = SOURCES[key]
        dest: Path = spec["dest"]
        if key == "argo":
            if dest.exists() and not args.force:
                print(f"skip argo (exists): {dest}")
                continue
            from download_argo_box import main as argo_main  # type: ignore

            print("Downloading Argo via download_argo_box defaults...")
            raise SystemExit(argo_main())
        if dest.exists() and not args.force:
            print(f"skip {key}: {dest}")
            continue
        url = spec["url"]
        assert url
        print(f"Downloading {key} -> {dest}")
        download(url, dest)
        print(f"  OK {dest.stat().st_size} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
