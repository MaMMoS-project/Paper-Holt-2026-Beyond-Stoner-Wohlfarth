"""Paper Fig. 7: random forest forward-model parity plots (6 panels).

Reads results/forward_results.csv. Two files per target: a plain-scatter
*_train panel and a jackknife-confidence-interval *_test panel.

Output: output/forward_hc_train.pdf, forward_hc_test.pdf,
        output/forward_mr_train.pdf, forward_mr_test.pdf,
        output/forward_bhmax_train.pdf, forward_bhmax_test.pdf
"""
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from scripts._style import DATA, UNITS, obs_label, parity, plt, pred_label, save, scaled

TARGETS = [
    ("Hc (A/m)", "forward_hc"),
    ("Mr (A/m)", "forward_mr"),
    ("BHmax (J/m^3)", "forward_bhmax"),
]


def main():
    df = pd.read_csv(DATA / "forward_results.csv")
    hard = df[df.hard]
    train = hard[hard.split == "train"]
    test = hard[hard.split == "test"]

    for col, name_stub in TARGETS:
        xlabel, ylabel = obs_label(col), pred_label(col)

        fig, ax = plt.subplots(figsize=(3.4, 3.4))
        parity(ax, scaled(col, train[col]),
               scaled(col, train[f"pred {col}"]), xlabel, ylabel)
        fig.tight_layout()
        save(fig, f"{name_stub}_train.pdf")

        t, p = test[col], test[f"pred {col}"]
        s = test[f"sigma_log {col}"]
        logp = np.log1p(p)
        yerr = np.maximum(
            np.vstack([p - np.expm1(logp - s),
                       np.expm1(logp + s) - p]),
            0,
        ) / UNITS[col][0]
        fig, ax = plt.subplots(figsize=(3.4, 3.4))
        parity(ax, scaled(col, t), scaled(col, p), xlabel, ylabel, yerr=yerr)
        fig.tight_layout()
        save(fig, f"{name_stub}_test.pdf")
        print(f"wrote {name_stub}_train.pdf, {name_stub}_test.pdf")


if __name__ == "__main__":
    main()
