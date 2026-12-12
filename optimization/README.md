# SPARK v2.0 — Optimization

Optimization is a controlled search over prompt candidates against explicit objectives and constraints. It is optional: many prompts need only careful design and evaluation.

## Workflow
1. Freeze baseline prompt, model, adapter, settings, and dataset.
2. Define objective metrics, hard constraints, and an evaluation budget.
3. Generate a bounded candidate set.
4. Evaluate candidates under comparable conditions.
5. Inspect per-case outcomes and trade-offs.
6. Validate the selected candidate on held-out cases.
7. Run regression checks and record the decision.

## Optional implementation guide

See the [DSPy and GEPA integration example](../integrations/DSPY-GEPA.md) for an illustrative workflow. Third-party APIs and optimizer behavior must be checked against pinned versions.

## Methods
- Manual refinement and hypothesis-driven edits.
- Template and parameter search.
- Demonstration/example selection.
- DSPy program compilation and optimizer workflows.
- GEPA reflective/evolutionary prompt optimization.

## Guides
- [DSPy](DSPY.md)
- [GEPA](GEPA.md)
- [Optimization workflow](WORKFLOW.md)
- [Experiment record](EXPERIMENT-RECORD.md)

DSPy and GEPA are third-party tools/methods, not SPARK inventions or mandatory dependencies. Optimization does not guarantee improvement; accept candidates only when evidence supports the change and hard constraints remain satisfied.
