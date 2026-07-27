"""Shared plotting style and helpers used by every figure script.

Mirrors the house style of the original pipeline's scripts/bsw_common.py and
scripts/make_figures.py exactly: rcParams, colours, unit scaling, and the
parity-plot helper. Importing this module applies the rcParams update as a
side effect, matching the original scripts' behaviour.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

REPO = Path(__file__).resolve().parent.parent
DATA = REPO / "data"
OUTPUT = REPO / "output"

MU0 = 4e-7 * np.pi

# Default matplotlib style: full box frame (all 4 spines), no custom despine
# -- the owner's notebook (plots.ipynb cell 0) sets no style at all.
plt.rcParams.update({
    "font.size": 9, "axes.labelsize": 10, "figure.dpi": 200,
    "savefig.bbox": "tight",
})
HARD_C, SOFT_C, LINE_C = "#c1272d", "#0000a7", "#333333"

# Owner's plot-label conventions, with SI-prefixed units carried in the
# label instead of a x10^n offset near the axis.
UNITS = {
    "Hc (A/m)": (1e6, "MA/m"),
    "Mr (A/m)": (1e6, "MA/m"),
    "Ms (A/m)": (1e6, "MA/m"),
    "BHmax (J/m^3)": (1e6, r"MJ/m$^3$"),
    "A (J/m)": (1e-12, "pJ/m"),
    "K (J/m^3)": (1e6, r"MJ/m$^3$"),
}
SYMBOLS = {
    "Hc (A/m)": r"$H_c$", "Mr (A/m)": r"$M_r$", "Ms (A/m)": r"$M_s$",
    "BHmax (J/m^3)": r"$BH_{max}$", "A (J/m)": r"$A$", "K (J/m^3)": r"$K$",
}


def scaled(col, values):
    return np.asarray(values, dtype=float) / UNITS[col][0]


def obs_label(col):
    return f"Observed {SYMBOLS[col]} ({UNITS[col][1]})"


def pred_label(col):
    return f"Predicted {SYMBOLS[col]} ({UNITS[col][1]})"


def parity(ax, true, pred, xlabel, ylabel, yerr=None):
    """Linear parity plot with a black dashed y=x guide line (owner's house style).

    Linear axes, equal box aspect, dotted grid, no MSE/R^2 text box on the
    axes. Axis limits come from the data only, never the error bars, so
    train/test panels share the same framing.
    """
    true = np.asarray(true, dtype=float)
    pred = np.asarray(pred, dtype=float)
    lo = min(true.min(), pred.min())
    hi = max(true.max(), pred.max())
    ax.plot([lo, hi], [lo, hi], linestyle="--", color="black", lw=1.0,
            zorder=1)

    if yerr is not None:
        ax.errorbar(true, pred, yerr=yerr, fmt="o", ms=1.5, lw=0.5,
                    alpha=0.2, zorder=2, rasterized=True)
    else:
        ax.plot(true, pred, "o", ms=1.5, alpha=0.2, zorder=2,
                rasterized=True)

    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    margin = 0.02 * (hi - lo)
    ax.set_xlim(lo - margin, hi + margin)
    ax.set_ylim(lo - margin, hi + margin)
    ax.set_aspect("equal", "box")
    ax.grid(True, linestyle=":", linewidth=0.5)


def save(fig, name):
    OUTPUT.mkdir(exist_ok=True)
    fig.savefig(OUTPUT / name, dpi=200)
    plt.close(fig)
