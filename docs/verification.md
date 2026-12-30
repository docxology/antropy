# Verification — antropy

Run from a clean checkout with uv and CPython 3.14+:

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

| Surface | Verified by |
| --- | --- |
| Source/test suite | `uv run pytest --cov=src/antropy_hd --cov-branch` and the `verify.yml` workflow |
| Lint/format/types | `ruff check`, `ruff format --check`, `basedpyright` |
| Pipeline artifacts | experiment/study/benchmark/power producers followed by `scripts/validate_artifacts.py` |
| Manuscript | `scripts/build_manuscript.py` and the hydrated sources under `output/manuscript/`; the placeholder-free overview is `docs/manuscript/repository_overview.md` |
| Versioning | The development version agrees across `pyproject.toml`, `antropy_hd.__version__`, `CITATION.cff`, and `CHANGELOG.md` |

## Expected results

All checks exit 0 and artifact validation passes against the regenerated
source-bound manifest; `check_compliance.py --root .` reports all required
checks passed.

The `docs-and-release` CI job runs `tools/check_standards.py`
(version consistency, standard docs, manuscript contract) and
`tools/build_api_docs.py --check` (generated API index freshness).
