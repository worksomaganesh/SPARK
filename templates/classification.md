# Classification Prompt Template

## Objective
Assign the input to exactly one permitted label, or return the defined abstention value when evidence is insufficient.

## Label set
- LABEL_A: [precise definition and boundary]
- LABEL_B: [precise definition and boundary]
- LABEL_C: [precise definition and boundary]
- UNKNOWN: insufficient or conflicting evidence

## Decision rules
1. Apply label definitions, not superficial keyword matches.
2. Use only supplied input and approved reference context.
3. If multiple labels plausibly apply, follow this precedence rule: [define, or state no precedence].
4. If evidence is insufficient, return UNKNOWN.

## Input
<input>
[Insert input data]
</input>

## Output contract
Return label, brief supporting evidence, and uncertainty (or null). Evaluate with a labeled test set and inspect the confusion matrix. Validate output values in application code.
