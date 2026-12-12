# GEPA Integration Guide

**Official API reference checked:** 2026-12-12. Re-check the linked DSPy GEPA reference and package/runtime compatibility before execution.

GEPA (Genetic-Pareto) is a third-party reflective optimizer available through the DSPy ecosystem and related implementations. It evolves candidate instructions/program components using execution traces, metric scores, and textual feedback. It is an optional optimization strategy, not a SPARK requirement.

## When to consider it
GEPA may be useful when:
- a task can be evaluated repeatedly with a meaningful metric;
- failures can be described with useful diagnostic feedback;
- candidate changes can be bounded and tested;
- the optimization budget is justified by expected value.

It is not automatically suitable for tasks without reliable evaluators or sufficient representative data.

## Conceptual workflow
1. Define a baseline program and evaluation metric.
2. Provide representative optimization examples.
3. Return both a score and actionable feedback from the metric where the integration supports it.
4. Configure a bounded optimization budget and candidate search.
5. Inspect proposed candidates, traces, and detailed results.
6. Select based on pre-defined objective and hard constraints.
7. Test the selected candidate on held-out cases and regression suites.

## Metric design
Feedback should identify observable failure modes (for example, missing required fields, unsupported claims, invalid tool arguments, or failed constraints). Avoid vague feedback such as “be better.” Separate objective dimensions where trade-offs matter.

## Runtime and dependency note

GEPA availability depends on the installed DSPy/GEPA package combination and Python runtime. The current DSPy API documentation notes that the optional `gepa` package is not installed by default in all environments and currently declares a Python version constraint. Check the live [GEPA API overview](https://dspy.ai/api/optimizers/GEPA/overview/) and package metadata before selecting a runtime; do not assume that installing DSPy alone makes GEPA executable.

## Reflection model

The current DSPy GEPA API requires a reflection language model (or a custom instruction proposer) in addition to the task program's configured LM. Record both model identifiers and their configuration; do not assume one model setting configures both roles.

## Guardrails
- Keep final test data out of iterative optimization.
- Inspect candidate diffs; do not blindly deploy generated instructions.
- Track optimizer, package, reflection model, task model, and dataset versions.
- Set call, time, and cost budgets.
- Re-run tests after upgrading DSPy/GEPA; APIs and result structures can change.
- Treat optimizer-generated text as untrusted until reviewed and evaluated.

## Official resources
- DSPy GEPA overview: https://dspy.ai/api/optimizers/GEPA/overview/
- GEPA in depth: https://github.com/stanfordnlp/dspy/blob/main/docs/docs/diving-deeper/gepa-in-depth.md
- DSPy project: https://github.com/stanfordnlp/dspy
