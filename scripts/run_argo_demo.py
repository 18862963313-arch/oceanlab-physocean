#!/usr/bin/env python3
"""
End-to-end Argo demo: download (or fallback) → θ-S + CTD profile figures → output.md

Usage:
  python run_argo_demo.py
  python run_argo_demo.py --nc path/to/existing.nc --skip-download
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
DEFAULT_NC = ROOT / "demo-data" / "argo_nwpacific_subset.nc"
SYNTH_NC = ROOT / "demo-data" / "synthetic_cruise" / "argo_like_synthetic.nc"
DEFAULT_OUT = ROOT / "demo-run" / "figures"


def run_py(script: str, args: list[str]) -> None:
    cmd = [sys.executable, str(SCRIPTS / script), *args]
    print("$", " ".join(cmd))
    subprocess.run(cmd, check=True)


def ensure_data(
    nc_path: Path,
    *,
    west: float,
    east: float,
    south: float,
    north: float,
    start: str,
    end: str,
    skip_download: bool,
    allow_synthetic: bool,
) -> tuple[Path, str]:
    if skip_download and nc_path.exists():
        return nc_path, "user-supplied"

    if not skip_download:
        try:
            run_py(
                "download_argo_box.py",
                [
                    "--west", str(west),
                    "--east", str(east),
                    "--south", str(south),
                    "--north", str(north),
                    "--start", start,
                    "--end", end,
                    "--out", str(nc_path),
                    "--method", "auto",
                    "--timeout", "180",
                ],
            )
            if nc_path.exists() and nc_path.stat().st_size > 1024:
                return nc_path, "argo-erddap"
        except subprocess.CalledProcessError:
            print("WARN: Argo download failed; trying synthetic fallback.", file=sys.stderr)

    if allow_synthetic:
        run_py("make_synthetic_argo.py", ["--out", str(SYNTH_NC)])
        return SYNTH_NC, "synthetic-fallback"

    raise SystemExit("No Argo data available. Provide --nc or enable --allow-synthetic.")


def write_output_md(
    out_dir: Path,
    nc_path: Path,
    data_source: str,
    figures: list[str],
    bbox: tuple[float, float, float, float],
    dates: tuple[str, str],
) -> Path:
    west, east, south, north = bbox
    start, end = dates
    synthetic_note = (
        "**Limitation:** Synthetic demo data — not for publication.\n"
        if data_source == "synthetic-fallback"
        else ""
    )
    try:
        input_file = str(nc_path.relative_to(ROOT))
    except ValueError:
        input_file = str(nc_path)
    text = f"""# OceanLab physocean — Argo demo output

Generated: {datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")}

## Obs-contract (summary)

- Observation type: Argo profiling float (CTD-like T/S/P)
- Region & dates: {south}–{north}°N, {west}–{east}°E, {start} to {end}
- Depth convention: pressure positive down (dbar)
- Temperature: in situ T → Conservative Temperature via gsw
- Salinity: Practical Salinity → Absolute Salinity via gsw
- Density: TEOS-10 σ₀ via gsw
- QC policy: QC=1 only (default)
- Data source mode: {data_source}

## Figure-contract (summary)

- Core conclusion: Water-mass structure in the demo box from Argo θ–S and a representative profile
- Target journal/profile: jpo-ams
- Panels: θ–S with σ₀ contours; CT/SA/σ₀ vs pressure

## Dataset citation

Dataset: Argo GDAC (Ifremer ERDDAP ArgoFloats) — or synthetic fallback
Provider: Ifremer / Argo GDAC
Access URL / API: https://erddap.ifremer.fr/erddap/tabledap/ArgoFloats
Retrieval date: {datetime.now(timezone.utc).strftime("%Y-%m-%d")}
Spatial/temporal subset: {west}–{east}°E, {south}–{north}°N, {start} to {end}
Input file: `{input_file}`
License / terms: https://doi.org/10.17882/42182
Limitation note: Argo floats; irregular spacing; not ship CTD.
{synthetic_note}
## Figures

"""
    for fig in figures:
        text += f"- `{fig}`\n"

    text += """
## Caption draft

θ–S diagram (Conservative Temperature vs Absolute Salinity) with σ₀ isopycnals (kg m⁻³)
for Argo profiling floats in the study region. Right: representative float profile of
CT, SA, and σ₀ versus pressure (dbar). TEOS-10 via gsw; QC flag 1 only.
"""
    out_path = out_dir / "output.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    return out_path


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Argo download + plot demo pipeline")
    p.add_argument("--nc", type=Path, default=DEFAULT_NC)
    p.add_argument("--out-dir", type=Path, default=DEFAULT_OUT)
    p.add_argument("--west", type=float, default=130.0)
    p.add_argument("--east", type=float, default=135.0)
    p.add_argument("--south", type=float, default=25.0)
    p.add_argument("--north", type=float, default=30.0)
    p.add_argument("--start", default="2020-01-01")
    p.add_argument("--end", default="2023-12-31")
    p.add_argument("--skip-download", action="store_true")
    p.add_argument("--no-synthetic", action="store_true")
    return p.parse_args()


def main() -> int:
    args = parse_args()
    nc_path, source = ensure_data(
        args.nc,
        west=args.west,
        east=args.east,
        south=args.south,
        north=args.north,
        start=args.start,
        end=args.end,
        skip_download=args.skip_download,
        allow_synthetic=not args.no_synthetic,
    )
    print(f"Using data: {nc_path} ({source})")

    ts_base = args.out_dir / "argo_ts_diagram"
    prof_base = args.out_dir / "argo_ctd_profile"
    figures: list[str] = []
    figures.extend(run_py_and_collect("plot_ts_diagram.py", ["--nc", str(nc_path), "--out", str(ts_base)]))
    figures.extend(
        run_py_and_collect("plot_ctd_profile.py", ["--nc", str(nc_path), "--out", str(prof_base)])
    )

    md = write_output_md(
        args.out_dir,
        nc_path,
        source,
        figures,
        (args.west, args.east, args.south, args.north),
        (args.start, args.end),
    )
    print(f"Wrote {md}")
    return 0


def run_py_and_collect(script: str, args: list[str]) -> list[str]:
    run_py(script, args)
    out = Path(args[args.index("--out") + 1])
    return [str(out.with_suffix(".svg")), str(out.with_suffix(".pdf"))]


if __name__ == "__main__":
    raise SystemExit(main())
