# Example — Support Ticket Classification

## 1. Task
Classify a support ticket into exactly one allowed category. If the text does not provide enough evidence, return `unknown`.

## 2. Canonical intent
Allowed categories:
- `billing`: invoices, charges, refunds, payments, tax amounts.
- `technical`: software defects, errors, outages, performance problems.
- `account`: login, authentication, profile, account access.
- `unknown`: insufficient or conflicting evidence.

Priority is a separate field: `low`, `normal`, or `urgent`. Urgency must follow supplied service rules, not emotional wording alone.

## 3. Canonical prompt

```text
Classify the supplied support ticket using only the category definitions.
Do not invent facts or infer urgency from tone alone.
If evidence is insufficient or multiple categories remain equally plausible,
return category=unknown and explain the uncertainty briefly.
Return the required JSON object and no additional prose.
```

## 4. Output contract

```json
{
  "category": "billing | technical | account | unknown",
  "priority": "low | normal | urgent",
  "rationale": "short evidence-based explanation",
  "uncertainty": "string or null"
}
```

## 5. Synthetic test examples

| Ticket | Expected category | Expected priority |
|---|---|---|
| “I was charged twice for one order.” | billing | normal |
| “The app crashes when I open settings.” | technical | normal |
| “I cannot sign in after resetting my password.” | account | normal |
| “Can someone help me with this?” | unknown | low |
| “Our checkout is unavailable for every customer.” | technical | urgent |

## 6. Evaluation
Use a labeled test set and report per-class precision, recall, F1, and confusion matrix. Report abstention/unknown rate and review whether ambiguous items are handled appropriately. Do not use accuracy alone when categories are imbalanced.

The table is a tiny illustrative fixture, not a benchmark result.
