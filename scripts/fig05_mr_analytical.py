"""Paper Fig. 5: analytical remanence (Mr = Ms) parity plot.

Output: output/mr_analytical.pdf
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
    parity(ax, scaled("Mr (A/m)", an["Mr (A/m)"]),
           scaled("Mr (A/m)", an["analyt Mr (A/m)"]),
           obs_label("Mr (A/m)"), "$M_\mathrm{s}$ (MA/m)")
    fig.tight_layout()
    save(fig, "mr_analytical.pdf")
    print("wrote mr_analytical.pdf")


if __name__ == "__main__":
    main()
