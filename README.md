# Beyond Stoner-Wohlfarth: figure reproduction

This repository reproduces every figure of the paper "Beyond Stoner-Wohlfarth:
machine-learning models and symbolic regression of hard-magnet properties"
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

## Provenance

The data in `data/` was produced by the MaMMoS ML-models pipeline:
https://github.com/MaMMoS-project/ML-models. Trained models are published on
HuggingFace under the `mammos-ai` organisation. `data/single_grain_cube_50nm_aligned.csv`
is the micromagnetic simulation dataset; the remaining CSVs and `metrics.json`
are the pipeline's forward/inverse/analytical/symbolic-regression/chain
-validation results used directly by the figure scripts. The hard/soft
magnet clustering (k-means on `Ms` and `Mr/Ms`) is re-run here from a small
vendored copy of the pipeline's clustering routine (see `scripts/_data.py`)
so that this repository has no runtime dependency on the ML-models
pipeline itself.

## Figure map

| Paper figure | Script | Output files |
| --- | --- | --- |
| Fig. 1 | `scripts/fig01_correlation.py` | `correlation.pdf` |
| Fig. 2 | `scripts/fig02_kmeans.py` | `kmeans.pdf` |
| Fig. 3 | `scripts/fig03_kappa.py` | `kappa.pdf` |
| Fig. 4 | `scripts/fig04_hc_analytical.py` | `hc_sw.pdf`, `hc_kron.pdf` |
| Fig. 5 | `scripts/fig05_mr_analytical.py` | `mr_analytical.pdf` |
| Fig. 6 | `scripts/fig06_bhmax_analytical.py` | `bhmax_analytical.pdf` |
| Fig. 7 | `scripts/fig07_forward_rf.py` | `forward_hc_train.pdf`, `forward_hc_test.pdf`, `forward_mr_train.pdf`, `forward_mr_test.pdf`, `forward_bhmax_train.pdf`, `forward_bhmax_test.pdf` |
| Fig. 8 | `scripts/fig08_fi_forward.py` | `fi_forward.pdf` |
| Fig. 9 | `scripts/fig09_sr_forward.py` | `sr_forward_hc_train.pdf`, `sr_forward_hc_test.pdf`, `sr_forward_mr_train.pdf`, `sr_forward_mr_test.pdf`, `sr_forward_bhmax_train.pdf`, `sr_forward_bhmax_test.pdf` |
| Fig. 10 | `scripts/fig10_inverse_rf.py` | `inverse_ms_train.pdf`, `inverse_ms_test.pdf`, `inverse_a_train.pdf`, `inverse_a_test.pdf`, `inverse_k_train.pdf`, `inverse_k_test.pdf` |
| Fig. 11 | `scripts/fig11_fi_inverse.py` | `fi_inverse.pdf` |
| Fig. 12 | static asset | `workflow.png` (copied from `assets/`, not generated) |
| SI Fig. 1 | `scripts/si01_msk_plane.py` | `msk_plane.pdf` |
| SI Fig. 2 | `scripts/si02_coverage_ms_a.py` | `coverage_ms_a.pdf` |
| SI Fig. 3 | `scripts/si03_coverage_a_k.py` | `coverage_a_k.pdf` |
| SI Fig. 4 | `scripts/si04_excl_a_forward.py` | `si_excl_a_hc_train.pdf`, `si_excl_a_hc_test.pdf`, `si_excl_a_mr_train.pdf`, `si_excl_a_mr_test.pdf`, `si_excl_a_bhmax_train.pdf`, `si_excl_a_bhmax_test.pdf` |
| SI Fig. 5 | `scripts/si05_excl_a_fi.py` | `si_excl_a_fi.pdf` |
| SI Figs. 6-8 | `scripts/si06_chain_validation.py` | `chain_validation_hc.pdf`, `chain_validation_mr.pdf`, `chain_validation_bhmax.pdf` |

## Layout

- `data/` - committed input and results CSVs plus `metrics.json`.
- `assets/workflow.png` - static pipeline diagram, copied into `output/` by `pixi run figures`.
- `scripts/` - one script per paper figure, plus `_style.py` and `_data.py` for shared plotting style and data loading.
- `output/` - generated figures (git-ignored).

## License

MIT, see `LICENSE`.
