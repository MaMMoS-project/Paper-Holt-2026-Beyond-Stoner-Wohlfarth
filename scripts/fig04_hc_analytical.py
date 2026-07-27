"""Paper Fig. 4: Stoner-Wohlfarth and Kronmueller coercive-field parity plots.

Reads results/analytical_results.csv (hard-magnet subset, all rows, as in
the owner's notebook -- the paper's quoted metrics use the held-out test
split, but the figures show every sample).

Output: output/hc_sw.pdf, output/hc_kron.pdf
"""
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from scripts._style import DATA, obs_label, parity, plt, save, scaled


def main():
    an = pd.read_csv(DATA / "analytical_results.csv")

    for pred_col, ylabel, name in [
            ("sw Hc (A/m)", r"Stoner--Wohlfarth $H_A$ (MA/m)", "hc_sw.pdf"),
            ("kron Hc (A/m)", "Kronmüller $H_c$ (MA/m)", "hc_kron.pdf")]:
        fig, ax = plt.subplots(figsize=(3.4, 3.4))
        parity(ax, scaled("Hc (A/m)", an["Hc (A/m)"]),
               scaled("Hc (A/m)", an[pred_col]),
               obs_label("Hc (A/m)"), ylabel)
        fig.tight_layout()
        save(fig, name)
        print(f"wrote {name}")


if __name__ == "__main__":
    main()
