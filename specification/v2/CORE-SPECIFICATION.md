# SPARK v2.0 — Core Specification

**Specification version:** 2.0.0  
**Status:** Approved — normative SPARK v2.0 specification; repository owner approval recorded 2026-12-13  
**Full name:** Specialized Prompt Architecture for Reliable Knowledge

## 1. Abstract

SPARK v2.0 is a modular, provider-aware prompt engineering framework for designing and maintaining reliable AI interactions. It defines a lifecycle for structured prompt design, provider adaptation, optimization, evaluation, validation, versioning, and continuous improvement.

SPARK standardizes engineering practices and artifact responsibilities. It does not prescribe one universal prompt syntax, guarantee deterministic model behavior, or require a specific provider, model, SDK, optimizer, or evaluation product.

## 2. Scope

SPARK addresses the prompt and model-facing instruction layer of AI applications. Its scope includes:

- structured prompt design and composition;
- reusable prompt patterns and methodologies;
- provider- and model-specific adaptation;
- controlled prompt optimization;
- evaluation, validation, and regression testing;
- modular organization and reuse;
- prompt reliability, trust boundaries, and security considerations;
- versioning, provenance, compatibility, and maintenance;
- optional integrations with providers and engineering tools.

SPARK does **not** define a foundation model, model-training method, universal agent runtime, orchestration platform, application authorization system, deployment platform, or complete AI engineering lifecycle. Those systems may consume SPARK artifacts, but remain outside the framework's core scope.

## 3. Normative language

The key words **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, and **MAY** indicate requirement strength:

- **MUST / MUST NOT:** required for a stated conformance level.
- **SHOULD / SHOULD NOT:** recommended; deviations should have a documented rationale proportionate to risk.
- **MAY:** optional.

Examples and third-party tool notes are informative unless explicitly marked normative.

## 4. Core terminology

- **Prompt:** model-facing instructions and associated content supplied for an inference interaction.
- **Prompt system:** a maintained collection of related prompts, components, variants, configuration, and evaluation assets.
- **Prompt component:** a separable unit such as an objective, context block, instruction, constraint, example, or output contract.
- **Design pattern:** a reusable approach for structuring prompts for a class of tasks.
- **Canonical intent:** provider-neutral description of the task, context, constraints, and expected result.
- **Provider adapter:** an isolated mapping from canonical intent to a provider/model request interface.
- **Optimization:** controlled generation and selection of prompt variants against explicit objectives and constraints.
- **Evaluation:** measurement of behavior against defined test cases, criteria, and metrics.
- **Validation:** checks that a prompt artifact or generated output satisfies specified structural, semantic, policy, or application requirements.
- **Regression:** unacceptable degradation in a tracked behavior after a relevant change.
- **Untrusted input:** user or external content that must not be treated as privileged instruction.

## 5. Design principles

1. **Intent before syntax:** define the task and success criteria before choosing a prompt format.
2. **Provider-neutral, not provider-blind:** preserve portable intent while isolating provider-specific behavior.
3. **Evidence over folklore:** validate model-specific assumptions against the target model, version, task, and configuration.
4. **Evaluation before claims:** do not claim improvement without relevant measurements.
5. **Composability with restraint:** modularize where it improves reuse, review, testing, or change isolation.
6. **Security beyond prompts:** enforce permissions and consequential controls outside the model.
7. **Reproducibility:** record enough context to interpret and repeat evaluations.
8. **Proportionality:** apply controls appropriate to task impact, risk, and operational complexity.

## 6. Eight pillars

1. Structured Prompt Design
2. Provider Adaptation
3. Prompt Optimization
4. Evaluation & Quality Assurance
5. Modular Architecture
6. Reliability & Security
7. Lifecycle & Version Management
8. Ecosystem & Integrations

The pillars describe connected capabilities, not mandatory sequential software modules. Their detailed guides define scope and recommended practices.

## 7. Prompt engineering lifecycle

A maintained prompt system SHOULD follow this lifecycle where applicable:

1. **Design** — define task, audience, context, constraints, and failure consequences.
2. **Structure** — compose appropriate prompt components and patterns.
3. **Adapt** — map canonical intent to target provider/model capabilities where required.
4. **Optimize** — explore variants against explicit objectives and hard constraints.
5. **Evaluate** — measure behavior on representative cases.
6. **Validate** — check output contracts and application-specific requirements.
7. **Version** — record prompt artifacts and relevant dependencies.
8. **Improve** — analyze failures and repeat controlled changes.

Not every task requires every stage or a dedicated external tool. Omissions should be proportionate and explicit for consequential use cases.

## 8. Conformance

### 8.1 SPARK v2 Core-aligned

An implementation may describe itself as **SPARK v2 Core-aligned** when it:

- identifies the prompt's task and operating context;
- uses a reviewable structure appropriate to that task;
- distinguishes instructions from input data and identifies untrusted content;
- defines the expected output and observable success criteria;
- records relevant prompt/model configuration for maintained use;
- evaluates material changes in a manner proportionate to risk;
- avoids unsupported guarantees and documents important limitations.

### 8.2 SPARK v2 Lifecycle-conformant

A lifecycle-conformant implementation additionally maintains:

- traceable prompt versions;
- representative test cases and a repeatable evaluation procedure;
- regression checks for material changes;
- links between prompt versions, model/configuration, and evaluation results;
- a documented process for investigating failures and rolling back changes.

Conformance describes process adoption. It is not certification of model accuracy, safety, security, or fitness for a particular application.

## 9. Provider adaptation

Canonical intent SHOULD be separable from provider-specific syntax and settings. An adapter MUST document its target provider, API surface, model scope, transformations, assumptions, unsupported features, compatibility, and verification status.

No broad provider behavior claim should be treated as permanent. Model families, snapshots, APIs, and defaults change. Guidance is informative until verified against the actual target configuration.

## 10. Optimization and evaluation

Optimization MUST use an explicit objective and constraints. Evaluation SHOULD use representative cases, a recorded baseline, consistent settings, and task-relevant metrics. Where feasible, development data used to select variants SHOULD be separated from held-out evaluation data.

A prompt MUST NOT be described as improved solely because it appears clearer or produces one favorable sample. Report relevant trade-offs, sample limitations, failures, and regressions.

## 11. Reliability and security

Prompt instructions MUST NOT be treated as an authorization or security boundary. Applications MUST enforce identity, permissions, data access, and tool authorization outside the model. External content SHOULD be identified and treated as untrusted data.

High-impact workflows SHOULD add deterministic validation, monitoring, human review, and safe failure behavior appropriate to the domain.

## 12. Versioning and provenance

The SPARK specification uses Semantic Versioning. Prompt artifacts SHOULD be versioned independently and record provider/model identifiers, relevant parameters, adapter version, dataset/evaluator version, and source revision where available.

## 13. Third-party methods and tools

SPARK MAY document and integrate existing methods and tools. It does not claim authorship of third-party techniques. Integrations are optional and do not define core conformance. Check current primary documentation, licensing, compatibility, and data-handling terms before adoption.

## 14. Limitations

SPARK cannot eliminate model stochasticity, guarantee factual correctness, prevent prompt injection through wording alone, or make different providers behaviorally equivalent. Evaluation results are conditional on the tested models, configurations, datasets, metrics, and time. Production applications require controls beyond prompts.

## 15. Change management

Normative changes SHOULD include rationale, compatibility impact, examples, and testable acceptance guidance. Major changes SHOULD provide a migration path. Contributions must distinguish normative specification changes from informative guidance and optional integrations.

## 16. Approval record

The repository owner explicitly approved this document as the normative SPARK v2.0 specification on **2026-12-13**. This records specification approval; it does not represent creation of the `v2.0.0` Git tag or publication of a GitHub Release. Those publication artifacts must identify and point to the final approved commit.
