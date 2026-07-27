"""Paper Fig. 10: random forest inverse-model parity plots (6 panels).

Reads results/inverse_results.csv. Two files per target: a plain-scatter
*_train panel and a jackknife-confidence-interval *_test panel.

Output: output/inverse_ms_train.pdf, inverse_ms_test.pdf,
        output/inverse_a_train.pdf, inverse_a_test.pdf,
        output/inverse_k_train.pdf, inverse_k_test.pdf
"""
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from scripts._style import DATA, UNITS, obs_label, parity, plt, pred_label, save, scaled

TARGETS = [
    ("Ms (A/m)", "inverse_ms"),
    ("A (J/m)", "inverse_a"),
    ("K (J/m^3)", "inverse_k"),
]


def main():
    df = pd.read_csv(DATA / "inverse_results.csv")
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
