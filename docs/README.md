# Documentation

antropy provides native-dimensional entropy and complexity methods, explicit
result states, computational planning and replicate inference. The distribution
is `antropy-hd`; import it as `antropy_hd`. Return to the
[project overview](../README.md) for the scope and development checks.

These pages follow the current `main` branch. For the v0.3.1 release bundle, use
the [tagged documentation](https://github.com/docxology/antropy/tree/v0.3.1/docs)
and [v0.3.1 downloads](https://github.com/docxology/antropy/releases/tag/v0.3.1).
Documentation updates on `main` do not regenerate or replace those release assets.

## Start here

1. [Getting started](getting-started.md): install a source checkout, analyze the
   existing demo, inspect a plan and run the four strict YAML examples.
2. [Methods guide](methods-guide.md): choose a measure by input meaning,
   geometry, units and interpretation; preserve undefined and infinite outcomes.
3. [Configuration and API](configuration.md): configure embeddings and matches,
   understand CSV/NPY input and read the result/provenance fields.
   The [API index](api/README.md) maps the package exports and CLI to source.
4. [Computational work and memory](computational-complexity.md): inspect exact
   scheduled work, feasibility and the limits of the workspace guard.

## Choose the next task

| Task | Guide |
| --- | --- |
| Understand HDSE conventions, exclusions and extensions | [Implementation contract](implementation-contract.md) and [primary sources](sources-related.md) |
| Explore spatial geometry, fixed alphabets, planning or replicate inference | [Runnable examples and YAML controls](../examples/README.md) |
| Compare declared independent or paired observations | [Inference assumptions and contracts](inference.md) |
| Understand the synthetic prospective power design | [Power protocol](power-design.md) |
| Inspect field generation, pairing and native-versus-flattened comparisons | [Replicated study design](study-design.md) |
| Reproduce research outputs and check their provenance | [Reproduction commands](../README.md#reproduce-the-research-artifacts) and [acceptance contract](reproducibility.md) |
| Download and verify a released package | [Release installation and verification](releases.md) and [changelog](../CHANGELOG.md) |
| Change code or report a vulnerability | [Contributing](contributing.md) and [security reporting](../SECURITY.md) |

## Read the manuscript

The [repository methods PDF](../antropy-methods.pdf) and
[v0.3.1 PDF asset](https://github.com/docxology/antropy/releases/download/v0.3.1/antropy-methods.pdf)
contain this project's generated manuscript. Verify downloaded release assets with
the accompanying [SHA256SUMS](https://github.com/docxology/antropy/releases/download/v0.3.1/SHA256SUMS)
as described in the [release guide](releases.md#download-verify-and-install).
The version-specific archive identifier is
[DOI 10.5281/zenodo.23306201](https://doi.org/10.5281/zenodo.23306201); the
[release entry](releases.md#v031) records its publication scope.
The supplied published source paper is not redistributed.

The [manuscript guide](manuscript/README.md) links the editable sections,
native publication profile and pinned PDF replay. The [assembled Markdown](archive/manuscript.md)
is the generated text of the native manuscript. The [archive guide](archive/README.md)
maps that assembly and the initial authoring scaffold. The [native Template integration](template-integration.md)
documents how the release builder pins and verifies its renderer. Consult the
[reproducibility guide](reproducibility.md) for scientific replay and acceptance.
The synthetic examples and studies characterize the implementation under the
declared designs. Their scope is separate from empirical findings or
application-specific sample-size recommendations.
