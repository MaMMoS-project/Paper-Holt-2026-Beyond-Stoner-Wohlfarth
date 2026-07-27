"""SI Fig. 4: feature-selection (exclude-A) forward-model parity plots (6 panels), log space.

Reads results/forward_excl_a_results.csv. Log-transformed axis labels:
ln(1 + quantity / unit), consistent across all six parity panels.

Output: output/si_excl_a_hc_train.pdf, si_excl_a_hc_test.pdf,
        output/si_excl_a_mr_train.pdf, si_excl_a_mr_test.pdf,
        output/si_excl_a_bhmax_train.pdf, si_excl_a_bhmax_test.pdf
"""
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from scripts._style import DATA, parity, plt, save

LOG_LABELS = {
    "Hc (A/m)": r"$\ln(1 + H_\mathrm{c}\,/\,(\mathrm{A/m}))$",
    "Mr (A/m)": r"$\ln(1 + M_\mathrm{r}\,/\,(\mathrm{A/m}))$",
    "BHmax (J/m^3)": r"$\ln(1 + (BH)_\mathrm{max}\,/\,(\mathrm{J/m^3}))$",
}


def main():
    df = pd.read_csv(DATA / "forward_excl_a_results.csv")
    hard = df[df.hard]
    train = hard[hard.split == "train"]
    test = hard[hard.split == "test"]
    for col, stub in [("Hc (A/m)", "hc"), ("Mr (A/m)", "mr"),
                      ("BHmax (J/m^3)", "bhmax")]:
        label = LOG_LABELS[col]
        xlabel = f"Simulated {label}"
        ylabel = f"Predicted {label}"

        # Train panel: plain markers, no error bars.
        fig, ax = plt.subplots(figsize=(3.4, 3.4))
        parity(ax, np.log1p(train[col]), np.log1p(train[f"pred {col}"]),
               xlabel, ylabel)
        fig.tight_layout()
        save(fig, f"si_excl_a_{stub}_train.pdf")

        # Test panel: symmetric jackknife sigma (already log-space) as y error.
        fig, ax = plt.subplots(figsize=(3.4, 3.4))
        parity(ax, np.log1p(test[col]), np.log1p(test[f"pred {col}"]),
               xlabel, ylabel, yerr=test[f"sigma_log {col}"].to_numpy())
        fig.tight_layout()
        save(fig, f"si_excl_a_{stub}_test.pdf")
        print(f"wrote si_excl_a_{stub}_train.pdf, si_excl_a_{stub}_test.pdf")


if __name__ == "__main__":
    main()
