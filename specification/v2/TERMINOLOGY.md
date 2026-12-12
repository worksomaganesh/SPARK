# SPARK v2.0 — Terminology

| Term | Definition |
|---|---|
| Canonical intent | Provider-neutral description of task goal, context, constraints, and expected result. |
| Prompt | Model-facing instructions and associated content supplied for an inference interaction. |
| Prompt system | Maintained collection of related prompts, components, variants, configuration, and evaluation assets. |
| Prompt component | Separately understandable unit of a prompt, such as an objective, instruction, context block, example, or output contract. |
| Design pattern | Reusable approach to structuring prompts for a recurring task type. |
| Provider adapter | Versioned mapping between canonical intent and a provider/model request interface. |
| Capability | A feature documented for a specific provider, model, or API surface. |
| Optimization objective | Explicit target used to compare prompt candidates, subject to stated constraints. |
| Evaluation dataset | Versioned collection of representative inputs and expected labels, references, or scoring guidance. |
| Evaluator | Human, deterministic program, model-based judge, or a combination used to assess outputs. |
| Validation | Check that an artifact or output satisfies a defined contract. |
| Regression | Material degradation against a tracked criterion or baseline after a change. |
| Provenance | Information describing the origin and relevant dependencies of an artifact or result. |
| Untrusted content | User or external content that must not be granted privileged instruction authority. |
| Adapter compatibility | Documented provider/model/API range against which an adapter has been tested. |

Definitions are descriptive unless the Core Specification assigns a normative requirement.
