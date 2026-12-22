# antropy API index

Install `antropy-hd` and import `antropy_hd`. The
[package initializer](../../src/antropy_hd/__init__.py) declares the supported
top-level Python exports in `__all__`. Use the [configuration guide](../configuration.md)
for argument and data contracts, and the [methods guide](../methods-guide.md)
when choosing a measure.

| Surface | Names exported from `antropy_hd` | Source and contract |
| --- | --- | --- |
| High-dimensional templates | `hdse`, `sample_entropy`, `approximate_entropy`, `fuzzy_entropy` | [Implementation](../../src/antropy_hd/template_entropy.py) · [Embedding, distance, match and exclusion conventions](../implementation-contract.md) |
| Local distributions | `distribution_entropy` | [Implementation](../../src/antropy_hd/distribution.py) · [Histogram-based local distance entropy](../methods-guide.md) |
| Probability and information | `shannon_entropy`, `renyi_entropy`, `tsallis_entropy`, `histogram_entropy`, `joint_entropy`, `conditional_entropy`, `mutual_information`, `jensen_shannon_divergence` | [Implementation](../../src/antropy_hd/information.py) · [Input meaning, support, units and interpretation](../methods-guide.md) |
| Ordinal patterns | `permutation_entropy`, `weighted_permutation_entropy` | [Implementation](../../src/antropy_hd/ordinal.py) · [Spatial embeddings and ordinal conventions](../methods-guide.md) |
| Spectrum and singular values | `spectral_entropy`, `svd_entropy` | [Implementation](../../src/antropy_hd/spectral.py) · [FFT and SVD method selection](../methods-guide.md) |
| Scales | `coarse_grain`, `multiscale_entropy` | [Implementation](../../src/antropy_hd/multiscale.py) · [Coarse-graining and per-scale estimates](../methods-guide.md) |
| General complexity | `ComplexityConfig`, `ComplexityEstimate`, `ComplexityMeasure`, `estimate_complexity` | [Implementation](../../src/antropy_hd/complexity.py) · [Typed measure selection and estimate diagnostics](../methods-guide.md) |
| Fixed-alphabet complexity | `StatisticalComplexityConfig`, `statistical_complexity` | [Implementation](../../src/antropy_hd/statistical.py) · [Fixed support and statistical complexity](../methods-guide.md) |
| Symbolization | `SymbolizationConfig`, `SymbolizationResult`, `fixed_alphabet` | [Implementation](../../src/antropy_hd/symbolization.py) · [Alphabet configuration and typed outputs](../configuration.md) |
| Replicate inference | `binomial_interval`, `bootstrap_interval`, `holm_adjust`, `permutation_test` | [Implementation](../../src/antropy_hd/inference.py) · [Exchangeability, intervals, and declared test families](../inference.md) |
| Inference options and results | `Alternative`, `BootstrapConfig`, `InferenceStatus`, `IntervalResult`, `Mode`, `Pairing`, `PermutationConfig`, `PermutationResult` | [Implementation](../../src/antropy_hd/inference_models.py) · [Pairing, tails, modes and result status](../inference.md) |
| Embedding, matches and results | `EmbeddingConfig`, `EntropyResult`, `Exclusion`, `MatchConfig`, `Metric`, `Status` | [Implementation](../../src/antropy_hd/models.py) · [Input shape and status, units, counts and provenance](../configuration.md) |
| Exceptions | `AntropyError`, `ParameterError`, `ResourceError` | [Implementation](../../src/antropy_hd/errors.py) · [Invalid settings and resource guards](../configuration.md) |

## Command-line and implementation boundaries

The [command entry point](../../pyproject.toml) installs `antropy-hd`.
The CLI [command handlers](../../src/antropy_hd/cli.py) own file loading,
configuration parsing and JSON output. The
[inference adapter](../../src/antropy_hd/cli_inference.py) handles file-backed
comparison. The [source quickstart](../getting-started.md) shows commands and
examples for the locked numerical environment.

| Command | Inputs and result |
| --- | --- |
| `version` | Prints the installed distribution version as text. |
| `methods` | Prints a JSON map of registered method names and their expected input kinds. |
| `analyze INPUT` | Reads one numeric CSV grid or NPY array. The default measure is `hdse`. `--parameters` takes a JSON object. The response is a batch envelope with one result under `results.analysis`. |
| `batch INPUT --config FILE` | Reads the same array formats and a batch configuration JSON file. Results are keyed by analysis ID. |
| `compare FIRST SECOND --config FILE` | Reads two one-dimensional observation vectors from CSV or NPY and a permutation configuration JSON file. The response contains `test` and the digests of the consumed files. |
| `plan --shape JSON` | Takes axis lengths and an optional `--config` JSON object. Reports required work and resource feasibility without reading an observation array. A valid plan can return `feasible: false`. |

JSON-producing commands print to stdout by default. `analyze`, `batch`,
`compare` and `plan` accept `--output` and refuse to replace existing files
unless `--overwrite` is set. Their handlers report input, validation and
file errors on stderr with exit status `2`.

An `EntropyResult` exposes `measure`, `value`, `status`, `n_observations`,
`parameters`, and `diagnostics`. In strict JSON, both `undefined` and
`infinite` carry `value: null`. Read the status to distinguish them.
Invalid parameters can raise `ParameterError` in Python, and an exact
request that exceeds a resource limit can raise `ResourceError`. Both
derive from `AntropyError`, a `ValueError`. See the
[result model](../../src/antropy_hd/models.py) and
[configuration and input rules](../configuration.md).

[Batch orchestration](../../src/antropy_hd/orchestration.py) connects the
CLI's file-backed requests to numerical methods. The
[workspace planning guide](../computational-complexity.md) covers the supported
planning command. Research and publication entry points live under
[`scripts/`](../../scripts) and follow the
[reproduction contract](../reproducibility.md).

Read the result status and count fields alongside an estimate. Exact units and
the handling of undefined or infinite results are documented in the
[methods guide](../methods-guide.md).
