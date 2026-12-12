# Evaluation Dataset and Split Discipline

## Dataset roles
- **Optimization/train set:** used to generate or select prompt candidates.
- **Validation set:** used during candidate comparison and selection.
- **Held-out test set:** used sparingly for final assessment after selection.
- **Regression suite:** protected cases that must continue to pass across changes.

For small datasets, strict partitions may be impractical. Use repeated splits or cross-validation-like procedures where appropriate, disclose uncertainty, and avoid claiming an independent test result when data has been reused.

## Leakage controls
- Keep near-duplicates and related records in the same split.
- Avoid selecting examples based on held-out outcomes.
- Do not tune thresholds after seeing test results without documenting a new evaluation cycle.
- Version data and labels; preserve source and transformation provenance.
- Remove secrets and minimize personal data. Use authorized, appropriately governed data only.

## Sampling
Reflect real task distribution while deliberately oversampling rare but consequential edge cases for risk testing. Report natural-distribution performance and risk-focused slices where useful.

## Required metadata
Dataset ID/version, creation date, source/provenance, sample size, split method, labeling guide, known gaps, transformations, and access restrictions.
