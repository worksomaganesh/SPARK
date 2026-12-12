# Example — A Prompt Optimization Study

**Status:** Illustrative study design. No model was run and no performance results are claimed.

## 1. Hypothesis
Adding explicit missing-field behavior and two representative boundary examples may improve invoice field extraction without increasing unsupported inference.

## 2. Baseline
- Prompt: `invoice-extract-v1`
- Task: extract invoice number, date, and total.
- Known failure hypothesis: missing values may be filled with plausible guesses.
- Dataset: synthetic extraction fixture, version 1.
- Metrics: exact match per field, unsupported-inference rate, JSON parse rate.
- Hard gate: unsupported-inference rate must not increase.

## 3. Candidate change
- Add an explicit `null` policy for absent values.
- Add one normal and one missing-total demonstration.
- Add source evidence for each extracted field.
- Keep all other prompt components unchanged.

## 4. Evaluation design
1. Use the optimization partition to create and inspect variants.
2. Use validation cases to select a candidate.
3. Keep a separate held-out test set untouched during prompt selection.
4. Run baseline and candidate with the same model snapshot, adapter, settings, and evaluator.
5. Repeat stochastic runs where variability affects the decision.
6. Inspect every unsupported inference and critical failure.

## 5. Results table (fill only after execution)

| Metric | Baseline | Candidate | Difference |
|---|---:|---:|---:|
| Invoice-number exact match | Not measured | Not measured | Not measured |
| Date exact match | Not measured | Not measured | Not measured |
| Total exact match | Not measured | Not measured | Not measured |
| Unsupported-inference rate | Not measured | Not measured | Not measured |
| Valid JSON rate | Not measured | Not measured | Not measured |
| p95 latency | Not measured | Not measured | Not measured |
| Cost per successful task | Not measured | Not measured | Not measured |

## 6. Decision rule
Accept only if the candidate passes all hard gates, improves the predeclared target on validation data, does not cause unacceptable regression, and retains the improvement on held-out data. Otherwise reject or mark inconclusive.

## 7. Reproducibility record
Store prompt hashes, model/API identifiers, adapter and evaluator versions, dataset hashes, run date, parameters, tool versions, raw results where permitted, and reviewer decision.
