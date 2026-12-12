# SPARK v2.0 — Architecture

## 1. Architectural objective

SPARK separates task intent, prompt composition, provider-specific adaptation, model interaction, and evaluation evidence. This separation allows prompt systems to evolve without mixing task meaning with one provider's syntax or one evaluation tool's implementation.

## 2. Conceptual flow

```text
             TASK / PRODUCT REQUIREMENTS
                         |
                         v
                CANONICAL PROMPT INTENT
             (goal, context, constraints, output)
                         |
                         v
                 PROMPT COMPOSITION
             (components, patterns, examples)
                         |
                         v
                 PROVIDER ADAPTATION
             (API mapping, capabilities, settings)
                         |
                         v
                   MODEL REQUEST
                         |
              +----------+----------+
              |                     |
              v                     v
       OUTPUT VALIDATION      EVALUATION RUN
       (schema, policy,       (cases, metrics,
        application rules)    baseline, comparison)
              |                     |
              +----------+----------+
                         |
                         v
              VERSIONED EVIDENCE RECORD
                         |
                         v
                  REVIEW / IMPROVE
```

This is a conceptual architecture, not a required runtime implementation.

## 3. Responsibility boundaries

| Concern | Responsibility | Explicitly outside its responsibility |
|---|---|---|
| Canonical intent | Task meaning, context, constraints, expected result | Provider request syntax |
| Prompt composition | Reusable components and selected patterns | Runtime permission enforcement |
| Provider adapter | Mapping to provider/model interface | Silent changes to task meaning |
| Optimizer | Candidate generation/selection against objectives | Defining business correctness alone |
| Evaluator | Measurement procedure and results | Guaranteeing future model behavior |
| Validator | Checking outputs against contracts | Assuming model self-review is sufficient |
| Lifecycle record | Versions, provenance, compatibility | Controlling provider release schedules |

## 4. Canonical intent

A canonical prompt definition SHOULD describe, as applicable:

- task identifier and objective;
- intended user and operating context;
- required input data and its trust level;
- instructions, constraints, and precedence;
- expected output contract;
- examples and edge cases;
- success criteria and failure behavior;
- metadata and version.

Canonical intent is a conceptual separation. SPARK v2.0 does not mandate a single machine-readable schema.

## 5. Provider adapter contract

Each adapter SHOULD document:

- adapter identifier and version;
- provider and API surface;
- supported model identifiers or compatibility range;
- canonical-to-provider mappings;
- transformations and defaults;
- supported and unsupported capabilities;
- output normalization behavior;
- configuration assumptions;
- known limitations and verification date;
- test fixtures and primary documentation references.

An adapter MUST NOT silently discard a required canonical feature. If a target interface cannot represent a requirement, the adapter should surface the limitation for review.

## 6. Evaluation evidence record

A useful evaluation record includes:

- prompt identifier and version;
- provider and exact model identifier/snapshot where available;
- adapter version;
- inference parameters and tool configuration relevant to the task;
- dataset and evaluator version;
- metrics, aggregate results, and per-case failures;
- run date and known environmental limitations.

## 7. Runtime boundary

Applications consuming SPARK artifacts remain responsible for identity, authorization, secrets, tool permissions, rate limits, data governance, auditability, and safe execution. A prompt that instructs a model not to access restricted data is not an access-control mechanism.
