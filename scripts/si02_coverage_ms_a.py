"""SI Fig. 2: coverage of the valid dataset in the Ms - A plane.

Mirrors plots.ipynb cell 4's plot() layout: linear axes, plain scatter.

Output: output/coverage_ms_a.pdf
"""
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import matplotlib.pyplot as plt

from scripts._data import load_full_clustered
from scripts._style import HARD_C, SOFT_C, SYMBOLS, UNITS, save, scaled

XCOL, YCOL = "Ms (A/m)", "A (J/m)"


def main():
    df = load_full_clustered()
    fig, ax = plt.subplots(figsize=(3.4, 2.8))
    for mask, c, lbl in [(df.hard, HARD_C, "hard"),
                         (~df.hard, SOFT_C, "soft")]:
        ax.scatter(scaled(XCOL, df.loc[mask, XCOL]),
                   scaled(YCOL, df.loc[mask, YCOL]), s=2.25, c=c,
                   alpha=0.2, label=lbl, rasterized=True)
    ax.set_xlabel(f"{SYMBOLS[XCOL]} ({UNITS[XCOL][1]})")
    ax.set_ylabel(f"{SYMBOLS[YCOL]} ({UNITS[YCOL][1]})")
    ax.legend()
    save(fig, "coverage_ms_a.pdf")
    print("wrote coverage_ms_a.pdf")


if __name__ == "__main__":
    main()
