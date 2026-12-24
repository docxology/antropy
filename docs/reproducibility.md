# Reproducibility and acceptance

## Native environment and public reader

The native manuscript and full development checks require the pinned
`research-project-template[rendering]` VCS dependency installed from the exact
public commit recorded in [the lock](../uv.lock). `uv sync --frozen` fetches that
revision without authentication. Full regeneration also requires the system
toolchain listed in [the native workflow](../.github/workflows/verify.yml).

The native validator requires the recorded VCS URL and commit and checks the
installed Python and Lua files against the package RECORD; a wheel installation
alone does not satisfy that provenance contract. The hosted `verify` workflow
runs these checks in `contracts`; its `minimum-python` job runs lint, strict type
checking and every non-native test module on the declared CPython 3.14 minimum.

Read the [retained manuscript](../antropy-methods.pdf) and its
[provenance manifest](../output/provenance/manifest.json). The
[pinned standalone replay](template-adaptation.md#replay-the-pdf-from-the-checked-in-results)
uses the committed values and figures for a reader check. For the numerical CLI
and runnable examples, use the [public source quickstart](getting-started.md).

## Scientific producers and acceptance

`config/experiment_plan.yaml` specifies the seed, input shapes, structures, tolerances,
local embedding shape, signal period, mixture amplitude, histogram bins and
resource budgets. The validated plan rejects extra fields, duplicate designs,
infeasible shapes and nonfinite parameters. Each generated field uses a
SeedSequence derived from the plan seed, shape and structure position; tolerance
sweeps reuse the same field. Every plan field contributes to execution or a
resource bound.

In the provisioned native environment, run the research commands in the README
in order from the baseline through manuscript validation. `study_plan.yaml` separately defines
paired replacement controls, independent trial seeds, fixed alphabet and native
geometry; `benchmark_plan.yaml` defines real timed kernel requests. Their exact
schemas and replay policies are documented in [study design](study-design.md).
Missing results prevent manuscript generation; missing or changed artifacts
prevent acceptance. Ordered source sections are hydrated from actual reports
and the validated publication profile through the pinned template package.
The SHA-256 inventory includes source/configuration inputs, generated NPY arrays,
JSON batches, CSV rows, all selected figures, resolved sections, native compiler
outputs, template receipt, source manuscript and PDF.
`power_plan.yaml` supplies independent whole-field contrasts, stochastic nulls,
fixed analysis families, group-size grids, outer repetitions, inner resampling,
uncertainty levels and hard work limits. Complete pools, per-subject estimates,
actual decisions, all denominators and canonical CSV projections are retained;
the gate independently replays fields, kernels, tests, adjustment and intervals.
[Power design](power-design.md) states dependence across pool prefixes,
unavailable-decision policy, prospective scope and statistical limitations.
Examples read separate strict YAML plans and compose reusable helpers rather
than embed generation or inferential constants in their entry points.

The manifest is written last. It does not authenticate itself; a reviewed commit
or release records the manifest's identity externally. The manuscript builder
also copies `output/pdf/antropy-methods.pdf` to the repository root as
`antropy-methods.pdf`. Both copies are included in the manifest, and validation
requires them to be byte-identical; a missing or differing root copy fails.

The checked-in native manifest binds the source inputs and outputs from its
publication build. Later edits to tracked code can invalidate those input hashes
even when the manuscript and PDF stay byte-for-byte identical. For current-source
acceptance, run the [full research reproduction commands](../README.md#reproduce-the-research-artifacts)
in a disposable checkout and validate the newly generated manifest. For a reader
check from the committed values and figures, use the
[pinned standalone replay](template-adaptation.md#replay-the-pdf-from-the-checked-in-results).
Its reports establish reader provenance for those inputs. The native validator
separately checks that the source inputs match the native manifest.

The v0.3.1 release refreshes manuscript rendering and its renderer receipt while
retaining the scientific producer snapshots and their original execution
identities. Rendering does not regenerate those studies. Consult the
[release entry](releases.md#v031) and its `release-verification.json` for the
separate scope of scientific replay, renderer, package and archival checks.

The validator independently checks the required artifact floor, nonempty files,
relative path confinement, byte counts and hashes, input-file and canonical-array
hashes, consumed configuration hashes, exact batch/CSV analysis coverage, estimate
values and statuses, effective parameter/diagnostic details, CSV binding in the
manuscript, PNG geometry and PDF text/provenance. The expanded validators replay
every study, benchmark and power result, check complete matrices, verify exact summary
and timing arithmetic, and regenerate manuscript values and hydrated text.
Native renderer identity, configuration, source inventory, ordered sections,
TeX, TOC and PDF are checked against the renderer receipt. Adversarial tests remove files,
change results and weaken manifests to confirm rejection. Hash consistency is a
custody control; numerical oracle tests provide separate algorithm evidence.

Synthetic design replay uses a separate, bounded floating-point equivalence rule.
The stored NPY shape must match exactly, and both stored and replayed arrays must
contain only finite values before any tolerance comparison. A finite plan can
still overflow during synthesis; that replay fails closed. For each stored value x and replayed
reference y in a d-dimensional field, the replay comparison accepts only
`abs(x-y) <= 2*gamma_k*max(1,abs(y))`, where `epsilon = 2^-52`,
`k = 16 + 8*d`, and `gamma_k = k*epsilon/(1-k*epsilon)`. Relative tolerance is
zero; the displayed expression is the complete per-element absolute envelope.
The factor two budgets two platform implementations, the dimension term budgets
axiswise phase/trigonometric/sum work, and the fixed term conservatively budgets
scaling, Gaussian transformation and mixture operations. The unit-scale floor
allows cancellation near zero. This is an explicit float64 replay acceptance
policy, not a universal proof of every platform's transcendental-library error.
Differences outside the envelope fail closed, including genuinely reseeded data
with coherently recomputed provenance. Extreme numerical designs whose replay
error exceeds this budget require investigation rather than a larger hidden
tolerance.

This equivalence applies only when checking a synthetic field against the live
plan's regenerated reference. SHA-256 and byte counts for manifest files, the
actual NPY file hash, canonical stored-array identity, configuration hashes, CSV
values/statuses and report/manuscript bindings remain exact. A one-ULP alteration
without re-authenticated file and report hashes still fails. Accepted replay
roundoff does not change stored arrays or estimates, smooth entropy thresholds,
or imply that regenerated entropy estimates are bit-identical across platforms.

The initial hosted run
[37978727833](https://github.com/docxology/antropy/actions/runs/37978727833)
passed its numerical/tooling gates but failed the former bit-identical synthetic
replay check on Linux. That failure remains part of the project record. Regression
controls reproduce it with a one-ULP real NPY difference, require strict custody
checks to pass after legitimate recomputation, and reject the first binary64 step
outside an independently derived exact-rational envelope.

Synthetic fields are implementation demonstrations. No experiment in the source
paper, biological finding, classification accuracy or application-specific
validation is claimed. Undefined and infinite estimates are preserved in CSV,
JSON, tables and figure annotations. The published source PDF is never an artifact
input or output in this repository.

Development checks run with the frozen uv lock. Source branch-inclusive coverage
must exceed 90 percent; research infrastructure coverage must exceed 60 percent.
The installed-wheel check creates a real isolated environment, installs the wheel
and executes CLI analysis from a temporary directory outside the checkout.
Rendering inspection is a separate visual acceptance step: text extraction and
file hashes alone cannot prove page layout. Independent review is required before
the initial public push.
