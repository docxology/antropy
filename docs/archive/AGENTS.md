# Antropy archive maintenance

The [archive map](README.md) routes readers to the generated manuscript and
the historical 0.1.0 template. Follow the
[manuscript contributor guide](../manuscript/AGENTS.md) for authored changes.

The [native builder](../../scripts/build_manuscript.py) produces
`manuscript.md` from the [ordered source profile](../manuscript/project.yaml).
Use the [reproduction procedure](../../README.md#reproduce-the-research-artifacts)
in a disposable checkout and compare the [native manifest](../../output/provenance/manifest.json)
when regenerating the reader. Preserve `template.md` as the initial authoring record.

Check archive links against current tracked paths and the selected release tag.
Use the [release verification guide](../releases.md#download-verify-and-install)
when citing frozen v0.3.1 assets.
