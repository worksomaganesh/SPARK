# SPARK Benchmark Protocol

## 1. Purpose
Compare prompt-system configurations on declared tasks under reproducible conditions. A benchmark evaluates a specific configuration at a specific time; it does not establish a universal provider ranking.

## 2. Benchmark identity
Record benchmark ID/version, task definition, intended use, dataset hashes, prompt hashes, model IDs/snapshots, API surface, adapter version, evaluator version, date, region/configuration where relevant, and runner/runtime version.

## 3. Dataset partitions
Use optimization/train data for candidate generation, validation data for selection, held-out test data for final reporting, and a separate regression suite for protected behaviors. Prevent near-duplicate leakage. If the dataset is too small for clean partitions, disclose reuse and uncertainty; do not claim an independent test.

## 4. Comparison controls
- Keep the canonical task and output contract constant.
- Document every provider-specific prompt transformation.
- Pin model snapshots where available; floating aliases must be recorded as such.
- Use comparable token/call/time budgets and disclose unavoidable differences.
- Record generation settings, tools, retry policy, caching, and concurrency.
- Use the same tests and evaluator versions for compared configurations.
- Repeat stochastic tasks enough to estimate variability for the decision's risk.

## 5. Metrics
Select task-specific metrics before testing. Report quality, schema/contract pass rate, safety failures, refusal/error rate, latency percentiles, token use, and cost per successful task where applicable. Report component metrics even when a composite score is used.

## 6. Statistical and practical interpretation
Report sample size, confidence intervals or other uncertainty estimates where appropriate, and per-case/slice outcomes. Small differences on small samples should be labeled inconclusive unless they are operationally meaningful and adequately supported. Do not equate statistical significance with practical importance.

## 7. Failure analysis
Publish representative successes and failures, categories, severity, known data gaps, and evaluator limitations. Redact sensitive content. Do not expose secrets or confidential prompts.

## 8. Result status
Use one of:
- **Measured:** completed run with recorded configuration and evidence.
- **Illustrative:** example only; no actual evaluation.
- **Inconclusive:** insufficient or noisy evidence.
- **Not run:** no evaluation performed.

## 9. Publication checklist
- [ ] Dataset and prompt versions/hashes recorded.
- [ ] Model, API, adapter, and evaluator versions recorded.
- [ ] Partitions and leakage controls described.
- [ ] Metrics and budgets predeclared.
- [ ] Sample size and uncertainty disclosed.
- [ ] Failures and limitations reported.
- [ ] Results labeled accurately; no unsupported ranking.
