# SPARK v2.0 Contribution Standards

## 1. Scope of contributions

Contributions may improve the core specification, pillars, provider adapters, methodologies, optimization/evaluation guidance, security material, templates, examples, benchmarks, or documentation.

Do not expand SPARK into a model-training framework, agent runtime, orchestration platform, application authorization system, or hosted service without an explicit scope decision.

## 2. Documentation quality

Every substantive contribution should:
- state its purpose and intended reader;
- define terms or link to canonical terminology;
- distinguish normative requirements from informative advice;
- state assumptions, limitations, and failure modes;
- use actionable procedures and examples where useful;
- maintain working relative links and consistent file naming;
- avoid unsupported claims of determinism, correctness, security, or performance.

## 3. Evidence and attribution

- Cite primary sources for provider capabilities, security guidance, standards, and current tool behavior.
- Include exact model/API versions and verification dates for volatile provider claims.
- Attribute methods and third-party projects; do not imply SPARK authorship.
- Check license and permitted-use terms before copying external content or assets.
- Clearly label illustrative examples, synthetic data, and measured results.
- Report evaluation setup, dataset size, metrics, limitations, and failures for empirical claims.

## 4. Prompt and template requirements

A reusable prompt/template should define task objective, relevant context, inputs and trust level, constraints, expected output, uncertainty/failure behavior, and verification approach as applicable. Do not force every task into all components when some are irrelevant.

Prompts are not security controls. Contributions involving tools or consequential actions must identify application-side authorization and validation responsibilities.

## 5. Testing and review

Depending on change type, provide:
- Markdown/link checks;
- schema or structured-output validation;
- representative examples and test cases;
- evaluation or regression evidence for behavioral claims;
- provider compatibility checks for adapter changes;
- security/privacy review for trust-boundary or data-handling changes;
- migration notes for compatibility or breaking changes.

A model's self-assessment alone is insufficient evidence for a high-impact claim.

## 6. Pull request checklist

- [ ] Change purpose and affected files are clear.
- [ ] Scope matches SPARK v2.
- [ ] Normative language is used consistently.
- [ ] Sources, attribution, and licensing are checked.
- [ ] Relative links and examples are valid.
- [ ] Tests or evaluation evidence are included where relevant.
- [ ] Security/privacy implications are documented.
- [ ] Known limitations and migration impacts are stated.
- [ ] No secrets or unnecessary personal data are included.

## 7. Conduct and licensing

Be respectful, constructive, and evidence-led. Contributions must be original or submitted with appropriate rights and attribution. By submitting work, contributors agree that accepted contributions are distributed under the repository's stated license, subject to the repository's contribution terms. Do not submit confidential third-party material.

## 8. Review authority

Maintainers may request changes, defer a contribution pending evidence, or decline work outside scope. Security-sensitive and normative changes should receive additional review where practical.
