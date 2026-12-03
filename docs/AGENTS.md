# Antropy documentation

Route installation and analysis through [getting started](getting-started.md)
and distribution and citation through the [release guide](releases.md).
Use the locked CPython 3.14 commands for current source examples. Link the
frozen v0.3.1 release for claims about its archived assets and checks.

## Manuscript and publication evidence

Edit the numbered [manuscript sources](manuscript/README.md) for changes to
the paper. Keep the section order in the [native profile](manuscript/project.yaml)
and the [standalone replay config](manuscript/config.yaml) aligned. Tables and
captions need to preserve finite, undefined and infinite outcomes and their
denominators. Trace changes to results through the [acceptance contract](reproducibility.md)
and the producers it identifies.

The native builder hashes immediate files in the manuscript source directory
into each new artifact manifest. Follow the
[manuscript contributor guide](manuscript/AGENTS.md) and use the
[reproduction procedure](../README.md#reproduce-the-research-artifacts) when
changing a bound input. Treat the [assembled Markdown](archive/manuscript.md),
root PDF, claim ledger and `output/manuscript/` as generated publication
evidence. Use the [standalone replay](template-adaptation.md#replay-the-pdf-from-the-checked-in-results)
to inspect the checked-in results in a disposable checkout.
