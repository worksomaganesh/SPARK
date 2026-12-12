# Pillar 3 — Prompt Optimization

## Purpose

Improve prompt candidates through controlled experimentation against explicit objectives, constraints, and representative data. Optimization is not simply making a prompt longer or asking a model to rewrite itself.

## Scope

This pillar covers candidate generation, search strategies, scoring, human review, dataset discipline, and optimization records. Tools such as DSPy and GEPA may support particular workflows; they are optional integrations, not SPARK requirements or SPARK inventions.

## Optimization contract

Before optimization, define:

- **Target behavior:** what outcome should improve?
- **Objective metric(s):** how will improvement be measured?
- **Hard constraints:** what must not regress or be violated?
- **Evaluation cases:** which examples represent real usage?
- **Baseline:** what current version and results are being compared?
- **Budget:** allowed model calls, time, and cost.
- **Selection rule:** how will candidates be accepted or rejected?

Avoid optimizing a vague scalar score when important qualities conflict. For example, higher task completion may not justify unacceptable privacy, safety, latency, or cost regressions.

## Controlled workflow

1. Freeze and identify the baseline prompt, adapter, model, settings, and dataset.
2. Create development cases and, where feasible, a separate held-out set.
3. Define metrics and hard acceptance thresholds before generating candidates.
4. Generate a bounded set of variants using documented transformations or an optimizer.
5. Evaluate candidates under comparable settings.
6. Inspect per-case failures and trade-offs, not only aggregate scores.
7. Select a candidate only if it meets hard constraints and improves the intended objective.
8. Evaluate the selected candidate on held-out cases.
9. Run regression checks against previously protected behaviors.
10. Record the decision, evidence, cost, and rollback path.

## Optimization approaches

- **Manual refinement:** best for small, interpretable changes and early diagnosis.
- **Template / parameter search:** useful when a prompt has explicit alternatives or configurable components.
- **Example selection:** optimize which demonstrations are included and how representative they are.
- **Programmatic prompt optimization:** frameworks such as DSPy can compile or optimize declarative LM programs against metrics.
- **Evolutionary / reflective search:** approaches such as GEPA explore candidate instructions using feedback and evaluated trajectories. Validate suitability and current implementation details from primary documentation.

These approaches are not interchangeable. Choose based on task, data availability, evaluation reliability, and budget.

## Data discipline and overfitting

Do not repeatedly tune against the final test set. Keep optimization examples separate from held-out evaluation cases where feasible. If data is limited, use careful splits or cross-validation-like procedures and disclose uncertainty. Model-based judges can be biased, inconsistent, or vulnerable to superficial cues; calibrate them with human-reviewed examples.

## Candidate comparison record

| Field | Record |
|---|---|
| Candidate ID | Stable identifier |
| Parent prompt | Baseline ID and version |
| Change hypothesis | Why this change may help |
| Changed components | Exact diff or transformation |
| Objective / constraints | Pre-registered criteria |
| Evaluation setup | Model, adapter, settings, dataset |
| Results | Aggregate and per-case outcomes |
| Cost / latency | Measurement method and units |
| Regressions | Failures and protected metrics |
| Decision | Accept / reject / investigate |
| Reviewer | Human or accountable owner |

## Example hypothesis

“Adding two representative boundary examples will improve correct escalation on ambiguous policy tickets without increasing unsupported policy claims.”

This is testable. “Make the prompt smarter” is not.

## Acceptance criteria

An optimization is accepted only when the comparison is reproducible enough for its intended risk, the baseline is recorded, the objective and constraints are explicit, relevant regressions are checked, and the evidence supports the stated improvement. Report inconclusive results honestly.

## Boundary

Optimization can overfit, exploit weak metrics, increase cost, or degrade unmeasured behaviors. It does not guarantee generalization or replace human product judgment.
