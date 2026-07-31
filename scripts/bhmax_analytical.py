"""Paper Fig. 6: analytical maximum energy product (BHmax = mu0 Ms^2 / 4) parity plot.

Output: output/bhmax_analytical.pdf
"""
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from scripts._style import DATA, obs_label, parity, plt, save, scaled


def main():
    an = pd.read_csv(DATA / "analytical_results.csv")
    fig, ax = plt.subplots(figsize=(3.4, 3.4))
    parity(ax, scaled("BHmax (J/m^3)", an["BHmax (J/m^3)"]),
           scaled("BHmax (J/m^3)", an["analyt BHmax (J/m^3)"]),
           obs_label("BHmax (J/m^3)"), r"$\mu_0 M_\mathrm{s}^2/4$ (MJ/m$^3$)")
    fig.tight_layout()
    save(fig, "bhmax_analytical.pdf")
    print("wrote bhmax_analytical.pdf")


if __name__ == "__main__":
    main()
