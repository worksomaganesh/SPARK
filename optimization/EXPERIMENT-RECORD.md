# Prompt Optimization Experiment Record

Copy this template for each experiment. Do not store secrets or unnecessary personal data.

## Identity
- Experiment ID:
- Owner / reviewer:
- Date:
- Status: planned / running / accepted / rejected / inconclusive

## Hypothesis
- Behavior to improve:
- Expected mechanism:
- Risks / protected behaviors:

## Frozen baseline
- Prompt ID, version, and hash:
- Model ID / snapshot:
- Provider API surface:
- Adapter version:
- Runtime / tool configuration:
- Generation settings:

## Data and evaluation
- Optimization dataset/version:
- Validation dataset/version:
- Held-out test dataset/version:
- Dataset size and known gaps:
- Metric definitions and evaluator versions:
- Hard thresholds and release gates:

## Search configuration
- Method / optimizer:
- Package version:
- Optimizer configuration:
- Random seed (if applicable):
- Candidate / rollout / token / time budget:
- Estimated and actual cost:

## Results
| Candidate | Quality | Constraint pass | Latency | Cost | Notes |
|---|---:|---:|---:|---:|---|
| Baseline | | | | | |
| Candidate A | | | | | |

## Error analysis
- Improvements:
- Regressions:
- Slice-level findings:
- Human review findings:
- Uncertainty / limitations:

## Decision
- Outcome: accept / reject / investigate / inconclusive
- Rationale:
- Selected artifact hash:
- Required follow-up:
- Rollback artifact:
