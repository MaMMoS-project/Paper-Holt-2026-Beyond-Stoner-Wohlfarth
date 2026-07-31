"""Paper Fig. 3: hardness parameter kappa vs Mr/Ms, coloured by hard/soft cluster.

Output: output/kappa.pdf
"""
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import matplotlib.pyplot as plt
import numpy as np

from scripts._data import load_full_clustered
from scripts._style import HARD_C, LINE_C, MU0, SOFT_C, save


def main():
    df = load_full_clustered()
    kappa = np.sqrt(df["K (J/m^3)"] / (MU0 * df["Ms (A/m)"] ** 2))
    ratio = df["Mr (A/m)"] / df["Ms (A/m)"]
    fig, ax = plt.subplots(figsize=(3.4, 2.8))
    for mask, c, lbl in [(df.hard, HARD_C, "hard"),
                         (~df.hard, SOFT_C, "soft")]:
        ax.scatter(kappa[mask], ratio[mask], s=2.25, c=c, alpha=0.2, label=lbl, rasterized=True)
    ax.axvline(1 / np.sqrt(6), ls="--", c=LINE_C, lw=0.8,
               label=r"$\kappa = 1/\sqrt{6}$")
    ax.set_xscale("log")
    ax.set_xlabel(r"$\kappa=\sqrt{K/\mu_0 M_\mathrm{s}^2}$")
    ax.set_ylabel(r"$M_\mathrm{r}/M_\mathrm{s}$")
    ax.grid(True, linestyle=":", linewidth=0.5)
    ax.legend()
    save(fig, "kappa.pdf")
    print("wrote kappa.pdf")


if __name__ == "__main__":
    main()
