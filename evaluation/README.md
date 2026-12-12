# SPARK v2.0 — Evaluation

Evaluation makes prompt-system behavior observable under declared test conditions. It does not certify all future inputs or guarantee correctness.

## Evaluation layers
- Static prompt and configuration checks.
- Input/output contract and schema validation.
- Task-level quality tests.
- Robustness and edge-case tests.
- Safety and adversarial tests.
- Operational measurements (latency, token usage, cost, failure rate).
- Regression tests against protected behaviors.

## Guides
- [Evaluation methodology](METHODOLOGY.md)
- [Metrics catalogue](METRICS.md)
- [Dataset and split discipline](DATASETS.md)
- [Regression testing](REGRESSION-TESTING.md)
- [Promptfoo integration](PROMPTFOO.md)
- [Evaluation report template](REPORT-TEMPLATE.md)

Promptfoo is an optional third-party evaluation and red-team tool. See the [Promptfoo integration example](../integrations/PROMPTFOO.md) and [sample configuration](../integrations/promptfoo/promptfooconfig.yaml). Other harnesses are valid. Keep evaluation definitions portable where practical.

## Principles
1. Predefine metrics and thresholds.
2. Keep held-out data separate from optimization.
3. Prefer deterministic checks where possible.
4. Calibrate model-based graders with human-reviewed examples.
5. Report sample size, model/configuration, dataset version, and limitations.
6. Treat security and critical constraints as gates, not merely weighted score components.
