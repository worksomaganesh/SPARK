# SPARK v2.0 — Benchmarks

SPARK benchmarks are repeatable evaluation protocols and versioned synthetic or appropriately licensed datasets. They are not leaderboard claims or guarantees of model quality.

## Benchmark assets
- [Protocol](PROTOCOL.md) — controlled comparison and reporting rules.
- [Dataset card](DATASET-CARD.md) — provenance, intended use, and limitations.
- [Results directory](results/README.md) — report schema and publication rules.
- [Mini extraction fixture](datasets/mini-extraction.jsonl) — synthetic extraction cases.
- [Mini classification fixture](datasets/mini-classification.jsonl) — synthetic classification cases.

## Principles
- Publish test inputs and expected outputs where rights and privacy permit.
- Pin dataset versions and compute hashes before runs.
- Separate optimization, validation, held-out test, and regression data.
- Compare configurations under declared and fair resource budgets.
- Report failures and uncertainty, not only aggregate scores.
- Never invent results; distinguish illustrative examples from measured experiments.
