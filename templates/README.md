# SPARK v2.0 — Prompt Templates

Templates are starting points, not mandatory schemas. Remove irrelevant sections and fill every retained placeholder before release.

## Template collection
- [General task](general-task.md) — general instruction and output contract.
- [Structured extraction](structured-extraction.md) — extraction into a defined schema.
- [Classification](classification.md) — bounded label selection.
- [Tool-assisted workflow](tool-assisted-workflow.md) — model-guided tool use with application-side authorization.

## Use checklist
- Define canonical task intent and success criteria.
- Separate trusted instructions from untrusted input data.
- Select only relevant components.
- State missing-data and uncertainty behavior.
- Define a machine-checkable output contract where useful.
- Add representative tests before reuse.
- Record model, adapter, and prompt version for maintained workflows.
