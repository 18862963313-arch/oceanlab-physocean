# QC Style — Quality Control Figures

Standards for **QC transparency** in publication figures.

**Chart IDs:** `qc-overlay`, `qc-summary-table`  
**Script:** `qc_ctd.py` (Phase 2)

---

## Default policy (obs-contract)

| Mode | Behavior |
|------|----------|
| **flag-only** (preferred) | Plot all points; highlight bad flags |
| **flag-and-drop** | Remove bad QC; caption states count removed |

Align code with documented policy — current Argo demo uses QC=1 filter; label explicitly.

---

## QC overlay on profiles / T-S

```python
ax.plot(SA_good, CT_good, color=PALETTE["qc_good"], lw=1.2)
ax.scatter(SA_bad, CT_bad, c=PALETTE["qc_bad"], s=12, marker="x", label="QC≠1")
```

Legend only if bad points exist.

---

## Spike / monotonicity (methods note)

Document in `qc_summary.md` (not always on figure):

- Depth non-monotonic casts flagged
- Spike threshold (e.g. 3σ on ΔT/Δz)
- Salinity spike checks

---

## Deliverables

| File | Content |
|------|---------|
| `qc_summary.md` | Counts by flag, casts dropped |
| `qc_flags.csv` | Optional per-level flags |

---

## Caption one-liner examples

- "Only Argo QC flag 1 values shown (N=… profiles)."
- "Bad QC points shown as red crosses; not used in section interpolation."

---

## Related

- `qa-contract.md` — submission checklist
- `anti-patterns.md` — silent drop trap
- `ctd-profile-style.md`
