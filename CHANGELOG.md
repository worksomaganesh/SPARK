# Changelog

All notable changes to SPARK are documented here. The format is inspired by Keep a Changelog and the project follows Semantic Versioning for released specification versions.

## [Unreleased] — SPARK v2.0 approved; publication pending

The repository owner approved the V2 Core Specification as the normative v2.0 specification on 2026-12-13. This section remains `[Unreleased]` until the matching immutable `v2.0.0` tag and GitHub Release are actually published. The approval does not itself create a release.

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
- Repeatable repository validator, pinned developer dependency, and automated GitHub Actions static-validation workflow.

### Changed
- Root README repositioned around the V2 prompt-system lifecycle.
- Installation, FAQ, roadmap, and contribution guidance aligned with V2.
- V1 README, installation guide, FAQ, roadmap, contribution guide, and Claude skill preserved under `docs/legacy/`.
- Documentation navigation and V1-to-V2 migration guidance added.
- Release-candidate audit, final publication checklist, guarded release-notes template, and documented owner approval record added; automated static CI passes. Git tag and GitHub Release publication remain pending.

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
