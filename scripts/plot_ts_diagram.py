#!/usr/bin/env python3
"""
θ-S (CT-SA) diagram with σ₀ contours — JPO single-column export.

Usage:
  python plot_ts_diagram.py --nc demo-data/argo_subset.nc --out demo-run/figures/argo_ts
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import matplotlib.pyplot as plt
import numpy as np

from derived_gsw import compute_profiles, sigma0_grid
from load_obs import load_argo_profiles
from plot_utils import FIG_SIZES, apply_jpo_style, save_pub, skill_root


def plot_ts_diagram(
    nc_path: Path,
    out_base: Path,
    *,
    max_profiles: int = 12,
    qc_good_only: bool = True,
) -> list[str]:
    profiles = load_argo_profiles(nc_path, qc_good_only=qc_good_only)
    gsw_profiles = compute_profiles(profiles[:max_profiles])

    sa_all = np.concatenate([p.sa for p in gsw_profiles])
    ct_all = np.concatenate([p.ct for p in gsw_profiles])
    pad_sa = 0.05
    pad_ct = 0.15
    sa_min, sa_max = float(np.nanmin(sa_all) - pad_sa), float(np.nanmax(sa_all) + pad_sa)
    ct_min, ct_max = float(np.nanmin(ct_all) - pad_ct), float(np.nanmax(ct_all) + pad_ct)

    SA, CT, SIG = sigma0_grid(sa_min, sa_max, ct_min, ct_max)
    levels = np.arange(22, 28.5, 0.5)

    style = skill_root() / "styles" / "oceanlab-jpo.mplstyle"
    apply_jpo_style(style if style.exists() else None)
    fig, ax = plt.subplots(figsize=FIG_SIZES["jpo_single"])

    cs = ax.contour(SA, CT, SIG, levels=levels, colors="#888888", linewidths=0.6)
    ax.clabel(cs, fmt="%g", fontsize=6, inline=True)

    colors = plt.rcParams["axes.prop_cycle"].by_key()["color"]
    for i, prof in enumerate(gsw_profiles):
        ax.plot(prof.sa, prof.ct, color=colors[i % len(colors)], linewidth=0.9, alpha=0.85)

    ax.set_xlabel("Absolute Salinity (g kg$^{-1}$)")
    ax.set_ylabel("Conservative Temperature (°C)")
    ax.set_title(r"Argo $\theta$–S ($\sigma_0$ contours)", fontsize=8, loc="left")
    ax.set_xlim(sa_min, sa_max)
    ax.set_ylim(ct_min, ct_max)

    saved = save_pub(fig, out_base)
    return saved


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Plot Argo θ-S diagram with σ₀ contours")
    p.add_argument("--nc", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True, help="Output base path without suffix")
    p.add_argument("--max-profiles", type=int, default=12)
    p.add_argument("--keep-bad-qc", action="store_true")
    return p.parse_args()


def main() -> int:
    args = parse_args()
    saved = plot_ts_diagram(
        args.nc,
        args.out,
        max_profiles=args.max_profiles,
        qc_good_only=not args.keep_bad_qc,
    )
    for path in saved:
        print(f"Saved {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
