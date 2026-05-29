"""Shared matplotlib helpers for oceanlab-physocean."""

from __future__ import annotations

from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt

FIG_SIZES = {
    "jpo_single": (3.3, 2.6),
    "jpo_single_tall": (3.3, 3.8),
    "jpo_triple": (3.3, 4.2),
}


def apply_jpo_style(style_path: Path | None = None, font_size: int = 8) -> None:
    if style_path and style_path.exists():
        plt.style.use(str(style_path))
        return
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
            "svg.fonttype": "none",
            "pdf.fonttype": 42,
            "font.size": font_size,
            "axes.labelsize": font_size,
            "axes.titlesize": font_size + 1,
            "xtick.labelsize": font_size - 1,
            "ytick.labelsize": font_size - 1,
            "legend.fontsize": font_size - 1,
            "axes.spines.right": False,
            "axes.spines.top": False,
            "axes.linewidth": 0.8,
            "legend.frameon": False,
            "savefig.dpi": 300,
            "savefig.bbox": "tight",
            "image.cmap": "viridis",
        }
    )


def save_pub(
    fig: plt.Figure,
    base_path: str | Path,
    dpi: int = 300,
    formats: tuple[str, ...] = ("svg", "pdf"),
    close: bool = True,
) -> list[str]:
    base = Path(base_path)
    base.parent.mkdir(parents=True, exist_ok=True)
    saved: list[str] = []
    for fmt in formats:
        p = base.with_suffix(f".{fmt}")
        kw = {"dpi": dpi} if fmt in ("png", "tif", "tiff") else {}
        fig.savefig(p, bbox_inches="tight", **kw)
        saved.append(str(p))
    if close:
        plt.close(fig)
    return saved


def skill_root() -> Path:
    return Path(__file__).resolve().parents[1]
