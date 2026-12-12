# Integration Guide — DSPy and GEPA

DSPy provides a programming model for language-model pipelines and optimization. GEPA is a reflective optimizer available through the DSPy ecosystem. Both are optional third-party tools.

## Typical fit
Use DSPy/GEPA when a task can be expressed as a repeatable program with clear inputs, outputs, representative examples, and a meaningful metric. For one simple prompt, manual refinement with a small evaluation suite may be more maintainable.

## Lifecycle mapping
1. Define canonical task and output contract in SPARK.
2. Implement a DSPy module/program that represents the task.
3. Define metrics with machine-checkable scores where possible.
4. For GEPA, provide actionable textual feedback as well as a score where supported.
5. Optimize using train data and validation data.
6. Keep a separate held-out test set for final evaluation.
7. Export/version the selected program and prompt artifacts.
8. Run SPARK contract, regression, and security tests before release.

## Illustrative Python pattern

The following is a conceptual example. Check current DSPy versions and API docs before treating it as executable:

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

def metric(example, prediction, trace=None):
    expected = example.category
    actual = prediction.category
    score = float(actual == expected)
    feedback = (
        f"Expected {expected!r}; received {actual!r}. "
        "Follow the category definitions and abstain when evidence is insufficient."
    )
    return dspy.Prediction(score=score, feedback=feedback)

program = Classifier()
optimizer = dspy.GEPA(metric=metric, auto="light")
optimized = optimizer.compile(program, trainset=trainset, valset=validation_set)
```

The `trainset` and `validation_set` variables must be prepared and versioned by the implementation. Keep the final test set out of the optimizer. Metric signatures and optimizer options may change; verify against the pinned package.

## Operational controls
- Record DSPy/GEPA versions and optimizer configuration.
- Record task and reflection model IDs if separate models are used.
- Bound metric calls, rollouts, time, and cost.
- Inspect optimized program diffs and traces.
- Test the selected candidate on held-out cases.
- Do not deploy solely on validation score.

## Official references
- [DSPy documentation](https://dspy.ai/)
- [GEPA API overview](https://dspy.ai/api/optimizers/GEPA/overview/)
- [GEPA getting-started tutorial](https://dspy.ai/getting-started/gepa-optimization/)
