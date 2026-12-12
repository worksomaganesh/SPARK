# Pillar 2 — Provider Adaptation

## Purpose

Preserve task intent while mapping it to the capabilities and request interfaces of a selected provider and model. SPARK is provider-aware, not provider-blind: portability is an architectural goal, not a promise of identical behavior.

## Scope

This pillar defines adapter responsibilities, compatibility evidence, capability mapping, configuration management, and portability testing. Provider-specific API details are maintained in adapter documentation and should be checked against current primary sources.

## Adapter model

A provider adapter sits between canonical prompt intent and a provider request. It may map message roles, content blocks, structured-output modes, tool declarations, safety settings, and supported inference parameters. It must not silently change the task's meaning or discard a required constraint.

## Required adapter record

Each adapter SHOULD document:

- stable adapter name and semantic version;
- provider, API surface, and endpoint family;
- exact supported model identifiers or tested compatibility range;
- mapping from canonical components to provider request fields;
- transformations, defaults, and parameter units;
- capability support: native, emulated, unsupported, or unverified;
- response normalization and error handling;
- known limitations and migration notes;
- test fixtures, verification date, and primary documentation links.

“Native” means directly represented by the target interface. “Emulated” means approximated through another mechanism and must disclose behavioral differences. “Unsupported” must fail visibly rather than silently disappear. “Unverified” must not be presented as supported.

## Adaptation workflow

1. Select the target provider, API surface, and model identifier.
2. Read current official documentation and record the checked date.
3. Map each canonical requirement to a provider capability.
4. Classify each mapping as native, emulated, unsupported, or unverified.
5. Record transformations and configuration defaults explicitly.
6. Run adapter contract tests and task-level evaluations.
7. Compare output quality and failure modes against the canonical baseline.
8. Publish compatibility notes and retest after material model/API changes.

## Portability levels

| Level | Meaning |
|---|---|
| Intent-portable | Task objective and constraints can be represented across targets. |
| Request-portable | Adapter can express required request features on each target. |
| Behavior-comparable | Evaluations show results within declared tolerances on selected cases. |
| Behavior-equivalent | Strong claim requiring extensive evidence; should rarely be asserted. |

A prompt can be intent-portable without being request-portable or behavior-comparable.

## Capability matrix template

| Capability | Target model/API | Status | Mapping / limitation | Evidence |
|---|---|---|---|---|
| System/developer instruction | Fill exact target | Unverified | Record mapping | Link + test |
| Structured output | Fill exact target | Unverified | Record schema mode | Link + test |
| Tool calling | Fill exact target | Unverified | Record tool contract | Link + test |
| Image/audio/video input | Fill exact target | Unverified | Record supported modalities | Link + test |
| Context and token limits | Fill exact target | Unverified | Record current limits | Link + test |
| Sampling / reasoning controls | Fill exact target | Unverified | Record semantics/defaults | Link + test |

Do not pre-fill a matrix with broad claims such as “Provider X is best at reasoning.” Capability and performance claims are model-, version-, API-, configuration-, and task-dependent.

## Adapter contract tests

Test at minimum: required instruction preservation, correct role mapping, structured output behavior, tool schema serialization, unsupported-feature failure, response parsing, error propagation, and configuration recording. Add task-specific tests for critical workflows.

## Change management

Treat model aliases, snapshots, API versions, defaults, and provider-side behavior as dependencies. Pin exact versions where possible; otherwise record the alias and test date. Re-run relevant tests when the target changes. A provider update must not silently rewrite canonical prompts.

## Acceptance criteria

An adapter is publishable when its target scope is explicit, mappings and limitations are documented, contract tests pass, task-level evidence exists for important claims, and unverified capabilities are clearly marked.

## Boundary

Adapters translate requests; they do not make providers equivalent, guarantee outputs, enforce application authorization, or remove the need for task-level evaluation.
