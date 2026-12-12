# SPARK v2.0 — Prompt Templates

Templates are starting points, not mandatory schemas. Remove irrelevant sections and fill every retained placeholder before use.

## V2 task templates

- [General task](general-task.md) — general instruction, context, constraints, and output contract.
- [Structured extraction](structured-extraction.md) — evidence-grounded extraction with explicit missing-value behavior.
- [Classification](classification.md) — bounded label selection and abstention.
- [Tool-assisted workflow](tool-assisted-workflow.md) — model tool requests with host-enforced authorization and verification.

## Existing domain template library

The repository also contains domain-oriented templates for automation, coding, education, marketing, research, and startups. These remain useful starting points; review them against the v2 trust-boundary, evaluation, and versioning guidance before using them in production.

## Use checklist

- Define canonical task intent and observable success criteria.
- Separate trusted instructions from untrusted input data.
- Select only relevant components and methodologies.
- State missing-data, ambiguity, and uncertainty behavior.
- Define a machine-checkable output contract where useful.
- Add representative and held-out tests before reuse.
- Validate outputs and enforce permissions in the consuming application.
- Record prompt, model, adapter, and evaluation versions for maintained workflows.
