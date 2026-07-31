"""SI Fig. 5: feature-selection (exclude-A) forward RF feature importance.

Output: output/si_excl_a_fi.pdf
"""
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import json

from scripts._style import DATA, HARD_C, plt, save

FI_LABELS = {"Ms (A/m)": r"$M_\mathrm{s}$", "K (J/m^3)": r"$K$"}


def main():
    m = json.loads((DATA / "metrics.json").read_text())
    fi = m["forward_excl_A"]["hard"]["RF"]["feature_importances"]
    fig, ax = plt.subplots(figsize=(3.4, 2.4))
    ax.bar(range(len(fi)), fi.values(), color=HARD_C)
    ax.set_xticks(range(len(fi)), [FI_LABELS[k] for k in fi])
    ax.set_ylabel("Mean decrease in impurity")
    ax.grid(True, axis="y", linestyle=":", linewidth=0.5)
    save(fig, "si_excl_a_fi.pdf")
    print("wrote si_excl_a_fi.pdf")


if __name__ == "__main__":
    main()
