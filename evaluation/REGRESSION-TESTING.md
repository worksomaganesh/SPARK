# Prompt-System Regression Testing

Regression testing checks whether a prompt, model, adapter, or tool change damages previously protected behavior.

## Baseline record
Pin prompt hash/version, model ID/snapshot, API surface, adapter version, generation settings, tool contracts, dataset version, evaluator version, and prior results.

## Test categories
- Contract and schema tests.
- Known task successes and failures.
- Boundary and ambiguity cases.
- Safety, refusal, injection, and data-boundary cases.
- Tool selection, argument, authorization-attempt, and side-effect cases.
- Operational limits and failure handling.

## Procedure
1. Identify changed component and expected impact.
2. Run the same versioned suite on baseline and candidate.
3. Compare aggregate and per-case results.
4. Investigate critical regressions before considering average gains.
5. Repeat stochastic tests when variance matters.
6. Apply predeclared quality and safety gates.
7. Store reports and reviewer decision with artifact versions.
8. Roll back or explicitly accept documented residual risk.

Re-run relevant suites after prompt edits, provider/model migration, adapter or API changes, tool/schema changes, dataset/evaluator updates, or material production drift.

A regression suite is a risk-control mechanism, not proof of no regressions outside its coverage.
