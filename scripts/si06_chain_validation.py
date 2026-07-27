"""SI Figs. 6-8: end-to-end inference-chain parity plots.

Shows the paper's released chain (validity classifier, hard/soft router,
and RF regressors from the canonical pipeline run), read from
results/chain_validation_ours_rf.csv. Colours follow the paper convention:
hard in HARD_C, soft in SOFT_C.

Output: output/chain_validation_hc.pdf, chain_validation_mr.pdf,
        output/chain_validation_bhmax.pdf
"""
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from scripts._data import add_clusters, load_dataset
from scripts._style import DATA, HARD_C, OUTPUT, SOFT_C, obs_label, plt, pred_label, scaled

RAW_CSV = DATA / "single_grain_cube_50nm_aligned.csv"
RESULT = DATA / "chain_validation_ours_rf.csv"

TARGETS = [
    ("Hc", "pred_Hc", "Hc (A/m)", "chain_validation_hc.pdf"),
    ("Mr", "pred_Mr", "Mr (A/m)", "chain_validation_mr.pdf"),
    ("BHmax", "pred_BHmax", "BHmax (J/m^3)", "chain_validation_bhmax.pdf"),
]

COLORS = {
    "routed correctly": HARD_C,
    "below-floor": "#f28e2b",
    "misrouted": SOFT_C,
}


def _load_outcomes(result=RESULT):
    chain = pd.read_csv(result)
    full = pd.read_csv(RAW_CSV, comment="#")
    full = full.dropna().reset_index(drop=True)

    assert len(full) == len(chain), (len(full), len(chain))
    assert np.allclose(full["Ms"].to_numpy(), chain["Ms"].to_numpy())
    assert np.allclose(full["Hc"].to_numpy(), chain["Hc"].to_numpy())

    below_floor = ((full["Mr"] < 1e4) | (full["Hc"] < 1e4)).to_numpy()
    canonical, _ = load_dataset()
    canonical = add_clusters(canonical)
    eligible = full.loc[~below_floor]
    assert len(canonical) == len(eligible), (len(canonical), len(eligible))
    assert np.allclose(
        canonical["Ms (A/m)"].to_numpy(), eligible["Ms"].to_numpy())
    assert np.allclose(
        canonical["Hc (A/m)"].to_numpy(), eligible["Hc"].to_numpy())

    # The v1.0 chain can gate out rows it deems invalid even though the
    # simulation completed; those rows carry NaN predictions and form their
    # own outcome class (reported, not plotted).
    gated = chain["gated"].astype(bool).to_numpy()
    pred_hard = chain["pred_hard"].astype("boolean")
    assert pred_hard[~gated].notna().all(), "ungated rows must have routing labels"

    truth_hard = pd.Series(pd.NA, index=full.index, dtype="boolean")
    truth_hard.loc[~below_floor] = canonical["hard"].to_numpy()
    routable = ~below_floor & ~gated
    misrouted = np.zeros(len(full), dtype=bool)
    misrouted[routable] = (
        pred_hard.loc[routable].to_numpy(dtype=bool)
        != truth_hard.loc[routable].to_numpy(dtype=bool))

    # User-facing workflow: every sample goes through the released chain;
    # extrinsic properties are predicted (and plotted) only for samples the
    # classifier routes to the HARD regressor. The interesting minorities are
    # samples the classifier pulls into the hard regime although the
    # simulation says otherwise.
    keep = (~gated) & pred_hard.fillna(False).to_numpy(dtype=bool)

    outcomes = np.full(len(full), "routed correctly", dtype=object)
    truth_soft = ~truth_hard.fillna(True).to_numpy(dtype=bool)  # above-floor k-means soft
    outcomes[truth_soft & ~below_floor] = "misrouted"
    outcomes[below_floor] = "below-floor"

    chain = chain.loc[keep].reset_index(drop=True)
    outcomes = outcomes[keep]
    print(f"scope: chain-classified hard ({int(keep.sum())} rows; "
          f"gated={int(gated.sum())} excluded)")
    return chain, outcomes, below_floor[keep], (outcomes == "misrouted")


def _plot_target(chain, outcomes, true_col, pred_col, unit_col, filename):
    true = scaled(unit_col, chain[true_col])
    pred = scaled(unit_col, chain[pred_col])
    lo = min(np.nanmin(true), np.nanmin(pred))
    hi = max(np.nanmax(true), np.nanmax(pred))

    fig, ax = plt.subplots(figsize=(3.4, 3.4))
    ax.plot([lo, hi], [lo, hi], linestyle="--", color="black", lw=1.0,
            zorder=1)

    legend_text = {
        "routed correctly": "hard (simulation agrees)",
        "below-floor": "below resolution floor",
        "misrouted": "soft (misclassified)",
    }
    for label, size, alpha, zorder in [
            ("routed correctly", 2.25, 0.2, 2),
            ("below-floor", 2.25, 0.2, 3),
            ("misrouted", 2.25, 0.2, 4)]:
        mask = outcomes == label
        if not mask.any():
            continue
        ax.scatter(true[mask], pred[mask], s=size, color=COLORS[label],
                   alpha=alpha, label=f"{legend_text[label]} ({int(mask.sum())})",
                   zorder=zorder, rasterized=True)

    ax.set_xlabel(obs_label(unit_col))
    ax.set_ylabel(pred_label(unit_col))
    margin = 0.02 * (hi - lo)
    ax.set_xlim(lo - margin, hi + margin)
    ax.set_ylim(lo - margin, hi + margin)
    ax.set_aspect("equal", "box")
    ax.grid(True, linestyle=":", linewidth=0.5)
    ax.legend()
    fig.tight_layout()
    OUTPUT.mkdir(exist_ok=True)
    fig.savefig(OUTPUT / filename, dpi=200)
    plt.close(fig)


def main():
    chain, outcomes, below_floor, misrouted = _load_outcomes(RESULT)
    for true_col, pred_col, unit_col, filename in TARGETS:
        _plot_target(chain, outcomes, true_col, pred_col, unit_col, filename)

    counts = pd.Series(outcomes).value_counts()
    eligible_count = int((~below_floor).sum())
    misrouted_fraction = int(misrouted.sum()) / eligible_count
    print(
        "chain validation classes: "
        f"routed correctly={int(counts.get('routed correctly', 0))}, "
        f"below-floor={int(counts.get('below-floor', 0))}, "
        f"misrouted={int(counts.get('misrouted', 0))}, "
        f"misrouted_fraction={misrouted_fraction:.6f}")


if __name__ == "__main__":
    main()
