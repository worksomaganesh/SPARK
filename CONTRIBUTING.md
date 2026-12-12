# Contributing to SPARK

Thank you for helping improve SPARK (Specialized Prompt Architecture for Reliable Knowledge).

SPARK v2 is a modular, provider-aware **prompt engineering framework**. Contributions should strengthen prompt design, adaptation, optimization, evaluation, reliability, security, lifecycle management, and integrations without turning SPARK into a model-training framework, agent runtime, orchestration platform, or application security product.

## Start here

- [SPARK v2 Core Specification](specification/v2/CORE-SPECIFICATION.md)
- [Architecture](specification/v2/ARCHITECTURE.md)
- [Contribution standards](governance/CONTRIBUTION-STANDARDS.md)
- [Governance and change control](governance/README.md)
- [Security and trust guidance](security/README.md)
- [Implementation plan](V2-IMPLEMENTATION-PLAN.md)

The original v1 contribution guidance is preserved at [docs/legacy/CONTRIBUTING-V1.md](docs/legacy/CONTRIBUTING-V1.md) for historical reference. New contributions should follow the v2 standards below.

## What you can contribute

- Core specification, terminology, and architecture improvements.
- Pillar documentation and practical engineering procedures.
- Provider adapter guidance with exact API/model scope and current sources.
- Prompt methodologies, templates, and reusable examples.
- Optimization and evaluation workflows, metrics, datasets, and regression tests.
- Security, privacy, reliability, and governance improvements.
- Integrations and benchmark protocols with reproducible evidence.

## Quality expectations

Contributions should identify their purpose, assumptions, intended users, and limitations. Distinguish normative requirements from informative recommendations. Use primary sources for provider, tool, security, and standards claims. Attribute third-party methods and respect applicable licenses.

Do not claim prompts guarantee deterministic behavior, correctness, security, or performance. Empirical claims require a reproducible evaluation description, model/configuration, dataset and evaluator versions, metrics, sample size, and known limitations.

For prompt templates, define the task, inputs and trust level, constraints, output contract, uncertainty/failure behavior, and verification approach as applicable. Avoid forcing every task into irrelevant sections.

## Security and privacy

Treat user and external content as untrusted data. Do not include secrets, credentials, proprietary customer data, or unnecessary personal data in public examples, prompts, test fixtures, or issue reports. Tool-related contributions must state that authorization, validation, and side-effect controls are enforced by the host application, not by prompt wording.

Security- and privacy-sensitive changes should receive additional review. Follow [SPARK security guidance](security/README.md).

## Change and review process

1. Explain the problem and proposed solution.
2. Identify affected specification sections, pillars, adapters, templates, or examples.
3. Classify the change (editorial, informative, normative, compatibility, security/privacy, or breaking).
4. Include evidence, tests, and migration notes where relevant.
5. Check relative links, examples, terminology, attribution, and licensing.
6. Submit a focused pull request for review.
7. Address reviewer feedback and document unresolved limitations.

For changes that affect conformance, security boundaries, adapter contracts, or compatibility, use [governance/change control](governance/CHANGE-CONTROL.md). Maintainers may request more evidence, defer, or decline work outside SPARK's scope.

## Pull request checklist

- [ ] Scope aligns with SPARK v2.
- [ ] Purpose, rationale, and change class are clear.
- [ ] Normative language is used consistently.
- [ ] Primary sources and third-party attribution are included.
- [ ] Licensing and permitted use are checked.
- [ ] Relative links and examples are valid.
- [ ] Tests or evaluation evidence are included where relevant.
- [ ] Security and privacy implications are documented.
- [ ] Known limitations and migration impacts are stated.
- [ ] No secrets or unnecessary personal data are included.

## Repository workflow

Use a focused topic branch in your own fork, make reviewable commits, and open a pull request against the repository's default branch. Do not submit unrelated formatting or generated-file changes in the same pull request.

## Conduct and licensing

Be respectful, constructive, and evidence-led. By submitting a contribution, you confirm that you have the right to submit it and agree that accepted contributions are distributed under the repository's stated license. Do not submit confidential third-party material.

Thank you for contributing to SPARK.
