#!/usr/bin/env python3
"""
Download an Argo float subset from Ifremer ERDDAP (Tier A open data).

Produces a local NetCDF for downstream physocean plotting (gsw, T-S, sections).

Usage:
  python download_argo_box.py \\
    --west 130 --east 135 --south 25 --north 30 \\
    --start 2020-01-01 --end 2023-12-31 \\
    --out demo-data/argo_nwpacific_subset.nc

  python download_argo_box.py ... --method auto
  python download_argo_box.py ... --method argopy

Requires network. On failure, see references/data-sources/argo-erddap.md for manual steps.
"""

from __future__ import annotations

import argparse
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ERDDAP_BASE = "https://erddap.ifremer.fr/erddap/tabledap/ArgoFloats"
DEFAULT_VARS = [
    "platform_number",
    "cycle_number",
    "time",
    "latitude",
    "longitude",
    "pres",
    "temp",
    "psal",
    "pres_qc",
    "temp_qc",
    "psal_qc",
]


def build_erddap_url(
    west: float,
    east: float,
    south: float,
    north: float,
    start: str,
    end: str,
    variables: list[str] | None = None,
    fmt: str = "nc",
) -> str:
    vars_ = variables or DEFAULT_VARS
    var_path = ",".join(vars_)
    # ERDDAP expects >= as %3E= (not %3E%3D) — urllib.urlencode encodes '=' incorrectly.
    constraints = [
        f"time%3E={start}T00:00:00Z",
        f"time%3C={end}T23:59:59Z",
        f"latitude%3E={south}",
        f"latitude%3C={north}",
        f"longitude%3E={west}",
        f"longitude%3C={east}",
    ]
    q = "&".join(constraints)
    return f"{ERDDAP_BASE}.{fmt}?{var_path}&{q}"


def download_erddap(url: str, dest: Path, timeout: int = 600) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "oceanlab-physocean/0.1"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = resp.read()
    except urllib.error.HTTPError as exc:
        body = exc.read().decode(errors="replace")[:800]
        raise RuntimeError(f"ERDDAP HTTP {exc.code}: {body}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"ERDDAP network error: {exc}") from exc

    if len(data) < 256:
        snippet = data.decode(errors="replace")
        if "error" in snippet.lower():
            raise RuntimeError(f"ERDDAP returned error payload: {snippet}")

    dest.write_bytes(data)
    return dest


def download_argopy(
    west: float,
    east: float,
    south: float,
    north: float,
    start: str,
    end: str,
    dest: Path,
    pres_max: float = 2000.0,
) -> Path:
    try:
        from argopy import DataFetcher
    except ImportError as exc:
        raise RuntimeError("argopy not installed; pip install argopy or use --method erddap") from exc

    fetcher = DataFetcher(src="erddap", ds="phy")
    ds = fetcher.region([west, east, south, north, 0, pres_max, start, end]).to_xarray()
    dest.parent.mkdir(parents=True, exist_ok=True)
    ds.to_netcdf(dest)
    return dest


def download_auto(
    west: float,
    east: float,
    south: float,
    north: float,
    start: str,
    end: str,
    dest: Path,
    timeout: int,
) -> str:
    errors: list[str] = []
    try:
        download_argopy(west, east, south, north, start, end, dest)
        return "argopy"
    except Exception as exc:  # noqa: BLE001 — collect and try next backend
        errors.append(f"argopy: {exc}")

    try:
        url = build_erddap_url(west, east, south, north, start, end)
        print(f"ERDDAP URL (truncated): {url[:120]}…")
        download_erddap(url, dest, timeout=timeout)
        return "erddap"
    except Exception as exc:  # noqa: BLE001
        errors.append(f"erddap: {exc}")

    raise RuntimeError("All download backends failed:\n" + "\n".join(errors))


def write_metadata_sidecar(out_nc: Path, args: argparse.Namespace, backend: str) -> Path:
    sidecar = out_nc.with_suffix(".meta.txt")
    lines = [
        "Dataset: Argo GDAC (Ifremer ERDDAP ArgoFloats)",
        "Provider: Ifremer / Argo GDAC",
        f"Access URL / API: {ERDDAP_BASE}",
        f"Download backend: {backend}",
        f"Retrieval date: {datetime.now(timezone.utc).strftime('%Y-%m-%d')}",
        (
            "Spatial/temporal subset: "
            f"{args.west}–{args.east}°E, {args.south}–{args.north}°N, "
            f"{args.start} to {args.end}"
        ),
        "Variables used: pres, temp, psal (+ QC flags when present)",
        "License / terms: Argo data — see https://doi.org/10.17882/42182",
        "Limitation note: Argo profiling floats; not ship CTD; irregular spacing.",
    ]
    sidecar.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return sidecar


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Download Argo subset (Ifremer ERDDAP)")
    p.add_argument("--west", type=float, required=True)
    p.add_argument("--east", type=float, required=True)
    p.add_argument("--south", type=float, required=True)
    p.add_argument("--north", type=float, required=True)
    p.add_argument("--start", required=True, help="ISO date YYYY-MM-DD")
    p.add_argument("--end", required=True, help="ISO date YYYY-MM-DD")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument(
        "--method",
        choices=("auto", "erddap", "argopy"),
        default="auto",
        help="Download backend (default: auto = argopy then erddap)",
    )
    p.add_argument("--timeout", type=int, default=600)
    return p.parse_args()


def main() -> int:
    args = parse_args()
    print(f"Region: {args.west}–{args.east}°E, {args.south}–{args.north}°N")
    print(f"Time: {args.start} to {args.end}")
    print(f"Method: {args.method}")
    print(f"Output: {args.out}")

    if args.method == "argopy":
        backend = "argopy"
        download_argopy(
            args.west, args.east, args.south, args.north, args.start, args.end, args.out
        )
    elif args.method == "erddap":
        backend = "erddap"
        url = build_erddap_url(
            args.west, args.east, args.south, args.north, args.start, args.end
        )
        print(f"ERDDAP URL (truncated): {url[:120]}…")
        download_erddap(url, args.out, timeout=args.timeout)
    else:
        backend = download_auto(
            args.west,
            args.east,
            args.south,
            args.north,
            args.start,
            args.end,
            args.out,
            args.timeout,
        )

    meta = write_metadata_sidecar(args.out, args, backend)
    size_kb = args.out.stat().st_size / 1024
    print(f"Saved {args.out} ({size_kb:.1f} KB) via {backend}")
    print(f"Citation sidecar: {meta}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except RuntimeError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        print("See references/data-sources/argo-erddap.md for manual fallback.", file=sys.stderr)
        raise SystemExit(1)
