# SPARK v2.0 — Frequently Asked Questions

## 1. General

### What does SPARK stand for?
SPARK stands for **Specialized Prompt Architecture for Reliable Knowledge**.

### What is SPARK v2.0?
SPARK v2.0 is a modular, provider-aware prompt engineering framework. It provides guidance for structured prompt design, provider adaptation, optimization, evaluation, validation, versioning, reliability, and optional integrations.

### Is SPARK a software package or a hosted application?
No. SPARK is primarily a documentation-based framework and specification. It does not provide a hosted model, API server, or agent runtime. Optional integration examples may use separate third-party tools.

### Is SPARK free and open source?
The repository is distributed under the MIT License. See [LICENSE](../LICENSE) for the terms.

### Is v2.0 officially released?
The v2 documentation is being integrated and validated on the `main` branch. It is not a stable `v2.0.0` release until the project publishes a matching Git tag and GitHub release.

## 2. Architecture

### How is V2 different from V1?
V1 introduced an eight-section architecture for composing an individual prompt. V2 adds a broader lifecycle for adapting, optimizing, evaluating, validating, versioning, and maintaining prompt systems. See the [migration guide](MIGRATION-v1-to-v2.md).

### Are the eight V2 pillars eight mandatory prompt sections?
No. The pillars are capability areas in the framework. They are not a fixed prompt syntax and are not required as eight sections in every prompt.

### Must every prompt use all eight V1 sections?
No. V1 sections remain useful components. Select only the components that help the task. The [Core Specification](../specification/v2/CORE-SPECIFICATION.md) defines the V2 design principles.

### Is SPARK provider-agnostic?
The design layer is provider-independent, while the implementation layer is provider-aware. Actual capabilities vary by provider API, model, model version, settings, and deployment. Use the [adapter contract](../adapters/ADAPTER-CONTRACT.md) and verify current provider documentation.

## 3. Reliability and security

### Does SPARK guarantee deterministic or correct output?
No. SPARK provides engineering practices for clearer instructions, repeatable tests, and traceable changes. Model outputs can still vary or be incorrect. Evaluation applies only to tested conditions.

### Does adding MUST/MUST NOT or XML tags prevent prompt injection?
No. Clear labels and delimiters can help communicate structure, but they do not create a security boundary. The host application must enforce permissions and restrict tools. See [Prompt Injection](../security/PROMPT-INJECTION.md).

### Can I let a model execute tools because the prompt says so?
No. A model-generated tool request is a proposal, not authorization. The application must authenticate the user, authorize the specific action, validate arguments, apply approvals and limits, and verify side effects. See [Output and Tool Security](../security/OUTPUT-AND-TOOL-SECURITY.md).

### Does valid JSON mean the output is correct?
No. JSON parsing and schema validation check structure, not factual accuracy, authorization, or business correctness. Use application-side validation and task evaluation.

## 4. Optimization and evaluation

### Are DSPy and GEPA mandatory?
No. They are optional third-party optimization approaches. Manual, hypothesis-driven refinement may be more appropriate for simple prompts. See [Optimization](../optimization/README.md).

### Is Promptfoo mandatory?
No. Promptfoo is an optional evaluation and red-team tool. Other test harnesses can implement the same SPARK evaluation principles. See [Evaluation](../evaluation/README.md).

### Why separate optimization, validation, and test datasets?
Repeatedly tuning on the final test data creates leakage and overly optimistic results. Keep data roles distinct where feasible, and disclose limitations when the dataset is too small.

### Does SPARK publish provider rankings?
No provider ranking should be inferred without a controlled, documented benchmark. SPARK's [benchmark protocol](../benchmarks/PROTOCOL.md) defines how to compare declared configurations fairly.

## 5. Templates and examples

### Which template should I start with?
Start with [General Task](../templates/general-task.md). For more specific tasks, use [Structured Extraction](../templates/structured-extraction.md), [Classification](../templates/classification.md), or [Tool-Assisted Workflow](../templates/tool-assisted-workflow.md).

### Can I create organization-specific templates?
Yes. Keep internal rules and private data in appropriately controlled repositories. Review templates for trust boundaries, privacy, output validation, and relevant evaluation.

### Where are the worked examples?
See [examples/v2](../examples/v2/README.md). Original V1 platform field guides remain in [examples](../examples/).

## 6. Repository and contribution

### How is the repository organized?
Use the [Documentation Index](README.md) and the root [Repository README](../README.md).

### How can I contribute?
Start with [CONTRIBUTING.md](../CONTRIBUTING.md), [Contribution Standards](../governance/CONTRIBUTION-STANDARDS.md), and [Change Control](../governance/CHANGE-CONTROL.md).

### Where can I find V1 documentation?
Original V1 README, installation, FAQ, roadmap, and contribution guide are preserved under [docs/legacy](legacy/README.md).
