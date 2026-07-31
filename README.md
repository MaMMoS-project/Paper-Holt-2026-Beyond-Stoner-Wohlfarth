# Beyond Stoner-Wohlfarth: figure reproduction

This repository reproduces every figure of the paper "Beyond Stoner-Wohlfarth:
Machine-Learning Models and Symbolic Regression of Hard-Magnet Properties"
from committed CSV data. Each script in `scripts/` regenerates one paper
figure (a `\begin{figure}` environment, possibly multi-panel) from the
results already stored in `data/` -- no model training, no simulation, and
no network access is required.

## Quickstart

```sh
pixi install
pixi run figures
```

Rendered PDFs (plus a copy of `assets/workflow.png`) land in `output/`.

Each script is also runnable standalone, e.g.:

```sh
pixi run python scripts/fig01_correlation.py
```

The `publish` task (`pixi run publish`) is maintainer-only: it copies the
generated PDFs and `workflow.png` into a sibling manuscript repo checkout
(default `../ML-BSW-micromagnetics/figures`, overridable with the
`BSW_PAPER_FIGURES` environment variable). It is not needed to reproduce the
figures in this repository.

## Provenance

The data in `data/` comes from three different places:

- `data/single_grain_cube_50nm_aligned.csv` (12012 micromagnetic simulations)
  was produced with https://github.com/MaMMoS-project/BSW_data_generation,
  as stated in the CSV's own header comment.
- The trained models and the code used to train them live in
  https://github.com/MaMMoS-project/ML-models (the single-grain easy-axis
  model). The released weights are published on HuggingFace at
  https://huggingface.co/mammos-project/mammos-ai-models/tree/main/beyond-stoner-wohlfarth.
- The derived results CSVs (`forward_results.csv`, `inverse_results.csv`,
  `forward_excl_a_results.csv`, `analytical_results.csv`,
  `chain_validation_ours_rf.csv`) and `metrics.json` in `data/` were produced
  by the paper's analysis pipeline, which wraps ML-models with fixed seeds.
  That pipeline repository is currently private; the CSVs committed here are
  the exact files used to produce the published figures. This repository is
  self-contained -- none of the repositories above are needed to reproduce
  the figures.

`metrics.json` also carries a few `"provenance"` strings (e.g.
`selected_forms.md#hc (runs/hc/20260719_222803_9rwi0g, ...)`) that refer to
run directories of that private pipeline; they are kept as-is for internal
traceability and are not resolvable outside it.

The hard/soft magnet clustering (k-means on `Ms` and `Mr/Ms`) is re-run here
from a small vendored copy of the pipeline's clustering routine (see
`scripts/_data.py`) so that this repository has no runtime dependency on the
ML-models pipeline itself.

## Figure map

| Paper figure | Script | Output files |
| --- | --- | --- |
| Fig. 1 | `scripts/fig01_correlation.py` | `correlation.pdf` |
| Fig. 2 | `scripts/fig03_kappa.py` | `kappa.pdf` |
| Fig. 3 | `scripts/fig04_hc_analytical.py` | `hc_sw.pdf`, `hc_kron.pdf` |
| Fig. 4 | `scripts/fig05_mr_analytical.py` | `mr_analytical.pdf` |
| Fig. 5 | `scripts/fig06_bhmax_analytical.py` | `bhmax_analytical.pdf` |
| Fig. 6 | `scripts/fig07_forward_rf.py` | `forward_hc_train.pdf`, `forward_hc_test.pdf`, `forward_mr_train.pdf`, `forward_mr_test.pdf`, `forward_bhmax_train.pdf`, `forward_bhmax_test.pdf` |
| Fig. 7 | `scripts/fig09_sr_forward.py` | `sr_forward_hc_train.pdf`, `sr_forward_hc_test.pdf`, `sr_forward_mr_train.pdf`, `sr_forward_mr_test.pdf`, `sr_forward_bhmax_train.pdf`, `sr_forward_bhmax_test.pdf` |
| Fig. 8 | `scripts/fig10_inverse_rf.py` | `inverse_ms_train.pdf`, `inverse_ms_test.pdf`, `inverse_a_train.pdf`, `inverse_a_test.pdf`, `inverse_k_train.pdf`, `inverse_k_test.pdf` |
| Fig. 9 | static asset | `workflow.png` (copied from `assets/`, not generated) |
| Fig. S1 | `scripts/fig02_kmeans.py` | `kmeans.pdf` |
| Fig. S2 | `scripts/si01_msk_plane.py` | `msk_plane.pdf` |
| Fig. S3 | `scripts/si02_coverage_ms_a.py` | `coverage_ms_a.pdf` |
| Fig. S4 | `scripts/si03_coverage_a_k.py` | `coverage_a_k.pdf` |
| Fig. S5 | `scripts/fig08_fi_forward.py` | `fi_forward.pdf` |
| Fig. S6 | `scripts/fig11_fi_inverse.py` | `fi_inverse.pdf` |
| Fig. S7 | `scripts/si04_excl_a_forward.py` | `si_excl_a_hc_train.pdf`, `si_excl_a_hc_test.pdf`, `si_excl_a_mr_train.pdf`, `si_excl_a_mr_test.pdf`, `si_excl_a_bhmax_train.pdf`, `si_excl_a_bhmax_test.pdf` |
| Fig. S8 | `scripts/si05_excl_a_fi.py` | `si_excl_a_fi.pdf` |
| Figs. S9-S11 | `scripts/si06_chain_validation.py` | `chain_validation_hc.pdf`, `chain_validation_mr.pdf`, `chain_validation_bhmax.pdf` |

Script filenames keep their original numbering and no longer track the figure
numbers: the k-means classification and the two feature-importance figures were
moved into the Supplemental Material, so `fig02`, `fig08` and `fig11` now produce
SI figures. The table above is authoritative; it is derived from the order of
`\begin{figure}` environments in `main.tex` and `supplementary.tex`.

## Layout

- `data/` - committed input and results CSVs plus `metrics.json`. `forward_results.csv`
  and `inverse_results.csv` also carry `pred_RF *` and `sigma_log_GP *` columns that no
  figure script reads: these are predictions/uncertainties from other baseline models
  in the paper's model comparison, kept for reference alongside the columns the figures
  actually use (`pred *`, `sigma_log *`, `pred_SR *`).
- `assets/workflow.png` - static pipeline diagram, copied into `output/` by `pixi run figures`.
- `scripts/` - one script per paper figure, plus `_style.py` and `_data.py` for shared plotting style and data loading.
- `output/` - generated figures (git-ignored).

## How to cite

If you use this code, please cite it via `CITATION.cff` (GitHub's "Cite this
repository" button uses this file automatically). The accompanying paper is
"Beyond Stoner-Wohlfarth: Machine-Learning Models and Symbolic Regression of
Hard-Magnet Properties" (in preparation); a preprint link will be added here
once available.

This repository is part of the MaMMoS project:
https://mammos-project.github.io.

## License

MIT, see `LICENSE`.
