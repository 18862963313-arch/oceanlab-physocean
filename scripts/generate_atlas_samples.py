#!/usr/bin/env python3
"""Generate atlas-gallery figures from authoritative open data sources (families A–L)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.gridspec as gridspec
import matplotlib.pyplot as plt
import numpy as np
import xarray as xr
from matplotlib import dates as mdates

from derived_gsw import compute_profile, compute_profiles, sigma0_grid
from load_cchdo import load_cchdo_profiles
from load_ndbc import load_ndbc_stdmet, wind_uv_from_ndbc
from load_obs import load_argo_profiles
from plot_utils import apply_jpo_style, skill_root

OUT = ROOT / "demo-run" / "atlas-gallery" / "figures"
MANIFEST = ROOT / "demo-run" / "atlas-gallery" / "manifest.json"
DEMO = ROOT / "demo-data"

ARGO_NC = DEMO / "argo_nwpacific_subset.nc"
CCHDO_NC = DEMO / "goship_p18_33RO20161119_ctd.nc"
NDBC_GZ = DEMO / "ndbc_46012_2023.txt.gz"

PAL = {
    "water_mid": "#1A6B8A",
    "accent": "#16A085",
    "red": "#C0392B",
    "orange": "#F39C12",
    "grey": "#888888",
}

# Authoritative source registry (one primary source per family)
ATLAS_SOURCES = {
    "A": {
        "family": "Vertical profiles",
        "provider": "Argo GDAC (Ifremer ERDDAP)",
        "dataset": "ArgoFloats",
        "url": "https://erddap.ifremer.fr/erddap/tabledap/ArgoFloats",
        "citation": "Argo (2024). https://doi.org/10.17882/42182",
        "file": str(ARGO_NC.relative_to(ROOT)),
        "chart_id": "ctd-profile",
    },
    "B": {
        "family": "T–S diagrams",
        "provider": "Argo GDAC (Ifremer ERDDAP)",
        "dataset": "ArgoFloats",
        "url": "https://erddap.ifremer.fr/erddap/tabledap/ArgoFloats",
        "citation": "Argo (2024). https://doi.org/10.17882/42182",
        "file": str(ARGO_NC.relative_to(ROOT)),
        "chart_id": "ts-diagram",
    },
    "C": {
        "family": "Vertical sections",
        "provider": "CCHDO / GO-SHIP",
        "dataset": "P18 · 33RO20161119 CTD",
        "url": "https://cchdo.ucsd.edu/cruise/33RO20161119",
        "citation": "GO-SHIP repeat hydrography (CCHDO expocode 33RO20161119)",
        "file": str(CCHDO_NC.relative_to(ROOT)),
        "chart_id": "section-filled",
    },
    "D": {
        "family": "Hovmöller",
        "provider": "Argo GDAC (Ifremer ERDDAP)",
        "dataset": "Repeat float profiles · platform 2903661",
        "url": "https://erddap.ifremer.fr/erddap/tabledap/ArgoFloats",
        "citation": "Argo (2024); float time series — not mooring",
        "file": str(ARGO_NC.relative_to(ROOT)),
        "chart_id": "hovmoller-depth-time",
        "note": "Same float, multiple cycles",
    },
    "E": {
        "family": "Time series & forcing",
        "provider": "NOAA NDBC",
        "dataset": "Station 46012 · stdmet 2023",
        "url": "https://www.ndbc.noaa.gov/station_page.php?station=46012",
        "citation": "NDBC standard meteorological data",
        "file": str(NDBC_GZ.relative_to(ROOT)),
        "chart_id": "met-timeseries",
    },
    "F": {
        "family": "Wind rose",
        "provider": "NOAA NDBC",
        "dataset": "Station 46012 · WDIR/WSPD 2023",
        "url": "https://www.ndbc.noaa.gov/station_page.php?station=46012",
        "citation": "NDBC; wind direction convention = from",
        "file": str(NDBC_GZ.relative_to(ROOT)),
        "chart_id": "wind-rose",
    },
    "G": {
        "family": "Vectors / sticks",
        "provider": "NOAA NDBC",
        "dataset": "Station 46012 · wind u,v from WDIR/WSPD",
        "url": "https://www.ndbc.noaa.gov/station_page.php?station=46012",
        "citation": "NDBC in-situ wind vectors (met sticks)",
        "file": str(NDBC_GZ.relative_to(ROOT)),
        "chart_id": "stick-plot-time",
    },
    "H": {
        "family": "Spectra & waves",
        "provider": "NOAA NDBC",
        "dataset": "Station 46012 · WSPD & WVHT 2023",
        "url": "https://www.ndbc.noaa.gov/station_page.php?station=46012",
        "citation": "NDBC; PSD of buoy wind speed & wave height",
        "file": str(NDBC_GZ.relative_to(ROOT)),
        "chart_id": "spectrum-1d",
    },
    "I": {
        "family": "Stratification",
        "provider": "Argo GDAC + TEOS-10 (gsw)",
        "dataset": "ArgoFloats · MLD Δσ₀=0.03",
        "url": "https://erddap.ifremer.fr/erddap/tabledap/ArgoFloats",
        "citation": "Argo + gsw; MLD criterion in caption",
        "file": str(ARGO_NC.relative_to(ROOT)),
        "chart_id": "mld-profile",
    },
    "J": {
        "family": "BGC tracers",
        "provider": "CCHDO / GO-SHIP",
        "dataset": "P18 CTD oxygen · 33RO20161119",
        "url": "https://cchdo.ucsd.edu/cruise/33RO20161119",
        "citation": "GO-SHIP CTD O₂ (µmol kg⁻¹)",
        "file": str(CCHDO_NC.relative_to(ROOT)),
        "chart_id": "section-oxygen",
    },
    "K": {
        "family": "Cruise composite",
        "provider": "CCHDO / GO-SHIP",
        "dataset": "P18 · map + section + θ–S",
        "url": "https://cchdo.ucsd.edu/cruise/33RO20161119",
        "citation": "GO-SHIP P18 (CCHDO)",
        "file": str(CCHDO_NC.relative_to(ROOT)),
        "chart_id": "cruise-multipanel",
    },
    "L": {
        "family": "QC overlay",
        "provider": "Argo GDAC QC flags",
        "dataset": "ArgoFloats · TEMP/PSAL/PRES QC",
        "url": "https://erddap.ifremer.fr/erddap/tabledap/ArgoFloats",
        "citation": "Argo real-time QC flags",
        "file": str(ARGO_NC.relative_to(ROOT)),
        "chart_id": "qc-overlay",
    },
}


def apply_style() -> None:
    style = skill_root() / "styles" / "oceanlab-jpo.mplstyle"
    apply_jpo_style(style if style.exists() else None)


def save_png(fig: plt.Figure, name: str) -> Path:
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{name}.png"
    fig.savefig(path, bbox_inches="tight", facecolor="white", dpi=200)
    plt.close(fig)
    return path


def panel_label(ax, label: str) -> None:
    ax.text(-0.12, 1.05, label, transform=ax.transAxes, fontsize=9, fontweight="bold", va="top", ha="right")


def require_data() -> None:
    missing = [p for p in (ARGO_NC, CCHDO_NC, NDBC_GZ) if not p.exists()]
    if missing:
        msg = "\n".join(f"  - {p}" for p in missing)
        raise FileNotFoundError(
            f"Missing atlas data files:\n{msg}\nRun: .venv/bin/python scripts/download_atlas_data.py"
        )


def _cchdo_section_grid(profiles, value_fn, x_attr="latitude", n_x=80, n_z=60):
    profs = sorted(profiles, key=lambda p: getattr(p, x_attr))
    x = np.array([getattr(p, x_attr) for p in profs])
    depths = np.linspace(0, np.nanmax([p.pressure.max() for p in profs]), n_z)
    grid = np.full((n_z, len(profs)), np.nan)
    for j, p in enumerate(profs):
        vals = value_fn(p)
        if vals is None or len(vals) != len(p.pressure):
            continue
        grid[:, j] = np.interp(depths, p.pressure, vals, left=np.nan, right=np.nan)
    x_reg = np.linspace(x.min(), x.max(), n_x)
    z_reg = np.meshgrid(x_reg, depths)[0]
    field = np.full((n_z, n_x), np.nan)
    for i in range(n_z):
        row = grid[i, :]
        ok = np.isfinite(row)
        if ok.sum() >= 2:
            field[i, :] = np.interp(x_reg, x[ok], row[ok], left=np.nan, right=np.nan)
    return x_reg, depths, field


def sample_a(argo_nc: Path) -> Path:
    apply_style()
    prof = compute_profile(load_argo_profiles(argo_nc)[0])
    fig, axes = plt.subplots(1, 3, figsize=(6.5, 3.8))
    for ax, vals, xl, c, lab in [
        (axes[0], prof.ct, "Conservative Temperature (°C)", PAL["water_mid"], "a"),
        (axes[1], prof.sa, "Absolute Salinity (g kg$^{-1}$)", PAL["accent"], "b"),
        (axes[2], prof.sigma0, r"$\sigma_0$ (kg m$^{-3}$)", PAL["red"], "c"),
    ]:
        ax.plot(vals, prof.pres, color=c, lw=1.0)
        ax.set_xlabel(xl)
        ax.set_ylabel("Pressure (dbar)")
        ax.invert_yaxis()
        panel_label(ax, lab)
    fig.suptitle("A · Argo · ctd-profile", fontsize=9, x=0.02, ha="left")
    fig.tight_layout()
    return save_png(fig, "A_hydrographic_profiles")


def sample_b(argo_nc: Path) -> Path:
    apply_style()
    profiles = compute_profiles(load_argo_profiles(argo_nc)[:8])
    sa_all = np.concatenate([p.sa for p in profiles])
    ct_all = np.concatenate([p.ct for p in profiles])
    SA, CT, SIG = sigma0_grid(float(sa_all.min() - 0.05), float(sa_all.max() + 0.05),
                                float(ct_all.min() - 0.15), float(ct_all.max() + 0.15))
    fig, ax = plt.subplots(figsize=(4.2, 3.2))
    cs = ax.contour(SA, CT, SIG, levels=np.arange(22, 28.5, 0.5), colors=PAL["grey"], linewidths=0.6)
    ax.clabel(cs, fmt="%g", fontsize=5)
    colors = ["#1A6B8A", "#16A085", "#C0392B", "#F39C12", "#8E44AD", "#333333", "#5BA4C9", "#0B3D5C"]
    for i, p in enumerate(profiles):
        ax.plot(p.sa, p.ct, color=colors[i % len(colors)], lw=0.9, alpha=0.9)
    ax.set_xlabel("Absolute Salinity (g kg$^{-1}$)")
    ax.set_ylabel("Conservative Temperature (°C)")
    ax.set_title("B · Argo · ts-diagram", fontsize=9, loc="left")
    panel_label(ax, "a")
    fig.tight_layout()
    return save_png(fig, "B_water_mass_diagrams")


def sample_c(cchdo_nc: Path) -> Path:
    apply_style()
    profiles = load_cchdo_profiles(cchdo_nc)
    lat, depth, theta = _cchdo_section_grid(profiles, lambda p: p.temperature)
    fig, ax = plt.subplots(figsize=(4.8, 3.2))
    pcm = ax.pcolormesh(lat, depth, theta, shading="auto", cmap="viridis")
    ax.contour(lat, depth, theta, levels=10, colors="k", linewidths=0.35, alpha=0.45)
    ax.invert_yaxis()
    ax.set_xlabel("Latitude (°N)")
    ax.set_ylabel("Pressure (dbar)")
    ax.set_title("C · GO-SHIP P18 · section-filled (θ)", fontsize=9, loc="left")
    fig.colorbar(pcm, ax=ax, pad=0.02, fraction=0.046, label="Temperature (°C)")
    panel_label(ax, "a")
    fig.tight_layout()
    return save_png(fig, "C_sections")


def sample_d(argo_nc: Path) -> Path:
    apply_style()
    with xr.open_dataset(argo_nc) as ds:
        plat = ds["platform_number"].values.astype(str)
        target = "2903661"
        if target not in set(plat):
            target = str(ds["platform_number"].values[0])
        mask = plat == target
        sub = ds.isel(row=np.where(mask)[0])
        cycles = sub["cycle_number"].values
        times = sub["time"].values
        pres = sub["pres"].values.astype(float)
        temp = sub["temp"].values.astype(float)
        order = np.argsort(times)
        uniq_cycles = []
        for c in np.unique(cycles[order]):
            idx = cycles == c
            t0 = np.nanmin(times[idx])
            p = pres[idx]
            t = temp[idx]
            ok = np.isfinite(p) & np.isfinite(t)
            if ok.sum() < 5:
                continue
            o = np.argsort(p[ok])
            uniq_cycles.append((np.datetime64(t0), p[ok][o], t[ok][o]))
        uniq_cycles.sort(key=lambda x: x[0])
        n_t = min(40, len(uniq_cycles))
        step = max(1, len(uniq_cycles) // n_t)
        sel = uniq_cycles[::step][:n_t]
        t_axis = np.arange(len(sel))
        z_max = np.nanmax([c[1].max() for c in sel])
        depths = np.linspace(0, z_max, 50)
        field = np.full((len(depths), len(sel)), np.nan)
        for j, (_, p, t) in enumerate(sel):
            field[:, j] = np.interp(depths, p, t, left=np.nan, right=np.nan)

    fig, ax = plt.subplots(figsize=(4.8, 3.2))
    pcm = ax.pcolormesh(t_axis, depths, field, shading="auto", cmap="RdYlBu_r")
    ax.invert_yaxis()
    ax.set_xlabel(f"Profile index (Argo {target})")
    ax.set_ylabel("Pressure (dbar)")
    ax.set_title("D · Argo float · hovmoller-depth-time", fontsize=9, loc="left")
    fig.colorbar(pcm, ax=ax, pad=0.02, fraction=0.046, label="In situ T (°C)")
    panel_label(ax, "a")
    fig.tight_layout()
    return save_png(fig, "D_hovmoller")


def _ndbc_subset(rec):
    """Use all available rows (46012h2023 file may be partial-year)."""
    return rec.time, rec.wdir_deg, rec.wspd_ms, rec.pres_hpa, rec.wvht_m


def sample_e(ndbc_gz: Path) -> Path:
    apply_style()
    rec = load_ndbc_stdmet(ndbc_gz)
    t, _, wspd, pres, _ = _ndbc_subset(rec)
    t_py = t.astype("datetime64[ms]").astype("O")
    fig, axes = plt.subplots(2, 1, figsize=(4.8, 3.4), sharex=True)
    axes[0].plot(t_py, wspd, color=PAL["water_mid"], lw=0.7)
    axes[0].set_ylabel("Wind speed (m s$^{-1}$)")
    axes[0].set_title("E · NDBC 46012 · met-timeseries", fontsize=9, loc="left")
    panel_label(axes[0], "a")
    if pres is not None:
        axes[1].plot(t_py, pres, color=PAL["red"], lw=0.7)
    axes[1].set_ylabel("SLP (hPa)")
    axes[1].set_xlabel("Time (UTC)")
    axes[1].xaxis.set_major_formatter(mdates.DateFormatter("%m-%d"))
    panel_label(axes[1], "b")
    fig.autofmt_xdate()
    fig.tight_layout()
    return save_png(fig, "E_time_series")


def sample_f(ndbc_gz: Path) -> Path:
    apply_style()
    rec = load_ndbc_stdmet(ndbc_gz)
    _, wdir, wspd, _, _ = _ndbc_subset(rec)
    n_dir = 16
    dir_bins = np.linspace(0, 360, n_dir + 1)
    theta = np.deg2rad((dir_bins[:-1] + dir_bins[1:]) / 2)
    width = np.deg2rad(360 / n_dir)
    speed_bins = [0, 2, 5, 8, 11, 99]
    colors = ["#B4C0E4", "#1A6B8A", "#16A085", "#F39C12", "#C0392B"]
    fig, ax = plt.subplots(subplot_kw=dict(projection="polar"), figsize=(3.8, 3.8))
    ax.set_theta_zero_location("N")
    ax.set_theta_direction(-1)
    bottom = np.zeros(n_dir)
    for i in range(len(speed_bins) - 1):
        lo, hi = speed_bins[i], speed_bins[i + 1]
        mask = (wspd >= lo) & (wspd < hi)
        counts, _ = np.histogram(wdir[mask] % 360, bins=dir_bins)
        pct = counts / max(counts.sum(), 1) * 100
        ax.bar(theta, pct, width=width, bottom=bottom, color=colors[i], edgecolor="white", linewidth=0.35,
               label=f"{lo}–{hi} m s$^{{-1}}$" if hi < 90 else f">{speed_bins[-2]} m s$^{{-1}}$")
        bottom += pct
    ax.set_title("F · NDBC 46012 · wind-rose (from)", fontsize=9, loc="left", pad=20)
    ax.legend(loc="upper left", bbox_to_anchor=(1.08, 1.05), fontsize=6, frameon=False)
    fig.tight_layout()
    return save_png(fig, "F_wind_rose")


def sample_g(ndbc_gz: Path) -> Path:
    apply_style()
    rec = load_ndbc_stdmet(ndbc_gz)
    t, wdir, wspd, _, _ = _ndbc_subset(rec)
    u, v = wind_uv_from_ndbc(wdir, wspd)
    t_h = (t - t[0]).astype("timedelta64[h]").astype(float)
    fig, axes = plt.subplots(2, 1, figsize=(4.8, 3.4), sharex=True)
    axes[0].plot(t_h, wspd, color=PAL["water_mid"], lw=0.7)
    axes[0].set_ylabel("Wind speed (m s$^{-1}$)")
    axes[0].set_title("G · NDBC 46012 · stick-plot-time", fontsize=9, loc="left")
    panel_label(axes[0], "a")
    step = max(1, len(t_h) // 40)
    axes[1].quiver(t_h[::step], np.zeros_like(t_h[::step]), u[::step], v[::step], wspd[::step],
                   cmap="cividis", scale=35, width=0.004, pivot="mid")
    axes[1].set_ylim(-1, 1)
    axes[1].set_yticks([])
    axes[1].set_xlabel("Hours from start")
    panel_label(axes[1], "b")
    fig.tight_layout()
    return save_png(fig, "G_vector_sticks")


def _psd(x: np.ndarray, fs: float) -> tuple[np.ndarray, np.ndarray]:
    x = np.asarray(x, dtype=float)
    x = x - np.nanmean(x)
    x = x[np.isfinite(x)]
    n = len(x)
    if n < 16:
        f = np.logspace(-2, 0, 50)
        return f, np.full_like(f, np.nan)
    win = np.hanning(n)
    xf = np.fft.rfft(x * win)
    psd = (np.abs(xf) ** 2) / (fs * np.sum(win ** 2))
    freqs = np.fft.rfftfreq(n, d=1.0 / fs)
    return freqs[1:], psd[1:]


def sample_h(ndbc_gz: Path) -> Path:
    apply_style()
    rec = load_ndbc_stdmet(ndbc_gz)
    _, _, wspd, _, wvht = _ndbc_subset(rec)
    fs = 1.0 / (10.0 * 60.0)  # 10-min samples → Hz
    f_w, p_w = _psd(wspd, 1.0 / (10 * 60))
    fig, axes = plt.subplots(1, 2, figsize=(5.2, 2.8))
    axes[0].loglog(f_w * 86400, p_w, color=PAL["water_mid"], lw=1.0)
    axes[0].set_xlabel("Frequency (cpd)")
    axes[0].set_ylabel(r"PSD (m$^2$ s$^{-2}$ cpd$^{-1}$)")
    axes[0].set_title("H · NDBC · spectrum-1d (WSPD)", fontsize=9, loc="left")
    panel_label(axes[0], "a")
    if wvht is not None and np.isfinite(wvht).sum() > 20:
        f_h, p_h = _psd(wvht[np.isfinite(wvht)], 1.0 / (10 * 60))
        axes[1].loglog(f_h * 86400, p_h, color=PAL["accent"], lw=1.0)
        axes[1].set_title("PSD (WVHT)", fontsize=8, loc="left")
    else:
        axes[1].text(0.5, 0.5, "WVHT missing", ha="center", va="center", transform=axes[1].transAxes)
    axes[1].set_xlabel("Frequency (cpd)")
    panel_label(axes[1], "b")
    fig.tight_layout()
    return save_png(fig, "H_spectra_waves")


def sample_i(argo_nc: Path) -> Path:
    apply_style()
    import gsw

    prof = compute_profile(load_argo_profiles(argo_nc)[0])
    sigma = prof.sigma0
    pres = prof.pres
    mld = pres[0]
    for i in range(1, len(pres)):
        if sigma[i] - sigma[0] >= 0.03:
            mld = pres[i]
            break
    N2, p_mid = gsw.Nsquared(prof.sa, prof.ct, prof.pres, axis=0)
    fig, axes = plt.subplots(1, 2, figsize=(5.4, 3.2))
    axes[0].plot(sigma, pres, color=PAL["water_mid"], lw=1.0)
    axes[0].axhline(mld, color=PAL["orange"], ls="--", lw=1.0)
    axes[0].invert_yaxis()
    axes[0].set_xlabel(r"$\sigma_0$ (kg m$^{-3}$)")
    axes[0].set_ylabel("Pressure (dbar)")
    axes[0].set_title("I · Argo+gsw · mld-profile", fontsize=9, loc="left")
    panel_label(axes[0], "a")
    axes[1].semilogx(np.maximum(N2, 1e-8), p_mid, color=PAL["accent"], lw=1.0)
    axes[1].invert_yaxis()
    axes[1].set_xlabel(r"$N^2$ (s$^{-2}$)")
    panel_label(axes[1], "b")
    fig.tight_layout()
    return save_png(fig, "I_stratification")


def sample_j(cchdo_nc: Path) -> Path:
    apply_style()
    profiles = [p for p in load_cchdo_profiles(cchdo_nc) if p.oxygen is not None and len(p.oxygen) > 5]
    if len(profiles) < 5:
        raise ValueError("Insufficient oxygen profiles in CCHDO file")
    lat, depth, o2 = _cchdo_section_grid(profiles, lambda p: p.oxygen)
    fig, ax = plt.subplots(figsize=(4.8, 3.2))
    pcm = ax.pcolormesh(lat, depth, o2, shading="auto", cmap="YlGnBu")
    ax.invert_yaxis()
    ax.set_xlabel("Latitude (°N)")
    ax.set_ylabel("Pressure (dbar)")
    ax.set_title("J · GO-SHIP P18 · section-oxygen", fontsize=9, loc="left")
    fig.colorbar(pcm, ax=ax, pad=0.02, fraction=0.046, label="O$_2$ (µmol kg$^{-1}$)")
    panel_label(ax, "a")
    fig.tight_layout()
    return save_png(fig, "J_biogeochem")


def sample_k(cchdo_nc: Path) -> Path:
    apply_style()
    profiles = load_cchdo_profiles(cchdo_nc)
    lats = np.array([p.latitude for p in profiles])
    lons = np.array([p.longitude for p in profiles])
    fig = plt.figure(figsize=(7.2, 4.2))
    gs = gridspec.GridSpec(2, 2, width_ratios=[1.0, 1.15], height_ratios=[1, 1])
    ax_map = fig.add_subplot(gs[:, 0])
    ax_map.plot(lons, lats, "o-", color=PAL["red"], ms=3, lw=1.0)
    ax_map.set_xlabel("Longitude (°E)")
    ax_map.set_ylabel("Latitude (°N)")
    ax_map.set_title("P18 stations (CCHDO)", fontsize=8, loc="left")
    panel_label(ax_map, "a")

    lat, depth, sal = _cchdo_section_grid(profiles, lambda p: p.salinity)
    ax_sec = fig.add_subplot(gs[0, 1])
    ax_sec.pcolormesh(lat, depth, sal, shading="auto", cmap="viridis")
    ax_sec.invert_yaxis()
    ax_sec.set_ylabel("Pressure (dbar)")
    ax_sec.set_title("Salinity section", fontsize=8, loc="left")
    panel_label(ax_sec, "b")

    ax_ts = fig.add_subplot(gs[1, 1])
    for p in profiles[:: max(1, len(profiles) // 12)]:
        ax_ts.plot(p.salinity, p.temperature, color=PAL["water_mid"], lw=0.6, alpha=0.7)
    ax_ts.set_xlabel("Salinity (PSU)")
    ax_ts.set_ylabel("Temperature (°C)")
    ax_ts.set_title("T–S casts", fontsize=8, loc="left")
    panel_label(ax_ts, "c")
    fig.suptitle("K · GO-SHIP P18 · cruise-multipanel", fontsize=9, x=0.02, ha="left", y=0.98)
    fig.tight_layout()
    return save_png(fig, "K_cruise_composite")


def sample_l(argo_nc: Path) -> Path:
    apply_style()
    with xr.open_dataset(argo_nc) as ds:
        plat = ds["platform_number"].values
        cyc = ds["cycle_number"].values
        keys = np.char.add(plat.astype(str), np.char.add("::", cyc.astype(str)))
        first = keys[0]
        idx = keys == first
        pres = ds["pres"].values[idx].astype(float)
        temp = ds["temp"].values[idx].astype(float)
        temp_qc = ds["temp_qc"].values[idx].astype(str) if "temp_qc" in ds else None
        psal_qc = ds["psal_qc"].values[idx].astype(str) if "psal_qc" in ds else None
        ok = np.isfinite(pres) & np.isfinite(temp)
        order = np.argsort(pres[ok])
        pres, temp = pres[ok][order], temp[ok][order]
        if temp_qc is not None:
            tqc = temp_qc[ok][order]
            bad_t = tqc != "1"
        else:
            bad_t = np.zeros_like(temp, dtype=bool)
        prof = compute_profile(load_argo_profiles(argo_nc)[0])
        sigma = prof.sigma0

        all_tqc = ds["temp_qc"].values.astype(str) if "temp_qc" in ds else None
        all_pqc = ds["psal_qc"].values.astype(str) if "psal_qc" in ds else None
        counts = {"Good (1)": 0, "Probably good (2)": 0, "Bad/other": 0, "Missing": 0}
        for arr in (all_tqc, all_pqc):
            if arr is None:
                continue
            for v in arr:
                if v == "1":
                    counts["Good (1)"] += 1
                elif v == "2":
                    counts["Probably good (2)"] += 1
                elif v in ("9", ""):
                    counts["Missing"] += 1
                else:
                    counts["Bad/other"] += 1

    fig, axes = plt.subplots(1, 2, figsize=(5.6, 3.2))
    axes[0].plot(sigma, prof.pres, color=PAL["water_mid"], lw=1.0)
    if np.any(bad_t):
        s_bad = np.interp(pres[bad_t], prof.pres, sigma)
        axes[0].scatter(s_bad, pres[bad_t], c=PAL["red"], marker="x", s=28, label="TEMP QC ≠ 1")
    axes[0].invert_yaxis()
    axes[0].set_xlabel(r"$\sigma_0$ (kg m$^{-3}$)")
    axes[0].set_ylabel("Pressure (dbar)")
    axes[0].set_title("L · Argo QC · qc-overlay", fontsize=9, loc="left")
    axes[0].legend(fontsize=7)
    panel_label(axes[0], "a")
    labels = list(counts.keys())
    vals = [counts[k] for k in labels]
    axes[1].barh(labels, vals, color=[PAL["accent"], "#5BA4C9", PAL["red"], PAL["grey"]], height=0.55)
    axes[1].set_xlabel("QC flag count (all obs)")
    axes[1].set_title("qc-summary-bar", fontsize=8, loc="left")
    panel_label(axes[1], "b")
    fig.tight_layout()
    return save_png(fig, "L_qc_context")


def write_manifest(paths: dict[str, Path]) -> None:
    payload = {
        "generated_by": "scripts/generate_atlas_samples.py",
        "families": {
            fam: {**ATLAS_SOURCES[fam], "figure": str(paths[fam].relative_to(ROOT))}
            for fam in paths
        },
    }
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main() -> int:
    apply_style()
    require_data()
    paths = {
        "A": sample_a(ARGO_NC),
        "B": sample_b(ARGO_NC),
        "C": sample_c(CCHDO_NC),
        "D": sample_d(ARGO_NC),
        "E": sample_e(NDBC_GZ),
        "F": sample_f(NDBC_GZ),
        "G": sample_g(NDBC_GZ),
        "H": sample_h(NDBC_GZ),
        "I": sample_i(ARGO_NC),
        "J": sample_j(CCHDO_NC),
        "K": sample_k(CCHDO_NC),
        "L": sample_l(ARGO_NC),
    }
    write_manifest(paths)
    for k, p in paths.items():
        src = ATLAS_SOURCES[k]["provider"]
        print(f"{k} [{src}] -> {p}")
    print(f"manifest -> {MANIFEST}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
