# Evaluation Methodology

## 1. Define success
Translate the task objective into observable criteria. Identify required behavior, forbidden behavior, acceptable uncertainty, and critical failure conditions.

## 2. Build representative cases
Include typical inputs, boundary cases, ambiguous or incomplete requests, known failures, and risk-based adversarial cases. Record provenance, version, labeling procedure, and gaps.

## 3. Select evaluators
- Deterministic assertions for exact fields, schemas, allowed values, and programmatic outcomes.
- Human review for nuance, factual support, tone, and high-impact decisions.
- Model-based graders for scalable rubric judgments only after calibration and spot checks.

Use multiple signals when a single metric is easy to game or misses important dimensions. Do not treat the model under test as the sole authority on its correctness.

## 4. Run comparable tests
Pin prompt, provider, model, API surface, adapter, generation settings, tool configuration, evaluator, and dataset versions. Repeat stochastic runs when variability can affect decisions.

## 5. Analyze beyond aggregates
Inspect per-case failures, confusion matrices, severity, language/input-length/task slices, latency percentiles, cost, and uncertainty. A higher average can hide a critical subgroup regression.

## 6. Apply release gates
Predefine minimum task quality, critical safety gates, operational budgets, and review requirements. Document exceptions and residual risk.

## 7. Report honestly
State scope, sample size, conditions, results, failure examples, and limitations. Never infer universal reliability from a finite benchmark.
