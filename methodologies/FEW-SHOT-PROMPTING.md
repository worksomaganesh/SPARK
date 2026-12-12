# Few-Shot Prompting — Design Guide

Few-shot prompting supplies examples of input-to-output behavior so a model can infer a desired pattern. It is useful when mappings, formats, styles, or edge cases are difficult to express through instructions alone.

## Design principles
1. Choose examples representative of expected inputs.
2. Include meaningful boundary cases, not only easy cases.
3. Keep examples consistent with the output contract.
4. Avoid contradictions between examples and instructions.
5. Use concise examples that demonstrate the intended distinction.
6. Review examples for privacy, licensing, bias, and stale information.

## Illustrative pattern
Instruction: classify support messages as billing, technical, or account.
- “I was charged twice for the same order.” → billing
- “The application closes when I open settings.” → technical
- “I cannot sign in after changing my email.” → account

New input: “My invoice shows the wrong tax amount.” Expected label: billing.

## Evaluation
Test unseen examples, ambiguous cases, and inputs that resemble but do not exactly match demonstrations. Measure task-relevant metrics and inspect confusion patterns. Do not evaluate only on examples included in the prompt.

## Failure modes and limits
Unrepresentative examples, label leakage, inconsistent formats, excessive examples, and hidden assumptions can degrade performance. Few-shot prompting does not train or permanently update model weights. Validate on held-out cases.
