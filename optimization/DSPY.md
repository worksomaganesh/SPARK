# DSPy Integration Guide

DSPy is a third-party framework for programming and optimizing language-model programs. It is useful when the task is represented as a composable program with declared inputs/outputs and a metric, rather than a single standalone prompt string.

## Where it fits
Use DSPy when:
- the workflow has repeatable modules/signatures;
- you can provide representative examples and an evaluation metric;
- programmatic optimization is worth the setup and runtime cost;
- you can pin versions and reproduce the compilation/evaluation environment.

For a simple one-off prompt, manual refinement plus a small evaluation suite may be more appropriate.

## SPARK integration pattern
1. Express the task contract and module boundaries independently of DSPy.
2. Define a metric that reflects task success and important constraints.
3. Build train/validation/test partitions appropriate to data volume.
4. Choose an optimizer suited to the task and available budget.
5. Compile/optimize only against permitted optimization data.
6. Evaluate the resulting program on held-out data.
7. Export and version the resulting prompt/program artifact plus metadata.
8. Re-run conformance and regression tests before deployment.

## Reproducibility record
Record DSPy package version, optimizer and configuration, model IDs for task and reflection LMs (if applicable), random seed where supported, dataset versions, metric code version, budget, and resulting artifact hash.

## Important limitations
DSPy optimizes programs and may alter more than prompt wording. Its output is not automatically portable to every provider or API. Provider/model support and optimizer APIs change; consult current official documentation and pin tested versions. Do not assume an optimizer's validation score estimates production performance.

## Official resources
- Documentation: https://dspy.ai/
- Project: https://github.com/stanfordnlp/dspy
- Optimizers: https://dspy.ai/api/optimizers/
