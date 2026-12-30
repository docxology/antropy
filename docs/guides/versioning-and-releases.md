# Versioning and releases

`antropy` uses calendar versions (YYYY.M.D) for new development. The version
must agree in `pyproject.toml`, the package `__version__` when present,
`CITATION.cff`, and the newest versioned `CHANGELOG.md` heading.

Cite development checkouts by their Git commit. The [original deposit metadata](../releases/v0.3.1.zenodo.json)
identifies [v0.3.1](../releases.md#v031). The root `.zenodo.json`
describes development and points back to this release.
The checked-in native publication files retain their build provenance.

Before release: regenerate derived docs, run tests, add release notes under
`docs/releases/`, and tag only with maintainer authorization. Never move or
delete tags or minted DOIs.
