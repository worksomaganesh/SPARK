# Integration Guide — DSPy and GEPA

DSPy provides a programming model for language-model pipelines and optimization. GEPA is a reflective optimizer exposed through the DSPy ecosystem. Both are optional third-party tools and are not SPARK dependencies.

## Typical fit

Use DSPy/GEPA when a task can be expressed as a repeatable program with clear inputs, outputs, representative examples, and a meaningful metric. For one simple prompt, manual refinement with a small evaluation suite may be more maintainable.

## Lifecycle mapping

1. Define canonical task and output contract in SPARK.
2. Implement a DSPy module/program that represents the task.
3. Define metrics with machine-checkable scores where possible.
4. For GEPA, provide actionable textual feedback as well as a score where supported.
5. Optimize using training data and validation data.
6. Keep a separate held-out test set for final evaluation.
7. Export/version the selected program and prompt artifacts.
8. Run SPARK contract, regression, and security tests before release.

## Illustrative Python pattern

This example follows the current DSPy GEPA metric shape. It is illustrative and still requires a configured language model, dataset preparation, and a pinned dependency set.

```python
import dspy

class TicketClassifier(dspy.Signature):
    """Classify the ticket using the declared label set."""
    ticket: str = dspy.InputField()
    category: str = dspy.OutputField()

class Classifier(dspy.Module):
    def __init__(self):
        super().__init__()
        self.classify = dspy.Predict(TicketClassifier)

    def forward(self, ticket):
        return self.classify(ticket=ticket)

def metric(gold, pred, trace=None, pred_name=None, pred_trace=None, program_trace=None):
    expected = gold.category
    actual = pred.category
    score = float(actual == expected)
    feedback = (
        f"Expected {expected!r}; received {actual!r}. "
        "Follow the category definitions and abstain when evidence is insufficient."
    )
    return dspy.Prediction(score=score, feedback=feedback)

# Configure the task LM and a reflection LM using model IDs available to your account.
dspy.configure(lm=dspy.LM("provider/task-model-id"))
reflection_lm = dspy.LM("provider/reflection-model-id")

program = Classifier()
optimizer = dspy.GEPA(metric=metric, auto="light", reflection_lm=reflection_lm)
optimized = optimizer.compile(program, trainset=trainset, valset=validation_set)

# Evaluate optimized on a separate held-out test set.
```

The `trainset`, `validation_set`, and held-out test set must be prepared, deduplicated, versioned, and kept separate. The exact model identifier and DSPy configuration must be recorded. GEPA's API and optimizer options can change; confirm them against the pinned version before execution.

## Dependency and runtime note

GEPA is not available in every DSPy installation by default. The current DSPy API documentation describes an optional `gepa` dependency and notes a Python-version constraint for that package. Check the current [GEPA API page](https://dspy.ai/api/optimizers/GEPA/overview/) and package metadata when selecting the runtime; do not assume that installing DSPy alone makes GEPA executable.

## Operational controls

- Record DSPy/GEPA versions and optimizer configuration.
- Record task and reflection model IDs if separate models are used.
- Bound metric calls, rollouts, time, and cost.
- Inspect optimized program diffs and traces.
- Test the selected candidate on held-out cases.
- Do not deploy solely on validation score.
- Treat optimizer-generated prompts and code as untrusted changes until reviewed.

## Official references

- [DSPy documentation](https://dspy.ai/)
- [GEPA API overview](https://dspy.ai/api/optimizers/GEPA/overview/)
- [GEPA getting-started tutorial](https://dspy.ai/getting-started/gepa-optimization/)
