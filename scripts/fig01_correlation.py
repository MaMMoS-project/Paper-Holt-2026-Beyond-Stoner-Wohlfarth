"""Paper Fig. 1: Pearson and Spearman correlation heatmaps.

Reproduces plots.ipynb cells 12-13 exactly (seaborn heatmap): upper triangle
+ diagonal shown (matches the notebook's mask, which hides the strict lower
triangle), a heavy black line separating the 3 inputs from the 3 outputs,
and a per-panel "<Method> Correlation" colorbar. Uses the full valid
dataset (dropna only), not the training-floored one.

Output: output/correlation.pdf
"""
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import seaborn as sns
from matplotlib import pyplot as plt

from scripts._data import load_full_dataset
from scripts._style import save

COLS = ["Ms (A/m)", "A (J/m)", "K (J/m^3)",
        "Hc (A/m)", "Mr (A/m)", "BHmax (J/m^3)"]
TICK_LABELS = [r"$M_s$", r"$A$", r"$K$", r"$H_c$", r"$M_r$", r"$BH_{max}$"]


def plot_correlation(data, ax, title):
    mask = np.ones_like(data, dtype=bool)
    mask[np.triu_indices_from(mask, k=0)] = False  # mask upper triangle
    sns.heatmap(data, mask=mask, cmap="RdBu_r", vmin=-1, vmax=1,
                annot=True, fmt=".2f", linewidths=0.5,
                cbar_kws={"shrink": 1, "label": "Correlation Coefficient"},
                ax=ax, cbar=True)
    ax.axhline(y=3, color="black", linewidth=3)
    ax.axvline(x=3, color="black", linewidth=3)
    ax.set_xticklabels(TICK_LABELS, rotation=45, ha="right", fontsize=16)
    ax.set_yticklabels(TICK_LABELS, rotation=0, fontsize=16)
    ax.set_title(title, fontsize=16, pad=20)


def main():
    df = load_full_dataset()
    with plt.rc_context({"font.size": 16}):
        fig, axes = plt.subplots(1, 2, figsize=(16, 7))
        plot_correlation(df[COLS].corr(method="pearson"), axes[0],
                          "Pearson Correlation")
        plot_correlation(df[COLS].corr(method="spearman"), axes[1],
                          "Spearman Correlation")
        fig.tight_layout()
        save(fig, "correlation.pdf")
    print("wrote correlation.pdf")


if __name__ == "__main__":
    main()
