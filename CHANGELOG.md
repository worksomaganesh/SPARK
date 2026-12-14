# Changelog

All notable changes to SPARK are documented here. The format is inspired by Keep a Changelog and the project follows Semantic Versioning for released specification versions.

## [Unreleased]

No changes have been recorded after the approved SPARK v2.0.0 release candidate.

---

## [2.0.0] — 2026-12-14

This section records the approved v2.0.0 release candidate. It becomes an official released version only when the matching annotated Git tag and published GitHub Release are verified. The repository owner approved the normative Core Specification on 2026-12-13.

### Added
- V2 Core Specification, architecture, terminology, and staged implementation plan.
- Eight pillar guides for structured prompt design, provider adaptation, optimization, evaluation, modular architecture, reliability/security, lifecycle/version management, and integrations.
- Methodology guidance for CO-STAR, RISEN, few-shot prompting, and related patterns.
- Reusable general task, structured extraction, classification, and tool-assisted workflow templates.
- Provider adapter contract, capability registry, and OpenAI, Anthropic, Gemini, and open-weight model guidance.
- DSPy/GEPA optimization guidance and experiment tracking.
- Evaluation methodology, metrics, dataset split guidance, regression testing, Promptfoo guidance, and report template.
- Security and governance guides covering threat modelling, prompt injection, tool security, privacy, incident response, and change control.
- V2 practical examples, synthetic benchmark fixtures, benchmark protocol, optional integrations, and Claude prompt-engineering skill.
- Repeatable repository validator, pinned developer dependency, automated static-validation workflow, and guarded manual v2.0.0 publication workflow with an exact-commit CI check-run gate.
- GitHub Actions checkout and setup-python upgraded to verified immutable Node 24-compatible release commits.
- Evidence-bounded v2.0.0 release notes and release publication instructions.

### Changed
- Root README repositioned around the V2 prompt-system lifecycle.
- Installation, FAQ, roadmap, and contribution guidance aligned with V2.
- V1 README, installation guide, FAQ, roadmap, contribution guide, and Claude skill preserved under `docs/legacy/`.
- Documentation navigation and V1-to-V2 migration guidance added.
- Release-candidate audit, release checklist, guarded release-notes template, manual publisher workflow, and documented owner approval record added; automated static CI passes. The publisher requires an active main-branch ruleset and exact-commit CI pass.

### Release status
- The V2 Core Specification is approved as the normative v2.0 specification.
- No stable V2.0.0 release is declared by this changelog entry until the matching Git tag and GitHub Release are published.

---

## [1.0.0] — Initial Release

### Added
- Initial release of the SPARK Framework.
- README documentation.
- Framework documentation.
- Philosophy guide.
- Best Practices guide.
- Common Mistakes guide.
- Domain-specific prompt templates.
- AI model examples (ChatGPT, Claude, Gemini, Cursor).
- Claude Skill documentation.
- Installation guide.
- FAQ.
- Roadmap.
- Prompt collections.
- Framework diagram.
- Workflow diagram.
