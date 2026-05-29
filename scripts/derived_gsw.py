"""TEOS-10 derived quantities via gsw."""

from __future__ import annotations

from dataclasses import dataclass

import gsw
import numpy as np

from load_obs import ArgoProfile


@dataclass
class GswProfile:
    pres: np.ndarray
    temp: np.ndarray
    psal: np.ndarray
    sa: np.ndarray
    ct: np.ndarray
    pt0: np.ndarray
    sigma0: np.ndarray
    sigma_theta: np.ndarray
    platform_number: float
    latitude: float
    longitude: float


def compute_profile(profile: ArgoProfile) -> GswProfile:
    lon = np.full_like(profile.pres, profile.longitude, dtype=float)
    lat = np.full_like(profile.pres, profile.latitude, dtype=float)
    sa = gsw.SA_from_SP(profile.psal, profile.pres, lon, lat)
    ct = gsw.CT_from_t(sa, profile.temp, profile.pres)
    pt0 = gsw.pt0_from_t(sa, profile.temp, profile.pres)
    sigma0 = gsw.sigma0(sa, ct)
    sigma_theta = gsw.sigma0(sa, ct)  # at surface ref for Argo-style plots
    return GswProfile(
        pres=profile.pres,
        temp=profile.temp,
        psal=profile.psal,
        sa=sa,
        ct=ct,
        pt0=pt0,
        sigma0=sigma0,
        sigma_theta=sigma_theta,
        platform_number=profile.platform_number,
        latitude=profile.latitude,
        longitude=profile.longitude,
    )


def compute_profiles(profiles: list[ArgoProfile]) -> list[GswProfile]:
    return [compute_profile(p) for p in profiles]


def sigma0_grid(
    sa_min: float,
    sa_max: float,
    ct_min: float,
    ct_max: float,
    n: int = 80,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    sa = np.linspace(sa_min, sa_max, n)
    ct = np.linspace(ct_min, ct_max, n)
    SA, CT = np.meshgrid(sa, ct)
    SIG = gsw.sigma0(SA, CT)
    return SA, CT, SIG
