# Pillar 5 — Modular Architecture

## Purpose

Organize prompt systems so components can be reviewed, reused, tested, adapted, and changed independently where that separation provides real value.

## Scope

This pillar covers component boundaries, composition, dependencies, reuse, configuration, and repository organization. It does not mandate a runtime, programming language, serialization format, or microservice architecture.

## Modularity principles

1. **Cohesion:** a module should have one understandable responsibility.
2. **Explicit interfaces:** inputs, outputs, assumptions, and dependencies should be visible.
3. **Stable intent:** shared components express task meaning, not accidental provider syntax.
4. **Controlled specialization:** provider-specific fragments belong in adapters or clearly scoped variants.
5. **Traceability:** composed prompts should identify their source components and versions.
6. **Proportionality:** avoid splitting small, tightly coupled content into excessive files.

## Suggested module types

| Module | Responsibility |
|---|---|
| Task definition | Objective, user, context, success criteria |
| Instruction component | Reusable instruction or constraint |
| Context source | Curated reference material and provenance |
| Example set | Demonstrations and boundary cases |
| Output contract | Schema, format, semantic requirements |
| Pattern | Composition strategy for a task family |
| Provider adapter | Provider/model request mapping |
| Evaluation pack | Cases, metrics, evaluator configuration |
| Release manifest | Versions and dependency references |

A module should declare its identifier, version, purpose, inputs, outputs, dependencies, trust assumptions, owner, and compatibility notes where relevant.

## Composition workflow

1. Identify independently changing or reused concerns.
2. Define interfaces before extracting modules.
3. Keep the task-specific objective and critical constraints visible in the composed artifact.
4. Resolve conflicts explicitly; do not depend on undocumented ordering.
5. Record component versions and composition rules.
6. Test the final composed prompt, not only its parts.
7. Review whether reuse remains beneficial as requirements evolve.

## Example layout

```text
prompt-system/
  task/
    support-triage.md
  components/
    tone.md
    uncertainty.md
    escalation.md
  context/
    policy-reference.md
  contracts/
    triage-output.schema.json
  adapters/
    provider-a/
      mapping.md
  evaluations/
    cases.jsonl
    rubric.md
  manifests/
    support-triage.v1.yaml
```

This is illustrative. Use formats and layout appropriate to the team's tooling and governance.

## Dependency and conflict management

A composed prompt should make precedence explicit for task instructions, reusable policies, and data. Do not allow untrusted content to override trusted instructions. If two modules impose incompatible requirements, fail review or resolve the conflict at composition time rather than relying on the model to guess.

Avoid hidden dependencies such as a prompt assuming a tool exists, a policy document is current, or a schema is loaded when the application does not guarantee it.

## Change impact

When a shared component changes, identify dependent prompts and run their relevant evaluations. Version pinning or immutable releases help prevent an unreviewed component update from changing many workflows at once.

## Acceptance criteria

A modular prompt system is ready when each module has a clear responsibility and interface, composition is traceable, conflicts are resolved, dependencies are explicit, and composed artifacts have their own tests.

## Boundary

Modularity does not itself improve output quality. It improves maintainability only when boundaries reflect real independent responsibilities and are supported by tests and ownership.
