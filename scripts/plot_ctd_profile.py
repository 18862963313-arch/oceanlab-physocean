#!/usr/bin/env python3
"""
CTD-style profile triplet: CT, SA, σ₀ vs pressure (depth down).

Usage:
  python plot_ctd_profile.py --nc demo-data/argo_subset.nc --out demo-run/figures/argo_profile
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import matplotlib.pyplot as plt

from derived_gsw import compute_profile
from load_obs import load_argo_profiles
from plot_utils import FIG_SIZES, apply_jpo_style, save_pub, skill_root


def plot_ctd_profile(
    nc_path: Path,
    out_base: Path,
    *,
    profile_index: int = 0,
    qc_good_only: bool = True,
) -> list[str]:
    profiles = load_argo_profiles(nc_path, qc_good_only=qc_good_only)
    idx = min(profile_index, len(profiles) - 1)
    prof = compute_profile(profiles[idx])

    style = skill_root() / "styles" / "oceanlab-jpo.mplstyle"
    apply_jpo_style(style if style.exists() else None)
    fig, axes = plt.subplots(1, 3, figsize=(FIG_SIZES["jpo_single"][0] * 2.4, FIG_SIZES["jpo_single_tall"][1]))

    panels = [
        (axes[0], prof.ct, "Conservative Temperature (°C)", "#1A6B8A"),
        (axes[1], prof.sa, "Absolute Salinity (g kg$^{-1}$)", "#16A085"),
        (axes[2], prof.sigma0, r"$\sigma_0$ (kg m$^{-3}$)", "#C0392B"),
    ]
    for ax, values, xlabel, color in panels:
        ax.plot(values, prof.pres, color=color, linewidth=1.0)
        ax.set_xlabel(xlabel)
        ax.set_ylabel("Pressure (dbar)")
        ax.invert_yaxis()
        ax.set_ylim(prof.pres.max(), 0)

    fig.suptitle(
        f"Argo profile {int(prof.platform_number)} "
        f"({prof.latitude:.2f}°N, {prof.longitude:.2f}°E)",
        fontsize=8,
        x=0.02,
        ha="left",
    )
    fig.tight_layout()

    saved = save_pub(fig, out_base)
    return saved


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Plot Argo CTD-style profile panels")
    p.add_argument("--nc", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--profile-index", type=int, default=0)
    p.add_argument("--keep-bad-qc", action="store_true")
    return p.parse_args()


def main() -> int:
    args = parse_args()
    saved = plot_ctd_profile(
        args.nc,
        args.out,
        profile_index=args.profile_index,
        qc_good_only=not args.keep_bad_qc,
    )
    for path in saved:
        print(f"Saved {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
