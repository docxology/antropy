# Contributing

Use the [public source quickstart](getting-started.md) for numerical CLI checks
on CPython 3.14. Run the development suite and artifact checks in the
[provisioned native environment](reproducibility.md#native-environment-and-public-reader). Keep numerical source
independent of manuscript and plotting infrastructure. Each estimator needs a primary-source
definition, explicit input meaning, units, normalization, degeneracy handling and
resource policy. Spatial extensions must be labeled as extensions.

Reproduce defects using real arrays, files or subprocesses. Add an independently
computed numerical oracle or analytical example, and an input that demonstrates
the check can fail. Mocking frameworks and silent error fallbacks are prohibited.
Run lint, strict type checking, source branch-inclusive coverage at 90 percent,
infrastructure coverage at 60 percent, artifact validation, build and isolated
wheel checks. Regenerate artifacts after changing bound inputs.

The hosted `verify` workflow runs the full contract suite with Pandoc,
Pandoc-crossref and XeLaTeX. Its `minimum-python` job installs the declared
CPython 3.14 minimum, runs `ruff` and `basedpyright`, and executes every
non-native test module with the locked development environment. The six
native-rendering modules (`tests/test_artifact_roundoff.py`,
`tests/test_artifacts.py`, `tests/test_manuscript.py`,
`tests/test_manuscript_power.py`, `tests/test_manuscript_verification.py` and
`tests/test_publication.py`) run in `contracts`, which has the full toolchain.

Changes to scientific conventions require a documented rationale and independent
review. Do not infer a DOI, novelty claim or empirical result. Public release and
application-specific scientific validation are separate acceptance decisions.
