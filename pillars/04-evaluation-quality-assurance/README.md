# Pillar 4 — Evaluation & Quality Assurance

## Purpose

Make prompt quality observable through repeatable tests, explicit criteria, and documented evidence. Evaluation asks how a prompt system behaves on defined cases; it does not certify all future behavior.

## Scope

This pillar defines test design, metrics, evaluators, regression procedures, release gates, and reporting. Promptfoo and other evaluation tools may implement parts of this workflow but remain optional.

## Evaluation layers

1. **Static checks:** required sections, forbidden patterns, schema validity, placeholder detection, and policy linting.
2. **Contract tests:** expected input/output structure, required fields, type checks, and allowed values.
3. **Task tests:** correctness or usefulness on representative task examples.
4. **Robustness tests:** ambiguous, incomplete, noisy, adversarial, and edge-case inputs.
5. **Safety tests:** refusal boundaries, untrusted content handling, sensitive data leakage scenarios, and tool-use constraints.
6. **Operational tests:** latency, token usage, cost, rate limits, and error handling where relevant.
7. **Regression tests:** compare a candidate against a baseline on protected behaviors.

## Dataset design

A useful evaluation set should reflect actual task distribution and include normal cases, boundary cases, known failure cases, and adversarial cases appropriate to risk. Record dataset version, source, inclusion criteria, labels or reference answers, and known gaps. Protect sensitive data and avoid placing secrets in public test fixtures.

Keep candidate-selection data distinct from held-out evaluation data where feasible. Document any leakage or reuse that could make results optimistic.

## Metrics

Choose metrics that match the task:

- classification: precision, recall, F1, confusion matrix;
- extraction: field-level exact match, normalized match, schema validity;
- generation: rubric-based human review, factual support, completeness, relevance;
- tool use: correct tool selection, argument validity, successful completion, unauthorized-attempt rate;
- reliability: failure rate, retry rate, variance across repeated runs;
- operations: latency percentiles, token consumption, cost per successful task.

A single score rarely captures all quality dimensions. Define metric calculations, denominators, thresholds, and treatment of missing outputs.

## Evaluator selection

- Deterministic validators are preferred for machine-checkable contracts.
- Human review is important for nuanced, high-impact, or ambiguous judgments.
- Model-based graders can scale rubric-based assessment but require calibration, spot checks, and bias analysis.
- Pairwise comparisons may help preference judgments but do not establish factual correctness.

Do not treat the model under test as the sole authority on its own correctness.

## Regression procedure

1. Pin prompt, adapter, model, settings, dataset, and evaluator versions.
2. Run baseline and candidate under comparable conditions.
3. Compare aggregate metrics and per-case outcomes.
4. Identify statistically or practically meaningful degradation.
5. Review failures and relevant slices (language, input length, category, risk).
6. Apply release thresholds defined before the run.
7. Store results and reviewer decisions with the artifact version.

For stochastic systems, use repeated runs or uncertainty estimates where the decision warrants them. Avoid interpreting tiny score differences as meaningful without adequate sample size.

## Release gate template

- [ ] Required contract tests pass.
- [ ] Task-level metrics meet pre-defined thresholds.
- [ ] Critical safety and trust-boundary tests pass.
- [ ] No unexplained severe regression exists.
- [ ] Known failures and dataset gaps are documented.
- [ ] Operational limits are within accepted budget.
- [ ] Evaluation record is linked to the candidate version.
- [ ] Accountable reviewer approves release.

## Reporting

Publish tested scope, model and configuration, dataset version, metric definitions, sample size, results, failure examples, and limitations. Never report “100% reliable” from a finite test set.

## Acceptance criteria

An evaluation suite is usable when another practitioner can understand what was tested, reproduce the procedure to a reasonable degree, interpret metrics, and identify what the results do not establish.

## Boundary

Passing a test suite is evidence about tested conditions only. It is not a universal guarantee of correctness, safety, fairness, or future provider behavior.
