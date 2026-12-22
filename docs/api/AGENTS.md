# Working on the antropy API reference

- Check supported top-level names against
  [`antropy_hd.__all__`](../../src/antropy_hd/__init__.py) and CLI behavior
  against its [handlers](../../src/antropy_hd/cli.py).
- Keep numerical semantics, undefined statuses and units aligned with the
  [configuration](../configuration.md), [methods](../methods-guide.md) and
  [inference](../inference.md) guides. Link those contracts from interface lists.
- Run the [native verification](../reproducibility.md) that covers the
  documented change and the project's pinned manuscript replay.
