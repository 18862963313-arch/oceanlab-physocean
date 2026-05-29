# API Reference — OceanLab Physocean

Constants, figure sizes, and reusable Python helpers.  
Implemented helpers live in `scripts/plot_utils.py`; extend here as scripts grow.

---

## PALETTE

```python
PALETTE = {
    "water_deep":    "#0B3D5C",
    "water_mid":     "#1A6B8A",
    "water_shallow": "#5BA4C9",
    "accent_teal":   "#16A085",
    "series_red":    "#C0392B",
    "series_orange": "#F39C12",
    "neutral_dark":  "#333333",
    "neutral_mid":   "#777777",
    "neutral_light": "#CCCCCC",
    "qc_bad":        "#E74C3C",
    "qc_good":       "#1A6B8A",
    "sigma_line":    "#4D4D4D",
}
```

**Usage:** section fields → sequential `viridis` / `cividis` (rcParam), not rainbow.  
Multiple casts on θ–S → rotate `DEFAULT_SERIES_COLORS`.

```python
DEFAULT_SERIES_COLORS = [
    PALETTE["water_mid"],
    PALETTE["accent_teal"],
    PALETTE["series_red"],
    PALETTE["series_orange"],
    "#8E44AD",
    PALETTE["neutral_dark"],
]
```

---

## Figure sizes (inches)

| Key | Size | Use |
|-----|------|-----|
| `jpo_single` | (3.3, 2.6) | Single θ–S or small panel |
| `jpo_single_tall` | (3.3, 3.8) | One section |
| `jpo_triple` | (3.3, 4.2) | CTD 3-panel stack |
| `jpo_double` | (7.0, 4.5) | Double-column composite |
| `grl_compact` | (3.3, 2.2) | GRL 2-panel max height |
| `lo_single` | (3.5, 2.8) | L&O single column |

Journal profiles may override — see `journal-profiles/`.

---

## Style application

```python
from pathlib import Path
import matplotlib.pyplot as plt

def apply_jpo_style(style_path: Path | None = None, font_size: int = 8):
    if style_path and style_path.exists():
        plt.style.use(str(style_path))
    else:
        plt.rcParams.update({...})  # see design-theory.md
```

Bundled: `styles/oceanlab-jpo.mplstyle`

---

## Export

```python
def save_pub(fig, base_path, dpi=300, formats=("svg", "pdf"), close=True) -> list[str]:
    ...
```

**Always:** SVG + PDF for manuscript; `plt.close(fig)` after save.

---

## Panel label

```python
def add_panel_label(ax, label: str, fontsize: int = 9, x=-0.08, y=1.04):
    ax.text(x, y, label, transform=ax.transAxes,
            fontsize=fontsize, fontweight="bold", va="top", ha="right")
```

---

## Depth axis helper

```python
def format_depth_axis(ax, unit: str = "dbar"):
    ax.invert_yaxis()
    ax.set_ylabel(f"Pressure ({unit})" if unit == "dbar" else f"Depth ({unit})")
```

---

## gsw pipeline (see `derived_gsw.py`)

```python
from derived_gsw import compute_profiles, sigma0_grid

# Per cast: SA, CT, sigma0 from pres, temp, psal, lon, lat
profiles_gsw = compute_profiles(argo_profiles)
```

Never reimplement σ_θ from UNESCO polynomials in figure scripts.

---

## Section grid (planned `plot_section.py`)

```python
def plot_section(ax, distance, depth, field, *, cmap="viridis", cbar_label="", vmin=None, vmax=None):
    # pcolormesh or contourf; then:
    ax.invert_yaxis()
    ax.set_xlabel("Distance (km)")
    ax.set_ylabel("Depth (m)")
```

---

## Validation rules (code review)

- [ ] `gsw` imported for any density on θ–S or σ sections
- [ ] No `cmap="jet"` or `rainbow`
- [ ] Profile/section y-axis inverted
- [ ] `svg.fonttype` is `none`
- [ ] Colorbar has units
- [ ] Figure-contract panel map matches subplot count

---

## Related

- `chart-types.md` — which helper for which chart ID
- `common-patterns.md` — GridSpec layouts
- `scripts/plot_utils.py` — live implementation
