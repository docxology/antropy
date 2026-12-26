# API index — antropy

The maintained API reference is [`README.md`](README.md) in this directory.
It maps every supported export from `antropy_hd.__all__` to its implementation
module and contract page.

| Surface | Source module |
| --- | --- |
| `hdse`, `sample_entropy`, `approximate_entropy`, `fuzzy_entropy` | `src/antropy_hd/template_entropy.py` |
| `distribution_entropy` | `src/antropy_hd/distribution.py` |
| `shannon_entropy`, `renyi_entropy`, `tsallis_entropy`, `histogram_entropy`, `joint_entropy`, `conditional_entropy`, `mutual_information`, `jensen_shannon_divergence` | `src/antropy_hd/information.py` |
| `permutation_entropy`, `weighted_permutation_entropy` | `src/antropy_hd/ordinal.py` |
| `spectral_entropy`, `svd_entropy` | `src/antropy_hd/spectral.py` |
| `coarse_grain`, `multiscale_entropy` | `src/antropy_hd/multiscale.py` |
| `ComplexityConfig`, `ComplexityEstimate`, `ComplexityMeasure`, `estimate_complexity` | `src/antropy_hd/complexity.py` |
| `StatisticalComplexityConfig`, `statistical_complexity` | `src/antropy_hd/statistical.py` |
| `SymbolizationConfig`, `SymbolizationResult`, `fixed_alphabet` | `src/antropy_hd/symbolization.py` |
| `binomial_interval`, `bootstrap_interval`, `holm_adjust`, `permutation_test` | `src/antropy_hd/inference.py` |
| CLI (`antropy-hd`) | `src/antropy_hd/cli.py`, `src/antropy_hd/cli_inference.py` |

See [`../configuration.md`](../configuration.md), [`../methods-guide.md`](../methods-guide.md),
and [`../implementation-contract.md`](../implementation-contract.md) for inputs,
units, conventions, and resource guards.
