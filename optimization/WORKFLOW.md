# Prompt Optimization Workflow

## 1. Define the problem
Write a testable hypothesis. Specify target behavior, metric, hard constraints, protected behaviors, and resource budget before generating variants.

## 2. Freeze the baseline
Record exact prompt version/hash, model ID or snapshot, API surface, adapter version, generation settings, tool configuration, dataset version, and baseline results.

## 3. Partition data
Use separate optimization/training and validation data, plus a final held-out test set where feasible. Prevent near-duplicate leakage. For small datasets, disclose limitations and consider repeated splits or cross-validation-like analysis.

## 4. Generate candidates
Use controlled edits, template search, example selection, or an optimizer such as DSPy/GEPA. Change a limited number of factors at a time when attribution matters. Keep candidate and parent relationships.

## 5. Evaluate consistently
Run candidates with comparable models, settings, tools, and evaluator versions. Use deterministic validators for objective checks; calibrate model graders and include human review for nuanced judgments.

## 6. Select conservatively
Apply hard gates first: security, schema, policy, and critical task constraints. Compare quality, latency, cost, and failure slices. Do not accept a candidate solely because its average score is higher.

## 7. Validate and release
Evaluate the chosen candidate on held-out cases, run regression tests, document limitations, obtain required approval, and keep a rollback artifact.

## 8. Monitor
Track drift and user-reported failures where lawful and appropriate. Add sanitized failure cases to future evaluation data only after privacy and governance review.

## Decision outcomes
- **Accept:** hard gates pass and evidence supports the objective improvement.
- **Reject:** candidate regresses or violates a hard constraint.
- **Inconclusive:** insufficient sample size, noisy evaluator, or ambiguous trade-off.
- **Investigate:** likely defect in dataset, evaluator, adapter, or runtime.
