# Migrating from SPARK v1.0 to SPARK v2.0

## 1. What changes

SPARK v1.0 established an eight-section prompt architecture for structuring an individual prompt. SPARK v2.0 retains structured prompt design as a foundation and adds an engineering lifecycle around prompt systems: provider adaptation, optimization, evaluation, validation, versioning, security, and maintenance.

The most important distinction:

- **V1:** a structured architecture for composing prompts.
- **V2:** a modular framework for designing, adapting, evaluating, and maintaining prompt systems.

V2 does not replace the v1 sections with another fixed eight-section prompt template. The eight v2 pillars are capability areas, not required sections inside every prompt.

## 2. V1 section mapping

| V1 section | How it carries into V2 |
|---|---|
| Role & Identity | Use when role framing materially clarifies task expectations; keep it proportional to the task. |
| Objective | Retain as canonical task intent, success criteria, and non-goals. |
| Context | Retain relevant background, source provenance, input trust level, and context limits. |
| Execution | Retain instructions, steps, constraints, and failure behavior; separate tool proposals from application authorization. |
| Output Specification | Retain output contracts; add schema, semantic, and application-side validation where needed. |
| Examples | Retain as optional demonstrations; select representative examples and test on unseen cases. |
| Verification & Refinement | Expand into evaluation, validation, regression testing, and controlled improvement. Model self-review alone is not independent verification. |
| Notes | Expand into version, model/API, adapter, dataset, evaluator, provenance, and release metadata. |

The V1 sections remain useful design components. V2 does not require every prompt to contain all eight sections.

## 3. Migration procedure

1. **Preserve the original.** Keep the v1 prompt and record its identifier/version.
2. **Extract canonical intent.** Write down the objective, context, constraints, inputs, output contract, and success criteria independently of provider syntax.
3. **Review trust boundaries.** Identify user data, retrieved content, tool outputs, secrets, and any consequential actions.
4. **Choose a structure.** Reuse relevant v1 components and add only patterns required by the task.
5. **Adapt deliberately.** Select the target provider/API/model and document feature support and transformations.
6. **Build an evaluation set.** Include normal, boundary, missing, ambiguous, and risk-based cases.
7. **Establish a baseline.** Record current behavior before changing the prompt.
8. **Optimize only when justified.** Use manual refinement or optional tools such as DSPy/GEPA against explicit metrics and constraints.
9. **Validate and regression-test.** Check output contracts and protected behavior on representative and held-out cases where feasible.
10. **Version the result.** Link the prompt, model, adapter, dataset, evaluator, results, reviewer, and rollback target.
11. **Deploy proportionately.** Add application-side validation, authorization, monitoring, and human review according to risk.

## 4. Compatibility guidance

- V1 prompts can continue to be used as-is; migration is not mandatory for every one-off prompt.
- V1 templates and platform examples are preserved in the repository.
- V2 is not a promise of identical behavior across different providers or model versions.
- A prompt that worked with one model may need adaptation and re-evaluation on another.
- Do not remove v1 material merely because a v2 equivalent exists.
- No automatic prompt converter is defined by SPARK v2.0.

## 5. What not to migrate blindly

Avoid carrying forward unsupported assumptions such as:
- all eight sections are mandatory for every task;
- capitalized MUST wording is itself a security mechanism;
- model self-review guarantees correctness;
- JSON in a prompt guarantees schema-valid output;
- one provider has a permanent universal prompting style;
- a model's tool request is authorization to execute the action;
- one successful sample proves a prompt is reliable.

## 6. Recommended destination documents

- [V2 Core Specification](../specification/v2/CORE-SPECIFICATION.md)
- [V2 Architecture](../specification/v2/ARCHITECTURE.md)
- [Methodologies](../methodologies/README.md)
- [Provider adapters](../adapters/README.md)
- [Optimization](../optimization/README.md)
- [Evaluation](../evaluation/README.md)
- [Security](../security/README.md)
- [Prompt templates](../templates/README.md)
- [V1 archived README](legacy/README-V1.md)

## 7. Migration record

For a managed prompt system, capture:

- V1 prompt ID/version and original artifact hash;
- V2 canonical task ID and prompt version;
- selected design patterns and rationale;
- provider, API surface, model ID, and adapter version;
- evaluation dataset/evaluator versions and results;
- known differences, regressions, and residual risks;
- reviewer, migration date, and rollback target.
