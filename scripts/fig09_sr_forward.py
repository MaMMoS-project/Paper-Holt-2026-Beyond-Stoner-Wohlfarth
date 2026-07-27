"""Paper Fig. 9: symbolic-regression forward-law parity plots (6 panels).

Renders SR parity figures from the stored pred_SR columns in
results/forward_results.csv (no refitting). The SR laws carry no per-sample
uncertainty, so test figures have no error bars.

Output: output/sr_forward_hc_train.pdf, sr_forward_hc_test.pdf,
        output/sr_forward_mr_train.pdf, sr_forward_mr_test.pdf,
        output/sr_forward_bhmax_train.pdf, sr_forward_bhmax_test.pdf
"""
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from scripts._style import DATA, obs_label, parity, plt, pred_label, save, scaled

OUTPUTS = ["Hc (A/m)", "Mr (A/m)", "BHmax (J/m^3)"]
FIGURES = [
    ("Hc (A/m)", "sr_forward_hc"),
    ("Mr (A/m)", "sr_forward_mr"),
    ("BHmax (J/m^3)", "sr_forward_bhmax"),
]


def main():
    df = pd.read_csv(DATA / "forward_results.csv")
    sr_cols = [f"pred_SR {col}" for col in OUTPUTS]
    missing = [c for c in sr_cols if c not in df.columns]
    assert not missing, f"missing {missing} in forward_results.csv"

    hard = df[df.hard]
    for col, name_stub in FIGURES:
        xlabel, ylabel = obs_label(col), pred_label(col)
        for split in ["train", "test"]:
            rows = hard[hard.split == split]
            assert rows[f"pred_SR {col}"].notna().all(), (col, split)
            fig, ax = plt.subplots(figsize=(3.4, 3.4))
            parity(
                ax,
                scaled(col, rows[col]),
                scaled(col, rows[f"pred_SR {col}"]),
                xlabel,
                ylabel,
            )
            fig.tight_layout()
            save(fig, f"{name_stub}_{split}.pdf")
    print("wrote:", ", ".join(f"{stub}_{{train,test}}.pdf" for _, stub in FIGURES))


if __name__ == "__main__":
    main()
