# Antropy manuscript contributor guide

Follow the [documentation guide](../AGENTS.md) and edit the numbered sections
listed in the [manuscript index](README.md). Keep the section order in the
[native project profile](project.yaml) and the [standalone replay config](config.yaml)
aligned. Maintain the shared [preamble](preamble.md) and [bibliography](references.bib) here.

Trace changed results through the [reproducibility contract](../reproducibility.md)
to the configured producers. Preserve finite, undefined and infinite outcomes
and their denominators in tables and captions. Use the [native reproduction procedure](../../README.md#reproduce-the-research-artifacts)
to rebuild the [assembled manuscript](../archive/manuscript.md), [claim ledger](claims.json),
resolved sections and [PDF](../../antropy-methods.pdf).

Use the [pinned standalone replay](../template-adaptation.md#replay-the-pdf-from-the-checked-in-results)
in a disposable checkout to render the checked-in values and figures. Use the
[native manifest](../../output/provenance/manifest.json) and [renderer receipt](../../output/provenance/manuscript-template.json)
to inspect repository build evidence, and the [release guide](../releases.md#v031)
for archived v0.3.1 assets.
