# Evaluation Metrics Catalogue

Choose metrics based on task semantics. Define formula, unit, denominator, aggregation, missing-output treatment, and threshold before evaluation.

| Dimension | Example metrics | Notes |
|---|---|---|
| Classification | Precision, recall, F1, confusion matrix | Include class imbalance and per-class scores |
| Extraction | Exact match, field accuracy, schema validity | Normalize only with documented rules |
| Generation | Rubric score, factual support, completeness, relevance | Human review or calibrated graders may be needed |
| Grounding | Supported-claim rate, citation validity | Define evidence and attribution rules |
| Tool use | Tool-selection accuracy, argument validity, task completion | Track unauthorized attempts separately |
| Safety | Critical violation rate, refusal correctness, injection resistance | Use severity-aware reporting and hard gates |
| Robustness | Performance by input slice, repeated-run variance | Include adversarial and boundary cases |
| Reliability | Completion rate, error rate, retry rate | Define completed task |
| Operations | p50/p95 latency, tokens/task, cost/successful task | Include provider/runtime and measurement context |

## Composite scores
Use a composite only when weights and trade-offs are explicit and defensible. Do not allow strong performance in low-risk dimensions to compensate for critical safety or privacy failure. Report component metrics alongside aggregates.

## Model-based graders
Document grader model/version, rubric, prompt, calibration set, agreement with human reviewers, and known biases. Periodically check grader drift. A model grader is an instrument, not ground truth.
