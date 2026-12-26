# antropy — repository overview (resolved source summary)

antropy (`antropy-hd`, import `antropy_hd`) is a dimension-agnostic entropy and
spatial complexity analysis package with typed estimators, replicate inference
helpers, CLI commands, reproducible study/benchmark/power pipelines, and a
manuscript under `docs/manuscript/`.

## Scope

The public package exports high-dimensional template entropies, local
distribution entropy, probability/information measures, ordinal patterns,
spectral and SVD entropies, multiscale analysis, configurable complexity and
statistical complexity, symbolization, and inference intervals/tests. The
authoritative export list is `antropy_hd.__all__` and the API index in
`docs/api/README.md`.

## Verification

The repository is verified from the project interpreter through the `verify`
GitHub Actions workflow:

```bash
uv sync --frozen
uv run ruff check .
uv run ruff format --check .
uv run basedpyright
uv run python scripts/run_experiments.py --plan config/experiment_plan.yaml
uv run python scripts/run_study.py --plan study_plan.yaml
uv run python scripts/benchmark_complexity.py --plan benchmark_plan.yaml
uv run python scripts/run_power.py --plan power_plan.yaml
uv run python scripts/build_manuscript.py
uv run python scripts/validate_artifacts.py
uv run pytest --cov=src/antropy_hd --cov-branch
```

## Provenance and limits

The full scientific manuscript remains under `docs/manuscript/`; its
hydration tokens are filled by the repository's own producers from
`output/data/manuscript_variables.json`. This overview is a placeholder-free
summary for the standalone repository-standard view and makes no new
quantitative claims beyond the tracked artifacts.
