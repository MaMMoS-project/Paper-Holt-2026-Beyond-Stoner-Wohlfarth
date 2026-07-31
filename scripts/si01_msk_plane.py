"""SI Fig. 1: coverage of the valid dataset in the Ms - K plane.

Output: output/msk_plane.pdf
"""
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import matplotlib.pyplot as plt
import numpy as np

from scripts._data import load_full_clustered
from scripts._style import HARD_C, LINE_C, MU0, SOFT_C, save, scaled


def main():
    df = load_full_clustered()
    fig, ax = plt.subplots(figsize=(3.4, 2.8))
    for mask, c, lbl in [(df.hard, HARD_C, "hard"),
                         (~df.hard, SOFT_C, "soft")]:
        ax.scatter(scaled("Ms (A/m)", df.loc[mask, "Ms (A/m)"]),
                   scaled("K (J/m^3)", df.loc[mask, "K (J/m^3)"]),
                   s=2.25, c=c, alpha=0.2, label=lbl, rasterized=True)
    ms = np.linspace(df["Ms (A/m)"].min(), df["Ms (A/m)"].max(), 200)
    ax.plot(scaled("Ms (A/m)", ms),
            scaled("K (J/m^3)", MU0 * ms**2 / 6), "--", c=LINE_C, lw=1.0,
            label=r"$K=\mu_0 M_\mathrm{s}^2/6$")
    ax.set_xlabel(r"$M_\mathrm{s}$ (MA/m)")
    ax.set_ylabel(r"$K$ (MJ/m$^3$)")
    ax.grid(True, linestyle=":", linewidth=0.5)
    ax.legend()
    save(fig, "msk_plane.pdf")
    print("wrote msk_plane.pdf")


if __name__ == "__main__":
    main()
