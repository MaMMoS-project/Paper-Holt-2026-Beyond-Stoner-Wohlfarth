"""Paper Fig. 2: k-means hard/soft clusters in the Ms - Mr/Ms plane.

Linear axes throughout (owner's notebook never uses log axes); full valid
dataset, not the training-floored one.

Output: output/kmeans.pdf
"""
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import matplotlib.pyplot as plt

from scripts._data import load_full_clustered
from scripts._style import HARD_C, SOFT_C, save, scaled


def main():
    df = load_full_clustered()
    ratio = df["Mr (A/m)"] / df["Ms (A/m)"]
    fig, ax = plt.subplots(figsize=(3.4, 2.8))
    for mask, c, lbl in [(df.hard, HARD_C, "hard"),
                         (~df.hard, SOFT_C, "soft")]:
        ax.scatter(scaled("Ms (A/m)", df.loc[mask, "Ms (A/m)"]),
                   ratio[mask], s=2.25, c=c, alpha=0.2, label=lbl, rasterized=True)
    ax.set_xlabel(r"$M_s$ (MA/m)")
    ax.set_ylabel(r"$M_r/M_s$")
    ax.legend()
    save(fig, "kmeans.pdf")
    print("wrote kmeans.pdf")


if __name__ == "__main__":
    main()
